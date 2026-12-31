# E-Commerce & Marketplaces (`101` constraints)

> Disintermediation, cold-start failure, chargeback/return fraud & commingling  
> Pillar: [Business, Finance, Sales & Law](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (27)

### `MKTPL-001` — ad_tech_auctions (`PRIMARY`)
- **DON'T:** Do not use a standard VCG auction when selling complementary goods or hybrid ad slots if competitive revenue is required.
- **WHEN:** Allocating bundled or complementary goods (such as an ad slot accepting either 1 image ad or k text ads) among high-value bidders.
- **WHY:** Under complementarities, VCG prices collapse to low or zero revenue even when a competitive (core) outcome could capture substantial revenue without blocking coalitions defecting.
- **PROOF:** arXiv:1505.07911v2 ("Core-competitive Auctions") documents that VCG produces low or even zero revenue under complementarities despite high agent valuations, motivating core-competitive auctions for the Text-and-Image ad-slot setting. ([source](http://arxiv.org/abs/1505.07911v2))

### `MKTPL-002` — ad_tech_auctions (`PRIMARY`)
- **DON'T:** Do not deploy a deterministic incentive-compatible auction in a Text-and-Image ad slot when O(ln ln k) core-competitive revenue scaling is needed as text-ad slot capacity k grows.
- **WHEN:** Selling an ad slot configurable as either 1 image ad or k text ads via an incentive-compatible mechanism.
- **WHY:** Deterministic incentive-compatible mechanisms hit a tight Theta(sqrt(ln k)) core-competitiveness lower bound, suffering exponentially worse worst-case revenue loss relative to the minimum core than an O(ln ln k) randomized auction.
- **PROOF:** arXiv:1505.07911v2 ("Core-competitive Auctions") proves tight bounds for the Text-and-Image ad slot: a randomized auction achieves O(ln ln k) core-competitiveness, whereas any deterministic incentive-compatible auction cannot beat Theta(sqrt(ln k)). ([source](http://arxiv.org/abs/1505.07911v2))

### `MKTPL-054` — ipo_regulatory_disclosure (`PRIMARY`)
- **DON'T:** DO NOT bring a Section 10(b) or Rule 10b-5 IPO omission claim solely over an undisclosed foreign agency meeting when substantive risks are disclosed.
- **WHEN:** When an e-commerce issuer files an IPO registration statement that extensively discloses substantive investment risks.
- **WHY:** In Christine Asia Co. v. Alibaba Group Holding Ltd., the S.D.N.Y. granted defendants' motion to dismiss Exchange Act §§ 10(b) and 20(a) claims, ruling that an offering document fully disclosing substantive risks is not materially misleading merely for omitting a foreign agency (SAIC) meeting underscoring compliance duties.
- **PROOF:** Christine Asia Co. v. Alibaba Group Holding Ltd. (S.D.N.Y. June 24, 2016) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKTPL-055` — marketplace_products_liability (`PRIMARY`)
- **DON'T:** DO NOT assume hosting third-party marketplace listings automatically shields the platform from seller tort liability.
- **WHEN:** When an online marketplace allows third-party vendors to sell physical goods under state stream-of-commerce seller laws.
- **WHY:** Under Texas products-liability law analyzed in Morgan McMillan v. Amazon.com, Incorporated, if a platform's operational role crosses from merely "facilitating" the stream of commerce into "placing" products into it, the marketplace qualifies as a statutory "seller" potentially liable for unsafe-product injuries.
- **PROOF:** Morgan McMillan v. Amazon.com, Incorporated (5th Cir. Dec. 18, 2020), citing New Tex. Auto Auction Servs., L.P. v. Gomez de Hernandez, 249 S.W.3d 400, 402 (Tex. 2008) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKTPL-056` — counterfeit_domain_forfeiture (`PRIMARY`)
- **DON'T:** DO NOT ignore service of process in a Lanham Act trademark action involving commercial e-commerce storefronts and domain names.
- **WHEN:** When e-commerce operators use domain names and seller IDs to advertise or sell goods accused of trademark counterfeiting.
- **WHY:** Failing to appear or defend after service triggers Clerk defaults and Rule 55(b) final default judgment under Lanham Act §§ 32(a) and 43(a), empowering the court to award statutory damages, issue injunctions, and order the offending domain names disabled or transferred directly to the trademark owner.
- **PROOF:** Chanel, Inc. v. Besumart.com (S.D. Fla. Sept. 7, 2016) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKTPL-057` — negative_option_free_trial (`PRIMARY`)
- **DON'T:** DO NOT enroll e-commerce buyers into recurring monthly continuity charges via a "free + shipping" trial without clear affirmative disclosure.
- **WHEN:** When marketing an online starter kit or trial service requiring a small shipping-and-handling fee and an opt-out cancellation.
- **WHY:** Charging $29.95 to $59.95 monthly unless consumers affirmatively cancel during the trial period constitutes deceptive and unfair negative-option practices under FTC Act § 5(a) (15 U.S.C. § 45(a)), triggering massive consumer-redress exposure ($45M+ across 500,000+ consumers).
- **PROOF:** Federal Trade Commission v. Commerce Planet, Inc. (C.D. Cal. June 22, 2012) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKTPL-058` — executive_ftc_personal_liability (`PRIMARY`)
- **DON'T:** NEVER assume a corporate FTC settlement or shifting to a consultant role insulates an individual officer from personal liability.
- **WHEN:** When the FTC brings a Section 5(a) enforcement action against an e-commerce company and its executives over continuity plans.
- **WHY:** As shown in FTC v. Commerce Planet, Inc., even after the FTC settles with the corporate entity and other officers, it can maintain separate counts under 15 U.S.C. § 45(a) seeking both injunctive and monetary equitable relief directly against a former president and consultant in his individual capacity.
- **PROOF:** Federal Trade Commission v. Commerce Planet, Inc. (C.D. Cal. June 22, 2012) — individual claim against former president and consultant Charles Gugliuzza ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKTPL-059` — trademark_counterfeiting_confusion (`PRIMARY`)
- **DON'T:** DO NOT rely on a presumption of consumer confusion in a Lanham Act Section 1114 counterfeiting suit when product packaging differs.
- **WHEN:** When enforcing a trademarked product name against a competing e-commerce or retail SKU with distinct physical packaging.
- **WHY:** In Arcona, Inc. v. Farmacy Beauty, LLC, the Ninth Circuit held that 15 U.S.C. § 1114 requires likelihood of confusion for counterfeiting claims and refused to presume confusion where competing "EYE DEW" skincare packaging differed in shape, design scheme, text, and colors.
- **PROOF:** Arcona, Inc. v. Farmacy Beauty, LLC (9th Cir. Oct. 1, 2020) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKTPL-060` — portal_lead_check_chargeback (`PRIMARY`)
- **DON'T:** DO NOT treat provisional bank credit from a check sent by an online portal lead as settled funds before final bank clearing.
- **WHEN:** When a commercial seller or broker accepts a check originating from a prospect message on an online listing portal.
- **WHY:** If the instrument proves counterfeit after provisional credit is extended—as occurred after a Point2 Real Estate prospect email in American Dream Team, Inc. v. Citizens State Bank—the bank may lawfully charge back the full amount ($30,000) and recover attorney's fees.
- **PROOF:** American Dream Team, Inc. v. Citizens State Bank (Tex. App. Dec. 30, 2015) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKTPL-061` — low_ticket_bizopp_rule_trap (`PRIMARY`)
- **DON'T:** DO NOT price a liquidation-sourcing or work-at-home e-commerce kit below $500 assuming exemption from the FTC Business Opportunity Rule.
- **WHEN:** When selling online inventory-liquidation plans, associate kits, or earnings-claim business packages to consumers.
- **WHY:** Effective March 1, 2012, the FTC revised 16 C.F.R. § 437 (76 FR 76816, 76821) to eliminate the prior $500 monetary threshold specifically to curb deceptive work-at-home schemes, exposing low-ticket ($148) liquidation kits with earnings claims to full Business Opportunity Rule summary judgment.
- **PROOF:** United States v. Zaken Corp. (C.D. Cal. Sept. 18, 2014); 16 C.F.R. § 437 et seq., 76 FR 76816, 76821 ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKTPL-062` — cda_230_marketplace_design (`PRIMARY`)
- **DON'T:** DO NOT rely on CDA Section 230(c)(1) immunity when a marketplace's own website design features allegedly facilitate illegal sales.
- **WHEN:** When an online peer-to-peer marketplace structures search, filtering, or transaction workflows around regulated goods.
- **WHY:** In Daniel v. Armslist, LLC, the Wisconsin Court of Appeals reversed dismissal under 47 U.S.C. § 230(c)(1) and (e)(3), holding that claims targeting how the platform's own website design features facilitated an unlawful firearm sale do not treat the marketplace merely as a third-party publisher.
- **PROOF:** Daniel v. Armslist, LLC (Wis. Ct. App. Apr. 19, 2018) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKTPL-063` — individual_counterfeit_test_buy (`PRIMARY`)
- **DON'T:** NEVER rely on corporate formation to shield an individual operator from Lanham Act liability after counterfeit test purchases.
- **WHEN:** When an individual officer or owner operates a business promoting and selling unauthorized branded goods online or wholesale.
- **WHY:** In Chanel, Inc. v. Veronique Idea Corp., undercover investigator test purchases documenting unauthorized sales of "CC"-marked costume jewelry led to a Stipulated Consent Permanent Injunction and partial summary judgment on Lanham Act §§ 1114(1)/1125(a) liability and damages against both the corporation and the individual.
- **PROOF:** Chanel, Inc. v. Veronique Idea Corp., 795 F. Supp. 2d 262 (S.D.N.Y. June 28, 2011) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKTPL-064` — billing_intermediary_uncollectables (`PRIMARY`)
- **DON'T:** DO NOT assume a network billing intermediary holds collected user fees in trust or owes fiduciary duties when caller chargebacks occur.
- **WHEN:** When a merchant contracts with a telecom or payment network billing intermediary under a billing services agreement.
- **WHY:** In Creative Marketing Associates, Inc. v. AT&T, the Eighth Circuit affirmed summary judgment rejecting claims for money owed, fiduciary breach, fraud, and constructive trust because the billing services agreement explicitly allocated caller disputes and "uncollectables" back to the merchant.
- **PROOF:** Creative Marketing Associates, Inc. v. AT&T (8th Cir. Feb. 2, 2007) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKTPL-065` — texas_tcp_anti_slapp_commercialization (`PRIMARY`)
- **DON'T:** NEVER assume private NDA-breach, oral-contract, or commercialization-cooperation disputes are immune from anti-SLAPP dismissal in Texas litigation.
- **WHEN:** Litigating breach of a nondisclosure agreement, oral agreement, or promise to cooperate in commercializing technology under Texas law (TEX. CIV. PRAC. & REM. CODE § 27.003).
- **WHY:** Under TEX. CIV. PRAC. & REM. CODE § 27.001(7)(E), a court plurality can classify commercialization-related communications as touching 'a good, product or service in the marketplace,' exposing private NDA and commercialization contract claims to TCPA 'matter of public concern' dismissal even when a dissent argues no marketplace good or service exists.
- **PROOF:** Gensetix, Inc. v. Baylor College of Medicine, Diakonos Research, Ltd., and William K. Decker (Tex. App.—Houston [14th Dist.] Dec. 31, 2020, No. 14-19-00488-CV) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKTPL-066` — unendorsed_foreign_check_misposting (`PRIMARY`)
- **DON'T:** NEVER credit an unendorsed foreign-currency check lacking a payee account number to a merchant's general operating account after spot-FX conversion.
- **WHEN:** A bank receives an unendorsed foreign check by mail with unknown intake provenance while the merchant maintains both an operating account and a dedicated wire-transfer account.
- **WHY:** Converting an unendorsed, unrouted foreign check (such as £51,458.40 drawn on Citibank N.A. London) at that day's exchange rate and posting USD into the operating account misrepresents available payment funds; when the merchant relies on that balance to ship inventory, the bank incurs jury liability for negligent misrepresentation.
- **PROOF:** Synergy Communications, Inc. v. Citizens Bank (Mass. Super. Ct. Mar. 17, 2003, Botsford, J.) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKTPL-067` — cross_border_payment_rail_verification (`PRIMARY`)
- **DON'T:** DO NOT ship high-value cross-border inventory based on an operating-account balance increase without verifying settlement arrived via the contracted wire rail and wire account.
- **WHEN:** Fulfilling an export order ($74,400 for 200 wireless phones) for an unverified foreign buyer ('Jasa Campbell' in Uganda) after instructing wire payment to a dedicated wire-transfer account.
- **WHY:** An unendorsed mailed check from a different purported issuer (Conrad International) miscredited into the general operating account mimics receipt of the expected wire; releasing goods before confirming matching wire settlement and drawer identity exposes the merchant to total fulfillment loss if the foreign instrument fails.
- **PROOF:** Synergy Communications, Inc. v. Citizens Bank (Mass. Super. Ct. Mar. 17, 2003) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKTPL-068` — statutory_unfair_practice_claim_split (`PRIMARY`)
- **DON'T:** NEVER assume a jury verdict finding negligent misrepresentation against a payment bank automatically resolves a companion statutory unfair-business-practice claim.
- **WHEN:** Litigating commercial account-misrepresentation disputes in Massachusetts asserting both common-law negligent misrepresentation and Mass. G.L. c. 93A, § 11.
- **WHY:** Trial courts can reserve the G.L. c. 93A, § 11 claim solely for judicial determination on the jury-trial record rather than submitting it to the jury, meaning a plaintiff's jury win on negligent misrepresentation does not automatically establish statutory unfair-or-deceptive-act liability or c. 93A remedies.
- **PROOF:** Synergy Communications, Inc. v. Citizens Bank (Mass. Super. Ct. Mar. 17, 2003, reserving G.L. c. 93A, § 11 claim) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKTPL-069` — ucc_cover_resale_profit_noncredit (`PRIMARY`)
- **DON'T:** NEVER deduct a buyer-trader's profits from reselling late or nonconforming goods to a fourth party when calculating UCC 2-712(2) cover damages against the breaching seller.
- **WHEN:** A buyer-trader covers with a substitute supplier (Unifert) to meet a downstream contract (Altawreed) and is forced to retain and resell the breaching seller's late shipment to a fourth party (Janssens).
- **WHY:** Under UCC 2-712(2), 'expenses saved in consequence of the seller's breach' are strictly limited to costs that would have arisen had there been no breach; independent gains from mitigating and reselling unwanted late goods are not saved breach-avoided expenses, so the breaching seller receives zero credit.
- **PROOF:** Fertico Belgium S. A. v. Phosphate Chemicals Export Ass'n (N.Y. Ct. App. June 9, 1987, Bellacosa, J.) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKTPL-070` — letter_of_credit_late_delivery_lockin (`PRIMARY`)
- **DON'T:** DO NOT leave a B2B trade letter of credit drawable without enforceable shipment-cutoff conditions when you rely on timely upstream delivery to fulfill downstream contracts.
- **WHEN:** An intermediary commodity trader opens a letter of credit for fixed delivery dates (Nov 20 and Nov 30 tranches of fertilizer) while bound to an onward third-party sale.
- **WHY:** If the upstream seller misses delivery dates yet presents against and collects on the letter of credit, the buyer-trader—even after purchasing substitute cover goods—has no commercially reasonable alternative but to retain and liquidate the late, nonconforming shipment on the secondary market.
- **PROOF:** Fertico Belgium S. A. v. Phosphate Chemicals Export Ass'n (N.Y. Ct. App. June 9, 1987) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKTPL-071` — forced_retention_preserves_cover_right (`PRIMARY`)
- **DON'T:** DO NOT forfeit or waive UCC 2-712 cover damages merely because an already-honored letter of credit forces retention and resale of the breaching seller's nonconforming goods.
- **WHEN:** A buyer-trader has already procured substitute cover goods for its downstream customer before being compelled by a drawn letter of credit to take the original seller's late delivery.
- **WHY:** Because the honored letter of credit leaves the buyer-trader no commercially reasonable alternative other than retaining and reselling the late shipment to mitigate loss, New York's highest court holds that such forced retention does not negate the buyer's prior valid exercise of UCC 2-712 cover.
- **PROOF:** Fertico Belgium S. A. v. Phosphate Chemicals Export Ass'n (N.Y. Ct. App. June 9, 1987) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKTPL-072` — downstream_offset_consequential_bar (`PRIMARY`)
- **DON'T:** NEVER claim additional consequential damages from a breaching upstream supplier for extra breach costs already offset by increased compensation from your downstream buyer.
- **WHEN:** A covering buyer-trader recovers increased cover cost under UCC 2-712(2) after its downstream counterparty (Altawreed) increases payment to cover additional breach-related costs.
- **WHY:** Allowing the buyer-trader to collect extra consequential damages from the breaching seller for costs already reimbursed by the downstream buyer would create duplicative recovery beyond actual uncompensated loss under UCC 2-712(2).
- **PROOF:** Fertico Belgium S. A. v. Phosphate Chemicals Export Ass'n (N.Y. Ct. App. June 9, 1987) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKTPL-073` — internal_partnership_udtpa_exclusion (`PRIMARY`)
- **DON'T:** NEVER rely on statutory Unfair and Deceptive Trade Practices Act (UDTPA) treble damages to prosecute a co-partner's covert diversion of partnership jobs or misreported start dates.
- **WHEN:** General partners sue a co-partner under North Carolina's UDTPA for secretly working client jobs alone and misreporting job start dates to exclude co-partners from wages and assets.
- **WHY:** UDTPA treble damages require unfair or deceptive acts 'in or affecting commerce'; under White v. Thompson (676 S.E.2d 104), internal misconduct between co-partners over partnership opportunities and schedules is not in or affecting commerce, causing appellate reversal of treble damages.
- **PROOF:** White v. Thompson, 676 S.E.2d 104 (N.C. Ct. App. May 5, 2009) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKTPL-074` — external_accountant_commerce_liability (`PRIMARY`)
- **DON'T:** DO NOT assume a hired third-party bookkeeper or accountant shares a co-partner's internal-governance immunity from UDTPA treble damages.
- **WHEN:** A partnership hires an external or separate individual (even a partner's relative) to maintain partnership accounting records and that bookkeeper commits deceptive accounting acts.
- **WHY:** Unlike a co-partner's internal diversion of jobs, deceptive record-keeping by a hired accountant providing accounting services to the partnership occurs 'in or affecting commerce,' sustaining UDTPA treble damages against the accountant even when trebling against the co-partner is reversed.
- **PROOF:** White v. Thompson, 676 S.E.2d 104 (N.C. Ct. App. May 5, 2009) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKTPL-003` — network_connectivity (`ENCYC`)
- **DON'T:** NEVER connect a critical platform host or edge network to only a single upstream network when continuous availability is required.
- **WHEN:** Production hosts or end-user networks requiring resilience against single-upstream connection outages.
- **WHY:** A single-homed host has zero alternate routing paths, so any single connection failure severs packet delivery completely instead of failing over onto remaining networks.
- **PROOF:** Computer network multihoming failover invariance: packets route across remaining connections when one upstream link fails. ([source](https://en.wikipedia.org/wiki/Multihoming))

### `MKTPL-004` — network_connectivity (`ENCYC`)
- **DON'T:** DO NOT restrict bandwidth-intensive or latency-sensitive hosts to a single network link when multiple connections are available for simultaneous use.
- **WHEN:** Networked hosts transferring high-volume traffic or serving diverse destinations where link capacity or route efficiency matters.
- **WHY:** Single-network connectivity caps bandwidth at one link and eliminates outbound route choice, forfeiting simultaneous transmit/receive throughput multiplication and optimal destination-specific routing.
- **PROOF:** Network multihoming throughput multiplication and destination-based outbound route selection. ([source](https://en.wikipedia.org/wiki/Multihoming))

### `MKTPL-005` — platform_economics (`ENCYC`)
- **DON'T:** NEVER conflate demand-side network effects with supply-side economies of scale when modeling platform unit economics or competitive moats.
- **WHEN:** Strategic modeling and pricing analysis of information and communication technology platforms versus traditional manufacturing businesses.
- **WHY:** Economies of scale cut the supplier's average production cost with volume, whereas network effects raise customer utility and willingness to pay as compatible user count grows; confusing the two misallocates capital between cost reduction and user-network expansion.
- **PROOF:** Economic distinction between network externalities (demand-side willingness-to-pay growth) and economies of scale (supply-side average production cost decline in manufacturing). ([source](https://en.wikipedia.org/wiki/Network_effect))

### `MKTPL-006` — recommender_systems (`ENCYC`)
- **DON'T:** NEVER rely exclusively on automated historical-interaction inference to rank or match newly onboarded users or newly listed items.
- **WHEN:** Automated recommender or matching pipelines evaluating new users or new catalog items with insufficient interaction history.
- **WHY:** An automated data-modeling engine cannot logically or statistically draw any valid inferences about entities for which it has not yet gathered sufficient historical information.
- **PROOF:** Cold start failure in automated data-modeling and recommender systems lacking prior user or item interaction records. ([source](https://en.wikipedia.org/wiki/Cold_start_%28recommender_systems%29))

## Tier A — Empirical Failure Modes & Postmortems (65)

### `MKTPL-012` — checkout_fulfillment_attribution (`PRIMARY`)
- **DON'T:** In e-commerce fulfillment, do not force every order through a single delivery courier just to maximize carrier volume rebates instead of offering customers a courier choice.
- **WHEN:** When configuring shipping options at e-commerce checkout where carriers periodically lose or delay parcels.
- **WHY:** Removing carrier choice makes the merchant 100% causally responsible in the customer's eyes for any transit failure; letting the customer pick the courier transfers blame attribution for delivery errors onto the chosen courier or the customer's own selection, insulating merchant trust.
- **PROOF:** Rory Sutherland ('Ad Expert Reveals The Worst Mistakes In Marketing'): Sutherland calls single-carrier lock-in (to chase volume rebates) a "grotesque mistake," explaining that if a merchant mandates UPS/DPD and a parcel goes missing, the customer blames the merchant, whereas if the customer chose Royal Mail, they blame Royal Mail. ([source](https://www.youtube.com/watch?v=-g4mTQuaBrI))

### `MKTPL-013` — consumer growth benchmarks & virality (`PRIMARY`)
- **DON'T:** Do NOT rely on paid advertising before building organic virality or network effects, and do NOT treat <=5% month-over-month user growth as breakout-viable for a consumer startup.
- **WHEN:** Operating an early-stage consumer app or marketplace from launch toward initial scale (e.g., first 1M users).
- **WHY:** At <=5% MoM, growth fails to compound to breakout scale, and omitting viral loops (e.g., Facebook photo-tagging prompts, Wordle social grids) or Metcalfe's-law network effects forces continuous paid spend whose acquisition stops as soon as ad budgets turn off.
- **PROOF:** Former Monzo & Grouper operator, YC Startup School 'Consumer Startup Metrics (Part 1)'—Monzo reached 1M customers before spending on direct ads; benchmarks 15% MoM (5x/yr) as good, 10% MoM (~3x/yr) as okay, and <=5% MoM as unlikely to break out. ([source](https://www.youtube.com/watch?v=fdD4y4Civp4))

### `MKTPL-029` — platform dependency & acquisition mix (`PRIMARY`)
- **DON'T:** Do NOT allow paid growth to exceed 50% of total user acquisition (below a 50/50 organic-to-paid split) for any sustained period in a consumer company.
- **WHEN:** Scaling user acquisition across organic channels and paid ad networks in a consumer startup.
- **WHY:** Sustaining under 50% organic share makes growth structurally dependent on external ad duopolies (Google and Meta), leaving customer acquisition vulnerable to ad-auction price inflation and platform policy shifts.
- **PROOF:** Former Monzo & Grouper operator, YC Startup School 'Consumer Startup Metrics (Part 3)'—contrasts >80% organic (up to 100% early at Facebook/WhatsApp) against <50% organic, warning that heavy paid reliance hands growth control to Google and Meta. ([source](https://www.youtube.com/watch?v=fdD4y4Civp4))

### `MKTPL-032` — post_purchase_customer_support (`PRIMARY`)
- **DON'T:** In e-commerce, do not hide your customer service phone number or measure phone support by keeping calls as brief as possible and minimizing call volume.
- **WHEN:** When operating an online retail or e-commerce storefront where buyers may have non-standard questions, delivery failures, or cancellation requests outside the automated funnel.
- **WHY:** A slick checkout funnel only works for standard happy-path buyers; blocking or rushing human phone resolution the moment a customer deviates from the narrow purchase script turns solvable friction into acute frustration and permanent defection.
- **PROOF:** Rory Sutherland ('Ad Expert Reveals The Worst Mistakes In Marketing'): Sutherland warns that e-commerce sites make the pre-purchase funnel slick while hiding phone numbers and optimizing support to prevent calls or rush them; any customer with an unusual question, delivery issue, or cancellation then enters "a world of pain." ([source](https://www.youtube.com/watch?v=-g4mTQuaBrI))

### `MKTPL-033` — post_purchase_operations (`PRIMARY`)
- **DON'T:** Do not hand post-purchase customer responsibility over to operations teams incentivized purely by cost reduction rather than customer satisfaction.
- **WHEN:** At the post-checkout handoff in e-commerce organizations when responsibility moves from marketing/acquisition to fulfillment and customer service.
- **WHY:** Cost-center metrics (minimizing fulfillment spend, contact volume, and handle time) directly conflict with resolving delivery or cancellation issues, eroding repeat purchase and neutralizing the goodwill created by pre-purchase marketing.
- **PROOF:** Rory Sutherland ('Ad Expert Reveals The Worst Mistakes In Marketing'): Sutherland explains that once a customer clicks "buy," ownership shifts from marketing to teams whose KPIs are reducing delivery costs and suppressing/shortening support calls rather than customer satisfaction, undermining the entire brand investment. ([source](https://www.youtube.com/watch?v=-g4mTQuaBrI))

### `MKTPL-046` — soc2_type1_compliance_illusion (`PRIMARY`)
- **DON'T:** NEVER rely on a vendor's SOC 2 Type 1 report as proof of operational data privacy or infosec compliance.
- **WHEN:** Evaluating a third-party identity/KYC or SaaS vendor to handle sensitive user documents before a Type II report is issued.
- **WHY:** SOC 2 Type 1 carries no operational weight because anyone can pass it using a dozen boilerplate .docx templates from the internet, whereas only a SOC 2 Type II report requires an auditor to observe actual operations over the preceding 3 to 6 months.
- **PROOF:** HN practitioner warning by e1g on Launch HN: Berbix (YC S18), contrasting template-based SOC 2 Type 1 reports against the 3-6 month operational observation required for SOC 2 Type II. ([source](https://news.ycombinator.com/item?id=21597169))

### `MKTPL-047` — kyc_api_raw_pii_retention (`PRIMARY`)
- **DON'T:** NEVER treat a third-party ID-verification API as equivalent to payment tokenization for isolating your servers from PII breach scope.
- **WHEN:** Integrating a KYC or ID-check API that returns raw ID card images, selfies, and extracted identity fields to the caller's backend.
- **WHY:** Unlike Stripe card tokenization where the merchant receives only a token and never the actual card number, an ID-check API returning raw ID photos, selfies, and user data allows the calling vendor to store permanent copies on its own servers, preserving full sensitive-data exposure.
- **PROOF:** HN architectural critique by undefined3840 on Launch HN: Berbix (YC S18), contrasting Stripe card tokens against APIs returning raw ID images, selfies, and extracted data. ([source](https://news.ycombinator.com/item?id=21597169))

### `MKTPL-048` — skipped_kyc_aml_willful_blindness (`PRIMARY`)
- **DON'T:** NEVER omit low-cost identity and name-validity checks on transaction accounts to save per-user onboarding fees.
- **WHEN:** Operating a payment or marketplace platform where users can move substantial funds and saving ~$2 per check motivates skipping KYC.
- **WHY:** Refusing to pay a nominal $2 check lets malicious actors sign up under blatantly invalid names (such as 'Mr Boobyface') and launder huge sums (e.g., $270M), destroying any 'innocent bystander' legal defense because cost-driven willful ignorance does not excuse AML negligence.
- **PROOF:** HN compliance scenario raised by londons_explore on Launch HN: Berbix (YC S18), citing $270M laundered under false name 'Mr Boobyface' after skipping a $2 name-validity check. ([source](https://news.ycombinator.com/item?id=21597169))

### `MKTPL-049` — cnp_stolen_card_merchant_termination (`PRIMARY`)
- **DON'T:** NEVER fulfill card-not-present digital-service orders from international IPs without verifying cardholder phone-to-ZIP locality.
- **WHEN:** Selling high-fraud digital services such as online web hosting via credit card where international-IP orders carry high stolen-card risk.
- **WHY:** Stolen credit cards used from international IPs generate concentrated chargeback spikes that breach acquirer thresholds and trigger outright termination of merchant accounts; automated phone verification matching the buyer's phone area code to the card's billing ZIP code is needed to block stolen-card abuse.
- **PROOF:** Ask HN fraud postmortem by iddav reporting loss of 2 merchant accounts selling web hosting due to international-IP stolen-card chargebacks, mitigated via MaxMind ZIP-area-code phone verification. ([source](https://news.ycombinator.com/item?id=7501821))

### `MKTPL-050` — payment_filter_dissatisfaction_chargebacks (`PRIMARY`)
- **DON'T:** NEVER assume built-in fraud filters from payment providers like PayPal or 2CO eliminate your merchant chargeback risk.
- **WHEN:** Relying exclusively on third-party payment gateway fraud screening or MaxMind identity checks to keep account dispute rates low.
- **WHY:** Gateway fraud filters only target unauthorized or stolen-card transactions and do not prevent non-fraudulent chargebacks filed by dissatisfied customers, which still accrue against merchant chargeback ratios.
- **PROOF:** Ask HN practitioner observation by iddav noting that PayPal, 2CO, and MaxMind fraud prevention fail to prevent chargebacks from unsatisfied customers. ([source](https://news.ycombinator.com/item?id=7501821))

### `MKTPL-051` — cnp_large_order_unsigned_auth_loss (`PRIMARY`)
- **DON'T:** NEVER fulfill high-ticket card-not-present orders without obtaining the customer's signature on a credit card authorization form.
- **WHEN:** Accepting large credit card orders online where a lost chargeback dispute would cause severe financial or account-standing damage.
- **WHY:** Without a signed credit card authorization form on file, the merchant lacks decisive cardholder-intent evidence during chargeback representment and cannot reliably win disputes when cardholders contest large charges.
- **PROOF:** Ask HN fraud mitigation practice by iddav recommending signed credit card authorization forms on large orders specifically to win chargebacks if they occur. ([source](https://news.ycombinator.com/item?id=7501821))

### `MKTPL-052` — sub_10m_cross_border_recovery_myth (`PRIMARY`)
- **DON'T:** NEVER rely on law enforcement intervention or post-payout recovery to backstop marketplace or payment fraud losses.
- **WHEN:** Operating an e-commerce platform exposed to cross-border fraudsters, rapid cash withdrawals, or fraud losses under tens of millions of dollars.
- **WHY:** Law enforcement typically will not investigate fraud below tens of millions of dollars and faces severe hurdles across international borders, while criminals immediately withdraw funds in cash or through accomplices, rendering stolen money permanently irretrievable and leaving the platform solely responsible for self-defense.
- **PROOF:** Ask HN fraud analysis by Sift Science CEO jasontan (tens-of-millions law enforcement threshold and cross-border friction) and KhalPanda (immediate cash/accomplice withdrawal making funds irretrievable). ([source](https://news.ycombinator.com/item?id=7501821))

### `MKTPL-053` — heuristic_fraud_rules_scaling_wall (`PRIMARY`)
- **DON'T:** NEVER scale fraud prevention by auto-blocking on rigid code heuristics or pairing noisy threshold rules with manual review.
- **WHEN:** Growing transaction volume past early stage while relying on hardcoded rules such as flagging more than 5 credit cards per destination.
- **WHY:** Simple codebase rules like `num_credit_cards_per_destination > 5` suffer low accuracy that insults and blocks legitimate customers if enforced automatically, while routing flagged activity to manual review creates human review bottlenecks that break down operationally as order volume grows.
- **PROOF:** Ask HN practitioner breakdown by Sift Science CEO jasontan citing the `num_credit_cards_per_destination > 5` rule accuracy trap and the breakdown of manual review operations at scale. ([source](https://news.ycombinator.com/item?id=7501821))

### `MKTPL-075` — two_sided_marketplace_promotions (`PRIMARY`)
- **DON'T:** DO NOT optimize personalized coupon allocation in two-sided marketplaces purely for aggregate conversion without constraining provider-level sales-experience distribution.
- **WHEN:** When designing promotional coupon or subsidy allocation policies for a two-sided marketplace with heterogeneous providers.
- **WHY:** Unconstrained promotion optimization lets a small set of dominant providers monopolize subsidized orders, starving remaining providers of the actual profit and sales experiences that drive platform retention, thereby shrinking catalog diversity and long-term network scale.
- **PROOF:** Strategic Coupon Allocation for Increasing Providers' Sales Experiences in Two-sided Marketplaces (empirical coupon-distribution experiments showing unconstrained allocation concentrates sales in a few providers). ([source](http://arxiv.org/abs/2407.14895v1))

### `MKTPL-076` — ecommerce_query_equivalence (`PRIMARY`)
- **DON'T:** NEVER rely solely on generic off-the-shelf sentence transformers or surface-string matching to detect equivalent e-commerce search queries.
- **WHEN:** When resolving query variations with differing word order, inflections, compounding, or noise words in e-commerce search, including unseen queries.
- **WHY:** Generic sentence-transformer embeddings miss domain-specific shopping intent and surface canonicalization cues, whereas combining surface canonicalization with behavioral search-log intent vectors (trained offline and queried via online nearest-neighbor search) outperforms popular sentence transformers and reaches 0.85 Pearson correlation.
- **PROOF:** Semantic Equivalence of e-Commerce Queries (achieves 0.85 Pearson correlation and outperforms popular sentence transformer baselines). ([source](http://arxiv.org/abs/2308.03869v1))

### `MKTPL-077` — multi_agent_search_relevance (`PRIMARY`)
- **DON'T:** DO NOT deploy autonomous multi-agent e-commerce relevance pipelines with isolated per-agent state or without a dedicated search component for underestimation failures.
- **WHEN:** When automating bad-case identification, annotation, and relevance optimization across user, annotator, and optimizer agents in production e-commerce search.
- **WHY:** Without a shared Global Memory layer, agents suffer from cross-role information asymmetry that degrades bad-case diagnosis, and standard relevance optimization misses underestimation failures where relevant items are suppressed unless explicitly targeted by a Deep Search Agent.
- **PROOF:** A Case-Driven Multi-Agent Framework for E-Commerce Search Relevance (production harness requiring Global Memory and a Deep Search Agent alongside unified retrieval-and-ranking and instruction-following models). ([source](http://arxiv.org/abs/2605.05991v1))

### `MKTPL-078` — cold_start_item_recommendation (`PRIMARY`)
- **DON'T:** DO NOT rely exclusively on structured catalog metadata for cold-start item similarity in high-churn e-commerce or streaming recommender systems.
- **WHEN:** When onboarding rapidly changing new items that lack historical interaction logs and have incomplete, noisy, or unstructured catalog metadata.
- **WHY:** Traditional content-based and hybrid recommenders require clean, structured metadata to compute item-to-item similarity and stall when those attributes are missing, whereas integrating language-model similarity estimates as a Bayesian prior over sequential and collaborative-filtering recommenders recovers cold-start ranking quality.
- **PROOF:** Language-Model Prior Overcomes Cold-Start Items (validated across sequential and collaborative-filtering recommenders on two real-world datasets). ([source](http://arxiv.org/abs/2411.09065v1))

### `MKTPL-079` — cold_start_ad_simulation (`PRIMARY`)
- **DON'T:** DO NOT stuff rich, high-dimensional persona attributes into LLM user simulations when forecasting cold-start e-commerce ad performance.
- **WHEN:** When simulating persona-conditioned responses across demographic segments for pre-launch e-commerce advertising campaigns lacking historical click logs.
- **WHY:** Extra persona details act as confounding noise that steers LLM generations away from baseline segment behavior; systematic ablations on real Google Ads campaigns show minimal demographic anchors consistently yield lower mean forecasting error than richer persona configurations.
- **PROOF:** What Matters for LLM Persona Simulation: Signal Form in Cold-Start E-Commerce Advertising (systematic ablations across five Google Ads demographic segments achieving MAE 24.9 and MAPE 26.1%). ([source](http://arxiv.org/abs/2611.08840v1))

### `MKTPL-080` — cold_start_ad_simulation (`PRIMARY`)
- **DON'T:** NEVER calibrate LLM cold-start ad simulations with explicit quantitative CTR anchors instead of relative qualitative banner-blindness signals.
- **WHEN:** When prompting LLMs to estimate click/response metrics for cold-start e-commerce ad campaigns without pre-existing campaign performance logs.
- **WHY:** Numerical CTR anchors distort the LLM's internal calibration and induce severe prediction bias; on real Google Ads e-commerce campaign data, replacing explicit CTR anchors with a relative qualitative banner-blindness signal reduces MAE by 77.3%.
- **PROOF:** What Matters for LLM Persona Simulation: Signal Form in Cold-Start E-Commerce Advertising (77.3% lower MAE than LLM configurations using explicit CTR anchors, and 51.3% lower MAE than best non-LLM baseline). ([source](http://arxiv.org/abs/2611.08840v1))

### `MKTPL-081` — continuous_cold_start (`PRIMARY`)
- **DON'T:** NEVER treat cold-start mitigation as a one-time onboarding state restricted solely to newly registered users or newly listed items.
- **WHEN:** When operating content- or context-based recommenders in low-frequency e-commerce verticals (such as travel) where returning users switch personas or visit rarely.
- **WHY:** Even historically known users and items repeatedly re-enter a Continuous Cold Start (CoCoS) regime because sparse visit cadences, shifting preferences over time, and multi-persona sessions (such as distinct travel intents) invalidate stale historical interaction profiles.
- **PROOF:** The Continuous Cold Start Problem in e-Commerce Recommender Systems (CoCoS phenomenon documented with examples from Booking.com). ([source](http://arxiv.org/abs/1508.01177v1))

### `MKTPL-082` — query_intent_term_weighting (`PRIMARY`)
- **DON'T:** DO NOT assign static, context-independent term weights to words in multi-term e-commerce search queries without conditioning on neighboring terms.
- **WHEN:** When parsing multi-word product queries that mix core product-intent tokens with modifiers or suffer from vocabulary mismatch against catalog descriptions.
- **WHY:** A token's importance to product intent depends on the surrounding terms in the query, and non-contextual baselines fail both to isolate core intent terms and to bridge vocabulary gaps with product descriptions, whereas contextual intent term selection and refinement learned from reformulation logs improves ranking by 3%.
- **PROOF:** Intent term selection and refinement in e-commerce queries (3% ranking improvement over non-contextual baselines using major e-commerce retailer reformulation logs). ([source](http://arxiv.org/abs/1908.08564v1))

### `MKTPL-083` — voice_commerce_asr_rescoring (`PRIMARY`)
- **DON'T:** DO NOT rescore N-best ASR hypotheses in transactional e-commerce voice assistants using isolated single-utterance, domain-general language models.
- **WHEN:** When transcribing spoken slot entities and domain-specific content words across multi-turn e-commerce chatbot dialogues involving purchases.
- **WHY:** Without cross-utterance context carry-over, turn-level dialogue acts, in-domain masked-LM embeddings, and joint content-word detection, domain-general rescorers misrecognize critical transaction slots; adding these signals cuts content WER by 19.2% and lifts slot-labeling F1 by 6.4% over a non-contextual LSTM LM.
- **PROOF:** ASR Adaptation for E-commerce Chatbots using Cross-Utterance Context and Multi-Task Language Modeling (19.2% content WER reduction and 6.4% slot F1 gain vs non-contextual LSTM LM). ([source](http://arxiv.org/abs/2106.09532v1))

### `MKTPL-084` — multi_intent_search_presentation (`PRIMARY`)
- **DON'T:** DO NOT flatten broad, multi-intent e-commerce search queries into a single interleaved ranked list when distinct product sub-intents exist in the catalog.
- **WHEN:** When serving short or ambiguous textual queries (such as "milk") over a large omnichannel catalog spanning multiple distinct product subtypes.
- **WHY:** A single ranked list conflates mutually distinct intents (e.g., white milk, low-fat milk, almond milk, flavored milk) and buries secondary sub-intents, degrading search relevance and Add-To-Cart behavior compared to grouping results into intent-specific stacks via a product entity graph.
- **PROOF:** Grouping Search Results with Product Graphs in E-commerce Platforms (evaluated on Walmart e-commerce search for relevance and Add-To-Cart impact). ([source](http://arxiv.org/abs/2109.09349v1))

### `MKTPL-085` — multimodal_catalog_matching (`PRIMARY`)
- **DON'T:** DO NOT rely on global whole-image embeddings (like ResNet50) or standalone logo detectors alone for e-commerce product-brand matching.
- **WHEN:** When aligning catalog textual attributes (titles, brand names) to product images in production catalog classification or brand-matching pipelines.
- **WHY:** Unlocalized global visual encoders miss fine-grained region correspondence between brand/title phrases and isolated product or logo regions; fusing general phrase-grounding (MDETR) and logo-detection teachers via Catalog Phrase Grounding adds +5% global recall (up to +11% in a single country) at 95% precision over teacher-only and ResNet50 baselines.
- **PROOF:** Catalog Phrase Grounding (CPG): Grounding of Product Textual Attributes in Product Images for e-commerce Vision-Language Applications (2.3M self-supervised pairs; +5% avg recall, +11% max country lift at 95% precision). ([source](http://arxiv.org/abs/2308.16354v1))

### `MKTPL-086` — emerging_market_cold_start_llm (`PRIMARY`)
- **DON'T:** NEVER fine-tune cold-start multilingual LLM relevance matchers directly on raw emerging-market labels in a single pass without self-distillation filtering.
- **WHEN:** When deploying relevance matching into a new emerging e-commerce market where labeled training data is scarce and contains annotation errors.
- **WHY:** Single-pass fine-tuning memorizes and amplifies label noise into live search defects; CSRM-LLM mitigates training label errors via multi-round self-distillation, contributing to a 45.8% reduction in defect ratio and +0.866% session purchase rate in Coupang production deployment.
- **PROOF:** CSRM-LLM: Embracing Multilingual LLMs for Cold-Start Relevance Matching in Emerging E-commerce Markets (Coupang deployment achieving 45.8% defect-ratio reduction and 0.866% session purchase rate uplift). ([source](http://arxiv.org/abs/2509.01566v2))

### `MKTPL-087` — emerging_market_cold_start_llm (`PRIMARY`)
- **DON'T:** DO NOT deploy multilingual LLMs zero-shot for emerging-market e-commerce search relevance without machine-translation activation and retrieval-based query augmentation.
- **WHEN:** When expanding e-commerce relevance models into new linguistic markets that lack sufficient local user-behavior logs and domain annotations.
- **WHY:** Without explicit machine-translation tasks to unlock cross-lingual transfer and retrieval-based augmentation to supply local e-commerce domain knowledge, multilingual LLMs underperform on query-item relevance understanding in cold-start emerging markets.
- **PROOF:** CSRM-LLM: Embracing Multilingual LLMs for Cold-Start Relevance Matching in Emerging E-commerce Markets (Coupang emerging-market production deployment). ([source](http://arxiv.org/abs/2509.01566v2))

### `MKTPL-088` — sequence_compression (`PRIMARY`)
- **DON'T:** NEVER rely on search-based or cluster-based compression as the primary reduction method for ultra-long e-commerce user behavior sequences.
- **WHEN:** When scaling ad recommendation models to ultra-long behavior histories (up to 20K tokens) that must capture both long-term and short-term user interests.
- **WHY:** Search-based and cluster-based compression discards fine-grained interaction information from raw behavior histories, degrading ad recommendation quality relative to full-token modeling paired with token merging and distillation.
- **PROOF:** Teacher Retains Full Tokens, Student Merges Efficiently: TM20K for E-Commerce Sequence Modeling in Ad Recommendation (ByteDance e-commerce ad recommender, 20K sequence length, ADSS +1.036%) ([source](http://arxiv.org/abs/2608.07055v2))

### `MKTPL-089` — attention_architecture (`PRIMARY`)
- **DON'T:** DO NOT substitute pure target-sequence attention or lightweight target attention structures for full self-attention when scaling e-commerce behavior sequences.
- **WHEN:** When designing teacher or student sequence encoders for ultra-long user behavior histories in e-commerce ad recommendation.
- **WHY:** Lightweight target-attention structures are incapable of sufficient sequential feature extraction across long-term and short-term behaviors, preventing effective sequence-length scaling.
- **PROOF:** Teacher Retains Full Tokens, Student Merges Efficiently: TM20K for E-Commerce Sequence Modeling in Ad Recommendation (TM20K retains full attention in both teacher and student for effective scaling) ([source](http://arxiv.org/abs/2608.07055v2))

### `MKTPL-090` — serving_latency_throughput (`PRIMARY`)
- **DON'T:** NEVER deploy an uncompressed full-token ultra-long sequence transformer directly to online serving without student-side token merging.
- **WHEN:** When operating production e-commerce ad recommendation at 20K-token behavior sequence lengths under online latency and training-throughput constraints.
- **WHY:** Running full attention over extended 20K behavior sequences imposes substantial burdens on training efficiency and serving throughput; compressing student sequences via token merging keeps serving latency overhead to +5.6% while preserving near-SOTA cost.
- **PROOF:** Teacher Retains Full Tokens, Student Merges Efficiently: TM20K for E-Commerce Sequence Modeling in Ad Recommendation (ByteDance deployment: 20K sequence, serving latency +5.6%, ADSS +1.036%) ([source](http://arxiv.org/abs/2608.07055v2))

### `MKTPL-091` — knowledge_distillation (`PRIMARY`)
- **DON'T:** DO NOT deploy a token-merged compressed student sequence model without first distilling knowledge from a heavily trained full-token teacher model.
- **WHEN:** When compressing ultra-long e-commerce behavior sequences in a full-attention student transformer for production ad recommendation.
- **WHY:** Student-side token merging compresses sequence length to maintain acceptable baseline performance and serving efficiency, but leaves an accuracy gap that requires a two-stage knowledge distillation pass from a one-time full-token teacher to recover and boost business metrics.
- **PROOF:** Teacher Retains Full Tokens, Student Merges Efficiently: TM20K for E-Commerce Sequence Modeling in Ad Recommendation (two-stage distillation from a one-time full-token teacher boosts student performance to ADSS +1.036%) ([source](http://arxiv.org/abs/2608.07055v2))

### `MKTPL-092` — meta_ads_campaign_structure (`PRIMARY`)
- **DON'T:** NEVER consolidate your Meta Ads account down to a single campaign and drop new test creatives alongside proven winning ads.
- **WHEN:** Running an active Meta Ads account where you want to consolidate conversion data while continuously testing new ad creatives.
- **WHY:** Meta's delivery algorithm keeps routing budget to the one or two established winners and starves new ads of spend, so you can never validate new creatives or build a backup bank before existing winners inevitably fatigue and drop off.
- **PROOF:** Ben Heath ('Copy This Meta Ads Strategy, It'll Blow Up Your Business', managing 1,200+ Meta ad accounts) explains that single-campaign consolidation prevents testing because Meta refuses to allocate budget to new ads next to existing winners. ([source](https://www.youtube.com/watch?v=IRyR9PzSnM8))

### `MKTPL-093` — meta_ads_audience_consolidation (`PRIMARY`)
- **DON'T:** DO NOT separate cold audiences and warm audiences into distinct ad sets when using Meta's suggested audience or open targeting.
- **WHEN:** Structuring ad sets inside your Meta scaling or testing campaigns under modern suggested audience or open targeting defaults.
- **WHY:** Under Meta's current suggested audience behavior, Meta blends cold and warm traffic across ad sets anyway, so splitting them fragments your conversion signals and prevents Meta from optimizing delivery as effectively as one consolidated ad set per campaign.
- **PROOF:** Ben Heath ('Copy This Meta Ads Strategy, It'll Blow Up Your Business') recommends one ad set per campaign mixing cold and warm audiences because Meta's suggested audience function blends them regardless. ([source](https://www.youtube.com/watch?v=IRyR9PzSnM8))

### `MKTPL-094` — meta_ads_adset_segmentation (`PRIMARY`)
- **DON'T:** DO NOT fragment a Meta campaign into multiple ad sets segmented by interest targeting options instead of consolidating into one ad set.
- **WHEN:** Setting up targeting architecture for scaling or testing campaigns when your products do not require separate geographic location splits.
- **WHY:** Splitting ad sets by interests starves each ad set of concentrated conversion data that Meta needs to optimize delivery; separate ad sets should be reserved only for distinct geographic locations.
- **PROOF:** Ben Heath ('Copy This Meta Ads Strategy, It'll Blow Up Your Business') specifies using a single broad/open ad set per campaign and only adding separate ad sets when segmenting by location, never by interest targeting. ([source](https://www.youtube.com/watch?v=IRyR9PzSnM8))

### `MKTPL-095` — meta_ads_budget_allocation (`PRIMARY`)
- **DON'T:** NEVER leave up to 80% of your Meta ad budget in your scaling campaign when your current winning ads are unprofitable or performing poorly.
- **WHEN:** Allocating budget between your scaling campaign and testing campaign during a period of weak ROAS or unprofitable overall account performance.
- **WHY:** Keeping heavy spend in a scaling campaign whose best performers are losing money wastes budget on failing ads instead of funding fast creative testing to discover new winners that can actually turn the account profitable.
- **PROOF:** Ben Heath ('Copy This Meta Ads Strategy, It'll Blow Up Your Business') contrasts the ~80% scaling split for profitable accounts against shifting the majority of budget into the testing campaign when an account is unprofitable. ([source](https://www.youtube.com/watch?v=IRyR9PzSnM8))

### `MKTPL-096` — meta_ads_creative_production (`PRIMARY`)
- **DON'T:** DO NOT try to write, shoot, and produce all your Meta video ads in-house yourself instead of hiring native content creators.
- **WHEN:** Scaling creative volume for a Meta Ads account as a business owner or media buyer without dedicated video production mastery.
- **WHY:** Forcing yourself to become a full-time video ad creator burns massive time while producing weaker scroll-stoppers and lower watch time than creators who already rose to the top of their niche by mastering short-form attention.
- **PROOF:** Ben Heath ('Copy This Meta Ads Strategy, It'll Blow Up Your Business') warns advertisers not to re-engineer their lives into becoming video ad creators and notes he has seen identical offers jump from 2x ROAS to 6x ROAS simply by switching to an influencer-created ad. ([source](https://www.youtube.com/watch?v=IRyR9PzSnM8))

### `MKTPL-097` — meta_ads_creator_sourcing (`PRIMARY`)
- **DON'T:** DO NOT restrict influencer ad sourcing to massive, world-famous celebrities when niche-specific creators exist in your market.
- **WHEN:** Recruiting creators to film Meta video ads on a performance marketing budget for a specialized e-commerce or service niche.
- **WHY:** Famous creators charge steep fees while niche-specific creators cost far less, already have editors and workflows set up for fast turnarounds, and command high trust with the exact audience likely to convert.
- **PROOF:** Ben Heath ('Copy This Meta Ads Strategy, It'll Blow Up Your Business') explains that niche-specific influencers charge significantly less because their filming and editing pipeline is already built and their audience trust directly boosts conversion rates. ([source](https://www.youtube.com/watch?v=IRyR9PzSnM8))

### `MKTPL-099` — meta_ads_creator_outreach (`PRIMARY`)
- **DON'T:** DO NOT give up on creator-led Meta ads after getting ignored on cold emails instead of recruiting through Meta Creator Marketplace.
- **WHEN:** Attempting initial outreach to find and brief creators for paid Meta video ad production without an existing influencer roster.
- **WHY:** Sending ad-hoc cold emails to influencers frequently yields zero responses and causes advertisers to abandon creator ads prematurely, whereas Meta's free Creator Marketplace directly matches you with opted-in creators via structured deliverable campaigns.
- **PROOF:** Ben Heath ('Copy This Meta Ads Strategy, It'll Blow Up Your Business') notes that advertisers routinely quit after unreturned cold emails and demonstrates using Meta's free Creator Marketplace interface to launch creator deliverable campaigns. ([source](https://www.youtube.com/watch?v=IRyR9PzSnM8))

### `MKTPL-101` — meta_ads_creative_testing_hooks (`PRIMARY`)
- **DON'T:** DO NOT commission a creator video ad deliverable with only a single opening hook instead of ordering multiple distinct hooks (such as 10 hooks).
- **WHEN:** Specifying deliverables for an influencer or creator producing video ad assets for your Meta creative testing campaign.
- **WHY:** Ordering only one hook ties your entire creator budget to a single first-three-seconds bet; requiring 10 hooks lets you remix and test multiple scroll-stoppers against the same body video, stretching your budget and dramatically raising hit rate.
- **PROOF:** Ben Heath ('Copy This Meta Ads Strategy, It'll Blow Up Your Business') calls asking creators to hooks the highest-leverage tactic almost nobody uses to stretch creator budgets and multiply winning ad odds. ([source](https://www.youtube.com/watch?v=IRyR9PzSnM8))

### `MKTPL-007` — b2b_distribution_pricing (`ENCYC`)
- **DON'T:** NEVER invoice a wholesale distributor above the supplier-set end-user price without an automated price-protection credit or rebate mechanism.
- **WHEN:** Multi-tier distribution supply chains where the supplier sets an end-user price lower than the price billed to the distributor.
- **WHY:** Selling to the distributor above the contracted end-user price creates an immediate per-unit loss on resale, prompting the distributor to submit a chargeback against the supplier to recover the difference.
- **PROOF:** B2B distribution-industry chargeback mechanism where distributors file chargebacks against suppliers to recover margin lost on end-user price gaps. ([source](https://en.wikipedia.org/wiki/Chargeback))

### `MKTPL-008` — chargeback_fraud (`ENCYC`)
- **DON'T:** NEVER fulfill goods or services on credit card payments without delivery verification and payment-method liability controls against cardholder-initiated reversals.
- **WHEN:** Online and card-present sales where the legitimate cardholder uses their own credit card, receives the purchased goods or services, and files a post-delivery chargeback.
- **WHY:** Once the issuing bank approves the cardholder's chargeback, the underlying financial transaction is canceled and refunded, leaving the merchant financially accountable depending on the payment method used.
- **PROOF:** Friendly fraud (chargeback fraud) where genuine cardholders obtain goods/services and subsequently extract an issuer-approved refund via chargeback. ([source](https://en.wikipedia.org/wiki/Friendly_fraud))

### `MKTPL-009` — checkout_and_conversion_ux (`ENCYC`)
- **DON'T:** NEVER use deceptive UI flows (dark patterns) to trick shoppers into buying overpriced add-on insurance or enrolling in recurring bills.
- **WHEN:** E-commerce checkouts and digital subscription sign-up flows where consent for add-ons or recurring billing is obscured.
- **WHY:** Manipulative interface design provokes systematic user documentation, public naming-and-shaming registries (deceptive.design), and consumer-advocacy enforcement tracking (EFF and Consumer Reports).
- **PROOF:** Harry Brignull's darkpatterns.org / deceptive.design public naming-and-shaming registry (2010–2023) and the 2021 Electronic Frontier Foundation & Consumer Reports dark-pattern reporting database. ([source](https://en.wikipedia.org/wiki/Dark_pattern))

### `MKTPL-010` — checkout_conversion (`ENCYC`)
- **DON'T:** NEVER conceal or defer transaction and delivery costs until late in a virtual shopping cart checkout flow.
- **WHEN:** Virtual e-commerce checkouts serving comparison shoppers evaluating multiple competing webshops.
- **WHY:** Unlike physical stores where carrying a cart creates sunk effort, online shoppers cross-checking ~5 websites and ~10 sources abandon initiated virtual carts immediately upon encountering opaque or surprise transaction and delivery fees.
- **PROOF:** Online shopping cart abandonment vs. brick-and-mortar cart commitment: shoppers compare >=5 websites across ~10 sources, and unclear transaction/delivery costs rank among the top conversion-killing triggers. ([source](https://en.wikipedia.org/wiki/Abandonment_rate))

### `MKTPL-011` — checkout_conversion (`ENCYC`)
- **DON'T:** DO NOT deploy poor website functionality or complicated multi-step checkout flows assuming researched buyers will tolerate friction.
- **WHEN:** High-consideration e-commerce funnels where buyers invest up to 20 hours researching before initiating a transaction.
- **WHY:** Complicated processes and malfunctioning UI at the cart stage break conversion right after extensive pre-purchase research, inflating the ratio of abandoned carts to completed sales.
- **PROOF:** Virtual shopping cart abandonment mechanics documented across multi-hour online buyer research journeys (up to 20 hours across ~10 sources). ([source](https://en.wikipedia.org/wiki/Abandonment_rate))

### `MKTPL-014` — dropship_fulfillment (`ENCYC`)
- **DON'T:** DO NOT run a pure drop-shipping model for high-velocity core SKUs or strict SLA guarantees when relying on external manufacturers, wholesalers, or fulfillment houses.
- **WHEN:** Online retail operations deciding which SKUs to warehouse in-house versus forward directly to manufacturers, wholesalers, or fulfillment houses.
- **WHY:** Keeping zero inventory strips the seller of control over product quality, storage, inventory accuracy, and shipping, compressing profit margins and elevating shipping delays and supply chain failures on core volume.
- **PROOF:** Drop-shipping operational trade-off exemplified by early Amazon holding ~2,000 popular books in stock while drop-shipping the >1M long-tail catalog. ([source](https://en.wikipedia.org/wiki/Drop_shipping))

### `MKTPL-015` — dropship_fulfillment (`ENCYC`)
- **DON'T:** NEVER allow drop-ship publishers or wholesalers to ship forwarded orders with inconsistent third-party branding when operating a unified retail storefront.
- **WHEN:** E-commerce storefronts scaling long-tail catalog breadth via forwarded drop-ship orders to external publishers or wholesalers.
- **WHY:** Because the seller delegates physical handling and shipping to external parties, failing to enforce storefront packaging standards exposes fulfillment fragmentation and weakens customer trust in the seller's brand.
- **PROOF:** Early Amazon hybrid book-fulfillment constraint: forwarding long-tail orders to publishers and wholesalers while mandating Amazon-branded packaging. ([source](https://en.wikipedia.org/wiki/Drop_shipping))

### `MKTPL-016` — dynamic_pricing (`ENCYC`)
- **DON'T:** DO NOT apply flat uniform pricing across peak and off-peak demand periods in capacity-constrained markets.
- **WHEN:** Supply-constrained sectors experiencing sharp temporal swings between peak rushes and off-peak troughs (e.g., rush meals, peak electricity, event tickets).
- **WHY:** Uniform pricing fails to incentivize buyers to shift demand into low-demand windows or disincentivize consumption during peak scarcity, causing inefficient allocation of limited capacity and lower total welfare.
- **PROOF:** Economic welfare and resource-allocation comparison of dynamic/surge pricing versus uniform pricing across hospitality, tourism, entertainment, retail, electricity, and public transport. ([source](https://en.wikipedia.org/wiki/Dynamic_pricing))

### `MKTPL-017` — flash_sale_unit_economics (`ENCYC`)
- **DON'T:** NEVER build a standalone e-commerce business or small-business acquisition model exclusively around 24-to-36-hour single-product flash-sale ("deal-of-the-day") sites.
- **WHEN:** Standalone e-commerce operators or small businesses relying on 24–36 hour single-SKU daily-deal blasts via email and social networks as a primary business model.
- **WHY:** One-day flash-deal economics proved financially unviable for small businesses and lacked standalone longevity, causing most deal-of-the-day operators to shut down or be absorbed by larger companies by 2026.
- **PROOF:** 2011–2026 deal-of-the-day sector trajectory showing small-business unviability concerns followed by mass buyouts or business closures of most standalone daily-deal sites by 2026. ([source](https://en.wikipedia.org/wiki/Deal-of-the-day))

### `MKTPL-018` — last_mile_logistics (`ENCYC`)
- **DON'T:** DO NOT optimize B2C e-commerce freight or ride-sharing logistics purely around central hubs while leaving last-mile cost, transparency, efficiency, or local infrastructure unresolved.
- **WHEN:** The final leg moving goods or passengers from a transportation hub to their final end destination in B2C e-commerce or mobility networks.
- **WHY:** Friction, opaque tracking, high unit cost, and poor local infrastructure in the final leg stall overall delivery performance and drive users to abandon the journey or switch transport modes.
- **PROOF:** Last-mile bottleneck syndrome in telecommunications home hookups, B2C e-commerce freight, and ride-sharing passenger transport. ([source](https://en.wikipedia.org/wiki/Last_mile_%28transportation%29))

### `MKTPL-019` — market_arbitrage_and_liquidity (`ENCYC`)
- **DON'T:** NEVER treat statistical arbitrage, merger arbitrage, or relative-value convergence trades on merely similar assets as risk-free academic arbitrage.
- **WHEN:** Trades exploiting price spreads between similar (non-identical) assets or across non-instantaneous settlement windows.
- **WHY:** Unlike true academic arbitrage on identical assets, convergence trades remain exposed to adverse price fluctuations, currency devaluation, and derivative devaluation that can produce net losses.
- **PROOF:** Failure modes of statistical arbitrage and merger arbitrage relative-value trades versus pure academic arbitrage (zero negative cash flow across all states on identical cash flows). ([source](https://en.wikipedia.org/wiki/Arbitrage))

### `MKTPL-020` — market_arbitrage_and_liquidity (`ENCYC`)
- **DON'T:** DO NOT execute cross-market arbitrage trades without deducting full transaction costs and accounting for execution-lag price fluctuations.
- **WHEN:** Multi-market spread trades where buy and sell legs incur friction fees or are not strictly instantaneous.
- **WHY:** Transaction costs and interim price convergence or drift compress thin gross spreads below zero before both matching deals settle.
- **PROOF:** Academic arbitrage risk-free profit boundary ("positive cash flow after transaction costs") vs. practical margin erosion from price fluctuations during multi-market execution. ([source](https://en.wikipedia.org/wiki/Arbitrage))

### `MKTPL-021` — marketplace_authentication (`ENCYC`)
- **DON'T:** DO NOT rely solely on checking for spelling or obvious material defects to screen out counterfeit consumer goods.
- **WHEN:** Marketplace anti-counterfeit moderation or buyer inspection of discounted branded handbags, watches, shoes, jerseys, or consumer goods.
- **WHY:** Counterfeit networks distribute goods both with and without noticeable spelling or material errors, allowing visually passable fakes to evade naive surface inspection.
- **PROOF:** Global counterfeit market analysis (OECD 2019 / 2030 projections) showing branded fashion, watches, shoes, and unlicensed sports jerseys circulating both with and without noticeable spelling or material errors. ([source](https://en.wikipedia.org/wiki/Counterfeit_consumer_good))

### `MKTPL-022` — marketplace_governance_and_trust (`ENCYC`)
- **DON'T:** NEVER operate a physical or commodity marketplace without standardized, enforced weights-and-measures verification.
- **WHEN:** Multi-vendor trading venues where goods are priced and exchanged by weight or measure across independent merchants.
- **WHY:** Absence of enforced measurement standards erodes consumer confidence in both product quality and price fairness, forcing unregulated informal trading to collapse or transition into chartered oversight.
- **PROOF:** Medieval European transition from informal unregulated markets to 12th-century CE formal chartered markets enforcing standardized weights and measures. ([source](https://en.wikipedia.org/wiki/Marketplace))

### `MKTPL-023` — marketplace_reputation_systems (`ENCYC`)
- **DON'T:** NEVER allow unverified non-owners to submit user ratings on digital media or software review aggregators.
- **WHEN:** Online review aggregators hosting video games, films, TV series, or apps exposed to external cultural, political, or franchise controversies.
- **WHY:** Online message boards organize mass-movement vote brigading over short windows to flood products with negative reviews unrelated to product quality, destroying established aggregate scores.
- **PROOF:** Review bombing campaigns across Steam, Metacritic, IMDb, Rotten Tomatoes, and app stores, prompting Steam to restrict game reviews strictly to legitimate owners and other aggregators to restrict reviews to official publications. ([source](https://en.wikipedia.org/wiki/Review_bomb))

### `MKTPL-024` — marketplace_supply_chain_safety (`ENCYC`)
- **DON'T:** NEVER procure or ingest deeply discounted electronics, pharmaceuticals, or cosmetics from street markets or unverified online retailers.
- **WHEN:** Purchasing or sourcing branded electronics, pharmaceuticals, or cosmetics offered at a fraction of normal retail price via street markets or online retailers.
- **WHY:** Unauthorized counterfeit substitutes are typically built at lower quality without brand oversight, introducing direct physical health, toxicity, and safety hazards in regulated or powered goods.
- **PROOF:** OECD 2019 counterfeit trade data ($464 billion, ~2.5% of global trade, projected to €1.67 trillion / $1.89 trillion by 2030) documenting health and safety hazards in lower-quality counterfeit goods. ([source](https://en.wikipedia.org/wiki/Counterfeit_consumer_good))

### `MKTPL-025` — marketplace_trust_and_fraud (`ENCYC`)
- **DON'T:** NEVER deploy undisclosed paid or affiliated accomplices (shills) to pose as independent enthusiastic customers or discredit critics where onlookers face financial loss.
- **WHEN:** Commercial marketing campaigns, sales pitches, confidence games, or cryptocurrency promotions where uninformed onlookers ("marks") risk monetary damage.
- **WHY:** Secretly affiliated accomplices exploit crowd psychology to fabricate independent social proof or smear critics; once uninformed buyers face risk of loss, the practice crosses from legal claque theater into illegal fraud.
- **PROOF:** Statutory fraud liability for commercial, sales, confidence-game, and cryptocurrency shilling across jurisdictions, contrasted with legal harmless audience claques. ([source](https://en.wikipedia.org/wiki/Shill))

### `MKTPL-026` — online_auctions (`ENCYC`)
- **DON'T:** NEVER run a fixed hard-close timed online auction without anti-sniping protections when true competitive bidding is required.
- **WHEN:** Timed online auctions with a deterministic end-second deadline and visible or hidden current highest bids.
- **WHY:** Snipers withhold bids exceeding the current high bid until the final seconds before close, leaving competing bidders zero time to react and outbid before the clock expires.
- **PROOF:** Auction sniping (bid sniping) via manual last-second entry, local sniping software, or online sniping services in timed auctions. ([source](https://en.wikipedia.org/wiki/Auction_sniping))

### `MKTPL-027` — online_auctions (`ENCYC`)
- **DON'T:** DO NOT bid incrementally early in a fixed-close timed online auction expecting early lead status to hold or provide a counter-bid window.
- **WHEN:** Bidding in a timed online auction against participants using sniping software or online sniping services.
- **WHY:** Because snipers execute their higher bid only seconds before auction expiration, early bidders are locked out by the closing clock with no remaining time to place a counter-bid.
- **PROOF:** Timed online auction bid sniping exploit where automated snipers overtake early bids seconds before closing. ([source](https://en.wikipedia.org/wiki/Auction_sniping))

### `MKTPL-028` — payment_disputes (`ENCYC`)
- **DON'T:** NEVER treat initial credit card capture or settlement as irreversible revenue before card-issuer dispute windows close.
- **WHEN:** Consumer transactions settled via credit card or line of credit subject to card-issuing bank dispute resolution.
- **WHY:** Upon a consumer dispute, the card-issuing bank can unilaterally order a chargeback that forcibly reverses the money transfer from the merchant back to the consumer's bank account, credit line, or card.
- **PROOF:** Card-issuer credit card chargeback mechanism reversing funds from merchant back to consumer account, line of credit, or credit card. ([source](https://en.wikipedia.org/wiki/Chargeback))

### `MKTPL-030` — platform_economics (`ENCYC`)
- **DON'T:** DO NOT manage an indirect (cross-group) two-sided platform using single-sided direct network growth playbooks.
- **WHEN:** Platforms with at least two interdependent customer groups where one group's utility scales only as complementary group(s) grow.
- **WHY:** Unlike direct networks where same-side users add complementary value to peers, an indirect network yields stagnant utility if one side scales without matching growth in the interdependent complementary group.
- **PROOF:** Direct network effects (Twitter, Facebook, Airbnb, Uber, LinkedIn, telephone, MSN/AIM/QQ, Wikipedia) versus indirect cross-group network effects (hardware plus compatible software). ([source](https://en.wikipedia.org/wiki/Network_effect))

### `MKTPL-031` — platform_economics (`ENCYC`)
- **DON'T:** NEVER project self-sustaining bandwagon growth or scale back acquisition before the network crosses critical mass.
- **WHEN:** Early-stage network products operating below the critical-mass adoption threshold where positive feedback has not yet stabilized.
- **WHY:** Until user count reaches critical mass, both the total value delivered to existing users and the marginal motivation for non-users remain too weak to trigger the self-reinforcing bandwagon effect.
- **PROOF:** Network effect positive-feedback dynamics decomposing adoption into total effect (existing user value) and marginal effect (non-user motivation) gated by critical mass. ([source](https://en.wikipedia.org/wiki/Network_effect))

### `MKTPL-034` — retail_reverse_logistics (`ENCYC`)
- **DON'T:** NEVER issue cash refunds on unreceipted returns or leave blank receipt tape and discarded receipts accessible at retail return counters.
- **WHEN:** Brick-and-mortar retail return desks processing cash refunds alongside open merchandise shelves or unguarded POS receipt supplies.
- **WHY:** Offenders return stolen merchandise for cash or steal receipt tape to fabricate returns, draining 9–15% of return volume and forcing retailers to raise prices on legitimate shoppers.
- **PROOF:** US retail return fraud losses estimated at $103 billion (~15% of projected 2024 returns) by Deloitte/Appriss Retail and 9% fraudulent return share in the 2025 NRF/Happy Returns report, mitigated via "no receipt, no return" policies. ([source](https://en.wikipedia.org/wiki/Return_fraud))

### `MKTPL-035` — retail_reverse_logistics (`ENCYC`)
- **DON'T:** NEVER validate a physical retail return solely by matching a presented receipt to an identical SKU without return time-window restrictions or item-provenance checks.
- **WHEN:** In-store return counters where identical merchandise remains accessible on public sales-floor shelves and time restrictions are absent.
- **WHY:** An offender uses another shopper's discarded or stolen receipt to pick an unpaid matching item directly off the store shelf and return it at the desk for an instant fraudulent refund.
- **PROOF:** Shelf-pick third-party receipt return fraud documented in retail loss-prevention reports (Deloitte/Appriss Retail 2024; NRF/Happy Returns 2025), countered by strict receipt-matching and return-time limits. ([source](https://en.wikipedia.org/wiki/Return_fraud))

### `MKTPL-036` — social_feed_ranking (`ENCYC`)
- **DON'T:** NEVER optimize a social or content platform's ranking feed purely for user engagement without filtering information disorder and clickbait.
- **WHEN:** Algorithmic social feeds (such as Facebook News Feed) operating amid political polarization, motivated reasoning, and confirmation bias.
- **WHY:** Sensationalist clickbait, misread satire, and coordinated disinformation exploit confirmation bias to generate higher engagement than credible journalism, causing the algorithm to amplify fake news and displace real news.
- **PROOF:** BuzzFeed News 2016 U.S. presidential election analysis showing top fake news stories outperforming top major-media stories in Facebook News Feed engagement. ([source](https://en.wikipedia.org/wiki/Fake_news))

### `MKTPL-037` — two_sided_platform_economics (`ENCYC`)
- **DON'T:** NEVER charge symmetric access fees to the subsidy-side user group during a two-sided platform launch or standards battle.
- **WHEN:** Early-stage two-sided platforms facing a chicken-and-egg cold-start problem where one side's participation drives the other side's willingness to join.
- **WHY:** Because benefits to each group require cross-side economies of scale (e.g., cardholders need merchants and merchants need cardholders), failing to subsidize one group with free or freemium access prevents either side from reaching critical mass.
- **PROOF:** Rochet-Tirole and Parker-Van Alstyne two-sided market asymmetry underlying free/freemium pricing in payment cards (American Express), marketplaces (eBay, Taobao), OS/consoles (Sony), and recruitment/dating platforms (Monster.com, Match.com). ([source](https://en.wikipedia.org/wiki/Two-sided_market))

### `MKTPL-038` — two_sided_platform_economics (`ENCYC`)
- **DON'T:** DO NOT rely on standalone product superiority to win a two-sided standards battle when cross-side installed-base scale lags.
- **WHEN:** Platform standards competitions where end-users and complementors/merchants generate mutual network benefits.
- **WHY:** Users gravitate to the standard supported by more complementors/merchants and vice versa, locking in a self-reinforcing liquidity loop that defeats rival standards lacking two-sided scale.
- **PROOF:** VHS vs. Beta standards battle and Rochet-Tirole / Parker-Van Alstyne two-sided network externality dynamics across consoles, operating systems, and payment networks. ([source](https://en.wikipedia.org/wiki/Two-sided_market))

## Tier B — Behavioral, Cognitive & Social Mechanics (9)

### `MKTPL-098` — meta_ads_creator_negotiation (`PRIMARY`)
- **DON'T:** DO NOT pitch creators for paid ad production solely on flat cash fees without highlighting the paid media exposure their video will receive.
- **WHEN:** Negotiating deliverables and pricing with influencers or creators to record video ads that you will run behind paid Meta ad spend.
- **WHY:** Omitting the reach commitment throws away major negotiation leverage, making creators less eager to accept lower production rates or prioritize your shoot compared to deals that explicitly grow their own audience exposure.
- **PROOF:** Ben Heath ('Copy This Meta Ads Strategy, It'll Blow Up Your Business', speaking as both advertiser and sponsored creator) advises using planned paid reach—such as advertising to 1M people over 3 months—as a major selling point to secure better creator terms. ([source](https://www.youtube.com/watch?v=IRyR9PzSnM8))

### `MKTPL-100` — meta_ads_creator_briefing (`PRIMARY`)
- **DON'T:** NEVER hand hired creators a rigid, word-for-word script that strictly dictates every line and delivery choice in their video ad.
- **WHEN:** Writing creative briefs and guidelines for influencers or creators commissioned through Creator Marketplace or direct outreach.
- **WHY:** Over-restricting what a creator can say strips out their natural cadence and audience-tested instincts, consistently producing stiffer, worse-performing ads than briefs that combine essential guardrails with delivery flexibility.
- **PROOF:** Ben Heath ('Copy This Meta Ads Strategy, It'll Blow Up Your Business', drawing on his dual perspective as advertiser and creator) observes that strictly scripted ad integrations consistently underperform ads where creators have flexibility to sound natural. ([source](https://www.youtube.com/watch?v=IRyR9PzSnM8))

### `MKTPL-039` — dynamic_pricing (`ENCYC`)
- **DON'T:** NEVER unleash unconstrained algorithmic surge pricing during peak demand spikes without buffering against consumer price-gouging perception.
- **WHEN:** Algorithmic pricing engines adjusting prices dynamically upward in response to acute demand surges, competitor moves, and external shocks.
- **WHY:** Even when surge pricing efficiently allocates scarce capacity, consumers frequently interpret steep peak-demand price hikes as unfair price gouging, igniting public controversy and reputational damage.
- **PROOF:** Public price-gouging controversy triggered by algorithmic surge/demand pricing in transport, hospitality, electricity, and retail. ([source](https://en.wikipedia.org/wiki/Dynamic_pricing))

### `MKTPL-040` — marketplace_reputation_systems (`ENCYC`)
- **DON'T:** DO NOT leave users without an accessible direct feedback channel during controversial product, franchise, or policy changes.
- **WHEN:** Release of unpopular franchise changes or political/cultural controversies when creators or vendors appear unresponsive or inaccessible.
- **WHY:** Blocked from direct engagement, frustrated users convert public rating aggregators into a mass-movement coercion tool, weaponizing coordinated negative scores to force vendor attention.
- **PROOF:** Coercive review-bombing episodes on Steam, Metacritic, IMDb, Rotten Tomatoes, and app stores triggered when vendors appear unresponsive or inaccessible to direct user feedback. ([source](https://en.wikipedia.org/wiki/Review_bomb))

### `MKTPL-041` — marketplace_reputation_systems (`ENCYC`)
- **DON'T:** NEVER interpret a short-window surge of extreme negative ratings on an aggregator (Steam, Metacritic, IMDb, Rotten Tomatoes) as a direct measure of intrinsic product quality.
- **WHEN:** Rapid, short-period downward rating spikes occurring on media or software aggregators during creator or distributor controversies.
- **WHY:** Coordinated protests and trolling inject scores driven by external grievances rather than product attributes, invalidating raw average ratings as a quality signal.
- **PROOF:** Temporal review-bombing bursts organized via online message boards targeting Steam, Metacritic, IMDb, Rotten Tomatoes, and app stores over developer or owner actions external to the work. ([source](https://en.wikipedia.org/wiki/Review_bomb))

### `MKTPL-042` — marketplace_trust (`ENCYC`)
- **DON'T:** NEVER omit verifiable seller credibility signals on a digital storefront while relying on brick-and-mortar impulse commitment.
- **WHEN:** Online retail checkouts where shoppers vet sellers across external review websites and social networks prior to paying.
- **WHY:** Any perceived lack of trust in the online seller causes buyers who have already populated a virtual cart to abort checkout and shift to one of the >=5 competing sites they compared.
- **PROOF:** E-commerce cart abandonment research identifying lack of trust in the online seller alongside ~10-source pre-purchase verification (review sites, social networks, competing webshops). ([source](https://en.wikipedia.org/wiki/Abandonment_rate))

### `MKTPL-043` — physical_marketplace_operations (`ENCYC`)
- **DON'T:** DO NOT design physical marketplace architecture or trading schedules without matching local solar/climate exposure and product perishability cycles.
- **WHEN:** Physical retail markets operating in high-insolation arid regions or handling mixed fresh-produce and non-perishable inventory.
- **WHY:** Uncovered layouts under fierce sun expose traders and buyers to solar heat stress, while failing to separate morning fresh-produce hours from night non-perishable hours mismatches ambient heat and perishability windows.
- **PROOF:** Covered long-strip Middle Eastern bazaars/souks protecting against fierce sun versus mild-climate open-air markets and Asian morning (fresh produce) / night (non-perishables) market schedules. ([source](https://en.wikipedia.org/wiki/Marketplace))

### `MKTPL-044` — platform_moderation (`ENCYC`)
- **DON'T:** DO NOT conflate deliberate hostile disinformation, misread satire, and unfavorable credible reporting under an uncalibrated catch-all "fake news" label.
- **WHEN:** Content moderation, media literacy, or public political discourse where high-profile actors label negative press coverage as "fake news."
- **WHY:** Because "fake news" lacks a fixed definition, collapsing distinct failure modes into one label lets actors cast doubt on credible reporting, systematically undermining public trust in serious media coverage.
- **PROOF:** Information disorder taxonomy breakdown and weaponized "fake news" rhetoric documented around mainstream media trust erosion. ([source](https://en.wikipedia.org/wiki/Fake_news))

### `MKTPL-045` — subscription_economics (`ENCYC`)
- **DON'T:** NEVER equate continued recurring digital-subscription billing with active customer valuation or satisfaction.
- **WHEN:** Recurring-interval digital subscription models relying on automatic periodic billing without explicit re-affirmation.
- **WHY:** Consumer inertia causes customers to continue paying for services they no longer value simply because they do not realize they are still subscribed, masking latent churn and zero-utility accounts.
- **PROOF:** Subscription-inertia phenomenon in recurring digital products where subscribers inadvertently continue paying for unvalued services they do not realize are still active. ([source](https://en.wikipedia.org/wiki/Subscription_business_model))
