# Social Engineering & Corporate Fraud (`151` constraints)

> BEC/CEO fraud, Wirecard/Madoff, SIM swaps, homograph attacks & wash trading  
> Pillar: [Computing, Math & Security](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (63)

### `FRAUD-069` — real_estate_closing_bec (`PRIMARY`)
- **DON'T:** NEVER disburse real-estate closing wires based on eleventh-hour instructions purporting to come from the seller's agent without out-of-band verification.
- **WHEN:** During final settlement of real-estate sales when buyer's closing agents receive last-minute seller-side wiring redirects.
- **WHY:** Fraudsters impersonate the seller's representative right before closing to exploit settlement deadline pressure, tricking the buyer's title agents into wiring over $500,000 to an attacker-controlled account before absconding and triggering negligence and fiduciary-duty suits.
- **PROOF:** 333 8th Street Ne, LLC v. Turnkey Title, LLC, Civil Action No. 23-941 (JEB) (D.D.C. Aug. 28, 2023) (over $500,000 lost after eleventh-hour impersonation of seller's agent deceived buyer's settlement agents) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-070` — bec_litigation_standing (`PRIMARY`)
- **DON'T:** DO NOT sue a settlement agent in the individual property investor's name for BEC wire diversion losses when title was vested in an LLC.
- **WHEN:** When bringing civil negligence, fiduciary-duty, or consumer-protection claims after closing funds are stolen from a transaction involving an LLC-titled property.
- **WHY:** Courts treat the title-holding shell LLC—not its individual beneficial owner—as the proper party with legal standing to recover diverted sale proceeds, resulting in threshold dismissal of the individual owner's claims even where the LLC is allowed to proceed.
- **PROOF:** 333 8th Street Ne, LLC v. Turnkey Title, LLC, Civil Action No. 23-941 (JEB) (D.D.C. Aug. 28, 2023) (dismissing individual owner J. Michael Hannon for lack of standing while allowing 333 8th Street, NE, LLC to proceed) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-071` — credential_phishing_relay_abuse (`PRIMARY`)
- **DON'T:** NEVER treat employee phishing compromises as mere credential exposure when compromised mailboxes can send outbound mail inside the victim domain.
- **WHEN:** After unsuspecting users submit usernames and passwords to phishing emails targeting organizational or commercial email accounts.
- **WHY:** Attackers log directly into the harvested accounts and send follow-on fraud emails from those authentic mailboxes, turning each phished user into a trusted internal or legitimate-domain relay against prospective victims.
- **PROOF:** United States v. Iyamu (Dec. 20, 2018), Superseding Indictment ¶¶ 2, 5 (defendants used phished usernames and passwords to access recipients' email accounts and send fraud emails from those accounts) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-072` — privileged_email_infra_blast_radius (`PRIMARY`)
- **DON'T:** DO NOT allow a single regional operator's mailbox credentials to expose centralized institutional email-processing servers without strict segmentation.
- **WHEN:** In multi-year federal or enterprise mail environments where field supervisors authenticate into systems handling organizational email traffic.
- **WHY:** A single phishing response from one Minnesota U.S. Postmaster in November 2013 gave co-conspirators access to U.S. Postal Service servers processing email traffic during a multi-year scheme spanning 2012 through 2017 under 18 U.S.C. § 1030(a)(4).
- **PROOF:** United States v. Iyamu (Dec. 20, 2018), Superseding Indictment ¶¶ 3-4 (November 2013 phishing of a Minnesota U.S. Postmaster yielded access to Postal Service email-processing servers) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-073` — vendor_payment_instruction_fraud (`PRIMARY`)
- **DON'T:** NEVER let a single procurement or customs supervisor oversee local Blanket Purchase Agreement vendors without independent controls on Wire Transfer Payment Instruction Forms.
- **WHEN:** When paying overseas or local contractors under Blanket Purchase Agreements where vendor banking details are routed via submitted payment-instruction forms.
- **WHY:** Concentrating vendor assistance and oversight in one supervisor overseeing the WTPIF payment pipeline enables insider diversion of contract disbursements—$243,416 to $243,615 in U.S. Embassy Baghdad funds—while exposing the actor to 18 U.S.C. §§ 641 and 208(a) prosecution despite operating abroad.
- **PROOF:** United States v. Ayesh, 762 F. Supp. 2d 832, 833-34 (E.D. Va. 2011) (U.S. Embassy Baghdad shipping/customs supervisor indicted under 18 U.S.C. §§ 641, 208(a) for converting $243,416–$243,615 via BPA/WTPIF vendor workflow) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-074` — executive_impersonation_eft_controls (`PRIMARY`)
- **DON'T:** NEVER authorize an employee to initiate an electronic-funds transfer to an outside bank account solely on an email purporting to be from a manager.
- **WHEN:** When staff with wire or EFT authority receive internal-looking email directives requesting urgent transfers to external accounts.
- **WHY:** Fraudsters spoof or impersonate a direct manager's identity to exploit routine workplace compliance, inducing employees to execute irreversible electronic-funds transfers—such as a $19,875 outside wire—without detecting the impersonation.
- **PROOF:** Rainforest Chocolate, LLC v. Sentinel Insurance Company, Ltd., 2018 VT 140, ¶ 2 (Vt. Dec. 28, 2018) (employee transferred $19,875 to an outside bank account after receiving an email purporting to be from his manager) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-075` — cyber_insurance_bec_coverage (`PRIMARY`)
- **DON'T:** DO NOT treat a trial court's summary-judgment denial of business-owner policy coverage for manager-impersonation EFT fraud as settled without appellate scrutiny.
- **WHEN:** When insurers or policyholders contest coverage under a business-owner policy after an employee is tricked into sending an EFT via a spoofed manager email.
- **WHY:** Trial courts can misinterpret policy language to exclude employee-initiated BEC transfers at summary judgment, only to be reversed on appeal—exposing both sides to protracted coverage litigation over undisputed social-engineering transfer facts.
- **PROOF:** Rainforest Chocolate, LLC v. Sentinel Insurance Company, Ltd., 2018 VT 140, ¶¶ 1-2 (Vt. Dec. 28, 2018) (reversing summary judgment that had held $19,875 manager-impersonation EFT loss was not covered under business-owner policy) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-076` — shell_vendor_and_treasurer_diversion (`PRIMARY`)
- **DON'T:** NEVER approve outside legal-fee disbursements or treasurer checks without verifying independent firm existence and cross-checking recipient bank accounts across entities.
- **WHEN:** When insiders or linked co-conspirators control vendor engagement or check issuance across businesses, political campaigns, or nonprofits.
- **WHY:** Co-conspirators can pair fictitious law-firm shells (Federal Legal Associates and The Straile Group, extracting $368,400 from SkyLink) with insider treasurer check-cutting (73 fraudulent campaign checks totaling $653,000) funneling both streams into the exact same controlled Capital Bank and PNC Bank accounts.
- **PROOF:** United States v. Miller (E.D. Va. Mar. 8, 2018) (citing United States v. Wallis statement of facts: $368,400 from SkyLink to fake firms Federal Legal Associates and The Straile Group plus $653,000 across 73 checks into the same Capital Bank and PNC Bank accounts) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-077` — fraud_forfeiture_asset_tracing (`PRIMARY`)
- **DON'T:** DO NOT seize a fraud defendant's assets pretrial under tainted-proceeds forfeiture without probable cause tracing those specific assets to the fraud.
- **WHEN:** During asset-restraint and seizure proceedings in mail/wire fraud, identity-theft, and money-laundering conspiracy prosecutions.
- **WHY:** Pretrial seizure requires probable cause that the seized property will ultimately be proved forfeitable at trial as tainted proceeds rather than untainted substitute assets, creating a dispositive pretrial challenge if tracing fails.
- **PROOF:** United States v. Miller (E.D. Va. Mar. 8, 2018) (litigating whether government improperly seized assets without probable cause they will be proved at trial to be forfeitable as tainted rather than substitute assets) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-078` — platform_group_mailer_spoofing (`PRIMARY`)
- **DON'T:** NEVER infer sender legitimacy or platform endorsement solely because an email originates from a major social network's authentic domain.
- **WHEN:** When unsolicited commercial or lure emails arrive via a social platform's group-messaging relay carrying the platform's real domain.
- **WHY:** Attackers register fictitiously named senders inside platform group-mailers (such as LinkedIn groups) to dispatch unauthorized spam bearing the authentic linkedin.com domain, bypassing domain checks while funneling clicks through external affiliate domains.
- **PROOF:** Silverstein v. Keynetics Inc. (N.D. Cal. June 27, 2016), FAC ¶¶ 4, 30, 42 (fictitiously named senders used LinkedIn group email system to send unauthorized spam from linkedin.com domain) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-079` — anti_spam_state_law_preemption (`PRIMARY`)
- **DON'T:** DO NOT rely on state unsolicited-commercial-email statutes to sue affiliate link-routing intermediaries over platform-spoofed spam campaigns.
- **WHEN:** When private plaintiffs file state-law anti-spam actions targeting domain-abusing group-mailer emails and downstream affiliate networks.
- **WHY:** Federal law preempts state-level restrictions on unsolicited commercial email, leading federal courts to grant Rule 12(b)(6) dismissal of state statutory claims against affiliate domains and link-routing operators.
- **PROOF:** Silverstein v. Keynetics Inc. (N.D. Cal. June 27, 2016) (granting Rule 12(b)(6) and 12(b)(2) dismissal of California unsolicited commercial email claims as preempted by federal law) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-080` — web_lead_spoofing (`PRIMARY`)
- **DON'T:** NEVER treat a prospect inquiry delivered through a legitimate real-estate marketing portal as identity-verified when accepting check payments.
- **WHEN:** When receiving inbound buyer or client leads relayed via a third-party platform mailer (e.g., Point2 Real Estate prospect emails) using unverified webmail addresses.
- **WHY:** Fraudsters submit fake inquiries through legitimate SaaS lead-routing portals so the resulting notification arrives inside a trusted vendor email wrapper, inducing the recipient to accept a counterfeit $30,000 check.
- **PROOF:** American Dream Team, Inc. v. Citizens State Bank, No. 12-14-00117-CV (Tex. App.—Tyler Dec. 30, 2015) (Point2 Real Estate system-wide prospect email from "Mr. Yang Hua Lopez" at yanghl@informaticos.com preceding a $30,000 counterfeit check). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-081` — counterfeit_check_provisional_credit (`PRIMARY`)
- **DON'T:** NEVER release funds, services, or settlement value against a deposited check solely because the depository bank posted provisional credit.
- **WHEN:** When a remote real-estate or commercial prospect pays by check and the depository bank extends immediate provisional credit prior to final clearing.
- **WHY:** Provisional credit is revocable until final settlement; once the check is returned as counterfeit, the depository bank charges back the full $30,000.00 against the depositor's account, shifting the loss onto the depositor.
- **PROOF:** American Dream Team, Inc. v. Citizens State Bank, No. 12-14-00117-CV (Tex. App.—Tyler Dec. 30, 2015) (Citizens State Bank charged back $30,000.00 provisional credit extended on a counterfeit check). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-082` — chargeback_litigation_liability (`PRIMARY`)
- **DON'T:** DO NOT sue your depository bank to block or recover a counterfeit-check provisional-credit chargeback without concrete breach evidence.
- **WHEN:** When a business account suffers a bank chargeback on a counterfeit check received from a social-engineered prospect and considers suing the bank for improper chargeback.
- **WHY:** Appellate precedent affirms traditional and no-evidence summary judgment plus a take-nothing judgment for the depository bank and awards the bank's attorney's fees against the depositor, compounding the original $30,000 loss.
- **PROOF:** American Dream Team, Inc. v. Citizens State Bank, No. 12-14-00117-CV (Tex. App.—Tyler Dec. 30, 2015) (trial court granted traditional and no-evidence summary judgment, take-nothing judgment, and attorney's fees to Citizens State Bank; affirmed). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-083` — auction_off_platform_wire (`PRIMARY`)
- **DON'T:** NEVER pay an eBay or internet-auction seller via Western Union or irreversible cash-pickup remittance instead of platform-protected payment rails.
- **WHEN:** When purchasing goods from a seller on eBay or other internet auction sites who requests or accepts payment via Western Union.
- **WHY:** Settling auction purchases over Western Union bypasses platform buyer protections and allows cross-border confidence schemers to collect cash irreversibly while shipping zero goods, sustaining fraud operations at low cost.
- **PROOF:** United States v. Aslan, 644 F.3d 526 (7th Cir. 2011) (Romania-based schemers posed as sellers on eBay and internet auction sites for 2.5 years, accepted Western Union payments, and delivered zero goods). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-084` — domestic_money_mule_layering (`PRIMARY`)
- **DON'T:** DO NOT treat a domestic U.S. pickup location on a Western Union transfer as assurance that the ultimate seller or counterparty is domestic.
- **WHEN:** When evaluating counterparty geography or tracing payment flows where a Western Union recipient collects funds in a U.S. city such as Chicago.
- **WHY:** Overseas confidence rings (e.g., based in Romania) use local domestic co-schemers as money-mule collectors who pick up Western Union payouts at domestic branches, keep a percentage cut, and remit the balance abroad.
- **PROOF:** United States v. Aslan, 644 F.3d 526 (7th Cir. 2011) (Chicago-area co-schemers collected Western Union transfers locally, retained a percentage cut, and remitted the balance to co-conspirators in Romania). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-109` — pii_disclosure_linkage (`PRIMARY`)
- **DON'T:** NEVER disclose employees' full birth months and days in bulk open-records releases alongside names, job titles, salaries, and counties.
- **WHEN:** When fulfilling Right-to-Know or FOIA requests for large public-employee payroll and HR rosters where common names appear repeatedly.
- **WHY:** Full birth dates serve as a unique disambiguating identifier for employees with common names, enabling external actors to correlate employee rosters against campaign finance, property tax, and criminal-history computer databases; redacting month and day to birth year only preserves public oversight while preventing cross-database identity linkage.
- **PROOF:** Governor's Office of Administration v. Purcell (Pa. Commw. Ct., reversing OOR disclosure of month and day of birth for nearly 70,000 state employees under 65 P.S. § 67.708(b)(1)(ii)) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-110` — physical_backup_media_exposure (`PRIMARY`)
- **DON'T:** NEVER permit employees to transport or store bulk archival backup tapes containing PII and medical records in unattended personal vehicles.
- **WHEN:** When handling off-site backup media holding regulated beneficiary PII and health records for large populations (such as 4.7 million TRICARE military members and families).
- **WHY:** Opportunistic vehicle break-ins in parking garages targeting consumer items like a car's GPS unit and stereo simultaneously compromise co-located backup tapes, causing mass physical exposure of millions of sensitive records and triggering consolidated multi-district data-breach litigation.
- **PROOF:** In Re: Science Applications International Corp. (SAIC) Backup Tape Data Theft Litigation, Misc. Action No. 12-347 (JEB), MDL No. 2360 (D.D.C.) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-111` — identity_theft_charging_unit (`PRIMARY`)
- **DON'T:** NEVER split repeated fraudulent uses of a single stolen payment card obtained in one course of conduct into multiple RCW 9.35.020(1) identity theft counts.
- **WHEN:** When charging a defendant under Washington RCW 9.35.020(1) who unlawfully obtained one victim's credit card and made four separate purchases with it at a retail store.
- **WHY:** The statutory unit of prosecution under RCW 9.35.020(1) is a single course of proscribed conduct—obtaining, possessing, using, or transferring the victim's financial information with criminal intent—not each discrete transaction; multiplying identity theft counts per card use violates constitutional double jeopardy and forces appellate reversal.
- **PROOF:** State v. Leyda (Wash. Sup. Ct., Alexander, C.J., reversing 3 of 4 second-degree identity theft counts under RCW 9.35.020 while affirming third-degree theft counts) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-112` — aggravated_identity_theft_specificity (`PRIMARY`)
- **DON'T:** NEVER prosecute 18 U.S.C. § 1028A(a)(1) aggravated identity theft solely on a fake ID and counterfeit checks bearing a common name shared by real people.
- **WHEN:** When charging check-and-refund fraud where the defendant fabricated a driver's license and counterfeit checks under a real-sounding common name without accurate SSN, DOB, or address data.
- **WHY:** Section 1028A(a)(1) requires using a means of identification of a specific real person; merely using a common name like "Marcus Jackson" that happens to belong to real individuals without coupling it to sufficient correct distinguishing information fails the statutory element and causes reversal on appeal.
- **PROOF:** United States v. Mitchell, 518 F.3d 230 (4th Cir. 2008) (reversing § 1028A(a)(1) conviction where defendant used false ID and counterfeit checks in the name "Marcus Jackson") ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-113` — security_product_third_party_patching (`PRIMARY`)
- **DON'T:** NEVER ship security products marketed as protection against phishing, identity theft, and hackers while leaving third-party source code unpatched inside core parsing engines.
- **WHEN:** When distributing consumer and enterprise endpoint security suites (such as Norton and Enterprise antivirus lines) that embed third-party libraries in privileged file-decomposer components.
- **WHY:** Unpatched defects in core decomposer engines expose the entire host operating system rather than protecting it, and combining critical parser vulnerabilities documented by external security researchers with broad anti-phishing and identity-theft marketing claims triggers multi-statute false advertising, warranty, and unfair-competition class-action exposure.
- **PROOF:** Beyer v. Symantec Corp. (N.D. Cal., Judge Edward M. Chen, citing Google Project Zero vulnerability report on Symantec's AntiVirus Decomposer Engine) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-114` — pii_nonconsensual_use_proof (`PRIMARY`)
- **DON'T:** NEVER rely on grand theft or elder theft convictions to sustain California Penal Code § 530.5(a) identity theft counts without proving non-consensual PII misuse.
- **WHEN:** When prosecuting complex multi-victim financial and elder fraud schemes under California Penal Code § 530.5(a) alongside theft and money-laundering counts.
- **WHY:** Even when evidence overwhelmingly establishes felony grand theft and elder theft, § 530.5(a) strictly requires proof that the defendant used the victims' personal identifying information for an unlawful purpose without their consent; failing to establish non-consensual PII use results in appellate reversal of the identity theft convictions.
- **PROOF:** People v. Lee, Case No. A145038 (Cal. Ct. App. 1st Dist. Apr. 4, 2017) (reversing § 530.5(a) identity theft counts despite affirming bulk of 77-felony judgment) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-115` — kyc_deceased_identity_verification (`PRIMARY`)
- **DON'T:** NEVER open checking accounts or release funds on large external checks using only SSN verification documents and state ID cards without deceased-status checks.
- **WHEN:** When onboarding new retail banking customers presenting high-value counterfeit or external checks (e.g., $48,039.16 and $68,920.78) backed by valid-looking SSN and state ID papers.
- **WHY:** An imposter who obtains a deceased relative's authentic SSN verification document and state ID card—even 17 years after the victim's death—can pass document-only KYC checks at multiple banks and draw down nearly $65,000 in cash and retail purchases before counterfeit check instruments are flagged.
- **PROOF:** United States v. LaFaive, 618 F.3d 613 (7th Cir. 2010) (defendant opened accounts at Star Financial and Fifth Third Bank using identity of sister who died in 1990 and withdrew ~$65,000) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-116` — deceased_identity_theft_liability (`PRIMARY`)
- **DON'T:** NEVER assume that impersonating a deceased individual shields a fraudster from federal aggravated identity theft liability under 18 U.S.C. § 1028A.
- **WHEN:** When assessing federal criminal liability under 18 U.S.C. § 1028A for bank fraud executed using a deceased person's SSN and state identification card.
- **WHY:** Opening fraudulent checking accounts and passing counterfeit checks in the name of a deceased person still constitutes both bank fraud and aggravated identity theft under § 1028A, as confirmed by the Seventh Circuit's affirmance of both the § 1028A conviction and sentence.
- **PROOF:** United States v. LaFaive, 618 F.3d 613 (7th Cir. 2010) (affirming § 1028A conviction and sentence where defendant assumed identity of sister Phyllis Click, who died in 1990) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-117` — identity_theft_mens_rea (`PRIMARY`)
- **DON'T:** NEVER treat 18 U.S.C. § 1028A(a)(1) aggravated identity theft as strict-liability when a defendant uses counterfeit ID numbers without proof they knew a real person owned them.
- **WHEN:** When prosecuting § 1028A(a)(1) cases where a defendant submitted counterfeit Social Security or alien registration cards combining their own name with another person's ID number.
- **WHY:** As a matter of ordinary English grammar, the statutory mens rea "knowingly" modifies "of another person," so proving only that the fabricated ID numbers happened to belong to real individuals without proving the defendant actually knew they belonged to another person defeats the mandatory 2-year consecutive sentence.
- **PROOF:** Flores-Figueroa v. United States, No. 08-108 (U.S. Supreme Court, May 4, 2009) (reversing Eighth Circuit where defendant used own name with others' SSN/alien registration numbers) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-118` — phishing_mail_server_relay (`PRIMARY`)
- **DON'T:** NEVER leave organizational mail-processing accounts protected by single-factor credentials vulnerable to phishing or omit multi-year outbound relay anomaly monitoring.
- **WHEN:** When operating institutional email infrastructure whose personnel (such as a U.S. Postmaster) have credentials reaching servers that process organizational email traffic.
- **WHY:** Harvesting a single Postmaster's username and password via a phishing email gave attackers persistent access to U.S. Postal Service mail-processing servers, allowing fraudulent emails to be dispatched from official Postal Service accounts for roughly three and a half years (November 2013 to April 2017).
- **PROOF:** United States v. Iyamu (D. Minn. 2018, Superseding Indictment Docket No. 50: Nov 2013 phishing of Minnesota U.S. Postmaster led to USPS email server abuse through Apr 2017) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-119` — compromised_account_phishing_chain (`PRIMARY`)
- **DON'T:** NEVER treat a phished user credential as passive data loss without auditing and locking outbound email activity from the compromised account.
- **WHEN:** When responding to credential-harvesting phishing incidents in which recipients submitted usernames and passwords to fraudulent lures.
- **WHY:** Fraud rings systematically log into compromised victims' real mailboxes using harvested credentials and send follow-on BEC and fraud lures directly from those trusted accounts, turning every unrevoked phished account into a self-propagating outbound fraud relay.
- **PROOF:** United States v. Iyamu (D. Minn. 2018, Superseding Indictment ¶¶ 2, 5: phished usernames/passwords used from 2012–2017 to access mailboxes and email prospective fraud victims) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-120` — identity_theft_double_jeopardy (`PRIMARY`)
- **DON'T:** NEVER expect convictions under both 18 U.S.C. § 1028(a)(7) and 18 U.S.C. § 1028A to both survive to judgment for the same identity-theft conduct.
- **WHEN:** Charging or modeling federal criminal liability across identity theft (§ 1028(a)(7)), access device fraud (§ 1029(a)(3)), and aggravated identity theft (§ 1028A).
- **WHY:** Even after a jury convicts on all three counts, entering judgment on both general identity theft (§ 1028(a)(7)) and aggravated identity theft (§ 1028A) triggers double-jeopardy dismissal of the § 1028(a)(7) count, leaving judgment only on access device fraud (§ 1029(a)(3)) and § 1028A.
- **PROOF:** United States v. Jai Devon Lee, No. 16-11007 (11th Cir. July 18, 2018) (post-conviction dismissal of 18 U.S.C. § 1028(a)(7) count on double-jeopardy grounds while entering judgment on § 1029(a)(3) and § 1028A for 101 months imprisonment). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-121` — data_breach_standing_litigation (`PRIMARY`)
- **DON'T:** DO NOT sequence class consolidation or Rule 12(b)(6)/Rule 23(d)(1)(D) motions ahead of resolving a Rule 12(b)(1) standing challenge in PII breach litigation.
- **WHEN:** When overlapping putative class actions over stolen personally identifiable information (PII) face parallel Rule 12(b)(1) jurisdictional challenges and consolidation motions.
- **WHY:** Subject-matter jurisdiction is threshold and dispositive: plaintiffs bear the burden of establishing standing against both facial and factual Rule 12(b)(1) challenges, and granting a Rule 12(b)(1) dismissal immediately moots all pending Rule 12(b)(6), Rule 12(f), Rule 23(d)(1)(D), and consolidation motions.
- **PROOF:** Hutton v. Nat'l Bd. of Exam'rs in Optometry, Inc., Nos. 16-3025, 16-3146 (D. Md.) (granting NBEO's Rule 12(b)(1) motions to dismiss optometry-exam PII breach claims for lack of standing and mooting Rule 12(b)(6), 12(f), 23(d)(1)(D), and consolidation motions). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-122` — wire_fraud_victim_negligence (`PRIMARY`)
- **DON'T:** NEVER rely on victim or counterparty negligence in verifying false representations as a defense to federal wire fraud or mortgage fraud.
- **WHEN:** Defending or assessing criminal liability for wire fraud or mortgage fraud where the defrauded lender failed to perform basic due diligence.
- **WHY:** Under Ninth Circuit precedent, victim negligence is legally not a defense to wire fraud, rendering evidence of an individual lender's negligent verification or underwriting inadmissible at trial to excuse fraudulent misrepresentations.
- **PROOF:** United States v. Nicholas Lindsey, No. 14-10004 (9th Cir. Feb. 27, 2017) (holding negligence is not a defense to wire fraud and evidence of lender negligence is inadmissible as a defense to mortgage fraud). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-123` — wire_fraud_intentional_disregard (`PRIMARY`)
- **DON'T:** DO NOT assume a counterparty's intentional disregard of contradictory information negates criminal liability for wire fraud or mortgage fraud.
- **WHEN:** Evaluating or litigating wire fraud charges where the target institution deliberately ignored red-flag information during transaction approval.
- **WHY:** Even when a defrauded lender goes beyond negligence and intentionally disregards relevant information, that intentional disregard is not a defense to wire fraud, and courts exclude evidence of individual lender intentional disregard as inadmissible.
- **PROOF:** United States v. Nicholas Lindsey, No. 14-10004 (9th Cir. Feb. 27, 2017) (holding intentional disregard of relevant information is not a defense to wire fraud and evidence of intentional disregard by lenders is inadmissible). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-124` — wire_fraud_materiality_evidence (`PRIMARY`)
- **DON'T:** NEVER use an individual victim's or specific lender's actual verification behavior to try to disprove the materiality of a fraudulent statement.
- **WHEN:** Contesting the materiality element in a federal wire fraud or mortgage fraud prosecution based on how the specific recipient handled the misrepresentation.
- **WHY:** Because wire fraud materiality is judged objectively rather than by a particular victim's actual reliance or laxity, evidence of individual lender behavior is legally inadmissible to disprove that a false representation was material.
- **PROOF:** United States v. Nicholas Lindsey, No. 14-10004 (9th Cir. Feb. 27, 2017) (holding evidence of individual lender behavior is not admissible to disprove materiality). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-125` — wire_fraud_industry_standards (`PRIMARY`)
- **DON'T:** DO NOT equate inadmissible individual-victim behavior with general industry standards when evaluating or excluding materiality evidence in wire fraud.
- **WHEN:** Assessing or litigating materiality in wire fraud or mortgage fraud where industry-wide underwriting or verification norms bear on objective influence.
- **WHY:** While individual lender behavior is inadmissible to disprove materiality, general lending standards across the industry are admissible to disprove materiality, so conflating the two improperly bars valid objective materiality evidence or admits barred victim-specific conduct.
- **PROOF:** United States v. Nicholas Lindsey, No. 14-10004 (9th Cir. Feb. 27, 2017) (distinguishing inadmissible individual lender behavior from admissible evidence of general lending standards in the mortgage industry on materiality). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-126` — ponzi_clawback_liability (`PRIMARY`)
- **DON'T:** NEVER assume that good-faith lack of knowledge of a Ponzi scheme shields excess payouts from regulatory or receiver clawback.
- **WHEN:** Receiving distributions from an investment advisor or broker-dealer scheme that exceed the original cash principal invested.
- **WHY:** State securities regulators and court-appointed receivers can maintain actions against even innocent Ponzi victims under uniform securities statutes to disgorge unreasonable profits above principal, leaving recipients liable to repay withdrawn gains subject only to equitable setoffs.
- **PROOF:** Oklahoma Department of Securities ex rel. Faught v. Blair (Okla. Sup. Ct.) — holding the Oklahoma Department of Securities and court-appointed receivers may sue innocent victims of Marsha Schubert's $200M+ Ponzi scheme to recover unreasonable profits above principal ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-127` — broker_account_segregation (`PRIMARY`)
- **DON'T:** NEVER treat a registered broker-dealer affiliation or partial genuine brokerage deposits as proof that split-routed funds are being traded.
- **WHEN:** Sending investment capital to a registered agent who splits deposits between an investor brokerage account and an agent-controlled business or personal bank account.
- **WHY:** An advisor can deposit a fraction of client money into legitimate brokerage accounts to maintain surface credibility while diverting the rest into personal or d/b/a bank accounts where zero trades are executed and verbal statements fabricate options or day-trading balances.
- **PROOF:** Oklahoma Department of Securities ex rel. Faught v. Blair (Okla. Sup. Ct.) — Marsha Schubert acted as a registered agent of registered broker-dealers while splitting investor funds (such as the Youngs' deposits) between brokerage accounts and Schubert & Associates / personal bank accounts (1999–2004) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-128` — charitable_gift_clawback (`PRIMARY`)
- **DON'T:** NEVER assume charitable donations or gifts from a donor are immune from receivership recovery if funded by Ponzi proceeds.
- **WHEN:** A school, nonprofit, or third-party donee accepts monetary gifts from an individual or limited partnership later placed into SEC/CFTC receivership.
- **WHY:** Because Ponzi operators fund distributions and personal gifts using later investors' capital rather than genuine investment earnings, equity receivers can pursue clawback actions against donees for gift transfers and survive motions to dismiss.
- **PROOF:** Hecht v. Malvern Preparatory School, 716 F. Supp. 2d 395 (E.D. Pa. 2010) — denying Malvern Preparatory School's motion to dismiss the Receiver's suit seeking Ponzi proceeds donated as gifts from Joseph Forte, L.P. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-129` — ponzi_capital_accounting (`PRIMARY`)
- **DON'T:** DO NOT rely on reported portfolio valuations or early cash-out payouts to infer solvency in high-yield private limited partnerships.
- **WHEN:** Evaluating an investment partnership reporting steady 18% to 38%+ annual returns and rising net asset values over multiple years.
- **WHY:** Fabricated account valuations ($154M reported vs. $78.6M cash raised) conceal principal depletion: early net winners extract principal and fake profits purely from incoming cash, leaving the majority of later investors with unrecoverable principal losses.
- **PROOF:** Hecht v. Malvern Preparatory School, 716 F. Supp. 2d 395 (E.D. Pa. 2010) — Joseph Forte, L.P. (1995–2008) solicited $78.6M from 125 investors and reported >$154M value; 41 net winners extracted $22.2M principal + $8.6M profits while 84 investors lost $34.8M ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-130` — fraud_commission_clawback (`PRIMARY`)
- **DON'T:** NEVER assume sales commissions earned as an employee are safe from receiver recovery when the employer's sole cash flow is Ponzi fundraising.
- **WHEN:** Receiving sales commissions from cold-calling or marketing private placements whose issuer lacks legitimate operating cash flow.
- **WHY:** When an issuer's only cash flow comes from defrauded investors solicited via misleading private placement memoranda and brochures, a court-appointed receiver can sue sales employees to recover paid commissions and defeat Rule 12(c) dismissal on the pleadings.
- **PROOF:** Cobalt Multifamily Investors I, LLC v. Arden (S.D.N.Y.) — denying in part sales employee Brett Stone's Rule 12(c) motion for judgment on the pleadings against Receiver's commission clawback suit (related to SEC v. Cobalt Multifamily Investors I, Inc., 06-CV-2360, and United States v. Shapiro, 06-CR-357) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-132` — bank_fraud_monitoring_gaps (`PRIMARY`)
- **DON'T:** DO NOT rely on a recipient bank's internal overdraft or fraud-department escalation to halt or bounce an incoming wire transfer in real time.
- **WHEN:** Wiring funds to a counterparty checking account that has experienced repeated overdrafts, bounced checks, or internal bank fraud review.
- **WHY:** Internal bank escalations—such as a Kite Division ruling out check kiting as "something fishy" and referring the account to a Fraud Department—lag behind automated wire settlement, allowing six-figure incoming wires to land in deeply overdrawn fraud accounts days after bounced checks.
- **PROOF:** Schenkel v. Flaster (3d Cir.) — Heart Tech's Fleet Bank checking account went >$500,000 into the red on Sept 9, 1997 from bounced personal checks, was flagged "something fishy" by the Kite Division and forwarded to the Fraud Department, yet still received Schenkel's $450,000 wire on Sept 12 ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-133` — prime_broker_fraudulent_transfer (`PRIMARY`)
- **DON'T:** NEVER treat margin payments into a hedge fund's prime-brokerage account as insulated from bankruptcy fraudulent-transfer avoidance.
- **WHEN:** Serving as prime broker or margin counterparty to a fund concealing large trading losses while raising new investor capital.
- **WHY:** A bankruptcy trustee can target margin deposits from a loss-hiding fund as transfers made with actual intent to hinder, delay, or defraud creditors under 11 U.S.C. § 548(a)(1)(A) and pursue the prime broker as an "initial transferee" under § 550(a) if good faith is not established.
- **PROOF:** Gredd v. Bear, Stearns Securities Corp. (In re Manhattan Investment Fund Ltd.), 310 B.R. 500 (Bankr. S.D.N.Y. 2002) & Bear, Stearns Securities Corp. v. Gredd, No. 07 Civ. 2511 (S.D.N.Y. Dec. 17, 2007) — $141.4M margin transfers survived dismissal and drew summary judgment in 359 B.R. 510 (aff'd in part, rev'd in part) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-134` — hedge_fund_nav_fraud (`PRIMARY`)
- **DON'T:** DO NOT rely on manager-reported profitability from an offshore single-strategy hedge fund without independent prime-brokerage position reconciliation.
- **WHEN:** Auditing or investing in an offshore hedge fund pursuing concentrated directional bets (e.g., shorting rising equities) while soliciting new subscriptions.
- **WHY:** A sole manager controlling an investment advisor entity can hide hundreds of millions in realized trading losses ($394M) from brokers, auditors, and service providers by issuing false profitability reports to attract fresh inflows, converting the fund into a cross-border Ponzi insolvency.
- **PROOF:** Gredd v. Bear, Stearns Securities Corp. (In re Manhattan Investment Fund Ltd.), 310 B.R. 500 (Bankr. S.D.N.Y. 2002) & Bear, Stearns Securities Corp. v. Gredd, No. 07 Civ. 2511 (S.D.N.Y. 2007) — Michael Berger concealed $394M in tech short-selling losses (1996–2000) from auditors, brokers, and service providers ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-135` — gambling_proceeds_avoidance (`PRIMARY`)
- **DON'T:** NEVER accept large wagers or debt settlements from distressed fiduciary or Ponzi operators assuming casino gaming value defeats trustee avoidance.
- **WHEN:** A casino or gaming counterparty receives funds from an insolvent debtor who later enters involuntary bankruptcy after embezzling or kiting checks.
- **WHY:** Bankruptcy trustees can avoid both preferential transfers (11 U.S.C. § 547) and fraudulent transfers (§ 548(a)(1)), alongside state gambling-debt recovery statutes, to claw back embezzled or Ponzi funds gambled in a debtor's attempt to win back solvency.
- **PROOF:** Harrah's Tunica Corp. v. William S. Meeks (In re Murray F. Armstrong), Nos. 01-1949/2011 (8th Cir. May 29, 2002) — affirming avoidance of transfers from Ponzi/check-kiting attorney Armstrong to Harrah's under 11 U.S.C. §§ 547, 548(a)(1), and Ark. Code § 16-118-103 ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-136` — bankruptcy_ponzi_avoidance (`PRIMARY`)
- **DON'T:** DO NOT expect to defeat a Ponzi trustee's fraudulent-transfer clawback at trial when transfers occurred during an established Ponzi scheme.
- **WHEN:** A Chapter 11 or bankruptcy trustee moves for summary judgment under 11 U.S.C. § 548(a) and state fraudulent-transfer law against Ponzi transfer recipients.
- **WHY:** Courts resolve fraudulent-transfer avoidance of Ponzi-era transfers on summary judgment without reaching a jury trial, enabling bankruptcy estates to enforce parallel federal and state clawback statutes directly against transferees.
- **PROOF:** Johnson v. Neilson (In re Reed E. Slatkin), No. 06-56334 (9th Cir. May 6, 2008) — affirming summary judgment avoiding transfers made during Slatkin's Ponzi scheme under 11 U.S.C. § 548(a) and Cal. Civ. Code § 3439.04(a) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-137` — tax_evasion_money_laundering (`PRIMARY`)
- **DON'T:** NEVER assume retained unpaid tax liabilities fall outside federal international money-laundering statutes simply because no external cash was newly stolen.
- **WHEN:** Unpaid tax obligations are unlawfully disguised and retained through false tax returns filed via U.S. mail and moved across borders.
- **WHY:** Unpaid taxes disguised and retained by mailing false tax returns legally qualify as "proceeds" of mail fraud under 18 U.S.C. § 1956(a)(2), exposing cross-border transfers of retained revenue to federal international money-laundering prosecution.
- **PROOF:** United States v. Yusuf, 536 F.3d 178 (3d Cir. 2008) — vacating District Court pretrial dismissal and holding unpaid taxes unlawfully disguised and retained via mailed false returns are "proceeds" of mail fraud under 18 U.S.C. § 1956(a)(2) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-138` — fiduciary_signatory_abuse (`PRIMARY`)
- **DON'T:** NEVER grant an investment advisor unrestricted signatory authority over client accounts without independent dual-control transfer verification.
- **WHEN:** A wealth advisor manages affluent clients' financial affairs with direct signatory authority over client bank or investment accounts.
- **WHY:** Unchecked signatory authority lets a fiduciary execute unauthorized transfers straight into personal accounts and channel client capital into risky private businesses (e.g., hospitality lounges) in which the advisor and close associates hold undisclosed material stakes.
- **PROOF:** Geltzer v. Barish (In re Geltzer) (Bankr. S.D.N.Y.) — Kenneth Ira Starr pleaded guilty after abusing client signatory power to make unauthorized personal transfers and induce investments in risky ventures where he, his wife, and associates held material interests ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-139` — offshore_asset_forfeiture (`PRIMARY`)
- **DON'T:** NEVER assume dispersing fraud or bribery proceeds across multiple foreign secrecy jurisdictions prevents U.S. federal in rem civil forfeiture.
- **WHEN:** Proceeds of extortion, bribery, embezzlement, or fraud are scattered across bank accounts in foreign offshore jurisdictions.
- **WHY:** U.S. authorities can prosecute long-running federal in rem civil forfeiture proceedings targeting >$250M held across Guernsey, Liechtenstein, Lithuania, Switzerland, and Antigua and Barbuda, and pleading-stage extraterritoriality challenges only partially narrow rather than bar the action.
- **PROOF:** United States v. All Assets Held at Bank Julius, Baer & Co., 251 F.Supp.3d 82 (D.D.C. 2017) & Civil Action No. 04-0798 (PLF) — in rem forfeiture action over >$250M across Guernsey, Liechtenstein, Lithuania, Switzerland, and Antigua and Barbuda (granting in part and denying in part partial judgment on the pleadings) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-140` — legal_gatekeeper_liability (`PRIMARY`)
- **DON'T:** NEVER draft private placement memoranda or act as escrow agent for a securities issuer without verifying principals for criminal convictions and SEC bars.
- **WHEN:** When providing outside legal drafting or escrow services for a Regulation D private securities offering.
- **WHY:** Omissions of principals' criminal histories and SEC industry bars alongside false PPM representations expose counsel and escrow agents to aiding-and-abetting fraud, breach of fiduciary duty, conversion, and state securities claims (N.J. Stat. Ann. § 49:3-71(a)) that survive prediscovery CPLR 3016(b) dismissal.
- **PROOF:** Oster v. Kirschner (Cobalt Multifamily $22M Ponzi scheme; Lum law firm and partner Chapman denied prediscovery dismissal under CPLR 3016(b)). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-141` — private_placement_due_diligence (`PRIMARY`)
- **DON'T:** DO NOT rely on Regulation D accredited-investor representations in a Private Placement Memorandum as evidence of offering legitimacy.
- **WHEN:** When evaluating private securities solicitations supported by issuer-drafted Private Placement Memoranda (PPMs).
- **WHY:** Fraudulent operators embed formal 17 CFR 230.501 Regulation D subscriber restrictions into PPMs as a veneer of compliance while concealing SEC bars and criminal convictions of prime movers, resulting in total investor capital loss ($1.9M for plaintiffs within $22M total losses).
- **PROOF:** Oster v. Kirschner ($1.9M invested on false Reg D accredited-investor PPM statements in the $22M Cobalt Multifamily Ponzi collapse). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-142` — prime_bank_note_fraud (`PRIMARY`)
- **DON'T:** NEVER invest in "prime bank note" programs promising 2% to 5% monthly returns while claiming funds stay risk-free in your own account.
- **WHEN:** When approached by intermediaries pitching discounted international bank paper resold to wholesale banks.
- **WHY:** Discounted prime-bank-note trading with guaranteed 2%–5% monthly yields and zero-risk account retention is a fabricated instrument; the promoter uses a corporate vehicle to induce transfers that are diverted rather than held safely, triggering wire fraud and money laundering losses.
- **PROOF:** United States v. Rude (North Pacific Investments, Inc. "prime bank note" scheme soliciting $10M from Unity House, Inc.; wire fraud and money laundering convictions affirmed). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-143` — institutional_treasury_gatekeeping (`PRIMARY`)
- **DON'T:** DO NOT let a deal promoter substitute a foreign bank letter of credit or offshore account after a domestic bank declines to issue one.
- **WHEN:** When an institutional treasury or non-profit fund faces a domestic bank's refusal to underwrite a letter of credit for a proposed investment.
- **WHY:** A domestic bank's refusal (such as Bank of America declining) signals unbankable deal structure; allowing the promoter to arrange an offshore European letter of credit and foreign account (Credit Suisse, Geneva) under a signed agreement hands control of treasury funds ($10M) to the fraudster.
- **PROOF:** United States v. Rude (Unity House $50M non-profit agreed to invest $10M; after Bank of America declined a letter of credit, NPI principal Stafford Mew proposed a European LC and Credit Suisse Geneva account). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-144` — foreclosure_rescue_straw_buying (`PRIMARY`)
- **DON'T:** NEVER transfer home title to a "foreclosure rescue" investor under a rent-to-repurchase pitch without a disclosed sale price and verified buyer underwriting.
- **WHEN:** When equity-holding homeowners behind on mortgage payments are solicited by distressed-property management firms.
- **WHY:** Operators pay straw buyers ($10,000 kickbacks) to sign falsified mortgage applications, omit the sale price from the homeowner, skim the spread between the new loan and retired mortgage (nearly 25% of the new loan in one deal), and cause predictable straw-buyer defaults and foreclosure.
- **PROOF:** United States v. Simmons (7th Cir., *849; Unity Management & Development Corp. 2004–2006 home-equity stripping scheme; 78-month sentence for wire fraud under 18 U.S.C. § 1343). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-145` — bankruptcy_automatic_stay_abuse (`PRIMARY`)
- **DON'T:** DO NOT prepare or file skeletal bankruptcy petitions merely to trigger the 11 U.S.C. § 362 automatic stay with no intent to prosecute the case.
- **WHEN:** When advising or charging fees to distressed homeowners seeking to stall active residential foreclosure suits.
- **WHY:** Filing sham skeletal petitions solely to invoke the § 362 automatic stay converts bankruptcy court process into an abusive foreclosure-delay tool, exposing the preparer to federal felony convictions for bankruptcy fraud and false records under 18 U.S.C. §§ 157 and 1519.
- **PROOF:** United States v. Simmons (7th Cir., *849; 2007 Unity Management skeletal bankruptcy filings for exorbitant fees convicted under 18 U.S.C. §§ 157 and 1519). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-146` — concealment_money_laundering (`PRIMARY`)
- **DON'T:** DO NOT extract large cash withdrawals from nominal third-party accounts holding fraud proceeds while masking your link to the account holders.
- **WHEN:** When withdrawing or routing investor funds deposited into bank accounts controlled by a Ponzi enterprise.
- **WHY:** Combining large cash withdrawals from fraud-tainted accounts with efforts to hide the operator's association with the account holders directly establishes intent to conceal the ownership and source of unlawful proceeds, sustaining federal concealment money laundering convictions.
- **PROOF:** United States v. Naranjo, 634 F.3d 1198 (11th Cir. 2011) (MRNA Financial, Inc. $2.7M+ Ponzi scheme; three large cash withdrawals and hidden account-holder association affirmed). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-147` — fraud_prosecution_evidentiary_exposure (`PRIMARY`)
- **DON'T:** DO NOT rely on voluminous raw bank records or imprecise victim-loss tallies to defeat summary financial charts or sentencing enhancements.
- **WHEN:** When defending multi-victim Ponzi or investment fraud prosecutions involving complex commingled financial records.
- **WHY:** Courts may admit prosecution summary charts of financial records without violating Fifth Amendment due process or Sixth Amendment confrontation rights, and may apply sentencing guideline enhancements grounded in estimated rather than exact aggregate investor losses.
- **PROOF:** United States v. Naranjo, 634 F.3d 1198 (11th Cir. 2011) (11th Circuit affirmed summary financial evidence admissibility and loss-estimate sentencing enhancements in >100-victim Ponzi case). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-148` — ponzi_investor_clawback_exposure (`PRIMARY`)
- **DON'T:** DO NOT assume "innocent victim" status exempts an investor from Chapter 7 trustee adversary suits seeking to recover Ponzi distributions.
- **WHEN:** When a pooled resource or oil-and-gas investment company collapses into Chapter 7 after paying distributions to earlier investors.
- **WHY:** Chapter 7 trustees file mass adversary clawback complaints against hundreds of investor-recipients (~290 defendants) regardless of claimed innocence, forcing recipients into multi-year litigation, settlements, or proof of judgment-proof status to resolve estate recovery claims.
- **PROOF:** Soulé v. Alliot (In re Tiger Petroleum Co.), 319 B.R. 225 (Bankr. N.D. Okla. 2004) (Trustee sued ~290 investors over nearly four years despite defendants asserting innocent-victim status). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-149` — vendor_preference_clawback_exposure (`PRIMARY`)
- **DON'T:** DO NOT assume small ordinary-course trade payments from an operating division are shielded from Chapter 11 preference suits if the parent ran a Ponzi scheme.
- **WHEN:** When collecting commercial vendor invoices from a business division of an entity that enters Chapter 11 amidst Ponzi allegations.
- **WHY:** Even routine small-dollar disbursements ($1,595 from Aloha Leasing) attract 11 U.S.C. § 547(b) preference clawback actions by the Chapter 11 trustee, forcing trade creditors and suppliers into contested summary judgment litigation over whether § 547(c)(2) ordinary-course defenses apply in a Ponzi scheme.
- **PROOF:** Breeden v. Northeast Binding Systems (In re The Bennett Funding Group, Inc.), 253 B.R. 316 (Bankr. N.D.N.Y. 2000) ($1,595 Aloha Leasing vendor payment litigated under §§ 547(b) and 547(c)(2) with Matsushita and Danka supporting). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-150` — depository_bank_aiding_abetting_risk (`PRIMARY`)
- **DON'T:** NEVER treat Federal Rule of Civil Procedure 12(b)(6) as an automatic shield for a depository bank accused of knowingly assisting a client's fraud.
- **WHEN:** When defrauded investors sue a commercial bank under state aiding-and-abetting and securities statutes for facilitating a depositor's scheme.
- **WHY:** Class-action allegations that bank personnel knowingly assisted a commercial client's $125M scheme can state viable claims for aiding and abetting fraud, conversion, conspiracy, and Cal. Corp. Code §§ 25110, 25401, and 25504.1 sufficient to survive Rule 12(b)(6) dismissal on appeal.
- **PROOF:** Ronald C. Evans v. ZB, N.A., dba California Bank & Trust, No. 18-15094 (9th Cir. June 24, 2019) (reversing and vacating E.D. Cal. Rule 12(b)(6) dismissal in $125M IMG fraud class action). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-151` — commodity_pool_receivership_recovery (`PRIMARY`)
- **DON'T:** DO NOT treat early payouts from a misrepresented commodity futures pool as permanently vested once CFTC enforcement triggers an equity receivership.
- **WHEN:** When a federal court appoints a CFTC-initiated Equity Receiver over a commingled futures fund that paid fictitious profits from new deposits.
- **WHY:** The Equity Receiver assumes all rights and powers of the fraudulent entities and management to bring plenary asset-collection actions against individual investor households to recover distributed funds on behalf of the claimant pool.
- **PROOF:** Johnson v. Studholme, 619 F. Supp. 1347 (D. Colo. 1985) (CFTC No. 81-F-999 Equity Receiver for Chilcott Futures Fund suing Joseph and Renabelle Studholme to collect assets for claimants). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-001` — clickjacking (`ENCYC`)
- **DON'T:** NEVER expose privileged authenticated UI actions inside pages or frames vulnerable to visual UI redressing.
- **WHEN:** Rendering sensitive web controls where an attacker can overlay or misrepresent clickable page elements.
- **WHY:** UI redressing triggers a confused deputy failure where a user's click on a benign element invokes the browser's authority on a hidden target, leaking data or granting unauthorized control.
- **PROOF:** Clickjacking UI-redressing confused-deputy web attacks. ([source](https://en.wikipedia.org/wiki/Clickjacking))

### `FRAUD-002` — email_authentication (`ENCYC`)
- **DON'T:** NEVER treat the displayed sender address in an email as authenticated proof of identity for sensitive requests or attachments.
- **WHEN:** When receiving mail over protocols built without native sender authentication or where anti-spoofing countermeasures are incomplete.
- **WHY:** Attackers forge the sender field so phishing or malware appears to come from a trusted party while replies bounce or route to the impersonated victim.
- **PROOF:** Email spoofing exploiting legacy unauthenticated mail transmission protocols. ([source](https://en.wikipedia.org/wiki/Email_spoofing))

### `FRAUD-003` — idn_homograph (`ENCYC`)
- **DON'T:** NEVER rely on visual character inspection to verify domain authenticity when URLs or hyperlinks can mix Unicode scripts.
- **WHEN:** Evaluating hyperlinks containing Latin-lookalike characters from Cyrillic or Greek scripts or ambiguous pairs (l/I, i/j, 0/O).
- **WHY:** Identically shaped glyphs across Unicode scripts resolve to distinct code points and unrelated domains, routing users who trust visual parity to attacker-controlled infrastructure.
- **PROOF:** IDN homograph (script spoofing) attacks substituting Cyrillic or Greek glyphs such as exаmple.com and bаnk. ([source](https://en.wikipedia.org/wiki/IDN_homograph_attack))

### `FRAUD-004` — ransomware_defense (`ENCYC`)
- **DON'T:** DO NOT assume ransomware infection requires a user to open a malicious email attachment.
- **WHEN:** On networked hosts exposed to wormable vulnerabilities without user-level interaction gates.
- **WHY:** Self-propagating ransomware worms travel directly across machines, bypassing email attachment filtering and user security training.
- **PROOF:** WannaCry ransomware worm propagation. ([source](https://en.wikipedia.org/wiki/Ransomware))

### `FRAUD-005` — ransomware_defense (`ENCYC`)
- **DON'T:** DO NOT pay a ransomware extortion demand before analyzing the malware's encryption implementation and key handling.
- **WHEN:** Immediately after systems report locked files and attackers demand untraceable cryptocurrency or stored-value cards.
- **WHY:** Flawed cryptography, leaked keys, or fake encryption often permit full data recovery without transferring irreversible funds to extortionists.
- **PROOF:** Ransomware decryption recoveries achieved via implementation mistakes, leaked cryptographic keys, or non-encrypting binaries. ([source](https://en.wikipedia.org/wiki/Ransomware))

## Tier A — Empirical Failure Modes & Postmortems (70)

### `FRAUD-045` — spear_phishing_feature_engineering (`PRIMARY`)
- **DON'T:** DO NOT assume adding LinkedIn social-profile features improves ML spear-phishing classifiers over pure email stylometry
- **WHEN:** When training supervised detectors on targeted enterprise emails alongside victim LinkedIn metadata
- **WHY:** On Symantec's dataset of 4,742 targeted and 9,353 non-targeted emails across 14 organizations, combining LinkedIn social features with email stylometry yielded 97.76% accuracy, whereas dropping social features raised accuracy to 98.28%, proving profile features degraded classifier signal.
- **PROOF:** Analyzing Social and Stylometric Features to Identify Spear phishing Emails (arXiv:1406.3692v1) ([source](http://arxiv.org/abs/1406.3692v1))

### `FRAUD-046` — targeted_attack_payload_detection (`PRIMARY`)
- **DON'T:** NEVER gate BEC and spear-phishing detection exclusively on malicious URLs or attachment payloads
- **WHEN:** When defending corporate email gateways against targeted text-based social engineering attacks
- **WHY:** Text-based targeted attacks embed the malicious payload purely inside persuasive prose rather than links or attachments, bypassing payload-centric inspection while vendor disagreement on spear-phishing versus BEC definitions fragments mitigation rules.
- **PROOF:** Targeted Attacks: Redefining Spear Phishing and Business Email Compromise (arXiv:2309.14166v1) ([source](http://arxiv.org/abs/2309.14166v1))

### `FRAUD-047` — social_media_phishing_blacklists (`PRIMARY`)
- **DON'T:** DO NOT rely on public URL blacklists or platform abuse takedowns for zero-hour microblogging phishing defense
- **WHEN:** When protecting users clicking shortened URLs in high-velocity social feeds such as Twitter
- **WHY:** Phishing links propagate rapidly across 200M+ daily tweets using URL shorteners for obfuscation, causing public blacklists and native platform defenses to lag behind zero-hour exposure where real-time classification is required.
- **PROOF:** PhishAri: Automatic Realtime Phishing Detection on Twitter (arXiv:1301.6899v1) ([source](http://arxiv.org/abs/1301.6899v1))

### `FRAUD-048` — microblog_phishing_classification (`PRIMARY`)
- **DON'T:** NEVER transfer email-body text classifiers to 140-character social posts without account-level behavioral features
- **WHEN:** When classifying short obfuscated social media posts containing shortened URLs
- **WHY:** Short microblog posts lack the rich body text of emails and obscure destinations via URL shortening, so classifiers require Twitter-specific account metadata (account age, tweet count, follower-followee ratio) alongside URL features to reach 92.52% accuracy.
- **PROOF:** PhishAri: Automatic Realtime Phishing Detection on Twitter (arXiv:1301.6899v1) ([source](http://arxiv.org/abs/1301.6899v1))

### `FRAUD-049` — bec_legacy_filter_evasion (`PRIMARY`)
- **DON'T:** DO NOT expect traditional spam and bulk-phishing filters to catch tailored Business Email Compromise traffic
- **WHEN:** When defending enterprise inboxes against targeted BEC attacks designed to mimic routine business correspondence
- **WHY:** Modern BEC messages are individually tailored and lack bulk-spam artifacts, causing them to blend into benign corporate traffic and evade traditional spam and signature-based phishing detectors.
- **PROOF:** A Modular and Adaptive System for Business Email Compromise Detection (CAPE production study, arXiv:2308.10776v1) ([source](http://arxiv.org/abs/2308.10776v1))

### `FRAUD-050` — bec_production_ml_architecture (`PRIMARY`)
- **DON'T:** NEVER deploy a single monolithic NLU model as the sole BEC detector in a production email pipeline
- **WHEN:** When operating enterprise BEC detection under limited labeled attack data, operational cost limits, and explainability requirements
- **WHY:** Single models break under sparse BEC training data, inference cost, opaque verdicts, and adaptation needs; production systems like CAPE decompose detection across text, image, metadata, and communication-context models fused via Bayesian domain adaptation.
- **PROOF:** A Modular and Adaptive System for Business Email Compromise Detection (CAPE 2-year production study, arXiv:2308.10776v1) ([source](http://arxiv.org/abs/2308.10776v1))

### `FRAUD-051` — centralized_phishing_blacklist_governance (`PRIMARY`)
- **DON'T:** DO NOT treat centralized crowdsourced phishing blacklists as real-time or tamper-evident single sources of truth
- **WHEN:** When automating block decisions solely from periodic public feeds such as PhishTank, CryptoScamDB, or APWG
- **WHY:** Centralized crowdsourced blacklists rely on periodic manual verification under a single authority, creating update-latency gaps, single points of failure, and opaque curation decisions without auditability.
- **PROOF:** PhishChain: A Decentralized and Transparent System to Blacklist Phishing URLs (arXiv:2202.07882v1) ([source](http://arxiv.org/abs/2202.07882v1))

### `FRAUD-052` — threat_intel_feed_poisoning (`PRIMARY`)
- **DON'T:** NEVER ingest unverified social-media phishing reports directly into automated threat-intelligence blocklists
- **WHEN:** When scraping Twitter or other social platforms as a knowledge base for threat-intelligence systems
- **WHY:** Empirical classification of Twitter phishing reports revealed 22% of reports and 9% of cited URLs were misinformation, meaning unvetted ingestion exposes threat-intelligence pipelines to adversarial data-poisoning campaigns.
- **PROOF:** Cybersecurity Misinformation Detection on Social Media: Case Studies on Phishing Reports and Zoom's Threats (arXiv:2110.12296v3) ([source](http://arxiv.org/abs/2110.12296v3))

### `FRAUD-053` — social_platform_misinfo_variance (`PRIMARY`)
- **DON'T:** DO NOT apply uniform trust weights across social platforms when aggregating user-reported security or privacy threats
- **WHEN:** When monitoring Facebook, Instagram, Reddit, and Twitter for emerging product security threats such as Zoom vulnerabilities
- **WHY:** Misinformation prevalence diverged sharply across platforms—18% of Zoom security/privacy posts on Facebook were misinformation versus 4% on Reddit and 3% on Instagram and Twitter—causing unweighted aggregation to amplify Facebook false-threat noise.
- **PROOF:** Cybersecurity Misinformation Detection on Social Media: Case Studies on Phishing Reports and Zoom's Threats (arXiv:2110.12296v3) ([source](http://arxiv.org/abs/2110.12296v3))

### `FRAUD-054` — security_awareness_training_roi (`PRIMARY`)
- **DON'T:** NEVER rely on compliance-mandated anti-phishing training to measurably lower employee click rates or raise reporting rates
- **WHEN:** When budgeting defensive controls against phishing in operational enterprise environments
- **WHY:** In a large-scale operational reproduction (N = 12,511 at a US fintech firm), training interventions produced no statistically significant effect on click rates (p=0.450) or reporting rates (p=0.417), yielding negligible effect sizes.
- **PROOF:** Anti-Phishing Training (Still) Does Not Work: A Large-Scale Reproduction of Phishing Training Inefficacy Grounded in the NIST Phish Scale (arXiv:2506.19899v3) ([source](http://arxiv.org/abs/2506.19899v3))

### `FRAUD-055` — phishing_simulation_calibration (`PRIMARY`)
- **DON'T:** DO NOT interpret aggregate phishing-simulation click rates without controlling for lure difficulty on the NIST Phish Scale
- **WHEN:** When benchmarking organizational phishing susceptibility across campaigns or measuring risk trends over time
- **WHY:** Click rates more than doubled from 7.0% for easy lures to 15.0% for hard lures in the N = 12,511 study, so uncalibrated simulation metrics manufacture illusory security gains whenever lure difficulty shifts downward.
- **PROOF:** Anti-Phishing Training (Still) Does Not Work: A Large-Scale Reproduction of Phishing Training Inefficacy Grounded in the NIST Phish Scale (arXiv:2506.19899v3) ([source](http://arxiv.org/abs/2506.19899v3))

### `FRAUD-056` — organizational_phishing_inoculation (`PRIMARY`)
- **DON'T:** DO NOT attribute early-report "inoculation" patterns during phishing campaigns to prior employee training programs
- **WHEN:** When evaluating organizational temporal resilience where employee reports precede clicks in live campaigns
- **WHY:** While 36–55% of campaigns exhibited inoculation patterns where reports preceded clicks, operational trials across N = 12,511 employees demonstrated that training did not significantly improve organizational-level temporal protection.
- **PROOF:** Anti-Phishing Training (Still) Does Not Work: A Large-Scale Reproduction of Phishing Training Inefficacy Grounded in the NIST Phish Scale (arXiv:2506.19899v3) ([source](http://arxiv.org/abs/2506.19899v3))

### `FRAUD-059` — homograph_detection (`PRIMARY`)
- **DON'T:** NEVER rely solely on single-character SSIM features for visual homograph domain classification.
- **WHEN:** When classifying forged lookalike domains against genuine domains in web security pipelines.
- **WHY:** Single-character SSIM misses contextual token patterns; adding 199 N-gram features with ensemble learning raises accuracy 1.81% and cuts FPR 2.15%.
- **PROOF:** Improving Homograph Attack Classification (arXiv:2009.08006v1) reported +1.81% accuracy and -2.15% FPR over single-character SSIM alone. ([source](http://arxiv.org/abs/2009.08006v1))

### `FRAUD-060` — homograph_detection (`PRIMARY`)
- **DON'T:** DO NOT deploy ML homograph classifiers solely on aggregate metrics without empirical error analysis.
- **WHEN:** When evaluating or shipping feature-combined ensemble models for visual homograph detection.
- **WHY:** Accuracy gains without ground-truth error analysis leave failure modes opaque and prevent explaining why specific feature sets improve classification.
- **PROOF:** Improving Homograph Attack Classification (arXiv:2009.08006v1) emphasized error empirical analysis to ground why SSIM plus N-gram features improved results. ([source](http://arxiv.org/abs/2009.08006v1))

### `FRAUD-061` — influence_network_detection (`PRIMARY`)
- **DON'T:** NEVER evaluate astroturf influence accounts in isolation without modeling network social functions.
- **WHEN:** When detecting coordinated state-backed social media operations masquerading as authentic users.
- **WHY:** Elusive adversarial personas evade isolated detection, whereas mimicking legitimate actors forces adherence to social expectations that leaves a mappable social footprint.
- **PROOF:** Keeping it Authentic: The Social Footprint of the Trolls Network (arXiv:2409.07720v1) achieved 88% test accuracy and 90.5%-90.7% validation modeling social functions. ([source](http://arxiv.org/abs/2409.07720v1))

### `FRAUD-062` — influence_network_detection (`PRIMARY`)
- **DON'T:** DO NOT validate influence-network detectors on a single model architecture or single split.
- **WHEN:** When claiming robustness for ML classifiers trained on labeled disinformation actor datasets.
- **WHY:** Single-model evaluation fails to verify whether the learned social-footprint signal generalizes across architectures; cross-model validation confirms stability (88% vs 90.5%-90.7%).
- **PROOF:** Keeping it Authentic: The Social Footprint of the Trolls Network (arXiv:2409.07720v1) cross-validated across two additional models (90.7% and 90.5%). ([source](http://arxiv.org/abs/2409.07720v1))

### `FRAUD-063` — phishing_llm_evaluation (`PRIMARY`)
- **DON'T:** NEVER extrapolate custom balanced-dataset phishing accuracy to real-world production email triage.
- **WHEN:** When benchmarking fine-tuned LLM phishing detectors prior to deployment on live mail traffic.
- **WHY:** Balanced synthetic or custom benchmarks mask severe distribution shift; Phishsense-1B drops from 97.5% custom accuracy to 70% on challenging real-world data.
- **PROOF:** Phishsense-1B: A Technical Perspective on an AI-Powered Phishing Detection Model (arXiv:2503.10944v1) observed 97.5% custom vs. 70% real-world accuracy. ([source](http://arxiv.org/abs/2503.10944v1))

### `FRAUD-064` — phishing_llm_adaptation (`PRIMARY`)
- **DON'T:** DO NOT deploy unadapted safety guard models or prompt-only baselines as primary phishing detectors.
- **WHEN:** When using compact 1B-scale LLMs (e.g., Llama-Guard-3-1B) or BERT classifiers for email phishing reasoning.
- **WHY:** Unadapted base models and prompt-engineering baselines lack domain-specific phishing reasoning; LoRA plus GuardReasoner fine-tuning markedly outperforms both and BERT.
- **PROOF:** Phishsense-1B (arXiv:2503.10944v1) showed LoRA + GuardReasoner on Llama-Guard-3-1B surpassed unadapted models, prompt engineering, and BERT detectors. ([source](http://arxiv.org/abs/2503.10944v1))

### `FRAUD-065` — phishing_dataset_balance (`PRIMARY`)
- **DON'T:** DO NOT fine-tune phishing reasoning LLMs on class-skewed corpora without balancing phishing and benign emails.
- **WHEN:** When adapting compact language models via LoRA and GuardReasoner for email classification.
- **WHY:** Imbalanced training skews decision boundaries and weakens reasoning calibration; balanced phishing/benign corpora drove Phishsense-1B gains over the base model.
- **PROOF:** Phishsense-1B (arXiv:2503.10944v1) trained on a balanced phishing and benign email dataset to achieve 97.5% benchmark accuracy. ([source](http://arxiv.org/abs/2503.10944v1))

### `FRAUD-066` — diffusion_mitigation (`PRIMARY`)
- **DON'T:** NEVER validate social-media link-deletion defenses exclusively on synthetic diffusion simulations.
- **WHEN:** When estimating cascade-size reduction from graph edge pruning against harmful information.
- **WHY:** Synthetic models overstate pruning efficacy; on actual retweet logs, deleting 10%-50% of links only halves cascade size even under optimistic estimates.
- **PROOF:** Empirical Evaluation of Link Deletion Methods for Limiting Information Diffusion on Social Media (arXiv:2603.21470v1) tested on real retweet cascade logs. ([source](http://arxiv.org/abs/2603.21470v1))

### `FRAUD-067` — diffusion_mitigation (`PRIMARY`)
- **DON'T:** DO NOT rely on graph link deletion to contain multi-seed coordinated disinformation campaigns.
- **WHEN:** When harmful information cascades originate from a considerable number of concurrent seed users.
- **WHY:** Edge pruning assumes sparse origin bottlenecks; numerous concurrent seed users bypass deleted links in parallel, rendering link deletion structurally inefficient.
- **PROOF:** Empirical Evaluation of Link Deletion Methods for Limiting Information Diffusion on Social Media (arXiv:2603.21470v1) linked multi-seed cascades to pruning failure. ([source](http://arxiv.org/abs/2603.21470v1))

### `FRAUD-068` — diffusion_mitigation (`PRIMARY`)
- **DON'T:** DO NOT escalate link-deletion budgets to 50% of network edges expecting linear cascade suppression.
- **WHEN:** When tuning structural graph-intervention thresholds on live social platforms to curb fake news.
- **WHY:** Even aggressive 10%-50% edge deletion leaves cascades at ~50% original size optimistically, destroying network utility without achieving containment.
- **PROOF:** Empirical Evaluation of Link Deletion Methods for Limiting Information Diffusion on Social Media (arXiv:2603.21470v1) measured ~50% residual size at 10%-50% deletion. ([source](http://arxiv.org/abs/2603.21470v1))

### `FRAUD-085` — phishing_payload_triage (`PRIMARY`)
- **DON'T:** DO NOT declare a reported phishing URL benign solely because re-fetching it displays harmless ad pages or fails to reproduce a login prompt.
- **WHEN:** When triaging suspect phishing links from compromised accounts where query strings carry encoded victim identifiers.
- **WHY:** Phishing servers can serve a one-time "silver bullet" payload to the initial victim and return a faked benign page to investigators, while using embedded base64 victim emails and Geotrack API calls to dynamically inject provider-matched "session expired" login replicas.
- **PROOF:** Security.SE #52115 analysis of 23.88.82.34/d/ URL embedding base64-encoded Hotmail/Googlemail addresses to trigger Geotrack JS and provider-matched fake login pages while masking follow-up probes. ([source](https://security.stackexchange.com/questions/52115/dont-understand-how-my-mums-gmail-account-was-hacked))

### `FRAUD-087` — email_authentication_spoofing (`PRIMARY`)
- **DON'T:** NEVER rely on SPF or DKIM alone without an aligned DMARC policy to block spoofing of the visible RFC822.From header.
- **WHEN:** When configuring inbound or outbound email authentication controls to prevent exact-domain impersonation in phishing campaigns.
- **WHY:** SPF only validates the sending IP against SMTP.MAILFROM and DKIM only verifies a cryptographic signature against the signing domain; neither prevents forging RFC822.From unless DMARC enforces alignment with quarantine or reject, which forces attackers to use look-alike domains like amaz0n.com.
- **PROOF:** Amazon domain DNS posture (SPF + DKIM + _dmarc.amazon.com quarantine policy) and RFC822.From alignment gap analyzed in Security.SE #204770. ([source](https://security.stackexchange.com/questions/204770/why-do-phishing-e-mails-use-faked-e-mail-addresses-instead-of-the-real-one))

### `FRAUD-088` — account_migration_ux (`PRIMARY`)
- **DON'T:** NEVER execute user account migrations via forced global sign-outs paired with emails instructing users to click a link and sign back in.
- **WHEN:** When upgrading authentication systems or migrating legacy user accounts across an existing consumer or enterprise user base.
- **WHY:** Forced logout plus "database upgrade, log in now" messaging matches the exact pretext phishers already use; even low-value service logins harvested during the confusion compromise users' email and banking accounts wherever passwords are reused without two-step verification.
- **PROOF:** September 2016 BBC iD to BBC Account upgrade, where forced sign-outs and bbcaccount@e.bbcmail.co.uk re-login emails replicated standard phishing pretexts. ([source](https://security.stackexchange.com/questions/142450/isnt-the-bbc-being-extremely-irresponsible-in-describing-how-to-authenticate-an))

### `FRAUD-089` — email_verification_guidance (`PRIMARY`)
- **DON'T:** NEVER publish screenshots of legitimate account emails on public help pages as a mechanism for users to verify email authenticity.
- **WHEN:** When advising customers on how to distinguish official service notifications from phishing campaigns.
- **WHY:** Publicly posting an email's exact visual layout gives phishers a ready-made template to clone and allows attackers to link directly to the organization's own "this is genuine" help page as social proof, inducing victims to submit credentials.
- **PROOF:** BBC Account migration FAQ page publishing a screenshot of the genuine "Changes to your BBC account" email as verification proof, critiqued in Security.SE #142450. ([source](https://security.stackexchange.com/questions/142450/isnt-the-bbc-being-extremely-irresponsible-in-describing-how-to-authenticate-an))

### `FRAUD-092` — link_inspection_limits (`PRIMARY`)
- **DON'T:** NEVER rely solely on hovering over a link to confirm its destination domain as proof that an email link is safe to click.
- **WHEN:** When inspecting email links or teaching users visual URL-hover verification as a definitive anti-phishing check.
- **WHY:** Links pointing to authentic-looking or authorized third-party domains can still carry CSRF or XSS payloads that abuse an authenticated browser session, while legitimate organizations frequently outsource mailings to external domains that mimic phishing redirects.
- **PROOF:** Security.SE #169782 practitioner correction noting link-hover checks yield mixed results against CSRF/XSS attacks and outsourced third-party mail campaign links. ([source](https://security.stackexchange.com/questions/169782/is-there-any-definitive-way-to-tell-if-an-email-is-a-phishing-attempt))

### `FRAUD-093` — sms_toll_fraud (`PRIMARY`)
- **DON'T:** NEVER reply to unsolicited "Hi" or "Are you there?" SMS messages from unknown numbers, even with replies containing zero personal data.
- **WHEN:** When receiving repeated, seemingly harmless conversational SMS lures from unfamiliar senders.
- **WHY:** Certain telephone and SMS numbers carry carrier-recovered premium surcharges reversed directly to the number owner; scammers mass-send low-cost lures posing as friends to monetize the reply itself via automated billing before vanishing abroad when victims attempt refunds.
- **PROOF:** Premium/overcharged SMS reverse-billing fraud exploiting innocuous "Hi"/"Are you there?" friend-impersonation lures documented in Security.SE #152854. ([source](https://security.stackexchange.com/questions/152854/are-there-any-security-risks-in-replying-to-an-sms-message))

### `FRAUD-094` — security_image_authentication (`PRIMARY`)
- **DON'T:** NEVER deploy pre-login "security images" expecting them to prevent users from authenticating to a real-time phishing proxy.
- **WHEN:** When designing multi-step web authentication flows that display a user-selected image after username entry to prove site authenticity.
- **WHY:** A phishing site proxying requests to the real bank submits the victim's username upstream, fetches the genuine security image, and relays it back to the victim, causing the security image to actively convince the user that the malicious proxy is authentic.
- **PROOF:** Bank of America SiteKey security-image threat model analysis in Security.SE #19155 showing trivial real-time proxy retrieval after username submission. ([source](https://security.stackexchange.com/questions/19155/effectiveness-of-security-images))

### `FRAUD-095` — security_image_bypass (`PRIMARY`)
- **DON'T:** NEVER assume users will notice and abort a login when a site's expected security image fails to appear.
- **WHEN:** When relying on user-recognized visual indicators (such as SiteKey) as an anti-phishing control during online banking or login.
- **WHY:** In controlled lab evaluations, attackers bypassed security-image verification without guessing or proxying the image simply by omitting it and displaying a fabricated "SiteKey Maintenance Notice" claiming the feature was being upgraded, undermining the control's foundation through social persuasion.
- **PROOF:** Controlled online-banking lab user study cited in Security.SE #19155 using a fake "Bank of America is currently upgrading our award winning SiteKey feature" notice to bypass SiteKey. ([source](https://security.stackexchange.com/questions/19155/effectiveness-of-security-images))

### `FRAUD-096` — smtp_reconnaissance (`PRIMARY`)
- **DON'T:** NEVER dismiss targeted, linkless, attachment-free corporate emails containing meaningless text as harmless typos or broken spam.
- **WHEN:** When triaging external emails sent to guessed corporate address permutations derived from public employee OSINT (e.g., LinkedIn).
- **WHY:** Senders testing address permutations observe SMTP 510 or 550 invalid-address bouncebacks; the single non-bouncing message silently confirms a valid corporate mailbox and reveals the employee's internal username/handle, which often maps directly to other enterprise systems for follow-on targeting.
- **PROOF:** Targeted single-word corporate-name email sent from external Gmail across LinkedIn-derived recipient guesses to isolate non-bouncing mailbox handle in Security.SE #245438. ([source](https://security.stackexchange.com/questions/245438/what-is-the-purpose-of-a-targeted-email-without-any-meaningful-content))

### `FRAUD-097` — multilingual_phishing_risk (`PRIMARY`)
- **DON'T:** NEVER treat low native-language mass spam volume as reliable protection against phishing for non-English organizations or users.
- **WHEN:** When assessing phishing exposure or calibrating user awareness for non-English-speaking regions and workforces.
- **WHY:** Although 95% of generic spam is in English (versus 17% local-language spam in Germany and under 1% in Scandinavia), creating a false sense of immunity from poorly translated drag-net lures, targeted spear-phishing is consistently authored in the victim's local language where aggregate spam statistics offer zero protection.
- **PROOF:** Empirical spam language distribution (95% English, 17% German, <1% Scandinavian local language) contrasted with localized spear-phishing in Security.SE #140064. ([source](https://security.stackexchange.com/questions/140064/are-non-english-speakers-better-protected-from-international-phishing))

### `FRAUD-098` — url_shortener_domain_takeover (`PRIMARY`)
- **DON'T:** NEVER embed third-party external URL shortener links (such as Bitly) in banking websites or customer emails.
- **WHEN:** When a financial institution wants shorter, cleaner links to long internal subdomain URLs in web pages or emails.
- **WHY:** Customers treat links on a bank's website or email as bank-endorsed and trust whatever destination loads; if the external shortener later goes out of business and its domain goes up for sale, an attacker can buy that expired domain and hijack historical bank links into trusted phishing sites, while HTML and email hyperlinks already conceal ugly URLs behind anchor text.
- **PROOF:** Security StackExchange #229841 ("Should a bank/financial service use external URL shortener services?", 88 votes) citing the Windows XP Windows Media Player hard-coded DRM license URL domain-loss precedent. ([source](https://security.stackexchange.com/questions/229841/should-a-bank-financial-service-use-external-url-shortener-services))

### `FRAUD-099` — display_name_spoof_blocking (`PRIMARY`)
- **DON'T:** NEVER reject inbound external emails solely because the sender display name matches an internal employee's name.
- **WHEN:** When configuring Office 365 or mail-gateway anti-spoofing rules to stop colleague-impersonation phishing.
- **WHY:** Blocking inbound external mail strictly on display-name matches rejects legitimate personal emails sent by employees from their own external accounts, causing operational disruption while failing to stop targeted phishing sent from valid external personas or non-matching names.
- **PROOF:** Security StackExchange #237298 ("New Hires get phishing emails very quickly", 51-vote question) documenting false-positive drops of employees' personal emails when Office 365 rules block on employee name spoofing. ([source](https://security.stackexchange.com/questions/237298/new-hires-get-phishing-emails-very-quickly-reasoning-and-how-to-stop))

### `FRAUD-100` — spf_dkim_phishing_blindspot (`PRIMARY`)
- **DON'T:** NEVER treat passing SPF and DKIM verification on an inbound email as proof that the message is legitimate or non-malicious.
- **WHEN:** When triaging suspicious emails targeting newly hired employees (such as Sales Ops) from seemingly valid external senders.
- **WHY:** SPF and DKIM only verify domain-level sending authorization and transit integrity; attackers routinely deliver spearphishing through compromised legitimate user accounts/systems or valid attacker-controlled identities that pass both SPF and DKIM checks without error.
- **PROOF:** Security StackExchange #237298 (51-vote case where a newly hired Sales Ops employee received targeted phishing from a valid sender passing SPF and DKIM checks cleanly). ([source](https://security.stackexchange.com/questions/237298/new-hires-get-phishing-emails-very-quickly-reasoning-and-how-to-stop))

### `FRAUD-101` — predictable_email_osint_harvesting (`PRIMARY`)
- **DON'T:** DO NOT use predictable corporate email formats (such as Firstname.Lastname@company.tld) alongside public employee listings.
- **WHEN:** When onboarding new hires—especially outward-facing roles like Sales—whose names and start dates appear on LinkedIn or public staff directories.
- **WHY:** Attackers scrape LinkedIn, company employee listings, and public mailing list archives for newly added names and deterministically generate valid corporate addresses without querying your MX server or touching internal systems, enabling spearphishing within a week of hire.
- **PROOF:** Security StackExchange #237298 (84-vote answer) detailing deterministic Firstname.Lastname@company.tld synthesis via LinkedIn, company employee listings, and public mailing list archives against newly hired Sales staff. ([source](https://security.stackexchange.com/questions/237298/new-hires-get-phishing-emails-very-quickly-reasoning-and-how-to-stop))

### `FRAUD-102` — smtp_pre_data_dha_evasion (`PRIMARY`)
- **DON'T:** DO NOT assume disabling SMTP VRFY and EXPN commands prevents Directory Harvest Attacks against your mail server.
- **WHEN:** When hardening an MX server against automated recipient enumeration and list harvesting.
- **WHY:** Even when VRFY and EXPN are blocked, attackers enumerate valid mailboxes by initiating message composition and aborting before the trailing period of the DATA command—issuing RSET, QUIT, or dropping the connection before DATA—which blends into mail logs unless deeply audited.
- **PROOF:** Security StackExchange #237298 (84-vote answer) describing stealth Directory Harvest Attacks that abort SMTP sessions via RSET, QUIT, or TCP drop prior to the DATA trailing dot. ([source](https://security.stackexchange.com/questions/237298/new-hires-get-phishing-emails-very-quickly-reasoning-and-how-to-stop))

### `FRAUD-103` — o365_dha_forensic_blindspot (`PRIMARY`)
- **DON'T:** DO NOT rely on cloud mail providers like Office 365 to supply forensic evidence of whether a Directory Harvest Attack occurred or succeeded.
- **WHEN:** When performing post-incident attribution for rapid phishing against new hires on an exclusively Office 365 mail deployment.
- **WHY:** Although Microsoft blocks most MX-level Directory Harvest Attack attempts on Office 365, the managed platform typically does not expose sufficient forensic telemetry for defenders to determine whether a DHA was attempted or how many addresses were harvested before cutoff.
- **PROOF:** Security StackExchange #237298 (84-vote answer) warning that exclusive Office 365 deployments lack forensic data to confirm whether an MX DHA was attempted or succeeded before cutoff. ([source](https://security.stackexchange.com/questions/237298/new-hires-get-phishing-emails-very-quickly-reasoning-and-how-to-stop))

### `FRAUD-104` — honeypot_leak_source_attribution (`PRIMARY`)
- **DON'T:** DO NOT guess whether attackers harvested target emails via MX enumeration or external/internal leaks without planting an unlisted spamtrap.
- **WHEN:** When investigating why specific teams receive targeted phishing shortly after onboarding while other departments remain untouched.
- **WHY:** Without a fictional mailbox that is never shared or listed anywhere, defenders cannot separate blind MX Directory Harvest Attacks from LinkedIn scraping or a compromised user address book; mail hitting the secret trap confirms MX harvesting, whereas silence proves harvesting occurred from external or compromised lists.
- **PROOF:** Security StackExchange #237298 (84-vote answer) prescribing a fictional unshared user account as a spamtrap/honeypot to isolate MX DHA from external scraping or compromised address books. ([source](https://security.stackexchange.com/questions/237298/new-hires-get-phishing-emails-very-quickly-reasoning-and-how-to-stop))

### `FRAUD-105` — editor_parser_attack_surface (`PRIMARY`)
- **DON'T:** NEVER open a suspicious HTML email attachment in a feature-rich code editor (such as Visual Studio Code) assuming bypassing the browser makes it safe.
- **WHEN:** When inspecting a suspected phishing attachment (such as safe-link.html) locally on a workstation to verify whether it is a test or a real attack.
- **WHY:** Editors and the common libraries they share can contain memory-corruption flaws such as buffer overflows; complex editors like Visual Studio Code carry a far larger codebase and attack surface than minimal editors like Windows Notepad, enabling spray-n-pray attachment exploits aimed at popular editors.
- **PROOF:** Security StackExchange #206364 ("Is it ever safe to open a suspicious HTML file?", 41-vote answer) analyzing buffer-overflow spray-n-pray exploits targeting popular editors like Visual Studio Code vs. Notepad on safe-link.html attachments. ([source](https://security.stackexchange.com/questions/206364/is-it-ever-safe-to-open-a-suspicious-html-file-e-g-email-attachment))

### `FRAUD-106` — antivirus_feedback_bias_vs_patching (`PRIMARY`)
- **DON'T:** NEVER treat antivirus 'You are protected!' status banners or ASLR/DEP exploit blockers as a substitute for patching every local application.
- **WHEN:** When relying on endpoint security tools while handling untrusted email attachments or files on employee workstations.
- **WHY:** Antivirus and exploit blockers only mitigate known patterns or basic overflows while emitting loud positive feedback, whereas software updates silently eliminate underlying vulnerabilities with zero user feedback—creating behavioral complacency that leaves local editors and shared libraries unpatched and exploitable.
- **PROOF:** Security StackExchange #206364 (41-vote answer) contrasting loud antivirus reassurance ("fingers in the holes of a dike") and ASLR/DEP limits against silent background software updates. ([source](https://security.stackexchange.com/questions/206364/is-it-ever-safe-to-open-a-suspicious-html-file-e-g-email-attachment))

### `FRAUD-107` — breach_mailmerge_field_swap_spoof (`PRIMARY`)
- **DON'T:** NEVER conclude an account-alert email is authentic—or that the sender holds your current account—merely because it prints your real password.
- **WHEN:** When receiving a spoofed account-limitation email (e.g., from service@intl.paypal.com) displaying an old password in plain text inside the To: name or body.
- **WHY:** Spammers spoof official sender addresses and merge stolen third-party breach databases into phishing templates, sometimes mixing up columns so the victim's leaked password renders as their recipient name; seeing the password proves a prior third-party breach, not active access to the spoofed account or an authentic in-account alert.
- **PROOF:** Security StackExchange #57295 ("Paypal sent an email addressing me with one of my old passwords as my name", 54-vote answer) detailing spoofed service@intl.paypal.com mail-merge field swaps printing a breached password in the To: field. ([source](https://security.stackexchange.com/questions/57295/paypal-sent-an-email-addressing-me-with-one-of-my-old-passwords-as-my-name))

### `FRAUD-108` — leaked_legacy_password_cross_site_exposure (`PRIMARY`)
- **DON'T:** NEVER ignore an exposed legacy password inside an obvious spam or mail-merge phishing email without rotating that password across every active account.
- **WHEN:** When a clumsy spoofed email targets an outdated login address and leaks an old password no longer used on the spoofed service.
- **WHY:** Even when the phishing lure itself is misconfigured or aimed at a retired login email, the appearance of your plaintext password proves attackers already hold that credential from a data breach (even at large companies), placing any other active account where that password was ever reused at immediate risk.
- **PROOF:** Security StackExchange #57295 (54-vote answer) advising immediate password rotation across other services after a third-party breach leaked an old password into a PayPal spoof targeting a retired Hotmail address. ([source](https://security.stackexchange.com/questions/57295/paypal-sent-an-email-addressing-me-with-one-of-my-old-passwords-as-my-name))

### `FRAUD-006` — audit_obstruction (`ENCYC`)
- **DON'T:** NEVER destroy, alter, or shred audit records once an SEC or regulatory inquiry is underway or foreseeable.
- **WHEN:** When an accounting firm holds workpapers relevant to an SEC investigation into a client's financial reporting.
- **WHY:** Illegal document destruction voids the firm's license to audit public companies, destroying the practice permanently even if the verdict is later overturned.
- **PROOF:** Dissolution of Arthur Andersen LLC following its Enron-related document destruction conviction. ([source](https://en.wikipedia.org/wiki/Enron_scandal))

### `FRAUD-007` — boiler_room_fraud (`ENCYC`)
- **DON'T:** DO NOT treat verified company disclosures cited during a high-pressure outbound stock call as validation of the overall pitch.
- **WHEN:** Receiving unsolicited telephone sales pitches for penny stocks or private placements.
- **WHY:** Boiler rooms interleave falsified and bolstered claims with verified company-released information, using true disclosures as credibility anchors to sell fraudulent securities under artificial urgency.
- **PROOF:** Boiler room outbound call-center penny-stock and private-placement fraud tactics. ([source](https://en.wikipedia.org/wiki/Boiler_room_%28business%29))

### `FRAUD-008` — check_kiting (`ENCYC`)
- **DON'T:** NEVER permit funds to be drawn or credited as settled liquidity against uncollected interbank check float.
- **WHEN:** Honoring check deposits across checking accounts prior to final clearing and settlement.
- **WHY:** Kiting exploits clearing-window float to manufacture unauthorized, unsecured credit from non-existent funds, leaving the bank exposed when the unbacked cycle fails to settle.
- **PROOF:** Check kiting (cheque kiting) float-timing bank fraud. ([source](https://en.wikipedia.org/wiki/Check_kiting))

### `FRAUD-009` — corporate_accounting_fraud (`ENCYC`)
- **DON'T:** DO NOT treat blue-chip index membership, a subsidiary banking license, or clean sign-offs from a long-tenured auditor as proof of solvency.
- **WHEN:** When evaluating a payment processor or financial firm with multi-year allegations of accounting irregularities.
- **WHY:** Long-standing external auditors and national regulators can fail to detect fabricated reporting over years, letting missing cash compound until sudden insolvency.
- **PROOF:** Wirecard scandal (June 2020 insolvency over €1.9 billion missing despite DAX membership, Wirecard Bank AG license, and Ernst & Young audits). ([source](https://en.wikipedia.org/wiki/Wirecard_scandal))

### `FRAUD-010` — corporate_accounting_fraud (`ENCYC`)
- **DON'T:** DO NOT dismiss documentary whistleblower complaints and investigative reporting solely because a financial regulator has not intervened.
- **WHEN:** When journalists or internal whistleblowers present documentary evidence of balance-sheet fraud at a regulated financial services provider.
- **WHY:** Supervisory watchdogs may fail to act for years while executives maintain fraudulent accounts until cash shortfalls force bankruptcy.
- **PROOF:** Wirecard scandal (2019 Financial Times investigations and whistleblower documents preceding BaFin scrutiny and Markus Braun's 2020 arrest). ([source](https://en.wikipedia.org/wiki/Wirecard_scandal))

### `FRAUD-011` — corporate_accounting_fraud (`ENCYC`)
- **DON'T:** DO NOT allow off-balance-sheet special purpose entities (SPEs) or mark-to-market revaluations to obscure project losses from board audit oversight.
- **WHEN:** When executives structure SPEs and mark-to-market accounting around failing deals while pressuring external auditors to ignore warnings.
- **WHY:** Concealed debt and inflated earnings mask insolvency until disclosure collapses equity value and triggers bankruptcy and investor losses.
- **PROOF:** Enron scandal (December 2001 Chapter 11 bankruptcy on $63.4 billion in assets; stock collapse from $90.75 to under $1). ([source](https://en.wikipedia.org/wiki/Enron_scandal))

### `FRAUD-012` — credential_security (`ENCYC`)
- **DON'T:** NEVER reuse a username-and-password pair across two or more online services.
- **WHEN:** Across any web application reachable by automated login tools once third-party data breaches leak credential lists.
- **WHY:** With 81% of users reusing passwords across sites, automated scripts replay leaked pairs at up to a 2% hit rate, yielding 20,000 takeovers per million leaked credentials.
- **PROOF:** Credential stuffing attacks (FTC 2017 advisory and Shuman Ghosemajumder's 2% login success benchmark). ([source](https://en.wikipedia.org/wiki/Credential_stuffing))

### `FRAUD-013` — credential_security (`ENCYC`)
- **DON'T:** DO NOT rely solely on per-account failed-attempt lockouts to stop automated login attacks.
- **WHEN:** When defending public authentication endpoints against scripts testing one breached password per username across thousands of accounts.
- **WHY:** Unlike brute force, credential stuffing avoids repeated wrong guesses on a single account, slipping past naive lockout thresholds.
- **PROOF:** Distributed credential stuffing using Selenium, cURL, Sentry MBA, SNIPR, and Openbullet. ([source](https://en.wikipedia.org/wiki/Credential_stuffing))

### `FRAUD-014` — email_authentication (`ENCYC`)
- **DON'T:** DO NOT exempt internal network mail traffic from sender verification and anti-spoofing controls.
- **WHEN:** When an attacker compromises an insider's workstation inside the corporate network and sends forged mail laterally.
- **WHY:** Perimeter email filters provide no protection when internal networks lack defenses against spoofed messages originating from a peer machine.
- **PROOF:** Internal network email spoofing from a compromised colleague's computer. ([source](https://en.wikipedia.org/wiki/Email_spoofing))

### `FRAUD-015` — endpoint_cryptojacking (`ENCYC`)
- **DON'T:** DO NOT assume client endpoints are free of malware merely because no data exfiltration or ransom note occurs.
- **WHEN:** When workstations or browsers suffer unexplained CPU strain, slowdowns, or crashes during normal web browsing.
- **WHY:** Hidden miners silently hijack compute to generate untraceable privacy coins such as Monero or Zcash until resource exhaustion degrades or crashes the host.
- **PROOF:** Coinhive browser cryptojacking (over two-thirds of cryptojacking activity before its March 2019 shutdown). ([source](https://en.wikipedia.org/wiki/Cryptojacking))

### `FRAUD-016` — executive_governance (`ENCYC`)
- **DON'T:** DO NOT let an executive's informal outsider image or rapid top-line growth reduce audit scrutiny, nor expect blaming subordinates to shield executives from fraud liability.
- **WHEN:** When a fast-growing company exhibits accounting irregularities while its CEO projects anti-corporate informality and delegates blame downward.
- **WHY:** Folksy cultural signaling masks systemic accounting manipulation until collapse, and claiming ignorance of subordinates' actions fails to prevent criminal fraud and conspiracy convictions.
- **PROOF:** Bernard Ebbers / WorldCom accounting collapse (2002; 25-year fraud and conspiracy sentence despite "Telecom Cowboy" image and blaming subordinates). ([source](https://en.wikipedia.org/wiki/Bernard_Ebbers))

### `FRAUD-017` — idn_homograph (`ENCYC`)
- **DON'T:** DO NOT assume defenses targeting manual typing errors protect against clickable lookalike domains.
- **WHEN:** Assessing domain-spoofing exposure in clickable hyperlinks rather than manually typed URLs.
- **WHY:** Users rarely mistype cross-script characters (e.g., Cyrillic а inside an English word), whereas clickable homograph links bypass keyboard-proximity assumptions and exploit font-indistinguishable glyphs.
- **PROOF:** Combined IDN homograph spoofing and font-ambiguous character abuse (l/I, i/j, 0/O). ([source](https://en.wikipedia.org/wiki/IDN_homograph_attack))

### `FRAUD-018` — investment_governance (`ENCYC`)
- **DON'T:** NEVER staff chief compliance and legal oversight roles with close family members of an investment firm's founder.
- **WHEN:** Inside an asset-management business operating alongside a founder-controlled brokerage or trading operation.
- **WHY:** Familial control over compliance eliminates independent internal challenge, enabling sustained fabrication of client account statements and fictional profits.
- **PROOF:** Madoff investment scandal ($64.8 billion Ponzi scheme while brother Peter and niece Shana Madoff ran compliance). ([source](https://en.wikipedia.org/wiki/Madoff_investment_scandal))

### `FRAUD-019` — investment_governance (`ENCYC`)
- **DON'T:** DO NOT allow an executive's regulatory pedigree or a legitimate market-making arm to waive forensic audits of reported investment returns.
- **WHEN:** When whistleblowers flag implausible returns at a firm led by a prominent industry figure or operating a top-ranked legitimate trading desk.
- **WHY:** Institutional halo effects cause regulators to overlook mathematical red flags for years, allowing Ponzi liabilities to grow to tens of billions of dollars.
- **PROOF:** Madoff investment scandal (SEC failure to act on Harry Markopolos's warnings from 1999 until the 2008 collapse). ([source](https://en.wikipedia.org/wiki/Madoff_investment_scandal))

### `FRAUD-020` — market_spoofing (`ENCYC`)
- **DON'T:** NEVER interpret large one-sided limit-order book imbalances as durable supply or demand without checking for cancellation spoofing.
- **WHEN:** Pricing or executing trades in order-driven futures or equity markets during sudden one-sided order-book depth.
- **WHY:** Spoofers and layering algorithms post large limit orders intended to cancel before execution, fabricating directional pressure that moves market prices so the spoofer profits on the opposite side.
- **PROOF:** Navinder Singh Sarao spoofing case tied to the 2010 Flash Crash and 2010 Dodd-Frank Act enforcement. ([source](https://en.wikipedia.org/wiki/Spoofing_%28finance%29))

### `FRAUD-021` — market_spoofing (`ENCYC`)
- **DON'T:** DO NOT assume exchange self-regulators will promptly stop high-frequency order-book manipulation when exchange profits depend on HFT volume.
- **WHEN:** Relying on self-regulatory exchange oversight to curb persistent algorithmic spoofing in futures markets.
- **WHY:** Revenue conflicts from high-frequency trading fees can delay regulatory intervention for years, leaving participants exposed to market distortion and flash-crash amplification.
- **PROOF:** Five-year arrest delay of Navinder Singh Sarao and CME Group HFT conflict of interest in the 2010 Flash Crash. ([source](https://en.wikipedia.org/wiki/Spoofing_%28finance%29))

### `FRAUD-022` — phishing (`ENCYC`)
- **DON'T:** NEVER treat password and MFA submission on a linked login flow as proof of direct session integrity against relay proxies.
- **WHEN:** Authenticating through links delivered via email, smishing, vishing, or QR codes.
- **WHY:** Adversary-in-the-middle proxies transparently relay credentials and authentication responses to the real site, capturing both raw secrets and the resulting authenticated session for hijacking or command execution.
- **PROOF:** Adversary-in-the-middle phishing attacks capturing credentials and authenticated sessions via email, SMS, voice, or QR lures. ([source](https://en.wikipedia.org/wiki/Phishing))

### `FRAUD-023` — pii_breach_triage (`ENCYC`)
- **DON'T:** DO NOT wait for individual victims to detect or report unauthorized use before treating leaked PII as compromised.
- **WHEN:** After exposure of static identifiers such as SSNs, birth dates, driver's license numbers, card data, or biometrics.
- **WHY:** Victims frequently cannot detect identity theft or identify how their PII was obtained, allowing fraudsters to open credit and abuse accounts unchallenged.
- **PROOF:** FTC identity theft reporting on undetectable PII compromise. ([source](https://en.wikipedia.org/wiki/Identity_theft))

### `FRAUD-024` — pii_breach_triage (`ENCYC`)
- **DON'T:** DO NOT equate a low immediate ratio of detected fraud claims after a breach with low long-term compromise risk for stolen PII.
- **WHEN:** When assessing residual exposure after a multi-million-record data breach shows relatively few initial fraud reports.
- **WHY:** Most breaches do not produce immediately attributed identity theft, creating false confidence while stolen records remain exploitable for delayed financial or security harm.
- **PROOF:** U.S. Government Accountability Office (GAO) study on the 4-million-record payment card breach yielding ~1,800 detected identity theft cases. ([source](https://en.wikipedia.org/wiki/Identity_theft))

### `FRAUD-025` — pretexting (`ENCYC`)
- **DON'T:** DO NOT rely on technical access controls alone when human workflows release sensitive records under authority or urgency pretexts.
- **WHEN:** Disclosing PII, telecom records, or banking data in response to requests leveraging authority, fear, or excitement.
- **WHY:** Pretexting (blagging) bypasses technological defenses by exploiting human trust and authority compliance, extracting protected identifiers outside authorized channels.
- **PROOF:** Hewlett Packard pretexting scandal involving social security numbers, phones, and banks. ([source](https://en.wikipedia.org/wiki/Pretexting))

### `FRAUD-026` — pump_and_dump (`ENCYC`)
- **DON'T:** DO NOT buy thinly valued stocks on sudden promotional surges across spam, social media, or unsolicited investment sites.
- **WHEN:** Observing aggressive positive claims and rapid price appreciation in a low-value equity.
- **WHY:** Fraudsters pre-accumulate cheap shares and dump their holdings once misleading hype drives up demand, triggering panic selling and rapid price collapse onto late buyers.
- **PROOF:** Pump-and-dump securities fraud via cold calls, spam email, investment websites, and social media. ([source](https://en.wikipedia.org/wiki/Pump_and_dump))

### `FRAUD-027` — ransomware_defense (`ENCYC`)
- **DON'T:** DO NOT scope ransomware financial exposure or incident budgets solely around direct ransom payments.
- **WHEN:** When modeling organizational risk, cyber insurance coverage, or post-incident costs from ransomware and data-leak extortion.
- **WHY:** Reported ransom figures omit business downtime, remediation expenses, and damage from exfiltrated records threatened with public release.
- **PROOF:** FBI Internet Crime Complaint Center (IC3) 2025 ransomware loss reporting ($32 million+ direct losses excluding remediation and lost business). ([source](https://en.wikipedia.org/wiki/Ransomware))

### `FRAUD-028` — targeted_malware_delivery (`ENCYC`)
- **DON'T:** NEVER rely on domain blacklisting or signature-based antivirus alone to stop malware from external sites frequented by employees.
- **WHEN:** When employees routinely visit legitimate external websites and attackers selectively serve payloads only to the organization's IP addresses.
- **WHY:** Legitimate sites cannot be blacklisted without breaking operations, IP-gated delivery hides payloads from researchers, and custom scripts evade antivirus signatures.
- **PROOF:** Watering hole attack strategy (named in The RSA Blog, 2012) targeting legitimate websites. ([source](https://en.wikipedia.org/wiki/Watering_hole_attack))

### `FRAUD-029` — telecom_authentication (`ENCYC`)
- **DON'T:** NEVER use SMS text messages or mobile voice calls as the sole second factor for high-value account verification.
- **WHEN:** When protecting accounts whose mobile carriers allow number porting or SIM reassignment outside the user's device.
- **WHY:** Attackers hijack the target phone number via a fraudulent SIM swap or port-out, intercepting SMS codes and calls to bypass two-factor authentication.
- **PROOF:** SIM swap, port-out, and simjacking account takeover fraud. ([source](https://en.wikipedia.org/wiki/SIM_swap_attack))

### `FRAUD-030` — typosquatting (`ENCYC`)
- **DON'T:** DO NOT trust visual site parity on a navigated URL without verifying exact spelling, dot placement, and top-level domain (.com vs .org/.cm/.co/.om).
- **WHEN:** Entering URLs manually or clicking spam links where misspellings, pluralization, appended words, omitted/extra periods, or swapped TLDs may occur.
- **WHY:** Typosquatters clone legitimate site layouts on lookalike domains so users who overlook a single character, period, or TLD mistake the fraudulent clone for the authentic service.
- **PROOF:** Typosquatting, combosquatting, doppelganger domain, and ccTLD (.cm, .co, .om) hijacking attacks. ([source](https://en.wikipedia.org/wiki/Typosquatting))

### `FRAUD-031` — wash_trading (`ENCYC`)
- **DON'T:** NEVER treat raw trading volume or rising trade prints in unregulated or illiquid markets (crypto, NFTs) as evidence of organic demand.
- **WHEN:** Evaluating asset liquidity, price history, or venue popularity in unregulated or low-liquidity markets.
- **WHY:** Wash traders simultaneously buy and sell the same instrument without market risk to fabricate volume and upward price trails, inducing genuine traders into illiquid positions before real activity collapses.
- **PROOF:** Gotbit market-maker wire fraud prosecution (Aleksei Andriunin, 2025) and Advait Jayant NFT study (>70% wash-trade volume). ([source](https://en.wikipedia.org/wiki/Wash_trade))

### `FRAUD-032` — wash_trading (`ENCYC`)
- **DON'T:** NEVER deploy or trust an electronic order book without technical self-trade prevention blocking an entity from filling its own orders.
- **WHEN:** Operating or trading on exchanges where a single entity or coordinated accounts can cross their own bid and ask orders.
- **WHY:** Absent controls such as ICE STPF, actors execute riskless self-trades to inflate volume, manipulate illiquid prices, or disguise illicit broker compensation as demonstrated in the Libor scandal and Gotbit case.
- **PROOF:** Commodity Exchange Act (1936) wash-trade ban, ICE Self-Trade Prevention Functionality (STPF), Libor scandal fee-masking, and Gotbit prosecution. ([source](https://en.wikipedia.org/wiki/Wash_trade))

## Tier B — Behavioral, Cognitive & Social Mechanics (18)

### `FRAUD-057` — persuasion_authority_exploitation (`PRIMARY`)
- **DON'T:** DO NOT assume users detect phishing and spear-phishing equally across persuasion cues when emails invoke organizational authority
- **WHEN:** When designing email warnings, approval workflows, or user risk models for targeted phishing and spear-phishing
- **WHY:** Experimental comparison of authority, scarcity, and social proof showed authority was most effective at convincing users links were safe, causing the worst phishing/spear-phishing detection performance versus social-proof lures where detection was highest.
- **PROOF:** Breaching the Human Firewall: Social engineering in Phishing and Spear-Phishing Emails (arXiv:1606.00887v1) ([source](http://arxiv.org/abs/1606.00887v1))

### `FRAUD-058` — human_spear_phishing_discrimination (`PRIMARY`)
- **DON'T:** NEVER depend on human visual inspection alone to distinguish targeted spear-phishing emails from legitimate correspondence
- **WHEN:** When users evaluate contextually tailored emails containing links without technical authentication enforcement
- **WHY:** Controlled trials across genuine, phishing, and spear-phishing emails showed users struggled consistently to differentiate genuine messages from spear-phishing lures, with impulsive decision-makers significantly more likely to judge fraudulent links safe.
- **PROOF:** Breaching the Human Firewall: Social engineering in Phishing and Spear-Phishing Emails (arXiv:1606.00887v1) ([source](http://arxiv.org/abs/1606.00887v1))

### `FRAUD-086` — phishing_linguistic_filtering (`PRIMARY`)
- **DON'T:** NEVER assume clean spelling and grammar prove an email is legitimate, nor extrapolate drag-net scam typo patterns to targeted attacks.
- **WHEN:** When evaluating suspicious correspondence or designing user-facing phishing detection heuristics across broad vs. targeted threat models.
- **WHY:** In mass drag-net scams, attackers intentionally retain spelling and grammar errors to self-select gullible respondents and avoid wasting multi-turn social engineering labor on skeptical targets, whereas targeted spear-phishing deliberately uses polished, authentic-looking prose.
- **PROOF:** Nigerian Prince scam self-selection economics dissected in Security.SE #96121 contrasting high-touch multi-email drag-net filtering against carefully crafted spear-phishing. ([source](https://security.stackexchange.com/questions/96121/why-do-phishing-emails-have-spelling-and-grammar-mistakes))

### `FRAUD-090` — vishing_call_verification (`PRIMARY`)
- **DON'T:** NEVER attempt mutual identity verification during an unsolicited inbound call or dial callback numbers provided by the caller.
- **WHEN:** When receiving an uninitiated call from a hidden or VoIP number claiming to represent a bank or service provider.
- **WHY:** Callers can leverage publicly available PII such as name and phone number to simulate authority while evading verification of non-public details or terminating the call when challenged; staying on the inbound channel or calling an attacker-supplied number keeps the victim inside attacker-controlled infrastructure instead of independently verified channels.
- **PROOF:** VoIP/hidden-number bank cold-call refusal of account-number mutual verification and "Account Services Department" caller hang-up upon company-name challenge in Security.SE #91681. ([source](https://security.stackexchange.com/questions/91681/how-to-distinguish-between-a-scam-and-a-genuine-call))

### `FRAUD-091` — phishing_simulation_governance (`PRIMARY`)
- **DON'T:** NEVER attach punitive consequences to employee failures during highly realistic, role-targeted phishing simulation campaigns.
- **WHEN:** When designing or operating internal security awareness and phishing simulation testing programs for employees.
- **WHY:** When simulated phishes are indistinguishable from legitimate daily emails and failures trigger penalties, employees experience the program as an unfair trap, generating organizational pushback rather than progressive resilience; effective programs instead use non-punitive comprehension framing and graduated difficulty.
- **PROOF:** Employee pushback against senior IT security team's role-targeted simulations mimicking daily work/social-media emails when framed as punitive tests in Security.SE #207389. ([source](https://security.stackexchange.com/questions/207389/when-is-phishing-education-going-too-far))

### `FRAUD-131` — advance_fee_ponzi_social_engineering (`PRIMARY`)
- **DON'T:** NEVER treat a fulfilled initial short-term payout—especially one delivered weeks past its due date—as validation for scaling up principal.
- **WHEN:** An investment promoter delivers an initial high-yield payout weeks after its due date and immediately pitches a multi-fold larger short-term contract.
- **WHY:** Ponzi operators manufacture trust with a smaller initial payout (even when delayed by liquidity strain) specifically to trigger an immediate 3x–4x escalation in principal via compressed one-page agreements right before underlying bank accounts collapse.
- **PROOF:** Schenkel v. Flaster (3d Cir.) — Howard Handler paid Richard Schenkel $138,000 on a $120,000 investment ~2 weeks late on Sept 2, 1997, immediately pitching a $450,000 one-page faxed loan contract promising $90,000 (20%) in 60 days wired Sept 12 ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `FRAUD-033` — affinity_fraud (`ENCYC`)
- **DON'T:** NEVER treat endorsements from trusted community, religious, or professional group leaders as independent investment due diligence.
- **WHEN:** Evaluating investment opportunities promoted inside tight-knit religious, ethnic, linguistic, elderly, or professional groups.
- **WHY:** Fraudsters co-opt respected insiders—often as unwitting victims—to replace external verification with group trust, sustaining Ponzi/pyramid payouts from new recruits until inflows stop and the scheme collapses.
- **PROOF:** Affinity fraud Ponzi and pyramid schemes exploiting tight-knit religious, ethnic, and professional communities. ([source](https://en.wikipedia.org/wiki/Affinity_fraud))

### `FRAUD-034` — affinity_fraud (`ENCYC`)
- **DON'T:** DO NOT restrict suspected group-promoted investment disputes to internal community mediation instead of notifying authorities.
- **WHEN:** Experiencing payout stalls or irregularities in an affinity-marketed investment scheme.
- **WHY:** Internal resolution shields operators from regulatory detection and legal remedies, buying time to siphon remaining investor funds before recruitment dries up.
- **PROOF:** Affinity fraud cases where tight-knit victims attempt internal resolution rather than contacting regulators or law enforcement. ([source](https://en.wikipedia.org/wiki/Affinity_fraud))

### `FRAUD-035` — credential_vetting (`ENCYC`)
- **DON'T:** DO NOT accept autobiographical claims of past exploits or credentials without verifying primary court, prison, and public records.
- **WHEN:** When hiring or granting authority to consultants, speakers, or experts whose reputation rests on unverified self-published memoirs.
- **WHY:** Fabricated timelines and inflated fraud stories gain institutional credibility through media repetition even when prison and court archives contradict them.
- **PROOF:** Frank Abagnale Jr. (Alan C. Logan's 2020 archival investigation vs. Catch Me If You Can; documented federal Pan Am case totaled under $1,500). ([source](https://en.wikipedia.org/wiki/Frank_Abagnale))

### `FRAUD-036` — financial_workflow_verification (`ENCYC`)
- **DON'T:** DO NOT process vendor invoice payments or remittance changes received by email without independent out-of-band confirmation.
- **WHEN:** When accounts payable receives emailed invoices or payment instructions under deadline pressure.
- **WHY:** Forged emails exploit routine billing trust and urgency biases, routing large corporate disbursements directly to attacker-controlled accounts.
- **PROOF:** Corporate financial losses to fraudulent emails and invoices documented in social engineering security records. ([source](https://en.wikipedia.org/wiki/Social_engineering_%28security%29))

### `FRAUD-037` — phishing (`ENCYC`)
- **DON'T:** DO NOT use linguistic fluency or personalization as a signal that an inbound communication is not automated phishing.
- **WHEN:** Triaging targeted email, voice, or SMS lures for social-engineering indicators.
- **WHY:** Large language models automate context-tailored phishing at low cost, eliminating grammar defects and generic templates as reliable separators of benign vs. malicious messages.
- **PROOF:** LLM-automated personalized phishing, spear phishing, and whaling campaigns. ([source](https://en.wikipedia.org/wiki/Phishing))

### `FRAUD-038` — physical_and_human_access (`ENCYC`)
- **DON'T:** NEVER insert found, unsolicited, or unvetted USB flash drives into corporate or personal systems.
- **WHEN:** Whenever removable media is left in offices, parking areas, or mailrooms to exploit employee curiosity.
- **WHY:** Attackers pre-load baited drives with malware that executes upon connection, establishing an internal foothold inside restricted networks.
- **PROOF:** USB flash drive baiting documented in social engineering security incidents. ([source](https://en.wikipedia.org/wiki/Social_engineering_%28security%29))

### `FRAUD-039` — physical_and_human_access (`ENCYC`)
- **DON'T:** DO NOT verify requests for banking, telecom, or confidential records based on a plausible or urgent spoken backstory.
- **WHEN:** During inbound calls, messages, or helpdesk interactions claiming urgent authority or internal affiliation.
- **WHY:** Pretexting leverages fabricated scenarios and psychological pressure to exploit human cognitive biases, bypassing authentication as the first stage of a larger breach.
- **PROOF:** Pretexting attacks addressed by the Gramm-Leach-Bliley Act and Telephone Records and Privacy Protection Act of 2006, and breaches at RSA Security (2011) and Sony Pictures (2014). ([source](https://en.wikipedia.org/wiki/Social_engineering_%28security%29))

### `FRAUD-040` — physical_and_human_access (`ENCYC`)
- **DON'T:** DO NOT allow unbadged individuals to follow authorized staff through badge-controlled physical doors.
- **WHEN:** At badge-gated entrances, turnstiles, or restricted workspace doors during normal foot traffic.
- **WHY:** Tailgating exploits social politeness to bypass physical access controls, giving intruders direct hands-on access to restricted hardware and documents.
- **PROOF:** Tailgating into restricted areas documented in social engineering security practice. ([source](https://en.wikipedia.org/wiki/Social_engineering_%28security%29))

### `FRAUD-041` — pretexting (`ENCYC`)
- **DON'T:** NEVER treat victim-initiated inbound contact as proof of an interaction's legitimacy.
- **WHEN:** Handling support or verification calls triggered after a user acts on a prior notice or pretext.
- **WHY:** Reverse social engineering constructs a scenario that induces the victim to contact the attacker first, lowering threat perception so the victim discloses restricted information voluntarily.
- **PROOF:** Reverse social engineering and telephone pretexting attacks. ([source](https://en.wikipedia.org/wiki/Pretexting))

### `FRAUD-042` — romance_scam (`ENCYC`)
- **DON'T:** NEVER grant online romantic contacts access to bank accounts, identity documents, digital wallets, or high-yield investment schemes.
- **WHEN:** An online romantic acquaintance requests money, passports, national IDs, account access, or HYIP deposits.
- **WHY:** Fraud factories weaponize cultivated affection to drain funds, compromise identity and financial credentials, coerce victims into committing fraud, or trap deposits in pig-butchering HYIP scams.
- **PROOF:** Organized fraud-factory romance scams and pig butchering (HYIP) scams. ([source](https://en.wikipedia.org/wiki/Romance_scam))

### `FRAUD-043` — tech_support_scam (`ENCYC`)
- **DON'T:** NEVER call numbers from browser error pop-ups or grant remote-control access to unsolicited tech-support callers.
- **WHEN:** Seeing urgent infection pop-ups, fake helplines, or cold calls claiming a connected device has malware or system errors.
- **WHY:** Attackers invent fictitious device defects to gain full remote-control software access, then leverage machine control to extract fees or coerce victims into online banking transfers.
- **PROOF:** Technical support scams ranked by Norton (2021) as top phishing threat with 60% consumer exposure in Microsoft surveys. ([source](https://en.wikipedia.org/wiki/Technical_support_scam))

### `FRAUD-044` — tech_support_scam (`ENCYC`)
- **DON'T:** NEVER transfer funds to a caller-designated "safe account" or pay remote support fees with gift cards or cryptocurrency.
- **WHEN:** A remote-support agent claims hackers are accessing online banking or demands non-traditional payment to remediate device issues.
- **WHY:** Moving balances to a purported "safe account" or paying via gift cards or cryptocurrency eliminates consumer protections and reversibility, converting fabricated alerts into permanent financial loss.
- **PROOF:** Technical support scam safe-account banking theft and untraceable gift-card/crypto payment extortion. ([source](https://en.wikipedia.org/wiki/Technical_support_scam))
