# Venture Capital, Boards & M&A (`165` constraints)

> SAFE dilution, liquidation preferences, bad megamergers, earnouts & deadlocks  
> Pillar: [Business, Finance, Sales & Law](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (71)

### `VC-001` — bankruptcy_asset_carveouts (`PRIMARY`)
- **DON'T:** Do not assume a day-one Chapter 11 stalking-horse Asset Purchase Agreement will absorb every subsidiary in the filing debtor group.
- **WHEN:** When an affiliate/competitor buyer (`Butler America LLC`, affiliated with Select Staffing CEO D. Stephen Sorensen) signs a concurrent APA alongside a multi-subsidiary Chapter 11 petition.
- **WHY:** Stalking-horse buyers selectively purchase core operating subsidiaries while excluding legacy/non-core debtors (`Butler Publishing, Inc.`), leaving carved-out subsidiaries stranded inside Chapter 11 without a sale counterparty.
- **PROOF:** Butler International Inc. Form 8-K (2009-06-05), "SEC 8-K Event of Default & Ch.11: BUTLER INTERNATIONAL INC /MD/  (CIK 0000786765) (2009-06-05)".03: Nine entities filed Chapter 11 in Delaware (Case No. 09-11914 (KJC)), but 'the Debtors (other than Butler Publishing, Inc.) (the "Sellers")' executed the Purchase Agreement with Butler America LLC. ([source](https://www.sec.gov/Archives/edgar/data/786765/000114420409031331/v151732_8k.htm))

### `VC-007` — cap_table_and_equity (`PRIMARY`)
- **DON'T:** DO NOT assume retained founder stock is safe from wipeout after you lose board control and are fired as CEO.
- **WHEN:** After an investor-controlled board removes a founder-CEO and leads a subsequent inside financing round.
- **WHY:** An incumbent Series A investor controlling the board can lead the next financing round at a $0 valuation, diluting the ousted founder's common shares by 99.99% while leaving the individual unable to afford protracted litigation.
- **PROOF:** Series A investor $0-valuation washout round (99.99% dilution) 1 year post-firing reported by `rsweeney21` in HN "Boards are dangerous to founder/CEOs". ([source](https://news.ycombinator.com/item?id=29320078))

### `VC-008` — convertible_debt_and_derivatives (`PRIMARY`)
- **DON'T:** Do not carry convertible debt instruments without separately classifying and marking to fair value any attached warrants and embedded derivative features.
- **WHEN:** When accounting for convertible debt financings that include attached warrants or embedded conversion/derivative features during quarterly and annual closes.
- **WHY:** Failing to bifurcate/classify and mark warrants and embedded derivatives to fair value distorts liabilities and non-cash earnings; because the adjustments are purely non-cash and leave cash and total assets untouched, asset-level checks fail to flag the error before filing.
- **PROOF:** iCoreConnect Inc. (SEC Form 8-K, 2025-05-30) declared its Q3 2024 Form 10-Q non-reliant and committed to restating it in its FY2024 Form 10-K in order to properly classify and fair-value warrant and embedded derivative features on its convertible debt, with zero impact on cash, cash equivalents, or total assets. ([source](https://www.sec.gov/Archives/edgar/data/1906133/000147793225004246/icct_8k.htm))

### `VC-012` — convertible_note_period_cutoff (`PRIMARY`)
- **DON'T:** Do NOT record the conversion of a promissory note into common stock in an earlier fiscal year when the conversion actually occurred in the subsequent fiscal period.
- **WHEN:** When closing year-end books around debt-to-equity conversions of promissory notes occurring near fiscal year-end cutoff.
- **WHY:** Prematurely booking an early-subsequent-year note conversion into the prior year understates notes payable and overstates stockholders' equity at year-end, distorting balance sheet solvency and forcing restatement of both the year-end Form 10-K and the following Q1 Form 10-Q.
- **PROOF:** Veroni Brands Corp. was required to amend and restate its 2019 Form 10-K and March 31, 2020 Form 10-Q after erroneously recording the conversion of a promissory note into common stock in 2019 when the conversion actually took place in early 2020. ([source](https://www.sec.gov/Archives/edgar/data/1693690/000149315221020659/form8-k.htm))

### `VC-014` — distressed_363_ma (`PRIMARY`)
- **DON'T:** Never treat a signed Section 363 APA Letter Agreement or stalking-horse Asset Purchase Agreement as a guaranteed closing.
- **WHEN:** When negotiating a stalking-horse Section 363 asset sale in Delaware Chapter 11 prior to Sale Order entry.
- **WHY:** Even after executing an APA Letter Agreement, the buyer retains exit optionality through ongoing due diligence, Material Adverse Effect outs, representation accuracy, and hard case-milestone deadlines, while the deal itself remains exposed to competitive overbidding under court-approved Section 363 bidding procedures.
- **PROOF:** Ambassadors International Inc. Form 8-K (2011-04-07): Proposed ~$40.0M APA with Whippoorwill remains conditioned on continued due diligence review, accuracy of reps and warranties, absence of a Material Adverse Effect, bankruptcy deadline compliance, a Court Sale Order, and Section 363 bidding procedures. ([source](https://www.sec.gov/Archives/edgar/data/946842/000089968111000129/ambassadors-8k_040711.htm))

### `VC-015` — distressed_363_ma_valuation (`PRIMARY`)
- **DON'T:** Do not evaluate a Section 363 distressed asset sale's headline purchase price as net cash consideration to the estate when DIP financing, assumed liabilities, and cure amounts are bundled into the price.
- **WHEN:** Pricing or underwriting a Chapter 11 Section 363 Asset Purchase Agreement in which the buyer also provides the DIP loan.
- **WHY:** The buyer's $10M DIP financing is folded into and credited against the $80M headline price while assumed liabilities and contract cure obligations further encumber closing economics, leaving substantially less unencumbered cash than the headline figure implies.
- **PROOF:** HearUSA, Inc. (2011-05-19 Form 8-K): Under the May 16, 2011 Sections 105/363/365 Asset Purchase Agreement with William Demant Holdings A/S (covering HearUSA and subsidiary Auxiliary Health Benefits Corp. d/b/a National Ear Care Plan), the $80 million purchase price expressly included $10 million of DIP financing alongside assumed liabilities and cure payments. ([source](https://www.sec.gov/Archives/edgar/data/821536/000114420411031124/v223069_8k.htm))

### `VC-016` — distressed_operations (`PRIMARY`)
- **DON'T:** DO NOT continue working unpaid at a cash-exhausted startup relying on promised rescue investment or assumed statutory redundancy protections.
- **WHEN:** Missed-payroll distress in jurisdictions such as Australia where management's "hope for an investor" prevents a legal finding of trading while insolvent.
- **WHY:** Because hoping for an investor legally avoids formal insolvency in Australia, employee statutory redundancy rights never trigger—turning unpaid staff into involuntary, uncompensated creditors who cannot force redundancy pay upon resigning.
- **PROOF:** Australian 9-week unpaid payroll and 3-year lost redundancy case reported by `aetherspawn` in HN "Ask HN: Startup employees getting nothing after acquisition". ([source](https://news.ycombinator.com/item?id=26098882))

### `VC-017` — divestiture_foreign_currency_translation (`PRIMARY`)
- **DON'T:** Do NOT leave accumulated foreign currency translation adjustment (CTA) balances on the balance sheet after a foreign business or investment is sold or abandoned.
- **WHEN:** When closing the sale, divestiture, or abandonment of a foreign subsidiary or foreign investment that carries accumulated CTA balances.
- **WHY:** Accumulated CTA associated with a disposed or abandoned foreign entity must be recycled out of equity into earnings upon exit; leaving orphaned CTA balances sitting in equity misstates gains or losses across both continuing and discontinued operations.
- **PROOF:** El Paso Corp. restated its 2003 and 2004 financial statements after discovering its CTA balances still included amounts tied to previously sold or abandoned businesses and investments that should have been reclassified to earnings, contributing to a $45M net loss reduction in 2003 and $1M in 2004. ([source](https://www.sec.gov/Archives/edgar/data/1066107/000095012905006276/h26291e8vk.htm))

### `VC-018` — equity_financing_issuance_costs (`PRIMARY`)
- **DON'T:** Do NOT classify operating expenses as stock issuance costs against proceeds from a convertible preferred stock offering.
- **WHEN:** When accounting for transaction-adjacent expenses during an issuance of convertible preferred stock (such as Series AA Convertible Preferred Stock) in interim or annual financial statements.
- **WHY:** Booking operating expenses as equity issuance costs removes them from the income statement and nets them against offering proceeds, artificially understating operating expenses and net loss; even with period-end cash unchanged, the earnings misstatement invalidates Form 10-Q reliance.
- **PROOF:** Titan Pharmaceuticals, Inc. restated its unaudited condensed financial statements for the three and nine months ended September 30, 2023 after determining $406,000 was inappropriately classified as issuance costs for its Series AA Convertible Preferred Stock instead of operating expense. ([source](https://www.sec.gov/Archives/edgar/data/910267/000182912624002106/titanpharma_8k.htm))

### `VC-019` — founder_collateral_and_convertible_debt (`PRIMARY`)
- **DON'T:** Do not personally pledge founder or executive common stock to secure corporate senior convertible notes.
- **WHEN:** Structuring collateral packages for distressed or bridge senior convertible debt offerings.
- **WHY:** Personal share pledges survive executive turnover (binding even a former CEO) and remain exposed to holder default and acceleration remedies if the company misses note maturity or enters Chapter 11.
- **PROOF:** GigaBeam Corp. (2009-09-04 Form 8-K): Its Jan/Feb 2005 8% Senior Convertible Notes ($2,500,000 aggregate principal, due Jan 28, 2008) were secured by personal pledges of Company common stock from both the former CEO and the then-President and current CTO; $150,000 defaulted at maturity and triggered a further default upon the September 2, 2009 Chapter 11 filing. ([source](https://www.sec.gov/Archives/edgar/data/1279831/000111650209001357/gigab_8k.htm))

### `VC-026` — post_merger_accounting (`PRIMARY`)
- **DON'T:** Do not omit the merger-closing quarter from restatement scope—or unnecessarily restate pre-merger quarters—when an accounting error involves equity consideration or shares received upon closing of a merger.
- **WHEN:** When scoping Item 4.02 restatements triggered by mispresentation of equity securities acquired at a discrete M&A transaction closing date.
- **WHY:** The equity asset and its unrealized fair-value movements only enter the financial statements in the period the merger closes; failing to anchor restatement boundaries to the exact closing quarter either misses the initial impacted 10-Q or wastes audit effort amending unaffected pre-merger periods.
- **PROOF:** Black Ridge Oil & Gas, Inc. (SEC Form 8-K, 2020-05-15) restated only its Q3 2019 Form 10-Q and FY2019 Form 10-K for AESE share presentation errors, explicitly declining to amend earlier 2019 Form 10-Qs because Q3 2019 was the first quarterly period in which the AESE merger transaction closed. ([source](https://www.sec.gov/Archives/edgar/data/1490161/000168316820001630/brog_8k.htm))

### `VC-057` — ma_earnout_accounting (`PRIMARY`)
- **DON'T:** DO NOT deduct pre-closing employee change-of-control bonuses as target costs when computing a merger earnout under an exclusion for one-time, non-recurring expenses.
- **WHEN:** Acquiring a private target under a Delaware merger agreement whose earnout formula excludes 'one-time, non-recurring expenses' from target costs.
- **WHY:** Delaware courts treat the interpretation of such an earnout exclusion as a pure question of law and will grant summary judgment to the sellers' agent, forcing the buyer to pay the full incremental earnout because pre-closing change-of-control bonuses qualify as one-time, non-recurring expenses.
- **PROOF:** Comet Systems, Inc. Shareholders' Agent v. MIVA, Inc., 980 A.2d 1024 (Del. Ch. 2008) — summary judgment awarded approximately $1.67 million in additional earnout payments to former stockholders. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `VC-058` — ma_earnout_payment_timing (`PRIMARY`)
- **DON'T:** NEVER delay paying accrued or undisputed portions of a merger earnout while contesting whether specific closing costs reduce the earnout calculation.
- **WHEN:** Post-closing M&A earnout administration under a Delaware merger agreement where part of the earnout calculation is disputed between buyer and former stockholders.
- **WHY:** Delays in earnout disbursement expose the buyer to a court-ordered interest award not only on the withheld disputed balance, but also on the portion of the earnout that the former stockholders already received late.
- **PROOF:** Comet Systems, Inc. Shareholders' Agent v. MIVA, Inc., 980 A.2d 1024 (Del. Ch. 2008) — court concluded that payment delay entitled former stockholders to interest on both the already-received earnout portion and the disputed portion. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `VC-059` — preferred_stock_merger_structure (`PRIMARY`)
- **DON'T:** DO NOT rely on charter redemption terms to block or reprice a cash-out of preferred stock structured as a Delaware reverse subsidiary merger.
- **WHEN:** Preferred stockholders or acquirers evaluating a Delaware triangular cash-out merger where target preferred shares are converted into cash subject to appraisal rights.
- **WHY:** Under Delaware's doctrine of independent legal significance, a merger effected under statutory merger provisions is legally independent of charter redemption mechanics, barring class-action challenges to the merger's propriety for failure to state a claim.
- **PROOF:** Rauch v. RCA Corp., 861 F.2d 29 (2d Cir. 1988) — affirmed dismissal for failure to state a claim of $3.50 cumulative first preferred stockholder's class action challenging GE/Gesub cash-out merger of RCA. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `VC-060` — blockholder_fiduciary_dilution (`PRIMARY`)
- **DON'T:** DO NOT assume a large minority blockholder (~42%) owes fiduciary duties to other shareholders when it funds an acquisition via an anti-dilutive equity purchase.
- **WHEN:** A strategic 42% stockholder bound by a governance agreement buys newly issued shares to maintain its ownership stake while funding a corporate acquisition that dilutes minority voting power.
- **WHY:** Absent controlling-stockholder status creating fiduciary duties to other shareholders, a blockholder's equity purchase maintaining its stake while diluting minority voting power cannot sustain a fiduciary breach claim and fails on a Rule 12(b)(6) motion to dismiss.
- **PROOF:** Corwin as Trustee for Beatrice Corwin Living Irrevocable Trust v. British American Tobacco PLC (N.C. Dec. 7, 2018) — reversed Court of Appeals and upheld Rule 12(b)(6) dismissal of minority dilution fiduciary claims against 42% stockholder BAT in Reynolds' purchase of Lorillard. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `VC-061` — ma_officer_exculpation_gap (`PRIMARY`)
- **DON'T:** DO NOT assume a corporate charter exculpatory provision protecting directors from duty-of-care damages also shields corporate officers during a contested M&A sale process.
- **WHEN:** Post-closing Delaware fiduciary litigation challenging a target company's sale process under enhanced scrutiny where both directors and officers are named defendants.
- **WHY:** Even when directors win summary judgment because the charter's exculpatory provision insulates them absent evidence of improper motive, corporate officers cannot invoke the exculpatory provision and remain exposed for sale-process decisions falling outside the range of reasonableness.
- **PROOF:** Chen v. Howard-Anderson, 87 A.3d 648 (Del. Ch. 2014) — granted summary judgment to Occam Networks directors on sale-process claims via the charter exculpatory provision, while holding that officer defendants cannot invoke the exculpatory provision. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `VC-062` — ma_proxy_disclosure_liability (`PRIMARY`)
- **DON'T:** NEVER rely on a charter exculpatory provision to obtain summary judgment against M&A proxy disclosure claims when the record supports an inference of material omissions or misleading statements.
- **WHEN:** Stockholder litigation seeking summary judgment dismissal of proxy disclosure claims arising from a merger vote under Delaware law.
- **WHY:** When the Rule 56 record supports an inference that a merger proxy statement contained materially misleading disclosures or material omissions, invoking the certificate of incorporation's exculpatory provision will not prevent denial of the directors' summary judgment motion.
- **PROOF:** Chen v. Howard-Anderson, 87 A.3d 648 (Del. Ch. 2014) — denied summary judgment on proxy disclosure claims in Calix's acquisition of Occam Networks even after director defendants invoked the Exculpatory Provision. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `VC-063` — ma_derivative_standing_loss (`PRIMARY`)
- **DON'T:** DO NOT expect a former stockholder who tenders or is cashed out in a two-step merger to retain standing to litigate pre-merger derivative claims.
- **WHEN:** Post-closing litigation by a former Delaware target stockholder following a two-step tender offer and cash-out merger challenging pre-merger pursuit of alternative transactions.
- **WHY:** Once the cash-out merger closes, the court strips the former stockholder of standing to pursue claims classified as derivative in nature, leaving viable only direct claims attacking the entire fairness of the merger itself and its disclosures.
- **PROOF:** Dieterich v. Harrer, 857 A.2d 1017 (Del. Ch. 2004) — held plaintiff lost standing to pursue derivative loyalty claims after Borland Software's two-step tender offer and cash-out acquisition of Starbase Corp., while letting entire-fairness and disclosure claims survive. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `VC-064` — statutory_appraisal_valuation (`PRIMARY`)
- **DON'T:** DO NOT assume a Delaware court in an 8 Del. C. § 262 appraisal action must give weight to the negotiated merger price or prior equity-stake offers.
- **WHEN:** Statutory appraisal litigation under 8 Del. C. § 262 following a Delaware merger where the surviving corporation points to deal terms or prior third-party equity offers.
- **WHY:** Under Delaware Supreme Court precedent, the Court of Chancery commits neither legal error nor abuse of discretion by assigning zero weight to the merger terms and prior equity-stake offers when independently determining statutory fair value.
- **PROOF:** M.P.M. Enterprises, Inc. v. Gilbert, 731 A.2d 790 (Del. 1999) — Delaware Supreme Court affirmed Court of Chancery appraisal analysis that accorded no weight to Cookson merger terms or two prior offers for equity stakes. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `VC-065` — appraisal_nonstockholder_dilution (`PRIMARY`)
- **DON'T:** NEVER assume a surviving corporation can reduce dissenting stockholders' 8 Del. C. § 262 appraisal payout by claiming dilution from obligations to non-stockholder employees.
- **WHEN:** Delaware statutory appraisal proceeding under 8 Del. C. § 262 where the respondent company asserts alleged obligations owed to non-stockholder employees.
- **WHY:** The Court of Chancery may properly refuse to deduct the dilutive effect of alleged obligations to non-stockholder employees from statutory fair value, and the Delaware Supreme Court will affirm that exclusion as within the trial court's discretion.
- **PROOF:** M.P.M. Enterprises, Inc. v. Gilbert, 731 A.2d 790 (Del. 1999) — Delaware Supreme Court affirmed Court of Chancery refusal to consider the dilutive effect of alleged obligations incurred to non-stockholder employees in § 262 appraisal. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `VC-066` — shareholder_agreement_forum_scope (`PRIMARY`)
- **DON'T:** DO NOT rely on a Delaware forum-selection clause added to amended shareholders agreements to dismiss out-of-state common-stockholder dilution claims outside its contractual scope.
- **WHEN:** VC-backed company dilution litigation filed in a non-Delaware court such as Texas by common stockholders where later amended-and-restated shareholders agreements added a Delaware forum-selection clause.
- **WHY:** Appellate courts will reverse trial-court dismissals if the alleged dilution transactions fall outside the contractual scope of the Delaware forum-selection clause, leaving VC funds exposed to out-of-state litigation (particularly where earlier holders signed only prior agreements).
- **PROOF:** Sheldon v. Pinto Technology Ventures, L.P. (Tex. App. Sept. 10, 2015) — reversed dismissal of common stockholders' (~5% and ~2.4% essentially eliminated) dilution suit against VC funds under amended IDev Technologies shareholders agreements' Delaware forum-selection clause. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `VC-067` — ma_officer_exculpation (`PRIMARY`)
- **DON'T:** DO NOT assume a corporate charter exculpatory provision shields corporate officers from enhanced-scrutiny liability in an M&A sale process.
- **WHEN:** When corporate officers participate in negotiating or executing a merger sale process challenged under enhanced scrutiny in Delaware.
- **WHY:** Even when a certificate-of-incorporation exculpatory provision insulates directors from monetary liability on enhanced-scrutiny sale-process claims lacking improper motive, officers cannot invoke the charter exculpatory provision and remain exposed past summary judgment.
- **PROOF:** Chen v. Howard-Anderson (Del. Ch., Vice Chancellor Laster): granted summary judgment to Occam Networks directors under the charter Exculpatory Provision on sale-process claims, but held "The remaining defendants were officers who cannot invoke the Exculpatory Provision." ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `VC-068` — revlon_motive_proof (`PRIMARY`)
- **DON'T:** NEVER rely solely on proving sale-process decisions fell outside the range of reasonableness to hold exculpated directors personally liable.
- **WHEN:** When challenging a merger sale process at summary judgment under enhanced scrutiny against directors protected by a charter exculpatory provision.
- **WHY:** Under Rule 56, even if the discovery record supports an inference that board decisions during the sale process fell outside the range of reasonableness, failure to develop evidence supporting an inference of improper motive leaves at most a duty-of-care breach insulated by the charter's exculpatory provision.
- **PROOF:** Chen v. Howard-Anderson (Del. Ch., Vice Chancellor Laster): despite finding the record supported an inference that Occam Networks' sale-process decisions fell outside the range of reasonableness under enhanced scrutiny, granted summary judgment to director defendants because plaintiffs failed to show improper motive. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `VC-069` — proxy_disclosure_exculpation (`PRIMARY`)
- **DON'T:** DO NOT treat a charter exculpatory provision as summary-judgment immunity against merger proxy claims alleging known misleading disclosures or omissions.
- **WHEN:** When issuing a merger proxy statement for a stockholder vote where the discovery record supports an inference of materially misleading disclosures or omissions known to defendants.
- **WHY:** Invoking an exculpatory provision in the certificate of incorporation fails to win summary judgment on proxy disclosure claims when the Rule 56 record supports an inference of materially misleading disclosures and material omissions that the defendants knew about.
- **PROOF:** Chen v. Howard-Anderson (Del. Ch., Vice Chancellor Laster): denied summary judgment on Occam Networks Proxy Statement disclosure claims despite directors invoking the Exculpatory Provision because the record supported an inference of material misstatements/omissions and defendants' knowledge. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `VC-070` — close_corp_pro_rata_appraisal (`PRIMARY`)
- **DON'T:** DO NOT assume a dissenting minority holder in a close-corporation cash-out merger can obtain statutory fair value above its pro rata share of the business's net selling price.
- **WHEN:** When a minority shareholder of a closely held Massachusetts corporation dissents from a cash-out merger and seeks fair-value appraisal under G.L. c. 156D, § 13.30(d).
- **WHY:** Under Massachusetts Business Corporation Act § 13.30(d), courts can appraise a dissenting 1% minority estate's shares strictly at the pro rata percentage of the net selling price of the business as "fair value," defeating claims for a higher standalone valuation.
- **PROOF:** Spenlinhauer v. Spencer Press, Inc. (Mass. App. Ct., Agnes, J.): affirmed appraising a 1% minority estate interest in a close-corporation cash-out merger as the pro rata percentage of the business's net selling price under G.L. c. 156D, § 13.30(d). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `VC-071` — appraisal_prior_trial_evidence (`PRIMARY`)
- **DON'T:** NEVER assume a statutory fair-value appraisal proceeding bars the judge from relying on valuation evidence heard in an earlier jury trial between the same parties.
- **WHEN:** When litigating a Massachusetts statutory merger appraisal under G.L. c. 156D, § 13.30 following or alongside a jury trial on other claims between the minority and majority owners.
- **WHY:** A trial judge complies with both G.L. c. 156D, § 13.30 and the minority shareholder's constitutional rights by relying on evidence heard during an earlier jury trial on related claims, provided the court gives the parties an opportunity to offer new evidence.
- **PROOF:** Spenlinhauer v. Spencer Press, Inc. (Mass. App. Ct., Agnes, J.): upheld the appraisal judge's reliance on evidence heard during a prior jury trial involving other claims between the Spencer Press brothers and the 1% estate after affording an opportunity to offer new evidence. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `VC-072` — appraisal_statute_precedent_continuity (`PRIMARY`)
- **DON'T:** DO NOT argue that recodification under the Massachusetts Business Corporation Act displaces pre-existing fair-value appraisal case law.
- **WHEN:** When contesting or modeling statutory "fair value" in a Massachusetts merger dissent action brought under G.L. c. 156D, § 13.30.
- **WHY:** Massachusetts appellate precedent holds that case law governing the determination of "fair value" under the predecessor corporate statute continues to apply to "fair value" determinations under G.L. c. 156D, § 13.30, foreclosing arguments that the 2003 Act reset valuation doctrine.
- **PROOF:** Spenlinhauer v. Spencer Press, Inc. (Mass. App. Ct., Agnes, J.): explicitly held that case law governing "fair value" under the predecessor statute to St. 2003, c. 127 applies to the determination of "fair value" under G.L. c. 156D, § 13.30. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `VC-073` — short_form_remedy_exclusivity (`PRIMARY`)
- **DON'T:** DO NOT assume state insurance-commissioner approval and statutory appraisal notices make state-court appraisal the exclusive remedy in a short-form subsidiary freeze-out.
- **WHEN:** When a parent insurer acquires remaining minority shares of a New Jersey subsidiary via short-form merger under N.J. Stat. Ann. §§ 17:27B-1 to -6 and §§ 14A:11-1 to -11.
- **WHY:** Even after the New Jersey Insurance Commissioner approves the Plan of Acquisition and the parent sends statutory appraisal notices, New Jersey law does not treat appraisal as necessarily the minority stockholder's exclusive remedy, leaving the acquirer exposed to collateral valuation suits.
- **PROOF:** Mullen v. Academy Life Insurance (Per Curiam): reversed summary judgment for parent Academy Life, holding that appraisal under N.J. Stat. Ann. §§ 14A:11-1 to -11 is not necessarily a minority stockholder's exclusive remedy despite Commissioner approval of the $8.00/share Pension Life plan. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `VC-074` — appraisal_federal_diversity_bar (`PRIMARY`)
- **DON'T:** NEVER construe a state corporate appraisal statute to strip federal courts of diversity jurisdiction over an out-of-state minority stockholder's merger challenge.
- **WHEN:** When an out-of-state minority stockholder files a federal diversity action contesting the freeze-out share price in a state-regulated short-form merger.
- **WHY:** Construing a state appraisal statute (such as N.J. Stat. Ann. §§ 14A:11-1 to -11 designating state Superior Court appraisal) to foreclose federal diversity jurisdiction is reversible error, allowing diverse minority holders to litigate merger terms outside the state appraisal forum.
- **PROOF:** Mullen v. Academy Life Insurance (Per Curiam): reversed the District Court's dismissal of a Missouri stockholder's diversity suit against New Jersey-incorporated Pension Life / Academy Life, holding the New Jersey appraisal statute cannot foreclose federal diversity jurisdiction. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `VC-075` — bank_exchange_ultra_vires_freezeout (`PRIMARY`)
- **DON'T:** DO NOT rely on a state bank commissioner's administrative approval to validate a minority freeze-out plan of exchange that exceeds the governing reorganization statute.
- **WHEN:** When converting and merging a state savings and loan into a state bank and freezing out minority stockholders via a Plan of Exchange under Ark. Code Ann. § 23-48-601 et seq.
- **WHY:** Administrative approval by the Bank Commissioner cannot save a bank conversion and minority freeze-out reorganization where a reviewing circuit court determines the plan of exchange is ultra vires of Ark. Code Ann. § 23-48-601 et seq., resulting in appellate reversal of the Commissioner.
- **PROOF:** Ford v. Keith, 996 S.W.2d 20, 338 Ark. 487 (Ark. 1999): reversed the Arkansas Bank Commissioner after the Pulaski County Circuit Court found the S&L-to-bank conversion, merger, and minority freeze-out plan of exchange affecting 66,001 minority shares was ultra vires of Ark. Code Ann. § 23-48-601 et seq. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `VC-076` — short_form_appraisal_demand_letter (`PRIMARY`)
- **DON'T:** DO NOT assume delivering a timely written objection letter to the surviving corporation automatically perfects a statutory demand for appraisal in a Delaware short-form merger.
- **WHEN:** When a minority stockholder cashed out in a Delaware short-form merger under 8 Del. C. § 253 sends a timely letter to the surviving corporation to seek appraisal.
- **WHY:** Timeliness alone does not satisfy Delaware's statutory appraisal-demand formalities under 8 Del. C. § 253; the Court of Chancery can reject a timely stockholder letter as legally inadequate to constitute a valid demand for appraisal, forfeiting appraisal participation unless overturned.
- **PROOF:** Bell v. Kirby Lumber Corp., 413 A.2d 137 (Del. 1980) (referencing 395 A.2d 730 (1978)): notes that the Vice-Chancellor rejected minority stockholder Alfred Folweiler's timely letter to Kirby following Santa Fe's 8 Del. C. § 253 short-form merger as inadequate to constitute an appraisal demand. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `VC-077` — section_16b_merger_closing_deferral (`PRIMARY`)
- **DON'T:** NEVER base a § 16(b) short-swing profit recovery claim on an alleged secret deferral of a merger vote and closing while significant conditions precedent remain unsatisfied.
- **WHEN:** When bringing a post-merger derivative action under 15 U.S.C. § 78p(b) against a pre-merger target blockholder alleging an agreed delay of the target shareholders' meeting and closing.
- **WHY:** Even if disputed facts exist regarding a secret deferral agreement between the acquirer and the blockholder to shield the blockholder from § 16(b) liability, no statutory "sale" occurs for § 16(b) purposes while significant conditions precedent remain unmet, resulting in summary judgment for the blockholder.
- **PROOF:** Colan v. Cutler-Hammer, Inc., 812 F.2d 357 (7th Cir. 1987) (affirming summary judgment for Koppers Company on Eaton Corporation derivative § 16(b) claim) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `VC-078` — delaware_class_settlement_claim_valuation (`PRIMARY`)
- **DON'T:** NEVER structure a Delaware Chancery Rule 23(e) M&A class settlement to extinguish arguably meritorious federal claims for minimal class relief on meritless state claims.
- **WHEN:** When settling a Delaware shareholder class action arising from an acquisition while parallel federal securities claims with at least arguable merit and significant value are pending.
- **WHY:** Under Chancery Rule 23(e), the Court evaluates the merit and value of the compromised state claims against the released federal claims; releasing arguably meritorious, valuable federal claims in exchange for a minimal settlement of state claims that hold little or no merit is unfair in the Court's business judgment and defeats settlement approval.
- **PROOF:** In re MCA, Inc. Shareholders Litigation, 598 A.2d 687, 689–690 (Del. Ch. 1991) (rejecting proposed Matsushita–MCA settlement barring California federal claims) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `VC-079` — ma_class_settlement_federal_opt_out (`PRIMARY`)
- **DON'T:** DO NOT omit an opt-out right or explicit federal-claim carve-out in a Chancery Rule 23(e) settlement on the assumption that settling plaintiffs' consent binds federal litigants.
- **WHEN:** When Delaware settling plaintiffs and corporate or acquirer defendants jointly urge Chancery Rule 23(e) approval of a class settlement that bars claims asserted by non-party plaintiffs in a pending federal action.
- **WHY:** Non-party federal plaintiffs have standing as objectors to challenge the bar; if the settlement fails to grant an opt-out opportunity or exclude the federal claims while offering minimal value for meritless state claims, the Court of Chancery will refuse to approve the settlement in that form.
- **PROOF:** In re MCA, Inc. Shareholders Litigation, 598 A.2d 687 (Del. Ch. 1991) (sustaining California federal plaintiffs' objection seeking opt-out or exclusion of federal claims) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `VC-080` — two_step_freezeout_section_14e_damages (`PRIMARY`)
- **DON'T:** NEVER rely on a state securities regulator's merger-price fairness determination to obtain summary judgment dismissing a frozen-out shareholder's federal § 14(e) claim for lack of injury.
- **WHEN:** When defending a two-step tender-offer and freeze-out merger under Exchange Act § 14(e) (15 U.S.C. § 78n(e)) after a state regulator such as the California Corporations Commissioner has adjudicated the merger price fair.
- **WHY:** While collateral estoppel prevents the frozen-out shareholder from challenging the regulator's fairness finding itself, a fair-price ruling does not foreclose the plaintiff from proving actual damages going beyond a fair merger price under § 14(e), requiring reversal of summary judgment on injury.
- **PROOF:** Plaine v. McCabe (9th Cir.) (reversing in part summary judgment for Natomas Company and Magma Power Company after $42/share tender offer yielding 83% and freeze-out merger) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `VC-081` — freezeout_collateral_estoppel_pleading (`PRIMARY`)
- **DON'T:** DO NOT attempt to relitigate the fairness of a freeze-out merger price in federal § 14(e) litigation once a state corporations commissioner has already ruled the price fair.
- **WHEN:** When a minority shareholder cashed out in a two-step tender-offer freeze-out merger brings federal § 14(e) claims following an adverse state regulatory fairness decision.
- **WHY:** Collateral estoppel binds the plaintiff in federal court on the fairness finding itself, so direct attacks on merger-price fairness fail as precluded; viable recovery under § 14(e) must instead establish actual damages exceeding a fair merger price.
- **PROOF:** Plaine v. McCabe (9th Cir.) (affirming collateral estoppel as to the California Corporations Commissioner's fairness finding while remanding on § 14(e) damages beyond fair price) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `VC-082` — closely_held_llc_freezeout_liability (`PRIMARY`)
- **DON'T:** NEVER execute a freeze-out of a co-owner in a closely held LLC who holds an employment role assuming exposure is limited to a single corporate governance claim.
- **WHEN:** When co-owners of a closely held LLC (under Massachusetts close-entity law) terminate or squeeze out a founding member who also has an employment agreement.
- **WHY:** A freeze-out involving termination of a co-owner's role triggers overlapping liability for freeze-out and breach of fiduciary duty, breach of the employment contract and the implied covenant of good faith and fair dealing, and interference with an advantageous relationship.
- **PROOF:** Pointer v. Castellani (Mass. SJC) (affirming Superior Court Business Litigation Session liability judgment against Fletcher Granite Company, LLC co-owners across all three theories) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `VC-083` — closely_held_llc_freezeout_remedies (`PRIMARY`)
- **DON'T:** DO NOT assume a closely held LLC freeze-out judgment restricts the plaintiff's recovery to employment-contract damages without broader equitable relief.
- **WHEN:** When assessing downside remedy exposure after a liability finding for a co-owner freeze-out in a closely held Massachusetts LLC under Brodie v. Jordan.
- **WHY:** Under Brodie v. Jordan, 447 Mass. 866 (2006), a successful freeze-out plaintiff is entitled to a determination of damages or other equitable remedy tailored to the freeze-out itself, independent of separate employment-contract or tortious-interference recoveries.
- **PROOF:** Pointer v. Castellani (Mass. SJC) (declining to revisit Brodie v. Jordan, 447 Mass. 866 (2006), and remanding for determination of damages or other equitable remedy on freeze-out claim) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `VC-084` — freezeout_bench_trial_appellate_standard (`PRIMARY`)
- **DON'T:** NEVER rely on an appellate reweighing of disputed evidence to overturn a closely held entity freeze-out bench-trial judgment when two permissible views exist.
- **WHEN:** When appealing adverse factual findings from a jury-waived business-litigation trial on close-entity freeze-out and fiduciary-duty claims.
- **WHY:** Appellate review under Demoulas v. Demoulas Super Mkts., Inc. bars setting aside bench-trial findings unless clearly erroneous, placing the burden on the appellant; whenever the evidentiary record supports two permissible views, the factfinder's choice cannot be clearly erroneous.
- **PROOF:** Pointer v. Castellani (Mass. SJC) (affirming 47-page decision after 23-day bench trial and 750+ exhibits under Demoulas v. Demoulas Super Mkts., Inc., 424 Mass. 501, 509–510 (1997)) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `VC-098` — term_sheet_legal_fees (`PRIMARY`)
- **DON'T:** DO NOT assume that reimbursing the investor's legal fees under a term sheet grants you attorney-client privilege with their counsel.
- **WHEN:** When negotiating a Series A term sheet clause requiring the company to reimburse the lead VC's legal expenses at closing.
- **WHY:** You are not retaining the lawyer as your own client; you are reimbursing invoices billed to the VC. As a result, your startup's cash effectively pays to establish and protect the VC's attorney-client privilege while giving the company zero privilege protection.
- **PROOF:** HN Veteran the_watcher in 'A Standard and Clean Series A Term Sheet' (HN id=19019017), pointing out that reimbursing VC legal bills pays for the VC's attorney-client privilege rather than creating privilege for the startup. ([source](https://news.ycombinator.com/item?id=19019017))

### `VC-099` — founder_equity_tax_structuring (`PRIMARY`)
- **DON'T:** NEVER disguise a taxable equity or stock-option grant (such as $100k of stock triggering $40k in tax) as a loan to dodge upfront income tax.
- **WHEN:** When structuring founder or early-employee stock grants that trigger immediate income tax obligations before a liquidity event.
- **WHY:** Attempting to label compensation equity as a loan crosses the IRS line between bona fide debt and taxable income, inviting recharacterization risk. Conversely, recognizing the grant as income establishes your basis so that even if you leave at 50% vesting and the company buys back $50k of clawed-back stock, you still come out $10k ahead net of the $40k tax.
- **PROOF:** HN Veteran nlh in 'A Standard and Clean Series A Term Sheet' (HN id=19019017), analyzing a $100k stock grant with $40k income tax and a $50k buyback on unvested shares at 50% departure. ([source](https://news.ycombinator.com/item?id=19019017))

### `VC-102` — cap_table_share_pricing (`PRIMARY`)
- **DON'T:** DO NOT treat price per share as an arbitrary variable or allow circular formulas in your cap-table model once founder shares exist in a pre-funding C Corp.
- **WHEN:** When modeling a priced equity round for a startup that incorporated as a C Corp and issued founder shares well before taking VC funding.
- **WHY:** Unlike un-incorporated or LLC teams whose founder share count is created at closing alongside a token $0.01 purchase price (making 3.5M shares at $1 equivalent to 35M shares at $0.10), an existing C Corp already has a fixed pre-funding founder share count. Treating share price as arbitrary or mixing pre- and post-money share counts introduces broken math and circular references into cap-table models.
- **PROOF:** HN Veteran harryh in 'A founder-friendly term sheet' (HN id=5820785), contrasting pre-funding C Corp incorporation (where founder share count fixes price per share) against at-investment share issuance at token prices like $0.01 and circular-reference-free spreadsheets. ([source](https://news.ycombinator.com/item?id=5820785))

### `VC-103` — liquidation_preference_waterfall (`PRIMARY`)
- **DON'T:** NEVER model 1x non-participating preferred shareholders as converting to common (or diluting common) when the exit price is below the deal's post-money valuation.
- **WHEN:** When building exit waterfall models or evaluating M&A sale payouts under a 1x non-participating preferred stock term sheet.
- **WHY:** Non-participating preferred stock does not convert to common if the liquidation preference is exercised: investors only convert to common and take pro-rata proceeds when the sale price exceeds the post-money valuation. Below that valuation, they keep their preferred shares, collect 100 cents on the dollar up to 1x their investment, and leave the remainder to common holders without dilution from those preferred shares.
- **PROOF:** HN Veteran shimms in 'A founder-friendly term sheet' (HN id=5820785), explaining the exact post-money valuation threshold separating 1x preference exercise from pro-rata common conversion. ([source](https://news.ycombinator.com/item?id=5820785))

### `VC-108` — ma_open_source_platform_risk (`PRIMARY`)
- **DON'T:** NEVER assume open-source software usage rights entitle a commercial business to ongoing updates, security fixes, or un-firewalled maintainer services without a contract.
- **WHEN:** When building, valuing, or conducting VC/M&A due diligence on a commercial business (e.g., LAMP + WordPress hosting) that depends on free upstream update servers or maintainer infrastructure.
- **WHY:** The open-source right to download, install, and run code generates no legal obligation for maintainers or free-service operators to supply future updates, security patches, or server access. Without a signed commercial contract guaranteeing service, the upstream operator is legally free to firewall your business off at any time.
- **PROOF:** HN Veteran Arnt in 'Automattic–WP Engine Term Sheet' (HN id=41718485), explaining that WP Engine's right to download and run WordPress creates zero legal duty for upstream maintainers or free-service operators to supply security updates or refrain from firewalling them off absent a contract. ([source](https://news.ycombinator.com/item?id=41718485))

### `VC-150` — ma_contract_assignability (`PRIMARY`)
- **DON'T:** DO NOT launch a business sale without auditing all key customer, supplier, and property contracts for assignability restrictions and change-of-control consent clauses.
- **WHEN:** When preparing a company whose revenue or operations rely on third-party commercial contracts for a share sale or asset sale.
- **WHY:** Change-of-control clauses in share sales or non-assignment clauses in asset sales give counterparties a veto or termination right at closing, allowing critical revenue or supply contracts to collapse unless consents are secured in advance.
- **PROOF:** LegalVision M&A webinar: practitioners emphasize checking whether key customer, supplier, and employment/contractor agreements are written, assignable, and contain change-of-control provisions or upcoming renewals before going to market. ([source](https://www.youtube.com/watch?v=_xD3DJdlFPI))

### `VC-152` — uk_regulatory_ma_screening (`PRIMARY`)
- **DON'T:** DO NOT treat an M&A transaction solely as a commercial valuation exercise without screening for UK National Security and Investment Act 2021 foreign-buyer rules and sector regulators.
- **WHEN:** When selling a UK business in regulated sectors (financial services, education, tech/AI) or engaging overseas buyers and investors.
- **WHY:** Foreign-investment screening under the NSI Act 2021 and mandatory approvals from sector regulators like the FCA or Ofsted can block or materially delay completion regardless of buyer-seller price agreement, destroying deal certainty.
- **PROOF:** LegalVision M&A webinar: practitioners note that the UK National Security and Investment Act 2021 introduced mandatory foreign-investment screening alongside sector regulators such as the FCA in financial services and Ofsted/Department for Education in education. ([source](https://www.youtube.com/watch?v=_xD3DJdlFPI))

### `VC-153` — ma_debt_and_security_release (`PRIMARY`)
- **DON'T:** DO NOT enter due diligence with undocumented related-party loans, leases, or third-party bank security charges without pre-arranging lender release consents.
- **WHEN:** When a sell-side company carries bank facilities, property leases, shareholder/related-party loans, or registered charges over company assets.
- **WHY:** Buyers require clean title free of legacy charges at closing; missing loan documentation or slow third-party lender release authorizations freeze completion mechanics and force last-minute escrow or price holdbacks.
- **PROOF:** LegalVision M&A webinar: practitioners warn that unrecorded debt, property leases, related-party loans, and unreleased third-party bank security routinely cause major completion delays when consents are sought too late. ([source](https://www.youtube.com/watch?v=_xD3DJdlFPI))

### `VC-155` — acquisition_cashflow_underwriting (`PRIMARY`)
- **DON'T:** DO NOT treat seller-presented EBIT or unverified owner add-backs as cash flow available for acquisition debt service without deducting taxes, working capital, maintenance capex, leases, and owner-replacement cost.
- **WHEN:** When underwriting cash flow for a leveraged or seller-financed business acquisition from broker financials.
- **WHY:** EBIT ignores cash outflows for corporate taxes, working capital swings, maintenance capital expenditure, lease obligations, and the market salary needed to replace a departing operator, causing real debt-service capacity to fall sharply below headline EBIT.
- **PROOF:** Quiet Acquirer ('How to Buy a Business Without Paying for It All Upfront'): warns buyers to reconcile EBIT to 3 years of annual accounts, reject unverified seller adjustments, and price in replacing an operationally essential owner plus taxes, leases, and capex. ([source](https://www.youtube.com/watch?v=crwuCkSpL-I))

### `VC-156` — acquisition_debt_stress_testing (`PRIMARY`)
- **DON'T:** DO NOT structure acquisition debt near a 1.0x DSCR or underwrite repayments that only work in an optimistic forecast without stress-testing a 10% sales drop, margin compression, late customer payments, and loss of a major customer.
- **WHEN:** When sizing senior bank debt and seller notes during acquisition financing modeling.
- **WHY:** At ~1.0x DSCR any normal operational shock—a 10% revenue dip, customer churn, margin squeeze, or AR collection delay—pushes cash flow below scheduled principal and interest, triggering lender default, asset seizure, and personal guarantee liability.
- **PROOF:** Quiet Acquirer ('How to Buy a Business Without Paying for It All Upfront'): contrasts 1.0x DSCR (zero cushion) against a €160k cash flow / €130k debt service (~1.23x) example and warns that aggressive seller notes or forecasts failing downside stress tests trigger default clauses and personal guarantee enforcement. ([source](https://www.youtube.com/watch?v=crwuCkSpL-I))

### `VC-157` — acquisition_working_capital_funding (`PRIMARY`)
- **DON'T:** DO NOT rely on asset-based financing to cover goodwill or 100% of the purchase price, and NEVER close without separately reserving cash for post-closing payroll, inventory, suppliers, working capital, and transaction fees.
- **WHEN:** When assembling a multi-source capital stack (bank/asset debt, seller note, partner equity) for an acquisition with limited buyer cash.
- **WHY:** Asset lenders hair-cut or exclude goodwill leaving an equity funding gap, and even a fully funded purchase price starves the business of liquidity on day one when payroll, suppliers, inventory restocking, and legal/tax closing fees hit immediately.
- **PROOF:** Quiet Acquirer ('How to Buy a Business Without Paying for It All Upfront'): explains that asset financing only lends against eligible tangible assets (excluding goodwill) and cites forgetting immediate post-close working capital and professional fees as one of the four fatal acquisition mistakes. ([source](https://www.youtube.com/watch?v=crwuCkSpL-I))

### `VC-159` — earnout_and_deferred_consideration (`PRIMARY`)
- **DON'T:** DO NOT sign deferred consideration or earn-out terms without explicitly specifying payment due dates, clear auditable performance metrics, and contractual remedies if conditions are missed.
- **WHEN:** When bridging a buyer-seller valuation gap using deferred payments or contingent earn-out structures.
- **WHY:** Ambiguous earn-out metrics (such as undefined EBITDA or discretionary adjustments) and missing default/shortfall clauses invite post-closing manipulation allegations and expensive litigation between buyer and seller.
- **PROOF:** Quiet Acquirer ('How to Buy a Business Without Paying for It All Upfront'): emphasizes that deferred consideration contracts must specify exact due dates and failure consequences, and earn-outs require auditable metrics to avoid post-closing disputes. ([source](https://www.youtube.com/watch?v=crwuCkSpL-I))

### `VC-002` — board_governance (`ENCYC`)
- **DON'T:** DO NOT profit from a fiduciary role or enter a transaction with a conflict of duty without explicit informed consent from the principal.
- **WHEN:** Serving as a corporate director, trustee, asset/pension manager, or financial adviser holding entrusted control over beneficiaries' assets or interests.
- **WHY:** Fiduciary duty imposes the highest standard of care in equity and law, strictly barring any conflict of duty and prohibiting the fiduciary from profiting from their position without principal consent.
- **PROOF:** Equitable and statutory fiduciary duty standards in Wikipedia "Fiduciary". ([source](https://en.wikipedia.org/wiki/Fiduciary))

### `VC-003` — board_governance (`ENCYC`)
- **DON'T:** DO NOT assume fiduciary compliance across common-law jurisdictions is satisfied solely by refraining from prohibited self-dealing.
- **WHEN:** Operating boards, funds, or advisory mandates across multiple common-law jurisdictions such as Australia and Canada.
- **WHY:** While Australia recognizes only proscriptive (negative) fiduciary obligations, jurisdictions like Canada enforce both proscriptive and prescriptive (positive) fiduciary duties, creating legal liability for failures to take affirmative protective action.
- **PROOF:** Australian vs. Canadian fiduciary obligation split in Wikipedia "Fiduciary". ([source](https://en.wikipedia.org/wiki/Fiduciary))

### `VC-004` — Bridge Financing (`ENCYC`)
- **DON'T:** DO NOT evaluate a bridge loan on its headline interest rate alone while ignoring upfront points, short-window cost amortization, fees, and lender equity sweeteners.
- **WHEN:** Short-term interim debt spanning 2 weeks to 3 years pending larger permanent or next-stage financing.
- **WHY:** Amortizing upfront points and origination costs over a compressed 2-week-to-3-year duration—layered onto higher nominal rates, extra fees, and equity participation—drives the effective annualized cost of capital far above conventional financing.
- **PROOF:** Standard bridge loan (bridging/caveat/swing loan) terms combine higher interest rates, points, costs amortized over 2 weeks to 3 years, fees, and equity participation sweeteners to price interim risk. ([source](https://en.wikipedia.org/wiki/Bridge_loan))

### `VC-005` — cap_table_and_equity (`ENCYC`)
- **DON'T:** DO NOT value founder or employee common stock assuming pari passu payouts with preferred shareholders during an exit or dividend distribution.
- **WHEN:** Evaluating common equity outcomes in any company whose articles of incorporation or association include preferred stock or private preferred equity.
- **WHY:** Preferred stock is contractually senior to common stock, granting preferred holders priority over ordinary shares in both dividend payments and liquidation proceeds before common receives anything.
- **PROOF:** Preferred vs. common claim hierarchy in Wikipedia "Preferred stock". ([source](https://en.wikipedia.org/wiki/Preferred_stock))

### `VC-006` — cap_table_and_equity (`ENCYC`)
- **DON'T:** DO NOT underwrite preferred stock or private preferred equity with bond-equivalent credit safety or creditor recovery expectations.
- **WHEN:** Comparing preferred stock against corporate bonds in capital-structure underwriting or distressed recovery analysis.
- **WHY:** Preferred shares are subordinate to all bonds and creditors in asset claims upon liquidation, and preferred dividends lack the binding payment guarantee of bond interest, causing credit agencies to rate preferreds below bonds.
- **PROOF:** Credit rating agency subordination mechanics in Wikipedia "Preferred stock". ([source](https://en.wikipedia.org/wiki/Preferred_stock))

### `VC-009` — convertible_instruments (`ENCYC`)
- **DON'T:** DO NOT treat convertible debt conversion as dilution-free financing just because debt obligations disappear from the balance sheet upon conversion.
- **WHEN:** Issuing convertible bonds or startup seed convertible notes that convert into common equity upon a priced round or conversion trigger.
- **WHY:** Although conversion eliminates the issuer's principal and coupon obligations, bondholders/noteholders convert into newly issued shares, permanently diluting existing shareholders' equity ownership and reducing per-share value.
- **PROOF:** Wikipedia "Convertible bond" mechanics (debt extinguishment vs. new equity issuance). ([source](https://en.wikipedia.org/wiki/Convertible_bond))

### `VC-010` — convertible_instruments (`ENCYC`)
- **DON'T:** DO NOT issue or model public convertible bonds assuming holders will act as passive, long-only debt investors.
- **WHEN:** Public convertible bonds trading below theoretical fair value while the issuer's underlying equity can be shorted.
- **WHY:** Because convertible bonds frequently trade below fair value while embedding an equity call option, arbitrageurs go long the convertible bond and short the underlying stock, creating sustained short-selling pressure on the issuer's equity.
- **PROOF:** Convertible arbitrage strategy documented in Wikipedia "Convertible bond". ([source](https://en.wikipedia.org/wiki/Convertible_bond))

### `VC-011` — convertible_instruments (`ENCYC`)
- **DON'T:** DO NOT underwrite convertible bonds or seed convertible notes expecting full non-convertible bond yields or full senior creditor guarantees.
- **WHEN:** Pricing convertible debt or investing in early-stage startups via convertible notes prior to a priced equity round.
- **WHY:** The embedded equity conversion option reduces the coupon yield below comparable non-convertible debt, and startup convertible notes provide only limited debt protection at the start while deferring valuation until a future financing round.
- **PROOF:** Wikipedia "Convertible bond" yield-tradeoff and seed-note risk analysis. ([source](https://en.wikipedia.org/wiki/Convertible_bond))

### `VC-013` — Corporate Governance & Takeovers (`ENCYC`)
- **DON'T:** DO NOT attempt to bypass a target's board by negotiating takeover share prices directly with shareholders while a poison pill is in force.
- **WHEN:** Unsolicited takeover bids against corporations whose board has attached shareholder rights options or warrants to existing stock.
- **WHY:** Because only the board of directors has discretion to revoke the plan—and direct purchases past the trigger unleash massive dilution against the bidder—bypassing the board fails and forces the acquirer to negotiate revocation with the board.
- **PROOF:** Shareholder rights plans are issued by the board as options or warrants attached to existing shares to block direct bidder-shareholder price negotiations and can only be revoked at the board's discretion. ([source](https://en.wikipedia.org/wiki/Shareholder_rights_plan))

### `VC-020` — Hostile M&A & Boards (`ENCYC`)
- **DON'T:** DO NOT accumulate target company shares past a shareholder rights plan ('poison pill') ownership threshold without securing prior board revocation.
- **WHEN:** Share accumulation in a target company with an active poison pill approaching the trigger percentage (such as 20% of shares).
- **WHY:** Breaching the trigger automatically entitles every non-bidder shareholder to buy newly issued shares at a discount, mechanically diluting the bidder's ownership percentage and inflating the total capital required to complete the takeover.
- **PROOF:** Shareholder rights plans devised in the early 1980s trigger at a set threshold (e.g., 20% ownership), granting all other shareholders discounted new shares that dilute the bidder's stake and substantially raise the bid cost. ([source](https://en.wikipedia.org/wiki/Shareholder_rights_plan))

### `VC-021` — IPO Governance Transition (`ENCYC`)
- **DON'T:** DO NOT rely on private-company drag-along provisions to force minority participation in corporate transactions after an initial public offering.
- **WHEN:** Any post-IPO corporate sale, takeover, or restructuring involving legacy VC/PE shareholders agreements.
- **WHY:** Drag-along clauses typically terminate automatically at IPO, leaving majority shareholders without contractual power to compel public minority holders to tender or sell.
- **PROOF:** Standard VC/PE drag-along rights terminate upon an initial public offering (IPO). ([source](https://en.wikipedia.org/wiki/Drag-along_right))

### `VC-022` — Leveraged Buyouts (`ENCYC`)
- **DON'T:** DO NOT maximize leveraged buyout (LBO) debt-to-equity ratios on tax-shield arithmetic without verifying operating cash-flow resilience against downside scenarios.
- **WHEN:** High debt-to-equity LBOs where sponsors stack debt to capture tax-deductible interest shields and amplify equity upside.
- **WHY:** Mandatory debt-service obligations magnify cash-flow losses if post-buyout performance weakens; once operating cash flows fall short of debt service, the company enters insolvency or a debt-to-equity swap transferring ownership and control from equity sponsors to lenders.
- **PROOF:** Financial sponsors in LBOs (MBOs, MBIs, secondary/tertiary buyouts, PtP) frequently over-leveraged targets to maximize equity returns, causing insufficient cash flows to service debt, insolvency, or debt-to-equity swaps that stripped equity owners of control. ([source](https://en.wikipedia.org/wiki/Leveraged_buyout))

### `VC-023` — Leveraged Buyouts (`ENCYC`)
- **DON'T:** DO NOT pledge acquiring-company assets alongside target assets as LBO collateral without sizing debt for magnified downside cash-flow losses.
- **WHEN:** Corporate or sponsor-backed LBOs where loans are cross-secured by assets of both the target and the acquirer.
- **WHY:** Because debt carries fixed service claims across both collateral pools, poor post-buyout operational performance compounds cash-flow deficits and puts the acquiring entity's pledged assets at risk alongside the target's.
- **PROOF:** LBO financing structures collateralize loans against both the acquired company's assets and the acquiring company's assets, magnifying cash-flow losses if the acquisition underperforms. ([source](https://en.wikipedia.org/wiki/Leveraged_buyout))

### `VC-024` — M&A Exit Mechanics (`ENCYC`)
- **DON'T:** DO NOT exercise a drag-along right while offering dragged minority shareholders worse price, consideration, or terms than the majority sellers receive.
- **WHEN:** Majority shareholders triggering a contractual drag-along clause to compel minority equity holders to join a sale.
- **WHY:** Drag-along rights balance majority exit liquidity with a contractual parity safeguard; offering inferior terms violates the same-terms-and-conditions requirement protecting minority investors.
- **PROOF:** Standard VC/PE stock purchase and shareholders agreement drag-along provisions require the prospective owner to offer the same terms and conditions to minority shareholders as to majority shareholders. ([source](https://en.wikipedia.org/wiki/Drag-along_right))

### `VC-025` — ma_and_takeovers (`ENCYC`)
- **DON'T:** DO NOT launch a hostile corporate raid or activist control play on a public company assuming a large voting stake guarantees uncontested execution.
- **WHEN:** Acquiring a large public equity stake to force executive replacement, downsizing, or liquidation against incumbent management's wishes.
- **WHY:** Target boards deploy structural legal and balance-sheet defenses—poison pills, golden parachutes, and deliberate debt increases—that dilute the raider's position, spike change-of-control payouts, and eliminate unencumbered balance-sheet value.
- **PROOF:** 1970s–1990s US corporate raid countermeasures documented in Wikipedia "Corporate raid". ([source](https://en.wikipedia.org/wiki/Corporate_raid))

### `VC-027` — Seed Financing & SAFEs (`ENCYC`)
- **DON'T:** DO NOT underwrite or treat a SAFE ('SAFE note') as convertible debt carrying a maturity date or principal repayment obligation.
- **WHEN:** Early-stage startup investing via SAFEs instead of convertible promissory notes prior to a priced equity round or exit.
- **WHY:** Because a SAFE has neither a maturity date nor a repayment obligation, investors have no contractual debt-maturity trigger to demand principal repayment if the startup never raises a priced round or achieves a liquidity event.
- **PROOF:** Y Combinator's Simple Agreement for Future Equity (SAFE, misnamed 'SAFE note') grants stock only upon a priced funding round or liquidity event and explicitly lacks the maturity date and repayment obligation of a convertible note. ([source](https://en.wikipedia.org/wiki/Simple_agreement_for_future_equity))

### `VC-028` — Shareholders Agreements (`ENCYC`)
- **DON'T:** DO NOT assume majority shareholders possess an automatic statutory right to force minority shareholders into a company sale.
- **WHEN:** Structuring VC/PE governance or negotiating an exit to a buyer demanding 100% ownership in jurisdictions without statutory drag-along rights.
- **WHY:** Without explicit contractual drag-along provisions and a specified shareholder trigger threshold in the shareholders agreement or articles of association, holdout minority investors cannot be compelled to sell and can block a full-control acquisition.
- **PROOF:** In most jurisdictions, VC/PE drag-along and tag-along rights are non-statutory and must be explicitly written into the shareholders agreement or articles of association with a defined trigger percentage. ([source](https://en.wikipedia.org/wiki/Drag-along_right))

### `VC-029` — Term Sheets & Governance (`ENCYC`)
- **DON'T:** DO NOT substitute a tag-along right when majority investors need contractual certainty to deliver 100% of company equity to an acquirer.
- **WHEN:** Drafting exit-control clauses in VC/PE shareholders agreements for companies whose future buyers may require total control.
- **WHY:** A tag-along right grants minority investors a co-sale option without a duty to sell, leaving the majority unable to overcome minority holdouts if a buyer requires 100% ownership.
- **PROOF:** Tag-along rights allow minority shareholders to sell on the same terms (and require the buyer to offer them), whereas only drag-along rights compel minority shareholders to sell. ([source](https://en.wikipedia.org/wiki/Drag-along_right))

### `VC-030` — Venture Debt (`ENCYC`)
- **DON'T:** DO NOT assume venture debt facilities are completely non-dilutive without accounting for attached lender equity warrants.
- **WHEN:** Startups and growth companies without positive cash flows or substantial collateralizable assets raising venture debt or venture leasing to extend runway.
- **WHY:** Because specialized lenders offset elevated default risk from cash-negative, collateral-light borrowers by attaching equity purchase warrants to the debt, exercising those warrants dilutes existing founders and equity investors.
- **PROOF:** Specialized banks and non-bank venture debt lenders frequently pair loans to cash-negative, low-collateral startups with warrants (rights to purchase equity) to compensate for higher default risk. ([source](https://en.wikipedia.org/wiki/Venture_debt))

### `VC-031` — Venture Finance Term Sheets (`ENCYC`)
- **DON'T:** DO NOT model common-stock or founder payouts in an exit, IPO, or dividend event pro-rata while ignoring preferred liquidation preference queues.
- **WHEN:** Any distribution or liquidity event (M&A sale, IPO, dividend payout, or liquidation) in a venture-backed private company.
- **WHY:** Liquidation preferences create a senior payout queue requiring preferred investors' invested capital to be returned first; common holders receive distributions only from residual proceeds remaining after senior preference claims are satisfied.
- **PROOF:** Venture finance liquidation preferences queue investor claims so preferred investors receive their investment money back first before other company owners in a sale, public offering, dividend, or liquidation event. ([source](https://en.wikipedia.org/wiki/Liquidation_preference))

## Tier A — Empirical Failure Modes & Postmortems (74)

### `VC-032` — board_governance (`PRIMARY`)
- **DON'T:** DO NOT raise institutional VC funding expecting to keep 100% of your CEO time focused on building the product and company.
- **WHEN:** Operating as a founder-CEO immediately after closing a priced institutional round such as Series A.
- **WHY:** Closing venture capital structurally redirects roughly 50% of CEO time to managing the board of directors and preparing the next funding round, starving core company-building bandwidth.
- **PROOF:** Post-Series A CEO bandwidth split reported by `rsweeney21` in HN "Boards are dangerous to founder/CEOs". ([source](https://news.ycombinator.com/item?id=29320078))

### `VC-033` — board_governance (`PRIMARY`)
- **DON'T:** DO NOT rely on VC board members' fundraising claims of being "helpful" to fix post-Series A company fundamentals.
- **WHEN:** After closing a Series A and seating institutional VC directors on the board.
- **WHY:** An investor director's sole job is enabling the next funding round; if metrics falter, VC boards frequently fire the founder-CEO within ~6 months of closing without improving underlying fundamentals, often leading to an acqui-hire.
- **PROOF:** 6-month post-Series A CEO firings ending in acqui-hire (`rsweeney21`, `sirspacey`) in HN "Boards are dangerous to founder/CEOs". ([source](https://news.ycombinator.com/item?id=29320078))

### `VC-035` — cap_table_and_equity (`PRIMARY`)
- **DON'T:** DO NOT over-raise venture capital at an inflated valuation above what business fundamentals can clear on exit.
- **WHEN:** Fundraising in frothy markets where raising excess capital at peak valuations is treated as a win.
- **WHY:** Excess capital at inflated valuations creates insurmountable preference benchmarks; when the company eventually sells below that overhang—as in FanDuel's >$1B sale—preferred claims consume the proceeds and common stock held by founders and employees pays zero.
- **PROOF:** FanDuel >$1B acquisition leaving founders with $0, cited by `exogeny` in HN "Ask HN: Startup employees getting nothing after acquisition". ([source](https://news.ycombinator.com/item?id=26098882))

### `VC-036` — cofounder_governance (`PRIMARY`)
- **DON'T:** DO NOT let a single co-founder hold unilateral custody over all corporate bank accounts, cash, and administrative passwords.
- **WHEN:** Assigning financial/operational custody at founding and prior to any co-founder termination or split.
- **WHY:** Unilateral control over cash, banking, and core credentials gives a disgruntled co-founder immediate retaliation leverage to threaten or paralyze company operations when removal is attempted.
- **PROOF:** Co-founder hostage-leverage warning in HN "Ask HN: How to fire your co-founder?" (`bushido`, `thiloberlin`). ([source](https://news.ycombinator.com/item?id=6967516))

### `VC-037` — dilution, leverage & capital efficiency (`PRIMARY`)
- **DON'T:** Do NOT stockpile excess venture cash out of fear or raise capital when desperate for money instead of growing on customer revenue and organic traction first.
- **WHEN:** Determining round sizes and fundraising timing before achieving organic demand or unit profitability.
- **WHY:** Excess cash removes the resource constraint that forces product innovation, while raising when desperate for cash destroys negotiating leverage and locks in heavy equity dilution and loss of founder control that compounds through exit.
- **PROOF:** YC Partners, 'YC Founders Made These Fundraising Mistakes (Part 2)'—contrasts cash-desperate dilution with Facebook's early ad profitability and Google's pre-funding google.stanford.edu traction preserving founder equity and control at IPO. ([source](https://www.youtube.com/watch?v=6606a2ka-jQ))

### `VC-038` — early_stage_founder_prioritization (`PRIMARY`)
- **DON'T:** Do not prioritize startup "sizzle" (press, conferences, premature hiring, and investor meetings) ahead of shipping product and talking to users.
- **WHEN:** Allocating scarce founder time in an early-stage startup before achieving genuine product-market traction.
- **WHY:** Spending founder bandwidth on external status signals simulates startup progress while starving the actual value-creation loop of shipping code, putting it in users' hands, observing reaction, and iterating.
- **PROOF:** Michael Seibel (YC) talk "The Biggest Mistakes First-Time Founders Make": Seibel calls chasing press, hiring, conferences, and investors over pushing product and talking to users "cargo culting the startup" ("prioritizing sizzle over steak"). ([source](https://www.youtube.com/watch?v=D56QeyyQMLI))

### `VC-039` — early_stage_iteration (`PRIMARY`)
- **DON'T:** Do NOT treat early pre-launch or immediate post-launch startup ideas as heavy, fixed commitments rather than rapidly cycling through assumptions.
- **WHEN:** Operating an early-stage startup pre-launch or shortly after launch before achieving product-market fit.
- **WHY:** Remaining attached to an unproven early version of an idea slows learning and burns scarce time via opportunity cost instead of rapidly testing assumptions to locate the viable version of the product.
- **PROOF:** Dalton Caldwell (Y Combinator partner), "All About Pivoting", contrasting full-company pivots (like Glitch with 100 employees shutting down to become Slack) against early-stage startups that move too slowly by failing to constantly iterate ideas. ([source](https://www.youtube.com/watch?v=8pNxKX1SUGE))

### `VC-040` — external_platform_dependency (`PRIMARY`)
- **DON'T:** Do NOT keep building a startup whose takeoff depends on an external macro adoption wave outside your control.
- **WHEN:** Your startup's growth is blocked waiting for a third-party hardware platform, ecosystem, or macro trend to reach mainstream adoption.
- **WHY:** Founders have zero control over third-party adoption timelines, leaving the company passively stalled hoping someone else executes while runway and opportunity cost burn away.
- **PROOF:** Dalton Caldwell (Y Combinator partner), "All About Pivoting", citing startups waiting for mainstream VR headset adoption (e.g., Facebook VR hardware) or mainstream crypto adoption as canonical triggers to pivot. ([source](https://www.youtube.com/watch?v=8pNxKX1SUGE))

### `VC-041` — founder-investor dynamics (`PRIMARY`)
- **DON'T:** Do NOT place investors at the center of your startup by treating them like teachers or bosses whose 'A' grade you win with a pitch deck rather than focusing on customers.
- **WHEN:** Founders transitioning from school or corporate hierarchies (such as mid-level Big Tech engineering roles) into startup building and pitching.
- **WHY:** Pattern-matching employee/student authority-pleasing onto VCs optimizes the company for pitch theater instead of solving customer problems, depriving the business of the real customer demand that actually compels investment.
- **PROOF:** Michael Seibel and YC co-host, 'YC Founders Made These Fundraising Mistakes (Part 1)'—diagnoses investor-pleasing as misplaced school/corporate authority pattern-matching that distracts founders from customer pull. ([source](https://www.youtube.com/watch?v=6606a2ka-jQ))

### `VC-042` — founder_focus_opportunity_cost (`PRIMARY`)
- **DON'T:** Do NOT attempt to work on multiple startup ideas simultaneously when evidence shows your primary idea is not working.
- **WHEN:** Holding onto an underperforming startup concept while wanting to explore alternative ideas.
- **WHY:** Execution capacity only supports one venture at a time; splitting attention or lingering on an idea with negative evidence incurs direct opportunity cost against committing fully to a viable alternative.
- **PROOF:** Dalton Caldwell (Y Combinator partner), "All About Pivoting", identifying opportunity cost and the constraint that "you can only really work on one thing at a time" as the primary reason founders must cleanly pivot. ([source](https://www.youtube.com/watch?v=8pNxKX1SUGE))

### `VC-043` — fundraising timing & traction leverage (`PRIMARY`)
- **DON'T:** Do NOT fundraise pre-product or pre-metrics in hopes of avoiding investor judgment on weak revenue or launch traction.
- **WHEN:** Pre-launch founders deciding whether to pitch investors on a deck before building an MVP and testing customer demand.
- **WHY:** Pre-metric fundraising is usually fear-based avoidance of discovering nobody wants the product; in ~97% of cases, launching an MVP with real customers and a growing metric provides vastly higher investor leverage and closes rounds dramatically faster.
- **PROOF:** Michael Seibel and YC co-host, 'YC Founders Made These Fundraising Mistakes (Part 1)'—cites a founder who pitched 140 investors for 2 angel checks without growth versus raising a seed round in 1 week with growing metrics, noting an MVP with customers gives higher leverage ~97% of the time. ([source](https://www.youtube.com/watch?v=6606a2ka-jQ))

### `VC-044` — fundraising_strategy (`PRIMARY`)
- **DON'T:** DO NOT plan capital-intensive (e.g., hardware) startup liquidity, round sizing, and milestone timing using SaaS capital-requirement templates.
- **WHEN:** Modeling early-stage funding tranches and runway for hardware or other high-upfront-CapEx ventures.
- **WHY:** Capital-intensive businesses require much larger upfront cash before revenue than SaaS startups; planning with SaaS funding sizes and timing forces painful emergency dilution or kills the company mid-build.
- **PROOF:** Hardware vs. SaaS dilution failure analysis by `jacquesm` in HN "Show HN: Startup funding simulator". ([source](https://news.ycombinator.com/item?id=39120647))

### `VC-049` — product_market_fit_uncanny_valley (`PRIMARY`)
- **DON'T:** Do NOT let "a little bit of traction" and sunk-cost loss aversion keep you grinding on an idea that lacks real product-market fit.
- **WHEN:** A startup has accumulated modest initial usage (a few users) after substantial founder effort, yet growth and retention remain weak.
- **WHY:** While an outright total failure lets founders declare idea bankruptcy immediately with zero regret, a trickle of traction feeds loss aversion and traps founders in the "uncanny valley of product-market fit" for long periods.
- **PROOF:** Dalton Caldwell (Y Combinator partner), "All About Pivoting", noting from YC batches that immediate total-failure ideas give founders an advantage over "uncanny valley of product-market fit" startups with a few users that trap talented teams for years. ([source](https://www.youtube.com/watch?v=8pNxKX1SUGE))

### `VC-050` — seed_to_series_a_conviction (`PRIMARY`)
- **DON'T:** Do not commit to a seed-funded startup around a leftover pivot that neither co-founder views as their life's work.
- **WHEN:** Continuing a pivoted project ("eBay power-seller tools") that simply kept going through a seed round without deep founder conviction in the mission.
- **WHY:** Without genuine excitement to sustain endurance, hitting the Series A fundraising wall triggers a rapid drop in team morale, turning an early acquihire into a graceful exit rather than pushing through.
- **PROOF:** Harj Taggar on Y Combinator Light Cone ("How Top 1% Founders Navigate Co-founder Conflict"), explaining how his 2007 startup with Patrick Collison raised a seed round, failed to raise a Series A, lost morale, and took an acquihire within a year. ([source](https://www.youtube.com/watch?v=bvjyaz4ZiVI))

### `VC-051` — startup_strategy_discipline (`PRIMARY`)
- **DON'T:** Do NOT pivot chronically or switch into a new idea solely because a TechCrunch article or recent VC round hyped a hot trend.
- **WHEN:** Evaluating a pivot after seeing press coverage of competitors raising venture funding in a trendy sector.
- **WHY:** Chasing media fundraising hype or chronically resetting ideas prevents you from ever following a single hypothesis all the way through to real execution signal.
- **PROOF:** Dalton Caldwell (Y Combinator partner), "All About Pivoting", explicitly rejecting hype-driven TechCrunch fundraising pivots and chronic serial idea-switching as invalid pivot criteria. ([source](https://www.youtube.com/watch?v=8pNxKX1SUGE))

### `VC-052` — survivorship_bias_decision_making (`PRIMARY`)
- **DON'T:** Do NOT use inspirational "never give up, succeeded after 5 years" founder anecdotes to justify delaying a pivot.
- **WHEN:** Weighing whether to persist with a struggling startup based on motivational stories of eventual long-term breakthroughs.
- **WHY:** Survivorship-bias anecdotes mask base-rate probabilities just like lottery-winner stories; treating outliers as an operating strategy displaces statistical decision-making and accountability.
- **PROOF:** Dalton Caldwell (Y Combinator partner), "All About Pivoting", likening 5-year persistence anecdotes to someone winning the lottery after playing daily for 5 years—true stories that are statistically non-actionable. ([source](https://www.youtube.com/watch?v=8pNxKX1SUGE))

### `VC-086` — ma_corporate_strategy (`PRIMARY`)
- **DON'T:** DO NOT use M&A as a recurring substitute for organic growth without maintaining the capability to expand organically.
- **WHEN:** A management team or CFO begins relying on serial acquisitions to sustain top-line corporate growth targets.
- **WHY:** Acquisitions act like a corporate addiction: once a company starts growing through M&A, it becomes very difficult to return to growing the old-fashioned organic way, trapping the firm in escalating deal dependence where acquisitions routinely destroy value.
- **PROOF:** Aswath Damodaran in "Session 25: Acquisition Valuation" recounts titling his serial-acquirer CFO seminar "Acquirers Anonymous: Seven Steps to Sobriety" because more value is destroyed through acquisitions than any other corporate action and serial acquirers struggle to return to organic growth. ([source](https://www.youtube.com/watch?v=ovCrsa7SFK8))

### `VC-087` — ma_deal_structuring (`PRIMARY`)
- **DON'T:** NEVER let deal-structuring and execution mechanics substitute for proving standalone economic rationale before committing to an acquisition.
- **WHEN:** Running an M&A transaction where internal deal teams and advisors spend most of their bandwidth on deal structure and execution logistics.
- **WHY:** The valuation component of M&A is minimal compared to deal-structuring mechanics, so transaction momentum routinely drives heavy deal-making with very little scrutiny of whether the acquisition makes economic sense, locking the buyer into an uneconomic deal.
- **PROOF:** Aswath Damodaran in "Session 25: Acquisition Valuation" notes he declined to teach a full M&A course because valuation takes one session while the rest is deal-making, and most acquisitions feature intense deal-making with very little thought to whether the deal makes sense. ([source](https://www.youtube.com/watch?v=ovCrsa7SFK8))

### `VC-088` — ma_deal_confidentiality (`PRIMARY`)
- **DON'T:** DO NOT treat target stock price increases during the 15 to 20 days prior to an M&A announcement as clean unaffected market valuation.
- **WHEN:** Benchmarking an acquisition offer price or takeover premium for a public target immediately ahead of deal announcement.
- **WHY:** Target share prices exhibit a systematic upward drift over the 15 to 20 days before announcement because information leaks allow outsiders to trade ahead of the ~20% announcement pop, distorting the unaffected baseline and inflating premium calculations.
- **PROOF:** Aswath Damodaran in "Session 25: Acquisition Valuation" presents event-study evidence showing target share prices jump ~20% on announcement day after drifting upward over the preceding 15 to 20 days, attributing that pre-announcement drift to information leaks. ([source](https://www.youtube.com/watch?v=ovCrsa7SFK8))

### `VC-089` — ma_acquisition_pricing (`PRIMARY`)
- **DON'T:** NEVER assume M&A creates net market value just because target shareholders earn a ~20% announcement-day windfall.
- **WHEN:** Pricing a public-company acquisition where the acquiring firm is roughly 10x larger than the target company.
- **WHY:** While target shares jump ~20% on announcement, acquiring company shares fall ~2% on average; because the typical bidder is roughly 10 times larger than the target, the 2% acquirer decline offsets the target gain, revealing a zero-sum value transfer driven by systematic overpayment.
- **PROOF:** Aswath Damodaran in "Session 25: Acquisition Valuation" compares announcement-day returns (targets +20%, acquirers -2% at ~10x target size) to show M&A acts collectively as a zero-sum wealth transfer from acquirer shareholders to target shareholders because bidders overpay. ([source](https://www.youtube.com/watch?v=ovCrsa7SFK8))

### `VC-091` — ma_post_merger_evaluation (`PRIMARY`)
- **DON'T:** DO NOT declare an acquisition value-accretive unless its post-deal return on capital exceeds cost of capital AND the acquirer outperforms its peer group.
- **WHEN:** Auditing completed acquisitions over a 5-year post-merger window to verify whether projected synergy and control value actually materialized.
- **WHY:** Ignoring either the absolute NPV hurdle (ROIC > cost of capital including synergies) or relative margin and return gains versus peers conceals value destruction; across five decades of 5-year post-merger audits, most acquirers fail one or both tests.
- **PROOF:** Aswath Damodaran in "Session 25: Acquisition Valuation" cites McKinsey 5-year post-M&A studies repeated over five decades using two tests—ROIC vs. cost of capital and margin/return performance vs. peers—finding that most acquisitions fail at least one test and many fail both. ([source](https://www.youtube.com/watch?v=ovCrsa7SFK8))

### `VC-092` — ma_synergy_underwriting (`PRIMARY`)
- **DON'T:** NEVER build an acquisition valuation that relies on higher margins or lower costs without accounting for a ~50% probability of zero synergy and ~33% risk of reverse synergy.
- **WHEN:** Underwriting synergy assumptions to justify paying a control or strategic acquisition premium over standalone target value.
- **WHY:** Empirical post-merger audits show higher margins or lower costs materialize in only ~16% of mergers, half of all deals produce zero margin or growth improvement, and roughly one-third actively degrade performance via reverse synergy.
- **PROOF:** Aswath Damodaran in "Session 25: Acquisition Valuation" cites the KPMG late-1990s merger study finding higher margins or lower costs in only ~16% of mergers, zero margin or growth effect in 50%, and reverse synergy in roughly one-third. ([source](https://www.youtube.com/watch?v=ovCrsa7SFK8))

### `VC-093` — ma_post_merger_integration (`PRIMARY`)
- **DON'T:** DO NOT project combined post-merger growth as an uninterrupted continuation of each standalone company's growth rate when merging two growing firms.
- **WHEN:** Combining two growing companies (e.g., two businesses each growing at 10%) where organizational and cultural integration is required.
- **WHY:** Cultural clashes and operational friction inside the combined entity trigger reverse synergy in roughly one-third of mergers, causing two 10%-growth companies to decelerate to 7% combined growth after merging.
- **PROOF:** Aswath Damodaran in "Session 25: Acquisition Valuation" illustrates KPMG's reverse-synergy finding (~1/3 of mergers) with two 10%-growth companies merging and slowing to a 7% combined growth rate due to cultural clashes or operational integration problems. ([source](https://www.youtube.com/watch?v=ovCrsa7SFK8))

### `VC-094` — ma_capital_allocation_risk (`PRIMARY`)
- **DON'T:** DO NOT underwrite an acquisition on the assumption that the combined business will remain intact indefinitely without pricing in the ~50% 10-year divestiture rate.
- **WHEN:** Modeling long-term capital allocation and terminal value for strategic corporate acquisitions.
- **WHY:** Half of all acquisitions are reversed and sold off within 10 years of closing (often around year 7), representing an explicit admission by the acquirer that the transaction failed and forcing capital losses after years of integration drag.
- **PROOF:** Aswath Damodaran in "Session 25: Acquisition Valuation" highlights that half of all acquisitions are reversed within 10 years (for example, buying a company and selling it 7 years later), calling it the ultimate admission that the deal did not work out. ([source](https://www.youtube.com/watch?v=ovCrsa7SFK8))

### `VC-095` — ma_cross_border_valuation (`PRIMARY`)
- **DON'T:** NEVER treat a positive acquirer stock reaction at announcement or through month 2 as proof that an emerging-market or cross-border acquirer avoided overpayment.
- **WHEN:** Evaluating cross-border acquisitions by emerging-market buyers (such as Indian corporates acquiring US or European targets) in the first two months post-announcement.
- **WHY:** Overpayment and overstated synergy/control benefits cut across geographies: emerging-market acquirers often see an initial stock rally peaking around month 2 before sliding below pre-acquisition levels by month 12 and reaching -3% by month 20 as promised benefits fail to appear.
- **PROOF:** Aswath Damodaran in "Session 25: Acquisition Valuation" cites a study of Indian acquirers (alongside Tata Group deals like Tata Steel/Corus and Tata Tea) showing acquirer stock gains peaking at ~2 months, turning negative by ~1 year, and falling 3% below pre-deal levels by month 20. ([source](https://www.youtube.com/watch?v=ovCrsa7SFK8))

### `VC-096` — corporate_finance_real_options (`PRIMARY`)
- **DON'T:** DO NOT price corporate bonds with interest-rate caps, floors, floating rates, or conversion features using plain coupon-and-maturity present value alone.
- **WHEN:** Valuing non-vanilla debt instruments within a company's capital structure rather than simple fixed-coupon bonds.
- **WHY:** Only basic bonds can be priced by taking the present value of coupons and maturity; interest-rate caps, floors, floating-rate provisions, and conversion rights embed option applications whose asymmetric payoffs are mispriced by static bond cash-flow discounting.
- **PROOF:** Aswath Damodaran in "Session 24: Distressed Equity as an Option and Acquisition Valuation (part 1)" contrasts simple bonds valued via coupon/maturity present value against floating-rate bonds with caps/floors and convertibles, noting those embedded features are option applications. ([source](https://www.youtube.com/watch?v=7oUgHVSn5Y0))

### `VC-097` — capital_budgeting_real_options (`PRIMARY`)
- **DON'T:** DO NOT model the real option to abandon an investment as a call option or omit exit flexibility when valuing uncertain capital projects.
- **WHEN:** Applying real-options valuation to capital budgeting projects where management can exit early if performance disappoints.
- **WHY:** Unlike delay and expansion real options, abandonment is uniquely a put option; omitting or misclassifying it ignores the downside loss-truncation value created by retaining the flexibility to get out of a failed investment.
- **PROOF:** Aswath Damodaran in "Session 24: Distressed Equity as an Option and Acquisition Valuation (part 1)" explains that among delay, expand, and abandon real options, abandonment is uniquely a put option that adds project value by limiting losses and giving flexibility to exit if an investment fails. ([source](https://www.youtube.com/watch?v=7oUgHVSn5Y0))

### `VC-100` — term_sheet_dispute_resolution (`PRIMARY`)
- **DON'T:** DO NOT reject judge-ruled bench-trial clauses in favor of jury trials when negotiating dispute-resolution terms in financing documents.
- **WHEN:** When reviewing governing-law and jury-waiver provisions in Series A term sheets and investment agreements.
- **WHY:** Jury trials leave complex corporate disputes to a random group of laypeople, creating an unpredictable wild card that prevents your lawyers from forecasting outcomes. Judge-ruled proceedings follow established legal precedent, allowing counsel to study past rulings and give actionable advice that keeps you on the right side of the law.
- **PROOF:** HN Veteran dkoston in 'A Standard and Clean Series A Term Sheet' (HN id=19019017), contrasting judicial precedent predictability against the random 'wild card' risk of jury trials. ([source](https://news.ycombinator.com/item?id=19019017))

### `VC-101` — liquidation_preference_negotiation (`PRIMARY`)
- **DON'T:** DO NOT argue that the threat of breach-of-fiduciary-duty lawsuits replaces the need for liquidation preferences in a term sheet.
- **WHEN:** When negotiating Series A downside protections and debating investor anti-fraud safeguards in early-stage financings.
- **WHY:** Investors will not rely on post-hoc fiduciary duty litigation as a substitute for hard contractual liquidation preferences against fraud or bad-faith exits. If you want protection against founders bearing all downside risk in a good-faith downturn, negotiate a mechanism allowing the board—including the investor board member—to waive the preference rather than trying to eliminate it.
- **PROOF:** HN Veteran siegel in 'A Standard and Clean Series A Term Sheet' (HN id=19019017), noting fiduciary-duty lawsuits are not a reasonable substitute for liquidation preferences and proposing board-level waivers (with investor director approval) instead. ([source](https://news.ycombinator.com/item?id=19019017))

### `VC-105` — valuation_pacing_down_round (`PRIMARY`)
- **DON'T:** NEVER maximize your current round's valuation (such as raising $10M for 20%) unless you are confident you can grow into or maintain that valuation by your next raise.
- **WHEN:** When pricing a venture round and negotiating maximum cash at the highest possible valuation ahead of future funding rounds.
- **WHY:** Clawing maximum dollars at an unsustainable valuation—like taking $10M for 20%—sets a high benchmark for the next round; if you later must sell the next 20% for less than $10M, you explicitly tell investors that their investment has devalued, turning your earlier valuation victory into a painful down-round trap.
- **PROOF:** HN Veteran teclordphrack2 in 'SoftBank has walked away from startups, months after submitting term sheets' (HN id=21969240), illustrating how selling 20% for $10M and later selling 20% for less than $10M signals devaluation. ([source](https://news.ycombinator.com/item?id=21969240))

### `VC-106` — capital_allocation_burn_rate (`PRIMARY`)
- **DON'T:** DO NOT raise a large $10M+ round without concrete, tangible deployment milestones already defined for the capital.
- **WHEN:** When sizing a venture financing round and evaluating large term sheets that exceed immediate operational requirements.
- **WHY:** Excess cash without clear, tangible uses acts as a resource curse that gets absorbed into non-productive overhead—hiring PR staff, leasing over-expensive office space, and bloating headcount—inflating burn while eroding the operational discipline of running lean.
- **PROOF:** HN Veteran Barrin92 in 'SoftBank has walked away from startups, months after submitting term sheets' (HN id=21969240), warning that raising $10M without tangible uses becomes a 'resource curse' of PR hires, pricey offices, and bloated headcount. ([source](https://news.ycombinator.com/item?id=21969240))

### `VC-107` — vc_market_fit_selection (`PRIMARY`)
- **DON'T:** DO NOT raise venture capital to enter an established, crowded industry weighed down by complex legal entanglements without a truly transformative advantage.
- **WHEN:** When deciding whether to pursue institutional VC funding (especially mega-round term sheets) for an operational or traditional-industry business.
- **WHY:** Businesses operating like traditional players inside saturated, legally entangled markets lack the step-change transformation required to sustain venture-scale return expectations; forcing VC capital onto that model leads to fragile later-stage financings where large backers walk away even after issuing term sheets.
- **PROOF:** HN Veteran grumple in 'SoftBank has walked away from startups, months after submitting term sheets' (HN id=21969240), questioning why VC is involved in Honor given existing competitors and complex legal entanglements in an established industry. ([source](https://news.ycombinator.com/item?id=21969240))

### `VC-109` — trademark_brand_dependency_risk (`PRIMARY`)
- **DON'T:** DO NOT aggressively market a commercial product under an upstream open-source project's trademarked brand without a formal trademark license.
- **WHEN:** When scaling commercial go-to-market positioning or auditing IP/litigation risk for an ecosystem-dependent startup during fundraising or M&A diligence.
- **WHY:** Even when the underlying code is open source, marketing heavily with the upstream trademark exposes the company to brand-piggybacking claims, punitive commercial term sheets (such as Automattic's 8% demand), and existential trademark litigation that the brand owner can win in court.
- **PROOF:** HN Veteran wouldbecouldbe in 'Automattic–WP Engine Term Sheet' (HN id=41718485), noting WP Engine's heavy WordPress brand marketing and exposure to trademark litigation over piggybacking on the brand rather than just the software. ([source](https://news.ycombinator.com/item?id=41718485))

### `VC-110` — founder_engineering_time_management (`PRIMARY`)
- **DON'T:** NEVER schedule a single 1-hour meeting in the middle of a maker's morning or afternoon work block.
- **WHEN:** When managing or collaborating with programmers, writers, or technical founders operating on half-day maker blocks.
- **WHY:** A single mid-block meeting splits a half-day chunk into two fragments too small for deep work, acts like throwing an exception that forces a mode switch, and lowers morale enough beforehand to deter starting ambitious projects all day.
- **PROOF:** Paul Graham in "Maker's Schedule, Manager's Schedule" explaining how one meeting splits a half-day programming or writing block into two unusable fragments and deters starting ambitious work all day. ([source](https://paulgraham.com/makersschedule.html))

### `VC-112` — founder_office_hours_scheduling (`PRIMARY`)
- **DON'T:** DO NOT scatter office hours or external appointments across the workday instead of clustering them strictly at the end of the day.
- **WHEN:** When a maker-schedule investor or technical founder must accommodate regular meetings with external parties.
- **WHY:** Unclustered meetings fracture multiple half-day maker blocks into unusable fragments; clustering office hours at the end of the day (or partitioning business hours from 11am-dinner and coding from dinner-3am) ensures meetings only compress the day rather than interrupting deep work.
- **PROOF:** Paul Graham in "Maker's Schedule, Manager's Schedule" describing Y Combinator clustering office hours at the end of the day and his 1990s startup split of business stuff from 11am-dinner and coding from dinner-3am. ([source](https://paulgraham.com/makersschedule.html))

### `VC-117` — early_stage_user_acquisition (`PRIMARY`)
- **DON'T:** DO NOT launch a product and wait passively for users to arrive on the assumption that great products take off on their own.
- **WHEN:** When launching an early-stage startup product, even when it solves an urgent, widespread problem.
- **WHY:** Startups do not self-ignite; like pre-electric car engines needing a manual hand-crank, failing to go out and manually recruit initial users leaves even urgent products stalled and tricks founders into falsely concluding the market does not exist.
- **PROOF:** Paul Graham in "Do Things that Don't Scale" noting that even Stripe—solving an urgent problem for other startups—did not wait for users and instead became famous inside YC for aggressive manual user acquisition. ([source](https://paulgraham.com/ds.html))

### `VC-118` — b2b_early_user_onboarding (`PRIMARY`)
- **DON'T:** DO NOT let a prospect who agrees to try your beta leave with a polite promise to 'send you a link' later.
- **WHEN:** When recruiting early beta users face-to-face at demos, meetings, or peer startup environments.
- **WHY:** Diffident follow-up emails let initial interest decay and setup friction kill activation before the prospect ever logs in; taking their laptop and installing them on the spot converts verbal agreement into immediate live usage.
- **PROOF:** Paul Graham in "Do Things that Don't Scale" describing the Collison brothers' "Collison installation" at YC, where they said "Right then, give me your laptop" and set up Stripe on the spot. ([source](https://paulgraham.com/ds.html))

### `VC-119` — startup_growth_metrics_compounding (`PRIMARY`)
- **DON'T:** DO NOT abandon manual, one-by-one user acquisition just because adding 10 users a week looks tiny in absolute terms.
- **WHEN:** When an early-stage startup sits around 100 users and founders are tempted to seek premature mass-scale channels.
- **WHY:** Focusing on small absolute counts instead of weekly compound growth rate hides exponential math: growing 10% weekly from 100 users yields 14,000 users in 1 year and 2 million in 2 years, long after manual recruiting has served as the crank-start.
- **PROOF:** Paul Graham in "Do Things that Don't Scale" showing YC's weekly growth rate math where adding 10 users to 100 (10% weekly growth) compounds to 14,000 users in 1 year and 2 million users in 2 years. ([source](https://paulgraham.com/ds.html))

### `VC-121` — early_customer_segmentation (`PRIMARY`)
- **DON'T:** DO NOT continue broad, untargeted user outreach after launch without identifying your most enthusiastic early-user niche and hunting for peers like them.
- **WHEN:** When a startup is not solving the founders' own personal problem and has completed an initial untargeted launch.
- **WHY:** Pouring effort into generic outreach wastes scarce founder time on lukewarm prospects, whereas spotting which subgroup exhibits genuine enthusiasm unlocks a concentrated high-conversion vein of similar adopters.
- **PROOF:** Paul Graham in "Do Things that Don't Scale" citing Ben Silbermann noticing early Pinterest users were into design and recruiting directly at a design bloggers conference. ([source](https://paulgraham.com/ds.html))

### `VC-122` — marketplace_cold_start_operations (`PRIMARY`)
- **DON'T:** DO NOT rely solely on software features to kickstart a two-sided marketplace without heroic, door-to-door manual supply curation.
- **WHEN:** When launching an early-stage marketplace facing cold-start liquidity and low-quality initial supply.
- **WHY:** Marketplaces are uniquely hard to get rolling; skipping physical door-to-door user recruitment and hands-on listing upgrades leaves supply sparse and unappealing, preventing buyer demand and marketplace momentum from ever forming.
- **PROOF:** Paul Graham in "Do Things that Don't Scale" detailing Airbnb founders Brian Chesky and Joe Gebbia going door-to-door in New York recruiting users and personally taking "professional" photos of hosts' apartments. ([source](https://paulgraham.com/ds.html))

### `VC-123` — early_stage_customer_success (`PRIMARY`)
- **DON'T:** DO NOT withhold lavish, unscalable personal attention from early users out of engineering disdain for salesy handholding or fear it will not scale.
- **WHEN:** When technical founders onboard and support their earliest batch of customers.
- **WHY:** Benchmarking service against big companies wastes a startup's unique small-scale advantage, forfeits intense customer delight and word-of-mouth, and cuts off the tight user feedback loop needed to fix the product, whereas outgrowing manual delight only creates a desirable high-volume problem.
- **PROOF:** Paul Graham in "Do Things that Don't Scale" noting Wufoo sent hand-written thank-you notes to new users and stating he has never once seen a startup lured into a blind alley by trying too hard to make initial users happy. ([source](https://paulgraham.com/ds.html))

### `VC-124` — early_product_iteration_shipping (`PRIMARY`)
- **DON'T:** DO NOT delay putting an early software product in front of users to chase standalone perfection instead of compensating with obsessive personal attentiveness.
- **WHEN:** When shipping initial software in the first couple months of a startup outside domains with severe error penalties.
- **WHY:** Building a better mousetrap is never an atomic one-shot operation and the first version is never quite right; waiting for standalone product perfection delays the real-world feedback loop that actually makes the product good, whereas attentive founders can deliver an insanely great user experience even atop an incomplete, buggy build.
- **PROOF:** Paul Graham in "Do Things that Don't Scale" contrasting Apple's established-company "insanely great" Mac packaging with a larval startup delivering an insanely great user experience atop an incomplete, buggy product. ([source](https://paulgraham.com/ds.html))

### `VC-127` — pre_traction_financing_signaling (`PRIMARY`)
- **DON'T:** DO NOT spend pre-product time mastering intricate startup legal and financing mechanics like convertible notes, employee agreements, or class FF stock.
- **WHEN:** Preparing to start a company or pitching early-stage investors before you have built a product and validated real user demand.
- **WHY:** Over-indexing on legal and cap-table minutiae distracts from making something people want and signals to seasoned investors that the founder is imitating superficial startup mechanics rather than solving a real user problem.
- **PROOF:** Paul Graham ('Before the Startup') states that meeting an undergrad who knows all about convertible notes, employee agreements, and class FF stock sets off alarms for Y Combinator partners rather than impressing them. ([source](https://paulgraham.com/before.html))

### `VC-128` — post_raise_premature_scaling (`PRIMARY`)
- **DON'T:** NEVER raise a round on a plausible-sounding idea and immediately rent a cool office or hire a team before proving users want your product.
- **WHEN:** Operating immediately after closing an early funding round based on a plausible narrative rather than demonstrated product-market traction.
- **WHY:** Leasing office space and expanding headcount mimics outward startup appearances while locking in burn rate, leaving the team stranded and out of runway once they realize they neglected making something users actually want.
- **PROOF:** Paul Graham ('Before the Startup') documents the recurring YC failure pattern called 'playing house,' where founders raise at a good valuation, rent an office, hire staff, and then gradually realize they are completely screwed without user demand. ([source](https://paulgraham.com/before.html))

### `VC-129` — fundraising_success_metric_trap (`PRIMARY`)
- **DON'T:** DO NOT treat closing a fundraising round or achieving a high valuation as the measure of startup success.
- **WHEN:** Setting founder milestones or evaluating company progress during early-stage startup building and seed-stage fundraising.
- **WHY:** Optimizing for fundraising as the scoreboard causes founders to substitute investor persuasion and outward appearances for real user value, leaving the business hollow once capital is raised.
- **PROOF:** Paul Graham ('Before the Startup') explicitly flags treating fundraising as the measure of success as a classic noob mistake driven by college-style game optimization. ([source](https://paulgraham.com/before.html))

### `VC-130` — investor_pitch_vs_growth (`PRIMARY`)
- **DON'T:** DO NOT hunt for rhetorical tricks to convince investors when your startup lacks fast growth; build something users love that grows fast and report those numbers.
- **WHEN:** Preparing pitch decks and investor narratives when usage metrics are stagnant or before achieving strong organic growth.
- **WHY:** Searching for persuasion hacks diverts effort from fixing the underlying product, whereas fast growth and intense user love do the heavy lifting with investors without sophisticated pitch tricks.
- **PROOF:** Paul Graham ('Before the Startup') contrasts founders who know every fundraising trick with a flat usage graph against founders who know nothing about fundraising but have made something users love, noting the latter raise capital far more easily. ([source](https://paulgraham.com/before.html))

### `VC-131` — flat_traction_round_raising (`PRIMARY`)
- **DON'T:** NEVER fake competence or use pitch polish to talk investors into funding one or two rounds while your usage graph remains flat.
- **WHEN:** Raising a first or second institutional funding round where charismatic storytelling can temporarily mask weak usage or flat retention curves.
- **WHY:** Because faking can actually succeed in closing 1–2 rounds, the founder gets locked into burning years of their own time riding an unviable company down to eventual collapse instead of fixing or pivoting early.
- **PROOF:** Paul Graham ('Before the Startup') warns that persuasive founders can fool investors for one or even two funding rounds despite a flat usage graph, but doing so only traps them into wasting years riding a doomed company down. ([source](https://paulgraham.com/before.html))

### `VC-133` — qoe_diligence_sequencing (`PRIMARY`)
- **DON'T:** DO NOT delay launching Quality of Earnings (QofE) financial diligence behind legal drafting or other workstreams after signing an LOI.
- **WHEN:** Immediately after executing a Letter of Intent (LOI) on a small-to-lower-middle-market business acquisition.
- **WHY:** The Quality of Earnings review is the workstream most likely to uncover deal-killing misstatements; running it late means you burn substantial legal and advisory fees and weeks of time before discovering the deal is unviable.
- **PROOF:** Chris Barrett, CPA (Midwest CPA) in "How Can Financial Due Diligence Help YOU as a Business Buyer?" explains kicking off QofE right after LOI so fatal deals die early before racking up other fees. ([source](https://www.youtube.com/watch?v=4M7DHFNu70k))

### `VC-134` — proof_of_cash_reconciliation (`PRIMARY`)
- **DON'T:** DO NOT accept seller-exported QuickBooks files or accounting summaries without running a proof-of-cash reconciliation against bank statements, tax returns, sales invoices, and payroll records.
- **WHEN:** During financial due diligence data gathering on an acquisition target, especially when denied direct read access to the seller's accounting system.
- **WHY:** Seller-provided accounting downloads frequently diverge from actual cash movement due to unrecorded adjustments, misclassifications, or errors, masking missing revenue, unrecorded expenses, or tax discrepancies.
- **PROOF:** Chris Barrett, CPA (Midwest CPA) details reconciling QuickBooks data via proof of cash against bank statements, tax returns, sales invoicing systems, and payroll systems to validate source accuracy. ([source](https://www.youtube.com/watch?v=4M7DHFNu70k))

### `VC-135` — ebitda_addback_verification (`PRIMARY`)
- **DON'T:** NEVER accept seller-proposed EBITDA or SDE add-backs at face value without stress-testing the calculation methodology, substantiating documentation, and lender bank acceptance.
- **WHEN:** Evaluating normalized earnings and valuation multiples on a target company whose broker or seller has presented adjusted EBITDA.
- **WHY:** Unsupported or aggressive add-backs inflate apparent cash flow, causing you to overpay on the multiple and fail underwriting when the acquisition lender's bank rejects those adjustments during financing.
- **PROOF:** Chris Barrett, CPA (Midwest CPA) warns that QofE providers must stress-test seller EBITDA adjustments for methodology, underlying support, and whether the lending bank will actually accept them. ([source](https://www.youtube.com/watch?v=4M7DHFNu70k))

### `VC-136` — debt_like_unearned_revenue (`PRIMARY`)
- **DON'T:** DO NOT exclude debt-like liabilities—especially unearned revenue collected pre-close for undelivered goods or services—from the purchase price deduction.
- **WHEN:** Structuring purchase price adjustments and closing balance sheet definitions in an M&A transaction where customers prepay deposits or retainers.
- **WHY:** The seller pockets the customer cash before closing while you inherit the binding operational obligation and fulfillment cost post-closing, effectively forcing you to pay twice unless compensated dollar-for-dollar.
- **PROOF:** Chris Barrett, CPA (Midwest CPA) highlights unearned revenue as the most frequent hidden debt-like item where the seller took the cash pre-close and the buyer must fulfill the product or service afterward. ([source](https://www.youtube.com/watch?v=4M7DHFNu70k))

### `VC-137` — net_working_capital_peg (`PRIMARY`)
- **DON'T:** NEVER finalize enterprise value or close a business purchase without establishing a QofE-derived normalized Net Working Capital (NWC) peg and a closing true-up mechanism.
- **WHEN:** Negotiating purchase price terms from LOI through definitive purchase agreement drafting on an operating company acquisition.
- **WHY:** Without a normalized NWC benchmark and closing true-up, a seller can drain receivables or defer payables before close, leaving the new owner starved of operating liquidity and forced to inject unexpected cash on day one.
- **PROOF:** Chris Barrett, CPA (Midwest CPA) identifies normalized working capital and its closing true-up mechanism as one of the three core components of purchase price, noting post-LOI QofE often reveals LOI pegs were wrong. ([source](https://www.youtube.com/watch?v=4M7DHFNu70k))

### `VC-138` — purchase_agreement_financial_drafting (`PRIMARY`)
- **DON'T:** DO NOT keep Quality of Earnings findings siloed from legal counsel; translate NWC formulas, debt-like item definitions, and earn-out or forgivable seller-note mechanics directly into the purchase agreement.
- **WHEN:** Transitioning from financial due diligence into drafting and negotiating the definitive Asset or Stock Purchase Agreement.
- **WHY:** Vague or non-specific legal definitions let sellers dispute post-closing working capital true-ups, exclude legitimate debt-like deductions, or game earn-out and seller-note forgiveness calculations.
- **PROOF:** Chris Barrett, CPA (Midwest CPA) advises having the QofE provider work directly with the buyer's M&A attorney to draft exact NWC, true-up, debt-like item, and earn-out/seller-note terms into the purchase agreement. ([source](https://www.youtube.com/watch?v=4M7DHFNu70k))

### `VC-141` — capex_depreciation_addback_trap (`PRIMARY`)
- **DON'T:** NEVER add back depreciation to EBITDA when valuing equipment-heavy businesses that must replace core production machinery on a fixed multi-year cycle (such as every 5 years).
- **WHEN:** Normalizing earnings and reviewing broker/seller add-back schedules for capital-intensive businesses like commercial printing or manufacturing.
- **WHY:** Treating mandatory equipment depreciation as a non-cash add-back artificially inflates sustainable cash flow, masking recurring heavy capital expenditures that will consume real operating cash to keep the business running.
- **PROOF:** Anish (Business with Anesh) cites a commercial t-shirt printing acquisition target that heavily added back equipment depreciation even though machines had to be replaced every 5 years, making depreciation a real ongoing cost. ([source](https://www.youtube.com/watch?v=Qs6noc8dp7I))

### `VC-142` — change_of_control_contract_audit (`PRIMARY`)
- **DON'T:** DO NOT assume top customer contracts, supplier agreements, or commercial property leases survive an ownership transfer; inspect every clause for change-of-control termination or rent-reset triggers.
- **WHEN:** Conducting legal and contract due diligence on an acquisition target reliant on key accounts, exclusive licenses, or capped-rent real estate.
- **WHY:** A change-of-control clause can instantly void a foundational customer contract or reset a rent-controlled lease to market rates at closing, wiping out 30–40% of revenue or exploding fixed occupancy costs overnight.
- **PROOF:** Anish (Business with Anesh) recounts nearly buying an e-commerce supplement brand until contract review revealed that the single customer generating 30–40% of revenue had a contract expiring automatically if the business was sold. ([source](https://www.youtube.com/watch?v=Qs6noc8dp7I))

### `VC-143` — recurring_revenue_quality_audit (`PRIMARY`)
- **DON'T:** DO NOT accept a seller's "recurring revenue" figure without verifying underlying contracts and fulfillment expenses to confirm it is not disguised one-time project work.
- **WHEN:** Evaluating revenue quality and multi-year financial statements (3–5 years of P&Ls and tax returns) on an acquisition target.
- **WHY:** One-time projects mislabeled as recurring revenue create a sharp post-close revenue cliff, while undisclosed fulfillment costs tied to that revenue erode expected gross margins and debt-service coverage.
- **PROOF:** Anish (Business with Anesh) warns buyers to inspect whether claimed recurring revenue is actually one-time project revenue or carries hidden associated costs that sellers and brokers omit from asking-price multiples. ([source](https://www.youtube.com/watch?v=Qs6noc8dp7I))

### `VC-144` — granular_multiyear_financial_tieout (`PRIMARY`)
- **DON'T:** DO NOT review only summary annual totals; audit 3 to 5 years of tax returns, P&Ls, and cash flows down to monthly and daily breakups reconciled against bank statements.
- **WHEN:** Verifying financial integrity and revenue/expense trends on a small or mid-market acquisition whose asking price rests on seller-accountant statements.
- **WHY:** Annual totals conceal deteriorating recent trends, seasonal cash crunches, and personal expenses run through the business, whereas daily-to-monthly rollups compared against bank statements expose mismatches immediately.
- **PROOF:** Anish (Business with Anesh) advises drilling through 3–5 years of returns, P&Ls, and cash flows—sometimes to daily breakups matching monthly and yearly totals and bank statements—because figures frequently fail to line up. ([source](https://www.youtube.com/watch?v=Qs6noc8dp7I))

### `VC-145` — customer_concentration_relationship_risk (`PRIMARY`)
- **DON'T:** NEVER buy at a standard multiple when one or two customers account for most of the revenue or operate on handshake relationships without signed, transferable contracts.
- **WHEN:** Assessing customer and market risk across the top 10 accounts during commercial due diligence.
- **WHY:** If revenue hinges on personal rapport with the outgoing owner and lacks binding contracts, key accounts frequently churn or demand steep discounts after ownership changes, collapsing cash flow in leveraged deals.
- **PROOF:** Anish (Business with Anesh) flags missing signed contracts, two or more customers making up most revenue, and purely relationship-based buying as major deal red flags requiring verification that customers will stay with a new owner. ([source](https://www.youtube.com/watch?v=Qs6noc8dp7I))

### `VC-146` — independent_lien_tax_litigation_search (`PRIMARY`)
- **DON'T:** DO NOT rely on seller disclosures for clean legal title; independently search corporate registries, small claims courts, and tax authorities (IRS/CRA) for liens, tax arrears, and pending lawsuits.
- **WHEN:** Performing legal and corporate due diligence prior to closing a business acquisition or asset purchase.
- **WHY:** Undisclosed tax debts, UCC/corporate liens, or brewing lawsuits can encumber acquired assets or trigger post-closing successor liability that wipes out buyer equity.
- **PROOF:** Anish (Business with Anesh) specifically instructs buyers to verify ownership, search corporate registries and small claims courts for liens or active litigation, and check for unpaid IRS or CRA obligations. ([source](https://www.youtube.com/watch?v=Qs6noc8dp7I))

### `VC-147` — key_person_and_turnover_diligence (`PRIMARY`)
- **DON'T:** DO NOT close an acquisition without interviewing key employees and auditing documented SOPs to verify the business is neither experiencing high turnover nor dependent on staff planning to exit.
- **WHEN:** Evaluating operational continuity and team stability before completing a change-of-control acquisition.
- **WHY:** If institutional knowledge lives in a few pivotal employees rather than written SOPs—and those employees are quitting or unwilling to stay under new ownership—daily operations stall immediately post-close.
- **PROOF:** Anish (Business with Anesh) identifies high employee turnover, constant quitting by key staff, lack of clear SOPs, and failing to interview key employees about post-sale retention as critical operational failures. ([source](https://www.youtube.com/watch?v=Qs6noc8dp7I))

### `VC-148` — software_vendor_lockin_diligence (`PRIMARY`)
- **DON'T:** NEVER skip technology, software-dependency, and cybersecurity diligence on traditional non-tech businesses; audit vendor lock-in, licensing fees, software currency, and vendor shutdown risk.
- **WHEN:** Reviewing operational systems and IT infrastructure for either tech companies or brick-and-mortar service/product businesses.
- **WHY:** Traditional companies often depend heavily on outdated or single-vendor software whose sudden fee hikes, vendor shutdown, or cybersecurity breach can halt order fulfillment or billing post-acquisition.
- **PROOF:** Anish (Business with Anesh) emphasizes that even everyday traditional businesses rely heavily on software and warns buyers to audit software currency, ongoing usage fees, vendor failure contingencies, and cybersecurity exposure. ([source](https://www.youtube.com/watch?v=Qs6noc8dp7I))

### `VC-149` — uk_ma_sell_side_readiness (`PRIMARY`)
- **DON'T:** DO NOT wait until an unsolicited buyer approaches your company to begin financial, legal, and operational deal-readiness preparation.
- **WHEN:** When a founder plans an eventual exit, recapitalization, or succession but has not yet entered active buyer negotiations.
- **WHY:** Unverified EBITDA, messy working-capital records, missing contracts, and tax issues uncovered mid-process create a preparation gap that buyers use to re-trade price or abandon the deal when fixes take longer than the transaction timeline allows.
- **PROOF:** LegalVision M&A webinar ('Demystifying M&A: What Every UK Business Owner Should Know'): practitioners warn that most businesses only start preparing once approached, which leaves a preparation gap that comes too late and directly depresses business valuation during diligence. ([source](https://www.youtube.com/watch?v=_xD3DJdlFPI))

### `VC-151` — cross_border_tax_structuring (`PRIMARY`)
- **DON'T:** DO NOT sell or reorganize a multi-entity or international corporate group without pre-transaction tax and legal structuring review.
- **WHEN:** When a target company sits inside a multi-entity corporate group or has cross-border subsidiaries ahead of an exit.
- **WHY:** Untangling intercompany structures or overseas entities on the fly triggers avoidable capital gains, stamp, or cross-border tax liabilities at completion and creates legal defects that stall buyer closing conditions.
- **PROOF:** LegalVision M&A webinar: practitioners highlight that businesses embedded in larger groups or holding overseas entities risk getting hit with a huge unexpected tax bill at transaction close if structural and tax advice is skipped beforehand. ([source](https://www.youtube.com/watch?v=_xD3DJdlFPI))

### `VC-154` — ma_ip_and_client_concentration (`PRIMARY`)
- **DON'T:** DO NOT assume brand assets, intellectual property, or single-client revenue will survive buyer diligence if IP registration and key-person dependencies are undocumented.
- **WHEN:** When preparing a founder-led or brand/IP-heavy business where one client or key employee drives disproportionate value.
- **WHY:** If the company cannot legally prove IP ownership or demonstrate continuity if a single client or key person departs post-close, buyers slash valuation multiples, demand heavy earn-outs, or walk away during operational diligence.
- **PROOF:** LegalVision M&A webinar: practitioners flag undocumented/unregistered brand and IP ownership, unmitigated key-person risk, and dependence on a single key client as severe due-diligence red flags. ([source](https://www.youtube.com/watch?v=_xD3DJdlFPI))

### `VC-160` — acquisition_valuation_anchoring (`PRIMARY`)
- **DON'T:** DO NOT treat the seller's asking price as proof of business value when anchoring your acquisition offer.
- **WHEN:** When evaluating a brokered or off-market business for sale before submitting an initial price indication.
- **WHY:** Asking prices routinely embed seller optimism, unverified add-backs, and unpriced concentration or capex risks; anchoring to the asking price leads to overpaying relative to actual financeable earnings and risk-adjusted market evidence.
- **PROOF:** Quiet Acquirer ('How to Buy a Business Without Paying for It All Upfront'): lists treating asking price as proof of value as one of the four critical buyer mistakes, instructing buyers to start from 3 years of reconciled accounts, management accounts, debt schedules, and customer concentration instead. ([source](https://www.youtube.com/watch?v=crwuCkSpL-I))

### `VC-161` — staged_ma_due_diligence (`PRIMARY`)
- **DON'T:** DO NOT commission full post-Heads-of-Terms professional due diligence before collecting and screening high-level financial data pre-Heads-of-Terms.
- **WHEN:** When progressing an acquisition target from initial outreach toward a Letter of Intent / Heads of Terms.
- **WHY:** Engaging third-party financial and legal DD teams before verifying baseline financials burns tens of thousands in sunk advisory fees, creates deal fatigue, and damages seller relationships when fundamental deal-breakers emerge late.
- **PROOF:** Paul Seabridge ('Due Diligence Doesn't Kill Deals — Bad Deals Do'): describes using staged due diligence prior to any financial offer or Heads of Terms so the buyer does not spend £50k on advisors to discover a £5M deal does not work. ([source](https://www.youtube.com/watch?v=zuR5e4oE1I4))

### `VC-162` — quality_of_earnings_red_flags (`PRIMARY`)
- **DON'T:** DO NOT dismiss pre-NDA owner remarks like 'my accountant handles all the numbers' or ignore rising EBITDA paired with falling cash and aggressive revenue recognition.
- **WHEN:** During initial seller discovery calls and early Quality of Earnings / working-capital review.
- **WHY:** Owner detachment signals fragile financial controls, while diverging EBITDA and cash flow exposes aggressive revenue recognition, uncollectible receivables, or hidden working-capital drains that make reported profits non-existent in cash.
- **PROOF:** Paul Seabridge ('Due Diligence Doesn't Kill Deals — Bad Deals Do'): explains that due diligence starts on first calls before NDAs/data rooms, flagging owners who do not know their numbers as weak-process risks and rising EBITDA with falling cash as a core Quality of Earnings red flag. ([source](https://www.youtube.com/watch?v=zuR5e4oE1I4))

### `VC-163` — ma_risk_allocation_structuring (`PRIMARY`)
- **DON'T:** DO NOT pay a flat fixed cash price when diligence uncovers high customer concentration, specific legal liabilities, or working-capital volatility instead of structuring earn-outs, specific SPA indemnities, or completion-accounts adjustments.
- **WHEN:** When translating financial and legal due diligence findings into the Share Purchase Agreement (SPA) and purchase price mechanism.
- **WHY:** Failing to tie discovered risks to specific contractual protections leaves the buyer absorbing 100% of post-close customer attrition, pre-close legal claims, or seasonal working-capital shortfalls out of pocket after losing all negotiation leverage.
- **PROOF:** Paul Seabridge ('Due Diligence Doesn't Kill Deals — Bad Deals Do'): details mapping DD findings directly into deal structure—tying high customer concentration to earn-outs, identified legal risks to specific SPA indemnities, and working-capital volatility to completion accounts. ([source](https://www.youtube.com/watch?v=zuR5e4oE1I4))

### `VC-165` — operational_owner_dependency_diligence (`PRIMARY`)
- **DON'T:** DO NOT close an acquisition without operationally testing what breaks if the owner is removed tomorrow and what breaks if business volume doubles.
- **WHEN:** During commercial and operational due diligence on a founder-operated business before committing to final purchase terms.
- **WHY:** Undocumented tribal knowledge, undocumented processes, subcontractor bottlenecks, and hidden capacity ceilings cause operations to stall immediately when the owner steps back or fail catastrophically when post-acquisition growth initiatives increase volume.
- **PROOF:** Paul Seabridge ('Due Diligence Doesn't Kill Deals — Bad Deals Do'): states his operational DD bar is testing key-person risk, procedures, subcontractors, and capacity constraints against 'if I remove the owner tomorrow, what actually happens?' and 'what breaks if volume doubles?'. ([source](https://www.youtube.com/watch?v=zuR5e4oE1I4))

### `VC-034` — Bridge Financing (`ENCYC`)
- **DON'T:** DO NOT enter a fast-close, light-documentation bridge loan carrying cross-collateralization and a lower loan-to-value (LTV) ratio unless the follow-on 'take-out' financing is highly certain.
- **WHEN:** Interim borrowing prior to permanent capitalization where the lender imposes cross-collateralization and reduced LTV thresholds.
- **WHY:** Repayment depends directly on proceeds from the next financing round taking out the bridge; if the follow-on financing delays or fails, cross-collateralization exposes additional borrower assets under tight LTV coverage.
- **PROOF:** Bridge loans are structured to be paid back ('taken out') by subsequent permanent financing, while lenders demand lower LTV ratios and cross-collateralization in exchange for rapid, low-documentation execution. ([source](https://en.wikipedia.org/wiki/Bridge_loan))

### `VC-045` — M&A Deal Structuring (`ENCYC`)
- **DON'T:** DO NOT accept a buyer-managed M&A earnout without strict post-closing operational covenants protecting target attainment.
- **WHEN:** Valuation disagreements bridged by a 3–5 year earnout deferring 10%–50% of purchase price while the buyer assumes operational management post-closing.
- **WHY:** Once the buyer controls operations, buyer mismanagement or poor execution can cause the business to miss earnout thresholds, permanently forfeiting the seller's deferred 10%–50% consideration.
- **PROOF:** M&A earnouts (typically deferring 10%–50% of purchase price over 3–5 years) expose sellers to buyer mismanagement causing the acquired company to miss predefined performance targets when the buyer runs the business. ([source](https://en.wikipedia.org/wiki/Earnout))

### `VC-046` — M&A Deal Structuring (`ENCYC`)
- **DON'T:** DO NOT grant a seller-managed M&A earnout without strict accounting controls over expense recognition and revenue reporting.
- **WHEN:** Acquisitions (especially by PE sponsors lacking operational expertise) where sellers continue managing the business during a 3–5 year earnout period.
- **WHY:** Because deferred payouts hinge on predefined financial performance metrics, seller-managers face a direct moral hazard to understate or defer expenses and inflate revenue, distorting earnout payouts against the buyer.
- **PROOF:** M&A and private equity earnout structures (10%–50% deferred over 3–5 years) create incentives for sellers managing post-closing operations to minimize/understate expenses or overstate revenue to manipulate earnout calculations. ([source](https://en.wikipedia.org/wiki/Earnout))

### `VC-047` — M&A Financial Diligence (`ENCYC`)
- **DON'T:** DO NOT close multi-billion-dollar enterprise software acquisitions on seller-reported financials without forensic verification against accounting improprieties and management misrepresentations.
- **WHEN:** Large enterprise software acquisitions ($11.7B deal scale) where deal pricing relies on management-represented historical revenues and accounting records.
- **WHY:** Undisclosed accounting improprieties or misrepresentations inflate the acquisition valuation above true underlying economic performance, forcing massive post-close asset write-downs ($8.8B, or ~75% of purchase price, within 12 months).
- **PROOF:** Hewlett-Packard acquired Autonomy Corporation for $11.7 billion (£7.4 billion) in October 2011 and wrote off $8.8 billion within one year, citing serious accounting improprieties and outright misrepresentations by prior management. ([source](https://en.wikipedia.org/wiki/Autonomy_Corporation))

### `VC-048` — M&A Strategy (`ENCYC`)
- **DON'T:** DO NOT execute stock-financed megamergers at peak popularity valuations when the acquirer's core cash-flow engine depends on an access technology facing secular substitution.
- **WHEN:** Stock-funded acquisition of a major media/conglomerate target executed at peak incumbent scale (>20 million users) during an active platform transition (dial-up to broadband).
- **WHY:** Technological substitution of the core distribution channel (broadband replacing dial-up) rapidly shrinks the acquirer's subscriber base and operating relevance after closing, destroying the equity currency used to justify the merger.
- **PROOF:** AOL (over 20 million dial-up consumers in 2000) purchased Time Warner for stock in 2001 in the largest merger in US history, then shrank rapidly as dial-up declined and broadband rose, leading to a 2009 spin-off. ([source](https://en.wikipedia.org/wiki/AOL))

## Tier B — Behavioral, Cognitive & Social Mechanics (20)

### `VC-053` — board_governance (`PRIMARY`)
- **DON'T:** DO NOT design corporate governance so the CEO faces zero board-level accountability or termination threat.
- **WHEN:** Structuring board firing authority over a founder-CEO in a scaling company.
- **WHY:** Without the board's power to fire the CEO, subordinates avoid the CEO's displeasure by telling them only what they want to hear, destroying executive perspective and blocking necessary leadership changes during crises.
- **PROOF:** CEO echo-chamber failure mechanism analyzed by `snowwrestler` in HN "Boards are dangerous to founder/CEOs". ([source](https://news.ycombinator.com/item?id=29320078))

### `VC-054` — cofounder_governance (`PRIMARY`)
- **DON'T:** DO NOT confront or try to remove a co-founder with vague accusations ("he isn't doing anything") or without first briefing a trusted board member.
- **WHEN:** Initiating a co-founder exit or firing in a board-backed startup where the co-founder may retaliate.
- **WHY:** Broad, unspecific attacks turn the conflict personal and provoke active business sabotage; instead, alerting a trusted board member to derailment risk and presenting an irreducible list contrasting evident strengths against specific unmet duties forces an objective separation.
- **PROOF:** Co-founder separation protocol by `georgespencer` in HN "Ask HN: How to fire your co-founder?". ([source](https://news.ycombinator.com/item?id=6967516))

### `VC-055` — cofounder_governance (`PRIMARY`)
- **DON'T:** DO NOT evaluate a finance/operations co-founder's contribution solely by visible daily product-engineering or sales-and-marketing output.
- **WHEN:** Assessing co-founder workload parity between a product/S&M founder and a founder managing finances.
- **WHY:** Financial administration carries high personal stress without producing daily product commits or sales pipeline artifacts, causing product-centric founders to falsely equate non-visible finance work with zero contribution.
- **PROOF:** Product-vs-finance co-founder blindspot identified by `bushido` and `thiloberlin` in HN "Ask HN: How to fire your co-founder?". ([source](https://news.ycombinator.com/item?id=6967516))

### `VC-056` — fundraising_strategy (`PRIMARY`)
- **DON'T:** DO NOT raise early-stage angel or VC money expecting investors to act in your personal interest or without budgeting for financial-governance complexity.
- **WHEN:** Deciding whether to bootstrap or raise an early angel round when hiring a dedicated CFO is uneconomic.
- **WHY:** External capital is structurally deployed to make investors money rather than serve the founder; raising buys time while converting you into an agent working for outside stakeholders and introduces cap-table/ownership overhead you cannot afford a CFO to manage.
- **PROOF:** Early-stage funding incentive and CFO-overhead breakdown by `naltroc` in HN "Show HN: Startup funding simulator". ([source](https://news.ycombinator.com/item?id=39120647))

### `VC-085` — ma_advisory_incentives (`PRIMARY`)
- **DON'T:** NEVER rely on M&A investment bankers or strategy consultants to validate whether an acquisition makes strategic or economic sense.
- **WHEN:** Evaluating a potential M&A transaction when external dealmakers or strategy consultants pitch "acquire your way to growth."
- **WHY:** Bankers earn fees on transaction volume and consultants profit from encouraging acquisitions regardless of post-close performance, creating an incentive ecosystem biased toward deal-making over capital discipline that leads acquirers to destroy shareholder value.
- **PROOF:** Aswath Damodaran in "Session 25: Acquisition Valuation" warns CFOs of serial acquirers ("Acquirers Anonymous") that investment bankers seeking transaction fees and consultants pitching "acquire your way to grow" form an ecosystem that feeds M&A activity regardless of value creation. ([source](https://www.youtube.com/watch?v=ovCrsa7SFK8))

### `VC-090` — ma_market_signaling (`PRIMARY`)
- **DON'T:** NEVER dismiss an announcement-day drop in the acquirer's stock price by claiming public shareholders "do not see the synergies" inside internal projections.
- **WHEN:** An acquiring company's share price declines at deal announcement and management defends the purchase price using internal synergy and control forecasts.
- **WHY:** Multi-year follow-up studies waiting five years after close validate the market's initial skepticism rather than management's projections: most deals fail to deliver enough synergy or control value to earn their cost of capital or outperform peers.
- **PROOF:** Aswath Damodaran in "Session 25: Acquisition Valuation" recounts acquiring-company CFOs dismissing announcement drops by saying "they don't see what we do" regarding projected synergy and control value, then cites 5-year McKinsey studies proving the promised gains rarely materialize. ([source](https://www.youtube.com/watch?v=ovCrsa7SFK8))

### `VC-104` — vc_negotiation_leverage (`PRIMARY`)
- **DON'T:** DO NOT negotiate a venture term sheet assuming VCs need to invest in your startup as urgently as you need their capital.
- **WHEN:** When setting negotiation posture and deciding how aggressively to push back on investor terms while actively seeking venture funding.
- **WHY:** Although both sides expect upside, a startup actively raising VC funding needs the cash to operate or scale, whereas a VC firm can always pass and deploy capital elsewhere. Misreading that asymmetry causes founders to overplay weak leverage and stall or lose deals.
- **PROOF:** HN Veteran Domenic_S in 'A founder-friendly term sheet' (HN id=5820785), rebutting the 'investing in my company is a privilege' framing with the asymmetry that founders seeking VC money need the cash while VCs do not need to invest. ([source](https://news.ycombinator.com/item?id=5820785))

### `VC-111` — founder_investor_calendar_boundaries (`PRIMARY`)
- **DON'T:** DO NOT accept speculative 'grab coffee' networking meetings into open calendar slots when running on a maker's schedule.
- **WHEN:** When investors, peers, or business contacts on a 1-hour manager's schedule propose exploratory intro meetings to a building founder.
- **WHY:** While speculative meetings are effectively free on a manager's 1-hour appointment calendar, each one destroys at least half a day of deep output for a maker and creates a lose-lose bind between blowing a workday or offending the referrer.
- **PROOF:** Paul Graham in "Maker's Schedule, Manager's Schedule" on Silicon Valley "grab coffee" intros creating a bind for Y Combinator partners who run on the maker's schedule unlike other VCs. ([source](https://paulgraham.com/makersschedule.html))

### `VC-113` — engineering_org_schedule_alignment (`PRIMARY`)
- **DON'T:** NEVER force makers working under you to resonate at a manager's 1-hour meeting cadence just because you hold organizational power.
- **WHEN:** When executives, VCs, or managers on 1-hour appointment books coordinate with engineers, writers, or technical founders.
- **WHY:** Ambitious builds sit close to the limits of a maker's capacity, so imposing manager-frequency interruptions causes a small drop in morale and fragmented focus that is enough to kill off ambitious projects entirely.
- **PROOF:** Paul Graham in "Maker's Schedule, Manager's Schedule" warning that powerful people on manager schedules can force everyone to resonate at their frequency unless the smarter ones restrain themselves. ([source](https://paulgraham.com/makersschedule.html))

### `VC-114` — startup_idea_selection_schleps (`PRIMARY`)
- **DON'T:** DO NOT try to build a software startup by only writing clever server code while avoiding user conversations, external negotiations, and operational schleps.
- **WHEN:** When technical founders evaluate startup ideas or try to operate an early-stage software company.
- **WHY:** Schleps are not incidental chores to avoid—business consists of them, and shirking user outreach, third-party negotiations, and messy broken code leads founders to avoid high-value problems like payments in favor of low-demand toy ideas like recipe sites.
- **PROOF:** Paul Graham in "Schlep Blindness" recounting his 1995 startup realization and how YC teaches hackers that schleps like negotiating deals, handling fraud, and fixing broken code are what business consists of. ([source](https://paulgraham.com/schlep.html))

### `VC-115` — startup_ideation_cognitive_bias (`PRIMARY`)
- **DON'T:** DO NOT choose a startup idea by asking 'what problem should I solve?' when major operational, regulatory, or fraud schleps are involved.
- **WHEN:** When technical or experienced founders brainstorm startup opportunities in complex, regulated, or trust-heavy markets.
- **WHY:** Your unconscious mind shrinks from intimidating complications like bank deals, fraud, security breaches, and compliance before you consciously compare options, causing schlep blindness unless you reframe to 'what problem do I wish someone else would solve for me?'.
- **PROOF:** Paul Graham in "Schlep Blindness" contrasting thousands of hackers who avoided fixing online payments (Stripe's market) for over a decade and instead applied to YC with recipe sites or local event aggregators. ([source](https://paulgraham.com/schlep.html))

### `VC-116` — founder_problem_sizing (`PRIMARY`)
- **DON'T:** NEVER disqualify an ambitious, schlep-heavy startup idea based on your day-zero inability to handle its non-technical complications.
- **WHEN:** When older or more experienced founders assess whether they can execute on intimidating operational or regulatory infrastructure problems.
- **WHY:** Founders grow alongside the problems they take on, yet experienced founders reliably underestimate their own future growth rate; letting current limitations rule out hard schleps surrenders undervalued, low-competition markets to younger founders whose twin blind spots cancel out.
- **PROOF:** Paul Graham in "Schlep Blindness" explaining why young founders dominate big startups: older founders underestimate their own ability to grow with problems, whereas younger founders underestimate both difficulty and growth. ([source](https://paulgraham.com/schlep.html))

### `VC-120` — early_stage_market_sizing (`PRIMARY`)
- **DON'T:** NEVER judge your own larval startup by the scale of established incumbents or dismiss a tiny initial beachhead market as inconsequential.
- **WHEN:** When an early-stage startup serves a small niche (like a few thousand hobbyists) or relies on unscalable manual hustle.
- **WHY:** Evaluating a newborn startup by mature-company standards causes founders to dismiss their own company's potential prematurely (as Bill Gates almost did returning to Harvard after founding Microsoft), abandoning the optimal stepping stone to a huge market.
- **PROOF:** Paul Graham in "Do Things that Don't Scale" citing Bill Gates returning to Harvard after starting Microsoft and writing Basic interpreters for a few thousand hobbyists in Albuquerque. ([source](https://paulgraham.com/ds.html))

### `VC-125` — founder_advisor_calibration (`PRIMARY`)
- **DON'T:** DO NOT disregard counterintuitive startup warnings from experienced advisors or investors like Y Combinator partners simply because their advice contradicts your instincts.
- **WHEN:** Making early operational or strategic startup decisions where guidance from veteran practitioners conflicts with a first-time founder's gut intuition.
- **WHY:** Startups operate counterintuitively—like leaning forward instead of back on skis—so following untrained instincts causes founders to ignore proven warnings and suffer predictable operational blowups within a year.
- **PROOF:** Paul Graham ('Before the Startup') reports that batch after batch, Y Combinator partners warn founders about impending mistakes, founders ignore the warnings because they feel wrong, and return a year later saying 'I wish we'd listened.' ([source](https://paulgraham.com/before.html))

### `VC-126` — cofounder_investor_acquirer_vetting (`PRIMARY`)
- **DON'T:** DO NOT suppress personal misgivings to partner with a cofounder, employee, investor, or acquirer who seems slippery, bogus, or a jerk just because they appear impressive.
- **WHEN:** Evaluating or committing to a prospective cofounder, early hire, investor, or M&A acquirer whose credentials or status look strong despite personal doubts.
- **WHY:** External impressiveness masks character flaws that inevitably trigger relationship blowups or toxic deal dynamics under pressure, leaving founders stuck with people they knew were off from the start.
- **PROOF:** Paul Graham ('Before the Startup') notes that young founders frequently ignore red flags about impressive-looking people and later admit after a blowup, 'I knew there was something off about him, but I ignored it because he seemed so impressive.' ([source](https://paulgraham.com/before.html))

### `VC-132` — founder_long_horizon_commitment (`PRIMARY`)
- **DON'T:** DO NOT start a company assuming that achieving major scale will lower CEO stress, reduce your workload, or let you take multi-week breaks without crises piling up.
- **WHEN:** Weighing the personal opportunity cost of founding a startup or planning executive capacity beyond initial product-market fit.
- **WHY:** Success locks the founder into an all-consuming multi-year or decade-long commitment where problems only change scale—from broken apartment air conditioners to London office construction delays—while escalating CEO-only crises never stop arriving.
- **PROOF:** Paul Graham ('Before the Startup') cites founders of Y Combinator's biggest successes and Google CEO Larry Page—where even a one-week vacation accumulates a week-long backlog of CEO-only crises—concluding that the total volume of worry never decreases and often increases. ([source](https://paulgraham.com/before.html))

### `VC-139` — post_loi_retrade_negotiation (`PRIMARY`)
- **DON'T:** DO NOT attempt to retrade an agreed LOI purchase price on informal buyer objections; anchor every price or NWC reduction in a documented third-party QofE report.
- **WHEN:** Renegotiating purchase price or deal terms after post-LOI diligence uncovers lower EBITDA, higher risk flags, or larger working capital needs.
- **WHY:** Sellers view unsupported price cuts as bad-faith bargaining and walk away, whereas objective third-party findings on EBITDA shortfalls or NWC variances shift negotiating leverage and substantially raise retrade success.
- **PROOF:** Chris Barrett, CPA (Midwest CPA) notes that retrading a deal after uncovering lower EBITDA or different NWC requirements is far more likely to succeed when backed by a detailed third-party QofE analysis. ([source](https://www.youtube.com/watch?v=4M7DHFNu70k))

### `VC-140` — emotional_diligence_omission (`PRIMARY`)
- **DON'T:** DO NOT skip or skimp on paid third-party due diligence (CPA, external audit, and M&A counsel) because you trust a likable seller or fear spooking the deal.
- **WHEN:** Evaluating an attractive small-to-midsize acquisition where rapport with the founder makes the numbers seem clean at first glance.
- **WHY:** Sellers rarely disclose every operational or financial flaw voluntarily, and avoiding verification to preserve deal excitement exposes buyers to six- or seven-figure unrecoverable losses after closing.
- **PROOF:** Anish (Business with Anesh) in "This M&A Due Diligence Cost Me Millions" warns that buyers who refuse to pay for diligence out of trust or fear of killing the deal are emotional buyers who suffer massive post-close losses. ([source](https://www.youtube.com/watch?v=Qs6noc8dp7I))

### `VC-158` — acquisition_offer_credibility (`PRIMARY`)
- **DON'T:** DO NOT present uncommitted investor capital or unapproved bank financing as committed in an offer, and DO NOT hide the need for seller financing until late in negotiations.
- **WHEN:** When drafting a commercial offer or Letter of Intent (LOI) that depends on third-party lenders, equity partners, or a seller note.
- **WHY:** Many sellers will not finance an exit; hiding funding contingencies or seller-note requirements until diligence wastes weeks of exclusivity, shatters seller trust once lender conditions surface, and causes the seller to pull the deal.
- **PROOF:** Quiet Acquirer ('How to Buy a Business Without Paying for It All Upfront'): advises buyers to disclose financing conditions and raise seller financing early with the owner or broker, noting that dramatic offers built on unconfirmed money destroy credibility and fail when sellers refuse to finance. ([source](https://www.youtube.com/watch?v=crwuCkSpL-I))

### `VC-164` — deal_heat_walk_away_discipline (`PRIMARY`)
- **DON'T:** DO NOT let 'deal heat' force you to push through a flawed acquisition instead of walking away when diligence reveals unmitigated risks.
- **WHEN:** When an acquirer—especially on their first few transactions—has invested time and sunk costs into a deal that fails core diligence tests.
- **WHY:** Sunk-cost momentum and ego push buyers to waive red flags and overpay for structurally broken businesses, destroying capital, tying up operating bandwidth in crisis firefighting, and damaging lender/investor reputation.
- **PROOF:** Paul Seabridge ('Due Diligence Doesn't Kill Deals — Bad Deals Do'): warns first-time acquirers specifically against 'deal heat'—wanting to get a deal done at any cost—quoting his mentor that some of the best deals you do are the ones you walk away from. ([source](https://www.youtube.com/watch?v=zuR5e4oE1I4))
