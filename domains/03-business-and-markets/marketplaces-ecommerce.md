# E-Commerce & Marketplaces (`114` distilled walls · `20` Diamond S3)

> Disintermediation, cold-start failure, chargeback/return fraud & commingling  
> Pillar: [Business, Finance, Sales & Law](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (44)

### `MKTPL-001` — ad_tech_auctions (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** Do not use a standard VCG auction when selling complementary goods or hybrid ad slots if competitive revenue is required.
- **WHEN:** Allocating bundled or complementary goods (such as an ad slot accepting either 1 image ad or k text ads) among high-value bidders.
- **WHY:** Under complementarities, VCG prices collapse to low or zero revenue even when a competitive (core) outcome could capture substantial revenue without blocking coalitions defecting.
- **PROOF:** arXiv:1505.07911v2 ("Core-competitive Auctions") documents that VCG produces low or even zero revenue under complementarities despite high agent valuations, motivating core-competitive auctions for the Text-and-Image ad-slot setting. ([source](http://arxiv.org/abs/1505.07911v2))

### `MKTPL-002` — ad_tech_auctions (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** Do not deploy a deterministic incentive-compatible auction in a Text-and-Image ad slot when O(ln ln k) core-competitive revenue scaling is needed as text-ad slot capacity k grows.
- **WHEN:** Selling an ad slot configurable as either 1 image ad or k text ads via an incentive-compatible mechanism.
- **WHY:** Deterministic incentive-compatible mechanisms hit a tight Theta(sqrt(ln k)) core-competitiveness lower bound, suffering exponentially worse worst-case revenue loss relative to the minimum core than an O(ln ln k) randomized auction.
- **PROOF:** arXiv:1505.07911v2 ("Core-competitive Auctions") proves tight bounds for the Text-and-Image ad slot: a randomized auction achieves O(ln ln k) core-competitiveness, whereas any deterministic incentive-compatible auction cannot beat Theta(sqrt(ln k)). ([source](http://arxiv.org/abs/1505.07911v2))

### `MKTPL-061` — low_ticket_bizopp_rule_trap (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT price a liquidation-sourcing or work-at-home e-commerce kit below $500 assuming exemption from the FTC Business Opportunity Rule.
- **WHEN:** When selling online inventory-liquidation plans, associate kits, or earnings-claim business packages to consumers.
- **WHY:** Effective March 1, 2012, the FTC revised 16 C.F.R. § 437 (76 FR 76816, 76821) to eliminate the prior $500 monetary threshold specifically to curb deceptive work-at-home schemes, exposing low-ticket ($148) liquidation kits with earnings claims to full Business Opportunity Rule summary judgment.
- **PROOF:** United States v. Zaken Corp. (C.D. Cal. Sept. 18, 2014); 16 C.F.R. § 437 et seq., 76 FR 76816, 76821 ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKTPL-065` — texas_tcp_anti_slapp_commercialization (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume private NDA-breach, oral-contract, or commercialization-cooperation disputes are immune from anti-SLAPP dismissal in Texas litigation.
- **WHEN:** Litigating breach of a nondisclosure agreement, oral agreement, or promise to cooperate in commercializing technology under Texas law (TEX. CIV. PRAC. & REM. CODE § 27.003).
- **WHY:** Under TEX. CIV. PRAC. & REM. CODE § 27.001(7)(E), a court plurality can classify commercialization-related communications as touching 'a good, product or service in the marketplace,' exposing private NDA and commercialization contract claims to TCPA 'matter of public concern' dismissal even when a dissent argues no marketplace good or service exists.
- **PROOF:** Gensetix, Inc. v. Baylor College of Medicine, Diakonos Research, Ltd., and William K. Decker (Tex. App.—Houston [14th Dist.] Dec. 31, 2020, No. 14-19-00488-CV) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKTPL-069` — ucc_cover_resale_profit_noncredit (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER deduct a buyer-trader's profits from reselling late or nonconforming goods to a fourth party when calculating UCC 2-712(2) cover damages against the breaching seller.
- **WHEN:** A buyer-trader covers with a substitute supplier (Unifert) to meet a downstream contract (Altawreed) and is forced to retain and resell the breaching seller's late shipment to a fourth party (Janssens).
- **WHY:** Under UCC 2-712(2), 'expenses saved in consequence of the seller's breach' are strictly limited to costs that would have arisen had there been no breach; independent gains from mitigating and reselling unwanted late goods are not saved breach-avoided expenses, so the breaching seller receives zero credit.
- **PROOF:** Fertico Belgium S. A. v. Phosphate Chemicals Export Ass'n (N.Y. Ct. App. June 9, 1987, Bellacosa, J.) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKTPL-073` — internal_partnership_udtpa_exclusion (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER rely on statutory Unfair and Deceptive Trade Practices Act (UDTPA) treble damages to prosecute a co-partner's covert diversion of partnership jobs or misreported start dates.
- **WHEN:** General partners sue a co-partner under North Carolina's UDTPA for secretly working client jobs alone and misreporting job start dates to exclude co-partners from wages and assets.
- **WHY:** UDTPA treble damages require unfair or deceptive acts 'in or affecting commerce'; under White v. Thompson (676 S.E.2d 104), internal misconduct between co-partners over partnership opportunities and schedules is not in or affecting commerce, causing appellate reversal of treble damages.
- **PROOF:** White v. Thompson, 676 S.E.2d 104 (N.C. Ct. App. May 5, 2009) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKTPL-074` — external_accountant_commerce_liability (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume a hired third-party bookkeeper or accountant shares a co-partner's internal-governance immunity from UDTPA treble damages.
- **WHEN:** A partnership hires an external or separate individual (even a partner's relative) to maintain partnership accounting records and that bookkeeper commits deceptive accounting acts.
- **WHY:** Unlike a co-partner's internal diversion of jobs, deceptive record-keeping by a hired accountant providing accounting services to the partnership occurs 'in or affecting commerce,' sustaining UDTPA treble damages against the accountant even when trebling against the co-partner is reversed.
- **PROOF:** White v. Thompson, 676 S.E.2d 104 (N.C. Ct. App. May 5, 2009) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKTPL-102` — contractor_control_paradox (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER impose standardized uniforms, mandatory scripts, fixed schedules, or rate controls on 1099 marketplace supply to fix quality or curb leakage.
- **WHEN:** On-demand labor marketplaces structured around independent-contractor (1099) unit economics in jurisdictions enforcing control or ABC tests.
- **WHY:** Operational standardization meant to protect brand quality legally constitutes employer control, triggering W-2 reclassification lawsuits that retroactively impose minimum wage, overtime, payroll taxes, and workers' compensation onto thin commission spreads.
- **PROOF:** In May 2023, Handy Technologies agreed to a $6M settlement with the San Francisco and Los Angeles District Attorneys—including $4.8M in restitution for roughly 25,000 workers—over California AB 5 misclassification allegations, forcing operational changes to grant workers control over rates and terms. ([source](https://www.staffingindustry.com/news/global-daily-news/handy-pay-6-million-settle-ic-misclassification-case-brought-san-francisco))

### `MKTPL-107` — prepaid_voucher_expiration_liability (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER rely on aggressive expiration "breakage" in prepaid marketplace vouchers or credit bundles without auditing federal EFTA gift-card and state escheatment laws.
- **WHEN:** Daily-deal, subscription-credit, or prepaid service marketplaces modeling unredeemed customer balances as high-margin breakage revenue.
- **WHY:** Short expiration clocks and fine-print redemption traps violate EFTA gift-card protections and state consumer statutes, converting anticipated breakage profits into class-action settlement liabilities.
- **PROOF:** Groupon faced major class-action litigation and state-level settlements over rigid voucher expiration windows, restrictive fine print, and federal Electronic Fund Transfer Act (EFTA) / gift-card compliance. ([source](https://www.hinchnewman.com/internet-law-blog/2012/04/groupon-reaches-preliminary-settlement-of-consumer-protection-law-allegations/))

### `MKTPL-117` — amazon_bsa_section3_freeze (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER source Amazon FBA inventory via retail arbitrage or unverified liquidators expecting 90-day fund release after suspension
- **WHEN:** When operating an Amazon third-party seller account under the Business Solutions Agreement (BSA)
- **WHY:** Under BSA Section 3, Amazon can unilaterally suspend an account, strip the Buy Box, freeze payouts, and threaten FBA inventory disposal upon an authenticity or IP complaint. Seller Performance rejects retail receipts or liquidator invoices lacking traceable B2B chain of custody to the brand owner, and waiting 90 days does not auto-release funds—Amazon issues final denials keeping balances indefinitely unless challenged via Section 20 AAA binding arbitration.
- **PROOF:** Amazon BSA Section 3 and Section 20 legal postmortems document indefinite payout freezes, FBA inventory disposal deadlines, and automated Seller Central POA rejections when invoices lack direct brand-owner chain of custody, requiring pre-arbitration demand letters or AAA arbitration to recover withheld proceeds. ([source](https://ecom.law/amazon-section-3-deactivation/))

### `MKTPL-120` — vamp_dispute_ratio_trap (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely on winning chargeback representment to keep your subscription merchant account safe from card-network monitoring termination
- **WHEN:** Operating card-not-present recurring physical subscriptions or free-to-paid trial conversions above 1,500 monthly transactions
- **WHY:** Cardholders who forget trial conversions or face friction canceling trigger TC40 fraud reports and TC15 disputes; because both stay permanently in the VAMP numerator even when representment succeeds, breaching 1.5% incurs acquirer fines and processing termination unless deflected pre-dispute.
- **PROOF:** Under the Visa Acquirer Monitoring Program (VAMP), the dispute ratio is (TC40 fraud reports + TC15 disputes) / TC05 settled CNP transactions with an excessive threshold lowered from 2.2% to 1.5% (1,500+ monthly cases); winning a representment recovers funds but does NOT remove the dispute from the VAMP ratio. ([source](https://corporate.visa.com/content/dam/VCOM/corporate/visa-perspectives/security-and-trust/documents/visa-acquirer-monitoring-program-fact-sheet-2025.pdf))

### `MKTPL-124` — ping_tree_adverse_selection (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER cascade rejected Tier-1 cherry-picked leads down a blind ping-tree waterfall to lower-tier or shared-lead buyers without dynamic bid-floor repricing
- **WHEN:** When operating a real-time ping/post lead marketplace where top buyers filter on high-intent credit, geo, or underwriting attributes
- **WHY:** Tier-1 buyers extract all high-intent prospects during the ping phase, leaving downstream waterfall buyers with adversely selected low-credit or unresponsive remnants; lower-tier conversion rates collapse toward zero, triggering aggressive buyer cap cuts and elevated refund/return claims
- **PROOF:** In shared-lead ping trees distributed to 3-4 buyers, buyers #2-#4 face near-zero conversion rates unless buyer #1 fails to connect within 5 minutes, causing lower tiers to inflate return/dispute rates and cut price floors ([source](https://data-pix.com/how-ping-tree-systems-maximize-lead-revenue/))

### `MKTPL-125` — checkout_extension_attribution_hijack (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely on unmodified last-click affiliate network attribution in high-coupon consumer or SaaS verticals where browser extensions intercept the checkout funnel
- **WHEN:** When content creators, SEO review publishers, or advertisers pay commissions via last-click affiliate networks (Impact, CJ, Awin, Rakuten)
- **WHY:** Coupon browser extensions trigger at the payment gateway and overwrite existing affiliate tracking cookies milliseconds before purchase completion, siphoning 100% of upper-funnel publisher commissions for zero incremental demand while inflating merchant CAC
- **PROOF:** In re PayPal Honey Browser Extension Litigation alleges PayPal Honey operated as a "Trojan horse" at checkout, swapping creator affiliate links with its own partner ID to capture last-click commissions ([source](https://www.courthousenews.com/paypal-unlikely-to-dodge-class-action-from-influencers-over-lost-commissions/))

### `MKTPL-130` — authentication_liability (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER take physical possession of consigned luxury goods and market "100% authenticated" guarantees expecting eBay-style marketplace immunity.
- **WHEN:** When designing a managed consignment or secondary luxury platform's custody, pricing, and authentication marketing claims.
- **WHY:** Taking physical possession, controlling pricing and marketing, and asserting direct authentication authority strips away passive-marketplace immunity under Tiffany v. eBay, exposing the platform to direct Lanham Act trademark counterfeiting (15 U.S.C. § 1114) and false advertising (15 U.S.C. § 1125(a)(1)(B)) liability whenever even a tiny fraction of superfakes slip through.
- **PROOF:** In Chanel, Inc. v. The RealReal, Inc. (Case No. 1:18-cv-10626, SDNY), Judge Vernon S. Broderick denied TRR's motion to dismiss trademark counterfeiting and false advertising claims in March 2020, holding Tiffany v. eBay inapplicable because TRR physically holds goods, controls pricing, and advertises expert authentication. ([source](https://law.justia.com/cases/federal/district-courts/new-york/nysdce/1:2018cv10626/504750/39/))

### `MKTPL-137` — ftc_mail_order_rule_delays (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER treat customer silence after an indefinite or extended overseas shipping delay as implied consent to keep the order open
- **WHEN:** Dropshipping without verified supplier inventory when factory backorders or customs bottlenecks push shipping past the advertised or 30-day default window
- **WHY:** Under FTC 16 CFR Part 435, relying blindly on overseas supplier promises without stock verification violates the "reasonable basis" requirement for the 30-day default shipping rule. For indefinite or further extended delays, buyer silence legally counts as cancellation—requiring express affirmative consent or a mandatory refund within 7 working days (cash/ACH) or one billing cycle (credit card).
- **PROOF:** FTC 16 CFR Part 435 (Mail, Internet, or Telephone Order Merchandise Rule): 30-day default ship window, reasonable-basis stock check, express affirmative consent for indefinite/extended delays, and 7-working-day / one-billing-cycle refund rule. ([source](https://www.ftc.gov/legal-library/browse/rules/mail-internet-or-telephone-order-merchandise-rule))

### `MKTPL-142` — payment_processing_risk (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT track payment processor risk solely via formal chargebacks when Visa VAMP adds both fraud reports (TC40) and disputes (TC15) in the same numerator.
- **WHEN:** Scaling $997-$10,000+ digital courses or coaching offers on standard merchant aggregators like Stripe
- **WHY:** Even if you refund a transaction after a TC40 fraud notice, it stays in the VAMP numerator alongside TC15 disputes; breaching 0.9%-1.5% or spiking dollar dispute ratios triggers 10%-30% rolling reserves for 180 days and 5-year MATCH blacklisting across processors.
- **PROOF:** Visa Acquirer Monitoring Program (VAMP) formula (TC40 + TC15) / Settled CNP hits Excessive at 1.5% ($8/event fee), while acquirers enforce 0.9%-1.0% internal triggers, 10%-30% 90-to-180-day Stripe reserves, and 5-year MATCH blacklisting. ([source](https://www.chargeflow.io/blog/vamp-visa-acquirer-monitoring-program))

### `MKTPL-054` — ipo_regulatory_disclosure (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT bring a Section 10(b) or Rule 10b-5 IPO omission claim solely over an undisclosed foreign agency meeting when substantive risks are disclosed.
- **WHEN:** When an e-commerce issuer files an IPO registration statement that extensively discloses substantive investment risks.
- **WHY:** In Christine Asia Co. v. Alibaba Group Holding Ltd., the S.D.N.Y. granted defendants' motion to dismiss Exchange Act §§ 10(b) and 20(a) claims, ruling that an offering document fully disclosing substantive risks is not materially misleading merely for omitting a foreign agency (SAIC) meeting underscoring compliance duties.
- **PROOF:** Christine Asia Co. v. Alibaba Group Holding Ltd. (S.D.N.Y. June 24, 2016) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKTPL-055` — marketplace_products_liability (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume hosting third-party marketplace listings automatically shields the platform from seller tort liability.
- **WHEN:** When an online marketplace allows third-party vendors to sell physical goods under state stream-of-commerce seller laws.
- **WHY:** Under Texas products-liability law analyzed in Morgan McMillan v. Amazon.com, Incorporated, if a platform's operational role crosses from merely "facilitating" the stream of commerce into "placing" products into it, the marketplace qualifies as a statutory "seller" potentially liable for unsafe-product injuries.
- **PROOF:** Morgan McMillan v. Amazon.com, Incorporated (5th Cir. Dec. 18, 2020), citing New Tex. Auto Auction Servs., L.P. v. Gomez de Hernandez, 249 S.W.3d 400, 402 (Tex. 2008) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKTPL-058` — executive_ftc_personal_liability (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume a corporate FTC settlement or shifting to a consultant role insulates an individual officer from personal liability.
- **WHEN:** When the FTC brings a Section 5(a) enforcement action against an e-commerce company and its executives over continuity plans.
- **WHY:** As shown in FTC v. Commerce Planet, Inc., even after the FTC settles with the corporate entity and other officers, it can maintain separate counts under 15 U.S.C. § 45(a) seeking both injunctive and monetary equitable relief directly against a former president and consultant in his individual capacity.
- **PROOF:** Federal Trade Commission v. Commerce Planet, Inc. (C.D. Cal. June 22, 2012) — individual claim against former president and consultant Charles Gugliuzza ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKTPL-059` — trademark_counterfeiting_confusion (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely on a presumption of consumer confusion in a Lanham Act Section 1114 counterfeiting suit when product packaging differs.
- **WHEN:** When enforcing a trademarked product name against a competing e-commerce or retail SKU with distinct physical packaging.
- **WHY:** In Arcona, Inc. v. Farmacy Beauty, LLC, the Ninth Circuit held that 15 U.S.C. § 1114 requires likelihood of confusion for counterfeiting claims and refused to presume confusion where competing "EYE DEW" skincare packaging differed in shape, design scheme, text, and colors.
- **PROOF:** Arcona, Inc. v. Farmacy Beauty, LLC (9th Cir. Oct. 1, 2020) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKTPL-062` — cda_230_marketplace_design (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely on CDA Section 230(c)(1) immunity when a marketplace's own website design features allegedly facilitate illegal sales.
- **WHEN:** When an online peer-to-peer marketplace structures search, filtering, or transaction workflows around regulated goods.
- **WHY:** In Daniel v. Armslist, LLC, the Wisconsin Court of Appeals reversed dismissal under 47 U.S.C. § 230(c)(1) and (e)(3), holding that claims targeting how the platform's own website design features facilitated an unlawful firearm sale do not treat the marketplace merely as a third-party publisher.
- **PROOF:** Daniel v. Armslist, LLC (Wis. Ct. App. Apr. 19, 2018) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKTPL-063` — individual_counterfeit_test_buy (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER rely on corporate formation to shield an individual operator from Lanham Act liability after counterfeit test purchases.
- **WHEN:** When an individual officer or owner operates a business promoting and selling unauthorized branded goods online or wholesale.
- **WHY:** In Chanel, Inc. v. Veronique Idea Corp., undercover investigator test purchases documenting unauthorized sales of "CC"-marked costume jewelry led to a Stipulated Consent Permanent Injunction and partial summary judgment on Lanham Act §§ 1114(1)/1125(a) liability and damages against both the corporation and the individual.
- **PROOF:** Chanel, Inc. v. Veronique Idea Corp., 795 F. Supp. 2d 262 (S.D.N.Y. June 28, 2011) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKTPL-064` — billing_intermediary_uncollectables (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume a network billing intermediary holds collected user fees in trust or owes fiduciary duties when caller chargebacks occur.
- **WHEN:** When a merchant contracts with a telecom or payment network billing intermediary under a billing services agreement.
- **WHY:** In Creative Marketing Associates, Inc. v. AT&T, the Eighth Circuit affirmed summary judgment rejecting claims for money owed, fiduciary breach, fraud, and constructive trust because the billing services agreement explicitly allocated caller disputes and "uncollectables" back to the merchant.
- **PROOF:** Creative Marketing Associates, Inc. v. AT&T (8th Cir. Feb. 2, 2007) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKTPL-066` — unendorsed_foreign_check_misposting (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER credit an unendorsed foreign-currency check lacking a payee account number to a merchant's general operating account after spot-FX conversion.
- **WHEN:** A bank receives an unendorsed foreign check by mail with unknown intake provenance while the merchant maintains both an operating account and a dedicated wire-transfer account.
- **WHY:** Converting an unendorsed, unrouted foreign check (such as £51,458.40 drawn on Citibank N.A. London) at that day's exchange rate and posting USD into the operating account misrepresents available payment funds; when the merchant relies on that balance to ship inventory, the bank incurs jury liability for negligent misrepresentation.
- **PROOF:** Synergy Communications, Inc. v. Citizens Bank (Mass. Super. Ct. Mar. 17, 2003, Botsford, J.) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKTPL-067` — cross_border_payment_rail_verification (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT ship high-value cross-border inventory based on an operating-account balance increase without verifying settlement arrived via the contracted wire rail and wire account.
- **WHEN:** Fulfilling an export order ($74,400 for 200 wireless phones) for an unverified foreign buyer ('Jasa Campbell' in Uganda) after instructing wire payment to a dedicated wire-transfer account.
- **WHY:** An unendorsed mailed check from a different purported issuer (Conrad International) miscredited into the general operating account mimics receipt of the expected wire; releasing goods before confirming matching wire settlement and drawer identity exposes the merchant to total fulfillment loss if the foreign instrument fails.
- **PROOF:** Synergy Communications, Inc. v. Citizens Bank (Mass. Super. Ct. Mar. 17, 2003) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKTPL-068` — statutory_unfair_practice_claim_split (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume a jury verdict finding negligent misrepresentation against a payment bank automatically resolves a companion statutory unfair-business-practice claim.
- **WHEN:** Litigating commercial account-misrepresentation disputes in Massachusetts asserting both common-law negligent misrepresentation and Mass. G.L. c. 93A, § 11.
- **WHY:** Trial courts can reserve the G.L. c. 93A, § 11 claim solely for judicial determination on the jury-trial record rather than submitting it to the jury, meaning a plaintiff's jury win on negligent misrepresentation does not automatically establish statutory unfair-or-deceptive-act liability or c. 93A remedies.
- **PROOF:** Synergy Communications, Inc. v. Citizens Bank (Mass. Super. Ct. Mar. 17, 2003, reserving G.L. c. 93A, § 11 claim) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKTPL-070` — letter_of_credit_late_delivery_lockin (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT leave a B2B trade letter of credit drawable without enforceable shipment-cutoff conditions when you rely on timely upstream delivery to fulfill downstream contracts.
- **WHEN:** An intermediary commodity trader opens a letter of credit for fixed delivery dates (Nov 20 and Nov 30 tranches of fertilizer) while bound to an onward third-party sale.
- **WHY:** If the upstream seller misses delivery dates yet presents against and collects on the letter of credit, the buyer-trader—even after purchasing substitute cover goods—has no commercially reasonable alternative but to retain and liquidate the late, nonconforming shipment on the secondary market.
- **PROOF:** Fertico Belgium S. A. v. Phosphate Chemicals Export Ass'n (N.Y. Ct. App. June 9, 1987) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKTPL-071` — forced_retention_preserves_cover_right (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT forfeit or waive UCC 2-712 cover damages merely because an already-honored letter of credit forces retention and resale of the breaching seller's nonconforming goods.
- **WHEN:** A buyer-trader has already procured substitute cover goods for its downstream customer before being compelled by a drawn letter of credit to take the original seller's late delivery.
- **WHY:** Because the honored letter of credit leaves the buyer-trader no commercially reasonable alternative other than retaining and reselling the late shipment to mitigate loss, New York's highest court holds that such forced retention does not negate the buyer's prior valid exercise of UCC 2-712 cover.
- **PROOF:** Fertico Belgium S. A. v. Phosphate Chemicals Export Ass'n (N.Y. Ct. App. June 9, 1987) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKTPL-103` — supply_side_multihoming (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER underwrite winner-take-all marketplace moats or unilateral fee increases when supply can run competing apps simultaneously at near-zero switching cost.
- **WHEN:** Two-sided mobility, food-delivery, or gig marketplaces where drivers, couriers, and merchants hold non-exclusive capacity across competing apps.
- **WHY:** Multi-homing lets supply route each marginal hour or order to whichever platform offers the best incentive or lowest commission that week, breaking network lock-in and converting expected monopoly pricing power into ongoing fee competition.
- **PROOF:** SEC Form 10-K/20-F risk disclosures for Uber, Grab, and DoorDash explicitly warn that low switching costs and multi-homing drivers or merchants compress supply counts, degrade localized network density, and prevent unilateral pricing power. ([source](https://resources.rework.com/libraries/marketplace-growth/marketplace-multi-tenanting))

### `MKTPL-104` — p2p_insurance_claims_volatility (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER model P2P rental marketplace insurance and trip-support expenses as predictable SaaS percentages without budgeting for loss severity and reinsurance spikes.
- **WHEN:** Peer-to-peer vehicle or equipment rental marketplaces assuming third-party liability, physical damage protection, and roadside claims handling.
- **WHY:** Adverse loss trends, catastrophic accidents, and fraudulent claims scale faster than fee revenue and trigger higher carrier deductibles or reinsurance premiums, eroding contribution margin even as gross bookings grow.
- **PROOF:** SEC 10-K/S-1 risk disclosures for peer-to-peer car-sharing marketplaces disclose that auto liability, physical damage, and trip-support claims constitute one of the largest variable cost centers, where unexpected claims severity, fraud, or inadequate reserves directly compress operating margins. ([source](https://www.sec.gov/Archives/edgar/data/1839608/000095017024057835/getr-20240331.htm))

### `MKTPL-111` — marketplace_concentration_dis_synergy (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT model Amazon FBA roll-up corporate shared services as a positive synergy over 85%-90% single-marketplace revenue
- **WHEN:** When rolling up niche third-party Amazon brands into a centrally staffed corporate holding company
- **WHY:** Owner-operators run lean FBA brands with minimal executive salary and tight SKU attention. Replacing them with centralized corporate SG&A, M&A/professional fees, and multi-brand supply-chain layers raises fixed overhead just as Amazon doubles CPC ad prices and hikes FBA fees, turning solo-profitable brands cash-negative inside an 85%-92% Amazon-concentrated portfolio.
- **PROOF:** Thrasio derived 85%-90% of revenue from Amazon across 200+ brands before its Feb 2024 Chapter 11 filing; publicly traded Aterian's SEC Form 10-K reports ~88%-92% of net revenue concentrated on Amazon, while Perch (sold to Razor Group in Mar 2024) and Berlin Brands Group (taken over by lender HPS in 2024) underwent distressed restructurings. ([source](https://www.sec.gov/Archives/edgar/data/1757715/000143774924008398/ater20231231_10k.htm))

### `MKTPL-113` — payment_processor_rolling_reserve (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER scale paid ad volume 4x+ on a single aggregated gateway like Shopify Payments or Stripe without a 10%-30% cash buffer
- **WHEN:** When a DTC store experiences a sudden 60-day order surge (e.g., viral TikTok/Meta scale) on a single payment aggregator
- **WHY:** Aggregators underwrite fulfillment/chargeback liability rather than growth and face Visa VAMP portfolio caps (50-70 bps across their merchant pool; 1.5% merchant excessive threshold counting both TC40 fraud warnings and TC15 disputes). A sudden 4x-5x order spike triggers automated 10%-30% 90-180 day rolling reserves or payout pauses, starving inventory and ad cash while profitable on paper.
- **PROOF:** Visa tightened VAMP's excessive merchant threshold from 2.2% to 1.5% (aggregating TC40 fraud warnings and TC15 disputes at 1,500+ monthly items) and monitors acquirer portfolios at 50-70 bps; DTC postmortems document Shopify Payments/Stripe imposing unannounced 10%-30% 90-180 day rolling reserves or payout freezes after 4x order surges. ([source](https://www.shadea.io/blog/best-high-risk-payment-processors-ecommerce))

### `MKTPL-121` — hybrid_box_ecommerce_cannibalization (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER launch an uncurated direct-buy e-commerce storefront inside a curated subscription box business to chase incremental TAM
- **WHEN:** Operating a scheduled, inventory-aggregated curated box model with multi-size SKU assortments
- **WHY:** Scheduled boxes succeed because demand is pre-batched and stylists substitute across available inventory; an open direct-buy storefront exposes raw SKU-size stockouts, recruits volatile single-item shoppers with lower LTV, and creates inventory mismatches that force gross-margin-destroying clearance markdowns.
- **PROOF:** Stitch Fix's 2021 Freestyle direct-buy rollout blurred its curated styling positioning, disrupted scheduled fulfillment-center inventory forecasting, skewed acquisition toward higher-churn non-Fix shoppers, and preceded an active-client decline from >3.8-4.0M peak to ~2.27M. ([source](https://s21.q4cdn.com/158972969/files/doc_financials/2023/q4/0001576942-23-000114.pdf))

### `MKTPL-122` — card_network_trial_notice_compliance (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER convert a trial subscription without sending a pre-billing reminder 3 to 7 days prior and passing automated MCC 5968 web checks
- **WHEN:** Operating trial-to-paid subscription boxes or continuity billing classified under Merchant Category Code 5968
- **WHY:** Card schemes actively crawl merchant checkout and cancellation pages and audit pre-conversion notifications; missing the 7-day reminder or hiding online cancellation triggers direct scheme fines per infraction lifecycle and dispute reason-code losses.
- **PROOF:** Visa mandates a reminder email/SMS >=7 days before a free trial ends (Mastercard requires 3-7 days on >=7-day trials), online click-to-cancel parity, and runs automated web-crawling audits on MCC 5968 continuity merchants with scheme fines up to $50,000 (Visa) and $20,000+ (Mastercard). ([source](https://baremetrics.com/blog/card-network-rules-subscriptions))

### `MKTPL-127` — speculative_ticketing_fulfillment_default (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER permit unverified brokers to list unowned speculative tickets on a secondary exchange without full replacement-cost collateralization
- **WHEN:** Operating a secondary ticket marketplace with buyer-guarantee policies and high-volume professional broker supply
- **WHY:** Speculative listings act as uncollateralized short positions on scarce live inventory; when primary allocations tighten or prices surge before the event, brokers fail to deliver, transferring the entire spot replacement premium or chargeback cost onto the marketplace's balance sheet.
- **PROOF:** CBC and SEC S-1/10-K analyses of StubHub and Vivid Seats document that speculative brokers list tickets they do not yet own and default when high-demand event supply tightens, forcing marketplaces to buy inflated replacement tickets or absorb refunds and chargebacks netted against revenue. ([source](https://www.cbc.ca/news/investigates/stubhub-marketplace-mass-scalper-sec-filings-9.7265230))

### `MKTPL-128` — secondary_ticketing_broker_concentration (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT underwrite a secondary ticketing marketplace's unit economics as fragmented peer-to-peer retail when professional brokers control inventory liquidity
- **WHEN:** Forecasting take-rate durability and acquisition costs on a live-event resale exchange
- **WHY:** Unlike casual fan sellers, industrial brokers multi-home across exchanges, demand fee rebates, and instantly pull supply if primary box offices restrict ticket transfers or if a rival cuts seller commissions—compressing take rates and breaking P2P network-effect assumptions.
- **PROOF:** Vivid Seats' Form 10-K ($2.7B-$3.9B GOV) and StubHub's S-1 ($8.7B GMS, ~20.4% blended take rate) explicitly warn that a concentrated cohort of professional brokers drives substantial inventory volume, creating acute supplier-concentration risk. ([source](https://www.sec.gov/Archives/edgar/data/1856031/000119312526103023/seat-20251231.htm))

### `MKTPL-131` — inform_consumers_act_compliance (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER onboard high-volume sneaker, watch, or luxury resellers onto a U.S. marketplace without automated KYC bank/TIN verification and buyer-facing seller disclosures.
- **WHEN:** When a third-party marketplace seller crosses 200+ new or unused item sales totaling $5,000+ in gross revenue over 12 months.
- **WHY:** The federal INFORM Consumers Act (15 U.S.C. § 45f, effective June 2023) mandates collection, verification, and consumer-facing disclosure of identity, tax, and bank data for high-volume sellers of new or unused goods (like deadstock sneakers), exposing non-compliant platforms to FTC enforcement and mandatory seller suspension.
- **PROOF:** Under 15 U.S.C. § 45f (INFORM Consumers Act, effective June 2023), online marketplaces must collect, verify, and disclose identity, bank, and tax details for third-party sellers reaching 200+ new or unused items and $5,000+ in 12-month gross revenue. ([source](https://www.pearlcohen.com/the-inform-consumers-act-a-guide-to-compliance-for-online-marketplaces/))

### `MKTPL-132` — kdp_termination_royalty_forfeiture (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER treat unpaid 60-day KDP accrued royalties as guaranteed receivables or rely on litigation to recover balances from a terminated account
- **WHEN:** When building a self-publishing operation dependent on Amazon Kindle Direct Publishing payouts and account standing
- **WHY:** The 60-day payout lag keeps two months of earned royalties inside Amazon's control; under Section 5.4.8, an account-wide ban forfeits all unpaid royalties—even from compliant books—and mandatory individual arbitration makes recovering small-to-mid balances cost-prohibitive.
- **PROOF:** KDP Terms and Conditions pay ~60 days after month-end, assert permanent royalty forfeiture under Section 5.4.8 upon breach termination (even across unflagged titles), and mandate individual arbitration with a class-action waiver per WritersWeekly and IFM Synergy analyses. ([source](https://writersweekly.com/this-weeks-article/amazon-closed-my-kdp-account-after-almost-10-years-and-kept-my-royalties))

### `MKTPL-133` — kdp_select_exclusivity_kenp_cap (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT enroll a digital book in KDP Select while expecting to sell the ebook direct on your own website or monetize reads past 3,000 KENP
- **WHEN:** When enrolling ebooks in Amazon KDP Select (Kindle Unlimited) or pricing long-form box sets and omnibuses for KENP payouts
- **WHY:** KDP Select locks digital distribution exclusively to Amazon for 90-day cycles (even barring direct sales on your own site and stranding rights during account freezes), while the 3,000-page KENP cap truncates Global Fund payouts on ultra-long titles or box sets.
- **PROOF:** Amazon KDP Select Terms enforcing strict 90-day web-wide digital exclusivity alongside Kindle Unlimited KENP anti-fraud rules capping compensated reads at 3,000 normalized pages per book per customer. ([source](https://kdp.amazon.com/terms-and-conditions))

### `MKTPL-134` — app_store_rev_share_aggregation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER model Shopify App Store revenue share on net post-refund receipts or expect separate Partner accounts to reset the $1M exemption
- **WHEN:** Building financial models, multi-app portfolios, or M&A carve-outs for Shopify App Store businesses
- **WHY:** Charging 15% on gross sales before refunds inflates the effective take-rate on high-refund merchant cohorts, while mandatory Associated Developer Account aggregation under the Partner Program Agreement triggers immediate 15% taxation across acquired or spun-out apps.
- **PROOF:** Shopify App Store Revenue Share documentation (updated effective June 16, 2025, counting revenue from Jan 1, 2025) replaced the annual $1M exemption reset with a one-time $1,000,000 USD lifetime cap aggregated across all apps and Associated Developer Accounts, charging 15% above $1M (or 15% from dollar zero if prior-year App Store revenue >=$20M or gross company revenue >=$100M) on gross sales without deducting refunds, plus a separate 2.9% processing fee and regional Regulatory Operating Fees. ([source](https://shopify.dev/docs/apps/launch/distribution/revenue-share))

### `MKTPL-135` — section_321_de_minimis_repeal (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER predicate cross-border D2C unit economics on permanent Section 321 duty-free Entry Type 86 air-parcel clearance
- **WHEN:** Modeling pricing, gross margins, or fulfillment lanes for sub-$800 parcels shipped direct from China or Hong Kong to U.S. consumers
- **WHY:** Section 321 (19 U.S.C. § 1321) is revocable by Executive Order and CBP interim final rules indefinitely suspending Entry Type 86 and informal release pathways. Losing de minimis immediately subjects low-value parcels to 10-digit HTS tariffs, formal or adjusted informal entry filings, and per-parcel customs fees, erasing thin direct-from-factory margins overnight.
- **PROOF:** 19 U.S.C. § 1321 (Section 321) $800/day de minimis threshold, Entry Type 86 suspension via CBP interim final rules and Executive Orders stripping China/Hong Kong and global de minimis eligibility, and PDD Holdings (Temu) / Shein Form 20-F/10-K trade-policy risk disclosures. ([source](https://www.platton.ai/insights/customs/section-321-de-minimis/))

### `MKTPL-136` — dropshipper_ior_recharacterization (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume operating strictly as a digital storefront or fulfillment intermediary insulates you from Importer of Record liability
- **WHEN:** Marketing and collecting payment for direct-from-China dropshipped goods while leaving customs entry under a foreign factory or nominal U.S. shell
- **WHY:** When nominal U.S. entities or foreign sellers improperly clear goods, CBP pierces the arrangement and assigns strict Importer of Record liability to the online seller or fulfillment entity that actually controls the importation—imposing full back duties and 19 U.S.C. § 1592 penalties regardless of "pure marketer" framing.
- **PROOF:** CBP enforcement piercing nominal U.S. entities and foreign dropshipper shells to assign strict Importer of Record (IOR) liability to online sellers controlling importation. ([source](https://www.braumillerlaw.com/antidumping-countervailing-duties/))

### `MKTPL-141` — schedule_a_tro_asset_freeze (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER leave operating working capital sitting inside Amazon, Shopify Payments, PayPal, or Stripe balances when selling unvetted supplier SKUs
- **WHEN:** Testing generic, white-label, or factory-catalog products on U.S. e-commerce platforms without independent trademark and patent clearance
- **WHY:** Brand owners routinely file mass-joinder "Schedule A" lawsuits and obtain ex parte TROs with zero prior notice, compelling payment processors to immediately freeze 100% of merchant funds. Because federal defense litigation fees rapidly exceed the frozen balance, sellers are forced to forfeit frozen cash in settlement or default judgment.
- **PROOF:** Federal "Schedule A" mass-joinder IP lawsuits utilizing ex parte Temporary Restraining Orders (TROs) served directly on Amazon, Shopify Payments, PayPal, and Stripe to freeze merchant balances. ([source](https://www.kokoip.com/knowledge-base/shopify-patent-and-design-infringement-enforcement-playbook))

### `MKTPL-005` — platform_economics (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER conflate demand-side network effects with supply-side economies of scale when modeling platform unit economics or competitive moats.
- **WHEN:** Strategic modeling and pricing analysis of information and communication technology platforms versus traditional manufacturing businesses.
- **WHY:** Economies of scale cut the supplier's average production cost with volume, whereas network effects raise customer utility and willingness to pay as compatible user count grows; confusing the two misallocates capital between cost reduction and user-network expansion.
- **PROOF:** Economic distinction between network externalities (demand-side willingness-to-pay growth) and economies of scale (supply-side average production cost decline in manufacturing). ([source](https://en.wikipedia.org/wiki/Network_effect))

## Tier A — Empirical Failure Modes & Postmortems (65)

### `MKTPL-115` — fba_aged_fifo_surcharge_cliff (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume replenishing fresh FBA stock resets inventory aging or ignore the 271-day FIFO surcharge cliff
- **WHEN:** When carrying slow-moving or seasonal SKUs in Amazon FBA warehouses past 181 days of supply
- **WHY:** Amazon calculates inventory age via network-wide First-In, First-Out (FIFO) rather than batch tracking and snapshots balances on the 15th. Aged Inventory Surcharges escalate from $0.50-$1.50/cu ft (181-270 days) to a cliff of $5.45+/cu ft at 271 days and $7.00-$7.90+/cu ft at 366+ days, stacking simultaneously atop monthly storage and >22-week Storage Utilization Surcharges.
- **PROOF:** Amazon FBA aged inventory schedules assess monthly FIFO-based surcharges on the 15th climbing from $0.50-$1.50/cu ft (181-270 days) to $5.45+/cu ft (271+ days) and $7.00-$7.90+/cu ft (366+ days), stacking with Storage Utilization Surcharges triggered above 22 weeks of inventory. ([source](https://sellercentral.amazon.com/help/hub/reference/external/GJQNPA23YWVA4SBD))

### `MKTPL-079` — cold_start_ad_simulation (`DIAMOND-S3` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT stuff rich, high-dimensional persona attributes into LLM user simulations when forecasting cold-start e-commerce ad performance.
- **WHEN:** When simulating persona-conditioned responses across demographic segments for pre-launch e-commerce advertising campaigns lacking historical click logs.
- **WHY:** Extra persona details act as confounding noise that steers LLM generations away from baseline segment behavior; systematic ablations on real Google Ads campaigns show minimal demographic anchors consistently yield lower mean forecasting error than richer persona configurations.
- **PROOF:** What Matters for LLM Persona Simulation: Signal Form in Cold-Start E-Commerce Advertising (systematic ablations across five Google Ads demographic segments achieving MAE 24.9 and MAPE 26.1%). ([source](http://arxiv.org/abs/2611.08840v1))

### `MKTPL-080` — cold_start_ad_simulation (`DIAMOND-S3` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER calibrate LLM cold-start ad simulations with explicit quantitative CTR anchors instead of relative qualitative banner-blindness signals.
- **WHEN:** When prompting LLMs to estimate click/response metrics for cold-start e-commerce ad campaigns without pre-existing campaign performance logs.
- **WHY:** Numerical CTR anchors distort the LLM's internal calibration and induce severe prediction bias; on real Google Ads e-commerce campaign data, replacing explicit CTR anchors with a relative qualitative banner-blindness signal reduces MAE by 77.3%.
- **PROOF:** What Matters for LLM Persona Simulation: Signal Form in Cold-Start E-Commerce Advertising (77.3% lower MAE than LLM configurations using explicit CTR anchors, and 51.3% lower MAE than best non-LLM baseline). ([source](http://arxiv.org/abs/2611.08840v1))

### `MKTPL-129` — chargeback_prevention_blindspot (`DIAMOND-S3` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER rely solely on Verifi RDR or Ethoca pre-dispute auto-refund alerts to keep a high-risk continuity merchant out of Visa VAMP.
- **WHEN:** When engineering chargeback prevention and alert stacks for high-risk subscription or continuity billing funnels.
- **WHY:** Pre-dispute alerts intercept formal TC15 chargebacks before filing, but they do not suppress underlying TC40 fraud reports generated by issuers—so friendly-fraud or stolen-card traffic still inflates the VAMP numerator unless qualified under Compelling Evidence 3.0 (CE 3.0) prior-transaction linkage.
- **PROOF:** Disputed.ai VAMP Thresholds Guide & Visa VAMP Fact Sheet (2025): Pre-dispute resolution removes TC15 disputes contingent on extract timing, but does not remove TC40 fraud reports; only Compelling Evidence 3.0 (CE 3.0) qualification excludes eligible TC40 fraud records. ([source](https://disputed.ai/resources/guides/understanding-vamp-thresholds))

### `MKTPL-012` — checkout_fulfillment_attribution (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** In e-commerce fulfillment, do not force every order through a single delivery courier just to maximize carrier volume rebates instead of offering customers a courier choice.
- **WHEN:** When configuring shipping options at e-commerce checkout where carriers periodically lose or delay parcels.
- **WHY:** Removing carrier choice makes the merchant 100% causally responsible in the customer's eyes for any transit failure; letting the customer pick the courier transfers blame attribution for delivery errors onto the chosen courier or the customer's own selection, insulating merchant trust.
- **PROOF:** Rory Sutherland ('Ad Expert Reveals The Worst Mistakes In Marketing'): Sutherland calls single-carrier lock-in (to chase volume rebates) a "grotesque mistake," explaining that if a merchant mandates UPS/DPD and a parcel goes missing, the customer blames the merchant, whereas if the customer chose Royal Mail, they blame Royal Mail. ([source](https://www.youtube.com/watch?v=-g4mTQuaBrI))

### `MKTPL-013` — consumer growth benchmarks & virality (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT rely on paid advertising before building organic virality or network effects, and do NOT treat <=5% month-over-month user growth as breakout-viable for a consumer startup.
- **WHEN:** Operating an early-stage consumer app or marketplace from launch toward initial scale (e.g., first 1M users).
- **WHY:** At <=5% MoM, growth fails to compound to breakout scale, and omitting viral loops (e.g., Facebook photo-tagging prompts, Wordle social grids) or Metcalfe's-law network effects forces continuous paid spend whose acquisition stops as soon as ad budgets turn off.
- **PROOF:** Former Monzo & Grouper operator, YC Startup School 'Consumer Startup Metrics (Part 1)'—Monzo reached 1M customers before spending on direct ads; benchmarks 15% MoM (5x/yr) as good, 10% MoM (~3x/yr) as okay, and <=5% MoM as unlikely to break out. ([source](https://www.youtube.com/watch?v=fdD4y4Civp4))

### `MKTPL-029` — platform dependency & acquisition mix (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT allow paid growth to exceed 50% of total user acquisition (below a 50/50 organic-to-paid split) for any sustained period in a consumer company.
- **WHEN:** Scaling user acquisition across organic channels and paid ad networks in a consumer startup.
- **WHY:** Sustaining under 50% organic share makes growth structurally dependent on external ad duopolies (Google and Meta), leaving customer acquisition vulnerable to ad-auction price inflation and platform policy shifts.
- **PROOF:** Former Monzo & Grouper operator, YC Startup School 'Consumer Startup Metrics (Part 3)'—contrasts >80% organic (up to 100% early at Facebook/WhatsApp) against <50% organic, warning that heavy paid reliance hands growth control to Google and Meta. ([source](https://www.youtube.com/watch?v=fdD4y4Civp4))

### `MKTPL-032` — post_purchase_customer_support (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** In e-commerce, do not hide your customer service phone number or measure phone support by keeping calls as brief as possible and minimizing call volume.
- **WHEN:** When operating an online retail or e-commerce storefront where buyers may have non-standard questions, delivery failures, or cancellation requests outside the automated funnel.
- **WHY:** A slick checkout funnel only works for standard happy-path buyers; blocking or rushing human phone resolution the moment a customer deviates from the narrow purchase script turns solvable friction into acute frustration and permanent defection.
- **PROOF:** Rory Sutherland ('Ad Expert Reveals The Worst Mistakes In Marketing'): Sutherland warns that e-commerce sites make the pre-purchase funnel slick while hiding phone numbers and optimizing support to prevent calls or rush them; any customer with an unusual question, delivery issue, or cancellation then enters "a world of pain." ([source](https://www.youtube.com/watch?v=-g4mTQuaBrI))

### `MKTPL-033` — post_purchase_operations (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do not hand post-purchase customer responsibility over to operations teams incentivized purely by cost reduction rather than customer satisfaction.
- **WHEN:** At the post-checkout handoff in e-commerce organizations when responsibility moves from marketing/acquisition to fulfillment and customer service.
- **WHY:** Cost-center metrics (minimizing fulfillment spend, contact volume, and handle time) directly conflict with resolving delivery or cancellation issues, eroding repeat purchase and neutralizing the goodwill created by pre-purchase marketing.
- **PROOF:** Rory Sutherland ('Ad Expert Reveals The Worst Mistakes In Marketing'): Sutherland explains that once a customer clicks "buy," ownership shifts from marketing to teams whose KPIs are reducing delivery costs and suppressing/shortening support calls rather than customer satisfaction, undermining the entire brand investment. ([source](https://www.youtube.com/watch?v=-g4mTQuaBrI))

### `MKTPL-046` — soc2_type1_compliance_illusion (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER rely on a vendor's SOC 2 Type 1 report as proof of operational data privacy or infosec compliance.
- **WHEN:** Evaluating a third-party identity/KYC or SaaS vendor to handle sensitive user documents before a Type II report is issued.
- **WHY:** SOC 2 Type 1 carries no operational weight because anyone can pass it using a dozen boilerplate .docx templates from the internet, whereas only a SOC 2 Type II report requires an auditor to observe actual operations over the preceding 3 to 6 months.
- **PROOF:** HN practitioner warning by e1g on Launch HN: Berbix (YC S18), contrasting template-based SOC 2 Type 1 reports against the 3-6 month operational observation required for SOC 2 Type II. ([source](https://news.ycombinator.com/item?id=21597169))

### `MKTPL-047` — kyc_api_raw_pii_retention (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER treat a third-party ID-verification API as equivalent to payment tokenization for isolating your servers from PII breach scope.
- **WHEN:** Integrating a KYC or ID-check API that returns raw ID card images, selfies, and extracted identity fields to the caller's backend.
- **WHY:** Unlike Stripe card tokenization where the merchant receives only a token and never the actual card number, an ID-check API returning raw ID photos, selfies, and user data allows the calling vendor to store permanent copies on its own servers, preserving full sensitive-data exposure.
- **PROOF:** HN architectural critique by undefined3840 on Launch HN: Berbix (YC S18), contrasting Stripe card tokens against APIs returning raw ID images, selfies, and extracted data. ([source](https://news.ycombinator.com/item?id=21597169))

### `MKTPL-049` — cnp_stolen_card_merchant_termination (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER fulfill card-not-present digital-service orders from international IPs without verifying cardholder phone-to-ZIP locality.
- **WHEN:** Selling high-fraud digital services such as online web hosting via credit card where international-IP orders carry high stolen-card risk.
- **WHY:** Stolen credit cards used from international IPs generate concentrated chargeback spikes that breach acquirer thresholds and trigger outright termination of merchant accounts; automated phone verification matching the buyer's phone area code to the card's billing ZIP code is needed to block stolen-card abuse.
- **PROOF:** Ask HN fraud postmortem by iddav reporting loss of 2 merchant accounts selling web hosting due to international-IP stolen-card chargebacks, mitigated via MaxMind ZIP-area-code phone verification. ([source](https://news.ycombinator.com/item?id=7501821))

### `MKTPL-050` — payment_filter_dissatisfaction_chargebacks (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume built-in fraud filters from payment providers like PayPal or 2CO eliminate your merchant chargeback risk.
- **WHEN:** Relying exclusively on third-party payment gateway fraud screening or MaxMind identity checks to keep account dispute rates low.
- **WHY:** Gateway fraud filters only target unauthorized or stolen-card transactions and do not prevent non-fraudulent chargebacks filed by dissatisfied customers, which still accrue against merchant chargeback ratios.
- **PROOF:** Ask HN practitioner observation by iddav noting that PayPal, 2CO, and MaxMind fraud prevention fail to prevent chargebacks from unsatisfied customers. ([source](https://news.ycombinator.com/item?id=7501821))

### `MKTPL-051` — cnp_large_order_unsigned_auth_loss (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER fulfill high-ticket card-not-present orders without obtaining the customer's signature on a credit card authorization form.
- **WHEN:** Accepting large credit card orders online where a lost chargeback dispute would cause severe financial or account-standing damage.
- **WHY:** Without a signed credit card authorization form on file, the merchant lacks decisive cardholder-intent evidence during chargeback representment and cannot reliably win disputes when cardholders contest large charges.
- **PROOF:** Ask HN fraud mitigation practice by iddav recommending signed credit card authorization forms on large orders specifically to win chargebacks if they occur. ([source](https://news.ycombinator.com/item?id=7501821))

### `MKTPL-053` — heuristic_fraud_rules_scaling_wall (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER scale fraud prevention by auto-blocking on rigid code heuristics or pairing noisy threshold rules with manual review.
- **WHEN:** Growing transaction volume past early stage while relying on hardcoded rules such as flagging more than 5 credit cards per destination.
- **WHY:** Simple codebase rules like `num_credit_cards_per_destination > 5` suffer low accuracy that insults and blocks legitimate customers if enforced automatically, while routing flagged activity to manual review creates human review bottlenecks that break down operationally as order volume grows.
- **PROOF:** Ask HN practitioner breakdown by Sift Science CEO jasontan citing the `num_credit_cards_per_destination > 5` rule accuracy trap and the breakdown of manual review operations at scale. ([source](https://news.ycombinator.com/item?id=7501821))

### `MKTPL-075` — two_sided_marketplace_promotions (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT optimize personalized coupon allocation in two-sided marketplaces purely for aggregate conversion without constraining provider-level sales-experience distribution.
- **WHEN:** When designing promotional coupon or subsidy allocation policies for a two-sided marketplace with heterogeneous providers.
- **WHY:** Unconstrained promotion optimization lets a small set of dominant providers monopolize subsidized orders, starving remaining providers of the actual profit and sales experiences that drive platform retention, thereby shrinking catalog diversity and long-term network scale.
- **PROOF:** Strategic Coupon Allocation for Increasing Providers' Sales Experiences in Two-sided Marketplaces (empirical coupon-distribution experiments showing unconstrained allocation concentrates sales in a few providers). ([source](http://arxiv.org/abs/2407.14895v1))

### `MKTPL-077` — multi_agent_search_relevance (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT deploy autonomous multi-agent e-commerce relevance pipelines with isolated per-agent state or without a dedicated search component for underestimation failures.
- **WHEN:** When automating bad-case identification, annotation, and relevance optimization across user, annotator, and optimizer agents in production e-commerce search.
- **WHY:** Without a shared Global Memory layer, agents suffer from cross-role information asymmetry that degrades bad-case diagnosis, and standard relevance optimization misses underestimation failures where relevant items are suppressed unless explicitly targeted by a Deep Search Agent.
- **PROOF:** A Case-Driven Multi-Agent Framework for E-Commerce Search Relevance (production harness requiring Global Memory and a Deep Search Agent alongside unified retrieval-and-ranking and instruction-following models). ([source](http://arxiv.org/abs/2605.05991v1))

### `MKTPL-081` — continuous_cold_start (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER treat cold-start mitigation as a one-time onboarding state restricted solely to newly registered users or newly listed items.
- **WHEN:** When operating content- or context-based recommenders in low-frequency e-commerce verticals (such as travel) where returning users switch personas or visit rarely.
- **WHY:** Even historically known users and items repeatedly re-enter a Continuous Cold Start (CoCoS) regime because sparse visit cadences, shifting preferences over time, and multi-persona sessions (such as distinct travel intents) invalidate stale historical interaction profiles.
- **PROOF:** The Continuous Cold Start Problem in e-Commerce Recommender Systems (CoCoS phenomenon documented with examples from Booking.com). ([source](http://arxiv.org/abs/1508.01177v1))

### `MKTPL-082` — query_intent_term_weighting (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assign static, context-independent term weights to words in multi-term e-commerce search queries without conditioning on neighboring terms.
- **WHEN:** When parsing multi-word product queries that mix core product-intent tokens with modifiers or suffer from vocabulary mismatch against catalog descriptions.
- **WHY:** A token's importance to product intent depends on the surrounding terms in the query, and non-contextual baselines fail both to isolate core intent terms and to bridge vocabulary gaps with product descriptions, whereas contextual intent term selection and refinement learned from reformulation logs improves ranking by 3%.
- **PROOF:** Intent term selection and refinement in e-commerce queries (3% ranking improvement over non-contextual baselines using major e-commerce retailer reformulation logs). ([source](http://arxiv.org/abs/1908.08564v1))

### `MKTPL-083` — voice_commerce_asr_rescoring (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rescore N-best ASR hypotheses in transactional e-commerce voice assistants using isolated single-utterance, domain-general language models.
- **WHEN:** When transcribing spoken slot entities and domain-specific content words across multi-turn e-commerce chatbot dialogues involving purchases.
- **WHY:** Without cross-utterance context carry-over, turn-level dialogue acts, in-domain masked-LM embeddings, and joint content-word detection, domain-general rescorers misrecognize critical transaction slots; adding these signals cuts content WER by 19.2% and lifts slot-labeling F1 by 6.4% over a non-contextual LSTM LM.
- **PROOF:** ASR Adaptation for E-commerce Chatbots using Cross-Utterance Context and Multi-Task Language Modeling (19.2% content WER reduction and 6.4% slot F1 gain vs non-contextual LSTM LM). ([source](http://arxiv.org/abs/2106.09532v1))

### `MKTPL-084` — multi_intent_search_presentation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT flatten broad, multi-intent e-commerce search queries into a single interleaved ranked list when distinct product sub-intents exist in the catalog.
- **WHEN:** When serving short or ambiguous textual queries (such as "milk") over a large omnichannel catalog spanning multiple distinct product subtypes.
- **WHY:** A single ranked list conflates mutually distinct intents (e.g., white milk, low-fat milk, almond milk, flavored milk) and buries secondary sub-intents, degrading search relevance and Add-To-Cart behavior compared to grouping results into intent-specific stacks via a product entity graph.
- **PROOF:** Grouping Search Results with Product Graphs in E-commerce Platforms (evaluated on Walmart e-commerce search for relevance and Add-To-Cart impact). ([source](http://arxiv.org/abs/2109.09349v1))

### `MKTPL-085` — multimodal_catalog_matching (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely on global whole-image embeddings (like ResNet50) or standalone logo detectors alone for e-commerce product-brand matching.
- **WHEN:** When aligning catalog textual attributes (titles, brand names) to product images in production catalog classification or brand-matching pipelines.
- **WHY:** Unlocalized global visual encoders miss fine-grained region correspondence between brand/title phrases and isolated product or logo regions; fusing general phrase-grounding (MDETR) and logo-detection teachers via Catalog Phrase Grounding adds +5% global recall (up to +11% in a single country) at 95% precision over teacher-only and ResNet50 baselines.
- **PROOF:** Catalog Phrase Grounding (CPG): Grounding of Product Textual Attributes in Product Images for e-commerce Vision-Language Applications (2.3M self-supervised pairs; +5% avg recall, +11% max country lift at 95% precision). ([source](http://arxiv.org/abs/2308.16354v1))

### `MKTPL-088` — sequence_compression (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER rely on search-based or cluster-based compression as the primary reduction method for ultra-long e-commerce user behavior sequences.
- **WHEN:** When scaling ad recommendation models to ultra-long behavior histories (up to 20K tokens) that must capture both long-term and short-term user interests.
- **WHY:** Search-based and cluster-based compression discards fine-grained interaction information from raw behavior histories, degrading ad recommendation quality relative to full-token modeling paired with token merging and distillation.
- **PROOF:** Teacher Retains Full Tokens, Student Merges Efficiently: TM20K for E-Commerce Sequence Modeling in Ad Recommendation (ByteDance e-commerce ad recommender, 20K sequence length, ADSS +1.036%) ([source](http://arxiv.org/abs/2608.07055v2))

### `MKTPL-089` — attention_architecture (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT substitute pure target-sequence attention or lightweight target attention structures for full self-attention when scaling e-commerce behavior sequences.
- **WHEN:** When designing teacher or student sequence encoders for ultra-long user behavior histories in e-commerce ad recommendation.
- **WHY:** Lightweight target-attention structures are incapable of sufficient sequential feature extraction across long-term and short-term behaviors, preventing effective sequence-length scaling.
- **PROOF:** Teacher Retains Full Tokens, Student Merges Efficiently: TM20K for E-Commerce Sequence Modeling in Ad Recommendation (TM20K retains full attention in both teacher and student for effective scaling) ([source](http://arxiv.org/abs/2608.07055v2))

### `MKTPL-092` — meta_ads_campaign_structure (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER consolidate your Meta Ads account down to a single campaign and drop new test creatives alongside proven winning ads.
- **WHEN:** Running an active Meta Ads account where you want to consolidate conversion data while continuously testing new ad creatives.
- **WHY:** Meta's delivery algorithm keeps routing budget to the one or two established winners and starves new ads of spend, so you can never validate new creatives or build a backup bank before existing winners inevitably fatigue and drop off.
- **PROOF:** Ben Heath ('Copy This Meta Ads Strategy, It'll Blow Up Your Business', managing 1,200+ Meta ad accounts) explains that single-campaign consolidation prevents testing because Meta refuses to allocate budget to new ads next to existing winners. ([source](https://www.youtube.com/watch?v=IRyR9PzSnM8))

### `MKTPL-093` — meta_ads_audience_consolidation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT separate cold audiences and warm audiences into distinct ad sets when using Meta's suggested audience or open targeting.
- **WHEN:** Structuring ad sets inside your Meta scaling or testing campaigns under modern suggested audience or open targeting defaults.
- **WHY:** Under Meta's current suggested audience behavior, Meta blends cold and warm traffic across ad sets anyway, so splitting them fragments your conversion signals and prevents Meta from optimizing delivery as effectively as one consolidated ad set per campaign.
- **PROOF:** Ben Heath ('Copy This Meta Ads Strategy, It'll Blow Up Your Business') recommends one ad set per campaign mixing cold and warm audiences because Meta's suggested audience function blends them regardless. ([source](https://www.youtube.com/watch?v=IRyR9PzSnM8))

### `MKTPL-094` — meta_ads_adset_segmentation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT fragment a Meta campaign into multiple ad sets segmented by interest targeting options instead of consolidating into one ad set.
- **WHEN:** Setting up targeting architecture for scaling or testing campaigns when your products do not require separate geographic location splits.
- **WHY:** Splitting ad sets by interests starves each ad set of concentrated conversion data that Meta needs to optimize delivery; separate ad sets should be reserved only for distinct geographic locations.
- **PROOF:** Ben Heath ('Copy This Meta Ads Strategy, It'll Blow Up Your Business') specifies using a single broad/open ad set per campaign and only adding separate ad sets when segmenting by location, never by interest targeting. ([source](https://www.youtube.com/watch?v=IRyR9PzSnM8))

### `MKTPL-096` — meta_ads_creative_production (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT try to write, shoot, and produce all your Meta video ads in-house yourself instead of hiring native content creators.
- **WHEN:** Scaling creative volume for a Meta Ads account as a business owner or media buyer without dedicated video production mastery.
- **WHY:** Forcing yourself to become a full-time video ad creator burns massive time while producing weaker scroll-stoppers and lower watch time than creators who already rose to the top of their niche by mastering short-form attention.
- **PROOF:** Ben Heath ('Copy This Meta Ads Strategy, It'll Blow Up Your Business') warns advertisers not to re-engineer their lives into becoming video ad creators and notes he has seen identical offers jump from 2x ROAS to 6x ROAS simply by switching to an influencer-created ad. ([source](https://www.youtube.com/watch?v=IRyR9PzSnM8))

### `MKTPL-105` — rental_supply_utilization_floor (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER expand rental supply inventory in a local market faster than booking demand can sustain asset owners' break-even utilization floor.
- **WHEN:** Peer-to-peer rental marketplaces (cars, equipment, spaces) where supply-side hosts carry fixed monthly loan, insurance, and depreciation payments.
- **WHY:** Oversupplying hosts dilutes bookings per vehicle below the monthly utilization threshold needed to cover fixed ownership costs, prompting mass host departures that collapse local selection.
- **PROOF:** Car-sharing unit-economics benchmarks show P2P vehicle hosts typically need a 15%-20% minimum monthly utilization rate to cover depreciation, financing, and platform fees before churning off the network. ([source](https://ideacrystal.com/en/is-it-profitable/turo-still))

### `MKTPL-106` — negative_network_effects_congestion (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER scale marketplace supply count or lower listing vetting once initial liquidity is reached without throttling spatial congestion and low-signal catalog pollution.
- **WHEN:** Dense two-sided marketplaces transitioning from cold-start scarcity into mature urban congestion or high-volume catalog saturation.
- **WHY:** Beyond optimal density, additional supply creates negative same-side competition and cross-side search pollution—cutting supplier utilization, crowding out authentic quality, and increasing buyer filtering friction.
- **PROOF:** NFX's marketplace network-effects analysis documents how Uber's spatial driver oversupply lowers per-driver earnings and worsens urban congestion while Etsy's lowered seller barriers flooded search with mass-produced dropshipped noise that degraded buyer discovery. ([source](https://www.nfx.com/post/network-effects-bible))

### `MKTPL-109` — psp_token_lock_in_cliff (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT lock recurring subscriber payment tokens inside a single payment processor or acquirer vault without multi-acquirer token portability
- **WHEN:** Scaling subscription businesses processing cross-border or high-volume recurring charges through a single PSP or tier-2 acquiring bank
- **WHY:** If an acquiring bank fails, freezes reserves, or spikes false declines on cross-border renewals, non-portable PSP tokens force a full re-collection of card credentials from passive subscribers—triggering mass involuntary churn overnight.
- **PROOF:** Solidgate involuntary churn & payments analysis: single-provider tokens cannot be migrated without forcing subscribers to re-enter card data; when one of Zeely's tier-2 banks closed, holding provider-agnostic network tokens enabled transferring recurring billing to new acquirers with near-zero subscriber loss. ([source](https://solidgate.com/blog/involuntary-churn/))

### `MKTPL-110` — marketplace_instructor_revshare_squeeze (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT cut creator revenue-share pools repeatedly in a consumption-minute subscription marketplace without triggering content bloat and top-instructor defection.
- **WHEN:** Transitioning a two-sided course marketplace from direct per-course splits toward B2B/B2C flat-rate subscription bundles.
- **WHY:** Paying creators pro-rata by watch minutes out of a shrinking pool (down to 15%) reduces effective hourly earnings for concise expert courses, incentivizing padded runtime and driving elite practitioners onto independent high-ticket cohort platforms—degrading the catalog driving enterprise renewals.
- **PROOF:** Udemy stepped down its Udemy Business and Personal Plan instructor revenue pool from 20% (Jan 2024) to 17.5% (Jan 2025) to 15% (Jan 2026) while executing ~10% layoffs in 2023 and a ~20% restructuring cut in late 2024. ([source](https://teach.udemy.com/enabling-investment-subscription-terms-update/))

### `MKTPL-112` — rbf_mca_stacking_spiral (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT fund ongoing operating burn or long-payback ad spend with daily-sweep Revenue-Based Financing or Shopify Capital
- **WHEN:** When a DTC brand uses factor-rate merchant cash advances (e.g., 10% daily/weekly GMV sweeps) outside short seasonal inventory peaks
- **WHY:** RBF carries fixed factor fees (e.g., $115k repaid on $100k) yielding 30%-60%+ effective APRs via top-line GMV sweeps. When CAC rises or growth stalls, trailing-revenue underwriting cuts new advance limits right when cash is tight, while the fixed gross-revenue sweep drains cash ahead of fixed payroll and overhead—forcing brands to stack multiple RBF lines in a liquidity pyramid until default.
- **PROOF:** DTC credit-crunch postmortems show Wayflyer and Clearco cohort-based RBF models suffered portfolio defaults when payback periods blew out from 60-90 days to 12+ months post-iOS 14.5, and brands stacking 10% daily/weekly GMV sweep advances at 30%-60% effective APRs starved fixed payroll and overhead. ([source](https://www.letstalkshop.com/blog/dtc-customer-acquisition-cost-benchmarks))

### `MKTPL-119` — brand_registry_buybox_warfare (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT list genuine branded SKUs on Amazon without direct brand-owner authorization letters or Brand Registry gating
- **WHEN:** When selling third-party branded goods on shared Amazon ASINs or launching a private-label brand without Brand Registry
- **WHY:** Rights holders weaponize Amazon Brand Registry to file counterfeit or IP takedowns against unauthorized resellers even when inventory is 100% authentic, instantly suppressing the Buy Box and freezing funds. Conversely, unprotected private-label brands lose Buy Box share to unauthorized resellers and liquidators undercutting price.
- **PROOF:** Amazon Seller Central enforcement analyses show genuine wholesale/retail-sourced goods are routinely deactivated via Brand Registry counterfeit complaints when sellers lack direct brand-owner chain-of-custody letters, instantly stripping the Buy Box to competitors. ([source](https://www.blfmiami.com/ecommerce-amazon-ebay-litigation/))

### `MKTPL-123` — low_aov_parcel_floor_squeeze (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER lock a physical subscription box into a sub-$15 fixed price point with heavy liquids or brand-donated samples
- **WHEN:** Pricing curated discovery boxes under $15/month with fixed residential parcel delivery and third-party supplier samples
- **WHY:** Residential parcel postage and pick-pack labor carry hard dollar floors regardless of low basket value, so carrier rate hikes erase contribution margin while brand suppliers disintermediate the box once DTC ad channels mature.
- **PROOF:** Birchbox peaked near a $485M valuation on a $10/month sample box before parcel/fulfillment inflation on heavy liquids and brands going DTC crushed contribution margins; it sold to FemTec for $45M (2021), halted shipments owing ~$2M to ex-CEO Katia Beauchamp, and was sold via creditors to Retention Brands in 2023. ([source](https://beautymatter.com/articles/birchbox-acquired-by-femtec-health-in-45-million-deal))

### `MKTPL-126` — merchant_unilateral_rate_cuts (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER underwrite multi-year SEO content capex against an affiliate program whose TOS allows unilateral, immediate commission-rate slashes without notice
- **WHEN:** When investing upfront capital in product testing and long-form SEO content tied to a dominant marketplace's affiliate program
- **WHY:** Once organic buyer intent routes through the aggregator, the monopoly merchant captures the demand surplus during demand surges or margin squeezes by cutting payout tiers 50-65% overnight, destroying content ROI retroactively
- **PROOF:** In April 2020 during surging pandemic e-commerce demand, Amazon Associates unilaterally slashed affiliate commissions from 8% down to 3% on furniture/home improvement/pets, 6% to 3% on beauty/industrial, and down to 1% on grocery ([source](https://martech.org/big-amazon-affiliate-commission-rate-cuts-among-latest-program-changes/))

### `MKTPL-138` — chargeback_delivery_proof_mismatch (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume FTC-compliant shipping-delay notices or stagnant consolidator tracking protect against Visa Reason Code 13.1 chargebacks
- **WHEN:** Multi-handoff cross-border parcels sit weeks between origin consolidators and last-mile carriers with stagnant tracking updates
- **WHY:** Card issuers do not adjudicate FTC delay-consent compliance—they require proof of doorstep delivery. Long tracking blackouts prompt customers to file Visa Reason Code 13.1 ("Merchandise Not Received") disputes before reaching support, and merchants lose those chargebacks automatically without timely final-mile delivery proof.
- **PROOF:** Visa Reason Code 13.1 (Merchandise/Services Not Received) adjudication requiring proof of timely doorstep delivery, overriding FTC 16 CFR Part 435 delay-extension compliance. ([source](https://www.mannypay.io/beyond-the-swipe/industries/dropshipping/dropshipping-chargebacks-winning-disputes-on-supplier-shipped-orders/))

### `MKTPL-139` — split_shipment_chargeback_spiral (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER capture full upfront payment on multi-SKU dropshipped carts that split across separate overseas warehouses
- **WHEN:** Fulfilling multi-item customer orders from disparate foreign suppliers with asynchronous transit times
- **WHY:** Charging the full cart upfront and shipping SKUs in separate international boxes causes buyers receiving only a partial delivery to file "Item Not Received" chargebacks against the entire transaction value while the remaining parcels are still in unrecoverable overseas transit.
- **PROOF:** Split-shipment partial fulfillment pattern generating full-order "Item Not Received" chargebacks when staggered overseas parcels arrive separately. ([source](https://www.chargeblast.com/blog/split-shipment-chargebacks-partial-fulfillment-disputes))

### `MKTPL-140` — visa_vamp_rolling_reserves (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT scale cross-border ad spend without liquidity sized for an abrupt 10%–50% acquirer rolling reserve over 90–180 days
- **WHEN:** Shipping delays and unrefunded cancellations push merchant dispute ratios toward Visa VAMP or Mastercard monitoring thresholds
- **WHY:** Breaching card-network dispute thresholds causes acquiring banks to lock 10% to 50% of daily card settlements in 90–180 day rolling reserves or terminate processing outright. Because ad platforms and overseas factories still require upfront payment, a multi-month settlement holdback starves working capital and bankrupts unit-profitable stores.
- **PROOF:** Visa VAMP (Visa Acquirer Monitoring Program) and Mastercard Excessive Chargeback Program enforcement triggering 10%–50% daily settlement holdbacks for 90–180 days or account termination. ([source](https://www.mannypay.io/beyond-the-swipe/industries/dropshipping/dropshipping-chargebacks-winning-disputes-on-supplier-shipped-orders/))

### `MKTPL-086` — emerging_market_cold_start_llm (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER fine-tune cold-start multilingual LLM relevance matchers directly on raw emerging-market labels in a single pass without self-distillation filtering.
- **WHEN:** When deploying relevance matching into a new emerging e-commerce market where labeled training data is scarce and contains annotation errors.
- **WHY:** Single-pass fine-tuning memorizes and amplifies label noise into live search defects; CSRM-LLM mitigates training label errors via multi-round self-distillation, contributing to a 45.8% reduction in defect ratio and +0.866% session purchase rate in Coupang production deployment.
- **PROOF:** CSRM-LLM: Embracing Multilingual LLMs for Cold-Start Relevance Matching in Emerging E-commerce Markets (Coupang deployment achieving 45.8% defect-ratio reduction and 0.866% session purchase rate uplift). ([source](http://arxiv.org/abs/2509.01566v2))

### `MKTPL-087` — emerging_market_cold_start_llm (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT deploy multilingual LLMs zero-shot for emerging-market e-commerce search relevance without machine-translation activation and retrieval-based query augmentation.
- **WHEN:** When expanding e-commerce relevance models into new linguistic markets that lack sufficient local user-behavior logs and domain annotations.
- **WHY:** Without explicit machine-translation tasks to unlock cross-lingual transfer and retrieval-based augmentation to supply local e-commerce domain knowledge, multilingual LLMs underperform on query-item relevance understanding in cold-start emerging markets.
- **PROOF:** CSRM-LLM: Embracing Multilingual LLMs for Cold-Start Relevance Matching in Emerging E-commerce Markets (Coupang emerging-market production deployment). ([source](http://arxiv.org/abs/2509.01566v2))

### `MKTPL-091` — knowledge_distillation (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT deploy a token-merged compressed student sequence model without first distilling knowledge from a heavily trained full-token teacher model.
- **WHEN:** When compressing ultra-long e-commerce behavior sequences in a full-attention student transformer for production ad recommendation.
- **WHY:** Student-side token merging compresses sequence length to maintain acceptable baseline performance and serving efficiency, but leaves an accuracy gap that requires a two-stage knowledge distillation pass from a one-time full-token teacher to recover and boost business metrics.
- **PROOF:** Teacher Retains Full Tokens, Student Merges Efficiently: TM20K for E-Commerce Sequence Modeling in Ad Recommendation (two-stage distillation from a one-time full-token teacher boosts student performance to ADSS +1.036%) ([source](http://arxiv.org/abs/2608.07055v2))

### `MKTPL-099` — meta_ads_creator_outreach (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT give up on creator-led Meta ads after getting ignored on cold emails instead of recruiting through Meta Creator Marketplace.
- **WHEN:** Attempting initial outreach to find and brief creators for paid Meta video ad production without an existing influencer roster.
- **WHY:** Sending ad-hoc cold emails to influencers frequently yields zero responses and causes advertisers to abandon creator ads prematurely, whereas Meta's free Creator Marketplace directly matches you with opted-in creators via structured deliverable campaigns.
- **PROOF:** Ben Heath ('Copy This Meta Ads Strategy, It'll Blow Up Your Business') notes that advertisers routinely quit after unreturned cold emails and demonstrates using Meta's free Creator Marketplace interface to launch creator deliverable campaigns. ([source](https://www.youtube.com/watch?v=IRyR9PzSnM8))

### `MKTPL-101` — meta_ads_creative_testing_hooks (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT commission a creator video ad deliverable with only a single opening hook instead of ordering multiple distinct hooks (such as 10 hooks).
- **WHEN:** Specifying deliverables for an influencer or creator producing video ad assets for your Meta creative testing campaign.
- **WHY:** Ordering only one hook ties your entire creator budget to a single first-three-seconds bet; requiring 10 hooks lets you remix and test multiple scroll-stoppers against the same body video, stretching your budget and dramatically raising hit rate.
- **PROOF:** Ben Heath ('Copy This Meta Ads Strategy, It'll Blow Up Your Business') calls asking creators to hooks the highest-leverage tactic almost nobody uses to stretch creator budgets and multiply winning ad odds. ([source](https://www.youtube.com/watch?v=IRyR9PzSnM8))

### `MKTPL-108` — skip_cycle_recovery_collapse (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT skip a failed recurring order and defer collection until the next scheduled billing cycle instead of running in-cycle retries
- **WHEN:** Consumable or physical-goods D2C subscriptions where operators skip a failed shipment and wait for the following billing date
- **WHY:** Deferring collection to the next cycle breaks habit continuity and lets temporary insufficient-funds or card-reissue windows expire uncollected, cutting recovery rates by two-thirds compared with persistent in-cycle retry schedules.
- **PROOF:** YOCTO 2026 benchmark: typical recurring stores recover 42% of failed payments (55%–73% at top stores) via in-cycle retries, but skipping the failed order and retrying at the next renewal drops recovery to 14% (24%–61% at top stores), while retries after attempt 8 still win back 4%–8%. ([source](https://yocto.agency/involuntary-churn-benchmarks/))

### `MKTPL-114` — fba_28day_inventory_corridor (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT run just-in-time Amazon FBA replenishment below 28 days of available supply or ignore check-in lag in reorder points
- **WHEN:** When fulfilling standard-size or bulky SKUs via Amazon FBA subject to Inbound Placement and Low-Inventory-Level fees
- **WHY:** Amazon penalizes both ends of fulfillment: shipping to a single hub incurs per-unit Inbound Placement Fees, while dropping below 28 days of historical supply triggers a standalone $0.32-$1.11+/unit Low-Inventory-Level Fee on every shipped unit. Because ocean transit and fulfillment-center dock queues do not count as available stock, lean JIT replenishment bleeds per-unit penalties on every sale during dock delays.
- **PROOF:** Amazon FBA fee rules enforce a 28-day historical days-of-supply threshold triggering ~$0.32 to $1.11+ per-unit Low-Inventory-Level penalties alongside Inbound Placement Service Fees on minimal shipment splits, while excluding in-transit and dock-queued units from available inventory. ([source](https://www.prepvia.com/blogs/amazon-low-inventory-level-fee-explained))

### `MKTPL-116` — fba_commingled_counterfeit_trap (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT ship manufacturer-barcode (commingled) FBA inventory or skip monthly FBA Inventory Ledger audits
- **WHEN:** When selling multi-reseller UPCs on Amazon FBA or reconciling inbound FBA shipments
- **WHY:** Commingling pools identical UPC units across unrelated sellers in shared warehouse bins; if a bad actor injects counterfeit or expired units, Amazon ships their unit to your buyer and hits your account with Authenticity Complaints and suspension. Separately, inbound receiving glitches can inject invisible phantom units onto your ledger that stay hidden from normal dashboards while quietly accruing monthly and aged storage fees.
- **PROOF:** Amazon terminated its commingled stickerless inventory program in favor of FNSKU tracking after authentic sellers suffered Authenticity suspensions from pooled counterfeits, and Seller Forums document receiving glitches creating invisible phantom units that accrued ongoing monthly and aged storage fees. ([source](https://sellercentral.amazon.com/seller-forums/discussions/t/841fb404-3018-4e0f-a009-6b32ec5a67c3))

### `MKTPL-118` — amazon_related_account_blacklist (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER open a second or replacement Amazon seller account while an existing account is under Section 3 suspension or review
- **WHEN:** When an Amazon seller account faces a Section 3 deactivation, IP hold, or verification lock
- **WHY:** Amazon's automated entity-graph links banking, tax IDs, addresses, and device/IP fingerprints across storefronts. Creating a replacement account to bypass a frozen Buy Box or withheld balance triggers immediate related-account enforcement, turning a recoverable supply-chain dispute into permanent platform blacklisting.
- **PROOF:** Amazon BSA compliance postmortems and e-commerce counsel playbooks confirm opening a related account during an active Section 3 dispute violates multiple-accounts policy and triggers permanent blacklisting across both entities. ([source](https://stockmanporopat.com/amazon-seller-attorney/funds))

### `MKTPL-007` — b2b_distribution_pricing (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER invoice a wholesale distributor above the supplier-set end-user price without an automated price-protection credit or rebate mechanism.
- **WHEN:** Multi-tier distribution supply chains where the supplier sets an end-user price lower than the price billed to the distributor.
- **WHY:** Selling to the distributor above the contracted end-user price creates an immediate per-unit loss on resale, prompting the distributor to submit a chargeback against the supplier to recover the difference.
- **PROOF:** B2B distribution-industry chargeback mechanism where distributors file chargebacks against suppliers to recover margin lost on end-user price gaps. ([source](https://en.wikipedia.org/wiki/Chargeback))

### `MKTPL-008` — chargeback_fraud (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER fulfill goods or services on credit card payments without delivery verification and payment-method liability controls against cardholder-initiated reversals.
- **WHEN:** Online and card-present sales where the legitimate cardholder uses their own credit card, receives the purchased goods or services, and files a post-delivery chargeback.
- **WHY:** Once the issuing bank approves the cardholder's chargeback, the underlying financial transaction is canceled and refunded, leaving the merchant financially accountable depending on the payment method used.
- **PROOF:** Friendly fraud (chargeback fraud) where genuine cardholders obtain goods/services and subsequently extract an issuer-approved refund via chargeback. ([source](https://en.wikipedia.org/wiki/Friendly_fraud))

### `MKTPL-014` — dropship_fulfillment (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT run a pure drop-shipping model for high-velocity core SKUs or strict SLA guarantees when relying on external manufacturers, wholesalers, or fulfillment houses.
- **WHEN:** Online retail operations deciding which SKUs to warehouse in-house versus forward directly to manufacturers, wholesalers, or fulfillment houses.
- **WHY:** Keeping zero inventory strips the seller of control over product quality, storage, inventory accuracy, and shipping, compressing profit margins and elevating shipping delays and supply chain failures on core volume.
- **PROOF:** Drop-shipping operational trade-off exemplified by early Amazon holding ~2,000 popular books in stock while drop-shipping the >1M long-tail catalog. ([source](https://en.wikipedia.org/wiki/Drop_shipping))

### `MKTPL-015` — dropship_fulfillment (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER allow drop-ship publishers or wholesalers to ship forwarded orders with inconsistent third-party branding when operating a unified retail storefront.
- **WHEN:** E-commerce storefronts scaling long-tail catalog breadth via forwarded drop-ship orders to external publishers or wholesalers.
- **WHY:** Because the seller delegates physical handling and shipping to external parties, failing to enforce storefront packaging standards exposes fulfillment fragmentation and weakens customer trust in the seller's brand.
- **PROOF:** Early Amazon hybrid book-fulfillment constraint: forwarding long-tail orders to publishers and wholesalers while mandating Amazon-branded packaging. ([source](https://en.wikipedia.org/wiki/Drop_shipping))

### `MKTPL-017` — flash_sale_unit_economics (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER build a standalone e-commerce business or small-business acquisition model exclusively around 24-to-36-hour single-product flash-sale ("deal-of-the-day") sites.
- **WHEN:** Standalone e-commerce operators or small businesses relying on 24–36 hour single-SKU daily-deal blasts via email and social networks as a primary business model.
- **WHY:** One-day flash-deal economics proved financially unviable for small businesses and lacked standalone longevity, causing most deal-of-the-day operators to shut down or be absorbed by larger companies by 2026.
- **PROOF:** 2011–2026 deal-of-the-day sector trajectory showing small-business unviability concerns followed by mass buyouts or business closures of most standalone daily-deal sites by 2026. ([source](https://en.wikipedia.org/wiki/Deal-of-the-day))

### `MKTPL-019` — market_arbitrage_and_liquidity (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER treat statistical arbitrage, merger arbitrage, or relative-value convergence trades on merely similar assets as risk-free academic arbitrage.
- **WHEN:** Trades exploiting price spreads between similar (non-identical) assets or across non-instantaneous settlement windows.
- **WHY:** Unlike true academic arbitrage on identical assets, convergence trades remain exposed to adverse price fluctuations, currency devaluation, and derivative devaluation that can produce net losses.
- **PROOF:** Failure modes of statistical arbitrage and merger arbitrage relative-value trades versus pure academic arbitrage (zero negative cash flow across all states on identical cash flows). ([source](https://en.wikipedia.org/wiki/Arbitrage))

### `MKTPL-021` — marketplace_authentication (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT rely solely on checking for spelling or obvious material defects to screen out counterfeit consumer goods.
- **WHEN:** Marketplace anti-counterfeit moderation or buyer inspection of discounted branded handbags, watches, shoes, jerseys, or consumer goods.
- **WHY:** Counterfeit networks distribute goods both with and without noticeable spelling or material errors, allowing visually passable fakes to evade naive surface inspection.
- **PROOF:** Global counterfeit market analysis (OECD 2019 / 2030 projections) showing branded fashion, watches, shoes, and unlicensed sports jerseys circulating both with and without noticeable spelling or material errors. ([source](https://en.wikipedia.org/wiki/Counterfeit_consumer_good))

### `MKTPL-023` — marketplace_reputation_systems (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER allow unverified non-owners to submit user ratings on digital media or software review aggregators.
- **WHEN:** Online review aggregators hosting video games, films, TV series, or apps exposed to external cultural, political, or franchise controversies.
- **WHY:** Online message boards organize mass-movement vote brigading over short windows to flood products with negative reviews unrelated to product quality, destroying established aggregate scores.
- **PROOF:** Review bombing campaigns across Steam, Metacritic, IMDb, Rotten Tomatoes, and app stores, prompting Steam to restrict game reviews strictly to legitimate owners and other aggregators to restrict reviews to official publications. ([source](https://en.wikipedia.org/wiki/Review_bomb))

### `MKTPL-026` — online_auctions (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER run a fixed hard-close timed online auction without anti-sniping protections when true competitive bidding is required.
- **WHEN:** Timed online auctions with a deterministic end-second deadline and visible or hidden current highest bids.
- **WHY:** Snipers withhold bids exceeding the current high bid until the final seconds before close, leaving competing bidders zero time to react and outbid before the clock expires.
- **PROOF:** Auction sniping (bid sniping) via manual last-second entry, local sniping software, or online sniping services in timed auctions. ([source](https://en.wikipedia.org/wiki/Auction_sniping))

### `MKTPL-028` — payment_disputes (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER treat initial credit card capture or settlement as irreversible revenue before card-issuer dispute windows close.
- **WHEN:** Consumer transactions settled via credit card or line of credit subject to card-issuing bank dispute resolution.
- **WHY:** Upon a consumer dispute, the card-issuing bank can unilaterally order a chargeback that forcibly reverses the money transfer from the merchant back to the consumer's bank account, credit line, or card.
- **PROOF:** Card-issuer credit card chargeback mechanism reversing funds from merchant back to consumer account, line of credit, or credit card. ([source](https://en.wikipedia.org/wiki/Chargeback))

### `MKTPL-030` — platform_economics (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT manage an indirect (cross-group) two-sided platform using single-sided direct network growth playbooks.
- **WHEN:** Platforms with at least two interdependent customer groups where one group's utility scales only as complementary group(s) grow.
- **WHY:** Unlike direct networks where same-side users add complementary value to peers, an indirect network yields stagnant utility if one side scales without matching growth in the interdependent complementary group.
- **PROOF:** Direct network effects (Twitter, Facebook, Airbnb, Uber, LinkedIn, telephone, MSN/AIM/QQ, Wikipedia) versus indirect cross-group network effects (hardware plus compatible software). ([source](https://en.wikipedia.org/wiki/Network_effect))

### `MKTPL-031` — platform_economics (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER project self-sustaining bandwagon growth or scale back acquisition before the network crosses critical mass.
- **WHEN:** Early-stage network products operating below the critical-mass adoption threshold where positive feedback has not yet stabilized.
- **WHY:** Until user count reaches critical mass, both the total value delivered to existing users and the marginal motivation for non-users remain too weak to trigger the self-reinforcing bandwagon effect.
- **PROOF:** Network effect positive-feedback dynamics decomposing adoption into total effect (existing user value) and marginal effect (non-user motivation) gated by critical mass. ([source](https://en.wikipedia.org/wiki/Network_effect))

### `MKTPL-034` — retail_reverse_logistics (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER issue cash refunds on unreceipted returns or leave blank receipt tape and discarded receipts accessible at retail return counters.
- **WHEN:** Brick-and-mortar retail return desks processing cash refunds alongside open merchandise shelves or unguarded POS receipt supplies.
- **WHY:** Offenders return stolen merchandise for cash or steal receipt tape to fabricate returns, draining 9–15% of return volume and forcing retailers to raise prices on legitimate shoppers.
- **PROOF:** US retail return fraud losses estimated at $103 billion (~15% of projected 2024 returns) by Deloitte/Appriss Retail and 9% fraudulent return share in the 2025 NRF/Happy Returns report, mitigated via "no receipt, no return" policies. ([source](https://en.wikipedia.org/wiki/Return_fraud))

### `MKTPL-035` — retail_reverse_logistics (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER validate a physical retail return solely by matching a presented receipt to an identical SKU without return time-window restrictions or item-provenance checks.
- **WHEN:** In-store return counters where identical merchandise remains accessible on public sales-floor shelves and time restrictions are absent.
- **WHY:** An offender uses another shopper's discarded or stolen receipt to pick an unpaid matching item directly off the store shelf and return it at the desk for an instant fraudulent refund.
- **PROOF:** Shelf-pick third-party receipt return fraud documented in retail loss-prevention reports (Deloitte/Appriss Retail 2024; NRF/Happy Returns 2025), countered by strict receipt-matching and return-time limits. ([source](https://en.wikipedia.org/wiki/Return_fraud))

### `MKTPL-037` — two_sided_platform_economics (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER charge symmetric access fees to the subsidy-side user group during a two-sided platform launch or standards battle.
- **WHEN:** Early-stage two-sided platforms facing a chicken-and-egg cold-start problem where one side's participation drives the other side's willingness to join.
- **WHY:** Because benefits to each group require cross-side economies of scale (e.g., cardholders need merchants and merchants need cardholders), failing to subsidize one group with free or freemium access prevents either side from reaching critical mass.
- **PROOF:** Rochet-Tirole and Parker-Van Alstyne two-sided market asymmetry underlying free/freemium pricing in payment cards (American Express), marketplaces (eBay, Taobao), OS/consoles (Sony), and recruitment/dating platforms (Monster.com, Match.com). ([source](https://en.wikipedia.org/wiki/Two-sided_market))

### `MKTPL-038` — two_sided_platform_economics (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT rely on standalone product superiority to win a two-sided standards battle when cross-side installed-base scale lags.
- **WHEN:** Platform standards competitions where end-users and complementors/merchants generate mutual network benefits.
- **WHY:** Users gravitate to the standard supported by more complementors/merchants and vice versa, locking in a self-reinforcing liquidity loop that defeats rival standards lacking two-sided scale.
- **PROOF:** VHS vs. Beta standards battle and Rochet-Tirole / Parker-Van Alstyne two-sided network externality dynamics across consoles, operating systems, and payment networks. ([source](https://en.wikipedia.org/wiki/Two-sided_market))

### `MKTPL-027` — online_auctions (`SCAR-S2` · `CRAFT` · `ENCYC`)
- **DON'T:** DO NOT bid incrementally early in a fixed-close timed online auction expecting early lead status to hold or provide a counter-bid window.
- **WHEN:** Bidding in a timed online auction against participants using sniping software or online sniping services.
- **WHY:** Because snipers execute their higher bid only seconds before auction expiration, early bidders are locked out by the closing clock with no remaining time to place a counter-bid.
- **PROOF:** Timed online auction bid sniping exploit where automated snipers overtake early bids seconds before closing. ([source](https://en.wikipedia.org/wiki/Auction_sniping))

## Tier B — Behavioral, Cognitive & Social Mechanics (5)

### `MKTPL-098` — meta_ads_creator_negotiation (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT pitch creators for paid ad production solely on flat cash fees without highlighting the paid media exposure their video will receive.
- **WHEN:** Negotiating deliverables and pricing with influencers or creators to record video ads that you will run behind paid Meta ad spend.
- **WHY:** Omitting the reach commitment throws away major negotiation leverage, making creators less eager to accept lower production rates or prioritize your shoot compared to deals that explicitly grow their own audience exposure.
- **PROOF:** Ben Heath ('Copy This Meta Ads Strategy, It'll Blow Up Your Business', speaking as both advertiser and sponsored creator) advises using planned paid reach—such as advertising to 1M people over 3 months—as a major selling point to secure better creator terms. ([source](https://www.youtube.com/watch?v=IRyR9PzSnM8))

### `MKTPL-100` — meta_ads_creator_briefing (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER hand hired creators a rigid, word-for-word script that strictly dictates every line and delivery choice in their video ad.
- **WHEN:** Writing creative briefs and guidelines for influencers or creators commissioned through Creator Marketplace or direct outreach.
- **WHY:** Over-restricting what a creator can say strips out their natural cadence and audience-tested instincts, consistently producing stiffer, worse-performing ads than briefs that combine essential guardrails with delivery flexibility.
- **PROOF:** Ben Heath ('Copy This Meta Ads Strategy, It'll Blow Up Your Business', drawing on his dual perspective as advertiser and creator) observes that strictly scripted ad integrations consistently underperform ads where creators have flexibility to sound natural. ([source](https://www.youtube.com/watch?v=IRyR9PzSnM8))

### `MKTPL-039` — dynamic_pricing (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER unleash unconstrained algorithmic surge pricing during peak demand spikes without buffering against consumer price-gouging perception.
- **WHEN:** Algorithmic pricing engines adjusting prices dynamically upward in response to acute demand surges, competitor moves, and external shocks.
- **WHY:** Even when surge pricing efficiently allocates scarce capacity, consumers frequently interpret steep peak-demand price hikes as unfair price gouging, igniting public controversy and reputational damage.
- **PROOF:** Public price-gouging controversy triggered by algorithmic surge/demand pricing in transport, hospitality, electricity, and retail. ([source](https://en.wikipedia.org/wiki/Dynamic_pricing))

### `MKTPL-041` — marketplace_reputation_systems (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER interpret a short-window surge of extreme negative ratings on an aggregator (Steam, Metacritic, IMDb, Rotten Tomatoes) as a direct measure of intrinsic product quality.
- **WHEN:** Rapid, short-period downward rating spikes occurring on media or software aggregators during creator or distributor controversies.
- **WHY:** Coordinated protests and trolling inject scores driven by external grievances rather than product attributes, invalidating raw average ratings as a quality signal.
- **PROOF:** Temporal review-bombing bursts organized via online message boards targeting Steam, Metacritic, IMDb, Rotten Tomatoes, and app stores over developer or owner actions external to the work. ([source](https://en.wikipedia.org/wiki/Review_bomb))

### `MKTPL-045` — subscription_economics (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER equate continued recurring digital-subscription billing with active customer valuation or satisfaction.
- **WHEN:** Recurring-interval digital subscription models relying on automatic periodic billing without explicit re-affirmation.
- **WHY:** Consumer inertia causes customers to continue paying for services they no longer value simply because they do not realize they are still subscribed, masking latent churn and zero-utility accounts.
- **PROOF:** Subscription-inertia phenomenon in recurring digital products where subscribers inadvertently continue paying for unvalued services they do not realize are still active. ([source](https://en.wikipedia.org/wiki/Subscription_business_model))
