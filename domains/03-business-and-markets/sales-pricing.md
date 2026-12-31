# Sales, Pricing & Negotiations (`266` constraints)

> Enterprise deal killers, incentive distortions, freemium traps & ZOPA/BATNA  
> Pillar: [Business, Finance, Sales & Law](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (50)

### `SALES-094` — counterfactual_policy_evaluation (`PRIMARY`)
- **DON'T:** NEVER rely on model-based counterfactual policy evaluation to certify learned assignment or targeting policies, even under randomized data and sample splitting.
- **WHEN:** When using a model estimated from historical data to evaluate counterfactual lift of a learned targeting, matching, or pricing policy against a baseline.
- **WHY:** Optimizing over an estimated outcome model triggers the winner's curse regardless of model calibration, well-specification, random historical treatment assignment, or sample splitting—producing ~60% spurious gains even when no policy can beat random assignment.
- **PROOF:** Winner's Curse Drives False Promises in Data-Driven Decisions (53 of 55 Management Science papers relied on this flawed method; a zero-effect calibrated matching simulation reported ~60% phantom gains). ([source](http://arxiv.org/abs/2602.08892v2))

### `SALES-096` — segment_and_offer_selection (`PRIMARY`)
- **DON'T:** NEVER report unadjusted confidence intervals for the top-performing demographic segment, treatment arm, or predictive model after cherry-picking the winner.
- **WHEN:** When selecting the best-performing customer segment, campaign treatment, or conversion model from competing candidates and reporting uncertainty on its effect.
- **WHY:** Cherry-picking the empirical winner selects for favorable random noise across correlated or independent candidates, biasing observed lift upward and invalidating conventional confidence intervals unless dependency-aware post-selection adjustment such as zoom correction is applied.
- **PROOF:** A Flexible Defense Against the Winner's Curse (demonstrates upward bias and invalid standard uncertainty measures across empirical winner, top-k, and near-winner inference). ([source](http://arxiv.org/abs/2411.18569v1))

### `SALES-097` — post_selection_ab_inference (`PRIMARY`)
- **DON'T:** DO NOT apply blanket full-dimensional Bonferroni simultaneous confidence intervals across all tested variants when only a few contenders can realistically win.
- **WHEN:** When performing post-selection inference on the top-ranked offer or treatment among d tested variants where only a small subset has appreciable probability of winning.
- **WHY:** Blanket simultaneous corrections penalize for all d coordinates regardless of competition structure, inflating interval widths far beyond what effective multiplicity requires and obscuring genuine winning treatments.
- **PROOF:** Adapting to effective multiplicity in the winner's curse problem (multivariate Gaussian analysis proving Bonferroni over-widens CIs relative to Cumulative-Gap intervals at low effective multiplicity). ([source](http://arxiv.org/abs/2612.38403v1))

### `SALES-099` — low_power_experiment_launch (`PRIMARY`)
- **DON'T:** NEVER use classical difference-in-means estimators or conventional confidence intervals to project lift for low-power A/B tests gated by a launch threshold.
- **WHEN:** When an experimentation pipeline uses the same A/B test data both to select winning treatments above a threshold and to estimate their launch effect.
- **WHY:** Post-selection bias scales with sampling variability and the selection threshold and inversely with true effect size, severely inflating difference-in-means estimates and invalidating standard confidence intervals in low-power regimes.
- **PROOF:** Breaking the Winner's Curse with Bayesian Hybrid Shrinkage (2025 analysis deriving winner's curse bias scaling with sampling variability, threshold, and inverse true effect size). ([source](http://arxiv.org/abs/2511.06318v1))

### `SALES-100` — ai_sales_agent_eval (`PRIMARY`)
- **DON'T:** DO NOT use normal-approximation significance tests to certify follow-up LLM prompt or model updates on paired validation items with within-item correlation.
- **WHEN:** When auditing whether a fine-tuned LLM, updated prompt, or sales-agent adaptation improves over an incumbent selected from a single finite validation pass.
- **WHY:** Within-item candidate correlation and selection dependence violate normal-approximation assumptions, causing Type-I error inflation that lets forgetting and overfitting regressions pass upgrade certification unless checked by an exact conditional one-sided McNemar gate.
- **PROOF:** When the Winner's Curse Protects: Exact Update Audits After LLM Model Selection (across 224 Qwen3-8B and Mistral-7B cohorts, normal tests exhibit Type-I inflation eliminated by exact conditional McNemar gating). ([source](http://arxiv.org/abs/2611.41071v1))

### `SALES-105` — personalized_offer_targeting (`PRIMARY`)
- **DON'T:** NEVER optimize personalized customer targeting policies solely for maximum estimated objective value without accounting for downstream significance testing.
- **WHEN:** When learning covariate-based treatment or offer-assignment policies expected to beat an incumbent policy in downstream statistical policy evaluation.
- **WHY:** Standard policy optimization overfits to positive prediction errors in individual uplift estimates rather than genuine treatment improvements, causing predicted gains to collapse and fail significance tests against the incumbent during downstream test-set evaluation.
- **PROOF:** Beating the Winner's Curse via Inference-Aware Policy Optimization (demonstrates naive policy learning exploits prediction errors that fail downstream evaluation, deriving a Pareto frontier for inference-aware optimization). ([source](http://arxiv.org/abs/2510.18161v3))

### `SALES-106` — brokerage_fee_pass_through (`PRIMARY`)
- **DON'T:** NEVER pay, accept, or pass through seller-paid brokerage fees or allowances in lieu of brokerage for a buyer's benefit.
- **WHEN:** When acting as a seller, purchasing intermediary, or broker in interstate commodity transactions governed by Section 2(c) of the Robinson-Patman Act (15 U.S.C. § 13(c)).
- **WHY:** Section 2(c) of the Robinson-Patman Act bars sellers from paying and intermediaries from receiving or passing over brokerage fees—or any allowance in lieu thereof—intended for the use and benefit of purchasers, triggering FTC cease-and-desist orders.
- **PROOF:** Biddle Purchasing Co. v. Federal Trade Commission, 96 F.2d 687 (2d Cir. 1938) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-107` — distributor_implied_good_faith (`PRIMARY`)
- **DON'T:** NEVER assume defeating antitrust and express contract-breach claims shields supplier conduct under a jobber franchise agreement.
- **WHEN:** When a supplier competes for or interferes around a customer relationship of a distributor operating under a Jobber Franchise Agreement.
- **WHY:** Even where a supplier prevails on Robinson-Patman Act, Sherman Act § 2 attempted monopolization, tortious interference, and express breach-of-contract claims, an appellate court can still find a breach of the implied obligation of good faith and fair dealing and remand for damages.
- **PROOF:** Conoco Inc. v. Inman Oil Company, Inc. and Ronald C. Inman, 774 F.2d 895 (8th Cir. 1985) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-108` — two_tier_franchise_pricing (`PRIMARY`)
- **DON'T:** DO NOT rely on winning an express franchise-contract claim to run two-tiered wholesale pricing across competing franchisees.
- **WHEN:** When a franchisor supplies branded fuel or commodities at higher prices to one franchisee than to competing retail stations in the same local market.
- **WHY:** Granting summary judgment to the franchisor on express breach of the franchise agreement does not prevent a multi-day jury trial from returning combined verdicts under Robinson-Patman § 13(a) (with treble damages under 15 U.S.C. § 15(a)) and UCC open-price-term provisions, as in a $2,486,138 jury award ($2,353,283 trebled RPA plus $132,855 UCC).
- **PROOF:** Schwartz v. Sun Co. (R & M), 276 F.3d 900 (6th Cir. 2002) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-109` — institutional_discount_resale (`PRIMARY`)
- **DON'T:** NEVER grant discounted institutional pricing on like-grade goods to a hospital that resells them into local retail competition.
- **WHEN:** When a manufacturer and wholesale distributor sell pharmaceuticals of like grade and quality to a hospital on more favorable price and credit terms than to nearby retail pharmacies.
- **WHY:** When the favored hospital resells those discounted products through a retail-facing professional pharmacy in competition with independent pharmacies, the manufacturer, wholesaler, and hospital all face joint treble-damage and injunctive litigation under Robinson-Patman § 2 and Sherman §§ 1 and 2.
- **PROOF:** Rudner, dba Allan Drugs v. Abbott Laboratories, McKesson Corp., and Timken Mercy Medical Center, 664 F. Supp. 1100 (N.D. Ohio 1987) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-110` — buying_coop_member_expulsion (`PRIMARY`)
- **DON'T:** NEVER expel a member from a wholesale buying cooperative without procedural challenge rights when rebates lower members' net prices.
- **WHEN:** When a retail purchasing cooperative charges identical invoice prices to members and nonmembers but distributes annual profits as percentage purchase rebates and warehousing access.
- **WHY:** Because year-end profit rebates give cooperative members an effectively much lower net wholesale price than nonmembers, summarily expelling a member without procedural safeguards invites Sherman Act § 1 concerted-refusal-to-deal and per se antitrust challenges.
- **PROOF:** Northwest Wholesale Stationers, Inc. v. Pacific Stationery & Printing Co., 472 U.S. 284 (1985) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-111` — buyer_price_inducement (`PRIMARY`)
- **DON'T:** DO NOT assume Robinson-Patman Act exposure falls only on the discounting seller when negotiating preferential institutional prices.
- **WHEN:** When a large buyer or food-service management company induces a supplier to grant lower product prices than those charged to competing broad-line distributors.
- **WHY:** Section 2(f) of the Robinson-Patman Act exposes the favored buyer directly to price-discrimination liability for inducing lower prices alongside the supplier's Section 2(a) claim, keeping both buyer and supplier joined as defendants through summary-judgment reversal and remand.
- **PROOF:** Feesers, Inc. v. Michael Foods, Inc. and Sodexho, Inc., 632 F.Supp.2d 414 (M.D. Pa. 2009) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-112` — cross_channel_competitive_injury (`PRIMARY`)
- **DON'T:** NEVER assume discounting to a food-service management firm defeats competitive injury against a traditional distributor.
- **WHEN:** When a supplier meets the first three prima facie Robinson-Patman § 2(a) elements by offering lower prices on commodities to a management company than to a broad-line distributor.
- **WHY:** Even if a district court grants summary judgment to defendants for lack of competitive injury across differing distribution models, an appellate court can reverse and remand upon finding sufficient evidence of competitive injury between the favored management firm and disfavored distributor.
- **PROOF:** Feesers, Inc. v. Michael Foods, Inc. and Sodexho, Inc., 632 F.Supp.2d 414 (M.D. Pa. 2009) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-113` — dealer_program_class_certification (`PRIMARY`)
- **DON'T:** NEVER assume dispersed dealers challenging a manufacturer-wide incentive program can sustain a nationwide Rule 23 class action.
- **WHEN:** When franchise dealers challenge an OEM certification or incentive program (such as Ford's Blue Oval Program) under Robinson-Patman, ADDCA, state franchise, and contract law.
- **WHY:** Even after curing an initial dismissal for lack of standing with a revised complaint, multi-state dealer challenges to OEM incentive programs fail Rule 23 class-certification prerequisites, forcing appellate vacatur and class decertification.
- **PROOF:** Danvers Motor Co., Inc. v. Ford Motor Co., 543 F.3d 141 (3d Cir. 2008) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-114` — low_resale_price_maintenance (`PRIMARY`)
- **DON'T:** NEVER coordinate low retail prices through branded-dealer price allowances and resale price maintenance to undercut independent marketers.
- **WHEN:** When an integrated wholesale producer-refiner supplies branded dealers and distributors competing against independent retail marketers.
- **WHY:** Using dealer price allowances to control retail prices, fixing retail prices at artificially low levels via resale price maintenance, and selling below cost as a loss leader triggers federal and state antitrust claims alleging concerted elimination of independent competitors.
- **PROOF:** USA Petroleum Co. v. Atlantic Richfield Co., 577 F. Supp. 1296 (C.D. Cal. 1983) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-115` — transfer_price_input_squeeze (`PRIMARY`)
- **DON'T:** DO NOT manipulate upstream transfer prices or bid up spot-market inputs to subsidize artificially low downstream retail pricing.
- **WHEN:** When a vertically integrated producer and refiner competes downstream against independent refiners and marketers dependent on spot-market supply.
- **WHY:** Manipulating internal crude oil transfer prices and underpaying upstream taxes to sustain low downstream prices while purchasing spot crude at high prices to deprive independent refiners of supply invites multi-count federal antitrust and state trade-statute litigation.
- **PROOF:** USA Petroleum Co. v. Atlantic Richfield Co., 577 F. Supp. 1296 (C.D. Cal. 1983) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-116` — dual_distribution_tying_jnov (`PRIMARY`)
- **DON'T:** DO NOT rely on a jury tying verdict obtained after the judge expressed doubt on directed verdict and submitted the case solely to record damages.
- **WHEN:** When a terminated distributor sues a dual-distributing manufacturer (such as an industrial gas maker selling direct to large accounts and through distributors) for tying other products to a core good.
- **WHY:** A trial judge who doubts plaintiff sustained its antitrust burden can deny a directed verdict solely so the jury affixes a damage figure ($1,139,799 trebled) and then erase the entire verdict on judgment N.O.V. for insufficient evidence.
- **PROOF:** Airweld, Inc. v. Airco, Inc., 576 F.Supp. 676 (D. Or. 1983) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-117` — antitrust_commercial_bribery (`PRIMARY`)
- **DON'T:** DO NOT plead federal Sherman Act or Robinson-Patman Act claims to challenge a sales manager's commercial bribery of a commissioned sales agent when no sale occurs between them.
- **WHEN:** When a displaced or competing wholesale distributor sues a manufacturer and its sales agent over kickbacks paid to secure product allocation.
- **WHY:** Where a legitimate agency relationship exists between the briber and the manufacturer and no sales occur between the two, federal antitrust laws do not reach the commercial bribery scheme even if it violates state civil and criminal law, resulting in summary judgment for defendants.
- **PROOF:** Seaboard Supply Co. v. Congoleum Corp. (3d Cir. 1985-08-16): Affirming summary judgment against Seaboard's Sherman Act and Robinson-Patman Act claims over $110,637.30 in kickbacks from commissioned-sales agent MRC to Congoleum sales manager Jack Berk because MRC had a legitimate agency relationship and no sales occurred between MRC and Congoleum. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-118` — channel_kickback_structuring (`PRIMARY`)
- **DON'T:** NEVER disguise product-allocation kickbacks between a manufacturer's sales manager and a distributor or commissioned sales agent as a consulting agreement with stock options or fringe benefits.
- **WHEN:** When in-house counsel or a sales manager structures side compensation from a newly added channel partner in exchange for making manufacturer inventory available.
- **WHY:** Even though a legitimate agency relationship with no direct sales between agent and manufacturer can place the scheme outside the Sherman and Robinson-Patman Acts on summary judgment, the Third Circuit explicitly warned that such commercial bribery remains reprehensible and probably violates state civil and criminal law.
- **PROOF:** Seaboard Supply Co. v. Congoleum Corp. (3d Cir. 1985-08-16): Congoleum in-house counsel Richard Laughlin drafted a 'consulting agreement' paying sales manager Jack Berk $300/week with a stock participation option (escalating to $110,637.30 plus life insurance, leased cars, and residence improvements) from MRC for Congoleum felt availability. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-119` — price_discrimination_discovery (`PRIMARY`)
- **DON'T:** DO NOT issue broad third-party subpoenas to a non-party marketplace competitor for general business records and supplier dealings without establishing relevance and necessity.
- **WHEN:** When pursuing third-party discovery in support of a price-discrimination counterclaim against a mutual supplier.
- **WHY:** Because an acknowledged marketplace competitor can object and move to quash on grounds that the subpoena seeks trade-secret and proprietary information conferring a competitive advantage while the issuing party failed its burden to establish relevance and necessity, stalling discovery in motion practice.
- **PROOF:** Cytodyne Technologies, Inc. v. Biogenic Technologies, Inc. (M.D. Fla. 2003-06-04): Defendant Super Natural Distributors counterclaimed for price discrimination against Cytodyne and subpoenaed non-party competitor Tree of Life for a designated-witness deposition and business/Cytodyne-dealing records, prompting Tree of Life's cross-motion to quash. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-145` — automotive_warranty_liability_caps (`PRIMARY`)
- **DON'T:** NEVER rely on a tire warranty clause capping liability at refund or replacement of the failed tire to shield against vehicle total-loss property claims.
- **WHEN:** When selling tires or tire-equipped automobiles in jurisdictions following New Jersey's Collins v. Uniroyal precedent and a tire failure causes total vehicle loss.
- **WHY:** Under Collins v. Uniroyal, Inc., 64 N.J. 260 (1974), New Jersey trial and appellate courts ruled a tire manufacturer's refund-or-replacement limitation of liability ineffective when a right rear tire failure caused a 1974 Cadillac to leave the roadway and suffer total property loss.
- **PROOF:** Gladden v. Cadillac Motor Car Division, 83 N.J. 320, 416 A.2d 394 (1980) (trial court and Appellate Division rulings applying Collins v. Uniroyal, Inc., 64 N.J. 260 (1974)) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-146` — post_sale_warranty_disclaimers (`PRIMARY`)
- **DON'T:** DO NOT rely on warranty disclaimers or damage limitations packaged inside an instruction booklet to defeat suit when the signed delivery receipt omits all warranty terms.
- **WHEN:** When a dealer recommends a product for a buyer's specific crop or application pre-sale and obtains only a bare signed delivery receipt upon drop-off.
- **WHY:** Because the signed delivery receipt discussed neither express/implied warranties nor damage limitations, packaging disclaimers inside a 32-page instruction booklet delivered with the herbicide failed to establish a pleading-stage bar, causing the court to deny both the dealer's and manufacturer's motions to dismiss.
- **PROOF:** Lindsay v. Nichino America, Inc., M.D.N.C., Memorandum Opinion and Order by Judge Osteen, Jr. denying Defendants Nichino America, Inc. (Doc. 2) and Crop Production Services, Inc. (Doc. 19) Motions to Dismiss ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-147` — channel_sales_suitability_representations (`PRIMARY`)
- **DON'T:** NEVER confirm a product's suitability for a buyer's specific application through an intermediary distributor unless prepared to defend direct warranty claims.
- **WHEN:** When a retail distributor asks the manufacturer to verify application-specific suitability requested by a buyer prior to placing an order.
- **WHY:** Once the manufacturer confirmed to the distributor that its ET herbicide was suitable as a pre-planting cotton burn-down agent and the buyer ordered in reliance on that advice, the manufacturer could not escape suit at the motion-to-dismiss stage despite selling through a distributor.
- **PROOF:** Lindsay v. Nichino America, Inc., M.D.N.C. (plaintiffs asked distributor CPS to confirm cotton burn-down suitability with manufacturer Nichino; Nichino confirmed; both defendants' Motions to Dismiss denied) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-148` — unconscionable_warranty_limitations (`PRIMARY`)
- **DON'T:** NEVER ship goods with packaging that only references an external warranty available on request while omitting implied-warranty disclaimers and labor-cost caps.
- **WHEN:** When selling building materials or consumer goods whose package label states a limited warranty is available from the distributor or manufacturer without enclosing the terms.
- **WHY:** Under Pennsylvania Superior Court precedent, delivering shingles whose label only references a 30-year limited warranty available elsewhere—while hiding an implied-warranty disclaimer and a 1-year replacement-labor-cost cap—renders the limitation-of-damages provisions unconscionable and unenforceable.
- **PROOF:** Antz v. GAF Materials Corp., 719 A.2d 758 (Pa. Super. Ct. 1998) (affirming judgment on 48 squares of Timberline shingles; holding damages limitations unconscionable and unenforceable) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-149` — express_warranty_statute_of_limitations (`PRIMARY`)
- **DON'T:** DO NOT assume a standard four-year UCC statute of limitations from shipment date bars claims when marketing a multi-decade express product warranty.
- **WHEN:** When selling goods under a long-duration express warranty (such as a 30-year shingle warranty) and product defects surface more than four years after delivery.
- **WHY:** Because the 30-year express warranty covered future performance, the four-year statute of limitations under 13 Pa.C.S.A. § 2725 did not expire four years after the August 1989 shipment; filing suit within four years after discovering defects at roughly 48 months was held timely.
- **PROOF:** Antz v. GAF Materials Corp., 719 A.2d 758, 759 (Pa. Super. Ct. 1998) (holding express-warranty claims timely under 13 Pa.C.S.A. § 2725 when filed within four years of defect discovery) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-150` — consequential_damages_exclusions (`PRIMARY`)
- **DON'T:** DO NOT assume a sole-discretion repair-or-replace warranty paired with a consequential-damages exclusion guarantees summary judgment against Magnuson-Moss claims.
- **WHEN:** When defending consumer vehicle warranty litigation under the Magnuson-Moss Warranty Act and state UCC §§ 2-715 and 2-719 remedies provisions.
- **WHY:** The Utah Supreme Court vacated partial summary judgment that had disallowed a buyer's incidental and consequential damages and reduced his attorney-fee award under a 3-year/38,000-mile sole-discretion repair-or-replace warranty, remanding both issues for further proceedings.
- **PROOF:** Schurtz v. BMW of North America, Inc., 814 P.2d 1108 (Utah 1991) (vacating partial summary judgment disallowing incidental/consequential damages and vacating reduced attorney-fee award under 15 U.S.C. §§ 2310(d)(1), 2301(6) and Utah Code Ann. §§ 70A-2-715, -719) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-151` — commercial_equipment_lease_disclaimers (`PRIMARY`)
- **DON'T:** NEVER sign a commercial equipment lease containing an all-caps implied-warranty disclaimer and a payment-capped liability clause expecting consequential-damage recovery.
- **WHEN:** When a commercial business leases industrial machinery under terms passing through only a factory warranty while barring special, indirect, or consequential damages even for negligence or malfunction.
- **WHY:** Because Paragraph 17 disclaimed implied warranties of merchantability and fitness in all caps and Paragraph 18 capped lessor liability at lease payments made while barring consequential damages even for negligence or malfunction, the court enforced both clauses as a matter of law on partial summary judgment.
- **PROOF:** Cole Energy Development Co. v. Ingersoll-Rand Co., 678 F. Supp. 208 (C.D. Ill. 1988) (allowing partial summary judgment enforcing Paragraphs 17 and 18 across two gas compressor leases) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-152` — equipment_financing_parol_bar (`PRIMARY`)
- **DON'T:** NEVER rely on an equipment dealer's oral performance guarantees when signing a written Equipment Lease Purchase Agreement with the dealer's financing subsidiary.
- **WHEN:** When a B2B buyer selects industrial machinery based on a dealer's oral assurances of meeting buyer specifications and finances the $94,663 purchase through a captive leasing affiliate.
- **WHY:** Executing the written Equipment Lease Purchase Agreement with the dealer's wholly owned financing subsidiary without incorporating the dealer's oral specification guarantees led to dismissal with prejudice of all counts for breach of oral contract, express warranty, and implied warranty, affirmed on appeal.
- **PROOF:** Bowers Manufacturing Co. v. Chicago Machine Tool Co., 117 Ill. App. 3d 226, 453 N.E.2d 61 (Ill. App. Ct. 1983) (affirming dismissal with prejudice of three-count amended complaint) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-153` — software_shrinkwrap_contract_formation (`PRIMARY`)
- **DON'T:** NEVER assume a commercial purchase order issued to an authorized software dealer is an integrated contract that overrides form license terms shipped with the software.
- **WHEN:** When procuring specialized B2B software through an authorized reseller using a purchase order and the vendor ships a form license agreement with the installation diskettes.
- **WHY:** The Washington Court of Appeals held the purchase order was not an integrated contract, ruled the form license terms shipped with the diskettes formed part of the contract, and enforced the license's limitation-of-remedies clause on summary judgment.
- **PROOF:** M.A. Mortenson Co. v. Timberline Software Corp., 93 Wash. App. 819, 970 P.2d 803 (Wash. Ct. App. 1999) (affirming summary judgment for Timberline Software Corp. and Softworks Data Systems, Inc.) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-154` — defective_software_bid_liability (`PRIMARY`)
- **DON'T:** NEVER submit a binding commercial bid generated by estimation software after observing a program error during execution, expecting warranty recovery for underbidding.
- **WHEN:** When a contractor encounters an execution error while preparing a construction bid in licensed bidding software subject to a limitation-of-remedies clause.
- **WHY:** After encountering an error in the program and submitting the generated bid anyway—resulting in a bid $2,000,000 below what it should have been—the contractor's breach-of-warranty claims were defeated on summary judgment because the enforceable shrinkwrap license terms limited available remedies.
- **PROOF:** M.A. Mortenson Co. v. Timberline Software Corp., 93 Wash. App. 819, 970 P.2d 803 (Wash. Ct. App. 1999) (contractor encountered program error, submitted bid $2,000,000 too low; summary judgment affirmed) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-155` — manufacturer_sales_literature_liability (`PRIMARY`)
- **DON'T:** DO NOT expect a manufacturer to share its retail dealer's summary-judgment shield when the dealer hands buyers the manufacturer's vehicle weight-rating brochures.
- **WHEN:** When an OEM supplies model-specific specification literature (such as RV engine/chassis GVWR tables) distributed by an independent dealer under state consumer protection laws.
- **WHY:** Under the Kansas Consumer Protection Act, the federal district court granted summary judgment to the RV dealer whose president handed the buyers Newmar's spec literature, yet denied summary judgment to manufacturer Newmar on the claims arising from that sales literature.
- **PROOF:** Tufts v. Newmar Corp., 53 F. Supp. 2d 1171 (D. Kan. 1999) (sustaining dealer Wilcox Homes and RV Center, Inc.'s summary judgment motion while denying manufacturer Newmar Corp.'s summary judgment motion under K.S.A. § 50-623 et seq.) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-156` — used_car_verbal_representations (`PRIMARY`)
- **DON'T:** NEVER describe a used vehicle with undisclosed prior major engine repairs as a 'cream puff' or 'in tip-top condition' during a retail sale.
- **WHEN:** Marketing and selling used vehicles (~$5,000, 32,795 miles) without inspecting or disclosing pre-acquisition rebuilds such as five prior engine repairs and an earlier block replacement.
- **WHY:** Touting the vehicle as a 'cream puff' sets expectations of tip-top mechanical condition; when the transmission fails at day 22 ($468) and the engine block fails ~30 days later ($1,213.28) without buyer misuse, the dealer faces a district-court judgment for breach of implied warranty of merchantability.
- **PROOF:** Dale v. King Lincoln-Mercury, Inc., 234 Kan. 840, 676 P.2d 744 (Kan. 1984) (Sedgwick County district court judgment against dealer for breach of implied warranty of merchantability on 1978 Buick LeSabre with 5 prior 1979 engine repairs). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-157` — short_express_warranty_exposure (`PRIMARY`)
- **DON'T:** DO NOT assume a handwritten 30-day or 1,000-mile component express warranty insulates a used-car dealer from implied-warranty liability once day 31 arrives.
- **WHEN:** Handwriting a limited express warranty ('30 Day or 1000 mile Warranty 100% on Drive Line & Air Conditioner') on the face of a retail used-car sales contract without eliminating implied merchantability obligations.
- **WHY:** Paying a $468 transmission claim at day 22 under the 30-day express warranty does not shield the dealer when the engine fails ~30 days later ($1,213.28 block replacement) with no buyer misuse; the Sedgwick County district court still entered judgment against the dealer for breach of implied warranty of merchantability.
- **PROOF:** Dale v. King Lincoln-Mercury, Inc., 234 Kan. 840, 676 P.2d 744 (Kan. 1984) (district court entered implied-warranty judgment after $1,213.28 engine-block failure ~30 days past a $468 day-22 transmission repair under a 30-day/1,000-mile express warranty). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-158` — non_resale_builder_warranty_limits (`PRIMARY`)
- **DON'T:** NEVER rely on an implied warranty of habitability when buying multi-family buildings that the builder constructed for its own rental inventory rather than for resale.
- **WHEN:** Purchasing an existing multi-building apartment complex from a developer that built over 100 units exclusively for its own ownership and management and had not listed the property on the market.
- **WHY:** Because the builder intended to hold the apartments within its own inventory and only agreed to sell after being approached off-market by the buyers' realtor, the foundational condition for an implied warranty of habitability fails, causing the Washington Supreme Court en banc to reverse a buyer's trial victory.
- **PROOF:** Frickel v. Sunnyside Enterprises, Inc., 106 Wash. 2d 714, 725 P.2d 422 (Wash. 1986) (en banc reversal of trial judgment for buyers of a 5-building apartment complex built for sellers' own ownership and management). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-159` — commercial_investment_disclaimer_risk (`PRIMARY`)
- **DON'T:** DO NOT expect implied habitability protections to override an explicit contractual warranty disclaimer in an attorney-reviewed commercial income-property acquisition.
- **WHEN:** Acquiring tenant-occupied apartment buildings (four buildings of 28 units occupied ~18 months, fifth building framed in) for retirement income and tax benefits with buyer counsel present alongside a contractual disclaimer.
- **WHY:** A trial court judgment granting buyers an implied warranty of habitability without addressing the contractual disclaimer in an attorney-accompanied commercial investment sale cannot survive appellate scrutiny and was reversed by the Washington Supreme Court.
- **PROOF:** Frickel v. Sunnyside Enterprises, Inc., 106 Wash. 2d 714, 725 P.2d 422 (Wash. 1986) (reversing trial court that held for buyers on implied warranty of habitability without dealing with the contract's warranty disclaimer). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-160` — pre_delivery_defect_promises (`PRIMARY`)
- **DON'T:** NEVER deliver a new vehicle after a customer reports a mechanical defect on the initial road test on the strength of a salesperson's casual promise to check it.
- **WHEN:** Handing over a new vehicle ($10,217 Ford Bronco) when the buyer flags a drivetrain 'clunking noise' during the possession road test and the dealership salesperson promises to inspect it.
- **WHY:** Leaving a customer-identified drivetrain anomaly unresolved at delivery starts a documented defect chain from day one (returning at 740 miles with the same clunking noise, a loose front shock absorber, oil leak, and jerking), contributing to an affirmed judgment against both dealer and manufacturer.
- **PROOF:** Blankenship v. Northtown Ford, Inc., 95 Ill. App. 3d 303, 420 N.E.2d 167 (Ill. App. Ct. 1981) (affirming judgment for buyers who reported drivetrain clunking noise to salesman at initial possession road test). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-161` — chronic_repair_warranty_failure (`PRIMARY`)
- **DON'T:** DO NOT expect a 12-month/12,000-mile 'repair or adjust' factory warranty to shield the dealer or manufacturer across double-digit unsuccessful shop visits.
- **WHEN:** Operating under a standard manufacturer warranty limited to repairing or adjusting defective factory materials or workmanship when a new vehicle requires 11 separate repair visits within four months.
- **WHY:** Repeatedly cycling a buyer through the service bay (11 separate repair occasions between September 17, 1978 and late January 1979) without curing core defects destroys the protection of a repair-or-adjust warranty posture and resulted in an affirmed judgment against both Northtown Ford and Ford Motor Company.
- **PROOF:** Blankenship v. Northtown Ford, Inc., 95 Ill. App. 3d 303, 420 N.E.2d 167 (Ill. App. Ct. 1981) (affirming judgment against dealer and manufacturer after 11 repair visits from Sept 1978 to Jan 1979 under 12-month/12,000-mile warranty). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-162` — service_work_order_corroboration (`PRIMARY`)
- **DON'T:** NEVER underestimate how your own dealership service work orders will corroborate a buyer's defect testimony in post-sale warranty litigation.
- **WHEN:** Defending a repeat-repair dispute against a mechanically knowledgeable buyer where the dealer's repair shop drafted written work orders for each of 11 service visits.
- **WHY:** Work orders drafted internally by the dealer's own shop enumerating the requested repairs across all 11 visits fully corroborated the buyer's expert testimony at trial, stripping the dealer and manufacturer of factual credibility to contest the defect timeline on appeal.
- **PROOF:** Blankenship v. Northtown Ford, Inc., 95 Ill. App. 3d 303, 420 N.E.2d 167 (Ill. App. Ct. 1981) (buyer's testimony on 11 repair visits was 'fully corroborated by the work orders' drafted by dealer's repair shop). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-163` — disguised_lease_title_transfer (`PRIMARY`)
- **DON'T:** NEVER label a B2B hardware transaction an 'Equipment Lease' to evade UCC Article 2 revocation remedies when title passes to the buyer at contract completion.
- **WHEN:** Drafting commercial equipment financing contracts where ownership transfers to the customer upon contract compliance and the customer pays ad valorem taxes and receives all tax credits.
- **WHY:** Under OCGA § 11-2-106(1), a contract of sale is defined by passing title for a price regardless of the 'Equipment Lease' title; allocating ad valorem taxes, tax credits, and end-of-term title to the customer authorizes a jury to reclassify the deal as a UCC sale subject to revocation and a $5,752.44 verdict.
- **PROOF:** Advanced Computer Sales, Inc. v. Sizemore, 186 Ga. App. 10, 366 S.E.2d 303 (Ga. Ct. App. 1988) (rejecting lease defense under OCGA § 11-2-106(1) and upholding $5,752.44 revocation verdict). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-164` — bundled_software_hardware_liability (`PRIMARY`)
- **DON'T:** DO NOT invoke passive third-party finance-lessor immunity when your firm recommends the hardware to mesh with software it coordinates or designs for the buyer.
- **WHEN:** Selling an integrated computer hardware-and-software package where the vendor selects equipment to conform with a software service or program tailored to the customer's stated business requirements.
- **WHY:** Unlike a pure third-party equipment procurer (as in Petroziello v. U.S. Leasing Corp.), actively recommending hardware to pair with vendor-designed or coordinated software establishes a direct sale of equipment and software, stripping finance-lessor protection and enabling buyer revocation.
- **PROOF:** Advanced Computer Sales, Inc. v. Sizemore, 186 Ga. App. 10, 366 S.E.2d 303 (Ga. Ct. App. 1988) (distinguishing Petroziello v. U.S. Leasing Corp., 176 Ga. App. 858, 338 S.E.2d 63). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-165` — lease_disclaimer_directed_verdict (`PRIMARY`)
- **DON'T:** NEVER assume an express disclaimer of all express and implied warranties inside an 'Equipment Lease' guarantees a directed verdict against buyer revocation.
- **WHEN:** Moving for a directed verdict in a B2B technology dispute by relying on an all-warranties disclaimer in a contract that transfers title, taxes, and tax credits alongside vendor-coordinated software.
- **WHY:** Once the evidence authorizes a jury to treat the 'Equipment Lease' as a UCC contract of sale of hardware and custom-coordinated software, the seller's directed-verdict defense grounded in the lease's warranty disclaimer is rejected on appeal and the $5,752.44 revocation judgment stands.
- **PROOF:** Advanced Computer Sales, Inc. v. Sizemore, 186 Ga. App. 10, 366 S.E.2d 303 (Ga. Ct. App. 1988) (affirming denial of directed verdict despite express disclaimer of all express and implied warranties in 'Equipment Lease'). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-001` — antitrust_pricing (`ENCYC`)
- **DON'T:** NEVER slash retail prices to loss-making levels as an industry-dominant firm to drive out competitors and later recoup losses through monopoly pricing.
- **WHEN:** An incumbent with sizable market power prices below cost to force existing or potential competitors out of the industry.
- **WHY:** Intentional loss-making undercutting aimed at eliminating rivals and raising post-exit monopoly prices harms consumers long-term and is illegal as anti-competitive conduct under competition laws across numerous jurisdictions.
- **PROOF:** where an industry dominant firm with sizable market power will deliberately reduce the prices of a product or service to loss-making levels to attract all consumers and create a monopoly... Once competition has been driven from the market, consumers are forced into a monopolistic market where the dominant firm can safely increase prices to recoup its losses... considered anti-competitive in many jurisdictions, making the practice illegal under numerous competition laws. ([source](https://en.wikipedia.org/wiki/Predatory_pricing))

### `SALES-002` — bargaining-range-zopa (`ENCYC`)
- **DON'T:** DO NOT keep negotiating terms or conceding margin when reservation bounds do not overlap (NOPA), or before discovering interests early to verify a ZOPA.
- **WHEN:** Sales negotiations where the buyer's maximum willingness to pay is below the seller's BATNA walk-away minimum, or before mutual interests are surfaced.
- **WHY:** When reservation intervals are disjoint (NOPA), the feasible agreement set is mathematically empty—no amount of persuasion or tactical bargaining can produce a mutually rational deal, burning sales capacity until interests are re-mapped or the deal is exited.
- **PROOF:** Wikipedia entry on Zone of possible agreement (ZOPA / NOPA), establishing that no rational agreement exists outside overlapping minimum walk-away positions. ([source](https://en.wikipedia.org/wiki/Zone_of_possible_agreement))

### `SALES-003` — checkout_pricing (`ENCYC`)
- **DON'T:** NEVER advertise consumer-facing headline prices that exclude value-added tax (VAT) or reveal mandatory fees, taxes, and surcharges incrementally late in checkout.
- **WHEN:** Selling online to consumers in the European Economic Area (EEA), most of Europe, or jurisdictions with anti-drip-pricing statutes.
- **WHY:** Disclosing the true final price only after a buyer invests checkout effort deceives consumers and distorts competition, violating statutory VAT-inclusive pricing mandates and anti-drip-pricing laws.
- **PROOF:** Many jurisdictions have enacted legislation to outlaw drip pricing of fees, taxes and surcharges. For example, throughout the European Economic Area and most of the rest of Europe, retailers must include value added tax in prices given to consumers. ([source](https://en.wikipedia.org/wiki/Drip_pricing))

### `SALES-004` — checkout_pricing (`ENCYC`)
- **DON'T:** NEVER use pre-ticked checkboxes or default selections to opt consumers into additional drip-priced charges on checkout pages.
- **WHEN:** Operating an online retail checkout flow serving consumers in the EU/EEA or the United Kingdom.
- **WHY:** Default selection of extra charges via pre-ticked boxes is explicitly outlawed by Article 22 of EU Directive 2011/83/EU and UK Consumer Contracts Regulation 40, triggering direct statutory illegality.
- **PROOF:** Article 22 of Directive 2011/83/EU on Consumer Rights outlaws the default selection of additional drip-priced charges such as pre-ticked boxes on websites; in the United Kingdom, this is enacted under Regulation 40 of the Consumer Contracts... ([source](https://en.wikipedia.org/wiki/Drip_pricing))

### `SALES-005` — competitive_bidding_rfp (`ENCYC`)
- **DON'T:** NEVER submit an unadjusted private valuation in a common-value competitive bid or RFP without shading downward to account for the winner's curse.
- **WHEN:** Bidding in common-value auctions or competitive enterprise RFPs where the asset value or delivery cost is fixed ex-post, bidders hold noisy private estimates, and the highest bid (or lowest-cost quote) wins.
- **WHY:** Winning conditional on competition mathematically implies your estimate was the most optimistic order statistic among all bidders; even if every bidder's signal is unbiased on average, the winning estimate is systematically biased toward overvaluation, guaranteeing overpayment or negative-margin deals unless shaded downward.
- **PROOF:** Wikipedia 'Winner's curse': 1971 study by three Atlantic Richfield petroleum engineers documenting that oil companies suffered unexpectedly low returns 'year after year' in Outer Continental Shelf common-value lease auctions due to failing to discount bids for selection bias. ([source](https://en.wikipedia.org/wiki/Winner%27s_curse))

### `SALES-006` — international_trade_pricing (`ENCYC`)
- **DON'T:** NEVER export goods into a foreign country below normal price to injure local competitors and capture monopoly share.
- **WHEN:** Expanding into foreign markets governed by trade treaties and domestic anti-dumping protections.
- **WHY:** Injurious below-normal-price exports trigger trade-treaty enforcement mechanisms—specifically anti-dumping statutes and countervailing duty penalties—that neutralize the artificial price edge and penalize the exporter.
- **PROOF:** It occurs when manufacturers export a product to another country at a price below the normal price with an injuring effect. The objective of dumping is to increase market share in a foreign market by driving out competition... Trade treaties might include mechanisms to alleviate problems related to dumping, such as countervailing duty penalties and anti-dumping statutes. ([source](https://en.wikipedia.org/wiki/Dumping_%28pricing_policy%29))

### `SALES-007` — market-signaling (`ENCYC`)
- **DON'T:** DO NOT offer high-quality products in an opaque market with severe buyer-seller information asymmetry without credible quality verification or signaling.
- **WHEN:** Markets where sellers observe true product quality ex ante while buyers can only price expected average quality before purchase.
- **WHY:** Buyers discount bids to the market average to hedge against defective "lemons"; high-quality sellers refuse to sell at that depressed price and exit, causing adverse selection that progressively collapses average quality and market liquidity.
- **PROOF:** George Akerlof (1970), "The Market for 'Lemons': Quality Uncertainty and the Market Mechanism", Quarterly Journal of Economics (used car adverse-selection proof). ([source](https://en.wikipedia.org/wiki/The_Market_for_Lemons))

### `SALES-008` — pricing-elasticity (`ENCYC`)
- **DON'T:** DO NOT raise prices expecting higher gross revenue when demand is price-elastic (|Ed| > 1), nor apply standard negative-elasticity price-cut logic to Veblen or Giffen goods.
- **WHEN:** Adjusting unit prices in markets with high buyer price sensitivity (|Ed| > 1) or rare prestige/inferior-good exceptions (Veblen/Giffen).
- **WHY:** When |Ed| > 1 (e.g., Ed = -2), the percentage volume contraction exceeds the percentage price gain (+1% price yields -2% quantity), shrinking total revenue; conversely, Veblen and Giffen goods exhibit positive elasticity, inverting standard price-cut volume expectations.
- **PROOF:** Wikipedia entry on Price elasticity of demand, illustrating Ed = -2 (a 1% price hike cuts quantity demanded by 2%) and positive-elasticity Veblen/Giffen exceptions. ([source](https://en.wikipedia.org/wiki/Price_elasticity_of_demand))

### `SALES-009` — Sales Compensation & Governance (`ENCYC`)
- **DON'T:** NEVER tie aggressive frontline sales quotas and compensation directly to multi-product cross-selling unit counts ("solutions" per client) without independent client-consent verification and fee-triggering audits.
- **WHEN:** Multi-product financial or enterprise sales organizations enforcing top-down cross-sell quotas on frontline reps and branch/account managers.
- **WHY:** Extreme quota pressure decouples rep incentives from genuine customer demand, driving frontline staff to fabricate unauthorized accounts or add-ons; clients discover unexpected fees, cards, or credit lines, triggering regulatory enforcement, massive civil/criminal liability, and decade-long reputational collapse.
- **PROOF:** Wells Fargo cross-selling scandal (2016–2018): millions of unauthorized checking/savings accounts and credit lines created under aggressive internal cross-sell goals resulted in US$185M in CFPB/regulatory fines in 2016 and an estimated $2.7B in civil and criminal suits by late 2018. ([source](https://en.wikipedia.org/wiki/Wells_Fargo_cross-selling_scandal))

## Tier A — Empirical Failure Modes & Postmortems (146)

### `SALES-010` — agency_unit_economics_pricing (`PRIMARY`)
- **DON'T:** Do not accept performance-marketing clients on percentage-of-ad-spend pricing without a hard "greater-of" minimum retainer floor and a minimum monthly ad-spend threshold.
- **WHEN:** When onboarding new agency clients whose monthly ad spend falls below the agency's minimum economic threshold (e.g., <$20,000/month).
- **WHY:** Account onboarding and campaign setup carry heavy fixed labor costs; without a "greater-of" flat fee floor covering setup costs, small ad-spend accounts generate negative or negligible margin on percentage fees alone.
- **PROOF:** Alex Hormozi ('What Agencies Get Wrong About Pricing'): Hormozi requires a hard $6,000 minimum retainer "no matter what" paired with a $20,000/month minimum ad-spend prerequisite before percentage tiers kick in, explicitly citing high upfront client setup costs. ([source](https://www.youtube.com/watch?v=KyKUym0Ezhw))

### `SALES-011` — ai_saas_differentiation (`PRIMARY`)
- **DON'T:** DO NOT launch a horizontal, industry-agnostic AI document-extraction tool without vertical specialization or workflow ownership.
- **WHEN:** Entering B2B data-extraction markets where multiple funded peers already exist and foundation Vision-Language Models rapidly commoditize raw parsing accuracy.
- **WHY:** General-purpose extraction converges toward commodity foundation-model performance, stripping away differentiation and pricing power unless the product is anchored in vertical-specific schemas, compliance guarantees, and end-to-end workflow lock-in.
- **PROOF:** Launch HN: Midship (YC S24) thread, where hubraumhugo identified 5–10 nearly identical YC competitors (Tableflow, Reducto, Mindee, OmniAI, Trellis) amid VLM commoditization, and ivanvanderbyl questioned pivoting from a broader workflow builder into crowded PDF parsing. ([source](https://news.ycombinator.com/item?id=42066500))

### `SALES-012` — B2B Outbound Channel Selection (`PRIMARY`)
- **DON'T:** DO NOT rely on cold LinkedIn spam or broad mega-conferences (e.g., BlackHat) for niche B2B software product outbound instead of targeted in-person relationship building at high-signal domain conferences (e.g., HOPE).
- **WHEN:** Targeted outbound sales for a specialized technical B2B software product (not generic consulting) where buyers ignore automated social outreach.
- **WHY:** Cold LinkedIn messages trigger immediate buyer hostility and massive industry trade shows scatter attention across noise, whereas smaller practitioner-focused conferences concentrate legitimate buyers where in-person dinners and warm, targeted follow-up pitches convert far better.
- **PROOF:** Ask HN: Resources to get better at outbound sales? (`firefax`), contrasting cold LinkedIn pitching and BlackHat-scale events against meeting high-intent buyers in person, hosting dinners, and sending targeted pitches at focused conferences like HOPE (while noting this works better for products than consulting). ([source](https://news.ycombinator.com/item?id=46346648))

### `SALES-013` — B2B Positioning & Top-of-Funnel Messaging (`PRIMARY`)
- **DON'T:** DO NOT lead B2B outbound posts or landing-page headlines with ambiguous industry jargon (e.g., "Robotic Process Automation") without immediately disambiguating software from physical hardware above the fold.
- **WHEN:** Launching or marketing B2B automation tools to broad prospect audiences alongside long-form copy that time-poor readers skim.
- **WHY:** Skimming prospects anchor on the literal physical meaning of ambiguous terminology ("robotic" -> factory hardware) and ignore dense explanatory text, misqualifying the product and bouncing before ever seeing the actual software value proposition.
- **PROOF:** Launch HN: ElectroNeek (YC W20) thread (`35post`), where a hardware designer read "Robotic Process Automation", assumed physical assembly-line robots, skipped the overly long explanatory post, and only discovered it was browser/GUI software automation in the comments. ([source](https://news.ycombinator.com/item?id=23770214))

### `SALES-014` — B2B Self-Serve & Product-Led Funnel (`PRIMARY`)
- **DON'T:** DO NOT bury the actual product interface behind marketing "features" copy and documentation subpages on a B2B SaaS landing page instead of putting real screenshots or a dummy-data sandbox front and center.
- **WHEN:** B2B/developer SaaS landing pages and launch announcements evaluated by skeptical technical buyers who skim before committing to demos or trials.
- **WHY:** Forcing prospects to hunt through prose feature lists and documentation to visualize the tool induces immediate comprehension friction and evaluation drop-off; concrete UI proof or an interactive sandbox lets buyers verify workflow fit within seconds.
- **PROOF:** Launch HN: Porter (YC S20) (`brap`), noting evaluators typically must dig through docs and feature pages just to glimpse an offering, whereas front-and-center screenshots (or an embedded simplified dummy-data sandbox) immediately convey the product. ([source](https://news.ycombinator.com/item?id=26993421))

### `SALES-015` — b2b_agency_pricing (`PRIMARY`)
- **DON'T:** Do not keep SMB-tier agency retainer pricing when your customer base has moved up-market to mid-size companies, and do not assume raising prices will hurt conversion.
- **WHEN:** When a B2B agency transitions from serving SMBs to mid-size clients while experiencing high close rates (60–70%) and low annual churn (10–20%).
- **WHY:** Mid-market buyers use price as a credibility signal; being too cheap makes legitimate mid-market companies doubt the agency is legit, causing you to lose high-caliber prospects while undercharging the clients who sign without resistance.
- **PROOF:** Alex Hormozi ('What Agencies Get Wrong About Pricing'): A $2M/yr performance-marketing agency with 40 mostly mid-size clients on $3,500–$10,000/mo retainers had a 60–70% close rate and 10–20% annual churn, and closed a $15K/mo deal without the client batting an eye—demonstrating undercharging and lost legitimacy among mid-market buyers. ([source](https://www.youtube.com/watch?v=KyKUym0Ezhw))

### `SALES-016` — b2b_cold_calling (`PRIMARY`)
- **DON'T:** Do not replace human cold calls with AI cold-calling bots or rely exclusively on automated email and LinkedIn sequences to book B2B meetings.
- **WHEN:** When building outbound B2B and software sales pipeline where prospects routinely ignore asynchronous messages.
- **WHY:** Asynchronous outreach leaves prospects days, weeks, or months to ignore you, while AI cold callers lack the genuine human voice and emotional connection needed to earn engagement and close a live meeting.
- **PROOF:** In "29 Minutes of Expert Cold Calling Secrets (B2B & Software Sales) (Part 1)", the speaker states email/LinkedIn outreach stalls for days, weeks, or months and warns against AI cold calling because closing a meeting requires your own voice and emotional connection. ([source](https://www.youtube.com/watch?v=5BeZ_bUcsmQ))

### `SALES-017` — b2b_cold_calling (`PRIMARY`)
- **DON'T:** Do not treat a good script and strong vocal tonality as sufficient on their own for complex, high-ticket B2B cold calling.
- **WHEN:** When designing outbound cold-calling playbooks for high-ticket, complex B2B software deals rather than simple transactional pitches.
- **WHY:** Over-indexing on script copy and tonality overlooks structural outbound variables—territory language, segment hierarchy, gatekeepers, contact enrichment quality, and call timing—that cause calls to fail regardless of delivery.
- **PROOF:** In "29 Minutes of Expert Cold Calling Secrets (B2B & Software Sales) (Part 1)", the speaker rejects sales-guru claims that a script and tonality are all you need, citing external variables in high-ticket complex B2B deals. ([source](https://www.youtube.com/watch?v=5BeZ_bUcsmQ))

### `SALES-018` — b2b_cold_calling (`PRIMARY`)
- **DON'T:** Do not apply aggressive B2C cold-calling scripts and pitch frameworks directly to B2B SMB, mid-market, or enterprise outbound calls.
- **WHEN:** When adapting consumer outbound frameworks (such as direct-to-consumer US insurance scripts) for B2B software or services sales.
- **WHY:** B2C callers speak directly to a single consumer decision maker who tolerates more aggressive one-call pitches, whereas B2B organizations have multi-stakeholder buying structures that reject consumer-style aggression and require segment-tailored communication.
- **PROOF:** "29 Minutes of Expert Cold Calling Secrets (B2B & Software Sales) (Part 2)" contrasts viral US B2C insurance cold-calling pitches with B2B SMB, mid-market, and enterprise calling, warning that B2B requires adapting script and communication style. ([source](https://www.youtube.com/watch?v=5BeZ_bUcsmQ))

### `SALES-019` — b2b_cold_calling (`PRIMARY`)
- **DON'T:** Do not cold-call B2B prospects or C-level executives during the 8:00 a.m. commute or morning focus hours.
- **WHEN:** When scheduling outbound B2B cold-calling blocks instead of targeting the post-lunch window (roughly 1:30–4:00 p.m., adjusted for local lunch hours).
- **WHY:** Prospects guard their morning commute for quiet time and spend mornings in deep focus and priority meetings, so morning calls trigger immediate annoyance and rejection; after lunch, prospects are out of their focus zone, answer more easily, and stay on the phone longer.
- **PROOF:** "29 Minutes of Expert Cold Calling Secrets (B2B & Software Sales) (Part 3)" advises against 8:00 a.m. commute and morning focus calls because prospects get annoyed, recommending 1:30–4:00 p.m. post-lunch slump calling instead. ([source](https://www.youtube.com/watch?v=5BeZ_bUcsmQ))

### `SALES-020` — b2b_pricing_freemium (`PRIMARY`)
- **DON'T:** DO NOT offer a free plan for operational B2B software targeting traditional, non-technical businesses expecting zero-price to accelerate adoption.
- **WHEN:** Selling workflow or operational software to non-tech enterprises where adopting a tool requires internal staff training, workflow changes, and handing over business data.
- **WHY:** Decision-makers perceive free B2B software as an unsupported toy from a fragile '2-person ramen' shop that may vanish with their data while still burning real payroll time to implement; charging substantial license fees buys perceived vendor longevity and support accountability.
- **PROOF:** HN 'SaaS Pricing: Our Big Free Plan Mistake' thread: arihant reported that management at a <50-person film-industry company rejected free tools as risky toys and paid heavily for Ooyala licenses just to upload videos to YouTube because high price implied guaranteed support. ([source](https://news.ycombinator.com/item?id=9798726))

### `SALES-027` — contingency_recruiting_gtm (`PRIMARY`)
- **DON'T:** Do not build a contingency recruiting business assuming that strong inbound technical brand prestige eliminates traditional recruiter matchmaking grind.
- **WHEN:** Operating a placement-fee contingency recruiting startup (Starfighter) that uses CTF challenges and Hacker News visibility to enter big-tech recruiting funnels without cold calling.
- **WHY:** Inbound prestige only bypasses top-of-funnel vendor cold calling; it does not change how client companies qualify candidates internally, forcing the business into the exact same high-rejection 'dialing-for-dollars' matchmaking labor as conventional recruiters.
- **PROOF:** Postmortem by [tptacek] on Starfighter in HN thread 'Ask HN: Was any Starfighter postmortem ever published?'. ([source](https://news.ycombinator.com/item?id=37985450))

### `SALES-030` — developer_plg_evaluation (`PRIMARY`)
- **DON'T:** DO NOT eliminate self-serve evaluation access for developer-facing APIs, nor offer uncapped production capacity when a strictly capped evaluation tier suffices.
- **WHEN:** Selling API-driven B2B infrastructure where technical buyers must test integration compatibility before committing budget.
- **WHY:** Blocking evaluation behind sales friction eliminates you from the buyer's shortlist immediately, whereas capping output duration or volume lets engineers validate integration fit as a sandbox without cannibalizing paid production revenue.
- **PROOF:** HN 'SaaS Pricing: Our Big Free Plan Mistake' thread: RangerScience skipped competitors that could not be easily evaluated and selected Zencoder because its ~5-second capped free encoding tier let them verify API ergonomics without enabling free production use. ([source](https://news.ycombinator.com/item?id=9798726))

### `SALES-031` — early-adopter pricing psychology (`PRIMARY`)
- **DON'T:** Do NOT underprice a superior new product when selling to early adopters.
- **WHEN:** Selling an innovative product to early-stage customers whose primary goal is beating their competition and gaining a performance edge.
- **WHY:** Early adopters are not price-sensitive; an unexpectedly low price signals hidden defects or reputation risk ('why is it too good to be true? what is the catch?'), which lengthens sales cycles and delays traction rather than accelerating it.
- **PROOF:** Kevin Hale, 'Startup Pricing 101 (Part 3)'—warns that early adopters seek competitive edge rather than discounts, so undercharging triggers 'what is the catch?' skepticism and slows sales velocity. ([source](https://www.youtube.com/watch?v=jwXlo9gy_k4))

### `SALES-032` — early_user_acquisition (`PRIMARY`)
- **DON'T:** Do not choose to build a startup solution for a problem where neither you nor anyone you already know experiences the problem.
- **WHEN:** Selecting an initial startup problem and attempting to acquire your first 1 to 5 users (prior to scaling to 100 or 1,000 users).
- **WHY:** While scaling to 100 or 1,000 users requires deep outbound digging, having zero direct or personal access to 1 to 5 initial sufferers leaves you unable to get the product into early hands for immediate feedback.
- **PROOF:** Michael Seibel in "The Biggest Mistakes First-Time Founders Make - Michael Seibel (Part 2)": critiques founders emailing "where do I find my first users" because "you chose a problem where you don't know anyone who has the problem including yourself," whereas your first 1 to 5 users "should come from people you know or you already have identified." ([source](https://www.youtube.com/watch?v=D56QeyyQMLI))

### `SALES-033` — Enterprise API Product-Market Fit (`PRIMARY`)
- **DON'T:** DO NOT ship a strict binary pass/fail B2B identity or compliance API without an authorized human-override ("escape hatch") mechanism for senior-approved exceptions.
- **WHEN:** Selling drop-in KYC, fraud, or identity-verification APIs into high-touch enterprise or VIP service verticals (e.g., luxury travel).
- **WHY:** Unoverridable automated gating prevents the customer's senior leadership from fulfilling legitimate high-trust edge cases when a VIP refuses standard verification, causing deal-blocking operational stalls or abandonment of the API integration.
- **PROOF:** Launch HN: Didit (YC W26) thread (`btown`), detailing travel-industry cases with luxury/celebrity clients where senior parties agreed on a high-trust one-off exception, yet simple API integrations blocked fulfillment due to no override escape hatch. ([source](https://news.ycombinator.com/item?id=47324296))

### `SALES-034` — Enterprise Deal Execution (`PRIMARY`)
- **DON'T:** DO NOT push a rigid, vendor-authored step-by-step buying plan onto an enterprise prospect early in the sales cycle before co-discovering their organization-specific procurement path.
- **WHEN:** Mid-market and enterprise B2B deals where internal champions lack procurement experience and approval workflows differ across every buyer organization.
- **WHY:** Imposing an external vendor checklist prematurely signals self-serving control ("would annoy me") and mismatches the buyer's idiosyncratic internal approval chain; buyers only engage with a close plan when it is collaboratively agreed around aligning vendor resources to their org's real path.
- **PROOF:** Launch HN: Accord (YC W20) feedback (`benjaminwootton`), observing that enterprise buyers often do not know how to buy internally, each large organization's process is unique, and being handed a vendor's step-by-step process too early annoys buyers unless benefits and vendor resource alignment are clear. ([source](https://news.ycombinator.com/item?id=29265591))

### `SALES-035` — Enterprise Procurement & Contract Compliance (`PRIMARY`)
- **DON'T:** DO NOT pool client-specific custom vendor quotes and negotiated offer terms across customers as collective negotiation leverage without auditing client NDA restrictions first.
- **WHEN:** B2B buying intermediaries, procurement networks, or benchmarking platforms aggregating historical enterprise SaaS quotes across multiple clients.
- **WHY:** Enterprise software proposals and custom discount sheets are routinely protected by strict confidentiality/NDA provisions; feeding one client's negotiated terms into a multi-client leverage pool risks putting customers in breach of supplier NDAs and triggering legal/commercial backlash.
- **PROOF:** Launch HN: Vendr (YC S19) thread (`koolba`), questioning whether combining custom offer data across customers to pressure suppliers violates most enterprise customer-vendor NDAs. ([source](https://news.ycombinator.com/item?id=20707194))

### `SALES-036` — Enterprise Security & InfoSec Procurement (`PRIMARY`)
- **DON'T:** DO NOT treat generic compliance certifications (SOC2, ISO27K, HIPAA) as sufficient trust proof when selling infrastructure that ingests sensitive PII or biometric documents to privacy-sensitive enterprise buyers.
- **WHEN:** Enterprise security reviews for KYC/AML, biometric, or identity-data platforms in verticals scarred by historical vendor breaches.
- **WHY:** Standard compliance badges only attest to baseline process controls, not cryptographic isolation or immediate post-check data deletion; sophisticated InfoSec buyers reject paperwork assurances unless backed by storage/code audits verifying ephemeral PII retention and zero internal plaintext access.
- **PROOF:** Launch HN: Didit (YC W26) thread (`rswail`), warning that given prior industry breaches, buyers demand actual code/storage audits beyond ISO27K/HIPAA/SOC2 proving PII is held only ephemerally or encrypted away from internal and law-enforcement access. ([source](https://news.ycombinator.com/item?id=47324296))

### `SALES-037` — Enterprise Technical Qualification (`PRIMARY`)
- **DON'T:** DO NOT pitch GUI/browser automation to enterprise ops buyers without solving target-site anti-bot hostility, UI layout drift, single-execution idempotency, and failure observability.
- **WHEN:** Selling RPA or automated UI-workflow software to enterprise teams automating across third-party web apps or frequently updated GUIs.
- **WHY:** Sites hostile to Selenium/bot traffic block runs and minor UI updates break brittle visual/selector scripts, forcing costly script rewrites; without idempotency ("make sure it only happens once") and automated failure alerts, buyers risk silent data loss or duplicated transactions.
- **PROOF:** Launch HN: ElectroNeek (YC W20) thread (`charlesdaniels`), citing SikuliX GUI script breakage whenever UI layouts/colors/icons changed and flagging bot-hostile sites, once-only execution guarantees, and error notification gaps. ([source](https://news.ycombinator.com/item?id=23770214))

### `SALES-038` — enterprise-custom-scoping (`PRIMARY`)
- **DON'T:** DO NOT build bespoke one-off features solely to win a single customer unless the capability generalizes to other buyers and commands higher pricing.
- **WHEN:** Early-stage B2B founder-led sales when a prospect demands custom functionality as a condition to sign.
- **WHY:** Single-tenant custom work drains scarce engineering capacity without creating repeatable market leverage; only features with multi-account applicability priced above standard tiers convert deal concessions into a durable product differentiator.
- **PROOF:** HN user katzgrau (scaling an indie B2B company from 0 to 15 employees), distinguishing unscalable one-off custom builds from generalizable roadmap requests sold at a price premium. ([source](https://news.ycombinator.com/item?id=25210644))

### `SALES-039` — enterprise_adoption_and_trust (`PRIMARY`)
- **DON'T:** DO NOT force enterprise buyers onto a vendor-hosted cloud control plane for core operational infrastructure without offering a self-hosted option first.
- **WHEN:** B2B infrastructure startups selling tools that underpin all company operations (such as intercepting production AWS CLI commands) to enterprise buyers.
- **WHY:** Enterprises are wary of handing over operational control to an external vendor up front, blocking initial sales; offering self-hosted gets the product in the door, after which enterprises willingly pay more for a hosted cloud version once they experience running it themselves.
- **PROOF:** HN Launch critique of Runops (YC W21) by 0xbadcafebee advising a self-hosted Enterprise release before expecting hosted-cloud adoption. ([source](https://news.ycombinator.com/item?id=26385434))

### `SALES-040` — enterprise_billing_ops (`PRIMARY`)
- **DON'T:** NEVER administer contractual minimum commitments or compliance workflows as an opaque black box with shifting, undefined document demands.
- **WHEN:** Enforcing financial commitments, onboarding reviews, or business-critical account obligations on B2B customers.
- **WHY:** Responding to customer clarification requests with undefined, moving requirements signals absent leadership accountability around critical processes, destroying counterparty trust and triggering permanent churn and public reputational backlash.
- **PROOF:** Tell HN: Beware Stripe's 'Minimum Fee Commitment' thread, where customer throwawaaarrgh detailed support exchanges shifting from 'Send us X' to 'Send us Y' without defining X, concluding they will never again be a customer of a company operating that way. ([source](https://news.ycombinator.com/item?id=35809687))

### `SALES-041` — enterprise_channel_sales (`PRIMARY`)
- **DON'T:** Do not prioritize end-user feature requests over the operational and selling needs of your distribution channel partner when selling through a channel.
- **WHEN:** Operating an enterprise B2B go-to-market where sales depend on an intermediary channel or reseller rather than purely direct end-user adoption.
- **WHY:** In a channel-led architecture, the channel partner—not the end user—is your actual customer and gatekeeper; if the channel's structural needs go unmet, the channel will not sell the product regardless of how many end-user features you build.
- **PROOF:** Comment by [gumby] in HN thread 'Ask HN: Important nonobvious startup/business lessons you've learned?'. ([source](https://news.ycombinator.com/item?id=31312820))

### `SALES-042` — enterprise_outbound (`PRIMARY`)
- **DON'T:** Do not attempt or expect to reach the CEO or ultimate department decision maker directly on your first cold call in multi-million-dollar enterprise deals.
- **WHEN:** When cold-calling large enterprise accounts for multi-million-dollar software deals rather than small tech startups.
- **WHY:** Large enterprises insulate final department buyers behind layers of gatekeepers, and you often cannot even identify the exact decision maker until you first navigate and persuade several gatekeepers.
- **PROOF:** "29 Minutes of Expert Cold Calling Secrets (B2B & Software Sales) (Part 2)" explains that unlike small tech firms where a co-founder is reachable, enterprise deals shield the ultimate buyer behind multiple gatekeepers you must persuade first. ([source](https://www.youtube.com/watch?v=5BeZ_bUcsmQ))

### `SALES-043` — enterprise_sales_positioning (`PRIMARY`)
- **DON'T:** NEVER pitch your B2B infrastructure product by highlighting how badly your team failed when building the same system at a previous employer.
- **WHEN:** Launching or pitching mission-critical B2B infrastructure (such as metered billing) to skeptical technical buyers evaluating vendor engineering competence.
- **WHY:** Using your own past implementation disasters to prove a problem is hard signals engineering incompetence rather than domain mastery; buyers infer you cannot reliably execute the system and refuse to entrust revenue-critical workflows to you.
- **PROOF:** Launch HN: Paigo (YC S22) thread, where commenter saurik critiqued the founders' framing that their prior internal billing system undercharged a client by millions of dollars, noting it undermines confidence rather than encouraging prospects to outsource billing to them. ([source](https://news.ycombinator.com/item?id=33333584))

### `SALES-044` — enterprise_security_gtm (`PRIMARY`)
- **DON'T:** DO NOT sell enterprise Kubernetes or infrastructure governance tools exclusively as client-side or CI/CD CLIs that lack in-cluster admission enforcement.
- **WHEN:** Selling policy-as-code or security compliance products to enterprise platform teams whose developers have direct cluster access or run operators that dynamically spawn resources.
- **WHY:** Platform teams cannot rely on voluntary developer compliance or CI/CD-only gates when direct cluster access and Kubernetes operators create resources outside the pipeline, leaving an unclosed enforcement gap that invalidates the governance promise.
- **PROOF:** Show HN: Datree (YC W20) thread, where infrastructure practitioner mr_moose contrasted Datree's dev-side CLI/CI model against in-cluster admission controllers OPA Gatekeeper and Kyverno. ([source](https://news.ycombinator.com/item?id=28918850))

### `SALES-045` — Founder-Led Outbound Sales (`PRIMARY`)
- **DON'T:** DO NOT copy mainstream professional sales book playbooks verbatim into early-stage founder-led B2B outbound without adapting for technical buyers and the absence of a marketing org.
- **WHEN:** Technical founders running outbound sales for an early-stage B2B product prior to hiring non-technical AEs/SDRs or building an inbound marketing team.
- **WHY:** Standard sales playbooks assume non-technical reps supported by marketing-sourced lead pipelines and org-specific enablement; executing those tactics without that org infrastructure produces low-credibility, misaligned outreach.
- **PROOF:** Ask HN: Resources to get better at outbound sales? (`jppope`), noting from experience in both sales and software engineering that mainstream sales literature targets non-technical career reps backed by marketing orgs and is largely non-applicable to founders. ([source](https://news.ycombinator.com/item?id=46346648))

### `SALES-046` — founder-led-sales (`PRIMARY`)
- **DON'T:** DO NOT treat "solving your own problem" as proof of B2B willingness to pay when your target buyers share your engineering skills or belong to a wholly different profession.
- **WHEN:** Technical founders skipping external customer discovery because they built the product for themselves first.
- **WHY:** If you had the in-house skills to build the fix yourself, peer prospects can build it in-house too rather than buying; if prospects belong to a different domain, using yourself as a proxy deceives you about their actual workflows and perceived needs.
- **PROOF:** HN user gumby in "Tips for Founders Doing Sales", warning against programmers assuming peer devs will buy what they built or assuming doctors think like programmers. ([source](https://news.ycombinator.com/item?id=25210644))

### `SALES-047` — founder_led_sales_avoidance (`PRIMARY`)
- **DON'T:** Do NOT pivot away from a product the moment building finishes and customer sales begin.
- **WHEN:** Transitioning a newly built startup product from engineering into customer acquisition and sales.
- **WHY:** Pivoting at the sales gate acts as a recurring avoidance mechanism to escape the discomfort of selling, guaranteeing that no product is ever carried far enough into the market to test real demand.
- **PROOF:** Dalton Caldwell (Y Combinator partner), "All About Pivoting", warning against founders who build a product and repeatedly pivot as soon as it reaches sales time in order to dodge hard selling work. ([source](https://www.youtube.com/watch?v=8pNxKX1SUGE))

### `SALES-049` — initial_customer_discovery (`PRIMARY`)
- **DON'T:** Do not build a startup product for a problem if you neither suffer from it yourself nor can name your first 1 to 5 users from people you already know or have identified.
- **WHEN:** Committing to a startup problem and preparing initial outbound outreach prior to seeking scale channels for users 100 or 1,000.
- **WHY:** Having zero accessible prospects for your first 1–5 users indicates you lack real domain grounding and direct feedback access, stalling early customer discovery before scalable acquisition even becomes relevant.
- **PROOF:** Michael Seibel (YC) talk "The Biggest Mistakes First-Time Founders Make": Seibel notes founders frequently email asking where to find their first users, exposing that they chose a problem where they know zero people who actually have it—even though users 1–5 should come directly from personal contacts or pre-identified prospects. ([source](https://www.youtube.com/watch?v=D56QeyyQMLI))

### `SALES-054` — marketplace_price_transparency (`PRIMARY`)
- **DON'T:** DO NOT display consult-only quotes under a full-procedure search label while burying the exclusion inside an expandable price breakdown.
- **WHEN:** Presenting multi-component service quotes in a B2B/B2C price-transparency marketplace where low-end entries omit the core deliverable.
- **WHY:** Mixing partial-scope quotes alongside all-in quotes under a single service header creates deceptive price dispersion; buyers experience hidden exclusions as a bait-and-switch, destroying trust in a brand premised on eliminating surprise bills.
- **PROOF:** Launch HN: Certainly Health (YC S23) thread, where haldujai reported searching for 'colonoscopy' and seeing cheaper listed quotes that excluded the actual procedure and covered only a consultation upon expanding the breakdown. ([source](https://news.ycombinator.com/item?id=36970135))

### `SALES-055` — outbound_data_ops (`PRIMARY`)
- **DON'T:** Do not standardize on a single contact-enrichment vendor across all geographic regions without benchmarking phone-number coverage per territory.
- **WHEN:** When sourcing B2B cold-calling phone numbers across distinct geographies such as EU countries (e.g., Germany, Italy) and the US.
- **WHY:** Enrichment coverage varies sharply by country; relying on a single vendor with weak coverage in your target region feeds wrong or missing contacts into the dialer, causing reps to waste dials on the wrong people.
- **PROOF:** "29 Minutes of Expert Cold Calling Secrets (B2B & Software Sales) (Part 3)" cautions that a tool strong for German and Italian company numbers can perform poorly for the US, recommending testing multiple tools until one clicks for your exact territory. ([source](https://www.youtube.com/watch?v=5BeZ_bUcsmQ))

### `SALES-056` — price experimentation & tiering (`PRIMARY`)
- **DON'T:** Do NOT guess a single static price from theoretical demand curves without running an empirical price-point test table (Price, Conversion Rate, Sales Volume, Revenue), and do NOT leave margin-positive lower-price segments uncaptured once optimal pricing is found.
- **WHEN:** Optimizing monetization once a startup has enough traffic or sales attempts to test discrete price points.
- **WHY:** Without testing concrete price points against conversion, volume, and revenue, teams miss the true revenue-maximizing price; keeping only one price point then forfeits margin-positive lower-willingness-to-pay demand that tiered or discount structures could monetize.
- **PROOF:** Kevin Hale, 'Startup Pricing 101 (Part 3)'—shows the 4-column price-optimization table used with YC companies and notes that profitable lower-price zones are lost opportunities unless captured via tiered or discount pricing. ([source](https://www.youtube.com/watch?v=jwXlo9gy_k4))

### `SALES-057` — Pricing Anchoring & ROI Framing (`PRIMARY`)
- **DON'T:** NEVER anchor a B2B service's pricing-page comparison against retail consumer unit prices when your target commercial buyers actually use discounted bulk/wholesale rates.
- **WHEN:** Constructing pricing pages and ROI calculators for B2B marketing, logistics, or volume-workflow tools competing against established commercial bulk channels.
- **WHY:** Commercial buyers benchmark against actual wholesale alternatives rather than retail consumer rates; anchoring on inflated retail figures exposes the unfavorable unit-cost spread, triggers "misleading advertising" pushback, and destroys buyer trust.
- **PROOF:** Show HN: PostalAgent thread (`rafram`), calling out misleading pricing that anchored against a 56-cent retail USPS postcard stamp when mass-mailing businesses pay 22 cents via USPS Every Door Direct Mail (EDDM), leaving an unfavorable 53-cent spread. ([source](https://news.ycombinator.com/item?id=41767690))

### `SALES-058` — Pricing Models & Incentive Alignment (`PRIMARY`)
- **DON'T:** NEVER monetize a B2B cost-reduction or SaaS-procurement service solely via a flat recurring monthly SaaS subscription without offering a low/zero-upfront savings-contingent fee option.
- **WHEN:** Selling B2B spend-management, procurement-as-a-service, or SaaS cost-optimization offerings to buyers experiencing SaaS bloat.
- **WHY:** Demanding a fixed recurring SaaS fee to reduce recurring SaaS spend creates an immediate framing contradiction and misaligned incentives; buyers doubt net ROI when the vendor guarantees its own recurring revenue regardless of negotiated savings.
- **PROOF:** Launch HN: Vendr (YC S19) thread (`ghego1`), highlighting the irony of requiring a monthly SaaS subscription to cure SaaS purchasing pain and recommending a small/zero upfront fee paired with a cut of realized client savings. ([source](https://news.ycombinator.com/item?id=20707194))

### `SALES-059` — pricing_psychology (`PRIMARY`)
- **DON'T:** Do not anchor B2B service pricing or paid ad-spend limits to your own personal income intuition or internal cost of performing the work ("selling out of your own wallet").
- **WHEN:** When founders from modest backgrounds set B2B service prices or manage client ad budgets above personal psychological thresholds (e.g., >$1,000/day).
- **WHY:** Personal willingness to pay is distorted by both your background and the fact that you already possess the technical skill; businesses lacking that skill value the outcome (leads and cash flow) far higher than your internal sense of "a lot of money," capping agency revenue and cash flow.
- **PROOF:** Alex Hormozi ('What Agencies Get Wrong About Pricing'): Hormozi diagnoses the $2M/yr agency founder's reluctance to raise retainers or scale ad spend past $1,000/day as "selling out of your own wallet" from a modest suburban background—analogous to a mechanic refusing to pay anyone to change their own oil while non-mechanics with broken cars gladly pay far more. ([source](https://www.youtube.com/watch?v=KyKUym0Ezhw))

### `SALES-061` — product-demo-positioning (`PRIMARY`)
- **DON'T:** DO NOT market a live-call B2B sales tool with an overly scripted short demo that hides real-call UX mechanics while pitching three separate product lines at once.
- **WHEN:** Launching an early-stage B2B sales workflow tool to discerning buyers evaluating live-call ergonomics and core value.
- **WHY:** Real sales calls are messy rather than scripted; hiding how the tool affects eye-to-eye contact or meeting presence leaves primary adoption objections unanswered, while splitting positioning across three products dilutes clarity before one workflow wins trust.
- **PROOF:** HN user lightbulbish reviewing Launch HN: Nomi (YC X25), flagging that its 15-second scripted demo omitted eye-contact and bot-vs-app UX while its investors page fragmented across transcription, live call copilot, and training. ([source](https://news.ycombinator.com/item?id=44098706))

### `SALES-064` — Public-Sector & Non-Technical Procurement (`PRIMARY`)
- **DON'T:** DO NOT expect superior engineering or product quality alone to win public-sector or government B2B contracts when selling directly to non-technical procurement buyers without a technically knowledgeable intermediary.
- **WHEN:** Engineering-led software vendors competing against entrenched legacy incumbents in government or non-technical enterprise procurement cycles.
- **WHY:** Non-technical buyers cannot verify underlying architecture or support quality and disproportionately award deals to incumbents with heavy marketing spend and polished sales tactics; without a technical middleman to translate product superiority, better engineering loses to louder marketing.
- **PROOF:** Launch HN: Vendr (YC S19) thread (`Benjammer`), recounting years selling government/law-enforcement software where non-technical clients fell for marketing/sales tactics from legacy vendors with large marketing budgets and weak engineering support. ([source](https://news.ycombinator.com/item?id=20707194))

### `SALES-065` — regulated_vertical_sales (`PRIMARY`)
- **DON'T:** DO NOT pitch automated AI data extraction to finance-sector buyers if outputs require manual number-by-number auditing or table reformatting.
- **WHEN:** Selling AI document-to-table automation into financial workflows with low error tolerance and strict data-security standards.
- **WHY:** In high-accuracy finance workflows, if analysts must manually verify every cell and fix table formatting to trust the output, the audit overhead wipes out the promised time savings and blocks procurement alongside security concerns.
- **PROOF:** Launch HN: Midship (YC S24) thread, where misstercool highlighted finance-sector barriers around strict privacy/security requirements and buyers' unwillingness to manually audit extracted tables for accuracy and exact formatting. ([source](https://news.ycombinator.com/item?id=42066500))

### `SALES-067` — SaaS growth levers & monetization (`PRIMARY`)
- **DON'T:** Do NOT allocate almost all growth effort to customer acquisition ('more logos') while avoiding pricing optimization out of fear of losing existing customers.
- **WHEN:** Scaling a SaaS startup and choosing where to invest marginal engineering, product, and go-to-market resources among acquisition, retention, and monetization.
- **WHY:** Pricing has roughly double the leverage of retention and far higher leverage than acquisition per unit of effort; starving pricing leaves the highest-return growth multiplier untouched and forces overspending on acquisition with unoptimized unit economics.
- **PROOF:** Kevin Hale, 'Startup Pricing 101 (Part 1)'—cites a survey of 500+ SaaS companies showing 1% extra effort yields ~3.32% return on acquisition and ~6.7% on retention, while pricing optimization produces the largest return. ([source](https://www.youtube.com/watch?v=jwXlo9gy_k4))

### `SALES-068` — SaaS Packaging & Competitive Positioning (`PRIMARY`)
- **DON'T:** NEVER position and price a vertical B2B sales-enablement SaaS purely on workflow/checklist tracking without bundling proprietary domain playbooks and expert guidance.
- **WHEN:** Selling specialized sales-onboarding or deal-collaboration software to B2B companies that already possess in-house sales expertise and horizontal work-management tools (e.g., Asana).
- **WHY:** Buyers compare per-seat TCO and integration breadth against existing horizontal suites; generic task/collaboration workflows are trivially replicated inside tools the buyer already pays for, eliminating willingness to pay for another siloed seat license.
- **PROOF:** Launch HN: Accord (YC W20) feedback (`ablekh`), noting that pure workflow/task-tracking functionality is easily re-implemented in Asana at lower long-term per-seat cost and fewer integration limits unless anchored by bundled B2B sales playbooks and on-demand expert help. ([source](https://news.ycombinator.com/item?id=29265591))

### `SALES-069` — saas_pricing_commitments (`PRIMARY`)
- **DON'T:** NEVER promise 'free forever' in SaaS pricing tiers or marketing copy.
- **WHEN:** Designing pricing pages and tier guarantees for an early-stage SaaS product before long-run marginal support and infrastructure costs are known.
- **WHY:** Founders cannot predict multi-year cost structures or business viability; an unconditional 'free forever' pledge either locks you into negative-margin support obligations or forces a trust-destroying pricing reversal when the tier becomes unsustainable.
- **PROOF:** HN 'SaaS Pricing: Our Big Free Plan Mistake' thread, where m_fayer warned against 'free forever' hubris and simonswords82 noted 37signals publicly regretted ever introducing a free plan for their apps. ([source](https://news.ycombinator.com/item?id=9798726))

### `SALES-070` — sales-tooling-adoption (`PRIMARY`)
- **DON'T:** DO NOT deploy real-time mid-call AI prompting without proving low cognitive distraction on messy/accented outbound calls and integrating CRM deal context.
- **WHEN:** Selling AI call copilots into enterprise outbound or account-executive teams running live prospect conversations.
- **WHY:** Live mid-call whispers compete for the rep's working memory during unpredictable, accented conversations, causing reps to ignore them; meanwhile, enterprise managers reject isolated call tools that lack Salesforce account, email, and pipeline integration.
- **PROOF:** HN users lzy and kjellsbells on Launch HN: Nomi (YC X25), noting reps tune out distracting live suggestions on unstructured/accented calls and enterprise buyers expect Salesforce/deal-aware context like Gong and Clari. ([source](https://news.ycombinator.com/item?id=44098706))

### `SALES-072` — security_and_vendor_trust (`PRIMARY`)
- **DON'T:** DO NOT market a vendor-hosted Privileged Access Management (PAM) proxy to fintech or security-sensitive organizations without visible compliance certifications.
- **WHEN:** Security or operations vendors asking customers to proxy privileged environment access through vendor-hosted infrastructure.
- **WHY:** Proxying privileged production access exposes customers to severe security and compliance risk; absent verifiable compliance certifications, regulated buyers like fintechs have no rational basis to trust the vendor.
- **PROOF:** HN Launch feedback on Runops (YC W21) by candiddevmike challenging how fintech customers can trust a hosted PAM proxy with no listed compliance certifications. ([source](https://news.ycombinator.com/item?id=26385434))

### `SALES-073` — strategic-licensing-ma (`PRIMARY`)
- **DON'T:** DO NOT rely on an internal "firewall" promise to retain competing enterprise licensees when a major downstream customer acquires a neutral upstream platform or IP licensor.
- **WHEN:** An upstream horizontal IP or infrastructure vendor serving competing downstream ecosystems is sold to one of its major customers.
- **WHY:** Internal firewalls lack credible third-party enforcement, leaving the acquirer structurally incentivized to steer the roadmap toward its own wider business; rival licensees immediately hedge by funding competing open/alternative ecosystems while regulators scrutinize the vertical foreclosure risk.
- **PROOF:** HN analysis (klelatti, awalton) on Arm's proposed sale to Nvidia, warning that rival core builders immediately view RISC-V/SiFive hedging as prudent and UK government intervention becomes likely. ([source](https://news.ycombinator.com/item?id=24173539))

### `SALES-074` — Technical Enterprise Positioning (`PRIMARY`)
- **DON'T:** DO NOT sell a "simplified" self-hosted B2B developer platform built atop an equally complex orchestrator (e.g., Kubernetes) if failures or customizations still force the buyer to debug or extend the underlying layer.
- **WHEN:** Pitching self-hosted PaaS or developer infrastructure ("open-source Heroku") to experienced cloud-infrastructure buyers evaluating operational overhead.
- **WHY:** Stacking a complex abstraction on top of an already complex substrate compounds failure surface without proportional runtime upside; once a bug or customization forces the buyer's engineers into Kubernetes internals anyway, the "stripped-down simplicity" value proposition collapses.
- **PROOF:** Launch HN: Porter (YC S20) thread (`0xbadcafebee`), contrasting Kubernetes-backed PaaS offerings against stripped-down tools like Drone.io because enterprise infra buyers do not want to dive into Kubernetes to debug bugs or add functionality. ([source](https://news.ycombinator.com/item?id=26993421))

### `SALES-075` — territory_outbound (`PRIMARY`)
- **DON'T:** Do not cold-call traditional SMBs, mid-market companies, or enterprises in English when selling into non-English-speaking local territories.
- **WHEN:** When prospecting traditional regional organizations (SMB, mid-market, or enterprise) rather than borderless digital-native startups and scaleups.
- **WHY:** While digital-native tech firms operate in English across borders, traditional local businesses expect native-language communication in their territory, causing non-native English cold calls to hit immediate resistance.
- **PROOF:** "29 Minutes of Expert Cold Calling Secrets (B2B & Software Sales) (Part 2)" notes English suffices for borderless digital-native startups/scaleups, whereas traditional SMB/mid-market/enterprise buyers require German in Germany, Portuguese in Portugal, and Italian in Italy. ([source](https://www.youtube.com/watch?v=5BeZ_bUcsmQ))

### `SALES-076` — tiered_pricing_architecture (`PRIMARY`)
- **DON'T:** Do not apply decreasing percentage-of-ad-spend fee tiers retroactively across earlier spend brackets.
- **WHEN:** When designing volume-discounted percentage-of-ad-spend agency pricing tiers across spend watermarks (e.g., $20K, $100K, $200K/month).
- **WHY:** Making a lower top-tier percentage retroactive cannibalizes revenue earned on lower brackets whenever a client crosses a watermark; keeping each lower percentage strictly marginal preserves high-margin incremental revenue ("just clicking buttons") while exploiting survivorship bias so prospects focus on the tiny top-tier rate.
- **PROOF:** Alex Hormozi ('What Agencies Get Wrong About Pricing'): Hormozi structures ad-spend scaling with marginal brackets (e.g., $6,000 base up to $20K spend, +5% on $20K–$100K, +2.5% on $100K–$200K) where the 2.5% rate only applies to incremental spend above $100K and adds on top rather than reducing fees on prior tiers. ([source](https://www.youtube.com/watch?v=KyKUym0Ezhw))

### `SALES-077` — traditional_buyer_collateral (`PRIMARY`)
- **DON'T:** NEVER lead above the fold with investor logos as your primary social proof ahead of product mechanics and peer customer testimonials when selling to traditional industrial buyers.
- **WHEN:** Marketing or pitching B2B software to conservative, non-Silicon-Valley verticals such as construction engineers, general contractors, and facilities owners.
- **WHY:** Traditional domain buyers are indifferent or actively distrustful of venture-capital signaling; prioritizing investor pedigree over concrete domain workflows and peer testimonials triggers skepticism of tech hype rather than credibility.
- **PROOF:** Launch HN: InspectMind (YC W24) thread, where BoorishBears flagged that leading with investor names above the fold alienates construction-industry buyers while pushing product explanations and actual testimonials below the fold. ([source](https://news.ycombinator.com/item?id=46219386))

### `SALES-078` — value-based pricing & unit margins (`PRIMARY`)
- **DON'T:** Do NOT set arbitrary startup prices without quantifying your true costs and how customers value the problem, and do NOT default to undercharging.
- **WHEN:** Establishing initial pricing for an early-stage startup attempting value-based pricing without cost and customer-value clarity.
- **WHY:** Underestimating delivery costs while pricing too low shrinks gross margins below what is required to fund customer acquisition, trapping the startup in negative or non-scalable unit economics while failing to communicate or capture product value.
- **PROOF:** Kevin Hale, 'Startup Pricing 101 (Part 2)'—identifies 'consistently undercharging' and underestimating costs so margins fail to cover acquisition as the #1 pricing mistake YC gives startups advice to fix. ([source](https://www.youtube.com/watch?v=jwXlo9gy_k4))

### `SALES-079` — variable_scope_pricing (`PRIMARY`)
- **DON'T:** NEVER offer open-ended 'Price Protection' guarantees that absorb direct liability for unquoted add-ons on variable-scope, multi-provider services.
- **WHEN:** Guaranteeing fixed upfront prices for complex services (such as outpatient procedures or surgeries) whose diagnostic and treatment steps unfold probabilistically during execution.
- **WHY:** Providers often cannot determine all required interventions or billing codes until a procedure is underway; when an intermediary guarantees a capped price and assumes direct out-of-pocket liability for unlisted codes, normal clinical variance converts directly into uncapped financial losses at scale.
- **PROOF:** Launch HN: Certainly Health (YC S23) thread: physician haldujai noted surgical/procedural uncertainty creates direct liability for unlisted services under Price Protection, while arnonejoe's YC S2014 interviewee openhospital.com folded after 18 months because surgical care spans 12+ CPT codes and multiple providers. ([source](https://news.ycombinator.com/item?id=36970135))

### `SALES-095` — competitive_discount_pricing (`PRIMARY`)
- **DON'T:** DO NOT escalate personalized price cuts or discount coupons in a competitive price war without inferring latent rival strategies and buyer willingness-to-pay.
- **WHEN:** When competing as an online market maker or seller deploying personalized discounts and coupons under incomplete visibility into rivals and buyers.
- **WHY:** Because an internet price war is a stochastic game with imperfect and incomplete information, heavy coupon spending without inferring latent competitor policies and customer willingness-to-pay burns margin without improving market share.
- **PROOF:** Latent Dirichlet Allocation for Internet Price War (stochastic game formalization and real-business dataset validation demonstrating blind coupon spend fails to expand market share). ([source](http://arxiv.org/abs/1808.07621v1))

### `SALES-098` — ab_test_shrinkage (`PRIMARY`)
- **DON'T:** DO NOT apply uniform empirical Bayes shrinkage across all experiments when debiasing launch-selected A/B test lifts in heterogeneous test portfolios.
- **WHEN:** When correcting selection bias across high-throughput A/B experimentation platforms whose tests vary in variance, sample characteristics, and underlying priors.
- **WHY:** Uniform shrinkage ignores experiment-specific features and breaks down under prior misspecification, yielding worse bias reduction and miscalibrated interval coverage than local experiment-specific shrinkage factors.
- **PROOF:** Breaking the Winner's Curse with Bayesian Hybrid Shrinkage (simulations and real-world evaluations at Meta Platforms showing uniform EB fails under prior misspecification vs local shrinkage). ([source](http://arxiv.org/abs/2603.12867v1))

### `SALES-101` — llm_upgrade_budgeting (`PRIMARY`)
- **DON'T:** DO NOT discard cached selection-panel scores to run a fresh half-budget audit when certifying whether a child update improves on a selected parent model.
- **WHEN:** When operating under a fixed decoding or verification budget to audit a follow-up prompt or checkpoint against a parent chosen on that validation panel.
- **WHY:** Because parent optimism from the winner's curse enters the child-minus-parent difference negatively, reusing cached parent scores naturally suppresses false upgrades; discarding them forfeits up to half the paired sample, degrading power on borderline updates and wasting budget on regressions.
- **PROOF:** When the Winner's Curse Protects: Exact Update Audits After LLM Model Selection (panel reuse supplies up to 2x paired samples, beats calibrated fresh audits on power-limited updates, and skips >70% budget on degrading updates). ([source](http://arxiv.org/abs/2611.41071v1))

### `SALES-102` — multi_agent_negotiation (`PRIMARY`)
- **DON'T:** NEVER run multi-turn, multi-party LLM negotiation simulations without equipping agents with a structured running memory of the bargaining state.
- **WHEN:** When simulating multi-party, multi-turn deal negotiations where unresolved issues escalate to an authority or walk-away fallback.
- **WHY:** Without structured memory, LLM negotiators fail to converge regardless of whether reasoning mode is enabled or disabled, causing 314 of 315 simulated bargaining sessions to stall until external authority intervention.
- **PROOF:** Diversity Without Fidelity: A Solver-Sampler Mismatch in Multi-Agent LLM Negotiation Simulation (314 of 315 five-agent, 15-turn negotiation runs without structured memory failed to reach agreement). ([source](http://arxiv.org/abs/2604.11840v3))

### `SALES-104` — llm_negotiation_scratchpad (`PRIMARY`)
- **DON'T:** DO NOT substitute pre-written summary notes for agent-authored running notes when trying to stabilize multi-turn LLM negotiation state.
- **WHEN:** When attempting to cure multi-party LLM bargaining deadlock by injecting external state summaries into agent prompts instead of agent-generated notes.
- **WHY:** Under identical bargaining rules, forcing agents to write their own short running notes turns agreement into the norm, whereas supplying the exact same notes ready-made in context produces zero improvement over memoryless deadlock.
- **PROOF:** Diversity Without Fidelity: A Solver-Sampler Mismatch in Multi-Agent LLM Negotiation Simulation (self-written running notes make agreement the norm, whereas supplying identical notes ready-made changes nothing). ([source](http://arxiv.org/abs/2604.11840v3))

### `SALES-120` — early_price_anchoring (`PRIMARY`)
- **DON'T:** DO NOT state a specific target price or historical rate during initial discovery before the buyer is invested in your fit.
- **WHEN:** Early-stage discovery or qualification calls when a buyer asks for exact pricing or rate expectations before buying into value.
- **WHY:** Naming an exact figure before establishing differentiated fit turns your number into a hard ceiling that can only be negotiated downward, whereas forcing the buyer to name their budget first creates a floor that can only move upward; early qualification should use only a walk-away ballpark to filter out dead-end budgets.
- **PROOF:** Workplace.SE "Does the first person to mention a number in a salary negotiation lose?" (20-year contractor practitioner dissection, +258 votes): once you give a specific number, "it can only go down," whereas making the counterparty state their offer first means "it can only go up." ([source](https://workplace.stackexchange.com/questions/183/does-the-first-person-to-mention-a-number-in-a-salary-negotiation-lose))

### `SALES-123` — bad_faith_counter_offers (`PRIMARY`)
- **DON'T:** DO NOT accept a last-minute price match from an incumbent buyer who previously claimed you were capped out or unqualified for more.
- **WHEN:** When you present a significantly higher competing offer and the incumbent buyer suddenly reverses prior "top of band" denials.
- **WHY:** An instant reversal after repeatedly claiming zero budget or insufficient qualifications proves the earlier cap was bad-faith anchoring rather than a true constraint, locking you into a relationship where fair pricing requires constant threats of defection.
- **PROOF:** Workplace.SE "Ways to respond when HR says your market salary range research isn't correct?" (+371 answer): manager repeatedly claimed the employee lacked credentials and was at the top of the pay band, then texted back in one minute to match a 50% higher outside offer. ([source](https://workplace.stackexchange.com/questions/123968/ways-to-respond-when-hr-says-your-market-salary-range-research-isnt-correct))

### `SALES-124` — buyer_formula_objections (`PRIMARY`)
- **DON'T:** NEVER argue against or try to audit a buyer's opaque internal "pricing formula" or standardized compensation rubric during a deal.
- **WHEN:** When procurement or HR cites a proprietary formula, level grid, or survey benchmark to defend a below-target offer.
- **WHY:** Debating their internal methodology surrenders frame control and traps you into arguing for an exception inside black-box rules; if the formula is truly rigid it will not change for your logic, and if they want the deal they will quietly adjust their subjective input scores to reach your walk-away price.
- **PROOF:** Workplace.SE "The mysterious salary formula" (+267 answer): advises "Don't try to argue with their reasoning," noting that if they genuinely want the deal they can make you fit their "formula" simply by tweaking their subjective assessments of the inputs. ([source](https://workplace.stackexchange.com/questions/90229/the-mysterious-salary-formula))

### `SALES-127` — invoicing_and_scope_discipline (`PRIMARY`)
- **DON'T:** DO NOT omit delivered hours or extra labor from a client invoice as an unmentioned goodwill discount.
- **WHEN:** When invoicing time-and-materials or milestone delivery where actual hours worked exceed the initial estimate.
- **WHY:** Silently eating unbilled hours gives away margin without creating recorded reciprocity, anchors the buyer to an artificially low effort-to-cost baseline, and provides zero protection against aggressive rate-cut demands on the next invoice cycle.
- **PROOF:** Workplace.SE "Client wants to reduce hourly rate at the start of a new project" (+303 answer / +115 question): freelancer worked 53 hours, billed 43 without a contract, and the client immediately sought to cut the $20/hr rate in half. ([source](https://workplace.stackexchange.com/questions/95022/client-wants-to-reduce-hourly-rate-at-the-start-of-a-new-project))

### `SALES-128` — discounting_and_rate_defense (`PRIMARY`)
- **DON'T:** DO NOT accept a client's "budget problems" mid-project rate cut (e.g., halving hourly rate for 3 months) for identical deliverables.
- **WHEN:** When a satisfied client demands a steep temporary discount citing budget constraints without reducing scope or value delivered.
- **WHY:** Your delivery value has not declined; conceding to manufactured budget pressure without removing corresponding scope proves your margin is elastic and trains the client to extract recurring discounts through future budget claims.
- **PROOF:** Workplace.SE "Client wants to reduce hourly rate at the start of a new project" (+303 answer): identifies "budget problems" as a pure negotiating tactic and warns "if you bend once, they'll know that you can be bent again in the future." ([source](https://workplace.stackexchange.com/questions/95022/client-wants-to-reduce-hourly-rate-at-the-start-of-a-new-project))

### `SALES-129` — historical_price_disclosure (`PRIMARY`)
- **DON'T:** NEVER disclose—and especially never inflate—your current compensation or historical cost floor during price discovery, nor submit pay stubs as proof.
- **WHEN:** When a buyer or recruiter asks for your prior rate/salary or demands historical pay sheets to anchor a new offer.
- **WHY:** Historical compensation is used solely to probe "how low you will go" rather than what the new scope is worth; inflating that number creates a documentary verification trap if they demand proof, while debating the request cedes frame control instead of flatly refusing and restricting talks to ask vs. offer.
- **PROOF:** Workplace.SE "Falsely claimed current salary higher than actual in an interview and now I'm being asked for a salary sheet" (+229 answer): candidate inflated historical pay, got trapped by a pay-stub verification demand, and top answer advises flat refusal ("no I will not give you my pay sheet"). ([source](https://workplace.stackexchange.com/questions/94865/falsely-claimed-current-salary-higher-than-actual-in-an-interview-and-now-im-be))

### `SALES-130` — upsell_and_tier_economics (`PRIMARY`)
- **DON'T:** DO NOT accept a nominal tier upgrade or expanded responsibility package whose net cash economics decrease due to lost variable pay.
- **WHEN:** When a counterparty pitches a higher title or broader scope ("opens new doors") while removing overtime or variable compensation.
- **WHY:** Separating title prestige from total take-home economics masks an effective price cut while codifying expanded duties you may have absorbed informally; additionally, accepting verbal approval from a mid-level manager without HR or upper-management sign-off leaves agreed economics unenforceable.
- **PROOF:** Workplace.SE "I'm being promoted and my salary is going to decrease" (+149 answer / +108 question): eliminating ~10% overtime for a smaller base raise reduced total monthly pay for expanded management duties; answer dismisses "opens new doors" as "hogwash" and stresses getting executive/HR written sign-off. ([source](https://workplace.stackexchange.com/questions/75288/im-being-promoted-and-my-salary-is-going-to-decrease))

### `SALES-131` — bait_and_switch_renegotiation (`PRIMARY`)
- **DON'T:** DO NOT honor original pricing when a counterparty injects previously excluded senior deliverables into scope between signature and start.
- **WHEN:** During the interim after signing an agreement—especially before forfeiting existing revenue—when the buyer adds back excluded scope.
- **WHY:** By expanding the deliverable list after signature, the counterparty has already unilaterally reopened the contract; feeling obligated to honor your original price while they rewrite their side enables a deliberate bait-and-switch, particularly once your outside fallback has been terminated.
- **PROOF:** Workplace.SE "Accepted offer letter, position changed" (+168 answer / +94 question): weekly post-acceptance emails added back senior duties initially confirmed out-of-scope; answer flags this as counterparty-initiated renegotiation and "deliberate bait and switch tactics." ([source](https://workplace.stackexchange.com/questions/131279/accepted-offer-letter-position-changed))

### `SALES-132` — enterprise_precedent_objections (`PRIMARY`)
- **DON'T:** DO NOT try to talk an enterprise buyer out of a "we cannot set a precedent" objection using persuasion or fairness arguments.
- **WHEN:** When a large organization invokes rigid grade spreadsheets or precedent policies to justify an offer below your walk-away price.
- **WHY:** Persuasion cannot overcome a structural willingness-to-pay mismatch; debating policy signals flexibility on your floor and wastes cycles, whereas calmly restating your target number, offering confidentiality, and walking with an open callback preserves price integrity.
- **PROOF:** Workplace.SE "How to answer to the 'We do not want to create any precedent' argument in salary negotiation?" (+127 answer): instructs responding to "That would set precedent" strictly with "I won't tell anyone, I want X" and walking with "call me if you change your mind." ([source](https://workplace.stackexchange.com/questions/146529/how-to-answer-to-the-we-do-not-want-to-create-any-precedent-argument-in-salary))

### `SALES-134` — intermediary_price_gating (`PRIMARY`)
- **DON'T:** DO NOT obey an external agency recruiter's instruction to avoid discussing compensation directly with the hiring company during interviews.
- **WHEN:** When interviewing for a role sourced through an external staffing agency (e.g., Vitamin T, Creative Circle, Aquent) that claims it handles all salary talks.
- **WHY:** External agency recruiters optimize for closing a placement quickly rather than maximizing your compensation; ceding direct price discovery strips you of anchoring power with the hiring decision-maker and lets the intermediary return an offer below both your explicit target and the published job description.
- **PROOF:** Workplace.SE Q#93146 (+81 question / +140 top answer): candidate told not to discuss salary during interviews later received an offer lower than both their stated target and the published job description. ([source](https://workplace.stackexchange.com/questions/93146/appropriate-to-ask-a-recruiter-to-go-back-and-negotiate-salary-again))

### `SALES-135` — intermediary_renegotiation_bypass (`PRIMARY`)
- **DON'T:** NEVER insist that a reluctant external recruiter renegotiate on your behalf after she delivers a below-floor offer and claims the salary is already decided.
- **WHEN:** When a third-party agency recruiter returns an offer below your stated salary floor and job description range and refuses to go back to the client.
- **WHY:** Pressuring a gatekeeper who refuses to re-open terms traps your negotiation inside an intermediary incentivized to close the existing offer; politely telling her to step aside and negotiating directly with the hiring company removes the bottleneck without burning bridges and lets you verify whether the cap is real before declining.
- **PROOF:** Workplace.SE Q#93146 (+140 top answer): practitioner consensus to politely instruct the external recruiter to stay out of the discussion and negotiate directly with the hiring company (or decline if truly fixed) rather than forcing the recruiter to re-pitch. ([source](https://workplace.stackexchange.com/questions/93146/appropriate-to-ask-a-recruiter-to-go-back-and-negotiate-salary-again))

### `SALES-136` — performance_price_concessions (`PRIMARY`)
- **DON'T:** DO NOT offer to take a lower salary as a bargaining chip to keep your job when placed on a Performance Improvement Plan.
- **WHEN:** When you are placed on a formal PIP due to output, speed, or multitasking gaps, particularly after receiving only a nominal raise such as 1.3%.
- **WHY:** Employers place workers on a PIP for performance and role-fit deficits rather than labor cost—a 1.3% prior raise confirms budget is not the bottleneck—so offering a price cut fails to satisfy HR's termination criteria, cannot make the PIP go away, and wastes scarce time during the countdown.
- **PROOF:** Workplace.SE Q#81228 (+81 question / +81 top answer): 55-year-old QA engineer on a PIP after a 1.3% raise advised that asking for a lower salary is almost certainly a waste of time because PIPs address performance, not money. ([source](https://workplace.stackexchange.com/questions/81228/im-on-a-pip-but-really-need-this-job-should-i-ask-for-a-lower-salary))

### `SALES-137` — pip_dual_track_exit (`PRIMARY`)
- **DON'T:** NEVER postpone external job hunting or skip executing every PIP deliverable to the letter once you are placed on a formal PIP.
- **WHEN:** When put on a formal HR-backed Performance Improvement Plan while hoping to retain employment or preserve future references.
- **WHY:** In most companies a PIP is an HR-mandated pre-termination formality whose outcome is already settled; delaying your job search leaves you stranded when terminated, while half-hearted PIP execution forfeits both the slim chance of retention and the goodwill required for a positive post-exit recommendation.
- **PROOF:** Workplace.SE Q#81228 (+81 top answer): practitioner guidance documenting that PIPs are usually an inevitable HR formality before firing, requiring immediate external interviewing alongside strict on-time completion of every PIP requirement to salvage a reference. ([source](https://workplace.stackexchange.com/questions/81228/im-on-a-pip-but-really-need-this-job-should-i-ask-for-a-lower-salary))

### `SALES-140` — enterprise_product_marketing (`PRIMARY`)
- **DON'T:** DO NOT staff enterprise B2B software product marketing without frontline account executive or sales management context.
- **WHEN:** When product marketing is responsible for equipping an enterprise software sales team with deal collateral and rep training.
- **WHY:** Marketers who have never sold struggle to grasp what an enterprise sales team actually needs in live deals, causing them to ship irrelevant materials and trainings that fail to enable reps.
- **PROOF:** Chris Orlob (Gong Senior Director of Product Marketing, ex-InsideSales.com Regional Sales Manager) in Revenue Summit Interview Series: stating non-selling product marketers fail in enterprise software when equipping sales teams with irrelevant materials or trainings. ([source](https://www.youtube.com/watch?v=Obq8fmnHxeM))

### `SALES-141` — product_data_content_marketing (`PRIMARY`)
- **DON'T:** DO NOT market a B2B SaaS product by pitching the product itself when proprietary product data can drive the narrative.
- **WHEN:** When building top-of-funnel LinkedIn content and sales enablement ammunition for a data-generating B2B software platform.
- **WHY:** Talking directly about the product restricts content to self-promotion, whereas extracting insights from the product's own data enables viral LinkedIn distribution and markets the product without explicitly talking about it.
- **PROOF:** Gong's LinkedIn content strategy discussed by Gaetano (Sales Hacker) and Chris Orlob in Revenue Summit Interview Series: driving viral top-of-funnel reach by publishing data generated by the product without talking about the product. ([source](https://www.youtube.com/watch?v=Obq8fmnHxeM))

### `SALES-142` — vertical_content_marketing_hiring (`PRIMARY`)
- **DON'T:** DO NOT transfer a content marketing manager between totally different industries expecting cross-domain effectiveness.
- **WHEN:** When hiring or reassigning B2B content producers for top-of-funnel and mid-funnel demand generation in a specialized market.
- **WHY:** Effective B2B content requires deep, slowly accumulated understanding of how a specific market works, exact buyer pain points, and the exact language buyers use—domain fluency that generalist writing skill cannot replace across unrelated industries.
- **PROOF:** Chris Orlob in Revenue Summit Interview Series (part 2): rejecting the generic 'content marketing manager' title because moving across totally different industries fails without long-built market, pain-point, and buyer-language fluency. ([source](https://www.youtube.com/watch?v=Obq8fmnHxeM))

### `SALES-143` — sales_conversation_telemetry (`PRIMARY`)
- **DON'T:** DO NOT run B2B sales execution purely as intuition and art without granular conversation-level data.
- **WHEN:** When managing a B2B sales team's messaging, rep conversations, and conversion performance across the pipeline.
- **WHY:** Relying solely on intuition leaves sales teams operating like pre-internet marketers—pushing outreach and simply hoping it works—with no granular data to diagnose which sales conversations succeed or fail.
- **PROOF:** Chris Orlob in Revenue Summit Interview Series (part 2): comparing intuition-only sales teams to marketers 20 years ago who launched campaigns with zero granular headline or conversion data and simply hoped things worked. ([source](https://www.youtube.com/watch?v=Obq8fmnHxeM))

### `SALES-166` — salary_history_disclosure (`PRIMARY`)
- **DON'T:** NEVER disclose your prior salary history to prospective employers during hiring screens or compensation discussions.
- **WHEN:** When transitioning between jobs or responding to recruiter intake forms and early screening questions about past pay.
- **WHY:** Employers use your historical pay to anchor future offers and raises slightly above your old baseline rather than market value, creating a compounding multi-year earnings drag worth $100k+ over a decade.
- **PROOF:** Patrick McKenzie (patio11) in "Salary Negotiation: Make More Money, Be More Valued" notes that allowing subsequent employers access to prior salary history compounds initial underpayment into roughly $100k gross lost over ten years for a $5,000/yr gap (or over $100k net of taxes for a $15,000/yr gap). ([source](https://www.kalzumeus.com/2012/01/23/salary-negotiation/))

### `SALES-170` — cold_resume_funnel_trap (`PRIMARY`)
- **DON'T:** NEVER rely on cold-submitting resumes through public job boards or HR portals as your primary path to desirable positions.
- **WHEN:** When targeting high-upside engineering roles at competitive startups or major tech companies where hiring decisions originate informally.
- **WHY:** Cold applications dump you into noisy HR queues filtered by unread resumes and rigid pay formulas, bypassing the private network channel where hiring managers agree in principle on an offer first and treat the resume solely as a post-hoc HR record.
- **PROOF:** Patrick McKenzie (patio11) in "Salary Negotiation: Make More Money, Be More Valued" and "Don't Call Yourself A Programmer" explains that public ads get spammed by hundreds of inappropriate resumes, resumes exist so nobody has to read them, and top roles close privately via informal networks before HR formalization. ([source](https://www.kalzumeus.com/2012/01/23/salary-negotiation/))

### `SALES-171` — hr_policy_and_contract_pushback (`PRIMARY`)
- **DON'T:** DO NOT accept claims of "maximum HR salary bands" or "ironclad non-compete and IP assignment clauses" as immovable company policy.
- **WHEN:** When HR or recruiters assert that a salary band ceiling or restrictive employment contract term cannot be altered.
- **WHY:** Public hiring policies and HR scripts do not reflect actual decision-making authority; treating stated caps or boilerplate legal restrictions as immutable leaves massive pay (up to 2x) and intellectual property rights on the table when hiring managers want you.
- **PROOF:** Patrick McKenzie (patio11) in "Salary Negotiation: Make More Money, Be More Valued" cites real cases where a major multinational's "ironclad" non-compete/IP clause was struck in four sentences of discussion and a candidate capped at HR's "$X max" was hired that same week at $2X. ([source](https://www.kalzumeus.com/2012/01/23/salary-negotiation/))

### `SALES-173` — profit_vs_cost_center_positioning (`PRIMARY`)
- **DON'T:** NEVER remain in an isolated Cost Center role if you can attach your work directly to a company's Profit Center.
- **WHEN:** When choosing an employer, selecting an internal team, or engineering a transfer inside a technology or corporate organization.
- **WHY:** Cost-center engineers are viewed as expensive overhead ripe for outsourcing and headcount optimization, whereas Profit-Center contributors directly generate or capture revenue and command superior pay, status, and job security.
- **PROOF:** Patrick McKenzie (patio11) in "Don't Call Yourself A Programmer" highlights how MBAs constantly look to outsource expensive Cost Centers to lower-wage countries while never outsourcing Profit Centers—citing Google engineers tied to 1% AdWords CTR gains or the engineer behind the billing code handling 97% of revenue. ([source](https://www.kalzumeus.com/2011/10/28/dont-call-yourself-a-programmer/))

### `SALES-174` — technical_identity_branding (`PRIMARY`)
- **DON'T:** NEVER introduce or brand yourself as a "programmer" instead of framing your accomplishments around increasing revenue or reducing costs.
- **WHEN:** When writing resumes, professional bios, or pitching your background to hiring managers and business stakeholders.
- **WHY:** Positioning yourself as a pure code-slinger invites executives to view your labor as replaceable technical overhead rather than a financial multiplier, depressing your compensation and making your role a prime target for software replacement or cuts.
- **PROOF:** Patrick McKenzie (patio11) in "Don't Call Yourself A Programmer" warns that calling yourself a "programmer" signals an "anomalously high-cost peon" that vendors like Salesforce ("No Software") explicitly pitch executives on firing to earn bonuses, unlike Wall Street quants who frame code as a revenue lever. ([source](https://www.kalzumeus.com/2011/10/28/dont-call-yourself-a-programmer/))

### `SALES-175` — line_of_business_roi_focus (`PRIMARY`)
- **DON'T:** DO NOT dismiss unglamorous Line-of-Business software or pitch technical complexity over measurable cost savings and revenue ROI.
- **WHEN:** When scoping internal business projects, selecting deliverables, or justifying your engineering work to management.
- **WHY:** Businesses fund engineering solely to raise revenue or cut operational costs, not to admire algorithmic elegance; prioritizing technical novelty over simple CRUD or workflow automation that saves six figures annually destroys your perceived business value.
- **PROOF:** Patrick McKenzie (patio11) in "Don't Call Yourself A Programmer" observes that 90% of programming jobs build internal Line-of-Business apps—such as a dead-simple CRUD travel expense form across 2,000 employees saving 5,000 man-hours ($250,000/yr at $50/hr loaded cost). ([source](https://www.kalzumeus.com/2011/10/28/dont-call-yourself-a-programmer/))

### `SALES-176` — tech_stack_self_limiting (`PRIMARY`)
- **DON'T:** NEVER define your career or limit your job search to a single programming language or software stack.
- **WHEN:** When evaluating roles outside your current language stack or encountering HR keyword screens for a target technology.
- **WHY:** Good engineering firms hire proven revenue/cost problem-solvers regardless of stack because learning a language takes weeks and vanishes within 6–12 months; self-censoring by stack locks you out of top teams, while any missing resume buzzword can be gained via a nights-and-weekends or one-off profitable internal project.
- **PROOF:** Patrick McKenzie (patio11) in "Don't Call Yourself A Programmer" recounts moving from Java web development with zero Python or ASP.NET experience to firms like Matasano (Ruby) and Fog Creek (.NET), and building a $30,000 one-off Ruby deliverable inside a Java shop so his boss happily funded his transition. ([source](https://www.kalzumeus.com/2011/10/28/dont-call-yourself-a-programmer/))

### `SALES-178` — early_startup_equity_title (`PRIMARY`)
- **DON'T:** DO NOT join a nascent two-person startup as "first employee" when you can negotiate joining as the last co-founder instead.
- **WHEN:** When negotiating an early-stage offer at a tiny pre-HR startup where your skills are foundational to getting off the ground.
- **WHY:** Accepting "first employee" status locks you into employee-grade equity and subordinate authority while still bearing early-stage startup risk, permanently forfeiting co-founder ownership and upside.
- **PROOF:** Patrick McKenzie (patio11) in "Don't Call Yourself A Programmer" explicitly advises against taking the "first employee" slot at an early two-man startup, recommending becoming the last co-founder instead. ([source](https://www.kalzumeus.com/2011/10/28/dont-call-yourself-a-programmer/))

### `SALES-181` — academic_credential_overreliance (`PRIMARY`)
- **DON'T:** DO NOT rely on academic GPA as career leverage or assume it matters once you bypass cold resume screening.
- **WHEN:** When positioning yourself for industry roles through networked introductions or after entering the workforce.
- **WHY:** Emphasizing academic credentials rather than measurable business results (revenue raised or costs cut) signals an academic mindset that carries zero currency with hiring managers who care exclusively about commercial impact.
- **PROOF:** Patrick McKenzie (patio11) in "Don't Call Yourself A Programmer" states that outside one high-profile multinational advertising firm exception, GPA only affects whether a cold resume gets picked for interviews and ceases to matter in real-world networked hiring. ([source](https://www.kalzumeus.com/2011/10/28/dont-call-yourself-a-programmer/))

### `SALES-182` — saas_value_based_pricing (`PRIMARY`)
- **DON'T:** NEVER price mission-critical B2B SaaS strictly linearly per unit (e.g., $11/server stepping down to $7) when customer value scales exponentially.
- **WHEN:** Pricing infrastructure or operations SaaS where core commercial accounts run ~7+ units protecting high-revenue systems.
- **WHY:** Linear per-unit pricing severely undercharges serious buyers (charging Server Density's 7-server sweet spot just $79/month to page a $10,000/month on-call sysadmin preventing thousands of dollars/minute in losses) while leaving 50x+ value uncaptured.
- **PROOF:** Patrick McKenzie (patio11) in "Doubling SaaS Revenue By Changing The Pricing Model" analyzing Server Density's shift away from $11/$8/$7-per-server + $2/website pricing. ([source](https://www.kalzumeus.com/2012/08/13/doubling-saas-revenue/))

### `SALES-183` — saas_floor_pricing_segmentation (`PRIMARY`)
- **DON'T:** NEVER offer an ultra-cheap $9-$13/month B2B SaaS entry plan out of fear of competing with free alternatives.
- **WHEN:** Setting the minimum price floor for a B2B SaaS product accessible to hobbyists or single-unit low-cost VPS users.
- **WHY:** Sub-$15/month tiers disproportionately attract pathological customers whose tool fee rivals their cheap VPS; they contribute negligible revenue while flooding support with hostile demands, refusing discovery calls, and complaining about price.
- **PROOF:** Patrick McKenzie (patio11) citing Server Density's $13/month accounts ("worst possible pathological customers") and his own Appointment Reminder $9 plan mistake that hurt him for a year. ([source](https://www.kalzumeus.com/2012/08/13/doubling-saas-revenue/))

### `SALES-185` — saas_usage_tier_abstraction (`PRIMARY`)
- **DON'T:** DO NOT expose raw metered infrastructure calculators to 90% of new SaaS signups when named default tiers can wrap the exact same backend billing.
- **WHEN:** Selling developer or cloud infrastructure platforms (such as dynos, workers, and databases) to both mainstream teams and power users.
- **WHY:** Forcing every prospect through a "Spreadsheet Samurai" calculator slows down 90% of buyers with decision fatigue, whereas presenting four sensible-default plan tiers lets mainstream customers convert immediately while keeping granular calculators for sales and power users.
- **PROOF:** Patrick McKenzie (patio11) critiquing Heroku's raw dyno/worker/database pricing calculator in "Doubling SaaS Revenue By Changing The Pricing Model". ([source](https://www.kalzumeus.com/2012/08/13/doubling-saas-revenue/))

### `SALES-186` — saas_enterprise_buyer_alignment (`PRIMARY`)
- **DON'T:** DO NOT tie B2B SaaS pricing exclusively to technical counts (like number of servers) instead of named buyer-segment tiers (e.g., Enterprise).
- **WHEN:** Selling technical SaaS into companies where non-technical executives or finance stakeholders control budget sign-off.
- **WHY:** A single-server company can generate eight figures of revenue while paying pennies under server-count billing, and non-technical stakeholders cannot map server counts to the right package—whereas an "Enterprise" tier label makes them self-select effortlessly.
- **PROOF:** Patrick McKenzie (patio11) on Server Density's plan naming and single-server eight-figure companies in "Doubling SaaS Revenue By Changing The Pricing Model". ([source](https://www.kalzumeus.com/2012/08/13/doubling-saas-revenue/))

### `SALES-188` — saas_feature_tier_gating (`PRIMARY`)
- **DON'T:** NEVER include mandatory corporate service requirements like phone support in low-priced starter SaaS plans.
- **WHEN:** Structuring feature differentiation across self-serve ($99/month) and upper-tier ($499-$500/month) B2B SaaS packages.
- **WHY:** Phone support is a non-negotiable requirement at many established companies; bundling it into cheap tiers gives up an effortless segmentation lever that naturally pushes serious business buyers into $500/month plans.
- **PROOF:** Patrick McKenzie (patio11) reviewing Server Density's $99/$299/$499+ pricing grid where phone support moved serious corporate buyers into the $500/month bucket. ([source](https://www.kalzumeus.com/2012/08/13/doubling-saas-revenue/))

### `SALES-189` — saas_enterprise_lead_capture (`PRIMARY`)
- **DON'T:** DO NOT bury custom Enterprise quote options in an inconspicuous corner link on your SaaS pricing page.
- **WHEN:** Publishing self-serve pricing tiers alongside a custom-quote path (e.g., "More than 100?") for high-capacity corporate accounts.
- **WHY:** Enterprise customers supply outsized direct revenue and crucial social proof for closing other accounts; downplaying their entry point loses high-value inbound leads who assume your highest self-serve box is the product's ceiling.
- **PROOF:** Patrick McKenzie (patio11) critiquing Server Density's small bottom-right "More than 100?" custom Enterprise box in "Doubling SaaS Revenue By Changing The Pricing Model". ([source](https://www.kalzumeus.com/2012/08/13/doubling-saas-revenue/))

### `SALES-190` — saas_pricing_ab_testing (`PRIMARY`)
- **DON'T:** NEVER declare a winner in a SaaS pricing A/B test based on free-trial signups or credit-card add rates before measuring cohort revenue.
- **WHEN:** Running a split pricing experiment (e.g., via VWO) where a higher price floor reduces top-of-funnel trial volume.
- **WHY:** Variable pricing beat fixed plans by 25% more trials (150 vs 113, >99% confidence) and slightly more cards (23 vs 18), yet generated half the monthly revenue added ($420 vs $876, or $0.19 vs $0.41/visitor)—making trial-based calls fatal to revenue.
- **PROOF:** Patrick McKenzie (patio11) presenting Server Density's live VWO pricing split test in "Doubling SaaS Revenue By Changing The Pricing Model". ([source](https://www.kalzumeus.com/2012/08/13/doubling-saas-revenue/))

### `SALES-192` — saas_packaging_iteration (`PRIMARY`)
- **DON'T:** DO NOT limit SaaS pricing experiments to +/- $10 tweaks on the same plan structure instead of testing radical packaging restructures.
- **WHEN:** Iterating on an initial SaaS pricing grid where founders hesitate to change billing units, tier boundaries, or feature bundles.
- **WHY:** Small +/- $10 adjustments preserve broken segmentation and yield marginal gains, whereas radical packaging changes (using differentiated features or consolidated offerings to move specific buyers into higher tiers) create step-function revenue lifts.
- **PROOF:** Patrick McKenzie (patio11) contrasting +/- $10 price nudges against Server Density's +100% revenue packaging overhaul and Appointment Reminder's shift to a $199 plan. ([source](https://www.kalzumeus.com/2012/08/13/doubling-saas-revenue/))

### `SALES-193` — saas_experiment_statistics (`PRIMARY`)
- **DON'T:** DO NOT blindly trust an A/B testing tool's dashboard confidence percentage on aggregate revenue-per-visitor without verifying its statistical assumptions.
- **WHEN:** Reading split-test revenue dashboards (e.g., VWO) computed over small counts of discrete, skewed plan prices ($99, $299, $499).
- **WHY:** Off-the-shelf A/B dashboards compute confidence intervals for aggregate averages using distributional assumptions that break on sparse, discrete SaaS plan conversions (18-23 cards), giving unwarranted certainty unless backed by domain knowledge of account behavior.
- **PROOF:** Patrick McKenzie (patio11) questioning VWO's reported 93% confidence interval ($0.19 +/- $0.08 vs $0.41 +/- $0.16) on Server Density's discrete plan conversion data. ([source](https://www.kalzumeus.com/2012/08/13/doubling-saas-revenue/))

### `SALES-194` — saas_cohort_ltv_evaluation (`PRIMARY`)
- **DON'T:** NEVER evaluate a SaaS pricing cohort lift using only single-month revenue without accounting for recurring retention and account expansion.
- **WHEN:** Deciding whether to roll out a winning pricing experiment to all new accounts before multi-year cohort data finishes maturing.
- **WHY:** Evaluating only first-month cash understates the compounding ~10x annual value of recurring revenue (+$450 MRR exceeding $4,000 over 12 months even with conservative churn) and ignores infrastructure expansion trends, delaying high-ROI rollouts.
- **PROOF:** Patrick McKenzie (patio11) converting Server Density's +$450 monthly cohort revenue increase into >$4,000 predicted annual revenue while reasoning from incomplete data. ([source](https://www.kalzumeus.com/2012/08/13/doubling-saas-revenue/))

### `SALES-196` — saas_discovery_call_pacing (`PRIMARY`)
- **DON'T:** DO NOT cram all five discovery stages (pain, current state, root cause, negative impact, future state) into your first 30-minute discovery call.
- **WHEN:** Running an initial 30-minute SaaS discovery call using a multi-step deal-closing discovery framework.
- **WHY:** Forcing all five steps into Call 1 turns the meeting into a seller-oriented interrogation where the buyer gets no value in return; capping Call 1 at ~1.5–2 steps (pain/need-behind-the-need and perceived root causes) prevents buyer overload and preserves momentum.
- **PROOF:** Caliber (Formerly pclub.io) in "Deadly Sales Mistake: Stop 'Cramming' Discovery Into Your First Call [part 1]" detailing how their PClub.io sales motion splits the 5-step SaaS Discovery Masterclass framework across Call 1 and Call 2. ([source](https://www.youtube.com/watch?v=0bDkhkkXC_4))

### `SALES-197` — saas_discovery_to_demo_continuity (`PRIMARY`)
- **DON'T:** DO NOT stop running discovery after the initial 30-minute call and treat the follow-up 45-minute demo call as purely a product walkthrough.
- **WHEN:** Transitioning from an initial 30-minute discovery call into the second call (typically a 45-minute SaaS demo).
- **WHY:** If you only covered business pain and perceived root causes on Call 1, dropping discovery afterward leaves negative impact and compelling future state unexplored, weakening deal urgency across the first half of the sales cycle.
- **PROOF:** Caliber (Formerly pclub.io) in "Deadly Sales Mistake: Stop 'Cramming' Discovery Into Your First Call [part 1]" explaining how PClub.io carries unfinished discovery (negative impact and compelling future state) directly into the 45-minute demo call. ([source](https://www.youtube.com/watch?v=0bDkhkkXC_4))

### `SALES-201` — saas_demo_macro_vs_micro_structure (`PRIMARY`)
- **DON'T:** DO NOT treat a single-capability demo framework like FAVORITE as your macro 45-minute demo call outline instead of repeating it per capability.
- **WHEN:** Planning and running a 45-minute SaaS sales demo that covers three or more product capabilities.
- **WHY:** Applying a per-capability loop once across the entire call breaks the tight coupling between pain framing, current-state reflection, and UI walkthroughs, leaving subsequent features unanchored and turning the middle of the demo into a generic feature tour.
- **PROOF:** Caliber (Formerly pclub.io) in "8 Sales Demo Tips That Closed $100,000,000 Worth of SaaS [part 1]", explicitly warning that FAVORITE must be repeated several times inside one 45-minute demo (e.g., 3 times for 3 features) rather than used as the macro call structure. ([source](https://www.youtube.com/watch?v=GCvGtkgqK0Q))

### `SALES-205` — saas_discovery_premature_pitching (`PRIMARY`)
- **DON'T:** NEVER spend ~90% of a discovery call talking at the prospect about your product features and "NASCAR logos" before uncovering a business problem worth solving.
- **WHEN:** Running the middle ~20 minutes of a 30-minute SaaS discovery call.
- **WHY:** Pitching features and customer logos before identifying a massive, high-priority problem makes you sound like a used car salesman and causes your entire pitch to fall completely flat because the buyer has no anchored pain.
- **PROOF:** Armand Farrokh and Nick Cegelski (30 Minutes to President's Club) in "Discovery Masterclass: Everything You Need to Run a Perfect Discovery Call [part 1]", calling out the 90%-talking / NASCAR-logo pitch failure mode. ([source](https://www.youtube.com/watch?v=y0H6G7toc9s))

### `SALES-207` — saas_discovery_next_step_validation (`PRIMARY`)
- **DON'T:** DO NOT default to pushing for "next steps" in the final 5 minutes of a 30-minute discovery call without running a qualification drill to verify a next step is warranted.
- **WHEN:** Entering the last 5 minutes (the third chapter) of a 30-minute SaaS discovery call.
- **WHY:** Treating the final 5 minutes as an automatic scheduling step advances unqualified deals without real problem urgency; 30MPC uses a dedicated "five-minute drill" specifically to validate whether setting a next step is actually worth it.
- **PROOF:** Armand Farrokh and Nick Cegelski (30 Minutes to President's Club) in "Discovery Masterclass: Everything You Need to Run a Perfect Discovery Call [part 1]", contrasting blind next-step booking against their "five-minute drill" validation check. ([source](https://www.youtube.com/watch?v=y0H6G7toc9s))

### `SALES-208` — saas_startup_price_anchoring (`PRIMARY`)
- **DON'T:** NEVER underprice an early-stage SaaS product drastically below incumbents to buy market share; stay within 70-80% of competitor pricing.
- **WHEN:** When launching or pricing an early-stage SaaS product against established, higher-priced competitors to win initial customers.
- **WHY:** Struggling buyers equate low price with low value and ignore steeply discounted products as budget toys, while depressed MRR/ARR starves sales-funded growth and forces outside investor dependency.
- **PROOF:** Matt Wolach citing Patrick Campbell (ProfitWell) in "SaaS Pricing Mistakes", explaining startups must price at 70-80% of competitor cost to avoid budget-tier perception and ARR cash starvation. ([source](https://www.youtube.com/watch?v=NR0A2Fg9S9Y))

### `SALES-209` — saas_value_metric_selection (`PRIMARY`)
- **DON'T:** DO NOT choose a SaaS billing unit (per-seat, per-company, or usage) unless buyers directly equate that unit with product value.
- **WHEN:** When defining or restructuring the pricing unit (value metric) for a B2B SaaS subscription product.
- **WHY:** If the billing unit does not align with how target buyers perceive value, prospects fail to understand what they are paying for, reject the purchase, and stall revenue growth.
- **PROOF:** Matt Wolach recounting Patrick Campbell's ProfitWell guidance in "SaaS Pricing Mistakes" on why misaligned per-person vs. per-company value metrics stall buyer conversion. ([source](https://www.youtube.com/watch?v=NR0A2Fg9S9Y))

### `SALES-210` — saas_pricing_currency_localization (`PRIMARY`)
- **DON'T:** DO NOT display a single home-country currency symbol to international pricing-page visitors instead of auto-detecting and rendering their local symbol.
- **WHEN:** When selling SaaS across borders to web visitors in distinct currency regions such as the US, UK, or EU.
- **WHY:** Showing a foreign currency symbol makes prospects immediately assume the product is not built for their country, forfeiting an empirical 8% sales lift achievable simply by matching the local symbol.
- **PROOF:** Matt Wolach sharing ProfitWell international pricing findings in "SaaS Pricing Mistakes" (part 2), noting an 8% sales lift purely from matching the visitor's local currency symbol. ([source](https://www.youtube.com/watch?v=NR0A2Fg9S9Y))

### `SALES-211` — saas_regional_willingness_to_pay (`PRIMARY`)
- **DON'T:** NEVER charge uniform US-level prices globally across regions with sharply different price sensitivity and willingness to pay.
- **WHEN:** When expanding SaaS sales into international markets with distinct price elasticity, such as Southeast Asia versus the US or the Nordics.
- **WHY:** Flat global pricing either prices you out of sensitive markets—where Southeast Asia buyers show ~37% lower willingness to pay than US buyers—or leaves substantial revenue uncaptured in low-sensitivity Nordic/Scandinavian markets.
- **PROOF:** Matt Wolach citing ProfitWell regional elasticity benchmarks in "SaaS Pricing Mistakes" (part 2): Southeast Asia buyers pay ~37% less than US buyers while Nordic/Scandinavian buyers pay substantially more. ([source](https://www.youtube.com/watch?v=NR0A2Fg9S9Y))

### `SALES-212` — saas_annual_price_increases (`PRIMARY`)
- **DON'T:** DO NOT leave SaaS prices frozen across multiple years; increase prices at least once every year as product value grows.
- **WHEN:** When managing pricing for an evolving SaaS product that continuously ships new capabilities and customer value.
- **WHY:** Stagnant multi-year pricing starves the company of the revenue needed to fund deeper product robustness, causing recurring revenue and company valuation to lag far behind top-performing SaaS peers.
- **PROOF:** Matt Wolach detailing Patrick Campbell's ProfitWell benchmark in "SaaS Pricing Mistakes" (part 3) that the top-performing minority of SaaS companies raise prices at least yearly. ([source](https://www.youtube.com/watch?v=NR0A2Fg9S9Y))

### `SALES-213` — saas_customer_grandfathering (`PRIMARY`)
- **DON'T:** DO NOT permanently exempt existing SaaS customers from annual price increases when you are actively expanding the product's value.
- **WHEN:** When executing annual SaaS price increases on a subscription base that includes legacy or long-tenured accounts.
- **WHY:** Freezing rates for current customers denies you the compounding expansion revenue needed to invest in making the product more robust for them, capping long-term ARR growth and valuation.
- **PROOF:** Matt Wolach citing Patrick Campbell (ProfitWell) in "SaaS Pricing Mistakes" (part 3) that annual price increases should include current customers already on the platform. ([source](https://www.youtube.com/watch?v=NR0A2Fg9S9Y))

### `SALES-215` — saas_brand_architecture (`PRIMARY`)
- **DON'T:** NEVER change your company name or split your product suite across two separate brand names mid-flight.
- **WHEN:** When expanding a B2B SaaS business from an initial wedge product into a broader multi-product revenue platform.
- **WHY:** Launching a second brand alongside the original name (such as running ProfitWell alongside Price Intelligently) creates persistent market confusion over what the company is and forces constant re-explanation.
- **PROOF:** Patrick Campbell in Wynter ("How Patrick Campbell plans to take Profitwell to $100 million+"): "never change your name that's my most prescient advice I can give you" after running both Price Intelligently and ProfitWell. ([source](https://www.youtube.com/watch?v=iiN2cMHYxo4))

### `SALES-216` — saas_monetization_process (`PRIMARY`)
- **DON'T:** DO NOT treat SaaS pricing as a one-time single-number decision while neglecting packaging, ideal customer profiles, and ongoing optimization.
- **WHEN:** When establishing or auditing a subscription product's monetization model from launch through scale.
- **WHY:** Fixating on one dollar figure once leaves packaging structure and ICP alignment broken as the product and market evolve, turning pricing into a static bottleneck instead of a compounding revenue system.
- **PROOF:** Patrick Campbell in Wynter interview noting the biggest hurdle with SaaS teams was convincing them pricing is not just "the number" or "a one-time thing" but packaging, ICPs, and continuous optimization. ([source](https://www.youtube.com/watch?v=iiN2cMHYxo4))

### `SALES-217` — saas_growth_lever_allocation (`PRIMARY`)
- **DON'T:** DO NOT rely on customer acquisition as your primary SaaS growth lever at the expense of monetization optimization and unit economics.
- **WHEN:** When scaling a revenue-stage SaaS company (>$500k ARR), especially when VC funding tightens and capital efficiency matters.
- **WHY:** Over-indexing on acquisition drives severe growth inefficiency across the organization and leaves substantial convertible customers and revenue uncaptured on the table compared to balanced monetization.
- **PROOF:** Patrick Campbell (Traction keynote, drawing on ProfitWell/Price Intelligently data across ~1,000 SaaS companies, ~20% of >$500k ARR SaaS firms) warning against acquisition-first growth over monetization. ([source](https://www.youtube.com/watch?v=ysQSYBJgx78))

### `SALES-219` — enterprise_cashflow_accounts_receivable (`PRIMARY`)
- **DON'T:** DO NOT budget startup operating runway assuming enterprise invoices clear on Net-30 terms; keep cash reserves or consulting revenue for up to 9-month payment delays.
- **WHEN:** Early-stage or bootstrapped startups closing their first corporate enterprise deals without dedicated accounts-receivable financing.
- **WHY:** Large corporate finance and procurement processes routinely take up to 9 months longer than expected to issue a check, starving a startup of payroll cash even when the customer has signed and intends to pay.
- **PROOF:** HN veteran beachy in "Ask HN: Describe your first enterprise sale", noting corporate checks can arrive 9 months later than expected due to process and they survived by bootstrapping off consulting revenue. ([source](https://news.ycombinator.com/item?id=11515307))

### `SALES-221` — enterprise_milestone_payment_structuring (`PRIMARY`)
- **DON'T:** DO NOT structure large enterprise contracts expecting full payment upfront or at delivery; expect final collection only after live usage and out-of-scope feature demands.
- **WHEN:** Negotiating payment milestones and acceptance criteria for large enterprise software deployments.
- **WHY:** Enterprise buyers hold post-signing leverage and have a vanishingly small chance of releasing full payment until the product is deployed, actively in use, and uncontracted feature demands have been satisfied.
- **PROOF:** HN veteran statictype in "Ask HN: Describe your first enterprise sale", warning that full payment rarely clears until well after deployment, live usage, and unagreed feature demands are met. ([source](https://news.ycombinator.com/item?id=11515307))

### `SALES-222` — enterprise_nda_legal_velocity (`PRIMARY`)
- **DON'T:** DO NOT initiate enterprise discovery with a one-sided NDA or wait on the buyer to draft one when a symmetric bi-directional NDA can be signed immediately.
- **WHEN:** Starting enterprise discovery or technical evaluation calls that require mutual confidentiality before sharing sensitive details.
- **WHY:** Asymmetric or buyer-originated NDAs routinely trigger two weeks or more of legal redlines and back-and-forth, whereas identical mutual terms let buyers skim and sign without involving lawyers at all.
- **PROOF:** HN veteran joshyeager in "Ask HN: Describe your first enterprise sale", reporting that offering a standard bi-directional NDA with identical terms skips two weeks of legal negotiation. ([source](https://news.ycombinator.com/item?id=11515307))

### `SALES-224` — saas_land_and_expand_poc_execution (`PRIMARY`)
- **DON'T:** DO NOT rely on executive steak dinners or relationship rapport alone to close SaaS enterprise deals without delivering measurable value in a quick POC and 6-12 month rollout.
- **WHEN:** Running modern "land fast" SaaS enterprise sales cycles where initial contracts are small and revenue depends on multi-quarter expansion.
- **WHY:** Modern SaaS shifted from "land big" to "land fast" with technical consultative buyers; failing to prove rapid business value during the POC and first 6-12 months kills expansion revenue.
- **PROOF:** HN veteran briancl in "My Losing Battle with Enterprise Sales", contrasting obsolete steak-dinner closing with modern consultative SaaS requiring quick POC value and 6-12 month objective delivery. ([source](https://news.ycombinator.com/item?id=19007221))

### `SALES-226` — enterprise_pricing_cac_amortization (`PRIMARY`)
- **DON'T:** NEVER price enterprise deals using engineer-intuitive marginal cost when a single sales cycle can burn 300+ uncompensated hours with zero payout if lost.
- **WHEN:** Setting enterprise SaaS or custom deployment pricing as technical founders transitioning from engineering or billable consulting.
- **WHY:** Unlike billable consulting, failed enterprise cycles yield zero revenue after 300+ hours of effort; underpricing to "reasonable" engineering rates makes customer acquisition unit economics unsustainable.
- **PROOF:** HN veteran parasubvert in "My Losing Battle with Enterprise Sales", explaining that enterprise prices must exceed engineering intuition because reps can invest 300+ hours and receive no pay. ([source](https://news.ycombinator.com/item?id=19007221))

### `SALES-227` — enterprise_poc_engineering_bakeoff (`PRIMARY`)
- **DON'T:** DO NOT expect enterprise buyers evaluating $250k+ ARR contracts to commit from slide decks without letting their engineers implement, break, and run the tech against Gartner MQ rivals.
- **WHEN:** Selling quarter-million-dollar annual recurring revenue infrastructure or developer tools into mature engineering organizations.
- **WHY:** Enterprise buyers cannot verify product quality or fit until their own engineers deploy, stress-test, and troubleshoot it for up to 6 months alongside competing Gartner Magic Quadrant vendors.
- **PROOF:** HN veteran violentvinyl in "Enterprise Sales Guide: The Process of Selling Enterprise Software Demystified", noting buyers must implement, break, and troubleshoot tech for up to 6 months against competitors before committing $250k ARR. ([source](https://news.ycombinator.com/item?id=9611668))

### `SALES-228` — enterprise_sales_delivery_incentive_alignment (`PRIMARY`)
- **DON'T:** NEVER allow commissioned sales reps or account consultants to close deals or give away free scope without binding approval from the delivery team accountable for budget.
- **WHEN:** Scoping custom enterprise implementations across separate sales, delivery, and long-term consulting teams with divergent compensation structures.
- **WHY:** Sales reps are incentivized to close at any cost and account consultants give away free work to build relationships, leaving fixed-budget delivery teams trapped executing unprofitable or impossible commitments.
- **PROOF:** HN veteran johnward in "Enterprise Sales Guide: The Process of Selling Enterprise Software Demystified", detailing how commission-driven sales and relationship-driven consulting push unbudgeted free work onto delivery teams. ([source](https://news.ycombinator.com/item?id=9611668))

### `SALES-230` — enterprise_gtm_buyer_user_split (`PRIMARY`)
- **DON'T:** DO NOT rely on consumer/SMB growth tactics like stripped-down MVPs and feeder landing pages when your end users cannot approve the purchase.
- **WHEN:** Designing customer acquisition funnels for enterprise startups where daily software users are separate from budget and security approvers.
- **WHY:** Feeder landing pages and bare MVPs only convert self-serve buyers; in enterprise deals, user interest dies at non-user approval gates unless the sales motion directly satisfies approver requirements.
- **PROOF:** HN veteran taude in "Enterprise Sales Tips for Hackers", reporting that MVPs and feeder landing pages fail for enterprise customer acquisition because users need approval from other stakeholders. ([source](https://news.ycombinator.com/item?id=6180173))

### `SALES-232` — enterprise_value_based_pricing_roi (`PRIMARY`)
- **DON'T:** NEVER sell million-dollar enterprise contracts on bleeding-edge tech novelty or cost-plus pricing instead of value-based ROI multiples over $100k-bracket alternatives.
- **WHEN:** Justifying seven-figure enterprise software pricing against cheaper $100k-bracket competitors or open-source builds.
- **WHY:** Enterprise customers do not care about bleeding-edge frameworks unless they reduce bugs; they only pay enterprise prices when convinced your product yields a far larger multiple of $1M in revenue or savings than cheaper alternatives.
- **PROOF:** HN veteran notahacker in "Enterprise Sales for Hackers", explaining that enterprise buyers ignore shiny tech stacks and require value-based pricing anchored to quantifiable gains over $100k-bracket alternatives. ([source](https://news.ycombinator.com/item?id=11680392))

### `SALES-233` — public_sector_university_sales_unit_economics (`PRIMARY`)
- **DON'T:** DO NOT sell standard low-ACV SaaS deals to bureaucratic institutions like EU universities without pricing in procurement and compliance hoops that wipe out margin.
- **WHEN:** Early-stage or bootstrapped SaaS founders considering sales to public universities or heavily bureaucratic institutional buyers.
- **WHY:** The administrative, legal, and compliance hoops required to onboard and support two or three EU university accounts consume more engineering and founder time than the contract revenue covers, resulting in a net financial loss.
- **PROOF:** HN veteran jwr in "Tell HN: 19yo, bootstrapped SaaS, 250k ARR after 10 months", reporting effectively losing money selling to two or three EU universities because of all the hoops required. ([source](https://news.ycombinator.com/item?id=25883858))

### `SALES-234` — b2b_saas_ai_discovery_documentation (`PRIMARY`)
- **DON'T:** DO NOT hide B2B SaaS product documentation, API specs, or capabilities behind login walls and PDFs where AI discovery agents cannot parse them.
- **WHEN:** Positioning enterprise or B2B SaaS products for buyer discovery as prospects increasingly shortlist tools through ChatGPT, Claude, Perplexity, and Gemini.
- **WHY:** Audits of ~150 B2B SaaS tools show LLMs heavily favor clean, publicly parseable structured documentation; hiding specs behind auth walls or PDFs makes superior backends invisible to recommending agents, losing deals to easier-to-read alternatives.
- **PROOF:** HN veteran 13pixels in "Tell HN: I'm a PM at a big system of record SaaS", citing an audit of ~150 B2B SaaS tools across ChatGPT, Claude, Perplexity, and Gemini showing login-walled or PDF docs lose agent recommendations. ([source](https://news.ycombinator.com/item?id=46917886))

### `SALES-235` — enterprise_displacement_renewal_timing (`PRIMARY`)
- **DON'T:** DO NOT expect enterprises to rip-and-replace an incumbent system of record mid-contract on technical merit alone; target SMBs for fast adoption and pitch enterprises around renewals.
- **WHEN:** Selling disruptive replacement software against entrenched enterprise systems of record with existing CIO relationships and data lock-in.
- **WHY:** Enterprises bake change-risk management into complex multi-step processes and use competing quotes primarily as leverage to extract price reductions from incumbents at renewal time rather than switching immediately.
- **PROOF:** HN veteran bgnhackchecker in "Tell HN: I'm a PM at a big system of record SaaS", explaining that enterprises leverage new tools for price reductions at renewal while change-management risk and CIO relationships protect incumbents. ([source](https://news.ycombinator.com/item?id=46917886))

### `SALES-242` — cold_call_dialing_hygiene (`PRIMARY`)
- **DON'T:** NEVER dial a bad, wrong, or disconnected prospect phone number a second time in your outbound sequence.
- **WHEN:** Executing daily high-volume outbound cold calling blocks (e.g., 800 dials/month or 1 hour/day).
- **WHY:** Re-dialing bad numbers destroys dial efficiency and pipeline math: Gong's 300M-call study shows average reps who re-hit bad data connect at 5.5% (2 meetings per 800 dials) versus 13.3% (18 meetings per 800 dials) for top-quartile reps who tag bad numbers red.
- **PROOF:** 30 Minutes to President's Club ('Cold Calling Masterclass'), citing Gong data across 300 million cold calls where top-quartile reps mark bad numbers red immediately to hit 13.3% connects vs. 5.5% average. ([source](https://www.youtube.com/watch?v=gtKZ7fP1HZM))

### `SALES-243` — cold_call_multichannel_sequencing (`PRIMARY`)
- **DON'T:** DO NOT hang up without leaving a voicemail on unanswered cold calls when running multi-channel outbound.
- **WHEN:** Prospecting accounts across both phone and email when a cold dial goes to voicemail.
- **WHY:** Skipping voicemails forfeits cross-channel familiarity; Gong's 300-million-call dataset demonstrates that making a cold call and leaving a voicemail more than doubles cold email reply rates from 1.81% to 3.44%.
- **PROOF:** 30 Minutes to President's Club ('Cold Calling Masterclass'), Armand Farouk and Nick Cegelski citing Gong data across 300 million calls showing voicemails lift cold email reply rates from 1.81% to 3.44%. ([source](https://www.youtube.com/watch?v=gtKZ7fP1HZM))

### `SALES-252` — cold_call_trigger_research (`PRIMARY`)
- **DON'T:** DO NOT improvise prospect research ad-hoc before every dial without locking in your top 5 repeatable trigger events.
- **WHEN:** Preparing call lists and research workflows for tailored permission cold calling at scale.
- **WHY:** Ad-hoc hunting for random facts before each dial kills call velocity and produces disconnected hooks; pre-defining five domain triggers ensures fast lookup and a direct bridge into your problem proposition.
- **PROOF:** 30 Minutes to President's Club ('Cold Calling Masterclass'), Nick Cegelski advising reps to write down their top 5 go-to triggers (e.g., case win, new office, new practice) for repeatable permission openers. ([source](https://www.youtube.com/watch?v=gtKZ7fP1HZM))

### `SALES-254` — cold_call_script_ramping (`PRIMARY`)
- **DON'T:** DO NOT freestyle, improvise, or rewrite a proven cold-calling script to 'find your voice' before completing 10,000 reps or beating the top rep's conversion numbers.
- **WHEN:** Onboarding as a new outbound sales representative onto a team with an established, converting cold-call script.
- **WHY:** Beginners lack the vocal calibration to improvise effectively ('not good enough to be yourself'), so altering proven wording early corrupts the call structure and prevents diagnosing whether failures stem from script or delivery.
- **PROOF:** Glencoco breakdown of Alex Hormozi's cold calling advice: Hormozi warns new reps 'you're not good enough to be yourself' and advises copying the top rep exactly until beating their numbers or hitting 10,000 reps before changing anything. ([source](https://www.youtube.com/watch?v=jvFLW5EClgk))

### `SALES-255` — outbound_list_qualification (`PRIMARY`)
- **DON'T:** NEVER pour 1,000+ outbound dials into a prospect list without verifying early that contacts are active numbers and actual decision-makers.
- **WHEN:** Launching high-volume cold-calling blocks on a new or unvetted outbound lead list.
- **WHY:** Volume only accelerates skill and conversion against valid targets; dialing 1,000 dead numbers or non-decision-makers burns rep hours, yields zero valid feedback on pitch quality, and manufactures artificial slumps.
- **PROOF:** Glencoco breakdown of Alex Hormozi's cold calling advice: the presenter explicitly warns not to put 1,000 dials into a list that is completely dead or consists entirely of non-decision-makers. ([source](https://www.youtube.com/watch?v=jvFLW5EClgk))

### `SALES-257` — cold_call_slump_recovery (`PRIMARY`)
- **DON'T:** DO NOT grind blindly through a cold-calling slump or review only failed calls without re-listening to favorited 'hot-streak' call recordings.
- **WHEN:** Experiencing a multi-day or multi-week sales slump on an outbound dialing platform with call recording.
- **WHY:** During hot streaks reps unconsciously execute micro-pauses, pacing, and vocal conviction that vanish under slump stress; without 'game tape' of peak calls to mirror, reps cannot diagnose or replicate the delivery nuances that closed deals.
- **PROOF:** Glencoco breakdown of Alex Hormozi's cold calling advice: the practitioner favorites hot-streak calls in their dialer platform and replays that 'game tape' during slow weeks or months to recover the subtle pauses and tonality changes that drove closes. ([source](https://www.youtube.com/watch?v=jvFLW5EClgk))

### `SALES-258` — outbound_voicemail_workflow (`PRIMARY`)
- **DON'T:** NEVER leave manual one-off voicemails across thousands of high-volume cold dials; use an automated drop-voicemail tool and reserve custom manual voicemails (like referencing a local competitor) for small, tightly targeted lists.
- **WHEN:** Running outbound phone cadences where large numbers of prospects go to voicemail.
- **WHY:** Manually recording personalized voicemails on a 1,000+ call list destroys dial velocity and daily connect volume, whereas drop-voicemail automation preserves throughput at scale and restricts high-effort hooks to small lists.
- **PROOF:** Glencoco breakdown of Alex Hormozi's cold calling advice: when discussing the 'calling about [competitor]' callback hook, the practitioner specifies using a drop-voicemail tool to send hundreds automatically on high-volume campaigns and reserving manual voicemails for smaller, tight lists. ([source](https://www.youtube.com/watch?v=jvFLW5EClgk))

### `SALES-259` — setter_closer_crm_handoff (`PRIMARY`)
- **DON'T:** NEVER hand off a cold-booked prospect from an appointment setter to a closer without meticulous CRM notes covering the exact pain hook and personal rapport context.
- **WHEN:** Transitioning a prospect booked via cold outreach from an SDR/setter to an account executive or closer.
- **WHY:** Without detailed CRM notes establishing a conversational 'beachhead' and documenting why the prospect took the call, the closer enters blind, forces the buyer to repeat discovery, loses rapport momentum, and drops the close rate.
- **PROOF:** Glencoco breakdown of Alex Hormozi's cold calling advice: the practitioner explains training setters to log meticulously detailed CRM notes so closers have a 'nice beachhead' on warm handoffs covering personal rapport and why the prospect took the call. ([source](https://www.youtube.com/watch?v=jvFLW5EClgk))

### `SALES-260` — outbound_pre_call_intel (`PRIMARY`)
- **DON'T:** DO NOT dial cold prospects blind without pre-surfacing LinkedIn profile, company size, location, and recent company news directly in the setter's call dashboard.
- **WHEN:** Setting up an outbound setter workspace or initiating cold-call blocks on B2B/SMB targets.
- **WHY:** Because cold prospects grant only seconds to overcome stranger danger, hunting for basic firmographics mid-call creates awkward dead air and eliminates the rapid personalization needed to earn a 30-second hearing.
- **PROOF:** Glencoco breakdown of Alex Hormozi's cold calling advice: the practitioner highlights surfacing prospect LinkedIn, recent company news, company size, and location in the setter's dashboard before placing calls so personalization is immediate. ([source](https://www.youtube.com/watch?v=jvFLW5EClgk))

### `SALES-021` — brand_differentiation (`ENCYC`)
- **DON'T:** NEVER allow product differentiation, brand attributes, or trademarks to erode into genericized equivalents in buyers' perception.
- **WHEN:** Selling a branded or differentiated offering in a market shifting from monopolistic competition toward perfect competition.
- **WHY:** Once buyers view competing goods as functionally indistinguishable, they default to buying the cheapest option, destroying brand value and eliminating the producer's ability to command price premiums.
- **PROOF:** when products become more similar from a buyer's point of view, they will tend to buy the cheapest... Commoditization can be the desired outcome of an entity in the market, or it can be an unintentional outcome that no party actively sought to achieve, such as when trademarks become genericized... Branded producers often suffer under commoditization, since the value of the brand (and ability to command price premiums) can be weakened. ([source](https://en.wikipedia.org/wiki/Commoditization))

### `SALES-022` — channel-discounting (`ENCYC`)
- **DON'T:** DO NOT use steep trade-loading discounts to force quota volume into distributors at the expense of prospect qualification.
- **WHEN:** Sales reps under short-term quota pressure rely on deep wholesale price cuts to offload excess inventory into channel partners.
- **WHY:** Discount-driven volume stops reps from qualifying buyers properly, slashes unit profitability, and leaks underpriced inventory into unauthorized gray market channels that cannibalize primary full-price sales.
- **PROOF:** Wikipedia entry on Channel stuffing noting margin erosion, abandoned prospect qualification, and unauthorized gray market emergence from trade-loading discounts. ([source](https://en.wikipedia.org/wiki/Channel_stuffing))

### `SALES-023` — channel-quota-management (`ENCYC`)
- **DON'T:** DO NOT push more inventory into distribution channels than end-customer demand can clear ("channel stuffing" / "trade loading") to meet short-term revenue quotas.
- **WHEN:** B2B or wholesale sales organizations compensated on near-term sell-in shipments to distributors rather than end-market sell-through.
- **WHY:** Distributors return unsold stock, saddling the manufacturer with carrying costs and backlogs; demand whipsaws into troughs that force costly factory overtime followed by shutdowns while the sales team spirals trying to outrun prior overselling.
- **PROOF:** Wikipedia entry on Channel stuffing / trade loading documenting distributor returns, inventory backlogs, and alternating overtime and factory shutdown cycles. ([source](https://en.wikipedia.org/wiki/Channel_stuffing))

### `SALES-024` — channel_broker_governance (`ENCYC`)
- **DON'T:** DO NOT delegate deal negotiation or asset brokerage to an agent with misaligned fees under asymmetric information and absent monitoring.
- **WHEN:** Using third-party brokers, channel intermediaries, or delegated negotiators who possess more transaction information than the principal and face divergent payoffs.
- **WHY:** When the principal cannot observe agent actions or private information and lacks aligned incentives, the agent rationally pursues personal commission or effort-minimization at the principal's expense, generating systematic agency loss through moral hazard and adverse selection.
- **PROOF:** Wikipedia 'Principal–agent problem': documented agency costs across brokers versus buyers/sellers and corporate executives versus shareholders driven by moral hazard (hidden actions) and adverse selection (hidden information). ([source](https://en.wikipedia.org/wiki/Principal%E2%80%93agent_problem))

### `SALES-025` — competitive_dynamics (`ENCYC`)
- **DON'T:** NEVER try to outlast an industry-dominant incumbent in a loss-making price war from a position of inferior market power and capital.
- **WHEN:** A dominant incumbent deliberately sets unrealistically low, loss-making prices to undercut rivals.
- **WHY:** Sustained below-cost price wars structurally favor the dominant firm, inflicting unsustainable per-unit losses on smaller rivals until they are forced to exit and cede higher entry barriers.
- **PROOF:** the prices are set unrealistically low to ensure competitors are unable to effectively compete with the dominant firm without suffering a substantial loss. The aim is to force existing or potential competitors within the industry to abandon the market... as the price war favours the dominant firm, consumers will be forced to accept fewer options and higher prices for the same goods and services in the monopolistic market. ([source](https://en.wikipedia.org/wiki/Predatory_pricing))

### `SALES-026` — competitive_dynamics (`ENCYC`)
- **DON'T:** NEVER initiate or reflexively match repeated competitor price cuts in an undifferentiated market to chase or defend short-term volume.
- **WHEN:** Competing in an industry where rivals promptly match or undercut discounts, triggering "price-cutting momentum".
- **WHY:** Retaliatory matching locks firms into a downward price spiral that compresses margins to unsustainable levels; even after cuts stop, participants struggle to recover lost profits or hold the market share they fought over.
- **PROOF:** leads to a cycle, where each competitor attempts to match or undercut the price of the other. Competitors are driven to follow the initial price-cut due to the downward pricing pressure, referred to as "price-cutting momentum"... can have a negative impact on the companies involved by reducing their profit margins. Moreover, the negative effects of price wars on companies can extend beyond the short term, as the companies involved may struggle to recover their lost profits and maintain their market share. ([source](https://en.wikipedia.org/wiki/Price_war))

### `SALES-028` — Deal Qualification & Pricing Decisions (`ENCYC`)
- **DON'T:** DO NOT factor unrecoverable retrospective costs (past pursuit hours, custom POC engineering, or already-paid legacy spend) into forward-looking B2B deal continuation, discounting, or walk-away decisions.
- **WHEN:** Any commercial negotiation, custom enterprise POC, or contract renewal decision where substantial unrecoverable time or capital has already been spent.
- **WHY:** Already-incurred expenditures remain identical regardless of which future option is selected; weighting sunk costs corrupts marginal prospective expected-value comparison and traps teams in value-destroying continuations instead of walking away or pivoting to the highest-EV alternative.
- **PROOF:** Wikipedia "Sunk cost" (Bygones principle): classical microeconomic theory establishes that only avoidable prospective costs affect rational future decisions, whereas factoring sunk costs distorts decision-makers into throwing good future money after bad. ([source](https://en.wikipedia.org/wiki/Sunk_cost))

### `SALES-029` — deal-valuation-batna (`ENCYC`)
- **DON'T:** DO NOT value an enterprise deal solely on nominal contract price without quantifying your BATNA and WATNA adjusted for execution risk and time value.
- **WHEN:** Evaluating B2B contracts with multi-period payouts, counterparty delivery risk, or strategic partner dependencies.
- **WHY:** Omitting counterparty fulfillment likelihood, time value of money, and ongoing relationship equity distorts both your walk-away floor (BATNA) and worst-case downside (WATNA), causing negotiators to sign risky nominal deals or misjudge bilateral leverage.
- **PROOF:** Wikipedia entry on Best alternative to a negotiated agreement (BATNA), highlighting valuation errors when relationship value, time value of money, and fulfillment likelihood are omitted. ([source](https://en.wikipedia.org/wiki/Best_alternative_to_a_negotiated_agreement))

### `SALES-048` — high_tech_gtm (`ENCYC`)
- **DON'T:** NEVER assume early-market adoption of an innovative high-tech product automatically translates into mainstream customer adoption without crossing a distinct market gap.
- **WHEN:** Transitioning an innovative high-tech product from early-adopter sales into mainstream enterprise or consumer segments.
- **WHY:** An explicit adoption gap ("the chasm") separates early and mainstream markets, causing go-to-market motions that fail to adjust for mainstream buyer requirements to stall between segments.
- **PROOF:** examines the market dynamics faced by innovative new products, with a particular focus on the "chasm" or adoption gap that lies between early and mainstream markets... Real-world examples of companies that have struggled in the chasm are also provided. ([source](https://en.wikipedia.org/wiki/Crossing_the_Chasm))

### `SALES-050` — innovation_strategy (`ENCYC`)
- **DON'T:** NEVER assign early-stage disruptive innovation development to large incumbent teams governed by near-term profitability and sustaining-innovation priorities.
- **WHEN:** An established market-leading firm attempts to incubate a nascent disruptive technology while defending existing market share.
- **WHY:** Early disruptive initiatives lack immediate profitability and compete for scarce resources needed for sustaining innovations against current rivals, so incumbent incentives and large-team dynamics starve them while small outsider startups capture the disruption.
- **PROOF:** The business environment of market leaders does not allow them to pursue disruptive innovations when they first arise, because they are not profitable enough at first and because their development can take scarce resources away from sustaining innovations (which are needed to compete against current competition). Small teams are more likely to create disruptive innovations than large teams. ([source](https://en.wikipedia.org/wiki/Disruptive_innovation))

### `SALES-051` — innovation_strategy (`ENCYC`)
- **DON'T:** NEVER classify an expensive luxury breakthrough or an incremental generational product upgrade as a disruptive innovation capable of displacing a mass-market category.
- **WHEN:** Forecasting whether a high-priced luxury launch or an evolutionary upgrade to an existing product line will unseat entrenched substitutes.
- **WHY:** Luxury pricing and incremental upgrades neither enter at the bottom of an existing market nor establish a broader affordable value network; entrenched alternatives remain undisplaced until mass-market affordability is achieved.
- **PROOF:** the first automobiles in the late 19th century were not a disruptive innovation, because early automobiles were expensive luxury items that did not disrupt the market for horse-drawn vehicles. Mass production made automobiles affordable to a wider group of buyers, allowing them to compete with horse-drawn vehicles. Another example of a product that is not disruptive innovation is the iPhone 18. This product was created to upgrade something that has already been in use... ([source](https://en.wikipedia.org/wiki/Disruptive_innovation))

### `SALES-052` — innovation_strategy (`ENCYC`)
- **DON'T:** NEVER dismiss a nascent disruptive innovation as low-impact merely because its R&D takes longer and carries higher failure risk than incremental engineering.
- **WHEN:** Benchmarking a pre-commercial disruptive technology against conventional incremental or architectural product roadmaps.
- **WHY:** Disruptive processes hide their eventual velocity behind slower, riskier development cycles, but once deployed they achieve substantially faster market penetration and greater impact on established incumbents than incremental innovations.
- **PROOF:** A disruptive process can take longer to develop than by the conventional approach and the risk associated with it is higher than the other more incremental, architectural or evolutionary forms of innovations, but once it is deployed in the market, it achieves a much faster penetration and higher degree of impact on the establ ([source](https://en.wikipedia.org/wiki/Disruptive_innovation))

### `SALES-053` — market_entry (`ENCYC`)
- **DON'T:** NEVER enter a market segment as a fast-follower expecting to displace an entrenched first-mover solely by replicating its product model.
- **WHEN:** Launching a challenger into a segment already occupied by an established initial entrant.
- **WHY:** First-movers lock in early resources, brand recognition, and loyal customer bases before followers arrive, allowing them to defend and retain their market share most of the time against latecomer attempts to capitalize on their success.
- **PROOF:** First-mover advantage enables a company or firm to establish strong brand recognition, customer loyalty, and early purchase of resources before other competitors enter the market segment... These followers are also aiming to gain market share; however, most of the time the first-movers will already have an established market share, with a loyal customer base that allows them to maintain their market share. ([source](https://en.wikipedia.org/wiki/First-mover_advantage))

### `SALES-060` — procurement_risk (`ENCYC`)
- **DON'T:** NEVER treat or price-compare differentiated products as interchangeable commodities solely on lowest price when unpriced quality gaps carry severe failure risk.
- **WHEN:** Evaluating, positioning, or buying premier offerings in health, safety, and security markets.
- **WHY:** False commoditization obscures substantive value differences across tiers, inducing lowest-price selection that exposes buyers and end users to material health, safety, or security hazards.
- **PROOF:** However, false commoditization can create substantial risk when premier products do have substantial value to offer, particularly in health, safety and security. ([source](https://en.wikipedia.org/wiki/Commoditization))

### `SALES-062` — promotional-compliance (`ENCYC`)
- **DON'T:** DO NOT advertise an unavailable low-priced anchor offer to lure leads into a sales funnel and pressure them onto a pricier or inferior substitute ("bait-and-switch").
- **WHEN:** Lead-generation pricing or promotional offers where advertised inventory or terms are withheld at point of purchase to force an upsell or downgrade.
- **WHY:** Weaponizing a buyer's sunk search costs to force acceptance of an unadvertised higher-cost or lower-quality substitute constitutes commercial fraud, destroying commercial credibility and creating legal exposure.
- **PROOF:** Wikipedia entry on Bait-and-switch, classifying the tactic as commercial fraud with documented cases dating back to Zhang Yingyu's The Book of Swindles (c. 1617). ([source](https://en.wikipedia.org/wiki/Bait-and-switch))

### `SALES-063` — promotional_pricing (`ENCYC`)
- **DON'T:** NEVER run a loss-leader promotion without maintaining continuous joint account tracking across both the discounted leader SKU and attached profitable goods.
- **WHEN:** Pricing a traffic-driving SKU below its minimum profit margin (or cost) to stimulate cross-selling of higher-margin items.
- **WHY:** Because the leader item yields sub-minimum margin or direct loss, overall profitability depends entirely on attached basket purchases; without ongoing joint accounting across both buckets, unmonitored promos quietly generate an overall net loss.
- **PROOF:** The vendor expects that the typical customer will purchase other goods at the same time as the loss leader and that the profit made on these goods will be such that an overall profit is generated for the vendor. The vendor tries to maintain a current analysis of its accounts for both the loss leader and the associated goods, so it can monitor how well the scheme is doing to avoid an overall net loss. ([source](https://en.wikipedia.org/wiki/Loss_leader))

### `SALES-066` — regulatory_arbitrage (`ENCYC`)
- **DON'T:** NEVER compete for economic activity, trade, or investment by incrementally lowering labor, tax, or environmental standards to cut costs.
- **WHEN:** Operating or policy-setting in mobile global value chains (such as textile manufacturing) where rivals can match every cost-cutting concession.
- **WHY:** Unlike traditional competition that improves goods and services, competitive standard-cutting forces all participants to progressively degrade labor enforcement, tax bases, and environmental protections merely to stay cost-competitive without product improvement.
- **PROOF:** companies, or governments compete by incrementally lowering standards or regulations to reduce costs in order to attract economic activity. This can include labor laws and enforcement, tax rates, and environmental regulations. The race to the bottom phenomenon is in contrast with traditional competition, which tends to improve goods and services. ([source](https://en.wikipedia.org/wiki/Race_to_the_bottom))

### `SALES-071` — sales_incentive_design (`ENCYC`)
- **DON'T:** NEVER tie sales commissions, partner rebates, or procurement bounties to a raw, unvalidated count metric that agents can manufacture more cheaply than the payout.
- **WHEN:** Structuring variable compensation, channel bounties, or vendor incentives where agents control or can fabricate the measured proxy output.
- **WHY:** Agents rationally optimize the rewarded proxy rather than the principal's net outcome, deliberately manufacturing the underlying problem to farm payouts (the cobra effect); terminating the program then dumps accumulated inventory and leaves the problem worse than baseline.
- **PROOF:** Wikipedia 'Perverse incentive': British Raj Delhi cobra bounty caused locals to breed cobras for income and release them once the bounty was canceled, increasing wild snakes; similarly seen in the 1902 Great Hanoi Rat Massacre 1-cent tail bounty. ([source](https://en.wikipedia.org/wiki/Perverse_incentive))

## Tier B — Behavioral, Cognitive & Social Mechanics (70)

### `SALES-080` — closing_commitments (`PRIMARY`)
- **DON'T:** Do not phrase an urgent, deadline-bound commitment or payment request as a "yes" question when you can flip it into a no-oriented question ("Are you against...").
- **WHEN:** Requesting an immediate, time-sensitive commitment or payment across time zones before inventory expires or a deadline closes.
- **WHY:** A "yes"-framed ask triggers commitment hesitation and slow deliberation, risking missed deadlines, whereas flipping to "Are you against..." lowers psychological friction and prompts fast, decisive action.
- **PROOF:** Chris Voss in "The 6 Deadly Negotiation Mistakes You’re Probably Making (Former FBI Expert Explains) Ft. Chris Voss (Part 2)": recounts emailing Robert Herjavec "Are you against committing for three tickets now? Are you against paying for those tickets before the start of business tomorrow" ahead of a 3-hour time-zone deadline, receiving an affirmative commitment in under 30 minutes and payment within the hour after 5:00 PM in Los Angeles. ([source](https://www.youtube.com/watch?v=zDyTHye3Y0c))

### `SALES-081` — cold-outbound-video (`PRIMARY`)
- **DON'T:** DO NOT send unsolicited AI-personalized videos where a stranger addresses cold prospects by name as if they already have a warm relationship.
- **WHEN:** Cold outbound outreach to prospects who have no prior relationship or opt-in context with the sender.
- **WHY:** Simulated familiarity puts a human face on data-scraping and hypertargeting, triggering visceral privacy discomfort and perceived manipulation that makes prospects reject the sender more harshly than they would plain text.
- **PROOF:** HN user spywaregorilla on Launch HN: Tavus (YC S21), noting that automated strangers speaking a recipient's name puts a human face on hypertargeting and feels manipulative even if paid actors recorded it. ([source](https://news.ycombinator.com/item?id=28037322))

### `SALES-082` — compliance_defense_liking (`PRIMARY`)
- **DON'T:** Do NOT allow rapport, compliments, shared hobbies, or physical attractiveness ('halo effect') to merge your assessment of a seller with your assessment of their offer.
- **WHEN:** Being pitched by charming salespeople, attractive models, or acquaintances in social selling settings.
- **WHY:** Manufactured or genuine liking transfers interpersonal trust onto an unexamined request, causing you to buy the 'charming package' instead of evaluating the offer's objective terms.
- **PROOF:** Robert Cialdini, 'The 7 Secrets of Persuasion' (Part 2), analyzing the Liking principle and Tupperware parties, advising buyers to ask: 'Do I like the product or just the person selling it?' ([source](https://www.youtube.com/watch?v=2442_EHlDw4))

### `SALES-083` — compliance_defense_reciprocity (`PRIMARY`)
- **DON'T:** Do NOT make a purchase or compliance commitment right after accepting an unsolicited gift, sample, or small favor without consciously discounting the induced obligation.
- **WHEN:** Interacting with salespeople, marketers, or fundraisers who open with a small complimentary item or favor.
- **WHY:** Receiving even a minor unsolicited gift triggers an evolved social-indebtedness reflex that pressures you to relieve the awkward obligation by agreeing to a disproportionately larger request.
- **PROOF:** Robert Cialdini, 'The 7 Secrets of Persuasion' (Part 1), detailing the Reciprocity 'click-whirr' trigger in grocery free samples, free ebooks for email addresses, and car salespeople offering coffee while browsing. ([source](https://www.youtube.com/watch?v=2442_EHlDw4))

### `SALES-084` — compliance_defense_scarcity (`PRIMARY`)
- **DON'T:** Do NOT commit to an offer during the emotional surge triggered by scarcity framing without separating functional usefulness from mere rarity.
- **WHEN:** Evaluating limited-quantity, limited-time, or exclusive offers.
- **WHY:** Scarcity induces an emotional arousal spike that crowds out analytical evaluation of utility, driving purchases motivated by rarity itself rather than the offer's true merits.
- **PROOF:** Robert Cialdini, 'The 7 Secrets of Persuasion' (Part 3), instructing buyers under Scarcity pressure to calm the emotional surge and ask whether they want the item for its actual use or simply because it is rare. ([source](https://www.youtube.com/watch?v=2442_EHlDw4))

### `SALES-085` — founder-discovery-calls (`PRIMARY`)
- **DON'T:** DO NOT pitch logical product arguments in outbound or early discovery calls before disarming the prospect's interruption defense and getting them to articulate a real problem.
- **WHEN:** Cold outreach or unrequested sales conversations where the prospect did not initiate the search for a solution.
- **WHY:** When the prospect's brain frames the salesperson as an unwanted interruption, the most urgent problem they want to solve is ending the call; logical product arguments are routed straight to /dev/null and produce zero conversion.
- **PROOF:** HN user btilly citing Oren Klaff's Pitch Anything and his wife's sales shift—moving from unsolicited logical problem-solving (zero sales) to playfully eliciting a prospect-owned problem first. ([source](https://news.ycombinator.com/item?id=18241160))

### `SALES-086` — Founder-Led Sales & Discovery (`PRIMARY`)
- **DON'T:** DO NOT frame early B2B discovery and founder-led sales conversations around pitching "how to sell MY solution" instead of "how to help the customer solve THEIR problem together."
- **WHEN:** Technical founders or non-sales leaders running outbound and early discovery calls with B2B prospects who actively avoid vendor outreach ("customers don't want to talk to you").
- **WHY:** Prospects default to defensive avoidance when treated as targets of a solution pitch; shifting to collaborative problem-solving removes adversarial friction and activates internal champions who want help resolving their workflow bottleneck.
- **PROOF:** Launch HN: Accord (YC W20) CTO (`waynepan`), recounting that resetting expectations from pitching "MY solution" to jointly solving "THEIR problem" was required to overcome baseline buyer avoidance in founder-led sales. ([source](https://news.ycombinator.com/item?id=29265591))

### `SALES-088` — outbound-personalization (`PRIMARY`)
- **DON'T:** DO NOT mistake early conversion lift from AI-generated placeholder-variable videos for durable personalization.
- **WHEN:** Running scaled outbound sales campaigns that rely on automated template substitution (name, company) rather than genuine prospect-specific content.
- **WHY:** Early lift comes from novelty arbitrage while recipients still assume manual effort; once buyers recognize the synthetic placeholder pattern, perceived effort drops to zero and response rates collapse just like templated mail-merge spam.
- **PROOF:** HN user colinmorelli on Launch HN: Tavus (YC S21), comparing templated variable-substitution videos to transparent mail-merge spam ("I'm really interested in what you're doing at Stealth Startup"). ([source](https://news.ycombinator.com/item?id=28037322))

### `SALES-091` — price_framing_and_anchoring (`PRIMARY`)
- **DON'T:** Do not present a price or fee in isolation from the buyer's ongoing per-day or per-week cost of delay or inaction.
- **WHEN:** When presenting a fee, service price, or salary figure that initially triggers buyer sticker shock.
- **WHY:** An unanchored upfront dollar figure looks large in isolation ("sounds like a lot of money"), keeping the buyer resistant unless compared directly against the recurring weekly loss or delay cost that the expenditure eliminates.
- **PROOF:** Career coach Andy in "How to Negotiate Salary After Job Offer | Show Your Value in a Counteroffer" illustrates overcoming sticker shock on a $797 program by comparing it to losing $1,000/week while unemployed ("you make that in four days... are you telling me I can't help you find your job four days faster"), calling it a "micro dot" of the same value-framing principle. ([source](https://www.youtube.com/watch?v=SjvS20YqUJ4))

### `SALES-103` — negotiation_simulator_validation (`PRIMARY`)
- **DON'T:** NEVER rely on solver reasoning benchmarks or move-level trajectory diversity to validate an LLM acting as a human negotiation simulator.
- **WHEN:** When deploying or testing LLMs with reasoning modes enabled as stakeholder or negotiator samplers in deal-making simulations.
- **WHY:** Reasoning mode induces plausible-looking varied moves, frequent concessions, and distinct paths every run while failing to close deals in 15 of 15 runs; trajectory diversity checks pass models whose outcome distribution never changes because solver strength does not predict sampler fidelity.
- **PROOF:** Diversity Without Fidelity: A Solver-Sampler Mismatch in Multi-Agent LLM Negotiation Simulation (with reasoning on, one model family varied moves and conceded in most runs yet ended without agreement in 15 of 15 runs). ([source](http://arxiv.org/abs/2604.11840v3))

### `SALES-121` — lowball_counter_handling (`PRIMARY`)
- **DON'T:** NEVER immediately justify your price or offer a concession the moment a buyer presents an unacceptably low offer.
- **WHEN:** Immediately after a counterparty puts a below-target price or rate on the table during active negotiation.
- **WHY:** Jumping straight into defensive arguments or counter-proposals relieves the buyer's discomfort and signals willingness to meet halfway, whereas deliberate silence and visible disappointment force the buyer to fill the vacuum with budget-squeeze concessions before you expend any leverage.
- **PROOF:** Workplace.SE "Does the first person to mention a number in a salary negotiation lose?" (+258 answer): responding to a low offer solely with silence, "Hmmm", and a downcast expression yielded "instant improvements" from the counterparty. ([source](https://workplace.stackexchange.com/questions/183/does-the-first-person-to-mention-a-number-in-a-salary-negotiation-lose))

### `SALES-122` — boundary_and_ultimatum_framing (`PRIMARY`)
- **DON'T:** DO NOT issue explicit ultimatums or threaten legal/regulatory action to force a counterparty to fix a breach or bad condition.
- **WHEN:** When a counterparty creates an unacceptable or unlawful operating condition that you want corrected without triggering immediate rupture.
- **WHY:** Explicit demands and legal threats trigger defensive ego lock-in and adversarial escalation, lowering the chance of voluntary compliance; framing the boundary calmly in writing as a personal "deal-breaker" signals willingness to walk without making hostile demands, while external enforcement should be executed rather than threatened.
- **PROOF:** Workplace.SE "How do I professionally let my manager know I'll quit over cigarette smoke in the office?" (+216 answer): warns "Be careful of ultimatums" and "Don't threaten lawsuits or regulatory committees," prescribing written "deal-breaker" framing instead. ([source](https://workplace.stackexchange.com/questions/138634/how-do-i-professionally-let-my-manager-know-ill-quit-over-cigarette-smoke-in-th))

### `SALES-125` — leverage_and_switching_costs (`PRIMARY`)
- **DON'T:** DO NOT reveal personal financial obligations, fixed debt commitments, or limited outside mobility to a counterparty during active tenure.
- **WHEN:** When requesting financial verification or negotiating renewals with a counterparty who holds pricing power over your primary cashflow.
- **WHY:** Once the counterparty knows your exact fixed obligations, loan lock-in, and lack of local alternatives, they infer your switching cost is prohibitive and lose economic incentive to increase compensation regardless of performance.
- **PROOF:** Workplace.SE "Is it ethical for an Employer to use personal (financial) information in negotiating salary?" (+109 answer / +123 question): after employee requested mortgage paperwork, the CEO denied a raise despite strong performance because existing pay was "more than enough" to cover living costs. ([source](https://workplace.stackexchange.com/questions/67231/is-it-ethical-for-an-employer-to-use-personal-financial-information-in-negotia))

### `SALES-126` — post_signature_term_erosion (`PRIMARY`)
- **DON'T:** DO NOT stay silent and absorb a unilateral price cut imposed immediately after signing an agreement out of fear of rocking the boat.
- **WHEN:** When a counterparty announces a unilateral rate reduction shortly after contract signature and after you withdrew competing deals.
- **WHY:** Silent compliance does not earn goodwill—it signals that you are a pushover whose signed terms can be unilaterally altered without pushback, creating an enduring impression that degrades your leverage in every subsequent renewal or upsell.
- **PROOF:** Workplace.SE "Company cuts my salary immediately after I sign the offer letter" (+147 answer): warns that saying nothing after a 10% post-signature cut makes you "seem like a pushover" and permanently weakens future promotion and compensation leverage. ([source](https://workplace.stackexchange.com/questions/159926/company-cuts-my-salary-immediately-after-i-sign-the-offer-letter))

### `SALES-133` — competitive_leverage_deployment (`PRIMARY`)
- **DON'T:** NEVER cite a competing offer as leverage unless you are fully prepared to walk away immediately, nor ask for +25% above market without scope justification.
- **WHEN:** When deploying an external competing offer to extract an out-of-band price increase from a current client or employer paid near market.
- **WHY:** If the counterparty refuses to match and you stay anyway, your negotiation credibility is permanently destroyed; furthermore, managers rarely hold discretionary budget authority for a 25% above-market premium unless it is tied to formal scope expansion or tier reclassification.
- **PROOF:** Workplace.SE "Do I mention a competing offer when negotiating a raise?" (+57 answer / +82 question): stresses "To be successful in negotiation you need to be able to walk away" and notes a manager cannot grant a 25% above-market jump without title or responsibility justification. ([source](https://workplace.stackexchange.com/questions/33457/do-i-mention-a-competing-offer-when-negotiating-a-raise))

### `SALES-138` — trial_capacity_mispricing (`PRIMARY`)
- **DON'T:** NEVER sustain 60-hour workweeks just to pass a contract-to-permanent trial period for a role requiring fast context-switching you cannot maintain long-term.
- **WHEN:** When evaluating or surviving a contract-to-permanent conversion where baseline deliverables demand extreme overtime or heavy multitasking.
- **WHY:** Over-delivering during a trial via unsustainable 60-hour weeks masks a structural throughput mismatch and anchors management on inflated output; once burnout sets in post-conversion and hours normalize, the visible drop in delivery triggers a PIP and eventual exit.
- **PROOF:** Workplace.SE Q#81228 (+81): QA programmer worked 60-hour weeks to pass contract-to-permanent trial, burned out after permanent conversion, and was placed on a PIP for failing to sustain multi-tasking output. ([source](https://workplace.stackexchange.com/questions/81228/im-on-a-pip-but-really-need-this-job-should-i-ask-for-a-lower-salary))

### `SALES-139` — manager_authority_misread (`PRIMARY`)
- **DON'T:** DO NOT rely on a likable, newly certified manager's goodwill to save your role once she initiates her first formal PIP without understanding your technical workflow.
- **WHEN:** When reporting to a friendly, newly certified first-time manager (e.g., a new PM lacking domain depth) who places you on a PIP.
- **WHY:** Personal warmth from an inexperienced manager creates false security; because she lacks the technical fluency to recalibrate role fit informally and is managing her first PIP inside standard HR guardrails, her helpfulness cannot override the formal termination trajectory already in motion.
- **PROOF:** Workplace.SE Q#81228 (+81): employee trusted a 'very reasonable' newly certified PM who had 'no idea how programmers work' and had never managed a team or PIP before, yet still faced an HR-driven pre-termination PIP. ([source](https://workplace.stackexchange.com/questions/81228/im-on-a-pip-but-really-need-this-job-should-i-ask-for-a-lower-salary))

### `SALES-144` — linkedin_connection_outreach (`PRIMARY`)
- **DON'T:** DO NOT send an immediate sales pitch right after a B2B prospect accepts your LinkedIn connection request.
- **WHEN:** When initiating outbound social outreach to a B2B buyer or executive immediately upon connecting on LinkedIn.
- **WHY:** Opening with an immediate sales pitch violates the low-friction social norm of accepting a LinkedIn connection; prospects may leave the connection intact rather than disconnecting, but will refuse to respond.
- **PROOF:** Chris Orlob in Revenue Summit Interview Series (part 3): explicitly warning viewers that he connects openly on LinkedIn unless sent an immediate sales pitch, to which he will not respond. ([source](https://www.youtube.com/watch?v=Obq8fmnHxeM))

### `SALES-167` — early_salary_anchoring (`PRIMARY`)
- **DON'T:** NEVER provide a numeric salary requirement early in an interview process before receiving a formal offer from the hiring team.
- **WHEN:** When a recruiter or hiring screen asks for your target salary expectations before the team has committed to hiring you.
- **WHY:** Naming a number prematurely caps your compensation at roughly your stated requirement plus 5%, preventing you from discovering what the hiring manager's budget can actually pay once they decide they want you.
- **PROOF:** Patrick McKenzie (patio11) in "Salary Negotiation: Make More Money, Be More Valued" documents the broken standard funnel ("Get asked for salary requirements -> Get offered your salary requirement plus 5%") versus letting the hiring manager first propose a mutually fulfilling offer. ([source](https://www.kalzumeus.com/2012/01/23/salary-negotiation/))

### `SALES-168` — employer_cost_modeling (`PRIMARY`)
- **DON'T:** DO NOT evaluate your negotiation ask against base salary alone or treat $5,000–$15,000 bumps as a painful strain on the employer.
- **WHEN:** When deciding how aggressively to counter an initial job offer at an established firm or funded startup with multi-engineer payrolls.
- **WHY:** Because employers calculate hires in fully-loaded costs (salary plus taxes, benefits, retirement, healthcare, and overhead) and funded startups run $100,000+/month payrolls, small personal raises are rounding errors that do not threaten runway or offend HR; self-censoring forfeits risk-free pay.
- **PROOF:** Patrick McKenzie (patio11) in "Salary Negotiation: Make More Money, Be More Valued" explains that even a modest non-profit worker costs ~$4,000/month and engineers cost $10,000–$20,000/month fully loaded, making a $5,000 raise only ~3% of annual cost or 0.07% of team hiring budget. ([source](https://www.kalzumeus.com/2012/01/23/salary-negotiation/))

### `SALES-169` — hiring_manager_negotiation_dynamics (`PRIMARY`)
- **DON'T:** DO NOT soften or skip salary negotiation out of misplaced gratitude, fear of offending the hiring manager, or fear of being blackballed.
- **WHEN:** When receiving an offer directly from a hiring manager who controls departmental budget rather than personal funds.
- **WHY:** Hiring managers are incentivized to expand headcount budgets and manage high-powered talent rather than pinch $5k from company coffers; conceding out of politeness leaves money behind while declining an offer simply ends with handshakes and is forgotten within hours.
- **PROOF:** Patrick McKenzie (patio11) in "Salary Negotiation: Make More Money, Be More Valued" details how hiring manager "Bob" spends organizational budget—not personal cash—gets at best a trivial dinner for saving $5k, and actually gains higher status and next-quarter budget from hiring higher-paid staff. ([source](https://www.kalzumeus.com/2012/01/23/salary-negotiation/))

### `SALES-172` — total_compensation_fungibility (`PRIMARY`)
- **DON'T:** DO NOT restrict offer negotiations strictly to base cash while ignoring fungible perks, family time, or high-leverage task scope.
- **WHEN:** When negotiating total offer terms after base salary hits resistance or when non-cash conditions materially affect daily output and life quality.
- **WHY:** Narrowing the negotiation solely to base dollars wastes leverage on non-monetary concessions that cost the employer little budget but dramatically improve your autonomy, schedule, and career trajectory.
- **PROOF:** Patrick McKenzie (patio11) in "Salary Negotiation: Make More Money, Be More Valued" notes that within the decisive ~5-minute negotiation window, compensation spans money-fungible replacements, time with family, quality-of-life perks, and fulfilling assignments. ([source](https://www.kalzumeus.com/2012/01/23/salary-negotiation/))

### `SALES-177` — workplace_transactional_boundaries (`PRIMARY`)
- **DON'T:** DO NOT mistake affable interviewers, managers, or co-workers for personal friends during compensation, credit, or workload negotiations.
- **WHEN:** When friendly rapport develops during job interviews, performance reviews, project credit attribution, or requests for extra work hours.
- **WHY:** Assuming workplace camaraderie equals genuine friendship blinds you to ethical self-interest on the other side of the table, causing you to concede thousands in pay, lose ownership credit, or sacrifice personal time for colleagues advancing their own careers.
- **PROOF:** Patrick McKenzie (patio11) in "Don't Call Yourself A Programmer" warns that an affable 28-year-old interviewer making World of Warcraft banter is executing a commercial transaction to buy labor cheaply and will ethically talk down salary, claim project credit, or guilt-trip you into extra hours. ([source](https://www.kalzumeus.com/2011/10/28/dont-call-yourself-a-programmer/))

### `SALES-179` — offline_network_conversion (`PRIMARY`)
- **DON'T:** DO NOT keep high-value industry relationships purely online without converting key contacts into in-person meetings.
- **WHEN:** When cultivating professional contacts discovered via blogs, online forums like Hacker News, or email exchanges.
- **WHY:** Human psychology discounts purely digital ties compared to face-to-face trust; failing to attend meetups or conferences to shake hands caps how strongly peers and decision-makers back you for private backchannel opportunities.
- **PROOF:** Patrick McKenzie (patio11) in "Don't Call Yourself A Programmer" notes that even when online interactions already produced major financial wins through advice, meeting Hacker News and industry contacts in the flesh for a physical handshake creates a major step-up in the relationship. ([source](https://www.kalzumeus.com/2011/10/28/dont-call-yourself-a-programmer/))

### `SALES-180` — networking_venue_selection (`PRIMARY`)
- **DON'T:** DO NOT treat local technical user groups and industry conferences as interchangeable networking venues with the same crowd.
- **WHEN:** When allocating networking travel and time to reach hiring decision-makers or business partners in your industry.
- **WHY:** Showing up at user groups expecting the same budget-holding decision-maker audience found at industry conferences misallocates effort toward peers who lack hiring authority or commercial deal flow.
- **PROOF:** Patrick McKenzie (patio11) in "Don't Call Yourself A Programmer" specifically cautions that user groups draw a very different crowd than industry conferences (where broader business contacts and decision-makers gather) and requires optimizing accordingly. ([source](https://www.kalzumeus.com/2011/10/28/dont-call-yourself-a-programmer/))

### `SALES-184` — saas_pricing_page_ux (`PRIMARY`)
- **DON'T:** DO NOT force prospective B2B buyers into multi-variable pricing calculators (e.g., server count plus website count) before they can choose a plan.
- **WHEN:** Designing self-serve SaaS pricing pages for buyers who may lack exact internal asset counts or need fast purchasing approval.
- **WHY:** Multi-variable calculators force prospects to gather unknown internal metrics and run capacity planning before buying, stalling conversion compared to a simple grid that lets them pick a plan with one decision in 30 seconds.
- **PROOF:** Patrick McKenzie (patio11) in "Doubling SaaS Revenue By Changing The Pricing Model", contrasting Server Density's old two-input calculator against their 30-second plan grid. ([source](https://www.kalzumeus.com/2012/08/13/doubling-saas-revenue/))

### `SALES-187` — saas_billing_predictability (`PRIMARY`)
- **DON'T:** NEVER make a B2B customer's monthly SaaS bill fluctuate unpredictably with routine day-to-day technical team activity.
- **WHEN:** Selling recurring operations or monitoring software where sysadmins modify infrastructure independently of finance or procurement.
- **WHY:** Variable per-resource billing creates budget uncertainty every time engineers spin resources up or down, adding ongoing purchasing friction that disappears under predictable fixed-tier monthly pricing.
- **PROOF:** Patrick McKenzie (patio11) explaining why predictable fixed plans beat variable per-server billing for corporate buyers at Server Density. ([source](https://www.kalzumeus.com/2012/08/13/doubling-saas-revenue/))

### `SALES-191` — saas_pricing_experimentation_risk (`PRIMARY`)
- **DON'T:** DO NOT skip A/B testing SaaS pricing changes out of unfounded fear that price testing is illegal or will cause permanent customer backlash.
- **WHEN:** Deciding whether to split-test new SaaS packaging or higher price floors on live website traffic.
- **WHY:** Avoidance leaves 2x revenue gains untested because virtually no one prices right on the first try, whereas the rare customer who discovers a live split test can simply be offered whichever pricing model is more advantageous to them with no lasting fallout.
- **PROOF:** Patrick McKenzie (patio11) noting Server Density resolved three customer inquiries about their live VWO price test by offering the advantageous model with zero lasting complaints. ([source](https://www.kalzumeus.com/2012/08/13/doubling-saas-revenue/))

### `SALES-195` — saas_customer_discovery_support (`PRIMARY`)
- **DON'T:** DO NOT optimize a B2B SaaS funnel for low-ARPU volume if you depend on customer conversations to guide your product and marketing roadmap.
- **WHEN:** Weighing support workload and customer-discovery access between low-floor variable plans ($13/month) and tiered plans ($99-$499/month).
- **WHY:** Low-price variable buyers refuse discovery conversations and clog support demanding immediate password resets, whereas paid experts on higher plans readily hop on phone calls to discuss requirements that directly inform your product and marketing roadmap.
- **PROOF:** Patrick McKenzie (patio11) reporting Dave at Server Density's contrast between cooperative $99-$499 plan experts and hostile variable-pricing password-reset tickets. ([source](https://www.kalzumeus.com/2012/08/13/doubling-saas-revenue/))

### `SALES-198` — saas_demo_pain_framing (`PRIMARY`)
- **DON'T:** NEVER demonstrate a SaaS capability without first spending at most 10 seconds framing the exact buyer pain it solves via a peer challenge or discovery callback.
- **WHEN:** Introducing any individual feature or capability during a 45-minute SaaS sales demo.
- **WHY:** When you show software without an upfront 10-second pain frame, the buyer's primary thought becomes "what problem does this solve for me?"—a failure mode that bores buyers, destroys perceived value, and drives them toward competitors.
- **PROOF:** Caliber (Formerly pclub.io) in "8 Sales Demo Tips That Closed $100,000,000 Worth of SaaS [part 1]", teaching the "F" (Frame the pain in 10 seconds max) step of the FAVORITE framework used to close Gong's first $100M in SaaS ARR. ([source](https://www.youtube.com/watch?v=GCvGtkgqK0Q))

### `SALES-199` — saas_demo_pain_amplification (`PRIMARY`)
- **DON'T:** DO NOT transition straight from framing a pain into clicking through your product UI without first asking "how are you handling that issue today?"
- **WHEN:** Immediately after delivering the 10-second pain frame for a capability in a live SaaS demo.
- **WHY:** Skipping the follow-up question prevents the buyer from expanding and ruminating on their current workflow pain, leaving the problem unsolidified in their own words before you attempt to pitch the fix.
- **PROOF:** Caliber (Formerly pclub.io) in "8 Sales Demo Tips That Closed $100,000,000 Worth of SaaS [part 1]", detailing the "A" (Ask a question) step of the FAVORITE demo framework created while scaling Gong. ([source](https://www.youtube.com/watch?v=GCvGtkgqK0Q))

### `SALES-200` — saas_demo_outcome_visualization (`PRIMARY`)
- **DON'T:** NEVER start clicking around in a "whiz-bang" feature before prompting the buyer with an "Imagine..." value statement to visualize the desired outcome.
- **WHEN:** Right after the buyer explains how they currently handle the framed pain and immediately before showing the UI for that capability.
- **WHY:** Jumping directly into software clicks before building a "mental movie" of the target outcome strips the feature of context and leaves buyers indifferent instead of eager to consume how the capability works.
- **PROOF:** Caliber (Formerly pclub.io) in "8 Sales Demo Tips That Closed $100,000,000 Worth of SaaS [part 1]", presenting the "V" (Visualize the outcome) step of the FAVORITE framework used at Gong. ([source](https://www.youtube.com/watch?v=GCvGtkgqK0Q))

### `SALES-202` — saas_discovery_first_five_minutes (`PRIMARY`)
- **DON'T:** DO NOT start asking discovery questions without spending the first 5 minutes setting rules of engagement on call objective, agenda, and end-of-call decision.
- **WHEN:** Opening the first 5 minutes of a 30-minute or 45-minute SaaS discovery or sales call.
- **WHY:** What you do in the first 5 minutes governs the next 25–40 minutes; skipping upfront expectation management drastically raises the odds that the call derails with the buyer getting agitated by questions or interrupting with "Just show me the product."
- **PROOF:** Caliber (Formerly pclub.io) in "The Perfect 'Script' For the First 5 Minutes of Your SaaS Sales Call [part 1]", showing how rules-of-engagement alignment prevents buyer agitation and premature product-demo demands. ([source](https://www.youtube.com/watch?v=1QGiYd1dFS8))

### `SALES-203` — saas_discovery_agenda_alignment (`PRIMARY`)
- **DON'T:** DO NOT conflate agreeing on the call's objective with aligning on the agenda; explicitly align on the specific discussion line items that serve that objective.
- **WHEN:** Establishing rules of engagement during the first 5 minutes of a SaaS discovery call.
- **WHY:** Even if a buyer agrees to a high-level outcome, failing to align on the concrete line items you will cover leaves them unprepared for diagnostic probing and recreates friction when you start digging into their problems.
- **PROOF:** Caliber (Formerly pclub.io) in "The Perfect 'Script' For the First 5 Minutes of Your SaaS Sales Call [part 1]", separating Key #1 (align on the objective/outcome) from Key #2 (align on the agenda line items in service of that objective). ([source](https://www.youtube.com/watch?v=1QGiYd1dFS8))

### `SALES-204` — saas_discovery_end_decision_alignment (`PRIMARY`)
- **DON'T:** DO NOT finish your first-5-minutes alignment without getting mutual agreement on the decision you will make at the end of the call (unless already baked into the objective).
- **WHEN:** Completing upfront expectation setting at the start of a SaaS discovery call when the objective does not already specify the exit decision.
- **WHY:** If you omit aligning on the end-of-call decision upfront, you have no mutually agreed anchor to call back to when the clock runs down, turning the close of the call into an awkward, unproductive scramble.
- **PROOF:** Caliber (Formerly pclub.io) in "The Perfect 'Script' For the First 5 Minutes of Your SaaS Sales Call [part 1]", detailing Key #3 (aligning on the end-of-call decision so you can call back to it at the end of the call). ([source](https://www.youtube.com/watch?v=1QGiYd1dFS8))

### `SALES-206` — saas_discovery_interrogation_trap (`PRIMARY`)
- **DON'T:** DO NOT overcorrect from pitching into interrogating the prospect with question after question without giving product context and credibility in return.
- **WHEN:** Conducting the ~20-minute diagnostic core of a 30-minute discovery call after holding back a premature pitch.
- **WHY:** Extracting information relentlessly without trading value or demonstrating how your product solves the pain destroys buyer trust, leaving prospects ending the call asking "what the hell do you actually do?" and refusing another meeting.
- **PROOF:** Armand Farrokh and Nick Cegelski (30 Minutes to President's Club) in "Discovery Masterclass: Everything You Need to Run a Perfect Discovery Call [part 1]", explaining why interrogation-only discovery kills trust and next-call conversion. ([source](https://www.youtube.com/watch?v=y0H6G7toc9s))

### `SALES-214` — saas_pricing_software_gtm (`PRIMARY`)
- **DON'T:** DO NOT launch a pure self-serve algorithmic pricing software product without attaching human advisory support to close the buyer trust gap.
- **WHEN:** When building and selling B2B SaaS tools that output willingness-to-pay data or monetization recommendations to founders and operators.
- **WHY:** Pricing decisions carry an intense confidence and trust gap where buyers refuse to rely on software algorithms alone and demand experienced humans, stalling pure self-serve adoption until packaged as a tech-enabled service.
- **PROOF:** Patrick Campbell (Wynter interview) explaining why ProfitWell/Price Intelligently had to evolve from pure algorithmic SaaS launched in 2013 into a tech-enabled service where customers cannot buy the software without human support. ([source](https://www.youtube.com/watch?v=iiN2cMHYxo4))

### `SALES-218` — enterprise_procurement_closing_process (`PRIMARY`)
- **DON'T:** DO NOT bluntly ask an enterprise buyer "now what" or force your default proposal/invoice sequence without deferring to their internal buying process.
- **WHEN:** Advancing a late-stage enterprise negotiation toward paperwork or invoicing with status-conscious buyers or rigid corporate procurement teams.
- **WHY:** Corporate buyers often expect deference in negotiations and must follow strict internal purchasing workflows; pushing your default cadence bluntly alienates them or stalls against undocumented approval gates.
- **PROOF:** HN veteran mapster in "Ask HN: Describe your first enterprise sale", advising to ask "To move forward, I typically would send you a proposal/invoice, but I would defer to you on how your company handles this. What works for you?" ([source](https://news.ycombinator.com/item?id=11515307))

### `SALES-220` — enterprise_executive_pitch_positioning (`PRIMARY`)
- **DON'T:** NEVER fill senior enterprise pitch decks with UI walkthroughs, workflow automation demos, or time-saving features instead of one-page revenue-impact data and case studies.
- **WHEN:** Pitching senior enterprise decision makers who do not personally use the software and hold P&L responsibility for their business unit.
- **WHY:** Senior buyers rarely use the tool and are far less sensitive to technology costs or staff time savings than to top-line revenue growth; feature walkthroughs bore them and fail to justify budget allocation.
- **PROOF:** HN veteran lefstathiou in "Ask HN: Describe your first enterprise sale", who ripped out UI walkthrough and time-saving slides in favor of a one-page data summary and two revenue-generating case studies. ([source](https://news.ycombinator.com/item?id=11515307))

### `SALES-223` — technical_buyer_self_serve_evaluation (`PRIMARY`)
- **DON'T:** NEVER lock technical product specifics or hands-on evaluation behind mandatory salesperson-guided demos without offering an optional self-serve inspection path.
- **WHEN:** Selling enterprise software to busy technical evaluators or engineers who want to inspect product specifics independently before engaging sales.
- **WHY:** Forcing a live sales gate over deep-dive documentation or trial access adds friction that causes busy technical buyers to disqualify the product entirely without ever evaluating it.
- **PROOF:** HN veteran thirdsun in "My Losing Battle with Enterprise Sales", stating that mandatory sales guidance without an optional self-serve deep dive usually results in dropping the product from consideration. ([source](https://news.ycombinator.com/item?id=19007221))

### `SALES-225` — enterprise_champion_altitude_matching (`PRIMARY`)
- **DON'T:** NEVER try to sell an enterprise transformation that obsoletes existing internal functions through bottom-up ground champions instead of securing C-level clout.
- **WHEN:** Proposing enterprise software that automates away or replaces established departments, job functions, or organizational workflows.
- **WHY:** On-the-ground technical champions only suffice for opaque technical changes; proposals that threaten existing internal functions trigger organizational resistance unless backed by C-level authority.
- **PROOF:** HN veteran KuhlMensch in "My Losing Battle with Enterprise Sales", distinguishing opaque technical changes needing ground champions from function-obsoleting transformations requiring C-level clout. ([source](https://news.ycombinator.com/item?id=19007221))

### `SALES-229` — enterprise_buyer_rapport_authenticity (`PRIMARY`)
- **DON'T:** DO NOT force contrived small talk or scripted socializing on enterprise buyers when inauthentic friendliness reinforces negative salesperson stereotypes.
- **WHEN:** Building initial rapport on discovery calls or partner meetings with skeptical enterprise buyers.
- **WHY:** Buyers already distrust stereotypical sales tactics, and contrived attempts to socialize or force rapport come across as insincere and creepy rather than establishing credible business partnership.
- **PROOF:** HN veteran MrBuddyCasino in "Enterprise Sales Guide: The Process of Selling Enterprise Software Demystified", warning that salespeople are often disliked because their forced socializing efforts seem creepy. ([source](https://news.ycombinator.com/item?id=9611668))

### `SALES-231` — enterprise_saas_security_trust_objection (`PRIMARY`)
- **DON'T:** DO NOT assume technical encryption guarantees alone will overcome enterprise buyers' psychological resistance to hosting full system configurations in SaaS.
- **WHEN:** Selling cloud SaaS products that ingest detailed internal infrastructure or entire system configuration maps from security-sensitive enterprises.
- **WHY:** Even when all data is encrypted at all times, enterprise buyers experience a deep psychological barrier against storing sensitive system topology outside their perimeter, stalling SaaS deals regardless of crypto specs.
- **PROOF:** HN veteran beat in "Enterprise Sales Tips for Hackers", noting that even with data encrypted at all times, storing full system configuration in SaaS triggers a psychological adoption barrier beyond PII compliance. ([source](https://news.ycombinator.com/item?id=6180173))

### `SALES-236` — cold_call_gatekeeper_navigation (`PRIMARY`)
- **DON'T:** DO NOT try to befriend, flatter, or act overly sweet with a gatekeeper to get transferred to a prospect.
- **WHEN:** Calling an executive or decision-maker's office line and reaching an assistant or receptionist screening calls.
- **WHY:** A gatekeeper's primary job is to detect and reject pitches; acting buddy-buddy signals you are trying to finagle access, and they will not risk their job putting a friendly salesperson through to their boss.
- **PROOF:** 30 Minutes to President's Club ('How to Get Past The Gatekeeper') citing Armand Farouk's USC ticket office experience filtering out 42 begging moms and 17 schmoozing callers during a Drake concert. ([source](https://www.youtube.com/watch?v=ThE3yXiNX4o))

### `SALES-237` — cold_call_gatekeeper_navigation (`PRIMARY`)
- **DON'T:** DO NOT pitch your product or explain your solution to a gatekeeper when they ask what your call is regarding.
- **WHEN:** A receptionist or executive assistant presses for context on why you are calling their boss before transferring.
- **WHY:** Gatekeepers lack the business context to evaluate how your product helps their org and listen solely for whether you sound like a pitch; launching into a value pitch immediately triggers their detect-and-reject reflex.
- **PROOF:** 30 Minutes to President's Club ('How to Get Past The Gatekeeper'), warning against Mistake #2 in their Triple Bypass gatekeeper framework. ([source](https://www.youtube.com/watch?v=ThE3yXiNX4o))

### `SALES-238` — cold_call_gatekeeper_navigation (`PRIMARY`)
- **DON'T:** NEVER lie or fabricate a fake relationship or pretext to a gatekeeper just to force a call transfer.
- **WHEN:** Facing a tough gatekeeper who blocks your initial request to speak directly with a prospect.
- **WHY:** Even though deceit occasionally gets a call transferred, the falsehood collapses the moment you speak to the prospect, destroying credibility and permanently burning the account.
- **PROOF:** 30 Minutes to President's Club ('How to Get Past The Gatekeeper'), explicitly rejecting Mistake #3 (deceit) in favor of truthful context dosing via the Triple Bypass. ([source](https://www.youtube.com/watch?v=ThE3yXiNX4o))

### `SALES-239` — cold_call_gatekeeper_navigation (`PRIMARY`)
- **DON'T:** DO NOT volunteer your full name, company, and reason for calling upfront on the first line with a gatekeeper.
- **WHEN:** Opening a cold call when an executive assistant or front-desk gatekeeper answers the phone.
- **WHY:** Over-explaining upfront mimics sheepishly checking in at the front desk and signals low-status solicitor behavior; you must dose context only when pressed across three escalating bypass tries using first names first.
- **PROOF:** 30 Minutes to President's Club ('How to Get Past The Gatekeeper'), Nick Cegelski's Triple Bypass 'slide by' ('Hey, could you get me over to Aubrey? It's Nick') modeled on Drake's aunt bypassing USC ticket screening. ([source](https://www.youtube.com/watch?v=ThE3yXiNX4o))

### `SALES-240` — cold_call_gatekeeper_navigation (`PRIMARY`)
- **DON'T:** DO NOT end your reply to a gatekeeper's screening question with a passive statement instead of a transfer question.
- **WHEN:** Answering a gatekeeper's follow-up prompt ('What's this regarding?' or 'What company are you with?') during call screening.
- **WHY:** Ending with a statement surrenders conversational control and invites the gatekeeper to pepper you with more screening questions; ending with a direct transfer request keeps the interaction focused on routing the call.
- **PROOF:** 30 Minutes to President's Club ('How to Get Past The Gatekeeper'), Nick Cegelski's Triple Bypass Skadden LA partner roleplay always ending with 'Would you mind letting him know it's Nick?' ([source](https://www.youtube.com/watch?v=ThE3yXiNX4o))

### `SALES-241` — cold_call_gatekeeper_navigation (`PRIMARY`)
- **DON'T:** DO NOT skip your cold call opener and jump straight into pitching once a gatekeeper transfers you to the prospect.
- **WHEN:** Successfully getting put through by a gatekeeper or assistant to the target decision-maker.
- **WHY:** The prospect has zero context from your terse exchange with their assistant and still perceives an unfamiliar voice as an unvetted interruption, causing an immediate hang-up if you omit the opener.
- **PROOF:** 30 Minutes to President's Club ('How to Get Past The Gatekeeper'), warning at the end of the Aubrey Graham assistant roleplay that you must still run a full cold call opener upon transfer. ([source](https://www.youtube.com/watch?v=ThE3yXiNX4o))

### `SALES-244` — cold_call_opening_hooks (`PRIMARY`)
- **DON'T:** NEVER open a cold call with 'How's your day going?' when a prospect picks up an unknown number.
- **WHEN:** Delivering the first sentence of an outbound B2B cold call immediately after the prospect answers.
- **WHY:** Both you and the buyer know you do not care about their day, triggering an exasperated 'Fine, how can I help you?' that signals you have already been bucketed as a generic telemarketer.
- **PROOF:** 30 Minutes to President's Club ('Cold Calling Masterclass'), Armand Farouk banning 'How's your day going?' as the primary canned telemarketer trigger. ([source](https://www.youtube.com/watch?v=gtKZ7fP1HZM))

### `SALES-245` — cold_call_opening_hooks (`PRIMARY`)
- **DON'T:** NEVER open a cold call with 'Did I catch you at a bad time?' when interrupting a prospect's workday.
- **WHEN:** Opening an unscheduled outbound cold call to a busy B2B buyer.
- **WHY:** An unscheduled cold call is inherently a bad time; asking forces low-EQ friction where prospects either brush you off with 'No, how can I help you?' or say 'Yes, it is a bad time' and never answer your future calls.
- **PROOF:** 30 Minutes to President's Club ('Cold Calling Masterclass'), Armand Farouk and Nick Cegelski banning 'Did I catch you at a bad time?' as a low-EQ canned opener. ([source](https://www.youtube.com/watch?v=gtKZ7fP1HZM))

### `SALES-246` — cold_call_opening_hooks (`PRIMARY`)
- **DON'T:** DO NOT use any generic, canned, or templatized cold call opener that omits prospect-specific context.
- **WHEN:** Structuring the opening 10 seconds of a B2B cold call to differentiate from mass dialers.
- **WHY:** The instant a prospect hears phrasing another salesperson has used before, their brain auto-categorizes you alongside blind-dialing telemarketers selling sketchy loans or car warranties, locking up trust before you pitch.
- **PROOF:** 30 Minutes to President's Club ('Cold Calling Masterclass'), Armand Farouk explaining why non-contextual openers fail to break the 'sketchy business loans and used car warranties' telemarketer stigma. ([source](https://www.youtube.com/watch?v=gtKZ7fP1HZM))

### `SALES-247` — cold_call_tonality_delivery (`PRIMARY`)
- **DON'T:** NEVER deliver the 'heard the name tossed around' opener in an overly chipper, bubbly, or high-energy sales tone.
- **WHEN:** Using peer or mutual-investor familiarity ('We work with other partners in your office... have you heard our name tossed around?') to open a call.
- **WHY:** Overly chipper tonality screams telemarketer and shatters the social proof of familiarity; the opener only disarms skepticism when delivered casually as if calling a warm referral who should already recognize you.
- **PROOF:** 30 Minutes to President's Club ('Cold Calling Masterclass'), Armand Farouk demonstrating how chipper delivery ruins the Skadden LA office opener compared to a calm 'feet up on the desk' referral tone. ([source](https://www.youtube.com/watch?v=gtKZ7fP1HZM))

### `SALES-248` — cold_call_opening_hooks (`PRIMARY`)
- **DON'T:** DO NOT use disconnected personal trivia (such as college alma mater) as the research hook in a tailored permission opener.
- **WHEN:** Opening a researched cold call using the Tailored Permission Opener before asking for 30 seconds.
- **WHY:** Citing irrelevant trivia like where someone went to college and abruptly pivoting to software exposes fake rapport; the opening context must causally tie into the operational problem your pitch addresses.
- **PROOF:** 30 Minutes to President's Club ('Cold Calling Masterclass'), Nick Cegelski contrasting an irrelevant LSU alumni hook against relevant law-firm billing hooks like a big case win, new office, or new litigation practice. ([source](https://www.youtube.com/watch?v=gtKZ7fP1HZM))

### `SALES-249` — cold_call_permission_objections (`PRIMARY`)
- **DON'T:** DO NOT hang up passively when a prospect says 'no' to your tailored permission request for 30 seconds.
- **WHEN:** A prospect refuses your permission-based cold call opener before hearing what your company does.
- **WHY:** Prospects denying permission are objecting to the cold-call interruption, not your product; failing to ask whether it is just terrible timing or total lack of interest forfeits real pipeline and leaves your team re-dialing misclassified accounts.
- **PROOF:** 30 Minutes to President's Club ('Cold Calling Masterclass'), Nick Cegelski's rebuttal diagnosing whether a refusal is bad timing vs. genuine disinterest so teammates do not keep calling dead leads. ([source](https://www.youtube.com/watch?v=gtKZ7fP1HZM))

### `SALES-250` — cold_call_problem_proposition (`PRIMARY`)
- **DON'T:** NEVER describe your product with marketing buzzwords like 'all-in-one platform', 'single source of truth', or 'single pane of glass'.
- **WHEN:** Explaining what your company does during the first 60 seconds of a cold call after getting past the opener.
- **WHY:** Product-marketing buzzwords carry zero concrete operational meaning to a buyer and make you sound like a scripted infomercial, causing prospects to check out mentally before hearing a relevant business problem.
- **PROOF:** 30 Minutes to President's Club ('Cold Calling Masterclass'), Armand Farouk warning against copy-pasting product marketing language that makes reps sound like a Billy Mays infomercial. ([source](https://www.youtube.com/watch?v=gtKZ7fP1HZM))

### `SALES-251` — cold_call_problem_proposition (`PRIMARY`)
- **DON'T:** DO NOT pitch product features or benefits on a cold call without anchoring them to a concrete prospect problem first.
- **WHEN:** Transitioning from the cold call opener into explaining why you called and what your solution addresses.
- **WHY:** Features lack urgency without an active pain point (titanium nonstick coating means nothing unless eggs are sticking to their pan), and buyers act far more reliably to cure a headache than to take optional daily vitamins.
- **PROOF:** 30 Minutes to President's Club ('Cold Calling Masterclass'), Armand Farouk's nonstick titanium cookware and headache-pill vs. multivitamin analogies for Problem Propositions. ([source](https://www.youtube.com/watch?v=gtKZ7fP1HZM))

### `SALES-253` — cold_call_opening_hook (`PRIMARY`)
- **DON'T:** NEVER try to slowly warm up or 'tickle the interest' of a cold prospect during the first 7 to 30 seconds of a call; deliver maximum personalized value ('give away the farm') immediately.
- **WHEN:** Opening an outbound cold call with a complete stranger who has zero prior familiarity or brand trust.
- **WHY:** Strangers trigger a 'stranger danger' reflex and grant only seconds—not minutes like family or warm contacts—to prove relevance, so holding back value to tease curiosity causes immediate hang-ups before you earn permission to pitch.
- **PROOF:** Glencoco breakdown of Alex Hormozi's cold calling advice: Hormozi notes that strangers give only seconds to prove worth due to 'stranger danger,' so reps must 'give away the farm' and blow their minds in under 30 seconds after the first 7-second opener rather than trying to 'tickle their interest.' ([source](https://www.youtube.com/watch?v=jvFLW5EClgk))

### `SALES-256` — cold_call_vocal_delivery (`PRIMARY`)
- **DON'T:** DO NOT rewrite the words of a proven cold-call script when a rep struggles while reciting it verbatim; fix pauses, intonation, emphasis, tonality, and volume first.
- **WHEN:** Coaching a rep who says the exact words on a top performer's cold-call script yet gets rejected or fails to book meetings.
- **WHY:** Spoken word choice accounts for only ~15% of cold-call effectiveness while vocal delivery accounts for ~85%; changing the text discards a working script while leaving flat tonality and mistimed pauses unfixed.
- **PROOF:** Glencoco breakdown of Alex Hormozi's cold calling advice: using Jerry Seinfeld's comedy script analogy, the practitioner notes 85% of cold-call effectiveness is delivery (pauses, intonation, emphasis, tonality, volume) and only 15% is the spoken words. ([source](https://www.youtube.com/watch?v=jvFLW5EClgk))

### `SALES-261` — sales_objection_deframing (`PRIMARY`)
- **DON'T:** NEVER respond to a polite brush-off objection ('now is not a good time, keep in touch') by firing back logical rebuttals or arguing why the prospect is wrong.
- **WHEN:** Receiving a stall or 'we'll get back to you when interested' email or verbal objection after a pitch.
- **WHY:** Pushing rebuttals directly against a prospect's fixed mental frame triggers automatic defensiveness and turns sales into a low-conversion numbers game; you must deframe their assumption with a question before they will reconsider.
- **PROOF:** Jeremy Miner ('9 Minute Training To Destroy Any Sales Objection'): Miner mocks calling back to 'thrust some rebuttals, tell them why they're wrong' on 'now's not a good time' objections, noting it turns selling into a low-yield numbers game unless you deframe the prospect first. ([source](https://www.youtube.com/watch?v=mDWUpuumAuo))

### `SALES-262` — sales_consequence_discovery (`PRIMARY`)
- **DON'T:** DO NOT stop discovery at surface-level symptoms (such as low energy or poor focus); probe up to six consequence layers deep down to business failure and family impact.
- **WHEN:** Qualifying an inbound or booked prospect who already raised their hand for help yet hesitates to commit.
- **WHY:** Buyers do not act to gain minor surface improvements; unless questioning walks them through cascading consequences (lost productivity -> lost revenue -> business closure -> inability to provide for family), they feel no pain or fear of future pain and default to stalling.
- **PROOF:** Jeremy Miner ('9 Minute Training To Destroy Any Sales Objection'): in a live roleplay for health coaching, Miner drills six layers past 'low energy/brain fog' to lost productivity -> lost revenue -> business closure -> unemployment -> inability to provide for family, stating 'that's where the sale's made.' ([source](https://www.youtube.com/watch?v=mDWUpuumAuo))

### `SALES-263` — objection_tonality_calibration (`PRIMARY`)
- **DON'T:** NEVER deliver an objection-defusing question in a fast, upbeat, or defensive sales tone; use a genuinely concerned, hesitant tone to seed doubt.
- **WHEN:** Asking a deframing permission question such as 'How can I communicate that you might be making a mistake without you getting upset with me?'
- **WHY:** An upbeat or combative delivery telegraphs a scripted rebuttal and keeps the prospect's guard raised, whereas a concerned tone signals you see a blind spot they missed, triggering doubt that lowers their guard and opens dialogue.
- **PROOF:** Jeremy Miner ('9 Minute Training To Destroy Any Sales Objection'): Miner demonstrates asking 'How can I communicate to you that you might be making a mistake without you getting upset with me?' in a concerned tone, explaining it seeds doubt that you know something they do not and drops their guard. ([source](https://www.youtube.com/watch?v=mDWUpuumAuo))

### `SALES-264` — time_brushoff_disarming (`PRIMARY`)
- **DON'T:** DO NOT stop after a prospect brushes off a follow-up with 'I don't really have time'; explicitly disclaim wanting to upset them and ask permission to share one concern.
- **WHEN:** Recovering a call where a prospect delivers a polite 'not the right time' rejection and immediately claims they lack time to talk.
- **WHY:** Immediately conceding the 'no time' exit locks in a dead lead, whereas softening resistance ('I don't want to get you angry at me') followed by a concerned permission question disrupts the autopilot brush-off and buys time to reframe.
- **PROOF:** Jeremy Miner ('9 Minute Training To Destroy Any Sales Objection'): when the roleplay prospect says 'Oh, no. I don't really have time, mate. Sorry,' Miner replies 'I don't want to get you angry at me...' and bridges straight into his concerned-tone deframing question. ([source](https://www.youtube.com/watch?v=mDWUpuumAuo))

### `SALES-265` — partner_objection_preemption (`PRIMARY`)
- **DON'T:** DO NOT skip probing how a prospect's spouse or key partner feels about the unsolved problem before the call ends.
- **WHEN:** Navigating closing or follow-up resistance on high-stakes personal, coaching, or B2B owner purchases.
- **WHY:** Leaving the partner's stance unexamined leaves open the classic 'I need to talk to my spouse' stall; getting the prospect to state aloud that their partner is frustrated and wants the issue fixed neutralizes that exit frame in advance.
- **PROOF:** Jeremy Miner ('9 Minute Training To Destroy Any Sales Objection'): Miner asks 'How does your spouse feel about it though? ... Does she want you to keep having these issues?' and explains he is explicitly preventing the prospect from stalling to 'talk to his partner.' ([source](https://www.youtube.com/watch?v=mDWUpuumAuo))

### `SALES-266` — sales_identity_reframing (`PRIMARY`)
- **DON'T:** NEVER ask a generic 'why now?' urgency question without anchoring delay to a negative peer identity frame that the prospect wants to run away from.
- **WHEN:** Challenging a prospect who agrees they have a problem but wants to push the decision down the road.
- **WHY:** A plain 'why now?' prompts rationalized excuses to wait, whereas contrasting them with peers who procrastinate and fail (e.g., executives who keep delaying and never get promoted) triggers identity distancing that drives immediate action.
- **PROOF:** Jeremy Miner ('9 Minute Training To Destroy Any Sales Objection'): Miner asks 'Why not push it down the road like a lot of executives do who end up never fixing their health and never get promoted?' calling it an 'identity frame' that forces the prospect to distance themselves from failing peers. ([source](https://www.youtube.com/watch?v=mDWUpuumAuo))

### `SALES-087` — negotiation_framing (`ENCYC`)
- **DON'T:** NEVER frame a SaaS price change, renewal adjustment, or contract trade-off as a loss relative to the buyer's status quo when an equivalent gain framing is possible.
- **WHEN:** Structuring enterprise renewals, pricing migrations, or bilateral deal concessions evaluated under uncertainty against an existing baseline.
- **WHY:** Because human decision-makers experience losses roughly twice as intensely as economically identical gains, presenting a change as surrendering an existing discount or entitlement triggers disproportionate resistance and deal stall compared to framing the same net economics as a new gain.
- **PROOF:** Wikipedia 'Loss aversion': Kahneman and Tversky's (1979) Prospect Theory and Cumulative Prospect Theory empirical finding that the subjective utility curve is roughly twice as steep for losses as for equivalent gains. ([source](https://en.wikipedia.org/wiki/Loss_aversion))

### `SALES-089` — packaging-complexity (`ENCYC`)
- **DON'T:** DO NOT expand SKU, tier, and configuration options indefinitely under the assumption that more choice always increases buyer conversion and satisfaction.
- **WHEN:** Designing multi-option pricing menus or product catalogs, especially when buyers exhibit "maximizer" comparison behavior.
- **WHY:** Excessive choice induces overchoice—raising cognitive evaluation friction, decision anxiety, and regret—which depresses buyer well-being and stalls selection compared to constrained, curated options.
- **PROOF:** Barry Schwartz (2004), The Paradox of Choice – Why More Is Less, documenting decision anxiety and reduced subjective satisfaction among maximizers facing overchoice. ([source](https://en.wikipedia.org/wiki/The_Paradox_of_Choice))

### `SALES-090` — price_anchoring (`ENCYC`)
- **DON'T:** NEVER present a target B2B package price in isolation without first establishing a higher reference anchor, nor leave a counterparty's extreme opening number uncountered as the baseline.
- **WHEN:** Quoting multi-tier enterprise pricing or negotiating deal values under uncertainty where the counterparty lacks an exact objective valuation benchmark.
- **WHY:** Under the anchoring-and-adjustment heuristic, initial reference numbers—even arbitrary ones—pull all subsequent estimates and counteroffers toward themselves; omitting a high anchor depresses willingness-to-pay, while failing to reject a buyer's low anchor locks negotiations around their favorable reference point.
- **PROOF:** Wikipedia 'Anchoring effect': Tversky and Kahneman's (1974) anchoring-and-adjustment heuristic research and empirical car-sales pricing demonstration showing placement next to a more expensive anchor increases purchase likelihood. ([source](https://en.wikipedia.org/wiki/Anchoring_effect))

### `SALES-092` — pricing-tier-architecture (`ENCYC`)
- **DON'T:** DO NOT assume adding a third tier or SKU preserves proportional market share under the Independence of Irrelevant Alternatives (IIA) or choice regularity.
- **WHEN:** Structuring three-option pricing tables or proposals where one option is asymmetrically dominated (strictly inferior to one option and mixed against the other).
- **WHY:** Buyers systematically violate IIA and regularity: an asymmetrically dominated third option boosts preference for the option that strictly dominates it rather than drawing share evenly, invalidating rational-choice cannibalization models and skewing tier selection.
- **PROOF:** Wikipedia entry on the Decoy effect (attraction / asymmetric dominance effect), documenting empirical violations of IIA and axiomatic choice regularity. ([source](https://en.wikipedia.org/wiki/Decoy_effect))

### `SALES-093` — surge_pricing (`ENCYC`)
- **DON'T:** NEVER deploy algorithmic peak-demand surge pricing in consumer-facing categories without anticipating intense reputational backlash over perceived price gouging.
- **WHEN:** Raising prices dynamically during demand spikes in hospitality, tourism, entertainment, retail, electricity, or public transport.
- **WHY:** Even when variable pricing allocates scarce capacity more efficiently than uniform pricing, sharp peak-hour price increases are routinely interpreted by consumers as unfair price gouging, sparking public controversy.
- **PROOF:** It usually entails raising prices during periods of peak demand and lowering prices during periods of low demand... Its usage often stirs public controversy, as people frequently think of it as price gouging. ([source](https://en.wikipedia.org/wiki/Dynamic_pricing))
