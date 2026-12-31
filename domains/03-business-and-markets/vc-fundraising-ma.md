# Venture Capital, Boards & M&A (`84` constraints)

> SAFE dilution, liquidation preferences, bad megamergers, earnouts & deadlocks  
> Pillar: [Business, Finance, Sales & Law](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (59)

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

## Tier A — Empirical Failure Modes & Postmortems (21)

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

## Tier B — Behavioral, Cognitive & Social Mechanics (4)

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
