# Social Engineering & Corporate Fraud (`87` walls · `11` code-provable [12.6%] · `76` informal-only · `24` Diamond S3)

> BEC/CEO fraud, Wirecard/Madoff, SIM swaps, homograph attacks & wash trading  
> Pillar: [Computing, Math & Security](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (52)

### `FRAUD-171` — auction_antitrust_cartels (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT model buyer's-premium increases in ascending-bid English auctions as direct unshifted overcharges borne by winning buyers when estimating antitrust damages.
- **WHEN:** When designing antitrust class-action damage allocations or economic incidence models for ascending English auctions charging both buyer premiums and seller commissions.
- **WHY:** In standard private-value English auctions, rational bidders shade maximum bids downward by the full buyer's premium (bidding v/1.1 for a 10% premium), shifting nearly the entire fee incidence onto sellers' hammer prices—meaning settlements paying buyers 5% overcharges misallocate seller losses.
- **PROOF:** Ashenfelter & Graddy (NBER w10795, 2004): in In Re Auction Houses Antitrust Litigation ($512M total settlement; $256M each), buyers were allocated 5% overcharges vs. 1% for sellers despite empirical wine-auction data showing a 10% buyer's premium lowered hammer prices by ~10%, shifting incidence to sellers. ([source](https://www.nber.org/system/files/working_papers/w10795/w10795.pdf))

### `FRAUD-111` — identity_theft_charging_unit (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER split repeated fraudulent uses of a single stolen payment card obtained in one course of conduct into multiple RCW 9.35.020(1) identity theft counts.
- **WHEN:** When charging a defendant under Washington RCW 9.35.020(1) who unlawfully obtained one victim's credit card and made four separate purchases with it at a retail store.
- **WHY:** The statutory unit of prosecution under RCW 9.35.020(1) is a single course of proscribed conduct—obtaining, possessing, using, or transferring the victim's financial information with criminal intent—not each discrete transaction; multiplying identity theft counts per card use violates constitutional double jeopardy and forces appellate reversal.
- **PROOF:** State v. Leyda (Wash. Sup. Ct., Alexander, C.J., reversing 3 of 4 second-degree identity theft counts under RCW 9.35.020 while affirming third-degree theft counts) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-112` — aggravated_identity_theft_specificity (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER prosecute 18 U.S.C. § 1028A(a)(1) aggravated identity theft solely on a fake ID and counterfeit checks bearing a common name shared by real people.
- **WHEN:** When charging check-and-refund fraud where the defendant fabricated a driver's license and counterfeit checks under a real-sounding common name without accurate SSN, DOB, or address data.
- **WHY:** Section 1028A(a)(1) requires using a means of identification of a specific real person; merely using a common name like "Marcus Jackson" that happens to belong to real individuals without coupling it to sufficient correct distinguishing information fails the statutory element and causes reversal on appeal.
- **PROOF:** United States v. Mitchell, 518 F.3d 230 (4th Cir. 2008) (reversing § 1028A(a)(1) conviction where defendant used false ID and counterfeit checks in the name "Marcus Jackson") ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-116` — deceased_identity_theft_liability (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume that impersonating a deceased individual shields a fraudster from federal aggravated identity theft liability under 18 U.S.C. § 1028A.
- **WHEN:** When assessing federal criminal liability under 18 U.S.C. § 1028A for bank fraud executed using a deceased person's SSN and state identification card.
- **WHY:** Opening fraudulent checking accounts and passing counterfeit checks in the name of a deceased person still constitutes both bank fraud and aggravated identity theft under § 1028A, as confirmed by the Seventh Circuit's affirmance of both the § 1028A conviction and sentence.
- **PROOF:** United States v. LaFaive, 618 F.3d 613 (7th Cir. 2010) (affirming § 1028A conviction and sentence where defendant assumed identity of sister Phyllis Click, who died in 1990) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-117` — identity_theft_mens_rea (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat 18 U.S.C. § 1028A(a)(1) aggravated identity theft as strict-liability when a defendant uses counterfeit ID numbers without proof they knew a real person owned them.
- **WHEN:** When prosecuting § 1028A(a)(1) cases where a defendant submitted counterfeit Social Security or alien registration cards combining their own name with another person's ID number.
- **WHY:** As a matter of ordinary English grammar, the statutory mens rea "knowingly" modifies "of another person," so proving only that the fabricated ID numbers happened to belong to real individuals without proving the defendant actually knew they belonged to another person defeats the mandatory 2-year consecutive sentence.
- **PROOF:** Flores-Figueroa v. United States, No. 08-108 (U.S. Supreme Court, May 4, 2009) (reversing Eighth Circuit where defendant used own name with others' SSN/alien registration numbers) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-120` — identity_theft_double_jeopardy (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER expect convictions under both 18 U.S.C. § 1028(a)(7) and 18 U.S.C. § 1028A to both survive to judgment for the same identity-theft conduct.
- **WHEN:** Charging or modeling federal criminal liability across identity theft (§ 1028(a)(7)), access device fraud (§ 1029(a)(3)), and aggravated identity theft (§ 1028A).
- **WHY:** Even after a jury convicts on all three counts, entering judgment on both general identity theft (§ 1028(a)(7)) and aggravated identity theft (§ 1028A) triggers double-jeopardy dismissal of the § 1028(a)(7) count, leaving judgment only on access device fraud (§ 1029(a)(3)) and § 1028A.
- **PROOF:** United States v. Jai Devon Lee, No. 16-11007 (11th Cir. July 18, 2018) (post-conviction dismissal of 18 U.S.C. § 1028(a)(7) count on double-jeopardy grounds while entering judgment on § 1029(a)(3) and § 1028A for 101 months imprisonment). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-122` — wire_fraud_victim_negligence (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on victim or counterparty negligence in verifying false representations as a defense to federal wire fraud or mortgage fraud.
- **WHEN:** Defending or assessing criminal liability for wire fraud or mortgage fraud where the defrauded lender failed to perform basic due diligence.
- **WHY:** Under Ninth Circuit precedent, victim negligence is legally not a defense to wire fraud, rendering evidence of an individual lender's negligent verification or underwriting inadmissible at trial to excuse fraudulent misrepresentations.
- **PROOF:** United States v. Nicholas Lindsey, No. 14-10004 (9th Cir. Feb. 27, 2017) (holding negligence is not a defense to wire fraud and evidence of lender negligence is inadmissible as a defense to mortgage fraud). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-123` — wire_fraud_intentional_disregard (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume a counterparty's intentional disregard of contradictory information negates criminal liability for wire fraud or mortgage fraud.
- **WHEN:** Evaluating or litigating wire fraud charges where the target institution deliberately ignored red-flag information during transaction approval.
- **WHY:** Even when a defrauded lender goes beyond negligence and intentionally disregards relevant information, that intentional disregard is not a defense to wire fraud, and courts exclude evidence of individual lender intentional disregard as inadmissible.
- **PROOF:** United States v. Nicholas Lindsey, No. 14-10004 (9th Cir. Feb. 27, 2017) (holding intentional disregard of relevant information is not a defense to wire fraud and evidence of intentional disregard by lenders is inadmissible). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-124` — wire_fraud_materiality_evidence (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER use an individual victim's or specific lender's actual verification behavior to try to disprove the materiality of a fraudulent statement.
- **WHEN:** Contesting the materiality element in a federal wire fraud or mortgage fraud prosecution based on how the specific recipient handled the misrepresentation.
- **WHY:** Because wire fraud materiality is judged objectively rather than by a particular victim's actual reliance or laxity, evidence of individual lender behavior is legally inadmissible to disprove that a false representation was material.
- **PROOF:** United States v. Nicholas Lindsey, No. 14-10004 (9th Cir. Feb. 27, 2017) (holding evidence of individual lender behavior is not admissible to disprove materiality). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-125` — wire_fraud_industry_standards (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT equate inadmissible individual-victim behavior with general industry standards when evaluating or excluding materiality evidence in wire fraud.
- **WHEN:** Assessing or litigating materiality in wire fraud or mortgage fraud where industry-wide underwriting or verification norms bear on objective influence.
- **WHY:** While individual lender behavior is inadmissible to disprove materiality, general lending standards across the industry are admissible to disprove materiality, so conflating the two improperly bars valid objective materiality evidence or admits barred victim-specific conduct.
- **PROOF:** United States v. Nicholas Lindsey, No. 14-10004 (9th Cir. Feb. 27, 2017) (distinguishing inadmissible individual lender behavior from admissible evidence of general lending standards in the mortgage industry on materiality). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-126` — ponzi_clawback_liability (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume that good-faith lack of knowledge of a Ponzi scheme shields excess payouts from regulatory or receiver clawback.
- **WHEN:** Receiving distributions from an investment advisor or broker-dealer scheme that exceed the original cash principal invested.
- **WHY:** State securities regulators and court-appointed receivers can maintain actions against even innocent Ponzi victims under uniform securities statutes to disgorge unreasonable profits above principal, leaving recipients liable to repay withdrawn gains subject only to equitable setoffs.
- **PROOF:** Oklahoma Department of Securities ex rel. Faught v. Blair (Okla. Sup. Ct.) — holding the Oklahoma Department of Securities and court-appointed receivers may sue innocent victims of Marsha Schubert's $200M+ Ponzi scheme to recover unreasonable profits above principal ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-128` — charitable_gift_clawback (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume charitable donations or gifts from a donor are immune from receivership recovery if funded by Ponzi proceeds.
- **WHEN:** A school, nonprofit, or third-party donee accepts monetary gifts from an individual or limited partnership later placed into SEC/CFTC receivership.
- **WHY:** Because Ponzi operators fund distributions and personal gifts using later investors' capital rather than genuine investment earnings, equity receivers can pursue clawback actions against donees for gift transfers and survive motions to dismiss.
- **PROOF:** Hecht v. Malvern Preparatory School, 716 F. Supp. 2d 395 (E.D. Pa. 2010) — denying Malvern Preparatory School's motion to dismiss the Receiver's suit seeking Ponzi proceeds donated as gifts from Joseph Forte, L.P. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-130` — fraud_commission_clawback (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume sales commissions earned as an employee are safe from receiver recovery when the employer's sole cash flow is Ponzi fundraising.
- **WHEN:** Receiving sales commissions from cold-calling or marketing private placements whose issuer lacks legitimate operating cash flow.
- **WHY:** When an issuer's only cash flow comes from defrauded investors solicited via misleading private placement memoranda and brochures, a court-appointed receiver can sue sales employees to recover paid commissions and defeat Rule 12(c) dismissal on the pleadings.
- **PROOF:** Cobalt Multifamily Investors I, LLC v. Arden (S.D.N.Y.) — denying in part sales employee Brett Stone's Rule 12(c) motion for judgment on the pleadings against Receiver's commission clawback suit (related to SEC v. Cobalt Multifamily Investors I, Inc., 06-CV-2360, and United States v. Shapiro, 06-CR-357) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-133` — prime_broker_fraudulent_transfer (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat margin payments into a hedge fund's prime-brokerage account as insulated from bankruptcy fraudulent-transfer avoidance.
- **WHEN:** Serving as prime broker or margin counterparty to a fund concealing large trading losses while raising new investor capital.
- **WHY:** A bankruptcy trustee can target margin deposits from a loss-hiding fund as transfers made with actual intent to hinder, delay, or defraud creditors under 11 U.S.C. § 548(a)(1)(A) and pursue the prime broker as an "initial transferee" under § 550(a) if good faith is not established.
- **PROOF:** Gredd v. Bear, Stearns Securities Corp. (In re Manhattan Investment Fund Ltd.), 310 B.R. 500 (Bankr. S.D.N.Y. 2002) & Bear, Stearns Securities Corp. v. Gredd, No. 07 Civ. 2511 (S.D.N.Y. Dec. 17, 2007) — $141.4M margin transfers survived dismissal and drew summary judgment in 359 B.R. 510 (aff'd in part, rev'd in part) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-136` — bankruptcy_ponzi_avoidance (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT expect to defeat a Ponzi trustee's fraudulent-transfer clawback at trial when transfers occurred during an established Ponzi scheme.
- **WHEN:** A Chapter 11 or bankruptcy trustee moves for summary judgment under 11 U.S.C. § 548(a) and state fraudulent-transfer law against Ponzi transfer recipients.
- **WHY:** Courts resolve fraudulent-transfer avoidance of Ponzi-era transfers on summary judgment without reaching a jury trial, enabling bankruptcy estates to enforce parallel federal and state clawback statutes directly against transferees.
- **PROOF:** Johnson v. Neilson (In re Reed E. Slatkin), No. 06-56334 (9th Cir. May 6, 2008) — affirming summary judgment avoiding transfers made during Slatkin's Ponzi scheme under 11 U.S.C. § 548(a) and Cal. Civ. Code § 3439.04(a) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-137` — tax_evasion_money_laundering (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume retained unpaid tax liabilities fall outside federal international money-laundering statutes simply because no external cash was newly stolen.
- **WHEN:** Unpaid tax obligations are unlawfully disguised and retained through false tax returns filed via U.S. mail and moved across borders.
- **WHY:** Unpaid taxes disguised and retained by mailing false tax returns legally qualify as "proceeds" of mail fraud under 18 U.S.C. § 1956(a)(2), exposing cross-border transfers of retained revenue to federal international money-laundering prosecution.
- **PROOF:** United States v. Yusuf, 536 F.3d 178 (3d Cir. 2008) — vacating District Court pretrial dismissal and holding unpaid taxes unlawfully disguised and retained via mailed false returns are "proceeds" of mail fraud under 18 U.S.C. § 1956(a)(2) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-149` — vendor_preference_clawback_exposure (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume small ordinary-course trade payments from an operating division are shielded from Chapter 11 preference suits if the parent ran a Ponzi scheme.
- **WHEN:** When collecting commercial vendor invoices from a business division of an entity that enters Chapter 11 amidst Ponzi allegations.
- **WHY:** Even routine small-dollar disbursements ($1,595 from Aloha Leasing) attract 11 U.S.C. § 547(b) preference clawback actions by the Chapter 11 trustee, forcing trade creditors and suppliers into contested summary judgment litigation over whether § 547(c)(2) ordinary-course defenses apply in a Ponzi scheme.
- **PROOF:** Breeden v. Northeast Binding Systems (In re The Bennett Funding Group, Inc.), 253 B.R. 316 (Bankr. N.D.N.Y. 2000) ($1,595 Aloha Leasing vendor payment litigated under §§ 547(b) and 547(c)(2) with Matsushita and Danka supporting). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-157` — feeder_fund_governance (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat a manager's waiver of standard performance fees or a brand-name feeder-fund wrapper as investor alignment when the broker and auditor lack independence.
- **WHEN:** When evaluating a feeder fund or sub-advised strategy whose underlying manager foregoes 2-and-20 fees and uses a captive or obscure audit firm.
- **WHY:** Waiving lucrative performance fees psychologically disarms sophisticated allocators while letting the operator avoid prime-broker custody checks and route billions through feeder wrappers backed by empty audit files.
- **PROOF:** SEC OIG Report Case No. OIG-509 (2009) detailed how billion-dollar feeder funds (such as Fairfield Sentry) funneled capital to Madoff while Madoff waived hedge-fund fees (claiming he was "not greedy" and lived on commissions), relied on tiny related-party auditor Friehling & Horowitz whose workpapers contained zero GAAS audit work, and showed the secretive hedge fund improbably subsidizing his market-making desk. ([source](https://www.sec.gov/files/oig-509-exec-summary.pdf))

### `FRAUD-158` — deepfake_video_bec (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat a multi-participant live video conference showing familiar executives and colleagues as independent verification for out-of-policy wire transfers.
- **WHEN:** When a finance or treasury employee initially suspects an executive email is phishing and is invited onto a video call with multiple familiar leaders to reassure them.
- **WHY:** Simultaneous synthetic video and voice clones of multiple colleagues exploit human social-proof instincts to override valid initial phishing skepticism, even though every other face on the call is fabricated.
- **PROOF:** MIT AI Risk Database Incident 634 (2024) documented that in January 2024 a Hong Kong finance worker at Arup suspected a phishing email from the UK CFO, joined a group video call where every other participant (the CFO and colleagues) was an AI deepfake synthesized from public footage, and executed 15 wire transfers totaling HK$200M (~$25.6M USD) across five bank accounts with zero corporate IT breach. ([source](https://airisk.mit.edu/ai-incidents/634-alleged-deepfake-cfo-scam-reportedly-costs-multinational))

### `FRAUD-170` — auction_antitrust_cartels (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume price-fixing cartels collapse during recessions and survive booms when evaluating antitrust risk in consignment-driven auction markets.
- **WHEN:** When major trophy estates hit an overheating auction market after a prolonged period of rigid, cartel-enforced commission schedules.
- **WHY:** Contrary to textbook predictions, severe downturns drove Sotheby's and Christie's into collusion in 1993-1995, whereas the 1997 upturn created high-margin estate prizes too lucrative not to cheat on via covert charity donations and fee waivers, blowing open the cartel.
- **PROOF:** Ashenfelter & Graddy (NBER Working Paper w10795, 2004): documented that the 1993-1995 downturn birthed the Sotheby's-Christie's cartel, which unraveled in early 1997 during the art boom when Sotheby's waived fees on the Loeb estate and Christie's retaliated with a foundation donation. ([source](https://www.nber.org/system/files/working_papers/w10795/w10795.pdf))

### `FRAUD-070` — bec_litigation_standing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT sue a settlement agent in the individual property investor's name for BEC wire diversion losses when title was vested in an LLC.
- **WHEN:** When bringing civil negligence, fiduciary-duty, or consumer-protection claims after closing funds are stolen from a transaction involving an LLC-titled property.
- **WHY:** Courts treat the title-holding shell LLC—not its individual beneficial owner—as the proper party with legal standing to recover diverted sale proceeds, resulting in threshold dismissal of the individual owner's claims even where the LLC is allowed to proceed.
- **PROOF:** 333 8th Street Ne, LLC v. Turnkey Title, LLC, Civil Action No. 23-941 (JEB) (D.D.C. Aug. 28, 2023) (dismissing individual owner J. Michael Hannon for lack of standing while allowing 333 8th Street, NE, LLC to proceed) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-075` — cyber_insurance_bec_coverage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat a trial court's summary-judgment denial of business-owner policy coverage for manager-impersonation EFT fraud as settled without appellate scrutiny.
- **WHEN:** When insurers or policyholders contest coverage under a business-owner policy after an employee is tricked into sending an EFT via a spoofed manager email.
- **WHY:** Trial courts can misinterpret policy language to exclude employee-initiated BEC transfers at summary judgment, only to be reversed on appeal—exposing both sides to protracted coverage litigation over undisputed social-engineering transfer facts.
- **PROOF:** Rainforest Chocolate, LLC v. Sentinel Insurance Company, Ltd., 2018 VT 140, ¶¶ 1-2 (Vt. Dec. 28, 2018) (reversing summary judgment that had held $19,875 manager-impersonation EFT loss was not covered under business-owner policy) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-077` — fraud_forfeiture_asset_tracing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT seize a fraud defendant's assets pretrial under tainted-proceeds forfeiture without probable cause tracing those specific assets to the fraud.
- **WHEN:** During asset-restraint and seizure proceedings in mail/wire fraud, identity-theft, and money-laundering conspiracy prosecutions.
- **WHY:** Pretrial seizure requires probable cause that the seized property will ultimately be proved forfeitable at trial as tainted proceeds rather than untainted substitute assets, creating a dispositive pretrial challenge if tracing fails.
- **PROOF:** United States v. Miller (E.D. Va. Mar. 8, 2018) (litigating whether government improperly seized assets without probable cause they will be proved at trial to be forfeitable as tainted rather than substitute assets) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-078` — platform_group_mailer_spoofing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER infer sender legitimacy or platform endorsement solely because an email originates from a major social network's authentic domain.
- **WHEN:** When unsolicited commercial or lure emails arrive via a social platform's group-messaging relay carrying the platform's real domain.
- **WHY:** Attackers register fictitiously named senders inside platform group-mailers (such as LinkedIn groups) to dispatch unauthorized spam bearing the authentic linkedin.com domain, bypassing domain checks while funneling clicks through external affiliate domains.
- **PROOF:** Silverstein v. Keynetics Inc. (N.D. Cal. June 27, 2016), FAC ¶¶ 4, 30, 42 (fictitiously named senders used LinkedIn group email system to send unauthorized spam from linkedin.com domain) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-079` — anti_spam_state_law_preemption (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on state unsolicited-commercial-email statutes to sue affiliate link-routing intermediaries over platform-spoofed spam campaigns.
- **WHEN:** When private plaintiffs file state-law anti-spam actions targeting domain-abusing group-mailer emails and downstream affiliate networks.
- **WHY:** Federal law preempts state-level restrictions on unsolicited commercial email, leading federal courts to grant Rule 12(b)(6) dismissal of state statutory claims against affiliate domains and link-routing operators.
- **PROOF:** Silverstein v. Keynetics Inc. (N.D. Cal. June 27, 2016) (granting Rule 12(b)(6) and 12(b)(2) dismissal of California unsolicited commercial email claims as preempted by federal law) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-082` — chargeback_litigation_liability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT sue your depository bank to block or recover a counterfeit-check provisional-credit chargeback without concrete breach evidence.
- **WHEN:** When a business account suffers a bank chargeback on a counterfeit check received from a social-engineered prospect and considers suing the bank for improper chargeback.
- **WHY:** Appellate precedent affirms traditional and no-evidence summary judgment plus a take-nothing judgment for the depository bank and awards the bank's attorney's fees against the depositor, compounding the original $30,000 loss.
- **PROOF:** American Dream Team, Inc. v. Citizens State Bank, No. 12-14-00117-CV (Tex. App.—Tyler Dec. 30, 2015) (trial court granted traditional and no-evidence summary judgment, take-nothing judgment, and attorney's fees to Citizens State Bank; affirmed). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-084` — domestic_money_mule_layering (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat a domestic U.S. pickup location on a Western Union transfer as assurance that the ultimate seller or counterparty is domestic.
- **WHEN:** When evaluating counterparty geography or tracing payment flows where a Western Union recipient collects funds in a U.S. city such as Chicago.
- **WHY:** Overseas confidence rings (e.g., based in Romania) use local domestic co-schemers as money-mule collectors who pick up Western Union payouts at domestic branches, keep a percentage cut, and remit the balance abroad.
- **PROOF:** United States v. Aslan, 644 F.3d 526 (7th Cir. 2011) (Chicago-area co-schemers collected Western Union transfers locally, retained a percentage cut, and remitted the balance to co-conspirators in Romania). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-109` — pii_disclosure_linkage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER disclose employees' full birth months and days in bulk open-records releases alongside names, job titles, salaries, and counties.
- **WHEN:** When fulfilling Right-to-Know or FOIA requests for large public-employee payroll and HR rosters where common names appear repeatedly.
- **WHY:** Full birth dates serve as a unique disambiguating identifier for employees with common names, enabling external actors to correlate employee rosters against campaign finance, property tax, and criminal-history computer databases; redacting month and day to birth year only preserves public oversight while preventing cross-database identity linkage.
- **PROOF:** Governor's Office of Administration v. Purcell (Pa. Commw. Ct., reversing OOR disclosure of month and day of birth for nearly 70,000 state employees under 65 P.S. § 67.708(b)(1)(ii)) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-114` — pii_nonconsensual_use_proof (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on grand theft or elder theft convictions to sustain California Penal Code § 530.5(a) identity theft counts without proving non-consensual PII misuse.
- **WHEN:** When prosecuting complex multi-victim financial and elder fraud schemes under California Penal Code § 530.5(a) alongside theft and money-laundering counts.
- **WHY:** Even when evidence overwhelmingly establishes felony grand theft and elder theft, § 530.5(a) strictly requires proof that the defendant used the victims' personal identifying information for an unlawful purpose without their consent; failing to establish non-consensual PII use results in appellate reversal of the identity theft convictions.
- **PROOF:** People v. Lee, Case No. A145038 (Cal. Ct. App. 1st Dist. Apr. 4, 2017) (reversing § 530.5(a) identity theft counts despite affirming bulk of 77-felony judgment) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-115` — kyc_deceased_identity_verification (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER open checking accounts or release funds on large external checks using only SSN verification documents and state ID cards without deceased-status checks.
- **WHEN:** When onboarding new retail banking customers presenting high-value counterfeit or external checks (e.g., $48,039.16 and $68,920.78) backed by valid-looking SSN and state ID papers.
- **WHY:** An imposter who obtains a deceased relative's authentic SSN verification document and state ID card—even 17 years after the victim's death—can pass document-only KYC checks at multiple banks and draw down nearly $65,000 in cash and retail purchases before counterfeit check instruments are flagged.
- **PROOF:** United States v. LaFaive, 618 F.3d 613 (7th Cir. 2010) (defendant opened accounts at Star Financial and Fifth Third Bank using identity of sister who died in 1990 and withdrew ~$65,000) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-121` — data_breach_standing_litigation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT sequence class consolidation or Rule 12(b)(6)/Rule 23(d)(1)(D) motions ahead of resolving a Rule 12(b)(1) standing challenge in PII breach litigation.
- **WHEN:** When overlapping putative class actions over stolen personally identifiable information (PII) face parallel Rule 12(b)(1) jurisdictional challenges and consolidation motions.
- **WHY:** Subject-matter jurisdiction is threshold and dispositive: plaintiffs bear the burden of establishing standing against both facial and factual Rule 12(b)(1) challenges, and granting a Rule 12(b)(1) dismissal immediately moots all pending Rule 12(b)(6), Rule 12(f), Rule 23(d)(1)(D), and consolidation motions.
- **PROOF:** Hutton v. Nat'l Bd. of Exam'rs in Optometry, Inc., Nos. 16-3025, 16-3146 (D. Md.) (granting NBEO's Rule 12(b)(1) motions to dismiss optometry-exam PII breach claims for lack of standing and mooting Rule 12(b)(6), 12(f), 23(d)(1)(D), and consolidation motions). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-127` — broker_account_segregation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat a registered broker-dealer affiliation or partial genuine brokerage deposits as proof that split-routed funds are being traded.
- **WHEN:** Sending investment capital to a registered agent who splits deposits between an investor brokerage account and an agent-controlled business or personal bank account.
- **WHY:** An advisor can deposit a fraction of client money into legitimate brokerage accounts to maintain surface credibility while diverting the rest into personal or d/b/a bank accounts where zero trades are executed and verbal statements fabricate options or day-trading balances.
- **PROOF:** Oklahoma Department of Securities ex rel. Faught v. Blair (Okla. Sup. Ct.) — Marsha Schubert acted as a registered agent of registered broker-dealers while splitting investor funds (such as the Youngs' deposits) between brokerage accounts and Schubert & Associates / personal bank accounts (1999–2004) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-132` — bank_fraud_monitoring_gaps (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on a recipient bank's internal overdraft or fraud-department escalation to halt or bounce an incoming wire transfer in real time.
- **WHEN:** Wiring funds to a counterparty checking account that has experienced repeated overdrafts, bounced checks, or internal bank fraud review.
- **WHY:** Internal bank escalations—such as a Kite Division ruling out check kiting as "something fishy" and referring the account to a Fraud Department—lag behind automated wire settlement, allowing six-figure incoming wires to land in deeply overdrawn fraud accounts days after bounced checks.
- **PROOF:** Schenkel v. Flaster (3d Cir.) — Heart Tech's Fleet Bank checking account went >$500,000 into the red on Sept 9, 1997 from bounced personal checks, was flagged "something fishy" by the Kite Division and forwarded to the Fraud Department, yet still received Schenkel's $450,000 wire on Sept 12 ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-135` — gambling_proceeds_avoidance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER accept large wagers or debt settlements from distressed fiduciary or Ponzi operators assuming casino gaming value defeats trustee avoidance.
- **WHEN:** A casino or gaming counterparty receives funds from an insolvent debtor who later enters involuntary bankruptcy after embezzling or kiting checks.
- **WHY:** Bankruptcy trustees can avoid both preferential transfers (11 U.S.C. § 547) and fraudulent transfers (§ 548(a)(1)), alongside state gambling-debt recovery statutes, to claw back embezzled or Ponzi funds gambled in a debtor's attempt to win back solvency.
- **PROOF:** Harrah's Tunica Corp. v. William S. Meeks (In re Murray F. Armstrong), Nos. 01-1949/2011 (8th Cir. May 29, 2002) — affirming avoidance of transfers from Ponzi/check-kiting attorney Armstrong to Harrah's under 11 U.S.C. §§ 547, 548(a)(1), and Ark. Code § 16-118-103 ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-139` — offshore_asset_forfeiture (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume dispersing fraud or bribery proceeds across multiple foreign secrecy jurisdictions prevents U.S. federal in rem civil forfeiture.
- **WHEN:** Proceeds of extortion, bribery, embezzlement, or fraud are scattered across bank accounts in foreign offshore jurisdictions.
- **WHY:** U.S. authorities can prosecute long-running federal in rem civil forfeiture proceedings targeting >$250M held across Guernsey, Liechtenstein, Lithuania, Switzerland, and Antigua and Barbuda, and pleading-stage extraterritoriality challenges only partially narrow rather than bar the action.
- **PROOF:** United States v. All Assets Held at Bank Julius, Baer & Co., 251 F.Supp.3d 82 (D.D.C. 2017) & Civil Action No. 04-0798 (PLF) — in rem forfeiture action over >$250M across Guernsey, Liechtenstein, Lithuania, Switzerland, and Antigua and Barbuda (granting in part and denying in part partial judgment on the pleadings) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-143` — institutional_treasury_gatekeeping (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT let a deal promoter substitute a foreign bank letter of credit or offshore account after a domestic bank declines to issue one.
- **WHEN:** When an institutional treasury or non-profit fund faces a domestic bank's refusal to underwrite a letter of credit for a proposed investment.
- **WHY:** A domestic bank's refusal (such as Bank of America declining) signals unbankable deal structure; allowing the promoter to arrange an offshore European letter of credit and foreign account (Credit Suisse, Geneva) under a signed agreement hands control of treasury funds ($10M) to the fraudster.
- **PROOF:** United States v. Rude (Unity House $50M non-profit agreed to invest $10M; after Bank of America declined a letter of credit, NPI principal Stafford Mew proposed a European LC and Credit Suisse Geneva account). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-147` — fraud_prosecution_evidentiary_exposure (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on voluminous raw bank records or imprecise victim-loss tallies to defeat summary financial charts or sentencing enhancements.
- **WHEN:** When defending multi-victim Ponzi or investment fraud prosecutions involving complex commingled financial records.
- **WHY:** Courts may admit prosecution summary charts of financial records without violating Fifth Amendment due process or Sixth Amendment confrontation rights, and may apply sentencing guideline enhancements grounded in estimated rather than exact aggregate investor losses.
- **PROOF:** United States v. Naranjo, 634 F.3d 1198 (11th Cir. 2011) (11th Circuit affirmed summary financial evidence admissibility and loss-estimate sentencing enhancements in >100-victim Ponzi case). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-148` — ponzi_investor_clawback_exposure (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume "innocent victim" status exempts an investor from Chapter 7 trustee adversary suits seeking to recover Ponzi distributions.
- **WHEN:** When a pooled resource or oil-and-gas investment company collapses into Chapter 7 after paying distributions to earlier investors.
- **WHY:** Chapter 7 trustees file mass adversary clawback complaints against hundreds of investor-recipients (~290 defendants) regardless of claimed innocence, forcing recipients into multi-year litigation, settlements, or proof of judgment-proof status to resolve estate recovery claims.
- **PROOF:** Soulé v. Alliot (In re Tiger Petroleum Co.), 319 B.R. 225 (Bankr. N.D. Okla. 2004) (Trustee sued ~290 investors over nearly four years despite defendants asserting innocent-victim status). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-150` — depository_bank_aiding_abetting_risk (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat Federal Rule of Civil Procedure 12(b)(6) as an automatic shield for a depository bank accused of knowingly assisting a client's fraud.
- **WHEN:** When defrauded investors sue a commercial bank under state aiding-and-abetting and securities statutes for facilitating a depositor's scheme.
- **WHY:** Class-action allegations that bank personnel knowingly assisted a commercial client's $125M scheme can state viable claims for aiding and abetting fraud, conversion, conspiracy, and Cal. Corp. Code §§ 25110, 25401, and 25504.1 sufficient to survive Rule 12(b)(6) dismissal on appeal.
- **PROOF:** Ronald C. Evans v. ZB, N.A., dba California Bank & Trust, No. 18-15094 (9th Cir. June 24, 2019) (reversing and vacating E.D. Cal. Rule 12(b)(6) dismissal in $125M IMG fraud class action). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-151` — commodity_pool_receivership_recovery (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat early payouts from a misrepresented commodity futures pool as permanently vested once CFTC enforcement triggers an equity receivership.
- **WHEN:** When a federal court appoints a CFTC-initiated Equity Receiver over a commingled futures fund that paid fictitious profits from new deposits.
- **WHY:** The Equity Receiver assumes all rights and powers of the fraudulent entities and management to bring plenary asset-collection actions against individual investor households to recover distributed funds on behalf of the claimant pool.
- **PROOF:** Johnson v. Studholme, 619 F. Supp. 1347 (D. Colo. 1985) (CFTC No. 81-F-999 Equity Receiver for Chilcott Futures Fund suing Joseph and Renabelle Studholme to collect assets for claimants). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-153` — open_source_governance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER grant release-signing authority or sole tarball-publishing rights to a single unvetted co-maintainer without independent provenance and social-pressure governance checks
- **WHEN:** When governing co-maintainer promotion and release-signing delegation in critical foundational open-source dependencies
- **WHY:** Patient adversaries exploit solo-maintainer burnout with years of legitimate patches plus sockpuppet complaints to acquire signing keys; downstream distros that trust signed tarballs automatically propagate the backdoor across OS ecosystems.
- **PROOF:** Openwall oss-security Mar 30, 2024 archive of Lasse Collin's statement & Rapid7 Apr 1, 2024 advisory: after multi-year contributions and coordinated sockpuppet pressure on an overworked solo maintainer, alias Jia Tan received GitHub release-signing access and published backdoored XZ Utils 5.6.0/5.6.1 tarballs signed by Jia Tan's key into Debian sid, Kali, OpenSUSE Tumbleweed, Arch, and Fedora Rawhide/40 beta before Andres Freund's Mar 29, 2024 anomaly report. ([source](https://www.openwall.com/lists/oss-security/2024/03/30/27))

### `FRAUD-154` — exchange_risk_engine_backdoors (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER hardcode account-specific margin or auto-liquidation exemptions in an exchange risk engine for an affiliated trading desk or sister entity.
- **WHEN:** Operating a custodial trading venue or clearing platform that also conducts proprietary trading or market making through a related entity.
- **WHY:** Aggregate platform metrics and UI user balances appear solvent while a single privileged entity bypasses collateral liquidation rules, silently converting customer custodial deposits into an uncollateralized credit line for affiliated venture, real estate, and trading bets.
- **PROOF:** According to 2022 SEC/CFTC complaints and FTX bankruptcy findings, FTX custom-altered exchange code to grant Alameda Research a secret credit line and liquidation exemption, enabling multi-billion-dollar negative balances funded by customer deposits routed through internal accounts like fiat@ftx.com. ([source](https://www.youtube.com/watch?v=Y5GZNZ_HBl8))

### `FRAUD-156` — regulatory_examination_scoping (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT restrict an investment-firm fraud inquiry to front-running or registration compliance when reported returns and option volumes violate market capacity.
- **WHEN:** When investigating an asset manager whose steady non-volatile returns lack market correlation or exceed exchange open interest and plausible OTC counterparties.
- **WHY:** Scoping an exam to a single familiar violation causes examiners to dismiss non-matching Ponzi red flags, close the case on technical registration, and falsely reassure downstream investigators that fraud allegations were already disproven.
- **PROOF:** SEC OIG Report Case No. OIG-509 (2009) documented that in 2004–2006 OCIE and NERO teams focused solely on front-running (ignoring Harry Markopolos's 2000–2005 warnings of a -1.44% worst month vs the S&P's -14.58% and $8B–$10B impossible option volume), closed the 2006 probe after Madoff registered as an investment adviser without ever inspecting him, and told Enforcement their exam refuted Ponzi claims. ([source](https://www.sec.gov/files/oig-509-exec-summary.pdf))

### `FRAUD-162` — brokerage_ato_and_aml_controls (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on ad hoc customer complaints or uncalibrated AML alerts when scaling automated onboarding, third-party bank linking, and non-originated ACH rails.
- **WHEN:** When a self-directed fintech brokerage scales toward millions of retail accounts with instant ACH deposits and automated customer identification.
- **WHY:** Missing name-matching on third-party bank links and non-originated ACH deposits lets account-takeover and stolen-ID rings launder funds via illiquid penny stocks and OTM options while understaffed AML teams accumulate multi-month backlogs.
- **PROOF:** FINRA AWC No. 2019060756501 (March 7, 2025) revealed Robinhood had >19,000 accounts linked to third-party bank accounts transferring >$300M without third-party controls, closed >100,000 accounts after reviewing ~2M flagged accounts in a 2021 CIP lookback (finding thousands opened with stolen IDs), staffed only 2 AML analysts for ~1M daily trades (6-month alert lag), and excluded low-priced stocks and away-from-market OTM options from AML surveillance. ([source](https://www.finra.org/sites/default/files/2025-03/robinhood-AWC-030725.pdf))

### `FRAUD-163` — dprk_laptop_farms (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat shipping corporate-locked hardware to a verified U.S. residential address and enforcing residential U.S. IP geofencing as proof that a remote engineer works domestically.
- **WHEN:** During remote-hire hardware provisioning, MDM enrollment, and continuous VPN/IP geolocation enforcement for distributed engineering teams.
- **WHY:** DPRK rings recruit U.S.-based facilitators via LinkedIn to host residential "laptop farms" where domestic accomplices unbox, power on, and sign into corporate laptops (or forward devices to Chinese border cities), giving overseas operators genuine U.S. corporate hardware and clean residential U.S. IPs that defeat geolocation controls.
- **PROOF:** U.S. v. Christina Marie Chapman (DOJ OPA, Jul 24, 2025; 102-month prison sentence): Chapman ran an Arizona laptop farm (>90 corporate laptops seized, 49 shipped abroad including to a Chinese city on the DPRK border) for DPRK IT workers, defrauding 309 U.S. companies including Fortune 500 firms and generating >$17M. ([source](https://www.justice.gov/opa/pr/arizona-woman-sentenced-17m-information-technology-worker-fraud-scheme-generated-revenue))

### `FRAUD-164` — dprk_stolen_identity_payroll (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume SSN background checks, IRS/SSA wage filings, and U.S. bank direct-deposit routing filter out sanctioned foreign IT operatives.
- **WHEN:** When vetting remote technical hires or contractors through standard I-9, SSN, tax-reporting, and domestic ACH payroll checks.
- **WHY:** By pairing stolen or borrowed U.S. citizen identities with a domestic facilitator who receives checks/direct deposits and files IRS and SSA wage reports under those real SSNs, every credit, tax, and banking validation returns clean domestic matches while salaries are laundered overseas.
- **PROOF:** U.S. v. Christina Marie Chapman (DOJ OPA, Jul 24, 2025): DPRK conspirators used 68 stolen or borrowed U.S. citizen identities, falsely reported millions in wages to the IRS and SSA, forged payroll checks, and routed direct deposits through Chapman's U.S. financial accounts across 309 companies and 2 attempted federal agencies (ICE, FPS). ([source](https://www.justice.gov/opa/pr/arizona-woman-sentenced-17m-information-technology-worker-fraud-scheme-generated-revenue))

### `FRAUD-165` — proxy_interviewer_and_profile_leasing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on a single live video interview or verified third-party marketplace profile (such as CodeMentor) as proof of ongoing operator identity.
- **WHEN:** When screening remote engineering candidates or engaging external specialists on freelance coding platforms via one-off video calls.
- **WHY:** DPRK cells sign formal remote-access contracts to lease verified marketplace accounts and laptops from compliant local collaborators while hiring third-country proxy interviewers and localized VPN port-forwarding—decoupling the person appearing on video from the covert operators executing work behind the machine.
- **PROOF:** Kudelski Security Threat Research (Jun 30, 2026): researchers obtained signed remote-access contracts showing DPRK actors leasing collaborator laptops/identities to infiltrate CodeMentor (codementor.io) for 1:1 developer sessions, hiring Iran-based external interviewers, and masking C2/access via Astrill VPN port-forwarding and Japanese M247/VPS proxies. ([source](https://kudelskisecurity.com/research/how-dprks-contagious-interview-campaign-targets-developers))

### `FRAUD-169` — fractional_art_collateral_fraud (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER purchase fractional equity shares or provide art-backed loans on works in dealer custody without independent physical custody verification and a unified title ledger.
- **WHEN:** When an art dealer syndicates co-ownership stakes across multiple private investors or pledges blue-chip works as loan collateral in separate jurisdictions.
- **WHY:** Because fine art lacks a universal title registry, a dealer holding physical custody and forged invoices can sell overlapping fractional shares totaling well over 100% of a single painting and pledge the same piece to lenders simultaneously.
- **PROOF:** United States v. Inigo Philbrick (SDNY May 2022 sentencing: 84 months prison, $86M fraud scheme): London/Miami dealer sold overlapping shares exceeding 100% ownership in single contemporary artworks and falsified provenance/ownership documents before fleeing to Vanuatu. ([source](https://www.justice.gov/usao-sdny/pr/former-art-dealer-sentenced-7-years-86-million-fraud-scheme))

### `FRAUD-160` — pig_butchering_grooming (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat an early small-value withdrawal or matching crypto rebate from an online trading platform as proof that deposited principal is real or recoverable.
- **WHEN:** When an online acquaintance guides a victim to fund a virtual-currency platform that permits a small initial cash-out before urging larger deposits.
- **WHY:** Scam syndicates deliberately pay out small test withdrawals and manipulate legitimate-looking app interfaces via plugins to extinguish skepticism and trigger HELOCs, CD liquidations, and retirement-account raids.
- **PROOF:** FinCEN Alert FIN-2023-Alert005 (Sept 8, 2023) documents pig-butchering syndicates allowing small initial withdrawals and sending inbound VC deposits at or slightly above a victim's test transfer right before substantially larger outbound wires, alongside third-party plugins falsifying balances on legitimate apps, driving US crypto investment fraud losses up 183% in 2022 to $2.57B. ([source](https://www.fincen.gov/system/files/shared/FinCEN_Alert_Pig_Butchering_FINAL_508c.pdf))

### `FRAUD-161` — email_thread_lurking (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on reply-chain continuity, accurate closing dates, or exact payoff figures inside an email thread as proof that revised closing wire instructions are genuine.
- **WHEN:** When a title officer, closing attorney, or real estate agent email thread cites exact transaction details while announcing changed wiring instructions near closing.
- **WHY:** BEC actors silently inhabit compromised real estate or law-firm inboxes to learn closing schedules and exact dollar amounts, weaponizing authentic context to make fraudulent last-minute wire redirects indistinguishable from routine updates.
- **PROOF:** FBI IC3 PSA I-071218-PSA (July 12, 2018) reported 78,617 BEC/EAC incidents and $12.54B in global exposed losses (Oct 2013–May 2018, +136% over 18 months), specifically documenting attackers compromising real estate title company, law firm, agent, buyer, and seller email accounts to monitor transactions and spoof closing wire redirects. ([source](https://www.ic3.gov/PSA/2018/PSA180712))

### `FRAUD-167` — luxury_wine_counterfeiting (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER list and mail auction catalogues for rare estate-bottled wines without cross-checking vintage production start years and domaine bottling histories against the producer.
- **WHEN:** When an auction house accepts ultra-rare pre-1980s grand cru Burgundy lots (especially large-format magnums or jeroboams) without direct winery verification.
- **WHY:** Celebrity collectors exploit prestige and tasting-note theater to consign impossible vintages—even vineyards the producer had not yet leased or years before estate bottling began—triggering catastrophic last-minute withdrawals and federal mail-fraud liability.
- **PROOF:** United States v. Rudy Kurniawan (SDNY 2012 criminal complaint): consigned 97 Domaine Ponsot bottles (est. $440,500-$602,000) for April 25, 2008 NY auction, including Lot 413 1929 Clos de la Roche (estate-bottling began 1934) and 6 magnums of 1971 Clos St. Denis (first made 1982). ([source](https://www.justice.gov/archive/usao/nys/pressreleases/March12/kurniawan/kurniawanrudycomplaint.pdf))

### `FRAUD-168` — luxury_wine_counterfeiting (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER leave intact empty grand cru wine bottles unmutilated in restaurant service or assume authentic glass embossing and antique paper texture guarantee genuine contents.
- **WHEN:** When high-end restaurants serve trophy bottles (e.g., DRC, Ponsot) or secondary buyers inspect rare bottles relying on glass molds, corks, and toned paper.
- **WHY:** Counterfeiters harvest authentic empty bottles from sommeliers via FedEx, refill them with blended modern wines, and print labels on warm-white Ingres charcoal/book-endpaper stock using colored rubber-stamp inkpads and multiple glues.
- **PROOF:** FBI Special Agent James Wynne affidavit in U.S. v. Kurniawan (SDNY, March 2012): Kurniawan received 18 FedEx shipments of empty rare bottles from a restaurant sommelier (2004-2006) for a "photo shoot" and bought 13 packs of warm-white Ingres drawing paper, 3 glues, and 5 inkpads. ([source](https://www.justice.gov/archive/usao/nys/pressreleases/March12/kurniawan/kurniawanrudycomplaint.pdf))

## Tier A — Empirical Failure Modes & Postmortems (33)

### `FRAUD-045` — spear_phishing_feature_engineering (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** DO NOT assume adding LinkedIn social-profile features improves ML spear-phishing classifiers over pure email stylometry
- **WHEN:** When training supervised detectors on targeted enterprise emails alongside victim LinkedIn metadata
- **WHY:** On Symantec's dataset of 4,742 targeted and 9,353 non-targeted emails across 14 organizations, combining LinkedIn social features with email stylometry yielded 97.76% accuracy, whereas dropping social features raised accuracy to 98.28%, proving profile features degraded classifier signal.
- **PROOF:** Analyzing Social and Stylometric Features to Identify Spear phishing Emails (arXiv:1406.3692v1) ([source](http://arxiv.org/abs/1406.3692v1))

### `FRAUD-054` — security_awareness_training_roi (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on compliance-mandated anti-phishing training to measurably lower employee click rates or raise reporting rates
- **WHEN:** When budgeting defensive controls against phishing in operational enterprise environments
- **WHY:** In a large-scale operational reproduction (N = 12,511 at a US fintech firm), training interventions produced no statistically significant effect on click rates (p=0.450) or reporting rates (p=0.417), yielding negligible effect sizes.
- **PROOF:** Anti-Phishing Training (Still) Does Not Work: A Large-Scale Reproduction of Phishing Training Inefficacy Grounded in the NIST Phish Scale (arXiv:2506.19899v3) ([source](http://arxiv.org/abs/2506.19899v3))

### `FRAUD-056` — organizational_phishing_inoculation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT attribute early-report "inoculation" patterns during phishing campaigns to prior employee training programs
- **WHEN:** When evaluating organizational temporal resilience where employee reports precede clicks in live campaigns
- **WHY:** While 36–55% of campaigns exhibited inoculation patterns where reports preceded clicks, operational trials across N = 12,511 employees demonstrated that training did not significantly improve organizational-level temporal protection.
- **PROOF:** Anti-Phishing Training (Still) Does Not Work: A Large-Scale Reproduction of Phishing Training Inefficacy Grounded in the NIST Phish Scale (arXiv:2506.19899v3) ([source](http://arxiv.org/abs/2506.19899v3))

### `FRAUD-096` — smtp_reconnaissance (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER dismiss targeted, linkless, attachment-free corporate emails containing meaningless text as harmless typos or broken spam.
- **WHEN:** When triaging external emails sent to guessed corporate address permutations derived from public employee OSINT (e.g., LinkedIn).
- **WHY:** Senders testing address permutations observe SMTP 510 or 550 invalid-address bouncebacks; the single non-bouncing message silently confirms a valid corporate mailbox and reveals the employee's internal username/handle, which often maps directly to other enterprise systems for follow-on targeting.
- **PROOF:** Targeted single-word corporate-name email sent from external Gmail across LinkedIn-derived recipient guesses to isolate non-bouncing mailbox handle in Security.SE #245438. ([source](https://security.stackexchange.com/questions/245438/what-is-the-purpose-of-a-targeted-email-without-any-meaningful-content))

### `FRAUD-048` — microblog_phishing_classification (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** NEVER transfer email-body text classifiers to 140-character social posts without account-level behavioral features
- **WHEN:** When classifying short obfuscated social media posts containing shortened URLs
- **WHY:** Short microblog posts lack the rich body text of emails and obscure destinations via URL shortening, so classifiers require Twitter-specific account metadata (account age, tweet count, follower-followee ratio) alongside URL features to reach 92.52% accuracy.
- **PROOF:** PhishAri: Automatic Realtime Phishing Detection on Twitter (arXiv:1301.6899v1) ([source](http://arxiv.org/abs/1301.6899v1))

### `FRAUD-059` — homograph_detection (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** NEVER rely solely on single-character SSIM features for visual homograph domain classification.
- **WHEN:** When classifying forged lookalike domains against genuine domains in web security pipelines.
- **WHY:** Single-character SSIM misses contextual token patterns; adding 199 N-gram features with ensemble learning raises accuracy 1.81% and cuts FPR 2.15%.
- **PROOF:** Improving Homograph Attack Classification (arXiv:2009.08006v1) reported +1.81% accuracy and -2.15% FPR over single-character SSIM alone. ([source](http://arxiv.org/abs/2009.08006v1))

### `FRAUD-061` — influence_network_detection (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** NEVER evaluate astroturf influence accounts in isolation without modeling network social functions.
- **WHEN:** When detecting coordinated state-backed social media operations masquerading as authentic users.
- **WHY:** Elusive adversarial personas evade isolated detection, whereas mimicking legitimate actors forces adherence to social expectations that leaves a mappable social footprint.
- **PROOF:** Keeping it Authentic: The Social Footprint of the Trolls Network (arXiv:2409.07720v1) achieved 88% test accuracy and 90.5%-90.7% validation modeling social functions. ([source](http://arxiv.org/abs/2409.07720v1))

### `FRAUD-064` — phishing_llm_adaptation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** DO NOT deploy unadapted safety guard models or prompt-only baselines as primary phishing detectors.
- **WHEN:** When using compact 1B-scale LLMs (e.g., Llama-Guard-3-1B) or BERT classifiers for email phishing reasoning.
- **WHY:** Unadapted base models and prompt-engineering baselines lack domain-specific phishing reasoning; LoRA plus GuardReasoner fine-tuning markedly outperforms both and BERT.
- **PROOF:** Phishsense-1B (arXiv:2503.10944v1) showed LoRA + GuardReasoner on Llama-Guard-3-1B surpassed unadapted models, prompt engineering, and BERT detectors. ([source](http://arxiv.org/abs/2503.10944v1))

### `FRAUD-067` — diffusion_mitigation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT rely on graph link deletion to contain multi-seed coordinated disinformation campaigns.
- **WHEN:** When harmful information cascades originate from a considerable number of concurrent seed users.
- **WHY:** Edge pruning assumes sparse origin bottlenecks; numerous concurrent seed users bypass deleted links in parallel, rendering link deletion structurally inefficient.
- **PROOF:** Empirical Evaluation of Link Deletion Methods for Limiting Information Diffusion on Social Media (arXiv:2603.21470v1) linked multi-seed cascades to pruning failure. ([source](http://arxiv.org/abs/2603.21470v1))

### `FRAUD-068` — diffusion_mitigation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT escalate link-deletion budgets to 50% of network edges expecting linear cascade suppression.
- **WHEN:** When tuning structural graph-intervention thresholds on live social platforms to curb fake news.
- **WHY:** Even aggressive 10%-50% edge deletion leaves cascades at ~50% original size optimistically, destroying network utility without achieving containment.
- **PROOF:** Empirical Evaluation of Link Deletion Methods for Limiting Information Diffusion on Social Media (arXiv:2603.21470v1) measured ~50% residual size at 10%-50% deletion. ([source](http://arxiv.org/abs/2603.21470v1))

### `FRAUD-087` — email_authentication_spoofing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER rely on SPF or DKIM alone without an aligned DMARC policy to block spoofing of the visible RFC822.From header.
- **WHEN:** When configuring inbound or outbound email authentication controls to prevent exact-domain impersonation in phishing campaigns.
- **WHY:** SPF only validates the sending IP against SMTP.MAILFROM and DKIM only verifies a cryptographic signature against the signing domain; neither prevents forging RFC822.From unless DMARC enforces alignment with quarantine or reject, which forces attackers to use look-alike domains like amaz0n.com.
- **PROOF:** Amazon domain DNS posture (SPF + DKIM + _dmarc.amazon.com quarantine policy) and RFC822.From alignment gap analyzed in Security.SE #204770. ([source](https://security.stackexchange.com/questions/204770/why-do-phishing-e-mails-use-faked-e-mail-addresses-instead-of-the-real-one))

### `FRAUD-094` — security_image_authentication (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER deploy pre-login "security images" expecting them to prevent users from authenticating to a real-time phishing proxy.
- **WHEN:** When designing multi-step web authentication flows that display a user-selected image after username entry to prove site authenticity.
- **WHY:** A phishing site proxying requests to the real bank submits the victim's username upstream, fetches the genuine security image, and relays it back to the victim, causing the security image to actively convince the user that the malicious proxy is authentic.
- **PROOF:** Bank of America SiteKey security-image threat model analysis in Security.SE #19155 showing trivial real-time proxy retrieval after username submission. ([source](https://security.stackexchange.com/questions/19155/effectiveness-of-security-images))

### `FRAUD-102` — smtp_pre_data_dha_evasion (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT assume disabling SMTP VRFY and EXPN commands prevents Directory Harvest Attacks against your mail server.
- **WHEN:** When hardening an MX server against automated recipient enumeration and list harvesting.
- **WHY:** Even when VRFY and EXPN are blocked, attackers enumerate valid mailboxes by initiating message composition and aborting before the trailing period of the DATA command—issuing RSET, QUIT, or dropping the connection before DATA—which blends into mail logs unless deeply audited.
- **PROOF:** Security StackExchange #237298 (84-vote answer) describing stealth Directory Harvest Attacks that abort SMTP sessions via RSET, QUIT, or TCP drop prior to the DATA trailing dot. ([source](https://security.stackexchange.com/questions/237298/new-hires-get-phishing-emails-very-quickly-reasoning-and-how-to-stop))

### `FRAUD-047` — social_media_phishing_blacklists (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on public URL blacklists or platform abuse takedowns for zero-hour microblogging phishing defense
- **WHEN:** When protecting users clicking shortened URLs in high-velocity social feeds such as Twitter
- **WHY:** Phishing links propagate rapidly across 200M+ daily tweets using URL shorteners for obfuscation, causing public blacklists and native platform defenses to lag behind zero-hour exposure where real-time classification is required.
- **PROOF:** PhishAri: Automatic Realtime Phishing Detection on Twitter (arXiv:1301.6899v1) ([source](http://arxiv.org/abs/1301.6899v1))

### `FRAUD-055` — phishing_simulation_calibration (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT interpret aggregate phishing-simulation click rates without controlling for lure difficulty on the NIST Phish Scale
- **WHEN:** When benchmarking organizational phishing susceptibility across campaigns or measuring risk trends over time
- **WHY:** Click rates more than doubled from 7.0% for easy lures to 15.0% for hard lures in the N = 12,511 study, so uncalibrated simulation metrics manufacture illusory security gains whenever lure difficulty shifts downward.
- **PROOF:** Anti-Phishing Training (Still) Does Not Work: A Large-Scale Reproduction of Phishing Training Inefficacy Grounded in the NIST Phish Scale (arXiv:2506.19899v3) ([source](http://arxiv.org/abs/2506.19899v3))

### `FRAUD-066` — diffusion_mitigation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER validate social-media link-deletion defenses exclusively on synthetic diffusion simulations.
- **WHEN:** When estimating cascade-size reduction from graph edge pruning against harmful information.
- **WHY:** Synthetic models overstate pruning efficacy; on actual retweet logs, deleting 10%-50% of links only halves cascade size even under optimistic estimates.
- **PROOF:** Empirical Evaluation of Link Deletion Methods for Limiting Information Diffusion on Social Media (arXiv:2603.21470v1) tested on real retweet cascade logs. ([source](http://arxiv.org/abs/2603.21470v1))

### `FRAUD-085` — phishing_payload_triage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT declare a reported phishing URL benign solely because re-fetching it displays harmless ad pages or fails to reproduce a login prompt.
- **WHEN:** When triaging suspect phishing links from compromised accounts where query strings carry encoded victim identifiers.
- **WHY:** Phishing servers can serve a one-time "silver bullet" payload to the initial victim and return a faked benign page to investigators, while using embedded base64 victim emails and Geotrack API calls to dynamically inject provider-matched "session expired" login replicas.
- **PROOF:** Security.SE #52115 analysis of 23.88.82.34/d/ URL embedding base64-encoded Hotmail/Googlemail addresses to trigger Geotrack JS and provider-matched fake login pages while masking follow-up probes. ([source](https://security.stackexchange.com/questions/52115/dont-understand-how-my-mums-gmail-account-was-hacked))

### `FRAUD-088` — account_migration_ux (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER execute user account migrations via forced global sign-outs paired with emails instructing users to click a link and sign back in.
- **WHEN:** When upgrading authentication systems or migrating legacy user accounts across an existing consumer or enterprise user base.
- **WHY:** Forced logout plus "database upgrade, log in now" messaging matches the exact pretext phishers already use; even low-value service logins harvested during the confusion compromise users' email and banking accounts wherever passwords are reused without two-step verification.
- **PROOF:** September 2016 BBC iD to BBC Account upgrade, where forced sign-outs and bbcaccount@e.bbcmail.co.uk re-login emails replicated standard phishing pretexts. ([source](https://security.stackexchange.com/questions/142450/isnt-the-bbc-being-extremely-irresponsible-in-describing-how-to-authenticate-an))

### `FRAUD-089` — email_verification_guidance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER publish screenshots of legitimate account emails on public help pages as a mechanism for users to verify email authenticity.
- **WHEN:** When advising customers on how to distinguish official service notifications from phishing campaigns.
- **WHY:** Publicly posting an email's exact visual layout gives phishers a ready-made template to clone and allows attackers to link directly to the organization's own "this is genuine" help page as social proof, inducing victims to submit credentials.
- **PROOF:** BBC Account migration FAQ page publishing a screenshot of the genuine "Changes to your BBC account" email as verification proof, critiqued in Security.SE #142450. ([source](https://security.stackexchange.com/questions/142450/isnt-the-bbc-being-extremely-irresponsible-in-describing-how-to-authenticate-an))

### `FRAUD-092` — link_inspection_limits (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely solely on hovering over a link to confirm its destination domain as proof that an email link is safe to click.
- **WHEN:** When inspecting email links or teaching users visual URL-hover verification as a definitive anti-phishing check.
- **WHY:** Links pointing to authentic-looking or authorized third-party domains can still carry CSRF or XSS payloads that abuse an authenticated browser session, while legitimate organizations frequently outsource mailings to external domains that mimic phishing redirects.
- **PROOF:** Security.SE #169782 practitioner correction noting link-hover checks yield mixed results against CSRF/XSS attacks and outsourced third-party mail campaign links. ([source](https://security.stackexchange.com/questions/169782/is-there-any-definitive-way-to-tell-if-an-email-is-a-phishing-attempt))

### `FRAUD-095` — security_image_bypass (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume users will notice and abort a login when a site's expected security image fails to appear.
- **WHEN:** When relying on user-recognized visual indicators (such as SiteKey) as an anti-phishing control during online banking or login.
- **WHY:** In controlled lab evaluations, attackers bypassed security-image verification without guessing or proxying the image simply by omitting it and displaying a fabricated "SiteKey Maintenance Notice" claiming the feature was being upgraded, undermining the control's foundation through social persuasion.
- **PROOF:** Controlled online-banking lab user study cited in Security.SE #19155 using a fake "Bank of America is currently upgrading our award winning SiteKey feature" notice to bypass SiteKey. ([source](https://security.stackexchange.com/questions/19155/effectiveness-of-security-images))

### `FRAUD-097` — multilingual_phishing_risk (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat low native-language mass spam volume as reliable protection against phishing for non-English organizations or users.
- **WHEN:** When assessing phishing exposure or calibrating user awareness for non-English-speaking regions and workforces.
- **WHY:** Although 95% of generic spam is in English (versus 17% local-language spam in Germany and under 1% in Scandinavia), creating a false sense of immunity from poorly translated drag-net lures, targeted spear-phishing is consistently authored in the victim's local language where aggregate spam statistics offer zero protection.
- **PROOF:** Empirical spam language distribution (95% English, 17% German, <1% Scandinavian local language) contrasted with localized spear-phishing in Security.SE #140064. ([source](https://security.stackexchange.com/questions/140064/are-non-english-speakers-better-protected-from-international-phishing))

### `FRAUD-099` — display_name_spoof_blocking (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER reject inbound external emails solely because the sender display name matches an internal employee's name.
- **WHEN:** When configuring Office 365 or mail-gateway anti-spoofing rules to stop colleague-impersonation phishing.
- **WHY:** Blocking inbound external mail strictly on display-name matches rejects legitimate personal emails sent by employees from their own external accounts, causing operational disruption while failing to stop targeted phishing sent from valid external personas or non-matching names.
- **PROOF:** Security StackExchange #237298 ("New Hires get phishing emails very quickly", 51-vote question) documenting false-positive drops of employees' personal emails when Office 365 rules block on employee name spoofing. ([source](https://security.stackexchange.com/questions/237298/new-hires-get-phishing-emails-very-quickly-reasoning-and-how-to-stop))

### `FRAUD-101` — predictable_email_osint_harvesting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT use predictable corporate email formats (such as Firstname.Lastname@company.tld) alongside public employee listings.
- **WHEN:** When onboarding new hires—especially outward-facing roles like Sales—whose names and start dates appear on LinkedIn or public staff directories.
- **WHY:** Attackers scrape LinkedIn, company employee listings, and public mailing list archives for newly added names and deterministically generate valid corporate addresses without querying your MX server or touching internal systems, enabling spearphishing within a week of hire.
- **PROOF:** Security StackExchange #237298 (84-vote answer) detailing deterministic Firstname.Lastname@company.tld synthesis via LinkedIn, company employee listings, and public mailing list archives against newly hired Sales staff. ([source](https://security.stackexchange.com/questions/237298/new-hires-get-phishing-emails-very-quickly-reasoning-and-how-to-stop))

### `FRAUD-103` — o365_dha_forensic_blindspot (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on cloud mail providers like Office 365 to supply forensic evidence of whether a Directory Harvest Attack occurred or succeeded.
- **WHEN:** When performing post-incident attribution for rapid phishing against new hires on an exclusively Office 365 mail deployment.
- **WHY:** Although Microsoft blocks most MX-level Directory Harvest Attack attempts on Office 365, the managed platform typically does not expose sufficient forensic telemetry for defenders to determine whether a DHA was attempted or how many addresses were harvested before cutoff.
- **PROOF:** Security StackExchange #237298 (84-vote answer) warning that exclusive Office 365 deployments lack forensic data to confirm whether an MX DHA was attempted or succeeded before cutoff. ([source](https://security.stackexchange.com/questions/237298/new-hires-get-phishing-emails-very-quickly-reasoning-and-how-to-stop))

### `FRAUD-104` — honeypot_leak_source_attribution (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT guess whether attackers harvested target emails via MX enumeration or external/internal leaks without planting an unlisted spamtrap.
- **WHEN:** When investigating why specific teams receive targeted phishing shortly after onboarding while other departments remain untouched.
- **WHY:** Without a fictional mailbox that is never shared or listed anywhere, defenders cannot separate blind MX Directory Harvest Attacks from LinkedIn scraping or a compromised user address book; mail hitting the secret trap confirms MX harvesting, whereas silence proves harvesting occurred from external or compromised lists.
- **PROOF:** Security StackExchange #237298 (84-vote answer) prescribing a fictional unshared user account as a spamtrap/honeypot to isolate MX DHA from external scraping or compromised address books. ([source](https://security.stackexchange.com/questions/237298/new-hires-get-phishing-emails-very-quickly-reasoning-and-how-to-stop))

### `FRAUD-107` — breach_mailmerge_field_swap_spoof (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER conclude an account-alert email is authentic—or that the sender holds your current account—merely because it prints your real password.
- **WHEN:** When receiving a spoofed account-limitation email (e.g., from service@intl.paypal.com) displaying an old password in plain text inside the To: name or body.
- **WHY:** Spammers spoof official sender addresses and merge stolen third-party breach databases into phishing templates, sometimes mixing up columns so the victim's leaked password renders as their recipient name; seeing the password proves a prior third-party breach, not active access to the spoofed account or an authentic in-account alert.
- **PROOF:** Security StackExchange #57295 ("Paypal sent an email addressing me with one of my old passwords as my name", 54-vote answer) detailing spoofed service@intl.paypal.com mail-merge field swaps printing a breached password in the To: field. ([source](https://security.stackexchange.com/questions/57295/paypal-sent-an-email-addressing-me-with-one-of-my-old-passwords-as-my-name))

### `FRAUD-152` — mfa_recovery_downgrade (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER retain SMS or voice-call fallback verification inside helpdesk or IdP account-recovery flows alongside hardware or push MFA
- **WHEN:** When designing fallback authentication paths for account recovery and outsourced IT support desks
- **WHY:** Security collapses to the weakest recovery factor: adversaries deliberately induce resets or claim lost devices to force a downgrade from FIDO/push MFA onto carrier-controlled SMS channels susceptible to SIM swapping.
- **PROOF:** Group-IB Scattered Spider threat profile: across 130+ compromised organizations (9,931+ credentials in 0ktapus, MGM's $100M+ loss, and Caesars' reported $15M ransom payout after third-party IT desk compromise), operators routinely exploited SMS fallback via carrier SIM swapping (MITRE T1111) and MFA push fatigue whenever stronger factors were unavailable or resettable. ([source](https://www.group-ib.com/masked-actors/scatteredspider/))

### `FRAUD-159` — voice_cloning_social_engineering (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume publicly posted executive keynotes, earnings calls, or webinars carry zero treasury risk once voice-cloning needs only seconds of audio.
- **WHEN:** When corporate executives with public speaking footprints have authority to verbally initiate urgent supplier or cross-border wires without out-of-band cryptographic sign-off.
- **WHY:** Fraudsters harvest public executive recordings to synthesize authoritative voice commands without touching corporate IT systems, dispersing the initial wire globally before follow-up requests raise suspicion.
- **PROOF:** In a March 2019 international energy-firm fraud detailed in the Gross Shuman / Lawley (2025) deepfake case study, attackers cloned the parent-company CEO's voice from public audio recordings, induced a $243,000 wire dispersed rapidly across multiple countries, and only triggered suspicion when attempting second and third transfers—leaving the $243,000 unrecovered. ([source](https://www.gross-shuman.com/documents/Intranet%20Content/Case%20Study%20-%20$25%20Million%20Deepfake%20Scam%20Sends%20a%20Wake-up%20Call%20to%20Corporate%20Cybersecurity.pdf))

### `FRAUD-166` — provenance_laundering (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat a single museum exhibition, star expert letter, or pre-WWII disrupted-dealer sticker (e.g., Flechtheim) as independent proof of authenticity.
- **WHEN:** When a newly surfaced Expressionist or Modernist work claims 1920s acquisition from a persecuted gallery (like Alfred Flechtheim) hidden during the Nazi era.
- **WHY:** Forgers deliberately exploit Nazi-era archival gaps with fabricated gallery stickers and staged 1920s-camera photographs; once one prominent connoisseur endorses and a museum exhibits the work, subsequent buyers treat the citation loop as verified provenance.
- **PROOF:** Wolfgang Beltracchi (SPIEGEL 2012; 2011 Cologne conviction on 14 works out of 55 suspect paintings): forged "Jägers/Knops" collections, fake Flechtheim stickers, and 1920s-film photos fooled Centre Pompidou ex-director Werner Spies on 7 fake Max Ernsts and collectors Steve Martin & Reinhold Würth. ([source](https://www.spiegel.de/international/germany/spiegel-interview-with-wolfgang-beltracchi-confessions-of-a-genius-art-forger-a-819934.html))

### `FRAUD-093` — sms_toll_fraud (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER reply to unsolicited "Hi" or "Are you there?" SMS messages from unknown numbers, even with replies containing zero personal data.
- **WHEN:** When receiving repeated, seemingly harmless conversational SMS lures from unfamiliar senders.
- **WHY:** Certain telephone and SMS numbers carry carrier-recovered premium surcharges reversed directly to the number owner; scammers mass-send low-cost lures posing as friends to monetize the reply itself via automated billing before vanishing abroad when victims attempt refunds.
- **PROOF:** Premium/overcharged SMS reverse-billing fraud exploiting innocuous "Hi"/"Are you there?" friend-impersonation lures documented in Security.SE #152854. ([source](https://security.stackexchange.com/questions/152854/are-there-any-security-risks-in-replying-to-an-sms-message))

### `FRAUD-105` — editor_parser_attack_surface (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER open a suspicious HTML email attachment in a feature-rich code editor (such as Visual Studio Code) assuming bypassing the browser makes it safe.
- **WHEN:** When inspecting a suspected phishing attachment (such as safe-link.html) locally on a workstation to verify whether it is a test or a real attack.
- **WHY:** Editors and the common libraries they share can contain memory-corruption flaws such as buffer overflows; complex editors like Visual Studio Code carry a far larger codebase and attack surface than minimal editors like Windows Notepad, enabling spray-n-pray attachment exploits aimed at popular editors.
- **PROOF:** Security StackExchange #206364 ("Is it ever safe to open a suspicious HTML file?", 41-vote answer) analyzing buffer-overflow spray-n-pray exploits targeting popular editors like Visual Studio Code vs. Notepad on safe-link.html attachments. ([source](https://security.stackexchange.com/questions/206364/is-it-ever-safe-to-open-a-suspicious-html-file-e-g-email-attachment))

### `FRAUD-155` — dynamic_cdn_payload_cloaking (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER clear an externally hosted third-party script domain as benign based on a single desktop curl or CI inspection of its returned payload.
- **WHEN:** When triaging or auditing legacy external script tags served dynamically by third-party multi-tenant CDNs.
- **WHY:** Hostile domain buyers inspect User-Agent, Referer, and mobile HTTP headers to return clean JavaScript to desktop security scanners and developer machines while serving cloaked malicious redirects solely to real mobile traffic.
- **PROOF:** zvelo Polyfill.io Threat Advisory (2024): after Funnull took over cdn.polyfill.io across 100,000+ sites (including JSTOR, Intuit, World Economic Forum), the server dynamically varied payloads from HTTP headers to target only mobile devices, forcing Google to block ads and Cloudflare to rewrite the domain. ([source](https://zvelo.com/polyfill-io-supply-chain-attack-threat-advisory/))

## Tier B — Behavioral, Cognitive & Social Mechanics (2)

### `FRAUD-057` — persuasion_authority_exploitation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume users detect phishing and spear-phishing equally across persuasion cues when emails invoke organizational authority
- **WHEN:** When designing email warnings, approval workflows, or user risk models for targeted phishing and spear-phishing
- **WHY:** Experimental comparison of authority, scarcity, and social proof showed authority was most effective at convincing users links were safe, causing the worst phishing/spear-phishing detection performance versus social-proof lures where detection was highest.
- **PROOF:** Breaching the Human Firewall: Social engineering in Phishing and Spear-Phishing Emails (arXiv:1606.00887v1) ([source](http://arxiv.org/abs/1606.00887v1))

### `FRAUD-091` — phishing_simulation_governance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER attach punitive consequences to employee failures during highly realistic, role-targeted phishing simulation campaigns.
- **WHEN:** When designing or operating internal security awareness and phishing simulation testing programs for employees.
- **WHY:** When simulated phishes are indistinguishable from legitimate daily emails and failures trigger penalties, employees experience the program as an unfair trap, generating organizational pushback rather than progressive resilience; effective programs instead use non-punitive comprehension framing and graduated difficulty.
- **PROOF:** Employee pushback against senior IT security team's role-targeted simulations mimicking daily work/social-media emails when framed as punitive tests in Security.SE #207389. ([source](https://security.stackexchange.com/questions/207389/when-is-phishing-education-going-too-far))
