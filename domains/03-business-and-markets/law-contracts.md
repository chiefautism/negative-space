# Law, Contracts & Corporate Governance (`137` constraints)

> 83(b), IP assignment, Revlon duties, veil piercing, non-competes & clauses  
> Pillar: [Business, Finance, Sales & Law](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (95)

### `LAW-002` — botanical_misbranding_enforcement (`PRIMARY`)
- **DON'T:** Do not treat a wrong-blend botanical swap (e.g., herbal tea packed inside a decaf spice tea tin) as a harmless non-allergen cosmetic defect when undeclared botanicals contradict the labeled ingredient statement.
- **WHEN:** Dispositioning a co-packer or packaging-line SKU mix-up involving multi-ingredient herbal or spiced beverage blends that lack Big-9 major allergens.
- **WHY:** Even absent Big-9 allergens, mispacked botanicals like chicory root, hibiscus, star anise, cloves, and cardamom render the ingredient statement legally false and expose sensitized or medically restricted consumers to unannounced bioactive compounds, forcing a Class II FDA recall.
- **PROOF:** FDA Food Recall (Class II): REPUBLIC OF TEA executed a Class II recall on Decaf Comfort and Joy Holiday Spice Blend tins (UPC 742676401100) because mispacked Cranberry Spice Hibiscus tea introduced undeclared hibiscus, cinnamon, ginger, carob bits, apple bits, sweet blackberry leaves, cardamom seeds, chicory root, pepper, cloves, cranberry bits, and star anise. ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=))

### `LAW-003` — color_additive_declaration_verification (`PRIMARY`)
- **DON'T:** Do NOT accept overseas supplier ingredient translations on dyed snack foods without verifying exact Colour Index (CI) numbers against US color-additive regulations, as undeclared banned dyes slip through into retail bags.
- **WHEN:** Onboarding imported colored snack SKUs where retail US packaging is printed from supplier-provided ingredient lists.
- **WHY:** Overseas suppliers frequently omit or generically describe synthetic azo dyes on export spec sheets, resulting in both an undeclared colorant violation and distribution of an illegal dye (CI 14720) across wholesale cases.
- **PROOF:** FDA Food Recall H-0291-2027 (Class II): United Trading Inc. recalled "Gazab Sago Fryums" (14 oz bag, UPC 841970020267) specifically because the imported product contained *undeclared* nonpermitted color additive Carmoisine (CI 14720 / Acid Red 14). ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=H-0291-2027))

