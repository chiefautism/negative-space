# Marketing, Branding & Growth (`128` walls · `0` code-provable [0.0%] · `128` informal-only · `15` Diamond S3)

> Rebrand collapses, ad fraud, brand dilution, Osborne/Streisand & attribution  
> Pillar: [Business, Finance, Sales & Law](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (38)

### `MKT-176` — medspa_glp1_compounding_chargebacks (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER market compounded semaglutide/GLP-1 peptides as "generic," "identical," or "FDA-approved" equivalents to Ozempic/Wegovy, or add B12 to dodge compounding bans.
- **WHEN:** Selling cash-pay GLP-1 weight-loss memberships at MedSpas using compounded semaglutide billed via standard credit-card merchant processors.
- **WHY:** FDA warning letters and state AG deceptive-trade suits over false equivalence claims trigger waves of patient "goods not as described / unapproved drug" credit card chargebacks, pushing chargeback ratios past processor thresholds and freezing or terminating merchant payouts.
- **PROOF:** The FDA issued sweeps of warning letters penalizing MedSpas and telehealth clinics marketing compounded GLP-1 drugs as "generic," "identical," or "FDA-approved" equivalents to brand-name Ozempic or Wegovy. ([source](https://www.fda.gov/news-events/press-announcements/fda-warns-30-telehealth-companies-against-illegal-marketing-compounded-glp-1s))

### `MKT-187` — experimental_validity_trap (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER generalize blind single-sip preference tests into full-product replacement decisions without testing full-serving fatigue and brand-attachment loss.
- **WHEN:** When market research uses isolated, decontextualized sensory A/B tests to justify reformulating an iconic consumer product.
- **WHY:** Single-sip blind tests structurally favor sweeter, high-impact stimuli that cause palate fatigue over a full 12-oz serving, and blind protocols completely conceal the emotional identity and loyalty backlash triggered when the original is removed.
- **PROOF:** Coca-Cola ran ~200,000 blind taste tests showing consumers preferred sweeter Merchandise 7X over original Coke and Pepsi, yet launching New Coke on April 23, 1985 and pulling original Coke ignited 8,000+ daily hotline complaints (up from 400) and hoarding, forcing Coca-Cola Classic's return 79 days later on July 11, 1985. ([source](https://www.coca-colacompany.com/about-us/history/new-coke-the-most-memorable-marketing-blunder-ever))

### `MKT-193` — causal_attribution (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT evaluate paid-search ROI using observational regressions or post-click attribution windows on active shoppers
- **WHEN:** When non-experimental OLS or platform ROAS dashboards report triple- to quadruple-digit returns on broad search campaigns
- **WHY:** Consumer purchase intent simultaneously drives both ad-click propensity and underlying buying probability; this endogeneity bias inflates observational ROI by orders of magnitude and flips a negative-return channel into appearing wildly profitable.
- **PROOF:** Blake, Nosko & Tadelis (2015, Econometrica) computed eBay non-brand SEM ROI at >4,100% via raw OLS and >1,400% with time/DMA controls, whereas a randomized holdout across 30% of US DMAs revealed true causal ROI of -63% (95% CI [-124%, -3%]). ([source](https://faculty.haas.berkeley.edu/stadelis/BNT_ECMA_rev.pdf))

### `MKT-194` — incrementality_metrics (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat statistically verified incremental ad clicks as proof of incremental revenue or conversions
- **WHEN:** When search lift tests prove that pausing ads eliminates a large share of paid clicks and platform click-lift studies look positive
- **WHY:** Paid ads capture clicks that vanish when ads are turned off, yet informed shoppers smoothly substitute into direct URL navigation, bookmarks, or organic links without clicking an ad, leaving total traffic and purchases unchanged despite massive incremental click counts.
- **PROOF:** Blake, Nosko & Tadelis (2015, Econometrica) showed halting eBay non-brand SEM cut paid ad clicks by 41% (confirming high click incrementality like Google's 89% benchmark), yet total clicks fell only 2% and total sales showed zero net lift. ([source](https://faculty.haas.berkeley.edu/stadelis/BNT_ECMA_rev.pdf))

### `MKT-195` — ad_fraud_incentives (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER trust an ad network solely because its reported Cost-Per-Acquisition beats your historical baseline by multiples
- **WHEN:** When a programmatic mobile or display vendor suddenly delivers installs or signups far below organic or established paid CAC
- **WHY:** Click-flooding and app-store spying hijack last-touch attribution on users already installing organically, producing artificially cheap CPAs that outperform genuine incremental acquisition and incentivize internal marketing teams and agencies not to audit the anomaly.
- **PROOF:** In March 2017, Uber marketing head Kevin Frisch shut off $100M-$120M of a $150M mobile ad budget (after noticing networks reporting ~$5 apparent CPAs vs ~$40 real installs) and observed zero drop in total rider installs as paid signups flipped one-for-one to organic. ([source](https://indi.ca/how-uber-discovered-that-80-of-its-ads-were-useless/))

### `MKT-197` — programmatic_media (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume cutting programmatic display spend or blacklisting 99% of publisher domains will shrink your human audience reach
- **WHEN:** When programmatic display campaigns span hundreds of thousands of long-tail websites with high impression volume and suspiciously cheap clicks
- **WHY:** Long-tail programmatic supply is heavily saturated by click farms and bot-driven impression loops that absorb budget without reaching humans; pruning fraudulent domains concentrates spend onto real human inventory and expands actual unique reach.
- **PROOF:** Programmatic fraud audits cited by Dr. Augustine Fou (The Hustle, 2024) documented Procter & Gamble cutting $200M in digital ad spend while increasing actual reach, Chase dropping 99% of its display network (395,000 websites) with zero business change, and Uber finding networks reporting more daily clicks than active users. ([source](https://thehustle.co/01072021-uber-ad-spend))

### `MKT-198` — experimental_design (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER use Public Service Announcements (PSAs) as the control arm to measure lift on machine-learning-optimized ad campaigns
- **WHEN:** When running randomized holdout experiments on CPC/CPA or conversion-optimized display and retargeting platforms
- **WHY:** ML delivery engines optimize creatives independently: the platform steers the treatment ad toward commercial buyers and the PSA toward charity-clickers, destroying treatment-control symmetry and severely biasing baseline conversion rates.
- **PROOF:** Johnson, Lewis & Nubbemeyer (2016 NBER / 2017 JMR) proved action-optimized platforms—representing two-thirds of online display spend (IAB 2014)—invalidate PSA controls via endogenous creative delivery, whereas Predicted Ghost Ads balanced 566,377 users (p=0.49 across 539 sites) and measured +17.2% visits and +10.8% sales. ([source](https://conference.nber.org/confer/2016/EoDs16/Johnson_Lewis_Nubbemeyer.pdf))

### `MKT-201` — promotional_economics (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume short-term display ad lift merely steals future baseline sales via intertemporal substitution without measuring post-campaign carryover
- **WHEN:** When finance teams discount in-campaign display ad lift assuming conversions were merely pulled forward from subsequent weeks
- **WHY:** Unlike temporary price discounts that trigger pantry-loading troughs afterward, informative display ads expand awareness and intent persistence, generating positive post-exposure carryover weeks after ad delivery stops so truncating measurement at campaign end undercounts ROI.
- **PROOF:** Johnson, Lewis & Nubbemeyer's meta-study of 432 Predicted Ghost Ad experiments (Google Display Network, avg 4M users/test) found that four weeks after campaigns ended, advertisers realized an additional +6% lift in visitors and +16% lift in visits relative to in-campaign lift. ([source](https://www.remerge.io/blog-post/a-compilation-of-incrementality-resources-scientific-papers))

### `MKT-202` — pricing_psychology (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER abolish coupons and high-low markdowns overnight in favor of transparent Everyday Low Pricing for deal-conditioned shoppers
- **WHEN:** When a legacy promotional retailer derives most of its revenue from coupons and markdowns and attempts to simplify into honest flat pricing
- **WHY:** Deal-conditioned buyers evaluate products on relative rather than absolute figures; stripping the high reference price removes the quality and "good deal" signal, making the exact same net out-of-pocket price feel unappealing and collapsing store traffic.
- **PROOF:** Under CEO Ron Johnson's 2012 "Fair and Square" pricing rollout eliminating coupons and frequent sales, JCPenney posted a Q1 2012 net loss of $163M (vs. $64M profit a year prior) as total sales fell 20% and comparable-store sales plunged 18.9% (Knowledge at Wharton, May 2012). ([source](https://knowledge.wharton.upenn.edu/article/j-c-penneys-new-strategy-consumers-arent-buying-it-yet/))

### `MKT-052` — ftc_common_enterprise_liability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT split deceptive ad marketing and backend hosting across separate corporate entities expecting corporate separateness to block FTC injunctions.
- **WHEN:** Operating software or digital marketing funnels across separate marketing and hosting entities under FTC Act §§ 5(a) and 13(b) jurisdiction.
- **WHY:** Courts aggregate coordinated marketing and hosting companies into a single "common enterprise," disregarding corporate boundaries to impose joint preliminary injunctions on all participating entities as well as individual officers and directors who directed or participated in the scheme.
- **PROOF:** Federal Trade Commission v. Innovative Marketing, Inc., 654 F. Supp. 2d 378 (D. Md. Sept. 16, 2009) — Court entered a Preliminary Injunction against Innovative Marketing, Inc., ByteHosting Internet Services, LLC (operating as the "IMI Enterprise" common enterprise), and individual officers/directors over a deceptive scareware software campaign. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKT-053` — bizopp_rule_threshold_removal (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER price a work-at-home kit or business opportunity below $500 assuming it is exempt from FTC Business Opportunity Rule disclosure mandates.
- **WHEN:** Selling work-at-home kits, inventory-locating guides, or business-opportunity programs under $500 in the U.S. after March 1, 2012.
- **WHY:** Effective March 1, 2012, the FTC broadened 16 C.F.R. § 437 (76 FR 76816, 76821) to eliminate the historical $500 minimum price threshold specifically to cover low-ticket work-at-home schemes; pricing a kit at $148 with upsell tools still triggers full statutory disclosure liability and summary judgment.
- **PROOF:** United States v. Zaken Corp. (C.D. Cal. Sept. 18, 2014) — Court inclined to grant summary judgment against Zaken's $148.00 "Wealth Building Home Business Plan" (QuikSell Liquidations) under 16 C.F.R. § 437 after the 2012 amendment eliminated the $500 threshold (76 FR 76821). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKT-056` — individual_officer_consultant_ftc_liability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume stepping down to a marketing consultant role or having the corporation settle with the FTC shields executives from personal monetary liability.
- **WHEN:** Serving as an officer or marketing consultant overseeing continuity-billing funnels facing FTC Act §§ 5(a) and 18(b) enforcement.
- **WHY:** Corporate and co-defendant settlements do not extinguish individual exposure; the FTC can sever a former president or consultant and litigate directly against that individual for personal injunctive and equitable monetary relief tied to deceptive and unfair web marketing practices.
- **PROOF:** Federal Trade Commission v. Commerce Planet, Inc. (C.D. Cal. June 22, 2012) — After settling with Commerce Planet and all other defendants over OnlineSupplier's negative-option funnel, the FTC proceeded to a Memorandum of Decision against former president and consultant Charles Gugliuzza for injunctive and monetary equitable relief. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKT-058` — trade_association_ad_restraints_jurisdiction (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on 26 U.S.C. § 501(c)(6) nonprofit trade-association status to assume industry advertising restrictions are immune from FTC Act enforcement.
- **WHEN:** Drafting or enforcing member price, discount, or quality advertising restrictions through a 501(c)(6) professional society or trade association.
- **WHY:** Tax-exempt nonprofit status under 26 U.S.C. § 501(c)(6) provides zero shield against FTC jurisdiction whenever the association confers substantial economic benefit on for-profit members, subjecting professional advertising codes directly to federal FTC administrative complaints.
- **PROOF:** California Dental Ass'n v. Federal Trade Commission, 526 U.S. 756 (1999) — U.S. Supreme Court unanimously held (Parts I & II) that FTC Act jurisdiction extends to the 501(c)(6) nonprofit California Dental Association (19,000 members) because it provides substantial economic benefit to its for-profit members. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKT-059` — professional_ad_restraints_rule_of_reason (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume professional-service advertising restrictions can be condemned via "quick look" antitrust analysis without full rule-of-reason market scrutiny.
- **WHEN:** Evaluating or litigating antitrust challenges to professional association rules restricting price, discount, or quality claims in asymmetric-information markets.
- **WHY:** In professional markets where patients or buyers cannot easily verify quality or total cost, restraints on incomplete price or quality ads may plausibly protect consumers from deception rather than suppress competition; skipping full rule-of-reason empirical analysis causes appellate reversal.
- **PROOF:** California Dental Ass'n v. Federal Trade Commission, 526 U.S. 756 (1999) — U.S. Supreme Court held (Part III) that a "quick look" was insufficient to condemn CDA's price and quality advertising restrictions where anticompetitive effects were not intuitively obvious. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKT-060` — biopic_true_story_marketing_claims (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER promote a dramatized film or commercial adaptation as a "true story" assuming puffery or expressive-work defenses will defeat false-advertising claims at pleading.
- **WHEN:** Writing trailers, taglines, or promotional copy characterizing a dramatized film or creative work as a real person's "true story" alongside competing rights holders.
- **WHY:** Calling a dramatized adaptation a "true story" in commercial promotion can survive Rule 12(b)(6) motions to dismiss under false advertising and unfair competition theories brought by life-story rights owners, forcing the distributor into full-scale litigation rather than early dismissal.
- **PROOF:** Incarcerated Entertainment, LLC v. Warner Bros. Pictures (M.D. Fla. May 10, 2017) — Court denied Warner Bros.' motion to dismiss false advertising and unfair competition claims brought by Efraim Diveroli's life-story rights owner over marketing the movie War Dogs as Diveroli's "true story." ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKT-062` — ftc_ad_agency_joint_liability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on client approval to shield an outside advertising agency from direct FTC cease-and-desist liability for deceptive product-performance campaigns.
- **WHEN:** An external advertising agency produces and places a series of food advertisements making false nutritional or physiological claims regulated under FTC Act §§ 5 and 12.
- **WHY:** Liability under §§ 5 and 12 of the Federal Trade Commission Act attaches directly to both the brand advertiser and its advertising agency as co-respondents. In the Wonder Bread enforcement action, the FTC entered its cease-and-desist order restricting future nutritional claims against both ITT Continental Baking Co. and Ted Bates & Company, Inc.
- **PROOF:** ITT Continental Baking Co. v. FTC; Ted Bates & Co. v. FTC, 532 F.2d 207 (2d Cir. 1976) (FTC cease-and-desist order under §§ 5 and 12 entered jointly against manufacturer ITT Continental and ad agency Ted Bates & Co.) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKT-067` — loan_refinancing_bait_and_switch (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER market a costlier loan refinancing as an offer to "borrow more money" assuming federal TILA disclosures bar state fraud claims.
- **WHEN:** Repeat-lending direct solicitations sent to existing installment borrowers offering additional credit when the lender intends only to refinance the prior loan.
- **WHY:** Technical compliance with federal Truth in Lending Act (15 U.S.C. § 1601 et seq.) disclosures does not immunize deceptive solicitation framing under state consumer fraud statutes when refinancing is more expensive than a new loan and buyers are led to expect a new loan.
- **PROOF:** Chandler v. American General Finance, Inc., No. 1-01-2789 (Ill. App. Ct. Mar. 27, 2002) (reversing dismissal of Illinois Consumer Fraud Act and Consumer Installment Loan Act bait-and-switch claims despite AGFI's TILA compliance defense). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKT-068` — ecommerce_ftc_disclosure_placement (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER list treated gemstones online as "genuine" while omitting FTC-mandated treatment and special-care disclosures from the product flow.
- **WHEN:** E-commerce product pages selling treated gemstones or regulated goods covered by FTC disclosure rules to online retail shoppers.
- **WHY:** Failing to place FTC-required treatment and special-care disclosures in an appropriate consumer-facing location on the website—especially alongside ambiguous quality words like "genuine"—exposes the retailer to state consumer protection class action claims.
- **PROOF:** Ferreira v. Sterling Jewelers, Inc. (D. Mass., Woodlock, J.) (putative Mass. Gen. Laws ch. 93A, § 9 class action over an online "genuine 2 millimeter round emerald" charm necklace sold without proper website placement of FTC gemstone treatment and special-care disclosures). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKT-070` — nonprofit_association_ad_restraints (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume 501(c)(6) nonprofit trade association status exempts collective restrictions on member price or quality advertising from FTC jurisdiction.
- **WHEN:** Professional societies or industry associations adopting ethical codes or rules that restrict members' price, discount, or quality advertising.
- **WHY:** FTC Act jurisdiction extends to nonprofit associations that provide substantial economic benefit to for-profit members, subjecting member-advertising restraints to federal antitrust scrutiny under the rule of reason.
- **PROOF:** California Dental Ass'n v. FTC, 526 U.S. 756 (1999) (unanimously holding FTC Act jurisdiction reaches a 26 U.S.C. § 501(c)(6) dental association of ~19,000 dentists because it confers substantial economic benefit on for-profit members). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKT-072` — individual_officer_ftc_liability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on a corporate entity or a non-officer consultant title to shield executives from personal FTC monetary and injunctive liability.
- **WHEN:** Corporate officers, directors, or senior consultants participating in or overseeing deceptive negative-option or online subscription marketing campaigns.
- **WHY:** Under FTC Act enforcement, the FTC pursues individual officers and consultants personally for injunctions and monetary equitable relief under 15 U.S.C. §§ 45(a) and 53(b) even after corporate and co-defendant entities settle.
- **PROOF:** FTC v. Commerce Planet, Inc. (C.D. Cal.) (after all other defendants settled, the FTC proceeded to trial solely against former president and consultant Charles Gugliuzza individually for injunctive and monetary equitable relief under 15 U.S.C. §§ 45(a), 53(b)). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKT-076` — biz_opp_price_threshold (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER price a work-at-home business kit or sourcing plan under $500 expecting to bypass FTC Business Opportunity Rule disclosure mandates.
- **WHEN:** When marketing any instructional work-at-home kit, business plan, or associate program (such as a $148.00 liquidation sourcing kit plus shipping) to U.S. consumers after March 1, 2012.
- **WHY:** While pre-2012 versions of 16 C.F.R. § 437 applied only to opportunities costing over $500 (76 FR 76818), the FTC's March 1, 2012 revision eliminated the monetary threshold (76 FR 76821) specifically to capture low-ticket deceptive work-at-home schemes (76 FR 76826), exposing sellers who omit disclosures to summary judgment liability.
- **PROOF:** United States v. Zaken Corp. (C.D. Cal., Judge Dean D. Pregerson), granting summary judgment against defendants selling a $148.00 "Wealth Building Home Business Plan" under the amended 16 C.F.R. § 437 (76 FR 76816, 76821). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKT-081` — chemo_radiation_adjunct_claims (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT market dietary supplements as ameliorating the adverse effects of radiation or chemotherapy even if you avoid claiming a direct cancer cure.
- **WHEN:** When positioning dietary supplements as supportive or adjunctive care alongside conventional oncology treatments (radiation and chemotherapy).
- **WHY:** Side-effect mitigation claims tied to radiation and chemotherapy are treated as serious disease/therapeutic efficacy representations under the FTC Act; pairing or substituting supportive amelioration claims does not evade FTC cease-and-desist orders or DOJ summary judgment liability.
- **PROOF:** United States v. Daniel Chapter One, 896 F. Supp. 2d 1, 17 (D.D.C. 2012), establishing liability where defendants claimed supplements could "ameliorate the adverse effects of radiation and chemotherapy." ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKT-084` — franchise_rule_extraterritorial_limit (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on the FTC Franchise Rule (16 CFR § 436.1) to compel pre-sale disclosures or claw back deposits in foreign-sited franchise deals.
- **WHEN:** When a non-U.S. citizen negotiates a master franchise agreement to open franchise locations outside the United States and pays a nonrefundable deposit.
- **WHY:** Under Eleventh Circuit precedent, 16 CFR § 436.1 does not apply extraterritorially to foreign franchise transactions; therefore, omitting FTC Franchise Rule disclosures in offshore franchise negotiations gives the foreign buyer no federal Franchise Rule cause of action to refund a nonrefundable deposit.
- **PROOF:** Nieman v. Dryclean U.S.A. Franchise Co., No. 97-4745 (11th Cir. June 21, 1999), reversing summary judgment and denying recovery of a $50,000 nonrefundable deposit for drycleaning franchises in Argentina. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKT-085` — foreign_franchise_deposit_litigation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT accept large nonrefundable deposits from foreign franchise prospects without clear cross-border disclosure terms, assuming district courts will dismiss FTC Franchise Rule suits at the pleading stage.
- **WHEN:** When a U.S.-based franchisor negotiates master franchise agreements with foreign nationals for overseas territories and collects nonrefundable upfront deposits (e.g., $50,000).
- **WHY:** Even though the Eleventh Circuit ultimately held 16 CFR § 436.1 does not apply extraterritorially, the Southern District of Florida initially ruled it did apply and entered summary judgment ordering full refund of the $50,000 deposit, forcing four years of federal litigation (1995–1999) to obtain reversal.
- **PROOF:** Nieman v. Dryclean U.S.A. Franchise Co., No. 97-4745 (11th Cir. June 21, 1999), reversing S.D. Fla. No. 95-1390-CIV-WDF (March 26, 1997 summary judgment ordering return of $50,000 nonrefundable deposit). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MKT-123` — display_network_bot_verification (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT scale Google Ads Content/Display Network campaigns based on ad-platform click counts without verifying real-browser server telemetry (such as favicon.ico loads) and signup conversion rates.
- **WHEN:** When launching or auditing Google Ads Display/Content Network campaigns alongside Search campaigns for SaaS or web signups.
- **WHY:** Automated bots and low-intent display placements generate billable clicks and page hits without executing normal browser asset fetches or user signups, silently burning budget while Search ads deliver real converting visitors.
- **PROOF:** HN thread "Inside Google's Secret War Against Ad Fraud" (Veteran z3t4), documenting a 1,000-visitor AdWords Content Campaign test where 0/1,000 visitors loaded favicon.ico and 0/1,000 signed up, whereas Search ads worked. ([source](https://news.ycombinator.com/item?id=9628967))

### `MKT-169` — podcast_minimum_guarantee_shortfall (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER sign podcast ad contracts with fixed-impression Minimum Guarantees priced off raw auto-download counts without an OS-client pruning adjustment clause.
- **WHEN:** Operating a podcast network or show selling multi-month or annual upfront sponsorships with contractual impression Minimum Guarantees.
- **WHY:** Mobile podcast clients control background download behavior unilaterally; when an OS update halts unplayed auto-downloads, phantom impressions vanish overnight while contractual impression delivery obligations remain legally binding, locking ad inventory into unpaid make-goods.
- **PROOF:** Apple's iOS 17 Podcasts update stopped automatically downloading back-catalog episodes for inactive listeners, causing immediate 10%-30%+ download drops across shows and forcing networks with pre-iOS 17 Minimum Guarantee contracts into extended runouts, make-goods, or agency renegotiations (Podscribe). ([source](https://podscribe.com/blog/ios17-improvements))

### `MKT-171` — newsletter_mpp_open_distortion (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT sell newsletter sponsorships on raw Open-CPM or run open-rate-based list suppression after Apple Mail Privacy Protection (MPP) proxy prefetching.
- **WHEN:** Monetizing an email newsletter via impression-based sponsorships or automating subscriber pruning for deliverability hygiene.
- **WHY:** MPP turns Apple Mail into a 100%-open false positive: charging Open-CPM bills sponsors for unread prefetches while masking silent Gmail/Yahoo spam-folder collapses, and open-based list pruning mistakenly deletes active non-Apple readers while retaining dead Apple addresses that decay into spam traps.
- **PROOF:** Apple MPP proxy-prefetches tracking pixels, inflating reported newsletter open rates by 40%-50%+ with machine opens, forcing publishers off Open-CPM pricing toward flat-rate, CPC, or estimated-human-open billing and click/reply-based list hygiene (Pinpointe; Revenews). ([source](https://revenews.org/guides/newsletter-sponsorship-cpm-and-cpc-pricing-guide))

### `MKT-177` — site_reputation_abuse (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER lease subdomains or subfolders to third-party affiliate operators—even with in-house editorial oversight—to arbitrage your domain authority on commercial reviews
- **WHEN:** When a high-authority media publisher or affiliate network monetizes commercial comparison verticals via white-label or partnered directories
- **WHY:** Google's November 2024 Site Reputation Abuse policy update explicitly eliminates first-party involvement or editorial oversight as a safe harbor; manual actions strip entire subdirectories of commercial search visibility overnight right before peak retail quarters
- **PROOF:** In November 2024 Google updated its Site Reputation Abuse policy and hit Forbes Advisor (43% visibility drop per Sistrix), CNN Underscored, WSJ Buyside, and Fortune Recommends with manual actions ([source](https://www.websitebuilderexpert.com/news/google-site-reputation-abuse-policy-update/))

### `MKT-181` — extension_affiliate_policy_wipeout (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT inject affiliate tracking codes on checkout popups without delivering a verifiable discount, cashback, or donation plus explicit user action
- **WHEN:** Designing affiliate-monetized browser extensions or coupon/price-comparison toolbars on the Chrome Web Store
- **WHY:** Platform policy enforcement converts zero-COGS passive affiliate capture into negative-or-compressed-margin cashback payouts overnight, wiping out the primary monetization vector for no-coupon checkout interactions.
- **PROOF:** Google's 2025 Chrome Web Store Affiliate Ads policy (Grey Titanium) bars extensions from inserting or replacing affiliate codes unless a genuine discount, cashback, or donation is provided with explicit user knowledge/action, forcing PayPal's Honey (v17.0.4) to remove passive "Got it" cookie injection and enable 0.1%–1% cashback across ~70% of cashback-active merchants to preserve commission eligibility. ([source](https://9to5google.com/2025/03/13/honey-affiliate-update/))

### `MKT-183` — tcpa_webform_leadgen_liability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER run outbound dialers on third-party home-improvement webform leads without audited one-to-one TCPA consent and Do-Not-Call scrubbing
- **WHEN:** Scaling roofing, exterior remodeling, or HVAC call centers using purchased aggregator leads and automated dialing software
- **WHY:** Lead aggregators routinely bundle ambiguous multi-partner disclaimers that fail strict TCPA 'prior express written consent' standards and ignore National Do Not Call scrubs. Each non-compliant automated call or text carries statutory damages per violation, turning high-volume call centers into multi-million-dollar class-action targets.
- **PROOF:** DaBella Exteriors faced federal TCPA class-action litigation (Weingrad v. DaBella) targeting automated outbound telemarketing, webform lead-generation consent defects, and Do Not Call registry violations. ([source](https://www.legal500.com/intelligence/united-states/litigation-mediation-arbitration/wrong-name-dabella-exteriors-stuck-in-webform-tcpa-class-action-after-court-rejects-numerous-critical-arguments))

### `MKT-184` — earnings_claim_liability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume first-time FTC enforcement stops at a warning or injunction when your niche received a Notice of Penalty Offenses or uses online checkout terms.
- **WHEN:** Publishing income/lifestyle testimonials, 'quit your 9-to-5' ads, or auto-renewing info-product checkouts
- **WHY:** Because the FTC served Notices of Penalty Offenses on 1,100+ money-making entities and expanded ROSCA to non-subscription material term disclosures, it skips prior-order steps to demand >$50,000-per-violation civil penalties and multi-million dollar redress immediately.
- **PROOF:** FTC v. WealthPress (Jan 2023) collected $1.7M ($1.2M+ refunds + $500k civil penalty, the FTC's first under both Notice of Penalty Offenses and ROSCA); FTC v. Lurn/Anik Singal (Sept 2023) imposed a $14,077,121 judgment ($2.5M cash) post-Notice. ([source](https://www.ftc.gov/news-events/news/press-releases/2023/01/ftc-suit-requires-investment-advice-company-wealthpress-pay-17-million-deceiving-consumers))

### `MKT-192` — notification_systems (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER govern mobile push-notification volume by per-alert CTR without enforcing a global daily alert budget per user
- **WHEN:** Independent editorial desks, growth teams, or aggregators trigger breaking pushes without cross-channel frequency capping
- **WHY:** Each incremental alert yields positive standalone clicks in A/B tests, creating a tragedy of the commons across teams and aggregators until cumulative alert load breaches user tolerance and triggers permanent OS permission revocation or app uninstalls.
- **PROOF:** Reuters Institute 28-country analysis (2025) found 79% of surveyed phone users received no news alerts in an average week and 43% of non-recipients had actively disabled alerts for excessive volume or low utility, as some outlets sent up to 50 alerts/day (NDTV 29.1/day, NYT 10/day, BBC 8.3/day). ([source](https://www.theguardian.com/media/2025/jun/20/increase-alert-fatigue-phone-users-disable-news-notifications-study-finds))

### `MKT-196` — attribution_modeling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT allocate programmatic media budgets or compensate agencies using real-time last-touch postback conversions
- **WHEN:** When DSP optimization loops and performance agencies are evaluated on last-click or view-through attributed conversions
- **WHY:** Real-time postback optimization rewards bidding algorithms not for persuading undecided buyers, but for intercepting users with the highest baseline conversion probability right before checkout, structurally skewing spend toward attribution cannibalization rather than lift.
- **PROOF:** Analysis of Uber's 2017-2019 ad-fraud litigation (~$100M+ cut with zero install loss) and Airbnb's 2020 spend freeze (cutting $666M-$1.14B growth spend with 95% traffic return) showed last-touch attribution worked as coded while rewarding vendors that intercepted organic conversions. ([source](https://www.incrmntal.com/resources/last-click-attribution-and-cannibalization))

### `MKT-199` — experimental_design (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT evaluate low-incidence display ad campaigns using raw Intent-to-Treat control comparisons without counterfactual exposure logging
- **WHEN:** When running an A/B display ad test where only a small subset of assigned treatment users actually win real-time ad auctions
- **WHY:** Because incremental ad effects are orders of magnitude smaller than baseline purchase noise, unexposed users in both arms swamp statistical power unless counterfactual "would-have-been-exposed" control impressions are logged to restrict comparison to auction winners.
- **PROOF:** Johnson, Lewis & Nubbemeyer (2016 NBER / 2017 JMR) demonstrated across 566,377 retargeted users that Predicted Ghost Ads reduced estimator variance by factors of 5.9x to 16.4x relative to Intent-to-Treat comparisons, achieving equal statistical precision at an order of magnitude lower experimental spend. ([source](https://conference.nber.org/confer/2016/EoDs16/Johnson_Lewis_Nubbemeyer.pdf))

### `MKT-200` — display_retargeting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT extrapolate incremental conversion lift linearly from incremental site-visit lift using your site's baseline conversion rate
- **WHEN:** When forecasting incremental revenue from upper- or mid-funnel display campaigns by multiplying incremental traffic lift by historical conversion rates
- **WHY:** Marginal site visitors attracted incrementally by display ads exhibit weaker purchase intent than baseline organic visitors, producing systematic funnel attrition where each percentage point of incremental traffic converts at roughly half the baseline rate.
- **PROOF:** In a meta-study of 432 Predicted Ghost Ad field experiments across 431 advertisers (averaging 4M users over 20 days on the Google Display Network), Johnson, Lewis & Nubbemeyer found median lifts of 16% in site visits vs. 8% in conversions, with a 10% visit lift yielding only 5-7% converter lift. ([source](https://www.remerge.io/blog-post/a-compilation-of-incrementality-resources-scientific-papers))

### `MKT-203` — packaging_brand_equity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER strip iconic visual recognition cues from high-velocity supermarket packaging in favor of minimalist "modern" aesthetics
- **WHEN:** When redesigning a category-leading CPG/FMCG SKU whose habitual buyers scan crowded retail shelves on autopilot
- **WHY:** Repeat grocery buyers locate trusted brands pre-attentively via distinctive visual anchors rather than reading copy; replacing unique iconography with generic category imagery makes the flagship indistinguishable from store brands and breaks shelf findability.
- **PROOF:** On January 8, 2009, Tropicana launched Arnell's $35M redesign of Pure Premium (>$700M/yr brand) replacing the orange-with-straw with a glass of juice and vertical typography; unit sales fell 20% ($30M loss) in two months before Tropicana reverted on Feb 23, 2009 at >$50M total cost. ([source](https://www.thebrandingjournal.com/2015/05/what-to-learn-from-tropicanas-packaging-redesign-failure/))

### `MKT-178` — itp_client_cookie_truncation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT advertise 30-to-90-day B2B SaaS affiliate cookie windows using client-side JavaScript tracking scripts or third-party tracking subdomains
- **WHEN:** When running a B2B affiliate or comparison program where buyer evaluation cycles exceed 7 days and 20-40% of traffic uses Safari or ad blockers
- **WHY:** Safari ITP caps all document.cookie JavaScript storage at 7 days—and 24 hours if click-ID query parameters trigger tracker classification—wiping out affiliate attribution before enterprise buyers convert and silently turning paid partner referrals into Direct traffic
- **PROOF:** Safari ITP forcibly deletes client-side JS affiliate cookies after 7 days (or 24 hours on tracked query params) across 20-40%+ browser share, requiring same-origin reverse-proxy HttpOnly Set-Cookie headers or S2S email-bound postbacks ([source](https://www.dataflysignal.com/blog/itp-7-day-cookies-and-how-to-fix-them))

### `MKT-180` — tcpa_lead_gen_liability (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER purchase outbound phone or SMS mass-tort leads from third-party consent farms without independently audited TCPA prior express written consent logs.
- **WHEN:** Buying third-party telemarketing, SMS, or digital aggregator leads for high-volume tort intake
- **WHY:** Lead buyers inherit the consent defects of the aggregator under federal agency and vicarious liability doctrines. High-volume autodialer or text blasts with invalid consent expose the retaining law firm—not just the vendor—to multi-million-dollar statutory class-action damages.
- **PROOF:** Under the Telephone Consumer Protection Act (47 U.S.C. § 227) and FCC vicarious-liability rules, law firms buying leads generated via defective web-form consent or autodialers face direct class-action liability of $500 per negligent call/text and up to $1,500 per willful violation. ([source](https://www.broughtonpartners.com/what-lawyers-need-to-know-about-legal-marketing-fraud-in-2025/))

## Tier A — Empirical Failure Modes & Postmortems (72)

### `MKT-016` — early-stage positioning & segmentation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT try to win early market share for an innovative startup by building a better product and charging half the incumbent competitor's price.
- **WHEN:** Operating in the product development and introduction stages (stages 1–2 of the product lifecycle, e.g., seed-stage startups creating a new market) rather than the mainstream growth phase.
- **WHY:** Customers in stages 1–2 are early adopters rather than mainstream price shoppers; slashing price targets a mainstream segment that is not buying yet and misaligns positioning with the actual early-adopter buyer.
- **PROOF:** Kevin Hale, 'Startup Pricing 101 (Part 2)'—explains via the 5-stage product lifecycle that seed/introduction-stage startups fail when competing on half-price because mainstream price-sensitive buyers are not yet in the market. ([source](https://www.youtube.com/watch?v=jwXlo9gy_k4))

### `MKT-126` — click_fraud_sinkhole_mitigation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT immediately hard-block or return errors to coordinated click-fraud IPs exhibiting patterned behavior (such as multi-country IPs searching identical English queries and clicking fixed ad positions).
- **WHEN:** When building ad-fraud defenses against distributed botnets or click farms that target specific search queries and ad slot ranks.
- **WHY:** Hard-blocking alerts fraud operators that their IP pool or script signature was detected, prompting rapid rotation; silently routing them to a sinkhole ("virtual kingdom") lets clicks appear successful while neutralizing billing impact and offloading wasted latency onto the fraudster.
- **PROOF:** HN thread "Inside Google's Secret War Against Ad Fraud" (Veteran cpeterso), discussing Google's "virtual kingdom" trap for IPs in Europe, Brazil, Mexico, and Ukraine searching identical English strings and always clicking the third ad down. ([source](https://news.ycombinator.com/item?id=9628967))

### `MKT-185` — reference_price_anchoring (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT eliminate high-low anchor prices and coupons cold-turkey in a promotion-conditioned retail demographic expecting flat pricing to read as fair.
- **WHEN:** When replacing frequent markdowns and coupons with Everyday Low Pricing (EDLP) across an established retail customer base.
- **WHY:** Shoppers anchored to inflated ticket prices plus 50%-off coupons derive transactional utility from the perceived discount spread; removing the high anchor makes the exact same net price look more expensive and eliminates the urgency trigger that drives store visits.
- **PROOF:** Under CEO Ron Johnson (launched February 1, 2012), JCPenney scrapped ~590 annual promotions and coupons where 73% of revenue had come from >=50%-off sales and 0.2% at full price; FY2012 comp sales plunged 25.2% (revenue fell ~$4.3B from $17.3B to ~$13B), and Johnson was fired in April 2013 after 17 months. ([source](https://www.dimensionlabs.io/blog/ending-coupons-everyday-low-pricing))

### `MKT-189` — brand_placement_contracts (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT clear branded employee talent for scripted television appearances without contractual visibility into how independently procured hardware is depicted.
- **WHEN:** When authorizing company instructors or branded personas to appear in major scripted series without supplying or contracting the hero prop.
- **WHY:** Booking talent without governing the independently sourced product lets showrunners kill a marquee character using your product in a surprise premiere, triggering an overnight investor safety-association selloff.
- **PROOF:** In December 2021, Peloton worked with HBO Max to book instructor Jess King (playing fictional instructor Allegra) for the "And Just Like That..." premiere while HBO procured the bike independently without a formal brand-integration contract; Peloton had no warning Mr. Big would suffer a fatal heart attack 39 minutes in after riding the bike, and shares fell from $46.14 to $38.51 by Friday close (Business Insider). ([source](https://www.businessinsider.com/peloton-ad-responds-to-and-just-like-that-controversy-2021-12))

### `MKT-191` — viral_distribution (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER enforce OS-level DRM screenshot blackouts on a consumer media app to satisfy studio anti-piracy requirements
- **WHEN:** Launching a mobile-first paid streaming product that relies on social media buzz to drive organic subscriber acquisition
- **WHY:** Blocking native OS screenshots turns every user attempt at cultural sharing into a black frame, severing the zero-CAC meme, quote-card, and social-reaction loop that makes paywalled video visible to non-subscribers.
- **PROOF:** Launched in April 2020 with nearly $2B raised ($1.75B) and $1.1B slated for year-one content, Quibi enforced studio DRM that turned every mobile screenshot into a blank black frame, preventing millennial target audiences from sharing memes or reaction stills on social media. ([source](https://www.businessinsider.com/quibi-blocks-screenshots-viral-content-memes-sharing-streaming-content-shows-2020-4))

### `MKT-162` — facebook_ad_compliance_copy (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER use direct personal attributes or callouts like "you" or "you ladies" to identify the reader in Facebook ad primary text.
- **WHEN:** Writing the opening hook lines of a Facebook ad targeting a specific local demographic or user attribute.
- **WHY:** Facebook ad compliance algorithms penalize or reject copy that directly calls out personal attributes of the individual reader; copy must describe the target audience in the third person (e.g., "residents in this area") to pass review.
- **PROOF:** Alex Hormozi breaking down Facebook ad copywriting compliance rules: warning never to write "you" or "you ladies" and instead calling out "residents that are in this area". ([source](https://www.youtube.com/watch?v=kGfzLjPNsBU))

### `MKT-006` — b2b_product_positioning (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not assume that interviewing prospective customers beforehand about what features they want guarantees market adoption, pricing power, or product-market fit at launch.
- **WHEN:** When launching a new B2B technology product whose feature set was validated via pre-launch prospective customer interviews.
- **WHY:** Prospects can request or validate features inside an initial market frame that still lacks urgency or willingness to pay; positioning the product for the wrong category or purpose causes tire-kicking and stalled sales even when the built product matches what interviewees asked for.
- **PROOF:** April Dunford ('Why Most B2B Positioning Fails — And How to Fix It'): Recounting her first tech company launch, Dunford notes the team "had done a good job talking to prospective customers about what they wanted," yet on launch they could not sell much of it or charge much money because prospects only kicked the tires until the product was later repositioned for a different buyer category and purpose. ([source](https://www.youtube.com/watch?v=OMcDFjC_YPA))

### `MKT-010` — brand_vs_performance_attribution (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not restrict advertising budgets exclusively to trackable bottom-of-funnel channels (search, remarketing) while cutting upper-funnel brand spend simply because its effect is hard to quantify.
- **WHEN:** When allocating marketing budgets between trackable intent-capture channels and upper-funnel brand advertising in intermittent-purchase categories.
- **WHY:** Intent-capture channels (search, remarketing) only reach the ~3% of buyers currently in-market; refusing to fund brand awareness for the remaining 97% out of attribution dogma starves future demand when those buyers eventually enter the market.
- **PROOF:** Rory Sutherland ('Ad Expert Reveals The Worst Mistakes In Marketing'): Sutherland notes that ~97% of potential customers are not in-market at any given time and cannot be reached by search or remarketing, making advance spend on that 97% essential despite measurement uncertainty. ([source](https://www.youtube.com/watch?v=-g4mTQuaBrI))

### `MKT-011` — channel attribution & cohort LTV (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT judge paid acquisition channels by low upfront sign-up CAC alone, and do NOT fail to store each user's exact acquisition source permanently in your database.
- **WHEN:** Evaluating and scaling paid acquisition channels for consumer apps or fintech products with per-transaction variable costs.
- **WHY:** Ultra-cheap channels frequently suffer adverse selection—attracting bargain-hunters whose lifetime cost exceeds revenue (negative LTV); without permanently logging acquisition source per user in the database, cohort losses remain invisible until massive spend is wasted.
- **PROOF:** Former Monzo & Grouper operator, YC Startup School 'Consumer Startup Metrics (Part 3)'—Monzo shut down a cheap money-saving blog channel after cohort tracking showed users only loaded cards to withdraw £1,000 in ATM cash abroad, generating negative LTV. ([source](https://www.youtube.com/watch?v=fdD4y4Civp4))

### `MKT-015` — cpg_brand_repositioning (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** When a product's legacy use case faces secular demand decline, do not stay locked into its original category and packaging instead of pivoting around an observed secondary capability.
- **WHEN:** When lifestyle or macro shifts erode demand for an established product's primary use case while consumers organically hack the product for a secondary function.
- **WHY:** Defending a shrinking legacy category traps revenue in structural decline, whereas failing to adapt positioning and physical packaging to the emergent distinct capability (e.g., deodorizing) forfeits large adjacent markets already validated by consumer behavior.
- **PROOF:** April Dunford ('Why Most B2B Positioning Fails — And How to Fix It'): Facing declining baking soda sales as home cooking dropped, Arm & Hammer audited its distinct capabilities, observed consumers putting boxes in refrigerators and kitty litter as a deodorizer, and launched dedicated refrigerator packaging—driving huge growth from the same underlying product. ([source](https://www.youtube.com/watch?v=OMcDFjC_YPA))

### `MKT-021` — hardware-product-positioning (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT let industrial-design minimalism remove adjustable fit hardware (such as metal-arm nose pads) from production wearables after showing them in preorder product photography.
- **WHEN:** When selling preorders for body- or face-worn smart hardware (e.g., smart glasses) whose comfort and sensor placement depend on anatomical variation beyond +/-1 standard deviation.
- **WHY:** Fixed-geometry frames only seat properly on "average" anatomy; stripping adjustable pads post-launch breaks physical placement and sensor coupling for non-average buyers, shrinking serviceable market and breaching preorder expectations established by launch imagery.
- **PROOF:** In Show HN: Subvocal (#50340088), preorder customer [vessenes] (high-bridge/large nose) specifically bought after seeing metal-adjuster nose pads in the product photos and warned that fixed-bridge glasses fail buyers outside one standard deviation of "normal" nose geometry. ([source](https://news.ycombinator.com/item?id=50340088))

### `MKT-024` — packaging_costly_signaling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not treat physical product packaging and unboxing as a purely utilitarian cost to minimize rather than a costly-signaling brand touchpoint.
- **WHEN:** When delivering physical e-commerce or retail products where brand identity and perceived quality drive pricing power and word of mouth.
- **WHY:** Stripping packaging down to bare cardboard eliminates costly signaling at the physical moment the product becomes a brand, forfeiting the psychological halo effect that elevates perceived value of the item inside.
- **PROOF:** Rory Sutherland ('Ad Expert Reveals The Worst Mistakes In Marketing'): Citing Selfridges' yellow logo-printed interior box and tissue paper, Sutherland notes that packaging involves costly signaling that produces a halo effect on perceived product value and is where a product first becomes a brand with an identity and implied audience. ([source](https://www.youtube.com/watch?v=-g4mTQuaBrI))

### `MKT-028` — product-demo-messaging (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT headline an aspirational zero-effort claim ("don't even have to move your lips") while your demo video shows visible lip movement and your onboarding lacks real-time signal feedback for the silent mode.
- **WHEN:** When positioning a sensor-based input device whose headline edge capability (internal speech) yields lower signal frequency and amplitude than the mode shown in launch demos (silent lip movement).
- **WHY:** Evaluators immediately test the boldest headline claim rather than the demonstrated behavior; because closed-lip internal speech emits weaker signal and lacks real-time calibration feedback, users cannot tell how much articulation suffices and conclude the advertised capability feels broken.
- **PROOF:** In Show HN: Subvocal (#50340088), [mrandish] noted the founder silently moved his lips in the video despite claiming no lip movement was needed, then tested closed-lip internal speech himself and encountered weaker signal with no feedback to gauge sufficient articulation. ([source](https://news.ycombinator.com/item?id=50340088))

### `MKT-029` — product-positioning-ai-search (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT ship a QA-model search challenger that forces confident single-answer synthesis from unvetted sources or stale entity facts on speculative, localized, or current-events queries.
- **WHEN:** When positioning an "ad-free, anti-spam" AI Q&A search engine directly against an incumbent like Google for general consumer informational and current-events search.
- **WHY:** Users benchmark a new search engine immediately against Google on everyday factual and local queries; synthesizing confident answers from fringe sources or failing basic current/local facts makes core output strictly worse than the incumbent's links, destroying trust faster than ad-free positioning attracts users.
- **PROOF:** In Launch HN for Andi (YC W22, #30832589), [jsnell] received a non-localized IMDB link for "Ambulance" and a confident "wheat shortage" yes extracted from a "lunatic fringe prepper blog," while [freediver] got no answer for current president, "George H.W. Bush" for previous president, and sci-fi chatter for "Is this a leap year". ([source](https://news.ycombinator.com/item?id=30832589))

### `MKT-034` — product_repositioning (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not discard or rebuild a low-traction B2B product before examining "weird" outlier customers who are using it in an unintended way.
- **WHEN:** When a newly launched B2B product struggles to sell or retain mainstream prospects, yet a small subset of atypical users adopts it for an unexpected use case.
- **WHY:** Interpreting weak initial traction solely as a product-engineering failure leads teams to scrap or rewrite viable capabilities, missing that the exact same product can command massive willingness to pay once anchored to the buyer category and job-to-be-done revealed by outlier users.
- **PROOF:** April Dunford ('Why Most B2B Positioning Fails — And How to Fix It'): After an initial launch failed to gain real usage or pricing power, Dunford's team noticed a couple of "weird clients that were using it in a weird way"; repositioning the virtually unchanged product around that emergent purpose turned it into a hit generating over $1 billion in cumulative revenue across decades. ([source](https://www.youtube.com/watch?v=OMcDFjC_YPA))

### `MKT-038` — referral economics & fraud prevention (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT classify paid 'give $5 / get $5' referral incentives as organic virality, and do NOT run them globally without regional/temporal holdout tests or brand-bidding fraud checks.
- **WHEN:** Running member-get-member cash or credit referral programs in a consumer business.
- **WHY:** Paid referrals behave like paid acquisition (volume stops when payouts stop) while exposing the business to (1) cannibalization of users who would have referred for free and (2) arbitrage fraud where affiliates bid on your own brand keywords to hijack organic traffic for referral payouts.
- **PROOF:** Former Monzo & Grouper operator, YC Startup School 'Consumer Startup Metrics (Part 2)'—recounts a friend who bought cheap Google Ads bidding on 'Zipcar' redirected through his referral link to drive free Zipcars for a year, and notes holdout tests are required to catch organic cannibalization. ([source](https://www.youtube.com/watch?v=fdD4y4Civp4))

### `MKT-040` — retention_and_repeat_purchase (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not evaluate the long-term success of an emerging product or category solely by initial purchase share without measuring repeat purchase and reversion to the incumbent.
- **WHEN:** When assessing product-market fit and durable adoption in a new category (e.g., electric vehicles vs. internal combustion) after incurring customer acquisition costs.
- **WHY:** Top-line new-buyer share can be inflated by subsidies, novelty, or heavy acquisition spend; if customers revert to the incumbent on their next purchase, unit economics collapse and category growth is unsustainable.
- **PROOF:** Rory Sutherland ('Ad Expert Reveals The Worst Mistakes In Marketing'): Sutherland argues that repeat purchase is the first metric a purist should optimize after paying acquisition costs, and that for UK plug-in electric vehicles the decisive long-term metric is not monthly % of new car sales, but whether any EV buyer ever goes back to buying a gasoline car. ([source](https://www.youtube.com/watch?v=-g4mTQuaBrI))

### `MKT-041` — technical-product-positioning (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT launch a frontier-hardware or novel-interface product with a marketing/funding-style pitch that omits concrete technical and implementation details.
- **WHEN:** When introducing deep-tech or novel HCI hardware into a category scarred by years of unshipped academic or venture-backed vaporware (e.g., silent-speech interfaces).
- **WHY:** Technical early adopters evaluate new entrants against prior failed category hype; withholding system architecture (on-device vs. companion app processing, activation/wake mechanics, signal budgets) reads as a funding pitch rather than a shipping product, triggering immediate buyer skepticism.
- **PROOF:** In Show HN: Subvocal (#50340088), [albert_e] points to MIT's AlterEgo (~10 years of pitches without a successful product) and AlephNeuro as why "wishy washy on technical/implementation details, and more marketing/funding pitch" causes skepticism, while [vessenes] immediately demands where signal processing runs and how wake-words work. ([source](https://news.ycombinator.com/item?id=50340088))

### `MKT-042` — unit economics & retention-adjusted CAC (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT calculate Customer Acquisition Cost (CAC) per raw sign-up instead of per retained, active, monetized user (e.g., WAU or subscriber).
- **WHEN:** Computing unit economics and channel payback in consumer products with steep early-week onboarding churn.
- **WHY:** With 80–90% drop-off in the first week, dividing spend by raw sign-ups understates the true cost of acquiring a retaining, revenue-generating user by 5x–10x and masks unprofitable growth.
- **PROOF:** Former Monzo & Grouper operator, YC Startup School 'Consumer Startup Metrics (Part 3)'—notes consumer apps can see 80–90% week-1 drop-off and explains Monzo measured CAC to a Weekly Active User rather than sign-up. ([source](https://www.youtube.com/watch?v=fdD4y4Civp4))

### `MKT-088` — market_trend_forecasting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT extrapolate a dominant consumer or media trend linearly without accounting for the opposing countertrend it provokes.
- **WHEN:** When building multi-year brand, media, or category strategies based on headline industry shifts or futurologist forecasts.
- **WHY:** Markets move in vectors rather than one-way trends—every major cultural or media swing generates an opposing behavioral countermovement, so betting linearly on a single trend leaves brands exposed and blind to lucrative counter-positioning.
- **PROOF:** Rory Sutherland on We Have a Meeting Podcast ('20 Minutes of Rory Sutherland Making You Question Reality [part 1]'), citing the futurologist principle that there are not trends, there are vectors with countertrends. ([source](https://www.youtube.com/watch?v=rli_6qU-5b0))

### `MKT-095` — brand_experience_optimization (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT pour all marketing effort into adding positive features and front-end polish while neglecting the removal of customer negatives.
- **WHEN:** When launching or scaling a consumer product, direct-to-consumer apparel line, or e-commerce brand.
- **WHY:** Unresolved negative friction points destroy customer trust and retention far faster than incremental positive bells and whistles build value, causing front-end marketing investment to leak away post-purchase.
- **PROOF:** Rory Sutherland on The Diary Of A CEO Clips ('Ad Expert Reveals The Worst Mistakes In Marketing'), advising Steven Bartlett on launching the DOAC apparel brand. ([source](https://www.youtube.com/watch?v=-g4mTQuaBrI))

### `MKT-096` — ecommerce_customer_support (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER hide your customer service phone number or let incoming buyer calls go unanswered to suppress e-commerce support volume.
- **WHEN:** When setting up contact pages, customer service channels, and support deflection policies on an e-commerce store.
- **WHY:** Buyers with unusual pre-purchase questions or urgent order issues cannot fit into rigid self-serve forms; hiding a live phone number converts easily recoverable inquiries into severe frustration and lost sales.
- **PROOF:** Rory Sutherland on The Diary Of A CEO Clips ('Ad Expert Reveals The Worst Mistakes In Marketing'), naming 'answer the phone and do not hide your phone number' as primary e-tail advice. ([source](https://www.youtube.com/watch?v=-g4mTQuaBrI))

### `MKT-097` — ecommerce_funnel_exception_handling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT build a slick pre-purchase sales funnel while leaving cancellations, unusual questions, and delivery exceptions in an underbuilt 'world of pain'.
- **WHEN:** When designing e-commerce checkout journeys, order cancellation flows, and post-purchase exception handling.
- **WHY:** Every dollar spent making the happy-path purchase funnel glamorous backfires the moment a real buyer needs to cancel or resolve an edge-case problem, dropping them into an inflexible dead end that destroys brand goodwill.
- **PROOF:** Rory Sutherland on The Diary Of A CEO Clips ('Ad Expert Reveals The Worst Mistakes In Marketing'), contrasting the glorious pre-purchase sales area against what happens the moment a buyer deviates from the narrow purchase funnel. ([source](https://www.youtube.com/watch?v=-g4mTQuaBrI))

### `MKT-098` — ecommerce_post_purchase_org_incentives (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER hand post-purchase customer responsibility to operations teams measured purely on cost reduction, call deflection, and handle-time minimization.
- **WHEN:** When structuring organizational handoffs and KPIs between acquisition marketing, fulfillment, and customer support after checkout.
- **WHY:** Once marketing's job ends at the 'buy' click, cost-reduction KPIs incentivize support and logistics teams to dodge calls, rush callers off the phone, and cheap out on delivery—actively destroying the customer satisfaction marketing paid to win.
- **PROOF:** Rory Sutherland on The Diary Of A CEO Clips ('Ad Expert Reveals The Worst Mistakes In Marketing'), detailing how post-purchase customer ownership shifts after clicking 'buy' to teams incentivized to stop calls, shorten calls, and slash delivery costs. ([source](https://www.youtube.com/watch?v=-g4mTQuaBrI))

### `MKT-099` — ecommerce_delivery_courier_choice (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT force all e-commerce orders through a single delivery courier just to maximize volume rebates instead of letting the paying buyer choose.
- **WHEN:** When negotiating single-carrier fulfillment contracts and configuring shipping options at e-commerce checkout.
- **WHY:** Locking out courier choice causes buyers to blame your company 100% when parcels go missing instead of blaming the carrier they picked (like Royal Mail), and ignores huge postcode-level driver reliability swings (such as Evri/Hermes depending on whether the local driver is off sick).
- **PROOF:** Rory Sutherland on The Diary Of A CEO Clips ('Ad Expert Reveals The Worst Mistakes In Marketing'), explaining Royal Mail blame attribution versus forced-courier blame and Evri (formerly Hermes) driver quality swings across postcode districts. ([source](https://www.youtube.com/watch?v=-g4mTQuaBrI))

### `MKT-100` — b2b_saas_gtm_positioning (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT apply a sales-led enterprise positioning and messaging playbook directly to a growth-stage product-led growth (PLG) SaaS motion.
- **WHEN:** When diagnosing and fixing positioning or messaging bottlenecks at a smaller growth-stage B2B SaaS company running a self-serve PLG funnel.
- **WHY:** Solving positioning and messaging problems differs fundamentally depending on whether the company is sales-led or product-led, so importing enterprise sales-led tactics breaks self-serve conversion and growth levers.
- **PROOF:** Gia Laudi (Forget The Funnel) and April Dunford contrasting their practices on 'Positioning vs. Messaging: The Costly Mistake SaaS Founders Keep Making', noting that sales-led B2B tech vs. smaller PLG SaaS motions fundamentally change how positioning and messaging issues are solved. ([source](https://www.youtube.com/watch?v=64BfRPcSN9M))

### `MKT-103` — b2b_channel_scaling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT keep splitting marketing spend across side channels once you discover one acquisition channel that measurably works.
- **WHEN:** When a B2B tech marketing team identifies a single channel that is actively generating qualified business.
- **WHY:** Continuing to fund distracting experiments starves the proven growth engine; failing to stop everything else and triple down leaves high-ROI demand untapped before the channel is exhausted.
- **PROOF:** April Dunford on DER AKTIONÄR TV advising B2B teams that once they find one channel that works, they must stop everything else and triple down on that channel until it is exhausted. ([source](https://www.youtube.com/watch?v=_-cbLfVDSVA))

### `MKT-107` — b2b_positioning_vs_messaging (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat positioning as synonymous with messaging or taglines, or write copy before locking down positioning as the upstream input.
- **WHEN:** When founders or marketing teams try to fix stagnant B2B growth by rewriting website headlines, taglines, or sales copy.
- **WHY:** Messaging and taglines are downstream outputs built on top of positioning; rewriting surface copy without first establishing the positioning foundation yields hollow claims that fail to differentiate the product.
- **PROOF:** April Dunford on The Knowledge Project Podcast (and with Gia Laudi on Forget The Funnel) explaining that messaging and taglines are downstream outputs we do after positioning, which is the foundational input of the marketing and sales house. ([source](https://www.youtube.com/watch?v=vM_1G1LCotU))

### `MKT-108` — b2b_positioning_vs_branding (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT conflate positioning and branding under the hybrid label 'brand positioning' when setting B2B product strategy.
- **WHEN:** When tech founders and marketers scope a positioning initiative for a B2B software product.
- **WHY:** Positioning defines how a product is best at delivering specific value to target buyers, whereas branding is a separate discipline; merging them blurs product context-setting into generic brand identity work.
- **PROOF:** April Dunford on The Knowledge Project Podcast calling 'brand positioning' her personal pet peeve because positioning and branding are completely separate disciplines. ([source](https://www.youtube.com/watch?v=vM_1G1LCotU))

### `MKT-113` — competitive_messaging_intelligence (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT reactively copy or counter a competitor's new marketing campaign based solely on seeing their public messaging changes.
- **WHEN:** When a rival B2B vendor launches a loud campaign or rewrites its positioning across ads and landing pages.
- **WHY:** Most B2B marketing campaigns fail to resonate, so reacting to unvalidated messaging wastes resources; only seeing that competitor suddenly appear in live sales deals proves their message is actually working.
- **PROOF:** April Dunford on Bulldozer noting there is 'a lot of bad marketing out there' and advising teams to watch whether competitors suddenly start showing up in live sales deals rather than reacting to campaigns alone. ([source](https://www.youtube.com/watch?v=SHB2Ols_YdY))

### `MKT-114` — paid_acquisition_roas_measurement (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT run branding ad campaigns or evaluate paid channels by platform vanity metrics without tracking downstream ROAS and visitor country-of-origin.
- **WHEN:** When allocating paid media budgets on Google Ads, YouTube, or LinkedIn and choosing between Direct Response and brand-awareness measurement.
- **WHY:** Without Direct Response ROAS accountability tying clicks to real leads or sales, ad networks can route traffic from the wrong countries while inflating vanity metrics, masking total budget waste behind healthy-looking dashboard numbers.
- **PROOF:** HN thread "Ad Fraud on LinkedIn" (Veteran 35mm), contrasting Direct Response solar-installer lead-gen campaigns (which halt spend when ROAS drops) against branding campaigns that miss wrong-country Google traffic. ([source](https://news.ycombinator.com/item?id=24407432))

### `MKT-115` — display_network_placement_control (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave third-party Audience Network or Display Network placements enabled when buying ads on Google or Facebook if you expect Owned-and-Operated (O&O) inventory quality.
- **WHEN:** When configuring display or video campaigns on Google Ads/AdMob or Facebook Ads where both O&O properties and third-party publisher networks are available.
- **WHY:** Third-party display and audience networks bundle unvetted external apps and sites—including Android apps running hidden in-banner video ad fraud—causing spend to flow outside O&O properties where fraud and hidden placements proliferate.
- **PROOF:** HN thread "Ad Fraud Scheme Drained Users’ Batteries By Running Hidden Video Ads In Android" (Veterans product50 and radium3d) on separating Google/Facebook O&O inventory from third-party display and audience networks. ([source](https://news.ycombinator.com/item?id=19459604))

### `MKT-116` — adtech_video_delivery_architecture (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT serve mobile video ads inside arbitrary third-party webviews and untrusted JavaScript wrappers when native VAST/JSON delivery from verifiable publishers is feasible.
- **WHEN:** When designing or buying mobile in-app video ad formats across third-party Android or iOS publisher SDKs.
- **WHY:** Executing untrusted webviews and JavaScript bloat inside banner slots lets malicious apps secretly play hidden video ads in the background, draining user device batteries and stealing advertiser video budgets without genuine human views.
- **PROOF:** HN thread "Ad Fraud Scheme Drained Users’ Batteries By Running Hidden Video Ads In Android" (Veteran dillondoyle), advocating native VAST/JSON video delivery with trusted publishers instead of webviews and JS bloat. ([source](https://news.ycombinator.com/item?id=19459604))

### `MKT-120` — dark_social_retargeting_attribution (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely solely on on-page share-button JavaScript click events to attribute viral shares or build Facebook retargeting audiences of sharers.
- **WHEN:** When building viral-loop attribution or retargeting custom audiences for content, ecommerce, or lead-gen sites where users copy-paste URLs or share via messaging apps.
- **WHY:** Users frequently copy URLs directly from the browser location bar or share via iMessage, Telegram, Skype, or Gmail, bypassing on-page share-button listeners completely; unless you rewrite the location-bar URL to a unique trackable ID paired with the Facebook pixel extern_id (and inspect link-preview crawlers), dark-social sharers remain invisible.
- **PROOF:** HN thread "How a Massive Ad Fraud Scheme Exploited Android Phones to Steal Millions" (Veterans downandout and DeGi), detailing JS location-bar URL rewriting, link-preview crawler tracking, and retroactive Facebook pixel extern_id custom audiences. ([source](https://news.ycombinator.com/item?id=18285275))

### `MKT-121` — paid_vs_organic_attribution (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat share-tree retargeting or conversion attribution graphs as proof of paid-ad causality when organic traffic makes up a substantial share of visits.
- **WHEN:** When analyzing multi-touch share graphs or retargeting lift on properties that receive meaningful organic search, direct, or word-of-mouth traffic.
- **WHY:** Attribution graphs track correlation across unique query-parameter parent IDs; unless organic baseline traffic is near zero or isolated in a controlled test, organic users who would have shared or converted anyway get misattributed to paid retargeting.
- **PROOF:** HN thread "How a Massive Ad Fraud Scheme Exploited Android Phones to Steal Millions" (Veteran DeGi), noting that correlation vs. causality only ceases to confound share-graph attribution when organic traffic is close to zero. ([source](https://news.ycombinator.com/item?id=18285275))

### `MKT-122` — rtb_exchange_fraud_filtering (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT buy programmatic display inventory across non-AdX ad exchanges without running your own independent traffic-quality and click/conversion filters.
- **WHEN:** When expanding programmatic RTB ad buying beyond Google AdX onto third-party ad exchanges.
- **WHY:** Third-party exchanges often fail to scrub invalid traffic before delivery; practitioners running identical detection filters across exchanges see significant traffic rejected on other exchanges that Google AdX already filters upstream.
- **PROOF:** HN thread "Inside Google's Secret War Against Ad Fraud" (Veteran sprw121), reporting that identical fraud filters trigger heavily on other exchanges while rarely triggering on AdX due to Google's upstream filtering. ([source](https://news.ycombinator.com/item?id=9628967))

### `MKT-124` — search_vs_display_monetization (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT sell user behavioral data to targeting brokers or trade search-ad economics for display-ad monetization expecting comparable revenue.
- **WHEN:** When evaluating publisher or search-engine monetization strategies and considering offers from third-party data-targeting buyers.
- **WHY:** Search ads command roughly 25x the value of display ads; third-party targeting companies typically offer less than 1% of search-ad revenue, making user-data resale financially negligible compared to core search monetization.
- **PROOF:** HN thread "Inside Google's Secret War Against Ad Fraud" (Veteran greglindahl, Blekko), stating search ads are worth 25x display ads and targeting brokers offered Blekko less than 1% of its search revenue for user info. ([source](https://news.ycombinator.com/item?id=9628967))

### `MKT-125` — search_ads_personalization_roi (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT expect personal demographic or behavioral profiling to deliver the same performance boost to search ads that it provides to display ads.
- **WHEN:** When allocating data-engineering or audience-targeting budget between intent-driven search advertising and display advertising.
- **WHY:** Search queries already express explicit real-time user intent, so adding personal user info yields minimal incremental lift, whereas display ads lack query intent and rely heavily on personal targeting data to perform.
- **PROOF:** HN thread "Inside Google's Secret War Against Ad Fraud" (Veteran greglindahl, Blekko), explaining from search-engine monetization experience that display ads get a significant boost from personal info while search ads do not. ([source](https://news.ycombinator.com/item?id=9628967))

### `MKT-127` — direct_response_value_pricing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER charge per hour for direct response copywriting deliverables such as sales pages, landing pages, email sequences, or ad copy.
- **WHEN:** When scoping and pricing conversion-focused direct response copywriting projects tied directly to client revenue.
- **WHY:** Hourly billing caps your earnings by hours worked instead of company size and revenue impact, leaving tens of thousands of dollars uncaptured whenever you write for higher-traffic or higher-ticket offers.
- **PROOF:** FreelanceClients ('The Pricing Mistake Costing Copywriters $100,000/year') shows that value-pricing at 10% of probability-weighted revenue lift yields $6,000 on a $2,000 course and $15,000 on a $5,000 course for identical copywriting effort. ([source](https://www.youtube.com/watch?v=7cbLpM4GLv0))

### `MKT-128` — content_writing_pricing_models (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT charge per word when pricing long-form content writing deliverables such as blog posts, articles, or white papers.
- **WHEN:** When structuring pricing for SEO articles, blog posts, case studies, or white papers where reader retention matters.
- **WHY:** Per-word billing creates a perverse financial incentive to pad copy with fluff and verbosity, directly degrading conciseness and reader retention in order to inflate your paycheck.
- **PROOF:** FreelanceClients ('The Pricing Mistake Costing Copywriters $100,000/year') warns that per-word billing forces writers to choose between conciseness for reader retention and bloating word count for a higher paycheck. ([source](https://www.youtube.com/watch?v=7cbLpM4GLv0))

### `MKT-129` — content_writing_pricing_models (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER bill content writing clients strictly by tracked hours instead of quoting a fixed project or package price calculated from estimated hours.
- **WHEN:** When quoting single blog posts or recurring content deliverables where you want to scale client volume and efficiency.
- **WHY:** Charging by tracked hours rewards dragging out a single blog post for three extra hours just to earn a few tens of dollars more, blocking you from taking on additional clients and scaling income.
- **PROOF:** FreelanceClients ('The Pricing Mistake Costing Copywriters $100,000/year') recommends estimating hours internally (e.g., 5 hours × $100/hr minus a 10% package discount = $450/blog post) rather than billing tracked hours. ([source](https://www.youtube.com/watch?v=7cbLpM4GLv0))

### `MKT-130` — copywriting_service_positioning (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT pitch direct-response revenue-lift pricing on passive content assets, or accept commodity content rates for direct-response copy.
- **WHEN:** When separating direct-response conversion projects (sales pages, VSLs, emails) from authority/SEO content projects (blogs, white papers).
- **WHY:** Business owners struggle to tie passive blog or white-paper deliverables to immediate revenue and resist ROI pricing, while applying flat content rates to direct-response copy destroys uncapped revenue-linked upside.
- **PROOF:** FreelanceClients ('The Pricing Mistake Costing Copywriters $100,000/year') distinguishes immediately trackable direct-response copy (e.g., email sequences generating $50,000 in sales) from passive content assets facing niche rate caps. ([source](https://www.youtube.com/watch?v=7cbLpM4GLv0))

### `MKT-131` — direct_response_value_pricing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a fixed or 100% success probability when quoting value-based direct-response copy fees without discounting for baseline page conversion rate and traffic quality.
- **WHEN:** When applying the 10% × projected added revenue × success probability pricing formula during client discovery.
- **WHY:** Applying an inflated probability to an already proven, above-market sales page overstates expected lift and breaks deal credibility, while using a conservative probability on a broken 0.3% page underprices easy wins.
- **PROOF:** FreelanceClients ('The Pricing Mistake Costing Copywriters $100,000/year') adjusts probability to 70%–80% when fixing a broken 0.3% AI-written page, versus 40%–50% on an already strong, above-average sales page. ([source](https://www.youtube.com/watch?v=7cbLpM4GLv0))

### `MKT-132` — copywriting_client_selection (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER build a direct-response copywriting practice around broke, zero-revenue clients instead of established businesses with existing traffic and higher-ticket offers.
- **WHEN:** When prospecting and qualifying clients for direct-response sales pages, funnels, or email conversion projects.
- **WHY:** Without existing monthly visitor volume and meaningful product prices, even strong conversion-rate improvements yield tiny dollar gains, trapping you in low-fee work for the exact same effort.
- **PROOF:** FreelanceClients ('The Pricing Mistake Costing Copywriters $100,000/year') demonstrates that moving from a $2,000 to a $5,000 course with 5,000 monthly visitors raises projected added revenue from $100,000 to $250,000 and your fee from $6,000 to $15,000. ([source](https://www.youtube.com/watch?v=7cbLpM4GLv0))

### `MKT-138` — brand_vs_direct_response_strategy (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely solely on perpetual 'deposit goodwill, extract via ask' direct-response cycles if your goal is building massive, compounding enterprise wealth.
- **WHEN:** When designing multi-year customer acquisition and monetization architecture beyond short-term cashflow campaigns.
- **WHY:** Every direct-response ask depletes relationship equity back toward zero, forcing continuous ad spend to re-deposit goodwill while buyers grow wise to and fatigued by the transparent give-ask extraction loop.
- **PROOF:** Alex Hormozi ('Why direct response marketers get rich...not wealthy') explains that goodwill compounds faster than revenue, noting that enormous consumer companies rely on brand reinforcement rather than constant 'jab, right hook' direct-response extraction. ([source](https://www.youtube.com/watch?v=Ec41cSp_tWc))

### `MKT-139` — marketing_attribution_time_horizon (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT evaluate or dismiss brand-building marketing using immediate, single-campaign direct-response ROAS time horizons.
- **WHEN:** When deciding budget allocation between story/values brand campaigns and immediate-conversion direct-response ads.
- **WHY:** Brand campaigns reinforce values over months or years to unlock effortless high-margin purchases without discount bundles or continuity upsells; judging them on day-one ROAS prematurely kills compounding equity.
- **PROOF:** Alex Hormozi ('Why direct response marketers get rich...not wealthy') admits he early on thought branding companies were 'idiots' until learning the difference is measurement time horizon—contrasting meme-shirt upsell funnels against selling a $100 branded t-shirt after a year of values storytelling. ([source](https://www.youtube.com/watch?v=Ec41cSp_tWc))

### `MKT-144` — ad_creative_iteration (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT retire or rewrite a winning ad headline or hook out of internal boredom before a head-to-head split test actually beats it.
- **WHEN:** Managing live paid ad campaigns that have already found a high-converting control hook or headline.
- **WHY:** Replacing a proven control with an untested variant destroys the 2x–5x CTR multiplier carrying the funnel; veterans reuse winning hooks "to death" as wrapping paper for the same offer until a challenger demonstrably outperforms the control.
- **PROOF:** Alex Hormozi ("14 Years of Marketing Advice in 35 Minutes") noting that veteran advertisers "keep using [a winning hook] to death and try and beat it" rather than abandoning proven controls. ([source](https://www.youtube.com/watch?v=JDR-R--4HhM))

### `MKT-150` — awareness_stage_sequencing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT pitch direct product offers or product comparisons to completely unaware or problem-aware prospects before hooking them at their current awareness level.
- **WHEN:** Structuring ad angles and funnel entry points across cold, warm, and retargeting traffic.
- **WHY:** Prospects only convert when messaging matches the five awareness rungs (unaware, problem, solution, product, most aware); pitching a product offer to an unaware buyer skips the curiosity hook or pain validation needed to earn attention, collapsing click-through and opt-in rates.
- **PROOF:** Alex Hormozi ("14 Years of Marketing Advice in 35 Minutes") mapping distinct copy hooks across awareness levels, from curiosity for unaware traffic and "pee more than two times at night" for problem-aware traffic up to direct offers only for most-aware traffic. ([source](https://www.youtube.com/watch?v=JDR-R--4HhM))

### `MKT-152` — funnel_micro_conversion_copy (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER ask the prospect to commit to multiple downstream steps or the final sale inside an upstream piece of copy instead of selling only the single next micro-step.
- **WHEN:** Writing sequential funnel assets where copy feeds into a click, landing page opt-in, and subsequent attendance or sales call.
- **WHY:** A prospect cannot execute nine steps at once, and introducing future commitments prematurely creates decision overload—causing a confused mind to neither click nor buy instead of letting each asset sell only the immediate next step (line -> click -> opt-in -> show up).
- **PROOF:** Alex Hormozi ("14 Years of Marketing Advice in 35 Minutes") laying out the single-step chain where every line sells reading the next line, the ad sells the click, and the landing page headline sells the opt-in. ([source](https://www.youtube.com/watch?v=JDR-R--4HhM))

### `MKT-153` — direct_response_big_idea (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER cram multiple competing angles, hooks, or selling propositions into a single ad or sales letter ("tossed salad copy") hoping at least one will resonate.
- **WHEN:** Architecting the core persuasion thesis for a sales letter, VSL, or high-converting landing page.
- **WHY:** Jumbled multi-angle copy dilutes focus, confuses the prospect, and fails to anchor a memorable core thesis; across Agora Publishing's top 100 offers of all time, 91 centered around a single unified Big Idea rather than a buffet of competing claims.
- **PROOF:** Alex Hormozi ("The Copy Rule I Learned From The Best Copywriter I Know") recounting Michael Masterson's Rule of One from Great Leads and Agora Publishing's $1B+/yr data showing 91 of their top 100 offers centered on one concept. ([source](https://www.youtube.com/watch?v=OyGKFhTf0go))

### `MKT-155` — usp_validation_criteria (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT greenlight a campaign's central USP or Big Idea unless it simultaneously passes all three filters: immediately easy to understand, believable, and counterintuitive/unique.
- **WHEN:** Selecting the single core proposition ("tip of the spear") before writing a sales message or scaling an acquisition campaign.
- **WHY:** If the single idea is hard to grasp, prospects bounce; if it is unbelievable, skepticism kills conversion; and if it is obvious rather than counterintuitive and unique, it fails to stand out—leaving a one-idea campaign with no backup angle to fall back on.
- **PROOF:** Alex Hormozi ("The Copy Rule I Learned From The Best Copywriter I Know") detailing Michael Masterson's three-part gate for a Rule-of-One concept ("easy to understand, easy to believe, and interesting/unique/counterintuitive"). ([source](https://www.youtube.com/watch?v=OyGKFhTf0go))

### `MKT-157` — high_ticket_offer_positioning (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT pitch busy wealthy founders on wading through generic business advice or drawn-out educational programs instead of your exact operating systems.
- **WHEN:** Positioning and writing copy for high-end B2B coaching, consulting, or transformation offers aimed at experienced entrepreneurs.
- **WHY:** High-value founders already know generic principles and prize rapid transformation; forcing them to sift through long foundational curricula destroys offer appeal compared to handing them the exact turnkey systems that produced the practitioner's results.
- **PROOF:** Amanda Catarzi Hengst (Cash Flow Copy) contrasting failed generic long-program pitches against high-end business coaching positioned around giving entrepreneurs the exact systems that created success. ([source](https://www.youtube.com/watch?v=PLvUbpc8FMw))

### `MKT-165` — ad_to_landing_page_congruence (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT route traffic from multiple demographic- or promise-specific ads into a single one-size-fits-all landing page.
- **WHEN:** Running paid social ad campaigns split across distinct audiences (such as men vs. women, or 25-year-old vs. 55-year-old women) or distinct headline promises.
- **WHY:** When the destination page fails to mirror the exact offer, benefit framing, tone, and visual look of the clicked ad—or speaks to a 55-year-old buyer the same way as a 25-year-old—prospects experience cognitive friction and bounce instead of converting.
- **PROOF:** Alex Hormozi on post-click funnel congruence: stressing that good marketers beat mediocre ones by building separate congruent funnels (e.g., men vs. women, older women vs. younger women) matching the ad's exact offer and benefits. ([source](https://www.youtube.com/watch?v=kGfzLjPNsBU))

### `MKT-170` — podcast_dai_attribution_repricing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER price baked-in host-read podcast sponsorships off historical download averages without separating unplayed auto-downloads from verified DAI human impressions.
- **WHEN:** Selling direct-response or performance-tracked podcast sponsorships across baked-in host-read episodes versus dynamic ad insertion (DAI).
- **WHY:** Unplayed background downloads simultaneously inflate the denominator of conversion tracking (depressing apparent ROAS and causing direct-response sponsors to churn) and expose baked-in inventory to overnight rate-card baseline collapses when client apps purge ghost downloads.
- **PROOF:** Post-iOS 17 pruning eliminated unplayed phantom impressions, cutting baked-in rate-card download baselines by 10%-30%+ while raising verified DAI attribution conversion rates because direct-response clicks and purchases were no longer divided by ghost downloads (Podscribe; Pristine Podcasts). ([source](https://pristinepodcasts.com/blog/dynamic-ad-insertion-explained))

### `MKT-172` — newsletter_recommendation_list_bloat (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER import unpruned cross-recommendation newsletter subscribers onto a per-subscriber SaaS ESP or rely on passive auto-opt-ins for list scale.
- **WHEN:** Scaling a free newsletter through one-click cross-publication recommendations or migrating subscriber lists between revenue-share and seat-tiered ESPs.
- **WHY:** Mailbox providers score domain reputation by active open/click ratios rather than raw list size, so passive ghost subscribers poison primary-inbox placement while simultaneously inflating per-subscriber ESP SaaS bills once you leave a free-list host.
- **PROOF:** Passive cross-recommendation sign-ups create "ghost" subscribers that depress engagement and push mail into Gmail Promotions/Spam; migrating an unpruned list off Substack's 0%-free-tier model onto per-subscriber ESPs like Ghost Pro triggers punitive monthly SaaS tier jumps for non-converting readers (Focaly; WriteStack). ([source](https://focaly.agency/guides/substack-vs-beehiiv-vs-ghost/))

### `MKT-173` — podcast_exclusivity_funnel_collapse (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT lock acquired or high-guarantee podcasts behind walled-garden platform exclusivity or subscription paywalls when growth depends on open-RSS discovery.
- **WHEN:** Deploying platform-exclusive distribution or paywalls across narrative audio networks carrying heavy M&A overhead or minimum talent guarantees.
- **WHY:** Removing shows from open RSS severs cross-app sharing, third-party player discovery, and programmatic ad scale simultaneously, compressing ad-supported reach far below the fixed production costs and multi-million-dollar talent guarantees locked into acquisition models.
- **PROOF:** After paying ~€300M/$343M for Gimlet and buying Parcast, Spotify saw exclusivity shrink listener funnels and ad ROI, dissolving both studios in mid-2023 alongside ~€74M in 2023 lease impairments (Form 20-F) and terminating Archewell Audio's ~$20M deal (Defector; Forbes; Spotify Form 20-F). ([source](https://defector.com/gimlet-medias-story-was-always-going-to-end-like-this))

### `MKT-174` — newsletter_conversion_rate_overestimation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT underwrite paid newsletter subscriber acquisition assuming the 5%-10% free-to-paid conversion benchmarks touted by creator platforms.
- **WHEN:** Budgeting paid ads, sponsorships, or cross-promotions to grow a free newsletter list intended to monetize via paid tiers.
- **WHY:** Assuming 5%-10% conversion when empirical medians sit at 0.8%-3% overstates expected LTV per free lead by 3x-5x, driving real CAC payback beyond subscriber retention half-life and burning cash on unmonetizable free-list growth.
- **PROOF:** Independent analyses of Substack publications show median free-to-paid conversion rates sit at 0.8%-3%, well below the platform's promoted 5%-10% rule of thumb that even major writers like Casey Newton (~5%) struggled to sustain (NarraReach; Substack). ([source](https://www.narrareach.com/blog/substack-paid-conversion-rate))

### `MKT-175` — replenishment_stockpile_guilt_churn (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER default physical consumable replenishment subscriptions to a rigid 30-day shipping cadence that outpaces real-world usage rates
- **WHEN:** Selling recurring razor, supplement, coffee, or household consumable auto-replenishment subscriptions
- **WHY:** Unlike SaaS licenses that remain invisible when unused, excess physical boxes accumulate visibly in drawers and pantries, turning every new shipment into a tangible guilt trigger that prompts hard subscription cancellation rather than cadence adjustment.
- **PROOF:** Replenishment data across Dollar Shave Club (razors), coffee (~20% cycle churn), and supplements (45-60 day real consumption vs 30-day ship cycles) shows 'too much product / piling up' ranks ahead of price as the top cancellation driver, forcing Dollar Shave Club into Target/Walmart retail. ([source](https://newsletter.retentionx.com/p/your-subscription-is-too-fast))

### `MKT-182` — meta_search_cpc_ltv_erosion (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on Google-driven B2C performance marketing at >45% of revenue when regulatory data-sharing or parity bans let suppliers hijack repeat LTV
- **WHEN:** Scaling a consumer OTA above regulatory thresholds or competing in commoditized hotel distribution reliant on paid search
- **WHY:** If unit economics require multiple repeat bookings to amortize a 30%–52% initial Google CAC, any rule or supplier loyalty tactic that diverts the second stay to direct channels strands the OTA as an unprofitable top-of-funnel lead generator for hotels.
- **PROOF:** Expedia's FY2022 10-K disclosed $6.100B selling and marketing (52.3% of $11.7B total revenue, including $5.428B direct traffic-gen costs); post-DMA analysis shows Booking.com's gatekeeper data-sharing and parity bans let hotels convert OTA-acquired guests into direct repeat bookings while Booking bears the Google CPC acquisition cost. ([source](https://whiteskyhospitality.com/the-backdoor-conquest-how-expedia-is-breaking-booking-coms-european-monopoly/))

### `MKT-186` — visual_brand_equity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER strip a CPG flagship's primary peripheral-vision visual anchor and brand typography simultaneously during a packaging overhaul.
- **WHEN:** When redesigning retail packaging for a high-frequency grocery staple purchased under seconds-long shelf scanning.
- **WHY:** Shoppers navigate crowded aisles via pre-attentive pattern matching (iconic silhouette, color block, wordmark orientation) rather than reading copy; erasing those cues causes loyal buyers to miss the SKU or mistake it for a generic private label.
- **PROOF:** In January 2009, Tropicana spent $35M with Arnell Group to replace its iconic orange-with-straw graphic and horizontal logo on Pure Premium cartons with a glass of juice and vertical text; sales dropped 20% (~$30M-$35M lost in weeks, >$50M total loss), forcing reversal after 46 days on February 23, 2009. ([source](https://www.thebrandingjournal.com/2015/05/what-to-learn-from-tropicanas-packaging-redesign-failure/))

### `MKT-188` — master_brand_dilution (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER strip a high-prestige anchor brand from a product name to accommodate lower-tier catalog breadth under a generic umbrella label.
- **WHEN:** When merging a prestige, trust-anchored flagship service with mass-market or unscripted content libraries.
- **WHY:** Subscribers anchor willingness-to-pay and low churn on the master brand's quality guarantee; replacing it with an undifferentiated generic name discards decades of cultural halo and forces expensive re-education.
- **PROOF:** Warner Bros. Discovery dropped "HBO" from HBO Max to launch "Max" in May 2023 to fold in Discovery+ reality shows; after consumer confusion and evidence that HBO prestige remained the primary retention anchor, WBD reversed course in May 2025 to restore the "HBO Max" name. ([source](https://www.theguardian.com/media/2025/may/14/hbo-max-warner-bros-discovery))

### `MKT-145` — hook_research_and_modeling (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT brainstorm ad headlines in a vacuum or copy only direct niche competitors instead of mining proven first-3-second hooks from organic feeds and unrelated industries.
- **WHEN:** Developing new ad hooks or creative angles for paid campaigns in a competitive or saturated vertical.
- **WHY:** In-category competitors converge on identical tired phrasing that triggers banner blindness, whereas high-performing organic videos and cross-industry ads (e.g., travel or weight-loss hooks adapted to business) already have field-tested 3-second visual and verbal stopping power.
- **PROOF:** Alex Hormozi ("14 Years of Marketing Advice in 35 Minutes") detailing his workflow of inspecting the first 3 seconds (visuals, verbal hook, background) of organic posts and cross-vertical travel or weight-loss ads. ([source](https://www.youtube.com/watch?v=JDR-R--4HhM))

### `MKT-147` — audience_qualification_copy (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER write ad callouts that only state who you want without explicitly calling out who the offer is NOT for (including concrete floors like revenue or problem size).
- **WHEN:** Writing top-of-funnel ad hooks or landing page qualifiers for high-ticket services, coaching, or specialized transformation offers.
- **WHY:** Omitting negative qualifiers floods your funnel with low-fit leads who waste sales capacity and fail to convert, while forfeiting the polarizing authority signal that pulls qualified buyers (e.g., >$250k–$1M/yr owners or >30 lb weight-loss seekers) closer.
- **PROOF:** Alex Hormozi ("14 Years of Marketing Advice in 35 Minutes") demonstrating explicit negative callouts like telling businesses under $250k/$500k/$1M to stick to free content or targeting only people trying to lose over 30 lbs. ([source](https://www.youtube.com/watch?v=JDR-R--4HhM))

### `MKT-159` — direct_response_ad_headlines (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT omit the upfront duration (e.g., 21-day, 28-day, 6-week) or replace concrete observable outcomes with vague concepts in banner headlines.
- **WHEN:** Writing ad banner headlines for time-bound fitness, B2C, or promotional lead-generation campaigns on social platforms.
- **WHY:** Prospects evaluate ads by the implied time commitment and tangible outcome; without the three-part sequence (duration + concrete result like "drop two belt notches" or "little black dress" + power word like Challenge/Blueprint/Accelerator), clicks stall.
- **PROOF:** Alex Hormozi reviewing underperforming gym-owner ads and detailing the 3-part headline formula used across Gym Launch promotions (e.g., "28-Day Skinny Friend Transformation", "6-Week Six-Pack"). ([source](https://www.youtube.com/watch?v=kGfzLjPNsBU))

### `MKT-160` — ad_headline_guarantee_framing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT confuse a duration-plus-result ad title (such as "28-Day Drop Two Belt Notches") with making an explicit outcome guarantee in the headline.
- **WHEN:** Drafting promotional ad titles that pair a specific timeframe with a measurable or visual transformation benefit.
- **WHY:** Treating the headline title as a legal or compliance guarantee causes marketers either to strip out compelling timeframe-and-outcome specificity out of caution or to overpromise explicit guarantees that trigger ad-platform or fulfillment problems.
- **PROOF:** Alex Hormozi on gym ad headlines ("28 day drop two belt notches"): clarifying that naming the timeframe and result is the advertisement's title, not a guarantee. ([source](https://www.youtube.com/watch?v=kGfzLjPNsBU))

### `MKT-161` — ad_creative_headline_decoupling (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT force the ad image or video creative to literally match the banner headline wording, and DO NOT put the explanatory subhead onto the banner image.
- **WHEN:** Designing social ad banners alongside visual creative (e.g., sweaty selfies, group workouts, food photos, or selfie pitch videos) and primary ad text.
- **WHY:** Cramming the subhead onto the banner creates word-heavy clutter that kills visual stopping power, while forcing literal creative-to-headline parity wastes production effort when the creative's only job is stopping the scroll while the body-copy subhead bridges back to the headline.
- **PROOF:** Alex Hormozi on Facebook ad structure: stating that headline and creative do not need to be connected, while warning never to put the subheadline inside the banner because it is too many words. ([source](https://www.youtube.com/watch?v=kGfzLjPNsBU))

### `MKT-163` — b2b_ad_lead_qualification (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER write ad callout copy that states who the offer is for without also explicitly declaring who the offer is NOT for.
- **WHEN:** Writing the first two lines of primary ad copy for B2B or high-ticket lead-generation campaigns where lead quality drives retention.
- **WHY:** Omitting explicit disqualifiers attracts low-LTV, high-churn buyers who inflate ad-click volume but fail in fulfillment; pairing inclusion with sharp exclusion (e.g., "no personal trainers, only gym owners with 25+ clients and a signed lease") increases click quality and retention.
- **PROOF:** Alex Hormozi on Gym Launch ad data analysis: finding that full-time gym owners with 25+ clients and a signed lease stayed longest and generated the most revenue, leading them to explicitly say "no personal trainers" in ad copy. ([source](https://www.youtube.com/watch?v=kGfzLjPNsBU))

### `MKT-166` — ad_copy_subhead_bridging (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT jump straight from demographic callout lines into your core pitch without a subhead lead-in anchored directly to the headline's middle benefit word.
- **WHEN:** Structuring Facebook ad primary copy underneath a short 3-part banner headline (duration + benefit + power word).
- **WHY:** Readers who stop for the banner headline (e.g., "28-Day Skinny Friend" or "Lose Two Notches") immediately wonder how it applies to them; without a body-copy lead-in tying directly back to that benefit ("wouldn't it be nice to be the skinny friend for once?"), curiosity drops before the offer pitch lands.
- **PROOF:** Alex Hormozi walking through Facebook ad copy flow: showing how the subhead lead-in in the primary text must tie back to the middle benefit term of the banner headline before transitioning into normal copy. ([source](https://www.youtube.com/watch?v=kGfzLjPNsBU))

### `MKT-167` — dunning_first_notice_backfire (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT fire an immediate "payment failed" email on the first soft-decline attempt before silent card retries run their course
- **WHEN:** Low-to-mid-ticket consumer subscriptions experiencing temporary soft declines (insufficient funds, do-not-honor) where silent processor retries are active
- **WHY:** Alerting a passive subscriber on attempt one wakes them up to a billing friction point and converts an unconscious automatic renewal into a deliberate cancel-or-pause decision before payday-aligned silent retries can collect the balance.
- **PROOF:** YOCTO 2026 benchmark: 14% (1 in 7) of failed renewals end with the subscriber actively pausing or cancelling before retries finish—half of them immediately at the first notice—even though 57% of recovered payments succeed by retry 3, 82% by retry 6, and 68% of insufficient-funds failures pay via plain retry. ([source](https://yocto.agency/involuntary-churn-benchmarks/))

### `MKT-168` — b2b_trained_retry_mismatch (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on Stripe Billing's out-of-the-box Smart Retries and default settings without verifying Card Account Updater, network tokenization, and consumer payday timing
- **WHEN:** B2C consumer subscriptions running on default payment-processor retry models trained predominantly on B2B/enterprise card datasets
- **WHY:** Consumer debit and low-limit cards fail around mid-week cash-flow troughs and card expirations (~33% of cards replaced annually), so B2B-averaged retry caps and unlinked email triggers exhaust attempts before payday and spam users into cancelling.
- **PROOF:** Redux Payments audited 200+ Stripe Billing accounts and found 91% leaking post-Stripe revenue: Stripe caps retries at 8 over 7–14 days (vs. 15+ over 30 days allowed by networks) and leaves B2C recovery at 25%–35% vs. 42% B2B; enabling Card Account Updater alone recovered $10K/month at a $1M MRR SaaS, Knowt (7.5M+ students) recovered +31% more via student cash-flow timing, and a $16M ARR iOS fitness app recovered +27% ($393K). ([source](https://www.reduxpayments.com/blog/involuntary-churn-guide))

### `MKT-179` — brand_bidding_forfeiture (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT run paid search arbitrage on advertiser trademarks or "Brand + coupon/review" (TM+) terms without explicit written whitelist and negative-match proof
- **WHEN:** When operating coupon, deal, or comparison landing pages using Google/Bing Ads arbitrage inside affiliate networks (Awin, Impact, CJ, Rakuten)
- **WHY:** Bidding on brand or TM+ terms drives up the merchant's own brand CPC and double-charges them for existing organic intent; modern affiliate TOS enforce zero-tolerance termination plus retroactive 30-90 day commission forfeiture and balance clawbacks
- **PROOF:** Modern merchant Affiliate TOS enforce immediate termination and forfeiture of all accrued commissions from the preceding 30-90 days—plus post-lock offset/refund clawbacks—upon detected brand or TM+ bidding violations ([source](https://lawyerd.net/blog/affiliate-program-brand-bidding-policies/))

### `MKT-190` — rapid_response_marketing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT anchor a 48-hour rapid-response crisis counter-ad to a celebrity actor whose real-world scandal risk has not been audited.
- **WHEN:** When rushing reactive satire spots onto social channels to flip a negative pop-culture storyline within days.
- **WHY:** Speed-first reactive campaigns tie brand recovery directly to an outside actor's personal conduct; any emerging allegation against that actor forces an immediate scrub that compounds the original crisis narrative.
- **PROOF:** After the December 2021 "And Just Like That..." premiere sent Peloton shares from $46.14 to $38.51, Peloton and Ryan Reynolds' Maximum Effort produced a cheeky counter-ad in under 48 hours starring Chris Noth ("Life's too short not to"), only to pull the ad shortly afterward when Noth became embroiled in real-world controversy (Business Insider; Canadian Cycling Magazine). ([source](https://cyclingmagazine.ca/sections/news/just-like-that-peloton-stock-dump-production-pause/))

## Tier B — Behavioral, Cognitive & Social Mechanics (18)

### `MKT-048` — influencer-category-saturation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT market an anti-status, low-density lifestyle niche through influencer popularity-and-aspiration packages.
- **WHEN:** When a category's original value proposition depends on low crowding and escaping mainstream social-status competition, and influencers monetize it via emotional mass-market aspiration.
- **WHY:** Influencer media optimizes for extracting viewer attention and money through emotional status signaling; that framing attracts waves of imitators seeking popularity rather than the original utility, crowding and commoditizing the niche until its founding appeal collapses.
- **PROOF:** In HN #34103896, [noduerme] (a 10-year 2000s expat) explains how influencers ruined the "digital nomad" niche by selling a popularity-obsessed package, while [mawadev] observes that online hype feeds extract audience time and money by selling emotion divorced from reality. ([source](https://news.ycombinator.com/item?id=34103896))

### `MKT-086` — content_format_attention_strategy (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume consumer attention spans are universally shrinking and force all brand content into uniform short-form clips.
- **WHEN:** When planning content length, channel mix, and creative formats across short-form and long-form media channels.
- **WHY:** Attention is polarizing rather than dwindling—audiences consume rapid info snacks like YouTube Shorts and TikTok while sustaining deep, long-duration concentration on subjects that genuinely interest them, so short-only mandates forfeit high-intent engagement.
- **PROOF:** Rory Sutherland on We Have a Meeting Podcast ('20 Minutes of Rory Sutherland Making You Question Reality [part 1]'), comparing modern attention polarization to ADHD hyperfocus versus the artificial 1955-2005 fixed TV-length norm. ([source](https://www.youtube.com/watch?v=rli_6qU-5b0))

### `MKT-089` — luxury_scarcity_allocation_gating (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT gate flagship or scarce luxury products behind mandatory prerequisite purchases of unwanted filler items.
- **WHEN:** When designing allocation hoops, VIP access requirements, or scarcity rules for high-end collector or luxury goods.
- **WHY:** Forcing affluent, principled buyers to splurge on non-resellable or run-of-the-mill models just to unlock rare items breeds contempt for the purchase process and causes high-profile collectors to walk away from the brand entirely.
- **PROOF:** Rory Sutherland on We Have a Meeting Podcast ('20 Minutes of Rory Sutherland Making You Question Reality [part 1]'), citing Jay Leno's 'Why I Don't Own a Ferrari' refusal to buy Ferraris or French handbag (crocodile Kelly bag) filler prerequisites. ([source](https://www.youtube.com/watch?v=rli_6qU-5b0))

### `MKT-091` — advertising_creative_foundations (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT discard foundational pre-digital advertising principles in favor of modern tech models of how humans rationally decide and act.
- **WHEN:** When training marketers, diagnosing weak persuasion, or designing messaging strategies on modern digital platforms.
- **WHY:** Fanciful tech models describe how humans theoretically ought to decide, whereas classic practitioners uncovered enduring universal truths about how people actually react to communication, causing teams who ignore them to relearn costly lessons.
- **PROOF:** Rory Sutherland on We Have a Meeting Podcast ('This Forgotten Book Is Better Than Harvard Business School'), citing Robert Updegraff's 1916 'Obvious Adams', David Ogilvy, Claude Hopkins, and James Webb Young. ([source](https://www.youtube.com/watch?v=ErlsW9TAFaM))

### `MKT-093` — behavioral_economics_problem_solving (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT default to expensive engineering, hardware, or physical 'stuff' solutions before testing low-cost psychological and framing fixes.
- **WHEN:** When scoping budgets to improve perceived product value, customer happiness, or operational experience.
- **WHY:** Institutional bias toward tangible engineering and high-energy physical interventions overlooks perceptual and placebo-like reframing levers that often achieve comparable or better subjective outcomes at negligible cost and zero material side effects.
- **PROOF:** Rory Sutherland at Thinking Digital Conference ('Behavioural Economics, Humans and Advertising [part 1]'), critiquing institutional bias toward solving problems with stuff, technology, and gadgetry while treating psychological solutions as a last resort. ([source](https://www.youtube.com/watch?v=zUeJoS3cTu8))

### `MKT-105` — b2b_positioning_copy_review (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT evaluate specialized B2B positioning or messaging using the 'grandmother test' of whether a layperson understands it.
- **WHEN:** When reviewing technical or domain-specific positioning and copy for a product sold to specialized B2B buyers.
- **WHY:** Dumbing down specialized positioning so an outside layperson understands it strips out the exact domain signals and value framing that target buyers require, weakening resonance with actual decision-makers.
- **PROOF:** April Dunford on The Knowledge Project Podcast ('Sell Anything with this Trick') explicitly rejecting the 'grandmother test', explaining that specialized products only need to resonate with specialized buyers. ([source](https://www.youtube.com/watch?v=vM_1G1LCotU))

### `MKT-111` — enterprise_deal_indecision_diagnosis (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER diagnose post-verbal-selection buyer ghosting ('no decision') as solely a sales execution failure rather than a positioning failure.
- **WHEN:** When enterprise B2B software deals stall and go silent after the buyer verbally says 'yes, we picked you'.
- **WHY:** When competing products look indistinguishable, buyers lack the confidence that they picked the best fit for their needs, triggering risk-averse indecision that kills the deal even after verbal selection.
- **PROOF:** April Dunford on Bulldozer explaining that enterprise software's worst competitor is winning a verbal 'yes, we picked you' and getting ghosted—caused by positioning failure making all products look the same. ([source](https://www.youtube.com/watch?v=SHB2Ols_YdY))

### `MKT-112` — b2b_investor_vs_buyer_positioning (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT build customer-facing product positioning around investor anxieties about 10-year existential threats like future 'vibe coding'.
- **WHEN:** When crafting B2B positioning and sales narratives while facing VC or investor skepticism about long-term product defensibility.
- **WHY:** Customers spend today's dollars strictly to solve urgent problems they have right now rather than 10-year hypotheticals, so investor-driven positioning misses immediate buyer urgency.
- **PROOF:** April Dunford on Bulldozer contrasting investors worried people will 'vibe code' your product in 10 years against customers who pay today's dollar strictly to solve today's problem. ([source](https://www.youtube.com/watch?v=SHB2Ols_YdY))

### `MKT-118` — adtech_vendor_incentive_alignment (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume adtech networks, exchanges, or intermediaries will self-police and eliminate ad fraud on your behalf.
- **WHEN:** When evaluating fraud-prevention guarantees from adtech vendors or assuming market forces will cleanse fraudulent supply.
- **WHY:** Many adtech intermediaries and publishers depend directly on fraudulent traffic for revenue and face minimal regulatory prosecution; eliminating fraud would put those businesses under, so they lack financial incentive to fix it without external enforcement.
- **PROOF:** HN thread "Ad Fraud Scheme Drained Users’ Batteries By Running Hidden Video Ads In Android" (Veteran manigandham), noting founders of exposed adtech companies would go out of business if fraud were eliminated. ([source](https://news.ycombinator.com/item?id=19459604))

### `MKT-119` — mobile_app_store_aso_compliance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume app store policy enforcement or ranking algorithms will keep policy-violating competitors below compliant apps in store search results.
- **WHEN:** When competing in Google Play store rankings or projecting organic install share against aggressive, ad-heavy competitors.
- **WHY:** Platform owners often prioritize major business partners over end users and leave high-ranking apps with clear policy violations (such as lock-screen ads) outranking honest apps until press or EU regulatory pressure forces removal.
- **PROOF:** HN thread "Popular Google Play store apps are abusing permissions and committing ad fraud" (Veteran yccheok), observing high-ranking Google Play apps placing ads on user lock screens outranking compliant apps. ([source](https://news.ycombinator.com/item?id=19686622))

### `MKT-133` — value_based_commission_structuring (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT demand a revenue-share commission on a client's entire existing asset revenue when optimizing a pre-existing funnel rather than building from zero.
- **WHEN:** When negotiating hybrid upfront-fee plus performance-commission terms on an established sales page, VSL, or landing page.
- **WHY:** Asking for a cut of revenue the business already generated before your involvement triggers immediate owner resistance, whereas taking 5% solely on lift above baseline for 3 months wins buy-in and scales payout from $6,000 to $10,000–$13,000.
- **PROOF:** FreelanceClients ('The Pricing Mistake Costing Copywriters $100,000/year') advises pitching $4,000 upfront plus 5% of revenue generated above current baseline for 3 months on existing pages, reserving full-funnel percentages for zero-to-one builds. ([source](https://www.youtube.com/watch?v=7cbLpM4GLv0))

### `MKT-141` — direct_response_reputation_risk (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT scale aggressive direct-response upsell, bundle, and continuity funnels while ignoring the negative word-of-mouth reputation they generate.
- **WHEN:** When scaling high-pressure direct-response offers reliant on multi-tier quantity upsells, discounts, and recurring continuity pitches.
- **WHY:** Because your brand is whatever other people say about you, relentless extraction without brand-level value alignment breeds hostile word-of-mouth that caps long-term enterprise value and traps you in small-game arbitrage.
- **PROOF:** Alex Hormozi ('Why direct response marketers get rich...not wealthy') warns that across the direct-response community, people 'say terrible things' about aggressive marketers, making that negative reputation their actual brand. ([source](https://www.youtube.com/watch?v=Ec41cSp_tWc))

### `MKT-142` — brand_positioning_compression (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT build your brand positioning around a long declarative mission or value statement instead of 1 to 2 simple category words.
- **WHEN:** Defining the core brand message across content and advertising intended to build long-term market recall.
- **WHY:** Prospects neither care about nor retain multi-sentence mission statements; without a 1–2 word label (e.g., "the real estate guy" or "digital business builder"), the market cannot repeat your identity back and word-of-mouth reinforcement collapses.
- **PROOF:** Alex Hormozi ("Why direct response marketers get rich...not wealthy") on compressing brand recall to one or two words like "digital business builder" rather than a declarative mission statement. ([source](https://www.youtube.com/watch?v=Ec41cSp_tWc))

### `MKT-156` — high_ticket_sophisticated_copywriting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT recycle legacy sales-letter templates, cram benefit bullets, or use obvious manipulation tactics when pitching 7-to-9-figure buyers.
- **WHEN:** Writing high-stakes sales pages or launch copy targeting multi-millionaire, billionaire, or highly sophisticated enterprise prospects.
- **WHY:** Sophisticated buyers immediately spot templated formulas and manufactured hype, failing the core credibility check ("will the reader actually believe this?") and refusing to invest seven figures regardless of how many benefit bullets are stacked.
- **PROOF:** Amanda Catarzi Hengst (Cash Flow Copy) on writing 7-figure+ conversion copy for 8- and 9-figure entrepreneurs, noting they reject pages filled with tired sales-letter formulas and obvious manipulation. ([source](https://www.youtube.com/watch?v=PLvUbpc8FMw))

### `MKT-109` — executive_positioning_facilitation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT use adjacent tech-company examples (such as database case studies) to explain positioning to non-marketing tech CEOs.
- **WHEN:** When teaching positioning principles or facilitating positioning alignment with technical B2B founders who lack marketing backgrounds.
- **WHY:** Technical CEOs immediately reject the analogy on architectural details ('we're not like a database'), derailing the session into product comparisons before they grasp context-setting.
- **PROOF:** April Dunford on The Knowledge Project Podcast recounting how using tech examples with tech CEOs triggered immediate pushback ('we're not like a database'), forcing her to switch to non-tech examples like a Tim Hortons muffin. ([source](https://www.youtube.com/watch?v=vM_1G1LCotU))

### `MKT-148` — copy_audience_focus (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER write "vanilla" mass-appeal ad copy claiming you accept or help all customers in hopes of maximizing your addressable audience.
- **WHEN:** Drafting direct-response ads, VSLs, or landing pages where prospects must self-select and click.
- **WHY:** Trying to speak to everyone dilutes specificity so thoroughly that no individual prospect feels "this is for me"; readers ignore generic broad appeals because people respond only when copy addresses one specific person as if reading their private secrets.
- **PROOF:** Alex Hormozi ("14 Years of Marketing Advice in 35 Minutes") warning against "vanilla" copy that tries to be everything to all people instead of writing strictly to one person so the right buyer self-selects. ([source](https://www.youtube.com/watch?v=JDR-R--4HhM))

### `MKT-149` — visceral_pain_copywriting (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT use abstract "marketingese" or broad category labels (like "are you overweight?" or "make your bar more profitable") instead of concrete sensory scenes from the last 7 days.
- **WHEN:** Writing problem-callout hooks in direct-response ads or landing pages to trigger emotional recognition and action.
- **WHY:** Generic lingo immediately signals "this is ad copy" and triggers mental resistance without emotional activation; specific lived scenes (e.g., getting a rash between your legs walking upstairs, or walking behind a bar that looks like a bomb went off) hit fresh 7-day pain and lower the action threshold.
- **PROOF:** Alex Hormozi ("14 Years of Marketing Advice in 35 Minutes") contrasting "are you overweight?" against inner-thigh rashes on walks, and rewriting a bar consultant's generic copy to "does it look like a bomb went off behind your bar?" ([source](https://www.youtube.com/watch?v=JDR-R--4HhM))

### `MKT-151` — reason_why_conversion_copy (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER present a call-to-action, promotion, or request for the prospect's next step without giving an explicit "because" reason why (ideally tied to urgency or scarcity).
- **WHEN:** Asking prospects to click, opt in, book a call, or act on a limited offer in direct-response copy.
- **WHY:** Unexplained demands trigger skepticism and inaction, whereas even a simple "because" justification measurably raises compliance (as shown in Cialdini's copy-line experiment) and removes friction when anchored to urgency or scarcity.
- **PROOF:** Alex Hormozi ("14 Years of Marketing Advice in 35 Minutes") citing Robert Cialdini's copy-machine line-cutting study (where even "because my cat is back home" boosted compliance) and his "fraternity party planner" rule for always attaching a reason why. ([source](https://www.youtube.com/watch?v=JDR-R--4HhM))