### `LAW-013` — copyright_web_linking (`PRIMARY`)
- **DON'T:** DO NOT deep-link directly to internal third-party URLs in a way that bypasses login/access gates, strips ad-supported entry pages, or points to unauthorized copyrighted copies.
- **WHEN:** When publishing hyperlinks in the US or EU that route around destination authentication, revenue-generating homepage advertisements, or copyright authorization.
- **WHY:** While public hyperlinks are generally lawful, deep links that deprive a site of expected ad revenue by bypassing entry pages, circumvent access controls, or direct users to infringing uploads expose the linker to direct or contributory copyright infringement liability.
- **PROOF:** Intellectual Reserve, Inc. v. Utah Lighthouse Ministry, Inc., 75 F. Supp. 2d 1290 (D. Utah 1999), holding deep linking to unauthorized copyrighted material constituted contributory copyright infringement. ([source](https://law.stackexchange.com/a/64238))

### `LAW-018` — data_privacy_gdpr (`PRIMARY`)
- **DON'T:** DO NOT store EU user data on US servers or force users to check an acknowledgment of weaker US privacy laws expecting to waive GDPR obligations.
- **WHEN:** When collecting or processing personal data of data subjects located in the EU, regardless of where servers or corporate entities are domiciled.
- **WHY:** GDPR jurisdiction attaches based on the location of the data subject, controller, and processor—not data storage location. Moreover, GDPR rights (including data download, erasure, and the right to withhold consent where consent is required) cannot be waived by clickwrap acknowledgment.
- **PROOF:** Analysis of a US app presenting EU users with a mandatory consent screen noting weaker US laws; GDPR still governs in full and statutory rights cannot be waived. ([source](https://law.stackexchange.com/a/47953))

### `LAW-019` — debt_covenants_balance_sheet_classification (`PRIMARY`)
- **DON'T:** Do NOT classify borrowings under a revolving credit facility as long-term debt—even if the facility has a multi-year maturity date or an automatic annual renewal feature—when the loan agreement contains both a subjective acceleration clause and a traditional lock-box arrangement.
- **WHEN:** When classifying revolving credit facility borrowings on the balance sheet where the credit agreement pairs a subjective acceleration clause with a mandatory lock-box cash-sweep arrangement.
- **WHY:** Combining a subjective acceleration clause with a traditional lock-box arrangement deprives the borrower of an unconditional right to defer repayment beyond 12 months, requiring current/short-term debt classification regardless of stated maturity or auto-renewal; long-term classification overstates working capital and forces multi-year restatement.
- **PROOF:** Star Equity Holdings, Inc. (STRR) restated all financial statements from March 31, 2019 onward after reclassifying its Sterling National Bank revolver (maturing March 2024) and EdgeBuilder/Glenbrook Gerber Finance revolver (with automatic annual renewal) from long-term to short-term debt because both agreements included a subjective acceleration clause and a traditional lock-box requirement. ([source](https://www.sec.gov/Archives/edgar/data/707388/000092189521000879/form8k09271004_03302021.htm))

### `LAW-020` — debt_covenants_cross_default (`PRIMARY`)
- **DON'T:** Never assume unsecured or subordinated loan tranches from the same lender stay unaccelerated when the borrower files Chapter 11.
- **WHEN:** When a borrower has stacked secured, unsecured, and unsecured subordinated facilities with a single sponsor/lender (e.g., National Amusements, Inc.) and files voluntary Chapter 11 petitions.
- **WHY:** Bankruptcy ipso facto default clauses trigger Item 2.04 Events of Default simultaneously across all three debt tiers, accelerating or increasing direct financial obligations across the entire related-party capital stack.
- **PROOF:** Midway Games Inc. Form 8-K (2009-02-12), "SEC 8-K Event of Default & Ch.11: MIDWAY GAMES INC  (CIK 0001022080) (2009-02-12)".04: The Delaware Chapter 11 filing triggered an event of default across all three Feb 29, 2008 agreements with National Amusements, Inc. (Loan and Security Agreement, Unsecured Loan Agreement, and Unsecured Subordinated Loan Agreement). ([source](https://www.sec.gov/Archives/edgar/data/1022080/000115752309001196/a5895266.htm))

### `LAW-021` — dip_guarantees_joint_liability (`PRIMARY`)
- **DON'T:** Do not expect operating subsidiaries within a consolidated Chapter 11 filing to maintain separate credit isolation under a syndicated DIP facility.
- **WHEN:** When a multi-subsidiary debtor group executes a large syndicated DIP facility (e.g., $300.0M JPMCB facility across 35+ jointly administered cases).
- **WHY:** DIP lenders require every filing Debtor to act collectively as joint borrowers and guarantors, pooling all domestic debtor estates as credit support for the entire $300.0M commitment.
- **PROOF:** Collins & Aikman Corp. Form 8-K (2005-05-20): All filing Debtors entered into the $300.0M JPMorgan Chase Bank, N.A. DIP Revolving Credit, Term Loan and Guaranty Agreement '(as borrower and guarantors)'. ([source](https://www.sec.gov/Archives/edgar/data/846815/000095016205000558/ca8k-052005.txt))

### `LAW-022` — employment (`PRIMARY`)
- **DON'T:** DO NOT withhold pay, require time make-up ("flexing"), or deduct vacation leave for mandatory short workplace interruptions such as fire drills.
- **WHEN:** US employers subject to the Federal Fair Labor Standards Act (FLSA) when an unplanned or short-duration interruption during normal work hours keeps employees under employer direction and unable to leave or use the time for personal purposes.
- **WHY:** Because the employer benefits from keeping workers immediately available for re-engagement and employees cannot effectively use the unpredictable interval for themselves, the FLSA classifies the period as compensable hours worked ("on-duty waiting time").
- **PROOF:** Law Stack Exchange employment analysis applying FLSA "on-duty waiting time" rules (alongside examples of messengers, warehouse workers, factory workers, and utility repairmen waiting for work). ([source](https://law.stackexchange.com/a/4485))

### `LAW-023` — fda_falcpa_contains_statement_compliance (`PRIMARY`)
- **DON'T:** Do NOT print a partial "Contains" allergen statement (e.g., "Contains Milk and Tuna") that omits "Soy" on the assumption that "Soy Sauce" in the ingredient list satisfies allergen disclosure.
- **WHEN:** Opting to include a "Contains" summary statement on an FDA-regulated packaged food label containing multiple major allergens.
- **WHY:** Once a "Contains" statement is printed on a food label, federal allergen rules require it to list every major food allergen present in the product; declaring only Milk and Tuna while omitting Soy renders the label noncompliant even when "Soy Sauce" appears in the ingredients list.
- **PROOF:** FDA Food Recall H-0265-2027 (Class II): Joonsung Trading, Inc. recalled 0.5-gal Galbi Marinade Sauce jugs because the label stated "Contains Milk and Tuna" while omitting Soy (and Wheat) despite listing "Soy Sauce" in the ingredient statement. ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=H-0265-2027))

### `LAW-024` — food_allergen_labeling_falcpa (`PRIMARY`)
- **DON'T:** Do not declare generic "flour" in a packaged food's ingredient statement without explicitly identifying the major allergen source "wheat" in plain English.
- **WHEN:** Authoring ingredient statements for ready-to-eat baked or refrigerated grain products (such as flour tortillas) sold under U.S. FDA labeling rules.
- **WHY:** Under U.S. food allergen law (FALCPA), generic "flour" does not specify the botanical grain (corn, rice, cassava, vs. wheat) and fails the statutory mandate to declare major allergens like wheat unambiguously, creating an acute allergen misbranding violation that triggers a Class II recall.
- **PROOF:** FDA Food Recall H-0231-2027 (Class II): Salazar Tortilleria, LLC recalled refrigerated Tortilleria Salazar Flour Tortillas (24 oz, 12 tortillas, flexible plastic bag, UPC 7 503007 867025) because the ingredients statement declared "flour" but not "wheat." ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=H-0231-2027))

### `LAW-025` — intellectual-property (`PRIMARY`)
- **DON'T:** NEVER publish or distribute fiction that keeps an existing work's setting, rooms, and character backstories while merely altering a few letters in character and place names (e.g., "Parry Hotter" at "Hoglard").
- **WHEN:** Creating unlicensed sequels or commercial/public fanfiction in the US based on an active copyrighted universe.
- **WHY:** Under 17 USC 101 and 17 USC 106, recasting or adapting preexisting protected settings and backstories constitutes an unauthorized "derivative work" regardless of superficial name substitutions, exposing the author to infringement damages and unlikely to qualify as fair use.
- **PROOF:** Law Stack Exchange IP analysis of a "Parry Hotter" / "Waldo Bumblefloor" Harry Potter sequel hypothetical under 17 USC 101 and 17 USC 106. ([source](https://law.stackexchange.com/a/77108))

### `LAW-026` — intellectual-property (`PRIMARY`)
- **DON'T:** DO NOT upload or redistribute a full copyrighted film or audio work under heavy downscaling or compression (such as a 60x60 GIF) on the assumption that low fidelity escapes copyright liability.
- **WHEN:** Redistributing recognizable sequences of copyrighted video or audio in severely degraded resolutions or bitrates without a license.
- **WHY:** US copyright liability turns on whether the output can be distinguished from an independent creation not derived from the original; while 3x4 pixel blurs or sub-second indistinguishable audio snippets may fail that test, 60x60 or 60x45 video remains recognizable as a copy and is infringing.
- **PROOF:** Law Stack Exchange analysis of a viral 60x60 full-movie Shrek GIF (12M Imgur views) contrasted with a US music CD sampling trial holding indistinguishable sub-second audio clips non-infringing. ([source](https://law.stackexchange.com/a/83731))

### `LAW-027` — intellectual-property (`PRIMARY`)
- **DON'T:** NEVER reproduce, exhibit, or use unauthorized street art or graffiti painted onto your physical property in commercial galleries, ads, or merchandise on the assumption that vandalism voids the artist's copyright.
- **WHEN:** A property owner, rail operator, or brand seeking to monetize or photograph graffiti fixed onto its buildings, locomotives, or equipment without the artist's license.
- **WHY:** Copyright vests automatically in any original work fixed in a tangible medium independent of criminal or trespass law; ownership of the underlying physical surface or the illegality of the painting act neither transfers copyright to the property owner nor strips the artist of infringement claims.
- **PROOF:** Out-of-court settlements in Jason "Revok" Williams v. H&M (H&M withdrew its unlawful-act court motion, pulled the campaign, and settled) and Joseph "Rime" Tierney v. Moschino (dismissal challenge failed and settled), plus Columbia Law Kernochan Center commentary. ([source](https://law.stackexchange.com/a/94342))

### `LAW-030` — intercreditor_collateral_priming (`PRIMARY`)
- **DON'T:** Do not assume a DIP lender lacking a direct pre-petition borrower relationship has no structural leverage, or that residual assets can be pledged first-priority without resolving existing subordinated note indentures.
- **WHEN:** Granting a first-priority DIP security interest over residual interests (such as interest-only strips) that overlap with collateral under an existing subordinated note indenture while negotiating with an indirect pre-petition pledgee lender.
- **WHY:** An upstream pledgee to a pre-petition credit facility can demand direct first-priority collateral perfection and hold closing hostage to its subjective satisfaction with competing indenture collateral claims.
- **PROOF:** American Business Financial Services Inc. /DE/ (2005-01-27 Form 8-K): Although Greenwich Capital had no direct lending relationship with the Company, it was pledgee lender to the pre-petition $250.0M facility lender and conditioned its $500.0M DIP on a direct first-priority lien on interest-only strips plus lender satisfaction with collateral arrangements under the senior collateralized subordinated notes indenture. ([source](https://www.sec.gov/Archives/edgar/data/772349/000118811205000139/t8k-4711.txt))

### `LAW-031` — liability (`PRIMARY`)
- **DON'T:** NEVER obey an order from a boss or client to install pirated or unlicensed commercial software on the assumption that "following orders" shifts all legal liability onto them.
- **WHEN:** Acting as a W2 employee or freelance software developer in US or UK/European jurisdictions when instructed to deploy infringing commercial software for business or client use.
- **WHY:** Under US law, deliberate infringement for commercial gain triggers personal criminal liability, and under UK law knowingly possessing infringing copies in the course of business is criminal; while employees may shift civil damages to the employer, they retain criminal exposure, and freelancers carry both civil and criminal liability alongside the inducing client.
- **PROOF:** Law Stack Exchange copyright-liability analysis distinguishing employee criminal exposure from freelancer dual civil/criminal liability under US commercial-gain and UK business-possession statutes. ([source](https://law.stackexchange.com/a/37253))

### `LAW-032` — liability (`PRIMARY`)
- **DON'T:** NEVER install automated booby-traps or post warning signs threatening injury or evidence destruction on your property in an attempt to eliminate duty of care against warranted entry.
- **WHEN:** Securing private premises against trespassers or anticipated law enforcement search warrants.
- **WHY:** Booby-traps are illegal and tortious regardless of perimeter warnings, and explicit threat signage is treated not as a liability waiver or protected speech but as proof of violent intent or evidence destruction—justifying no-knock warrants and heavily armed SWAT entry.
- **PROOF:** Law Stack Exchange premises-liability analysis explaining why trap warning signs constitute overt threats rather than protected speech and trigger no-knock SWAT deployments. ([source](https://law.stackexchange.com/a/4309))

### `LAW-033` — liability (`PRIMARY`)
- **DON'T:** DO NOT assume the absence of a contract or paid engagement eliminates tort liability when giving technical or professional advice in a setting where reliance is reasonable.
- **WHEN:** Making uncontracted statements or structural/financial assessments under common-law tort rules (e.g., England and Wales) in circumstances where a duty of care and reasonable reliance can be established.
- **WHY:** Even without a contract (which shifts claims to negligent misrepresentation), a non-contractual tort claim for negligent misstatement succeeds whenever a duty of care exists and the circumstances made the recipient's reliance reasonable and loss-causing.
- **PROOF:** English and Welsh tort precedents cited on Law Stack Exchange: Hedley Byrne v Heller & Partners Ltd [1964] AC 465, Caparo Industries plc v Dickman [1990] 2 AC 605, and Patchett v Swimming Pool & Allied Trades Association Ltd [2009] EWCA Civ 717. ([source](https://law.stackexchange.com/a/613))

### `LAW-034` — liability (`PRIMARY`)
- **DON'T:** DO NOT rely on a bare "I am not a lawyer" disclaimer alone without directing the recipient to seek qualified professional advice when offering specific guidance.
- **WHEN:** Giving informal or online legal, medical, or engineering advice in US or Australian common-law contexts where a special relationship of reliance could arise.
- **WHY:** Negligent misstatement depends on duty of care, unreasonable advice, causation, and foreseeable harm rather than holding a license; even someone known to lack qualifications can be liable if they give actionable personal advice instead of instructing the listener to seek professional counsel.
- **PROOF:** Law Stack Exchange negligent-misstatement analysis citing Hawkins v Clayton (1988) 164 CLR 539 and MLC Assurance v Evatt, contrasting bare non-lawyer disclaimers with Australia's "general in nature / seek professional advice" standard. ([source](https://law.stackexchange.com/a/699))

### `LAW-035` — licensing_and_revenue_recognition (`PRIMARY`)
- **DON'T:** Do not defer GAAP revenue recognition under a customer licensing agreement until invoices are issued when contractual performance obligations triggering revenue recognition have already been satisfied.
- **WHEN:** When accounting for multi-period customer licensing agreements where contractual invoicing/billing schedules lag behind GAAP revenue-recognition triggers.
- **WHY:** Tying revenue recognition to invoice generation rather than contractual satisfaction creates an immediate cut-off error that suppresses both GAAP revenue and unbilled receivables across every subsequent interim and annual filing until the agreement is re-evaluated.
- **PROOF:** Rambus Inc. (SEC Form 8-K, 2021-03-16) restated its Form 10-Qs and 10-Ks covering Q3 2019 through FY2020 after determining in Q1 2021 that a portion of revenue under a single customer agreement should have been recognized starting in Q3 2019, causing a $7.0 million to $8.0 million understatement of revenue and unbilled receivables. ([source](https://www.sec.gov/Archives/edgar/data/917273/000119312521082252/d154551d8k.htm))

### `LAW-036` — non-compete (`PRIMARY`)
- **DON'T:** DO NOT assume an overbroad city-wide non-compete agreement is enforceable against a junior hire who quits before their start date.
- **WHEN:** Civil-law employment regimes such as Québec (Civil Code Art. 2089) when no trade secrets or client lists were transferred prior to departure, or when the geographic radius exceeds the employer's actual market share.
- **WHY:** Non-competes are valid only to protect legitimate employer interests against misuse of confidential information obtained through employment; without actual information transfer or market-calibrated geographic scope, courts curtail or void the restraint as contrary to public policy and labor mobility.
- **PROOF:** Law Stack Exchange analysis citing Article 2089 of the Civil Code of Québec on an 8-month, 100 km Montreal non-compete for a fresh graduate quitting before day one. ([source](https://law.stackexchange.com/a/73170))

### `LAW-037` — non-compete (`PRIMARY`)
- **DON'T:** DO NOT rely on a boilerplate 2-year, 25-mile post-termination non-compete barring all work in a profession on the assumption that a signed contract guarantees enforcement.
- **WHEN:** Drafting or enforcing multi-year, wide-radius covenants restricting general professional services (such as website design) in jurisdictions applying fact-intensive reasonableness review like Arizona.
- **WHY:** Signing a restrictive covenant does not make it self-executing; courts conduct a fact-intensive reasonableness inquiry and void multi-year restraints whose duration or scope overreaches the employer's protectable business interests.
- **PROOF:** Arizona precedent cited on Law Stack Exchange: Treeline Design Group, Inc. v. Gonshorowski (holding a 2-year post-termination non-compete unreasonable and unenforceable) and Taser Intern., Inc. v. Ward, 231 P.3d 921 (2010). ([source](https://law.stackexchange.com/a/30760))

### `LAW-038` — sec_periodic_filing_audit_compliance (`PRIMARY`)
- **DON'T:** Do NOT file required audited year-end financial statements as unaudited reports in SEC Exchange Act periodic filings.
- **WHEN:** When submitting annual year-end reports (Form 10-K) for SEC-reporting issuers subject to mandatory independent audit requirements.
- **WHY:** Filing required year-end financial statements without audited status violates Exchange Act reporting mandates, establishes ineffective disclosure controls and internal control over financial reporting, and triggers an auditor-advised Item 4.02(b) non-reliance restatement.
- **PROOF:** Vortex Blockchain Technologies, Inc. was advised by M&K CPAS, PLLC on June 19, 2020 that its reports covering December 31, 2018 through December 31, 2019 required restatement because required audited year-end reports were erroneously filed as unaudited, stemming from a material weakness in internal control over financial reporting. ([source](https://www.sec.gov/Archives/edgar/data/1577882/000157788220000014/vortex8knonreliance_8k.htm))

### `LAW-039` — sec_reporting_and_compliance (`PRIMARY`)
- **DON'T:** Do not assume a prior-year reserve restatement can be completed independently of imminent quarterly SEC reporting deadlines or rely on un-restated prior-year balances to file a timely subsequent Form 10-Q.
- **WHEN:** When a material misstatement in prior-year ending reserves is identified shortly before a subsequent quarterly Form 10-Q filing deadline.
- **WHY:** Prior-year ending reserve balances establish the opening balances and comparative baselines for the next quarter; until internal restatement analysis and external audit sign-off on the amended Form 10-K finish, the subsequent Form 10-Q cannot be finalized or filed on time.
- **PROOF:** Connetics Corp. (SEC Form 8-K, 2006-05-03) disclosed that because both its internal review and external audit of the FY2005 rebate reserve restatement had to finish before filing an amended Form 10-K, it would miss the May 10, 2006 deadline for timely filing its Q1 2006 Form 10-Q. ([source](https://www.sec.gov/Archives/edgar/data/1004960/000089161806000188/f20198e8vk.htm))

### `LAW-040` — section_363_365_closing_risk (`PRIMARY`)
- **DON'T:** Do not treat a filing-day Chapter 11 Asset Purchase Agreement under Sections 363 and 365 as deterministic or self-executing upon signature.
- **WHEN:** Executing a sale of substantially all debtor assets under Bankruptcy Code Sections 105, 363, and 365 concurrently with a Chapter 11 petition.
- **WHY:** A debtor-in-possession cannot transfer substantially all estate assets or assign executory contracts by bilateral contract alone; closing is legally blocked unless the Bankruptcy Court approves the sale and cure obligations and closing conditions are satisfied.
- **PROOF:** HearUSA, Inc. (2011-05-19 Form 8-K): Although HearUSA and William Demant Holdings A/S signed the Asset Purchase Agreement on the May 16, 2011 Chapter 11 filing date (Case No. 11-23341), consummation remained expressly contingent on Bankruptcy Court approval, payment of cure amounts, and satisfaction of closing conditions. ([source](https://www.sec.gov/Archives/edgar/data/821536/000114420411031124/v223069_8k.htm))

### `LAW-041` — terms-of-service (`PRIMARY`)
- **DON'T:** DO NOT assume a software vendor's forced, unprompted installation of major OS upgrades or bundled applications constitutes illegal "unauthorized access" when an accepted EULA includes an automatic-updates clause.
- **WHEN:** Challenging silent or forced vendor software deployments after accepting standard installation click-through terms of service.
- **WHY:** Computer-intrusion crimes require unauthorized access, whereas standard automatic-update EULA clauses obtain advance contractual consent to download and install updates without additional notice—making the vendor's access legally authorized regardless of user outrage.
- **PROOF:** Law Stack Exchange Terms of Service analysis quoting Microsoft's Windows 10 update clause in relation to forced Windows 10 upgrades on Windows 7, Edge Chromium, and Office webapps installations. ([source](https://law.stackexchange.com/a/57274))

### `LAW-042` — terms_of_service_cfaa (`PRIMARY`)
- **DON'T:** DO NOT create a new account on an internet platform after a permanent ToS ban under the assumption that ToS violations are never criminal.
- **WHEN:** When an online platform has explicitly revoked your access via a permanent ToS ban, especially if subsequent access causes harm or harassment.
- **WHY:** Under the Computer Fraud and Abuse Act (18 USC 1030(e)(2)(B)), every internet-connected computer affects interstate or foreign commerce and is a "protected computer." Even though the 9th Circuit ruled in 2018 that ordinary ToS breaches are not crimes, accessing a server after authorization has been revoked by a ban can constitute intentional access "without authorization" under 18 USC 1030(a)(2)(C), creating federal criminal exposure.
- **PROOF:** Legal analysis of 18 USC 1030(a)(2)(C) and (e)(2)(B), noting that prosecutors can charge post-ban account creation under the CFAA (e.g., if the ban evader uses the new account to harass someone). ([source](https://law.stackexchange.com/a/48319))

### `LAW-043` — terms_of_service_linking (`PRIMARY`)
- **DON'T:** DO NOT rely on website "Linking Terms" forbidding external links to stop third-party portals or crawlers from linking to your public pages.
- **WHEN:** When publishing unauthenticated public web pages in the US or EU and attempting to restrict external hyperlinks solely via ToS language.
- **WHY:** Courts treat publishing an open webpage as an implicit invitation for others to visit and link to it; absent framing, access-gate bypass, or infringing content, unilateral anti-linking terms are generally unenforceable against third-party linkers and search indexers.
- **PROOF:** Danish Maritime and Commercial Court (Feb 2006) ruling that Ofir.dk's systematic crawling, indexing, and deep linking of real estate site Home.dk violated neither Danish law nor the EU Database Directive. ([source](https://law.stackexchange.com/a/64238))

### `LAW-044` — unapproved_drug_adulteration (`PRIMARY`)
- **DON'T:** Do NOT formulate, market, or distribute conventional confectionery matrices (chocolate) containing active prescription pharmaceuticals such as Tadalafil.
- **WHEN:** Selling functional or performance-enhancement products disguised as retail snack or chocolate items.
- **WHY:** Incorporating an active prescription drug (Tadalafil) into a chocolate food matrix legally converts the product into an adulterated, unapproved new drug lacking prescription safeguards, creating an immediate Class I public-health violation.
- **PROOF:** FDA Food Recall H-0276-2027 (Class I): USA LESS Inc. recalled black cardboard 12-pc boxes of "Original Rhino Choco VIP 10X Sexual Enhancement Chocolate for Men" after Tadalafil was detected as an undeclared drug ingredient in the chocolate. ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=H-0276-2027))

### `LAW-064` — erisa_cba_corporate_officer_liability (`PRIMARY`)
- **DON'T:** DO NOT rely on ERISA Section 515 or FLSA employer analogies to pursue a bankrupt corporation's sole officer and shareholder for unpaid collective-bargaining trust contributions without an independent personal guaranty or fraud proof.
- **WHEN:** When a corporate employer bound by a collective bargaining agreement defaults on ERISA employee trust fund contributions and enters bankruptcy, leaving only its sole officer, director, and shareholder solvent.
- **WHY:** Unlike Section 3(d) of the Fair Labor Standards Act, ERISA Section 3(5) (29 U.S.C. § 1002(5)) does not automatically treat a corporate officer or controlling shareholder as an employer personally liable for corporate plan delinquencies, and merely declining to supply personal capital to cover accounts receivable shortfalls creates no personal obligation.
- **PROOF:** Sasso v. Cervoni, 985 F.2d 49 (2d Cir. Jan. 25, 1993) — Second Circuit reversed a $462,904.94 judgment against Salvatore Cervoni, sole officer, director, and shareholder of bankrupt Key Way Concrete Supply Corp., holding he had no personal liability under 29 U.S.C. § 1002(5) or § 1145 despite declining to inject personal capital. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAW-065` — postjudgment_llc_member_discovery_bar (`PRIMARY`)
- **DON'T:** DO NOT issue post-judgment discovery subpoenas seeking personal asset records of a judgment-debtor LLC's sole member before piercing the corporate veil or naming the member as a judgment debtor.
- **WHEN:** When a judgment creditor holds an uncollected money judgment solely against an LLC and attempts post-judgment discovery against the LLC's sole member to investigate potential alter-ego or veil-piercing theories.
- **WHY:** Because the corporate veil has not yet been pierced and the individual member is not a judgment debtor, post-judgment asset discovery directed at the member's personal finances exceeds lawful collection scope and will be quashed or reversed on appeal, delaying recovery until a separate veil-piercing adjudication is pleaded and sustained.
- **PROOF:** Morgan Mudge v. Radzwion Holdings LLC, No. 337360 (Mich. Ct. App. May 8, 2018) — Michigan Court of Appeals reversed the trial court's denial of a motion to quash a post-judgment subpoena seeking personal asset records of sole LLC member Brandon Radzwion to investigate veil piercing, holding personal assets of a non-debtor member are not discoverable before the veil is pierced. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAW-066` — bankruptcy_nondebtor_jurisdiction_remand (`PRIMARY`)
- **DON'T:** DO NOT keep state-law contract or fraud claims against non-debtor co-defendants bundled inside a debtor's 11 U.S.C. § 523 bankruptcy adversary proceeding expecting unified adjudication.
- **WHEN:** When a defrauded investor or contract counterparty brings nondischargeability claims against an individual Chapter 7 debtor alongside state-law claims against non-debtor corporate or individual co-defendants.
- **WHY:** Bankruptcy courts lack subject-matter jurisdiction over independent state-law claims against non-debtor defendants in a § 523 dischargeability adversary proceeding, triggering mandatory remand of the non-debtor counts to state court and forcing the plaintiff to litigate parallel tracks in separate forums.
- **PROOF:** Hartwig v. Markley (In re Markley), 460 B.R. 793 (Bankr. D. Kan. Nov. 29, 2011) — Bankruptcy court denied dismissal of § 523(a)(2)(A) and § 523(a)(4) nondischargeability counts against debtor Todd Markley over an $80,000 stock investment, but remanded all counts against non-debtor defendants to state court for lack of subject-matter jurisdiction. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAW-067` — equity_sale_omitted_affiliate_losses (`PRIMARY`)
- **DON'T:** DO NOT project fixed annual profits for a new corporate venture by citing a sister affiliate's business model while concealing that the affiliate operates at a loss, nor count on the buyer's unpleaded due diligence for a Rule 12(b)(6) dismissal.
- **WHEN:** When pitching or documenting a private stock purchase by referencing the operational performance of an existing affiliate controlled by the same founder or sole shareholder.
- **WHY:** Presenting profit projections anchored on a sister entity while omitting that the reference entity is unprofitable states both an individual fraud nondischargeability claim under 11 U.S.C. § 523(a)(2)(A) and a derivative misappropriation claim under § 523(a)(4) that survive dismissal at the pleading stage regardless of whether the investor alleges pre-investment diligence.
- **PROOF:** Hartwig v. Markley (In re Markley), 460 B.R. 793 (Bankr. D. Kan. Nov. 29, 2011) — Plaintiffs invested $80,000 for 40% stock in Success Meals of St. Louis, Inc. on representations of $500,000 yearly profits based on a Kansas City sister business without knowing the Kansas City company was unprofitable; court denied debtor's motion to dismiss individual § 523(a)(2)(A) and derivative § 523(a)(4) claims even though plaintiffs pleaded no pre-investment due diligence. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAW-068` — postmerger_asset_stripping_veil_piercing (`PRIMARY`)
- **DON'T:** DO NOT strip a merged or surviving corporation's assets after minority shareholders exercise statutory dissenters' rights, nor assume a subsequent personal bankruptcy discharges that liability.
- **WHEN:** When a controlling shareholder merges controlled entities and minority equity holders invoke statutory dissenters' rights to obtain a buyout judgment against the corporation.
- **WHY:** Draining corporate assets after the merger to frustrate collection of a statutory dissenters'-rights judgment enables the court to pierce the corporate veil as a matter of law on summary judgment, converting the corporate appraisal judgment into non-shielded personal liability inside the controller's bankruptcy adversary proceeding.
- **PROOF:** William R. Lee Irrevocable Trust v. Lee (In re Lee), No. 17-1582 (7th Cir. Aug. 3, 2018) — Seventh Circuit affirmed summary judgment in Lester Lee's personal bankruptcy adversary proceeding piercing the corporate veil and holding him personally liable for the minority trust's Indiana Dissenters' Rights Statute judgment based on his post-merger asset stripping. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAW-069` — chapter11_estate_alter_ego_preemption (`PRIMARY`)
- **DON'T:** DO NOT prosecute general alter-ego claims against a corporate parent or affiliate in state-court litigation once the subsidiary debtor files a Chapter 11 bankruptcy petition in the Third Circuit.
- **WHEN:** When an unsecured creditor pursues alter-ego or veil-piercing claims in non-bankruptcy litigation against a debtor's corporate parents or affiliates after the debtor enters Chapter 11.
- **WHY:** Under controlling Third Circuit law interpreting 11 U.S.C. § 541, general alter-ego claims belong exclusively to the debtor's bankruptcy estate upon petition filing, stripping individual creditors of standing to litigate those claims independently outside the bankruptcy estate.
- **PROOF:** New Jersey Department of Environmental Protection v. Occidental Chemical Corp. (In re Maxus Energy Corp.), 571 B.R. 650 (Bankr. D. Del. Aug. 2, 2017) — Delaware Bankruptcy Court denied reconsideration and held that largest unsecured creditor Occidental's alter-ego claims asserted in New Jersey environmental litigation against Repsol and the YPF Entities became property of the Maxus Debtors' estates under 11 U.S.C. § 541. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAW-070` — rule59e_unbriefed_necessary_element (`PRIMARY`)
- **DON'T:** DO NOT seek Rule 59(e) reconsideration on the ground that an issue was not fully briefed or orally argued when that finding was a necessary element of the court's dispositive ruling.
- **WHEN:** When moving for clarification or reconsideration under Federal Rule of Civil Procedure 59(e) after an adverse remand or threshold ruling that decides an underlying legal prerequisite.
- **WHY:** Rule 59(e) relief requires demonstrating complete disregard of controlling law or manifest injustice; arguing that a prerequisite issue received sparse briefing or no oral argument fails automatically whenever that determination was a legally necessary element of the ruling and aligns with circuit precedent.
- **PROOF:** New Jersey Department of Environmental Protection v. Occidental Chemical Corp. (In re Maxus Energy Corp.), 571 B.R. 650 (Bankr. D. Del. Aug. 2, 2017) — Court denied Occidental's Rule 59(e) motion objecting that § 541 estate ownership of alter-ego claims was not fully briefed or argued, ruling the finding was necessary to the Motion for Remand and supported by controlling Third Circuit precedent. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAW-071` — llc_unsecured_loan_with_thirdparty_guaranty (`PRIMARY`)
- **DON'T:** DO NOT advance a loan to a closely held startup LLC without obtaining a personal guaranty from its controlling owner while simultaneously executing your own personal guaranty and collateral pledge for the LLC's senior third-party debt.
- **WHEN:** When a minority investor or private lender finances a single-purpose startup LLC controlled by a dominant owner-CEO and also provides credit support for the LLC's institutional borrowings.
- **WHY:** Leaving the LLC's 99% owner free of a personal guaranty on the private loan while signing a personal guaranty and bond pledge for a $150,000 institutional loan creates inverted risk: the lender absorbs personal recourse on the third-party debt while tort and fiduciary-duty claims against the LLC's owner fail after bench trial.
- **PROOF:** Tavadia v. Mitchell, 564 S.W.3d 322 (Ky. Ct. App. Oct. 19, 2018) — Tavadia Enterprises loaned $40,000 to One Sustainable Method Recycling, LLC (99%-owned by CEO Sheri Mitchell) without a personal guaranty from Mitchell, yet guaranteed and pledged bonds for OSM's $150,000 METCO loan; after bench trial, the Jefferson Circuit Court entered judgment for Mitchell dismissing all of Tavadia's tort and fiduciary claims. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAW-072` — loan_acceleration_forbearance_oral_assurances (`PRIMARY`)
- **DON'T:** DO NOT forbear from invoking a loan agreement's acceleration clause after complete payment default based solely on an LLC officer's oral representations that incoming revenues are covering expenses.
- **WHEN:** When a corporate borrower misses every scheduled installment and profit distribution through the initial repayment period and requests informal forbearance without written financial verification.
- **WHY:** Delaying acceleration in reliance on unverified oral assurances forfeits timely contract enforcement while the borrower's cash flows away to third-party expenses, and subsequent attempts to reframe the unpaid contract debt as fraud or fiduciary breach against the officer personally can fail at bench trial.
- **PROOF:** Tavadia v. Mitchell, 564 S.W.3d 322 (Ky. Ct. App. Oct. 19, 2018) — After OSM made zero monthly $1,000 payments or profit distributions by early 2015, Tavadia forewent invoking the loan's acceleration clause based on Mitchell's oral claims that OSM was making money but paying expenses, ultimately losing at bench trial on fraud and misappropriation claims. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAW-073` — corporate_arbitration_clause_veil_piercing (`PRIMARY`)
- **DON'T:** DO NOT rely on an arbitration clause inside a corporation's service or construction contract to compel arbitration of a post-award veil-piercing lawsuit against non-signatory corporate officers or shareholders.
- **WHEN:** When a creditor holding an unsatisfied arbitration award against a corporate entity files a court action against the corporation's individual officers or shareholders to pierce the corporate veil.
- **WHY:** Individual officers and alleged shareholders who did not sign the underlying corporate contract in a personal capacity cannot invoke the corporation's broad AAA construction arbitration clause to force an equitable veil-piercing collection claim out of court and into arbitration.
- **PROOF:** Giron v. Dodds, 35 A.3d 433 (D.C. Jan. 5, 2012) — D.C. Court of Appeals affirmed denial of motion to compel arbitration brought by non-signatory officers Carlos and Alex Giron after homeowners who won an arbitration award against insolvent C & C General Builders, Inc. sued the Girons in court to pierce the corporate veil under Article 9's arbitration clause. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAW-074` — construction_progress_payment_overadvance (`PRIMARY`)
- **DON'T:** DO NOT disburse fixed-schedule weekly construction progress payments totaling 70% of the contract price without independent verification of physical completion milestones.
- **WHEN:** When administering a fixed-duration residential or commercial construction contract structured around recurring weekly progress draws rather than inspected completion percentages.
- **WHY:** Calendar-driven progress draws allow cumulative disbursements to outpace physical work (70% paid for 40% built), eliminating owner leverage; once confronted, the under-collateralized contractor can abandon the site and leave the owner holding an uncollectible arbitration judgment against a judgment-proof corporate shell.
- **PROOF:** Giron v. Dodds, 35 A.3d 433 (D.C. Jan. 5, 2012) — Homeowners paid weekly progress payments for 23 weeks reaching 70% of the contract price before a consultant report revealed only 40% physical completion; when owners stopped paying, C & C General Builders abandoned the site and later proved unable to pay the resulting arbitration award. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAW-075` — sec1031_escrow_unrestricted_brokerage_trading (`PRIMARY`)
- **DON'T:** DO NOT deposit 26 U.S.C. § 1031 exchange proceeds with a Qualified Intermediary under agreements promising fixed 3% or 6% account yields unless custodial brokerage controls legally block options and margin trading.
- **WHEN:** When transferring real estate sale proceeds to a third-party Qualified Intermediary for a 180-day like-kind exchange under 26 U.S.C. § 1031(a)(3).
- **WHY:** Contractual promises of conservative 3% money-market or 6% investment returns in an Exchange or Escrow Agreement do not physically constrain execution if the Qualified Intermediary holds the proceeds in standard brokerage accounts capable of options trading, enabling catastrophic ~$9M principal dissipation before replacement closing.
- **PROOF:** Cahaly v. Benistar Property Exchange Trust Co., 68 Mass. App. Ct. 668 (Mass. App. Ct. Apr. 17, 2007) — Real estate investors placed § 1031 sale proceeds with Benistar under Exchange and Escrow Agreements specifying 3% money market or 6% investment accounts, but Benistar used brokerage accounts at Merrill Lynch and elsewhere for high-risk options trading, losing approximately $9 million of client escrow funds. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAW-076` — erisa_corporate_fiduciary_officer_shield (`PRIMARY`)
- **DON'T:** DO NOT sue individual corporate officers of a named corporate ERISA plan fiduciary as personal fiduciaries under 29 U.S.C. § 1002(21)(A) merely because they control the corporation or sign a post-loss plan amendment.
- **WHEN:** When an employee benefit plan designates the sponsoring corporation itself as plan administrator and named fiduciary, and corporate officers direct benefit-plan amendments or denials.
- **WHY:** Under ERISA Section 3(21)(A) (29 U.S.C. § 1002(21)(A)), corporate officers—even 94% owners serving as president and vice president—do not become personal fiduciaries simply by holding corporate office or executing corporate acts for a corporate named fiduciary, resulting in summary judgment dismissal of individual-capacity fiduciary claims.
- **PROOF:** Confer v. Custom Engineering Co., 952 F.2d 34 (3d Cir. Dec. 19, 1991) — Third Circuit affirmed summary judgment for president Theodore Flower and vice president Peter Traphagen (94% owners of named fiduciary Custom Engineering Co.), holding corporate officers are not personally ERISA fiduciaries by virtue of their offices even after having a motorcycle exclusion backdated post-accident. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAW-077` — erisa_ministerial_plan_supervisor_shield (`PRIMARY`)
- **DON'T:** DO NOT bring ERISA fiduciary-breach claims against a third-party plan supervisor whose contract limits its role to calculating and denying claims under written plan documents, even if it knowingly applies a backdated amendment.
- **WHEN:** When an employer delegates day-to-day ERISA claim processing and plan drafting to a third-party "Plan Supervisor" that applies written plan terms provided by the named corporate fiduciary.
- **WHY:** A plan supervisor performing ministerial claim calculations and denials strictly according to the written plan document lacks discretionary authority required for fiduciary status under 29 U.S.C. § 1002(21)(A), defeating personal fiduciary liability even where an officer of the supervisor knew the applied exclusion was backdated post-injury.
- **PROOF:** Confer v. Custom Engineering Co., 952 F.2d 34 (3d Cir. Dec. 19, 1991) — Third Circuit affirmed summary judgment for plan supervisor Self-Funded Plans, Inc., holding it was not an ERISA § 3(21)(A) fiduciary when denying Confer's motorcycle injury claim under a written plan document despite knowing the exclusion amendment had been signed and backdated after the June 1, 1985 accident. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAW-078` — liquidated_damages_alternative_pleading (`PRIMARY`)
- **DON'T:** NEVER sue solely for contractual liquidated damages without pleading and seeking actual damages in the alternative.
- **WHEN:** When enforcing a breach-of-contract claim under Georgia law (O.C.G.A. § 13-6-7) where the liquidated damages clause could be challenged as an unenforceable penalty.
- **WHY:** Even after the plaintiff wins summary judgment on the defendant's liability for breach of contract, if the trial court determines at a bench trial that the liquidated damages clause is an unenforceable penalty, a plaintiff that sought no actual damages recovers zero damages for the proven breach.
- **PROOF:** Gwinnett Clinic, Ltd. v. Boaten, 340 Ga. App. 598, 798 S.E.2d 110 (Ga. Ct. App. 2017) (affirming $0 award despite summary judgment on breach liability, citing Caincare, Inc. v. Ellison, 272 Ga. App. 190, 195(1), 612 S.E.2d 47 (2005)) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAW-079` — ccr_per_diem_liquidated_damages (`PRIMARY`)
- **DON'T:** DO NOT assume a flat-rate, per-diem liquidated damages fine in a subdivision covenant for construction delays is void as a penalty under Alaska law.
- **WHEN:** When a subdivision lot owner violates a Declaration of Covenants, Conditions and Restrictions (CC&R) time-to-complete clause (such as a one-year dwelling construction limit protecting aesthetics) backed by a daily fine like $25/day.
- **WHY:** Because aesthetic harm and ongoing construction-delay damages to a subdivision are difficult to ascertain or reasonably forecast at the time of contracting, the Alaska Supreme Court reverses trial-court invalidations and enforces flat-rate, per-diem liquidated damages provisions for CC&R violations.
- **PROOF:** Carr-Gottstein Properties, Ltd. Partnership v. Benedict, 72 P.3d 308 (Alaska 2003) (reversing superior court and enforcing $25 daily fine for violating one-year construction-completion CC&R) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAW-080` — forfeiture_for_competition_clauses (`PRIMARY`)
- **DON'T:** DO NOT assume a contractual clause forfeiting ongoing income streams upon competition will be invalidated as an unlawful restraint of trade.
- **WHEN:** When a commercial agreement grants a stream of income (such as commissions or residuals) subject to forfeiture if the recipient begins competing with the counterparty.
- **WHY:** Courts generally enforce forfeiture-for-competition clauses rather than treating them as invalid non-competes because they do not absolutely bar competition; instead, they give the party a choice to compete and forgo the benefits or refrain from competing and accept the income stream.
- **PROOF:** Infinity Capital LLC v. Francis David Corp., No. 19-4004 (6th Cir. Apr. 14, 2021) (citing Carl Ralston Ins. Agency, Inc. v. Nationwide Mut. Ins. Co., 2007 WL 397313, at *2-3 (Ohio Ct. App. Feb. 7, 2007), and Schlumberger Tech. Corp. v. Blaker, 859 F.2d 512, 516 (7th Cir. 1988)) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAW-081` — shareholder_inter_sese_choice_of_law (`PRIMARY`)
- **DON'T:** DO NOT omit briefing and applying applicable state or District of Columbia law in an inter sese shareholder liability dispute over a federally guaranteed corporate loan.
- **WHEN:** When present and former shareholders of a closely held corporation litigate among themselves who bears personal liability to the Small Business Administration after the corporation defaults on an SBA-guaranteed loan.
- **WHY:** Inter sese liability allocation among present and former shareholders is governed by local corporate and contract law (here District of Columbia law) rather than federal common law; if the parties fail to provide guidance on local law and the district court fails to apply it, the appellate court must remand the judgment.
- **PROOF:** United States Through Its Agency the Small Business Administration v. Pena, 731 F.2d 8, 235 U.S. App. D.C. 161 (D.C. Cir. 1984) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAW-082` — fiduciary_self_dealing_limitations (`PRIMARY`)
- **DON'T:** DO NOT rely on statute-of-limitations defenses to defeat claims for breach of fiduciary duty or fraudulent transfers when managers engaged in self-dealing.
- **WHEN:** When debtor managers or fiduciaries move to dismiss claims brought by a bankruptcy trustee for breaches of fiduciary duty or avoidance of fraudulent transfers made to themselves.
- **WHY:** Under the bankruptcy court's holding in In re Southwest Supermarkets, LLC, the protections of statutes of limitations are unavailable to self-dealing fiduciaries, stripping managers of limitations bars against both fiduciary-breach claims and self-transfer avoidance actions.
- **PROOF:** Collins v. Kohlberg & Co. (In re Southwest Supermarkets, LLC), 325 B.R. 417 (Bankr. D. Ariz. 2005) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAW-083` — bankruptcy_544a2_discovery_rule (`PRIMARY`)
- **DON'T:** DO NOT rely on actual debtor or creditor knowledge to trigger limitations against a bankruptcy trustee's actual fraudulent transfer claim brought under 11 U.S.C. § 544(a)(2).
- **WHEN:** When defending against a bankruptcy trustee's actual fraudulent transfer avoidance action asserting the rights of a hypothetical creditor under 11 U.S.C. § 544(a)(2).
- **WHY:** Because a hypothetical creditor under 11 U.S.C. § 544(a)(2) is statutorily defined to lack knowledge, the discovery rule governing actual fraudulent transfers prevents the statute of limitations from running against that hypothetical creditor.
- **PROOF:** Collins v. Kohlberg & Co. (In re Southwest Supermarkets, LLC), 325 B.R. 417 (Bankr. D. Ariz. 2005) (construing 11 U.S.C. § 544(a)(2)) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAW-084` — illinois_escrow_holdback_penalty (`PRIMARY`)
- **DON'T:** NEVER structure a commercial real estate escrow holdback as an all-or-nothing deadline forfeiture untethered to actual damages.
- **WHEN:** When drafting post-closing tenant-expansion or third-party performance holdbacks in commercial property acquisitions governed by Illinois law.
- **WHY:** Under Jameson, an agreement awarding a full escrowed sum ($4.3 million in a $117 million shopping-center sale) to the buyer solely because an existing tenant fails to complete an expansion by a deadline—without relating the forfeiture to any actual damages—creates a buyer windfall and functions as an unenforceable penalty for nonperformance, resulting in appellate reversal of the escrow award.
- **PROOF:** GK Development, Inc. v. Iowa Malls Financing Corp., 2013 IL App (1st) 112802 (reversing $4.3M escrow award on $117M shopping-center purchase) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAW-085` — noncompete_temporary_injunction_defenses (`PRIMARY`)
- **DON'T:** DO NOT pursue or grant a temporary injunction enforcing a post-employment non-compete while leaving the employee's forced-resignation defenses unconsidered.
- **WHEN:** When an employer seeks preliminary injunctive relief on a non-competition covenant and the departing employee asserts constructive discharge for refusing improper business practices.
- **WHY:** Entering a temporary injunction to enforce a two-year customer non-solicitation and non-compete covenant without adjudicating the former employee's affirmative defenses—such as claiming he was forced to resign after refusing employer instructions to engage in improper business practices—requires reversal of the injunction and remand on appeal.
- **PROOF:** Bradley v. Health Coalition, Inc., 687 So. 2d 329 (Fla. 3d DCA 1997) (reversing temporary injunction and remanding for consideration of defenses) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAW-086` — florida_noncompete_statutory_date (`PRIMARY`)
- **DON'T:** NEVER evaluate or rely on a later-enacted non-compete statute to enforce a Florida restrictive covenant executed under an earlier statutory regime.
- **WHEN:** When assessing or litigating the enforceability of a Florida covenant not to compete entered into before subsequent statutory amendments.
- **WHY:** Under Florida law (Gupton v. Village Key & Saw Shop, Inc., 656 So. 2d 475), the enforceability of a covenant not to compete is locked to the statute in effect at the time the agreement was entered into (such as section 542.33, Florida Statutes (1991), as amended in 1990), so later statutory amendments do not apply retroactively to alter or rescue pre-existing restrictions.
- **PROOF:** Bradley v. Health Coalition, Inc., 687 So. 2d 329 (Fla. 3d DCA 1997) (applying Gupton v. Village Key & Saw Shop, Inc., 656 So. 2d 475, 477-79 (Fla. 1995)) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAW-087` — virginia_noncompete_conjunctive_ambiguity (`PRIMARY`)
- **DON'T:** NEVER link prohibited competitive activities with a conjunctive "and" in an employee non-competition covenant where independent prohibitions are intended.
- **WHEN:** When drafting scope-of-restriction clauses in employment non-competes governed by Virginia's strict-construction doctrine.
- **WHY:** Virginia courts disfavor restraints on earning a living, strictly construe non-compete covenants, and adopt the reasonable construction most favorable to the employee whenever language is ambiguous (Clinch Valley Physicians, Inc. v. Garcia, 243 Va. 286); consequently, phrasing paragraph 15 so it can be read conjunctively to require both practicing optometry and selling eyeglasses allowed a departing optometrist practicing at Wal-Mart to avoid violating the covenant simply by not selling eyeglasses.
- **PROOF:** Drs. Blum, Newman, Blackstock & Assocs., Optometrists, P.C. v. Jessee, 42 Va. Cir. 187 (1997) (applying Clinch Valley Physicians, Inc. v. Garcia, 243 Va. 286, 289 (1992)) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAW-088` — ny_trade_association_penalty_arbitration (`PRIMARY`)
- **DON'T:** DO NOT incorporate trade-association arbitration rules imposing a mandatory 2%-10% default surcharge expecting New York courts to vacate it merely because it is labeled a "penalty".
- **WHEN:** When entering commercial commodity sales contracts governed by New York law that incorporate trade-association default and arbitration rules.
- **WHY:** Even where an incorporated trade-association rule requires arbitrators to award a 2% to 10% "penalty" on market value on top of contract-vs-market price difference with no discretion to omit it when extra loss is absent—a flaw that drew a three-judge dissent—the New York Court of Appeals affirmed confirmation of the arbitral award (4-3) because market-price difference and ordinary statutory costs may fail to cover full damages and litigation expenses, allowing the surcharge to stand as liquidated damages.
- **PROOF:** In the Matter of Arbitration between East India Trading Co., Inc. and Dada Haji Ebrahim Halari, 305 N.Y. 866 (1953) (confirming arbitral award 4-3 despite Van Voorhis, J., dissenting) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAW-089` — ny_appellate_procedure (`PRIMARY`)
- **DON'T:** NEVER assume a New York trial court's sua sponte dismissal of a contract complaint is appealable as of right without seeking leave to appeal.
- **WHEN:** Appealing an order of a New York Supreme Court justice that sua sponte dismisses a commercial-lease unpaid-rent complaint.
- **WHY:** Under New York CPLR 5701(a)(2), sua sponte dismissal orders are not appealable as of right; unless the appellant moves for leave or persuades the Appellate Division to deem the notice of appeal a motion for leave to appeal (as in Ray v. Chen), the appeal is jurisdictionally defective and cannot reach reinstatement or summary judgment.
- **PROOF:** 558 Seventh Ave. Corp. v. Times Sq. Photo Inc., 2021 NY Slip Op 03244 (N.Y. App. Div. 1st Dep't May 20, 2021) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAW-090` — commercial_lease_jurisdiction (`PRIMARY`)
- **DON'T:** DO NOT dismiss or seek forum dismissal of a New York Supreme Court commercial lease action when claimed unpaid rent exceeds $25,000.
- **WHEN:** Litigating an unpaid-rent commercial lease dispute in New York Supreme Court where the landlord's monetary claims exceed Civil Court's $25,000 cap.
- **WHY:** Because the New York Supreme Court possesses general jurisdiction under N.Y. Constitution art. VI, §§ 7 and 15(b), and Civil Court's monetary jurisdiction is capped at $25,000, a sua sponte dismissal by Supreme Court is reversible legal error that results in reinstatement of the complaint and liability summary judgment for undisputed unpaid rent.
- **PROOF:** 558 Seventh Ave. Corp. v. Times Sq. Photo Inc., 2021 NY Slip Op 03244 (N.Y. App. Div. 1st Dep't May 20, 2021) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAW-091` — force_majeure_evidentiary_burden (`PRIMARY`)
- **DON'T:** NEVER move for summary judgment on a "sickness" force majeure defense while omitting emergency-room records exclusively within your control without explanation.
- **WHEN:** Defending a cancelled live-performance contract ($125,000 advance) under a "NONPERFORMANCE" force majeure clause covering "sickness or accident" while relying on artist testimony, prior surgery records, and a surgeon's consistency opinion.
- **WHY:** When a defendant claims an artist visited an emergency room for antibiotics and painkillers on the morning of cancellation but fails to produce those ER records—which are exclusively within its control—or explain their absence, the evidentiary gap defeats summary judgment dismissal of the breach-of-contract refund claim.
- **PROOF:** Belgium v. Mateo Productions, Inc. (N.Y. App. Div. 1st Dep't, affirming denial of Kon Live Touring's summary judgment motion from N.Y. Sup. Ct. July 9, 2014 order) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAW-092` — force_majeure_summary_judgment (`PRIMARY`)
- **DON'T:** DO NOT assume a promoter's cross-motion for summary judgment will succeed solely because the cancelling artist omitted emergency-room records.
- **WHEN:** Cross-moving for summary judgment to recover a $125,000 concert fee under a nonperformance refund clause after the artist cancels due to alleged illness.
- **WHY:** Even without the missing ER records, if the defendant submits the performer's sworn testimony of illness, medical records of a surgery three weeks earlier, and the surgeon's testimony that the reported symptoms match tearing of surgical scar tissue, those submissions raise a triable issue of fact on "sickness" force majeure and require denial of plaintiff's cross-motion.
- **PROOF:** Belgium v. Mateo Productions, Inc. (N.Y. App. Div. 1st Dep't, modifying N.Y. Sup. Ct. July 9, 2014 order to deny plaintiff's cross-motion) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAW-093` — force_majeure_replacement_supply (`PRIMARY`)
- **DON'T:** NEVER assume a commodity seller declaring force majeure after physical hurricane damage has an implied duty to seek replacement supply during the force majeure period.
- **WHEN:** Enforcing or drafting natural-gas supply contracts under Fifth Circuit law after a seller declares force majeure due to hurricane damage without an explicit replacement-gas obligation.
- **WHY:** Even where a district court splits across two sister-plant agreements and finds an obligation to attempt to secure replacement gas under one contract, the Fifth Circuit holds that absent express contractual wording requiring cover or replacement supply, neither contract imposes a duty to attempt to secure replacement gas during the force majeure period.
- **PROOF:** Ergon-West Virginia, Inc. v. Dynegy Marketing & Trade, No. 11-60492 (5th Cir. Jan. 22, 2013) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAW-094` — supply_chain_back_to_back_fm (`PRIMARY`)
- **DON'T:** NEVER enter back-to-back purchase and resale contracts with non-identical force majeure clauses while directing the upstream manufacturer to drop-ship directly to your buyers.
- **WHEN:** Intermediating a large manufactured-goods transaction (500,000 yards of overseas fabric) where upstream deliveries go directly to two downstream vendees under separate sales agreements.
- **WHY:** When the upstream manufacturer halts delivery citing force majeure, differing force majeure language between the upstream supplier contract and the downstream buyer contracts breaks symmetrical pass-through of the excuse, leaving the dealer exposed to downstream breach claims it cannot cleanly mirror upstream.
- **PROOF:** In re the Arbitration between Materials International, Division of Synthane Taylor Corp. & Manning Fabrics, Inc. (N.Y. App. Div. 1st Dep't, reviewing May 20, 1974 order) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAW-095` — dealer_vs_manufacturer_fm (`PRIMARY`)
- **DON'T:** DO NOT rely on an upstream manufacturer's factory-disruption force majeure excuse to automatically shield a middleman dealer from downstream nondelivery claims.
- **WHEN:** Reselling manufactured goods as a dealer whose upstream Hong Kong factory defaults on full delivery and asserts a force majeure defense against both the dealer and direct-delivery buyers.
- **WHY:** Facts that excuse nondelivery by a primary manufacturer under a force majeure clause do not necessarily excuse an intermediary dealer, because downstream buyers can assert that the dealer remains obligated to procure equivalent goods elsewhere on the open market.
- **PROOF:** In re the Arbitration between Materials International, Division of Synthane Taylor Corp. & Manning Fabrics, Inc. (N.Y. App. Div. 1st Dep't, reviewing May 20, 1974 order) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAW-096` — shortfall_allocation_dispute (`PRIMARY`)
- **DON'T:** NEVER allow an upstream supplier drop-shipping partial quantities during a force majeure shortfall to deliver materially unequal fulfillment percentages across downstream buyers.
- **WHEN:** Directing an upstream manufacturer to ship partial deliveries directly to multiple downstream customers (340,000 of 392,000 yards to one buyer vs. 75,000 of 108,000 yards to another).
- **WHY:** Disproportionate fulfillment during a supply disruption gives the under-allocated buyer a separate factual and legal objection that a competing customer received a higher share of contracted goods, compounding non-delivery exposure with an allocation-fairness dispute.
- **PROOF:** In re the Arbitration between Materials International, Division of Synthane Taylor Corp. & Manning Fabrics, Inc. (N.Y. App. Div. 1st Dep't, reviewing May 20, 1974 order) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAW-097` — arbitration_consolidation (`PRIMARY`)
- **DON'T:** NEVER assume non-identical force majeure clauses or unequal allocation objections will keep parallel supplier and buyer arbitrations from being consolidated.
- **WHEN:** Opposing consolidation of four related arbitrations across an upstream manufacturer, an intermediary dealer, and two downstream buyers under similar arbitration clauses.
- **WHY:** Under New York arbitration precedent (Vigo S.S. Corp. and Chariot Textiles Corp.), courts look to whether the controversies involve substantially the same issues and whether a substantial right is prejudiced; where disputes concern the same merchandise and closely related direct-delivery transactions, appellate courts reverse denials and consolidate all proceedings.
- **PROOF:** In re the Arbitration between Materials International, Division of Synthane Taylor Corp. & Manning Fabrics, Inc. (N.Y. App. Div. 1st Dep't, reviewing May 20, 1974 order) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAW-098` — direct_vs_consequential_damages (`PRIMARY`)
- **DON'T:** NEVER rely on a contractual waiver of consequential "lost profits" to bar a buyer's claim after a force majeure curtailment when the buyer has contractual discretion to use or resell fixed-price gas.
- **WHEN:** Defending a take-or-pay Gas Purchase Agreement curtailment (following Hurricanes Katrina and Rita) where market prices spike 5x to 10x the agreed Commodity Charge and the buyer may either burn or resell the gas.
- **WHY:** Because the agreement entitles the buyer to a fixed daily gas volume at the fixed Commodity Charge with discretion to resell to third parties, losses from the seller's undelivered supply during a 5x–10x market spike constitute compensable direct benefit-of-the-bargain damages rather than disclaimed consequential "lost profits," resulting in reversal of summary judgment for the seller.
- **PROOF:** Cherokee County Cogeneration Partners, L.P. v. Dynegy Marketing & Trade, 305 S.W.3d 309 (Tex. App.—Houston [14th Dist.] Dec. 22, 2009) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAW-110` — trial_direct_examination (`PRIMARY`)
- **DON'T:** NEVER ask leading questions—or sneak a leading premise inside a 'what if anything' framing—when examining your own witness in chief.
- **WHEN:** Conducting examination-in-chief (direct examination) of your own client or a friendly witness at trial to establish contested facts.
- **WHY:** Suggesting the answer to a friendly witness violates non-leading chief-examination rules and invites an immediate objection; even a 'what if anything' preamble fails if it embeds descriptive leading cues, blocking or tainting the witness's testimony.
- **PROOF:** BlackBeltBarrister in 'Chief Evidence & Cross Examination EXPLAINED by British Barrister!' warns that 'what if anything' is not a get-out-of-jail-free card if you add leading tails such as 'what if anything did you notice that was very strange about this guy's face'. ([source](https://www.youtube.com/watch?v=gib1wj5oUIM))

### `LAW-111` — trial_cross_examination (`PRIMARY`)
- **DON'T:** DO NOT argue to a judge or jury that a witness was wrong, mistaken, misremembered, or lied unless you first put that challenge directly to the witness in cross-examination.
- **WHEN:** Cross-examining an opposing witness whose accuracy, memory, or truthfulness you intend to attack later before the judge or jury.
- **WHY:** Failing to confront the witness with your contrary case denies them an opportunity to respond and breaches advocate ethics rules, legally barring you from telling the judge or jury in submissions that the witness was wrong or deceitful.
- **PROOF:** BlackBeltBarrister in 'Chief Evidence & Cross Examination EXPLAINED by British Barrister!' explains the international rule across England, Wales, and other jurisdictions that failing to put your challenge to the witness bars that closing assertion under ethical codes of conduct. ([source](https://www.youtube.com/watch?v=gib1wj5oUIM))

### `LAW-114` — trial_redirect_examination (`PRIMARY`)
- **DON'T:** DO NOT introduce fresh topics during re-examination (redirect) that did not arise directly out of the opponent's cross-examination.
- **WHEN:** Conducting re-examination (redirect) of your own witness or client immediately after opposing counsel concludes cross-examination.
- **WHY:** Redirect exists solely to clarify or rehabilitate matters raised on cross-examination; attempting to plug omissions from examination-in-chief that were never touched in cross exceeds permitted scope and gets shut down on objection.
- **PROOF:** BlackBeltBarrister in 'Chief Evidence & Cross Examination EXPLAINED by British Barrister!' states that re-examination/redirect is strictly limited to matters arising out of cross-examination so the witness can respond to allegations put there. ([source](https://www.youtube.com/watch?v=gib1wj5oUIM))

### `LAW-117` — trial_objections_procedure (`PRIMARY`)
- **DON'T:** DO NOT address trial objections to opposing counsel, and DO NOT proceed until the judge states an explicit 'Sustained' or 'Overruled' ruling on the record.
- **WHEN:** Making an evidentiary or procedural objection while opposing counsel is questioning a witness or offering evidence at trial.
- **WHY:** Directing objections at the opposing lawyer breaches courtroom protocol, while resuming testimony without an explicit judicial ruling leaves no clear 'Sustained' or 'Overruled' determination in the transcript, failing to exclude the evidence or preserve error.
- **PROOF:** Matthew Harris Law, PLLC in '4 Crucial Testimony Tips Every Pro Se Litigant Needs' instructs litigants to stand, direct objections strictly to the Judge, and ensure the Judge actually rules so the record is clear. ([source](https://www.youtube.com/watch?v=nSWI2ZMo1iQ))

### `LAW-118` — trial_hearsay_evidence (`PRIMARY`)
- **DON'T:** DO NOT assume written witness statements or documents are exempt from hearsay, and DO NOT skip objecting when a witness volunteers unsolicited hearsay.
- **WHEN:** Evaluating written bystander statements offered for their truth or listening to live witness answers during direct or cross-examination.
- **WHY:** Out-of-court assertions offered to prove the truth of the matter asserted—whether written by a non-testifying bystander or volunteered spontaneously by a witness—enter the evidentiary record unchecked without cross-examination unless you timely object.
- **PROOF:** Matthew Harris Law, PLLC in '4 Crucial Testimony Tips Every Pro Se Litigant Needs' notes that pro se litigants routinely miss that written bystander statements are hearsay and must object both to hearsay-seeking questions and unsolicited hearsay answers. ([source](https://www.youtube.com/watch?v=nSWI2ZMo1iQ))

### `LAW-120` — trial_exhibit_foundation (`PRIMARY`)
- **DON'T:** DO NOT attempt to admit a photograph into evidence without testimony proving personal presence, accurate depiction, an unaltered original copy, and materiality to the legal claim.
- **WHEN:** Seeking to admit photographic (or audio/video) exhibits such as scene or injury photos during a trial or evidentiary hearing.
- **WHY:** Merely handing over a relevant photo without authenticating testimony from a witness present when it was taken—confirming it accurately depicts the scene with no edits or alterations and ties to the disputed claim—fails foundation and excludes the exhibit.
- **PROOF:** Matthew Harris Law, PLLC in '4 Crucial Testimony Tips Every Pro Se Litigant Needs' sets out the R.A.M. (Relevant, Authentic, Material) foundation for injury photos, requiring presence when taken, accurate depiction, no edits/deletions, and link to the claimed injury. ([source](https://www.youtube.com/watch?v=nSWI2ZMo1iQ))

### `LAW-121` — trial_digital_evidence_foundation (`PRIMARY`)
- **DON'T:** DO NOT try to admit text messages or social media messages using only photo-style accuracy testimony without also establishing who authored the messages.
- **WHEN:** Offering printouts or screenshots of text messages or social media chats into evidence at a hearing or trial.
- **WHY:** Even if a screenshot is relevant, material, and unaltered, failing to lay additional foundation establishing authorship leaves the messages unauthenticated and inadmissible against an objection.
- **PROOF:** Matthew Harris Law, PLLC in '4 Crucial Testimony Tips Every Pro Se Litigant Needs' specifies that text and social media messages require full R.A.M. foundation like photos plus explicit proof of authorship to satisfy authenticity. ([source](https://www.youtube.com/watch?v=nSWI2ZMo1iQ))

### `LAW-122` — courtroom_exhibit_protocol (`PRIMARY`)
- **DON'T:** DO NOT attempt to hand an exhibit to the judge before first showing that exhibit to opposing counsel.
- **WHEN:** Presenting any document, photograph, or physical exhibit to the bench for inspection or admission during a hearing or trial.
- **WHY:** Bypassing opposing counsel violates mandatory adversarial disclosure and inspection rules, causing the judge to refuse the document and halt proceedings while the opponent inspects it.
- **PROOF:** Matthew Harris Law, PLLC in '4 Crucial Testimony Tips Every Pro Se Litigant Needs' explicitly instructs in rapid-fire courtroom tips: 'Don't try to hand the Judge an exhibit that you haven't shown to opposing counsel.' ([source](https://www.youtube.com/watch?v=nSWI2ZMo1iQ))

### `LAW-125` — trial_direct_examination_prep (`PRIMARY`)
- **DON'T:** DO NOT put a client or friendly witness on the stand for direct examination without walking through every exhibit you plan to introduce and its purpose beforehand.
- **WHEN:** Preparing a client or friendly witness to authenticate and testify about contract exhibits during direct examination at trial.
- **WHY:** An unprepared witness who denies recognizing or understanding your own exhibit on direct examination fails to lay evidentiary foundation, disrupts your case narrative, and destroys their credibility in front of the judge or jury.
- **PROOF:** Florida Business Lawyer Rich Sierra (Ep. 95) warns that if counsel asks a client "have you seen this document before?" during direct examination and the unprepared client answers "No, I never seen it before," it creates a disastrous trial surprise. ([source](https://www.youtube.com/watch?v=wTWD-k8XFSM))

### `LAW-126` — deposition_impeachment_prep (`PRIMARY`)
- **DON'T:** NEVER take the witness stand at trial without first re-reading your entire prior deposition transcript and flagging any inaccuracies or changed memories to your attorney.
- **WHEN:** Preparing to give live trial testimony in a breach-of-contract or business litigation case where prior depositions or sworn interrogatory answers exist.
- **WHY:** Opposing counsel hunts for any discrepancy between live testimony and prior sworn deposition or interrogatory answers to impeach your credibility on cross-examination, whereas warning your attorney beforehand lets them rehabilitate the testimony on direct.
- **PROOF:** Florida Business Lawyer Rich Sierra (Ep. 95) emphasizes reviewing your deposition transcript before trial so counsel can rehabilitate any statement that was misconstrued or remembered differently before opposing counsel uses it for impeachment. ([source](https://www.youtube.com/watch?v=wTWD-k8XFSM))

### `LAW-127` — hearsay_evidence_admissibility (`PRIMARY`)
- **DON'T:** DO NOT testify to what a non-party third person told you the opposing side was going to do instead of limiting testimony to personal knowledge or the opposing party's own statements.
- **WHEN:** Examining a witness or testifying at a contract trial about statements concerning breach, non-performance, or refusal to pay.
- **WHY:** Testifying to out-of-court statements by non-party third parties triggers an immediate hearsay objection that the court will sustain, stripping key proof of breach from the record while direct party statements would have been admitted as statements against interest.
- **PROOF:** Florida Business Lawyer Rich Sierra (Ep. 95) contrasts saying "I heard from Johnny that the opposing party was going to breach" (excluded as inadmissible hearsay) against testifying that the opposing party directly told you they would not fulfill the contract or pay (admissible as a statement against interest). ([source](https://www.youtube.com/watch?v=wTWD-k8XFSM))

### `LAW-129` — witness_recollection_refresh (`PRIMARY`)
- **DON'T:** NEVER guess at dates, figures, or contract communications under oath when you cannot recall the answer; state "I do not remember" and use a document to refresh recollection.
- **WHEN:** Blanking on specific details, numbers, or communications under the stress of live direct or cross-examination at trial.
- **WHY:** Guessing under penalty of perjury locks you into inaccurate sworn statements that opposing counsel will immediately contradict using emails, financial records, or your deposition transcript to destroy your credibility.
- **PROOF:** Florida Business Lawyer Rich Sierra (Ep. 95) advises witnesses not to guess under oath on direct or cross-examination, but instead say "I do not remember at this point" and reference an email or financial statement to refresh recollection. ([source](https://www.youtube.com/watch?v=wTWD-k8XFSM))

### `LAW-132` — elements_of_proof_mapping (`PRIMARY`)
- **DON'T:** DO NOT construct a trial argument around general wrongdoing or only a subset of elements while leaving any single required legal element unproved.
- **WHEN:** Structuring the theory of a prosecution, civil claim, or defense at trial where the law defines discrete statutory or common-law elements.
- **WHY:** Winning four out of five required elements still loses the case completely because failing to establish even a single legal element—or failing to knock out one element on defense—decides the ultimate verdict as a matter of law.
- **PROOF:** BlackBeltBarrister illustrates with the five elements of theft that if the defense shows reasonable grounds to believe the accused had permission to take and return an item, both dishonesty and intent to permanently deprive fail, collapsing the entire prosecution. ([source](https://www.youtube.com/watch?v=wsqQkLfGvXo))

### `LAW-133` — criminal_plea_advice_ethics (`PRIMARY`)
- **DON'T:** NEVER advise a client to plead guilty—or refuse to advance their instructed defense—merely because you personally disbelieve their story or view it as far-fetched when they categorically maintain innocence.
- **WHEN:** Advising a criminal defendant on plea selection when the client's factual account appears implausible against strong opposing evidence, yet the client denies committing the offense.
- **WHY:** Pressuring a client who maintains factual innocence into an early guilty plea violates counsel's professional duty; counsel may candidly warn of evidentiary risks, but cannot override categorical instructions of innocence with personal disbelief.
- **PROOF:** BlackBeltBarrister explains that even when defense counsel advises a client that their far-fetched defense is unlikely to succeed against the evidence, if the client categorically insists they did not commit the offense, counsel's duty is to advise a not-guilty plea and present the instructed case. ([source](https://www.youtube.com/watch?v=wsqQkLfGvXo))

### `LAW-134` — opinion_evidence_admissibility (`PRIMARY`)
- **DON'T:** DO NOT rely on counsel's personal opinion or lay assertions in court to establish facts, reasonableness, or damages outside narrow statutory and evidentiary exceptions.
- **WHEN:** Making submissions or presenting evidence on liability, excessive force, or settlement valuation in court proceedings.
- **WHY:** Substituting counsel's personal belief for objective precedent, studies, or properly qualified expert testimony fails to advance the legal argument and gets dismissed as unsupported opinion by the tribunal.
- **PROOF:** BlackBeltBarrister states that personal opinions carry zero advocacy weight in court except for a victim's subjective fear where relevant to the offense, qualified expert opinion (such as a 30-year 6th-degree black belt on martial-arts self-defense force), or counsel's required opinion for court approval of an infant settlement. ([source](https://www.youtube.com/watch?v=wsqQkLfGvXo))

### `LAW-135` — statutory_definition_precedent (`PRIMARY`)
- **DON'T:** DO NOT assume an everyday tool or item satisfies or escapes a statutory definition based on common-sense appearance without checking binding case precedent on that exact object.
- **WHEN:** Charging, defending, or conceding statutory element coverage involving everyday objects under specialized criminal or regulatory statutes.
- **WHY:** Judicial precedent draws technical statutory boundaries that diverge from everyday intuition; proceeding under the wrong statutory classification (e.g., pointed article vs. offensive weapon for self-defense) results in failure to prove the charged offense.
- **PROOF:** BlackBeltBarrister cites precedent under Section 139 of the Criminal Justice Act 1988 holding that a butter knife is a bladed article whereas a screwdriver is not a pointed article, making the specific charged offense dependent on that precedent. ([source](https://www.youtube.com/watch?v=wsqQkLfGvXo))

### `LAW-001` — audit_independence_governance (`ENCYC`)
- **DON'T:** DO NOT yield to client executive pressure to ignore high-risk accounting practices or reporting irregularities during an external audit.
- **WHEN:** When serving as external auditor for a major corporate client whose management pushes aggressive accounting treatments or conceals risk from its audit committee.
- **WHY:** Compromising audit independence to appease management makes the firm the primary enabler of the resulting audit failure; when the client's fraud collapses, legal and reputational fallout can destroy the entire auditing firm.
- **PROOF:** Dissolution of Arthur Andersen—previously one of the five largest accounting firms in the world—after Enron executives pressured it to ignore high-risk accounting issues leading to the October 2001 audit failure. ([source](https://en.wikipedia.org/wiki/Enron_scandal))

### `LAW-004` — contract_drafting (`ENCYC`)
- **DON'T:** DO NOT leave breach remedies unliquidated ("at large") when performance failure inflicts intangible harm that parties could reasonably estimate by averaging likely costs in advance.
- **WHEN:** Drafting contracts covering specific breaches (such as late performance) whose real-world losses are intangible or depend on complex post-breach contingencies.
- **WHY:** Omitting a liquidated damages clause leaves recoverable compensation "at large," forcing costly post-breach litigation or tribunal valuation in a domain where courts struggle to quantify fair intangible damages.
- **PROOF:** English Hop Growers v. Dering, 2 KB 174, CA (1928) and common-law liquidated damages doctrine, validating pre-agreed averaged damages where actual harm is intangible. ([source](https://en.wikipedia.org/wiki/Liquidated_damages))

### `LAW-005` — contract_enforceability (`ENCYC`)
- **DON'T:** DO NOT use superior bargaining power, counterparty lack of alternatives, or asymmetric knowledge to impose overwhelmingly one-sided terms with grossly inadequate consideration.
- **WHEN:** When contracting with counterparties disadvantaged by age, mental capacity, lack of choice, informational asymmetry, or severe bargaining-power imbalance.
- **WHY:** Courts scrutinize the circumstances at formation; if consideration is blatantly inadequate or terms are so one-sided as to be contrary to good conscience, the doctrine of unconscionability voids the agreement and prevents the dominant party from keeping the benefit.
- **PROOF:** Common law and Australian unconscionable dealing doctrine refusing enforcement of contracts formed under extreme bargaining disparity, impaired capacity, or deceit. ([source](https://en.wikipedia.org/wiki/Unconscionability))

### `LAW-006` — contract_enforcement (`ENCYC`)
- **DON'T:** DO NOT give informal, non-contractual assurances waiving a legal right (such as promising a tenant you will not terminate a lease) if you intend to retain the right to enforce it later.
- **WHEN:** In common-law jurisdictions where a counterparty can foreseeably spend money or alter their position in reliance on your assurance.
- **WHY:** Even when an assurance lacks formal consideration or contract validity, promissory estoppel precludes you from asserting the waived right once the counterparty incurs detrimental reliance expenditure and reversing your word becomes inequitable.
- **PROOF:** Common-law and equity doctrine of promissory estoppel, barring landlords from exercising termination rights after tenants rely on non-contractual promises to improve premises. ([source](https://en.wikipedia.org/wiki/Estoppel))

### `LAW-007` — contract_formation (`ENCYC`)
- **DON'T:** NEVER publish advertisements promising a fixed monetary payout upon specified product failure or performance criteria while treating the claim as non-binding puffery.
- **WHEN:** Marketing consumer goods or promotions with objective usage instructions and a definite monetary reward for failure or performance.
- **WHY:** Specific, verifiable conditions plus a definite reward convert advertising puffery into a binding unilateral offer; any member of the public who performs the stated terms supplies acceptance and consideration, creating an enforceable payout obligation.
- **PROOF:** Carlill v. Carbolic Smoke Ball Co. [1893] 1 QB 256, holding the manufacturer liable for £100 rewards to flu-stricken buyers who used the smoke ball as advertised. ([source](https://en.wikipedia.org/wiki/Carlill_v_Carbolic_Smoke_Ball_Co))

### `LAW-008` — contract_formation_formalities (`ENCYC`)
- **DON'T:** DO NOT rely on oral agreements or unsigned drafts for prenuptial agreements or contracts governed by a statute of frauds.
- **WHEN:** When entering contracts in consideration of marriage (such as prenuptial agreements) or other statutorily enumerated contract classes in common law or equivalent civil law jurisdictions.
- **WHY:** A statute of frauds bars judicial enforcement unless the agreement is memorialized in writing with sufficient terms and signed specifically by the party against whom enforcement is sought, rendering oral promises legally void against challenge.
- **PROOF:** Statute of Frauds (29 Chas. 2 c. 3, 1677) and modern common law / civil code equivalents mandating signed writings for contracts in consideration of marriage and other covered categories. ([source](https://en.wikipedia.org/wiki/Statute_of_frauds))

### `LAW-009` — contract_interpretation (`ENCYC`)
- **DON'T:** DO NOT leave agreed deal terms as prior verbal understandings once you execute a final written contract.
- **WHEN:** When executing a final integrated written contract in a common law jurisdiction after prior oral negotiations.
- **WHY:** Under the parol evidence rule, extrinsic evidence of prior oral discussions is inadmissible to vary, contradict, or establish a different intent from the finalized writing, stripping legal force from any verbal concessions omitted from the signed text.
- **PROOF:** Common law parol evidence rule (substantive contract rule in the US; rule of evidence in England) excluding prior oral negotiation statements from altering written contracts. ([source](https://en.wikipedia.org/wiki/Parol_evidence_rule))

### `LAW-010` — contract_negotiation_liability (`ENCYC`)
- **DON'T:** DO NOT make false or misleading statements of fact during pre-contractual negotiations to induce a counterparty to enter an agreement.
- **WHEN:** When making factual claims during commercial negotiations in common law jurisdictions that a counterparty relies on in deciding to contract.
- **WHY:** Inducing a contract through a false or misleading statement of fact gives the misled party a right to rescind the entire contract and/or recover damages in tort and equity.
- **PROOF:** Common law misrepresentation doctrine and the Misrepresentation Act 1967 (England and Wales), adopted in the US, India, and other common law jurisdictions. ([source](https://en.wikipedia.org/wiki/Misrepresentation))

### `LAW-011` — contract_negotiation_terms (`ENCYC`)
- **DON'T:** DO NOT give emphatic pre-contractual reassurances as the party with superior expertise under the assumption that pre-signing sales statements cannot create contractual liability.
- **WHEN:** When negotiating a deal where you possess superior domain expertise, offer explicit reassurances, and the counterparty visibly relies on your statement.
- **WHY:** Courts evaluate expertise, reliance, speaker reassurances, and trade norms to elevate pre-contractual representations into binding contract terms—exposing the speaker to full breach-of-contract remedies even if they viewed the remarks as informal negotiation talk.
- **PROOF:** Common law test for incorporation of pre-contractual representations (relative expertise, counterparty reliance, speaker reassurances, and trade custom), triggering full breach-of-contract remedies. ([source](https://en.wikipedia.org/wiki/Misrepresentation))

### `LAW-012` — contract_remedies (`ENCYC`)
- **DON'T:** DO NOT withhold special operational urgency or downstream shutdown dependencies from a carrier or vendor when contracting for delivery or performance.
- **WHEN:** Entering a commercial contract where breach or late delivery will trigger extraordinary consequential losses unknown to a counterparty performing a routine service.
- **WHY:** Under the Hadley foreseeability rule, a breaching party is liable only for losses foreseeable from information available to them at contract formation; uncommunicated special knowledge bars recovery of consequential lost business profits.
- **PROOF:** Hadley v. Baxendale [1854] EWHC J70, where millers shipping a broken steam-engine crankshaft for £2 4s could not recover lost mill profits caused by delivery delay. ([source](https://en.wikipedia.org/wiki/Hadley_v_Baxendale))

### `LAW-014` — corporate_governance (`ENCYC`)
- **DON'T:** DO NOT rely on business judgment rule deference or non-price corporate-preservation defenses once a company's sale or break-up is inevitable.
- **WHEN:** A Delaware corporation enters Revlon territory ("in play") where a sale or break-up is inevitable.
- **WHY:** The board's fiduciary duty narrows from defending the corporate entity to maximizing immediate stockholder value; courts replace deferential business judgment review with heightened reasonableness scrutiny strictly measured against securing the highest available sale price.
- **PROOF:** Revlon, Inc. v. MacAndrews & Forbes Holdings, Inc., 506 A.2d 173 (Del. 1986), where the Delaware Supreme Court stripped business judgment deference and required boards to act solely as price-maximizing auctioneers. ([source](https://en.wikipedia.org/wiki/Revlon%2C_Inc._v._MacAndrews_%26_Forbes_Holdings%2C_Inc.))

### `LAW-015` — corporate_governance (`ENCYC`)
- **DON'T:** DO NOT explicitly declare or structure corporate operations to benefit employees or customers at the expense of shareholder returns without a rational link to benefiting the corporation as a whole.
- **WHEN:** Operating a for-profit corporation (including Delaware-domiciled corporations) while holding large cash surpluses, even as president and majority stockholder.
- **WHY:** Shareholder primacy binds directors; while the business judgment rule gives wide latitude when decisions plausibly benefit the corporation long-term, openly repudiating shareholder profit strips that rationale and invites judicial remedies favoring shareholders.
- **PROOF:** Dodge v. Ford Motor Co., 204 Mich. 459, 170 N.W. 668 (1919), compelling Ford to prioritize shareholder interests despite $60M in surplus after Henry Ford publicly ended special dividends to cut Model T prices and raise wages. ([source](https://en.wikipedia.org/wiki/Dodge_v._Ford_Motor_Co.))

### `LAW-016` — corporate_governance_accounting (`ENCYC`)
- **DON'T:** DO NOT conceal corporate liabilities in special purpose entities (SPEs) and misuse mark-to-market accounting while withholding high-risk practices from the board and audit committee.
- **WHEN:** When managing debt, failed projects, and financial reporting at a public corporation subject to board audit oversight.
- **WHY:** Off-balance-sheet SPEs and aggressive mark-to-market recognition mask true insolvency and mislead internal governance checks; once the hidden debt is exposed, market confidence evaporates instantaneously, triggering bankruptcy and catastrophic securities-fraud liability.
- **PROOF:** Enron Corporation (October 2001), where CFO Andrew Fastow and executives hid billions in debt via SPEs and mark-to-market misuse, causing the largest US bankruptcy reorganization at the time, stock collapse from US$90.75/share, and a $40 billion shareholder lawsuit ($7.2B partial recovery). ([source](https://en.wikipedia.org/wiki/Enron_scandal))

### `LAW-017` — corporate_liability (`ENCYC`)
- **DON'T:** NEVER incorporate a wholly owned, one-person company to compete against a former employer as a workaround for a personal non-compete obligation.
- **WHEN:** A former director or employee bound by an active personal covenant not to compete sets up and wholly controls a new corporate entity in the same line of business.
- **WHY:** Although a corporation is ordinarily a separate legal person, courts pierce the corporate veil when a single-owner entity acts as a "sham" or "cover," attributing the corporation's competitive acts directly to the controlling individual as a personal breach.
- **PROOF:** Common-law veil-piercing precedent cited in corporate personhood doctrine, treating one-person competitive entities formed by departing bound directors as shams. ([source](https://en.wikipedia.org/wiki/Piercing_the_corporate_veil))

### `LAW-028` — intellectual_property_copyright (`ENCYC`)
- **DON'T:** DO NOT assume an individual creator retains copyright over works produced while acting as an employee within the scope of their job duties.
- **WHEN:** When creating copyrightable works as an employee performing assigned job duties in the US, UK, India, or equivalent corporate-authorship jurisdictions.
- **WHY:** The work-for-hire doctrine overrides the default rule that the actual creator owns copyright, automatically vesting legal authorship and initial copyright ownership in the employer rather than the creator.
- **PROOF:** US Copyright Act of 1976 ("work made for hire" definition for works prepared by employees within job scope) and parallel UK and Indian "first owner of copyright" statutes. ([source](https://en.wikipedia.org/wiki/Work_for_hire))

### `LAW-029` — intellectual_property_trade_secrets (`ENCYC`)
- **DON'T:** DO NOT allow trade-secret formulas, processes, or proprietary business information to become generally known, readily ascertainable, or unprotected by NDAs and active secrecy controls.
- **WHEN:** When protecting valuable unregistered formulas, manufacturing processes, or business methods as trade secrets instead of patents or copyrights.
- **WHY:** Because trade secrets have no formal registration, protection lasts indefinitely only so long as the information remains non-public, not readily ascertainable, and actively guarded via NDAs and secrecy measures; any lapse destroys trade-secret status and forfeits misappropriation remedies.
- **PROOF:** Legal framework for trade secret protection (e.g., Coca-Cola formula, KFC recipe, Zildjian cymbal formula), where indefinite protection persists only while secrecy and NDAs are maintained. ([source](https://en.wikipedia.org/wiki/Trade_secret))

## Tier A — Empirical Failure Modes & Postmortems (35)

### `LAW-045` — contract_drafting (`PRIMARY`)
- **DON'T:** DO NOT draft commercial contracts with center-embedded clauses and archaic boilerplate ("Party of the first part") solely because judges and opposing lawyers can parse them.
- **WHEN:** Authoring agreements intended to govern operational compliance between parties and prevent interpretive disputes.
- **WHY:** Center-embedded clauses occur at over twice the rate in contracts compared to other professional writing and introduce long-distance syntactic dependencies that degrade recall and comprehension, lowering compliance with party intent and inflating future litigation costs.
- **PROOF:** Martínez, Mollica, and Gibson's Ig Nobel-winning psycholinguistic study "Poor writing, not specialized concepts, drives processing difficulty in legal language," cited in Law StackExchange #84561. ([source](https://law.stackexchange.com/a/84561))

### `LAW-046` — contract_execution (`PRIMARY`)
- **DON'T:** DO NOT adopt a simple, low-entropy symbol (such as a smiley face `:-)`) as your legal signature on official IDs and binding contracts.
- **WHEN:** Signing legally binding agreements or establishing an exemplar signature on government identification like a driver's license.
- **WHY:** Because any mark intended to represent the signer and tied to an ID exemplar legally binds them under Black's Law Dictionary, a trivial symbol makes forgery effortless for bad actors while triggering chronic third-party verification rejections and friction.
- **PROOF:** Law StackExchange #38348 citing Black's Law Dictionary (4th ed.) on a driver's-license smiley-face mark qualifying as a legally binding signature. ([source](https://law.stackexchange.com/a/38348))

### `LAW-047` — contract_formation (`PRIMARY`)
- **DON'T:** DO NOT attempt to bind retail buyers to arbitration or litigation waivers via post-purchase text messages or unilateral after-the-fact notices.
- **WHEN:** After an over-the-counter, cash, unsigned sale of off-the-shelf retail goods has already concluded at checkout.
- **WHY:** A seller cannot retroactively impose new contractual terms after contract formation and performance are complete; post-sale unilateral declarations lack mutual assent and fail to waive the customer's right to sue.
- **PROOF:** Law StackExchange #80052 (Ohio brick-and-mortar cash purchase where the store collected a phone number and later texted a binding-arbitration claim). ([source](https://law.stackexchange.com/a/80052))

### `LAW-049` — copyright_trademark_framing (`PRIMARY`)
- **DON'T:** DO NOT frame or inline-embed a third-party webpage inside your own site's UI so that it appears to belong to your site.
- **WHEN:** When rendering external third-party web pages inside frames under your own domain or site branding.
- **WHY:** Presenting another operator's webpage inside your own site's chrome misrepresents origin and displays protected content without authorization, creating concurrent exposure under both copyright infringement and trademark source-confusion claims.
- **PROOF:** US and EU linking/framing legal doctrine distinguishing permitted standalone hyperlinks from actionable framing under copyright and trademark law. ([source](https://law.stackexchange.com/a/64238))

### `LAW-050` — corporate_veil_liability (`PRIMARY`)
- **DON'T:** Do not take out personal or consumer loans, borrow from family, sell personal assets (such as your car), restructure debts, or negotiate directly with corporate creditors before having a personal attorney review every contract.
- **WHEN:** A Delaware C-Corp startup fails with unpaid business debts (e.g., $9k due in 12 days) and creditors are demanding immediate payment.
- **WHY:** Corporate debts belong to the Delaware C-Corp rather than the founder personally unless personal guarantees exist; creditors push urgently to get paid first out of shrinking assets, and rushing to negotiate, restructure, or pay with personal credit voluntarily attaches your personal credit and assets to business liabilities.
- **PROOF:** Ask HN thread "My startup failed. $9k in debt and need to pay most of it in 12 days." (id=1724247), comments by [tptacek] and [jimdotrose] recounting $9k corporate debt wind-down pressure. ([source](https://news.ycombinator.com/item?id=1724247))

### `LAW-051` — debt_collection_disputes (`PRIMARY`)
- **DON'T:** Do not send a cease-and-desist notice to a debt collection agency via unverified standard mail or rely on informal phone disputes.
- **WHEN:** Third-party collection agencies contact you or threaten credit reporting over a disputed or business-originated debt.
- **WHY:** Collection agencies frequently deny ever receiving unverified notices; without registered mail and a return receipt, you lack legal proof putting them on the hook if they subsequently call or report the debt to credit reporting agencies.
- **PROOF:** Ask HN thread "My startup failed. $9k in debt and need to pay most of it in 12 days." (id=1724247), comment by [lzw] detailing collection-agency cease-and-desist mechanics. ([source](https://news.ycombinator.com/item?id=1724247))

### `LAW-052` — employment_contracts (`PRIMARY`)
- **DON'T:** DO NOT cancel or refuse promised interview travel and lodging reimbursement after a job candidate has begun the journey, even without a formal written contract.
- **WHEN:** US or EU hiring after an employer offers (in writing, orally, or through conduct) to cover interview travel costs and before any timely revocation reaches the candidate.
- **WHY:** No formal written document is needed to bind the promise; once the offer elicits a meeting of the minds and the candidate starts traveling without timely notice of withdrawal, canceling return tickets or withholding reimbursement is an actionable breach of contract.
- **PROOF:** Law StackExchange #36261 analysis of the Workplace SE "Potential Employer Cancels Return Flight" incident in US and EU contract law. ([source](https://law.stackexchange.com/a/36261))

### `LAW-053` — employment_contracts (`PRIMARY`)
- **DON'T:** DO NOT misrepresent credentials on your CV or incur interview travel expenses after receiving timely notice that the reimbursement offer was withdrawn.
- **WHEN:** Accepting an employer's informal commitment to pay or reimburse interview travel and lodging in US or EU jurisdictions.
- **WHY:** Intentional CV misrepresentations destroy the mutual meeting of the minds, rendering the reimbursement agreement voidable by the employer, while incurring expenses after timely withdrawal notice renders the agreement void.
- **PROOF:** Law StackExchange #36261 contract-law analysis distinguishing void and voidable travel reimbursement agreements. ([source](https://law.stackexchange.com/a/36261))

### `LAW-054` — employment_law (`PRIMARY`)
- **DON'T:** DO NOT terminate an employee for misconduct or presume degree-mill fraud solely because a post-hire HR audit flags their disclosed alma mater as unaccredited.
- **WHEN:** An employee truthfully presented the degree document they hold during hiring and the employer failed to vet institutional accreditation pre-hire.
- **WHY:** Without a false representation by the employee, a misconduct firing lacks factual basis; moreover, treating "unaccredited" as synonymous with "fraudulent" ignores minority-serving or innovative schools facing biased or bureaucratic state accreditation barriers, exposing the employer to discrimination liability if acting on assumption rather than facts.
- **PROOF:** Law StackExchange #30586 post-hire HR audit scenario involving an employee with a genuine BA document from an unaccredited college and no false hiring claim. ([source](https://law.stackexchange.com/a/30586))

### `LAW-055` — employment_law (`PRIMARY`)
- **DON'T:** DO NOT pursue criminal theft charges in U.S. jurisdictions to recover withheld final wages or unpaid employer debts.
- **WHEN:** Seeking legal recovery when an employer refuses to pay a departing or terminated worker's final paycheck in standard U.S. jurisdictions (absent specific wage-theft criminalization statutes).
- **WHY:** Criminal theft requires dispossession—taking property the victim already possessed; failing to pay owed compensation that the employee never possessed lacks dispossession and is legally an unpaid debt (civil breach of contract), not a criminal offense.
- **PROOF:** Law StackExchange #63854 comparing a bank employee sneaking cash (criminal court) against a bank owner withholding a final paycheck (civil court). ([source](https://law.stackexchange.com/a/63854))

### `LAW-056` — intellectual-property (`PRIMARY`)
- **DON'T:** DO NOT assume a trademark on a color (even a famously enforced corporate color like UPS brown) grants cross-industry ownership or prevents unrelated businesses from using that color.
- **WHEN:** Evaluations of color trademark scope outside the registrant's industry or in non-confusing contexts (distinct from copyright or absolute property ownership).
- **WHY:** A color trademark only protects a specific custom ink recipe or color combination to prevent brand confusion within the registrant's particular industry; it confers no monopoly over the color in separate industries or non-confusing uses.
- **PROOF:** Law Stack Exchange IP analysis of UPS's "color brown" trademark disclaimer, custom ink-recipe registration, and Freakonomics commentary on fashion color trademarks. ([source](https://law.stackexchange.com/a/6687))

### `LAW-057` — international_licensing (`PRIMARY`)
- **DON'T:** DO NOT negotiate regional-only content licensing contracts when building a media platform intended to expand internationally.
- **WHEN:** Signing early distribution or streaming rights with studios and content owners prior to cross-border scaling.
- **WHY:** Geographically restricted rights structurally bottleneck international rollout and force you to engineer and maintain complex IP geolocation and advanced proxy-detection infrastructure demanded by Hollywood licensors.
- **PROOF:** Former Netflix employee ("jedberg") in the BlackOakTV Launch HN thread (id=28087309), noting that non-global licensing slowed Netflix's international expansion and triggered studio mandates for strict IP and proxy blocking. ([source](https://news.ycombinator.com/item?id=28087309))

### `LAW-058` — liability (`PRIMARY`)
- **DON'T:** DO NOT limit your refusal of a manager's unlawful copyright-infringement order to verbal pushback or company-hosted records alone.
- **WHEN:** An employee refusing a supervisor's or company owner's directive to install pirated software or commit another illegal commercial act.
- **WHY:** A manager willing to order criminal copyright infringement may also alter or purge internal corporate emails or logs, leaving the employee without corroborating proof of refusal if enforcement or litigation follows.
- **PROOF:** Law Stack Exchange procedural guidance advising employees to email statutory objections (CCing HR in large firms) and keep a printed copy off-premises against employer evidence tampering. ([source](https://law.stackexchange.com/a/37253))

### `LAW-059` — non-compete (`PRIMARY`)
- **DON'T:** NEVER reply to an ex-employer's speculative trade-secret accusation to "prove your innocence," explain your clean-room build, or argue that overlapping features are public domain.
- **WHEN:** Receiving a cease-and-desist or trade-secret allegation from a former employer that has not inspected your code or identified specific misappropriated secrets.
- **WHY:** The legal burden is on the accuser to plead and prove specific misappropriation; even an innocuous denial naming shared domain features creates factual admissions linking your prior employment to your new product and subsidizes the accuser's discovery at your expense.
- **PROOF:** Law Stack Exchange trade-secret dispute analysis showing how defending "Managing patients, Exams, Bills" as public knowledge admits feature overlap and relieves the plaintiff of months of cross-border discovery. ([source](https://law.stackexchange.com/a/4172))

### `LAW-060` — non-compete (`PRIMARY`)
- **DON'T:** DO NOT assume existing at-will W2 employment immunizes you from being pressured into signing a non-compete after your employer is acquired.
- **WHEN:** An at-will W2 employee (no fixed-term contract) in a jurisdiction like Delaware following a corporate takeover by a larger buyer.
- **WHY:** While an acquirer cannot physically force a signature, it can lawfully condition continued at-will employment, bonuses, promotions, or job duties on signing—terminating or reassigning refusers on its own timetable.
- **PROOF:** Law Stack Exchange corporate acquisition analysis of Delaware at-will W2 employees facing mandatory post-takeover non-compete demands. ([source](https://law.stackexchange.com/a/45313))

### `LAW-061` — non-compete (`PRIMARY`)
- **DON'T:** DO NOT expose the acquiring company's client lists or trade secrets to acquired at-will employees before securing their non-compete signatures, nor assume you can compel signatures without incentives or termination leverage.
- **WHEN:** Integrating acquired at-will W2 employees in Delaware during a corporate takeover before post-merger restrictive covenants are executed.
- **WHY:** Firing employees who refuse to sign releases them immediately into the labor market as potential competitors; if they were already exposed to the buyer's proprietary client data or trade secrets before signing, the buyer loses the very protection it sought.
- **PROOF:** Law Stack Exchange M&A employment analysis detailing why acquirers must gate Big Company client/trade-secret access when firing non-signing holdouts puts them into the market as competitors. ([source](https://law.stackexchange.com/a/45313))

### `LAW-100` — post_hire_restrictive_covenants (`PRIMARY`)
- **DON'T:** DO NOT blindly sign or obey a non-compete presented by an employer after you have already been hired without evaluating whether to ignore it or demand explicit contract changes.
- **WHEN:** An existing employer presents a new non-compete or restrictive covenant to sign after you have already started employment.
- **WHY:** Treating a post-hire restrictive demand as an unnegotiable pre-condition forfeits your ability to push back for carve-outs or walk away from a non-binding document, needlessly constraining your future job mobility.
- **PROOF:** HN Veteran mindslight in 'Ask HN: Recruiters want people who do side projects, yet contracts forbid them?' (id=27843198) specifically notes that post-hire non-competes can often be ignored depending on context or directly modified on request. ([source](https://news.ycombinator.com/item?id=27843198))

### `LAW-102` — employee_ip_side_projects (`PRIMARY`)
- **DON'T:** NEVER build a side project that competes with your employer's product, flaunt high-upside work internally, or make internal enemies while bound by a refusal-to-remove IP assignment clause.
- **WHEN:** Working on independent side projects under an employer whose standard contract refuses to remove side-project ownership clauses.
- **WHY:** Although employers rarely audit routine side projects, direct product overlap, breakout revenue, or a hostile coworker tipping off management suddenly makes litigation financially and politically worth pursuing against you.
- **PROOF:** HN Veteran aahortwwy in 'Ask HN: Recruiters want people who do side projects, yet contracts forbid them?' (id=27843198) explains that employers are neither omniscient nor omnipotent, and pursue side projects only when visibility, competition, massive success, or internal enemies make enforcement worth the effort. ([source](https://news.ycombinator.com/item?id=27843198))

### `LAW-103` — exempt_oncall_shift_contracts (`PRIMARY`)
- **DON'T:** DO NOT accept a salaried, non-hourly IT or logistics support role with a mandate that you personally own any issue arriving during your shift without strict handoff cutoffs.
- **WHEN:** Taking a salaried operations, support, or on-call software role covering rotating 8-hour or 12-hour shifts without hourly overtime compensation.
- **WHY:** Without hourly pay incentives or hard shift-handoff boundaries, management forces you to absorb spillover incidents past shift end, turning nominal 8- or 12-hour shifts into unpaid 20+ hour marathons with chronic sleep loss and zero off-desk autonomy.
- **PROOF:** HN Veteran johnward in 'Ask HN: Company got acquired, new contract seems oppressive' (id=9729916) recounts how a $40k/year salaried logistics support role with 12-hour rotating shifts and mandatory issue-ownership regularly stretched into 20+ hour shifts and forced phone availability even on the toilet. ([source](https://news.ycombinator.com/item?id=9729916))

### `LAW-104` — noncompete_hiring_risk (`PRIMARY`)
- **DON'T:** DO NOT assume a non-compete is harmless just because it would not legally hold up or apply to your next role; prospective employers routinely screen out candidates over litigation spillover risk.
- **WHEN:** Signing a non-compete on the assumption that its narrow scope or questionable enforceability means it cannot block future job offers.
- **WHY:** New employers do not wait for a court verdict to test validity; because any third party can be named in a suit and forced to pay defense fees to prove innocence, hiring managers reject non-compete-encumbered candidates on sight.
- **PROOF:** HN Veterans johnward and ghaff in 'Ask HN: Company got acquired, new contract seems oppressive' (id=9729916) describe how prospective employers ask about prior non-competes during hiring and refuse to hire candidates to avoid paying legal fees just to prove non-involvement in a lawsuit. ([source](https://news.ycombinator.com/item?id=9729916))

### `LAW-105` — b2b_client_nonpoach_clauses (`PRIMARY`)
- **DON'T:** DO NOT plan a career move from a consulting or vendor role to a client organization without checking vendor-client non-poach clauses that bar hiring for multi-year windows such as 2 years.
- **WHEN:** Working as an employee or contractor for a vendor or consultancy on a customer project while eyeing a full-time transition to that customer.
- **WHY:** Even without an individual non-compete, upstream B2B non-poach agreements contractually forbid the client from hiring project personnel for years, killing direct job offers from the customer you impressed.
- **PROOF:** HN Veteran johnward in 'Ask HN: Company got acquired, new contract seems oppressive' (id=9729916) notes that B2B service agreements frequently prohibit customers from poaching or hiring any worker who worked on their project within the past 2 years. ([source](https://news.ycombinator.com/item?id=9729916))

### `LAW-106` — california_noncompete_disclosure (`PRIMARY`)
- **DON'T:** DO NOT volunteer or hand over copies of legally void non-compete agreements to a future employer when your jurisdiction (such as California) strips those clauses of legal force.
- **WHEN:** Interviewing with a new employer in a jurisdiction like California where a previously signed non-compete is legally void and unrequested.
- **WHY:** Volunteering unenforceable paperwork triggers risk-averse HR rejections due to the chilling effect of potential litigation, turning a legally meaningless clause into a self-inflicted hiring disqualification.
- **PROOF:** HN Veteran throwaway549328 in 'Ask HN: Company got acquired, new contract seems oppressive' (id=9729916) advises against disclosing or sharing past employment contracts containing non-competes that carry zero legal significance in California. ([source](https://news.ycombinator.com/item?id=9729916))

### `LAW-107` — european_performance_termination (`PRIMARY`)
- **DON'T:** NEVER sign an employment contract with undefined underperformance termination terms without clarifying after-hours expectations, and in Europe do not concede termination without documented cause and remediation steps.
- **WHEN:** Evaluating performance clauses in an employment contract or facing a performance-based dismissal dispute, especially under European labor protections.
- **WHY:** Unbounded 'performance' definitions let managers rebrand refusal of 8 pm meetings or weekend phone calls as fireable underperformance, whereas demanding documented proof and prior corrective steps blocks arbitrary dismissal where statutory protections apply.
- **PROOF:** HN Veteran 6t6t6 in 'Ask HN: Company got acquired, new contract seems oppressive' (id=9729916) warns that employers define 'not performing' as refusing 8 pm meetings or weekend calls, while many European jurisdictions require employers to prove reasons and prior corrective steps before firing. ([source](https://news.ycombinator.com/item?id=9729916))

### `LAW-108` — independent_contracting_pipeline (`PRIMARY`)
- **DON'T:** DO NOT launch an independent contracting practice assuming technical delivery will consume most of your time; landing retainer clients takes more work than the coding itself unless you build cross-domain partnerships.
- **WHEN:** Transitioning from salaried software engineering into solo consulting or independent contracting aimed at recurring monthly retainers.
- **WHY:** Without an active sales channel or cross-domain referral partners, billable engineering stalls between engagements because sourcing qualified retainer clients demands more hours and effort than fulfilling the contracts themselves.
- **PROOF:** HN Veteran pythonbase (15 years contracting) in 'Ask HN: How do you start contracting?' (id=29864014) reports that finding clients—especially monthly retainer clients—requires more work than the actual engineering task and recommends cross-selling partnerships in marketing, business dev, and finance. ([source](https://news.ycombinator.com/item?id=29864014))

### `LAW-112` — trial_cross_examination (`PRIMARY`)
- **DON'T:** DO NOT ask open-ended questions starting with who, what, where, when, why, how, describe, or explain during cross-examination of an adverse witness.
- **WHEN:** Cross-examining an opposing party or adverse witness whose certainty or factual account you are trying to undermine at trial.
- **WHY:** Open questions hand narrative control back to an adverse witness, allowing them to explain away inconsistencies, volunteer damaging context, or reinforce their own credibility instead of giving constrained confirmations.
- **PROOF:** BlackBeltBarrister in 'Chief Evidence & Cross Examination EXPLAINED by British Barrister!' instructs advocates to strip out who/what/where/when/why/how/describe in cross-examination and use closed tag questions ('that's right, isn't it'). ([source](https://www.youtube.com/watch?v=gib1wj5oUIM))

### `LAW-113` — trial_cross_examination (`PRIMARY`)
- **DON'T:** DO NOT jump straight to asking an interested witness to concede your ultimate conclusion in cross-examination without first locking in incremental closed factual premises.
- **WHEN:** Cross-examining a complainant or interested party on a contested ultimate point such as eyewitness identification certainty.
- **WHY:** An interested witness desperately wants to confirm their claim and will flatly deny the conclusion question; without prior locked-in factual admissions creating a logical inference, you are left with a bare denial that helps the opponent.
- **PROOF:** BlackBeltBarrister in 'Chief Evidence & Cross Examination EXPLAINED by British Barrister!' demonstrates locking in closed visibility steps (late at night, dark, busy street, passing vehicles, rain, glasses) before asking 'you cannot be 100% certain', noting complainants usually deny the conclusion itself. ([source](https://www.youtube.com/watch?v=gib1wj5oUIM))

### `LAW-115` — pro_se_trial_preparation (`PRIMARY`)
- **DON'T:** DO NOT improvise pro se narrative testimony by 'telling your story' without first writing out explicit element-by-element questions and answers.
- **WHEN:** Preparing to testify in the narrative as a self-represented (pro se) plaintiff or defendant without co-counsel questioning you.
- **WHY:** Without another person guiding you, narrative testimony makes you misspeak, lose your place, or omit essential facts required to prove your claim's legal elements (or disprove the plaintiff's elements), causing you to lose an otherwise winnable case.
- **PROOF:** Matthew Harris Law, PLLC (12 years trial experience) in '4 Crucial Testimony Tips Every Pro Se Litigant Needs' explains that pro se litigants ruin winnable cases by winging a story instead of drafting Q&As rolled into statements proving every legal element. ([source](https://www.youtube.com/watch?v=nSWI2ZMo1iQ))

### `LAW-116` — trial_cross_examination (`PRIMARY`)
- **DON'T:** DO NOT pack multiple facts into a single cross-examination question; restrict every leading question to exactly one fact.
- **WHEN:** Framing leading questions ('Isn't it true that...', 'You'd agree with me that...') during cross-examination of an adverse witness.
- **WHY:** Bundling multiple facts into one question lets a hostile witness reject the whole premise over one disputed detail, forfeiting clean 'yes' admissions on the individual uncontested facts and muddying the record.
- **PROOF:** Matthew Harris Law, PLLC in '4 Crucial Testimony Tips Every Pro Se Litigant Needs' states that 'the best cross-examination only asks one fact per question' and advises asking more short questions to maximize 'yes' answers. ([source](https://www.youtube.com/watch?v=nSWI2ZMo1iQ))

### `LAW-119` — trial_objections_procedure (`PRIMARY`)
- **DON'T:** DO NOT let a witness's non-responsive dodge or unsolicited extra commentary pass unchallenged; object 'non-responsive' and re-ask the original question.
- **WHEN:** Questioning an opposing or evasive witness who avoids answering the specific question asked or volunteers additional unrequested narrative.
- **WHY:** If you accept an evasive or padded answer without a non-responsive objection, the witness's extraneous commentary remains in evidence against you and the record lacks a direct answer to the material fact you needed to establish.
- **PROOF:** Matthew Harris Law, PLLC in '4 Crucial Testimony Tips Every Pro Se Litigant Needs' warns that failing to object non-responsive lets extraneous unhelpful information into evidence while leaving your question unanswered until you re-ask it. ([source](https://www.youtube.com/watch?v=nSWI2ZMo1iQ))

### `LAW-123` — courtroom_exhibit_protocol (`PRIMARY`)
- **DON'T:** DO NOT arrive at a hearing with unprinted, unlabeled, or unnumbered exhibits, or without a printed Exhibit List for the judge and court reporter.
- **WHEN:** Preparing documentary, photographic, or digital exhibits ahead of a contested court hearing or trial.
- **WHY:** Fumbling and scribbling exhibit labels mid-hearing wastes bench time, frustrates the judge, and causes the court reporter and judge to lose track of which exhibits were offered or admitted in the official record.
- **PROOF:** Matthew Harris Law, PLLC in '4 Crucial Testimony Tips Every Pro Se Litigant Needs' warns that scribbling on exhibits delays the court and that a printed Exhibit List is necessary so the Court Reporter and Judge can track every referenced exhibit. ([source](https://www.youtube.com/watch?v=nSWI2ZMo1iQ))

### `LAW-130` — trial_settlement_posture (`PRIMARY`)
- **DON'T:** DO NOT treat the start of trial—or even the rendering of a verdict—as a legal cutoff that ends settlement negotiations.
- **WHEN:** Litigating a breach-of-contract case after pre-trial mediation has failed and trial proceedings are underway or concluded.
- **WHY:** Trial is a live event where surprise witness admissions or weak testimony rapidly shift leverage; treating trial as an all-or-nothing point of no return causes parties to miss favorable mid-trial or post-verdict off-ramps.
- **PROOF:** Florida Business Lawyer Rich Sierra (Ep. 95) notes that even after mediation fails and trial begins, parties can still settle at any moment before verdict and can even negotiate modified settlement terms after a verdict is rendered. ([source](https://www.youtube.com/watch?v=wTWD-k8XFSM))

### `LAW-131` — client_document_context_briefing (`PRIMARY`)
- **DON'T:** DO NOT rely solely on subpoenaed documents, emails, and text messages to reconstruct a dispute timeline without debriefing the client on the lived context behind those messages.
- **WHEN:** Piecing together the factual chronology and trial strategy of a contract dispute from emails, text logs, and third-party subpoenas.
- **WHY:** Written messages omit unwritten understandings, prior conversations, and surrounding context that documents alone never reveal, leaving trial counsel vulnerable to misinterpreting key exhibits and getting ambushed by the opposing narrative.
- **PROOF:** Florida Business Lawyer Rich Sierra (Ep. 95) explains that attorneys reading text messages and subpoenaed records after the fact cannot reconstruct the true context as accurately as the client who lived through the communications. ([source](https://www.youtube.com/watch?v=wTWD-k8XFSM))

### `LAW-137` — cctv_evidence_forensic_scrutiny (`PRIMARY`)
- **DON'T:** DO NOT assume surveillance CCTV evidence has modern 4K smartphone clarity or continuous video without auditing its frame rate, resolution, color mode, monitor size, and weather conditions.
- **WHEN:** Evaluating or cross-examining on surveillance video offered to establish identity or actions in litigation or criminal defense.
- **WHY:** Low frame rates (e.g., one still every 3–5 seconds), low-resolution non-HD sensors, monochrome output, and rain leave critical gaps between frames and blur facial/body features, making positive identification vulnerable to systematic dismantling on cross-examination.
- **PROOF:** BlackBeltBarrister contrasts modern 4K phone cameras with real-world CCTV evidence that frequently consists of small 12-inch pixelated black-and-white monitors capturing one still frame every 3 to 5 seconds in poor weather, missing the exact moment in question. ([source](https://www.youtube.com/watch?v=wsqQkLfGvXo))

### `LAW-048` — contract_risk_allocation (`ENCYC`)
- **DON'T:** DO NOT grant a contractual indemnity without expressly defining the triggering events and capping maximum financial compensation.
- **WHEN:** When agreeing as an indemnitor (or principal indemnifying an agent) to hold another party harmless against third-party or operational losses.
- **WHY:** Even when triggering events are specified by contract, the actions required to compensate the indemnitee's resulting losses are largely unpredictable; omitting an express liability cap exposes the indemnitor to open-ended financial loss.
- **PROOF:** Contract law indemnity structure contrasting indemnities with guarantees, noting remedial compensation actions are largely unpredictable and require express maximum limits. ([source](https://en.wikipedia.org/wiki/Indemnity))

### `LAW-062` — regulatory_recordkeeping (`ENCYC`)
- **DON'T:** NEVER submit misleading or falsified file notes to financial ombudsmen or courts.
- **WHEN:** When financial institutions record dispute histories reviewed by ombudsmen or civil courts.
- **WHY:** Altered or misleading records fail judicial scrutiny during discovery, creating severe legal and regulatory scandal.
- **PROOF:** Australia & New Zealand Banking Group (ANZ) scandal involving misleading file notes in the Financial Ombudsman Service presented to the Supreme Court of Victoria. ([source](https://en.wikipedia.org/wiki/List_of_corporate_collapses_and_scandals))

## Tier B — Behavioral, Cognitive & Social Mechanics (7)

### `LAW-099` — employment_contract_negotiation (`PRIMARY`)
- **DON'T:** NEVER passively sign an unreasonable contract of adhesion sprung at the last minute of hiring without calling out the late-stage disruption and demanding redlines or walking away.
- **WHEN:** Receiving a surprise restrictive employment agreement or side-project ban right before final onboarding after verbal terms were already negotiated.
- **WHY:** Accepting last-minute adhesion clauses rewards bad-faith negotiation tactics, locks you into sweeping IP or restrictive terms after your alternative offers have expired, and surrenders your highest-leverage moment to push back or walk.
- **PROOF:** HN Veteran mindslight in 'Ask HN: Recruiters want people who do side projects, yet contracts forbid them?' (id=27843198) advises blaming employers who spring late-stage adhesion contracts for disrupting negotiations and looking for a better option. ([source](https://news.ycombinator.com/item?id=27843198))

### `LAW-101` — employee_ip_side_projects (`PRIMARY`)
- **DON'T:** DO NOT skip requesting the removal of blanket side-project IP ownership clauses during offer negotiation simply because you assume standard templates are non-negotiable.
- **WHEN:** Reviewing an employment agreement that claims ownership over outside or off-hours software projects before signing an offer.
- **WHY:** Failing to request a carve-out leaves an enforceable hook over your independent work in writing, whereas simply asking upfront removes the risk entirely at employers willing to strike the boilerplate.
- **PROOF:** HN Veteran aahortwwy in 'Ask HN: Recruiters want people who do side projects, yet contracts forbid them?' (id=27843198) emphasizes asking for side-project ownership clauses to be removed upfront even though some employers refuse. ([source](https://news.ycombinator.com/item?id=27843198))

### `LAW-109` — enterprise_contractor_renewal (`PRIMARY`)
- **DON'T:** DO NOT treat an enterprise contracting engagement like a salaried FTE role cushioned by performance reviews, promotions, and office politics; contracts face immediate non-renewal if deliverable value slips.
- **WHEN:** Working long-term as an embedded contractor or consultant alongside full-time employees inside a large enterprise or S&P 500 company.
- **WHY:** Unlike FTEs insulated by internal politics and multi-cycle review processes, contractors have zero organizational buffer, so even a temporary drop in tangible output triggers silent contract non-renewal.
- **PROOF:** HN Veteran aconsult1 (15+ years contracting at an S&P 500 company) in 'Ask HN: How do you start contracting?' (id=29864014) contrasts FTE politics and reviews against contracting's 'eat what you kill' reality where output quality is the sole measure and any failure means non-renewal. ([source](https://news.ycombinator.com/item?id=29864014))

### `LAW-124` — courtroom_decorum_procedure (`PRIMARY`)
- **DON'T:** DO NOT leave your seat to approach the judge's bench or witness stand without first asking the judge for permission, and DO NOT show anger or argue after an adverse objection ruling.
- **WHEN:** Conducting examinations, moving around the well of the courtroom, or receiving rulings from the bench during a trial or hearing.
- **WHY:** Approaching the bench or witness unannounced triggers courtroom security and protocol reprimands, while visibly reacting or arguing over an adverse ruling alienates the judge and jury and derails your presentation of the remaining elements.
- **PROOF:** Matthew Harris Law, PLLC in '4 Crucial Testimony Tips Every Pro Se Litigant Needs' warns pro se litigants always to ask permission before approaching the bench/witness, stand when addressing the Court, and accept objection rulings without showing emotion. ([source](https://www.youtube.com/watch?v=nSWI2ZMo1iQ))

### `LAW-128` — witness_cross_examination_discipline (`PRIMARY`)
- **DON'T:** NEVER volunteer unasked explanations, background context, or clarifications on the witness stand, and DO NOT try to help opposing counsel complete or fix their questions.
- **WHEN:** Testifying under oath during direct or cross-examination at trial under opposing counsel's questioning.
- **WHY:** Volunteering unrequested facts hands opposing counsel free admissions, new impeachment targets, and harmful lines of questioning they would otherwise have missed, while rescuing poorly phrased cross-examination questions forfeits protective boundaries.
- **PROOF:** Florida Business Lawyer Rich Sierra (Ep. 95) instructs witnesses during direct and cross-examination to answer only the exact question asked, never volunteer unrequested information, and never answer a question opposing counsel failed to ask. ([source](https://www.youtube.com/watch?v=wTWD-k8XFSM))

### `LAW-136` — cross_examination_premise_stacking (`PRIMARY`)
- **DON'T:** NEVER lead a cross-examination line with the ultimate disputed conclusion (such as asking a witness to admit they cannot identify someone on CCTV) before locking down granular factual concessions.
- **WHEN:** Cross-examining an adverse witness or officer to undermine an identification or factual conclusion they are committed to defending.
- **WHY:** Asking the ultimate disputed question first invites a flat denial that damages your momentum, whereas stacking undeniable micro-premises first forces the witness into an inescapable logical box where denying the final inference appears implausible to the factfinder.
- **PROOF:** BlackBeltBarrister demonstrates cross-examining on CCTV by first securing five narrow admissions—12-inch monitor, black-and-white image, 1 frame every 5 seconds, rain, and non-HD camera—before putting the final identification conclusion, noting a witness will never agree to the final question upfront. ([source](https://www.youtube.com/watch?v=wsqQkLfGvXo))

### `LAW-063` — cognitive_biases (`ENCYC`)
- **DON'T:** DO NOT treat uncorroborated human memory recall as a faithful record under memory bias.
- **WHEN:** When relying on unaided human recollection for factual accuracy or retrospective judgment.
- **WHY:** Memory bias alters recall probability, recall speed, and the content of reported memories.
- **PROOF:** Memory bias distortion of recall probability, latency, and content documented in Wikipedia's List of cognitive biases. ([source](https://en.wikipedia.org/wiki/List_of_cognitive_biases))
