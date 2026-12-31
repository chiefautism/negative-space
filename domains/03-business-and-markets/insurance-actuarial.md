# Insurance & Actuarial Risk (`142` constraints)

> Death spirals, correlated catastrophes, LMX/CDS spirals & long-tail liability  
> Pillar: [Business, Finance, Sales & Law](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (60)

### `INS-036` — mortgage_insurance_economic_loss_rule (`PRIMARY`)
- **DON'T:** DO NOT plead tort or statutory claims to recover purely contractual losses in a mortgage insurance coverage dispute
- **WHEN:** When a mortgage insurer sues affiliated mortgage originators, servicers, or securitization trustees over breaches of insurance contract obligations or the implied covenant
- **WHY:** The economic loss rule bars tort recovery for contractual breaches; reasserted tort and statutory claims are dismissed in their entirety on motions to dismiss, leaving only breach of contract and breach of implied covenant claims.
- **PROOF:** United Guaranty Mortgage Indemnity Co. v. Countrywide Financial Corp., 660 F. Supp. 2d 1163 (C.D. Cal. 2009), dismissing all reasserted tort and statutory claims in the Amended Complaint under the economic loss rule while letting breach-of-contract and implied-covenant claims proceed. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INS-037` — equitable_rescission_limitations_bar (`PRIMARY`)
- **DON'T:** NEVER assume an insurer's equitable action to rescind a fraudulently obtained liability policy is exempt from statutes of limitations or governed by a six-year contract period
- **WHEN:** When an insurer discovers fraudulent application omissions on a commercial or excess liability policy and delays filing an equitable rescission action past two years
- **WHY:** A trial court sitting in equity can apply a two-year statute of limitations rather than a six-year contract limitations period to an equitable rescission claim, resulting in a compulsory non-suit that permanently bars rescission despite underlying fraud.
- **PROOF:** United National Insurance v. J.H. France Refractories Co. (Pa. Super. Ct. 1992), affirming a compulsory non-suit after applying a two-year limitations period rather than a six-year period to bar equitable rescission of a $5,000,000 liability policy. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INS-038` — new_carrier_layer_adverse_selection (`PRIMARY`)
- **DON'T:** DO NOT bind new excess liability limits for a manufacturer switching from an incumbent carrier without auditing prior coverage refusals and declaratory judgment suits
- **WHEN:** When an industrial insured producing legacy hazardous products seeks $5,000,000 in additional liability coverage from a new insurer instead of increasing limits under its existing policy
- **WHY:** Approaching a new carrier rather than an incumbent can conceal active latent-injury litigation (such as 12+ asbestos claims) and an ongoing declaratory judgment suit against the incumbent over defense refusals, leaving the new carrier bound if rescission misses the two-year filing window.
- **PROOF:** United National Insurance v. J.H. France Refractories Co. (Pa. Super. Ct. 1992), where an asbestos-cement manufacturer sought $5,000,000 in new coverage in May 1982 despite a 1979 mesothelioma suit, 12+ asbestos actions, Allstate's defense refusal, and a 1980/1981 declaratory judgment action. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INS-039` — knowledge_and_belief_application_qualifier (`PRIMARY`)
- **DON'T:** NEVER qualify life or health insurance application medical-history questions with "to the best of your knowledge and belief" if you intend to rescind for unknown conditions
- **WHEN:** When underwriting life or health policies where an applicant objectively suffers from an undiagnosed or latent medical condition such as cancer, a blood disorder, or HIV at application
- **WHY:** Qualifying health questions with "knowledge and belief" shifts the standard from objective medical truth to the applicant's subjective good-faith belief, so a truthful denial of an unknown illness cannot constitute a misstatement or misrepresentation supporting policy rescission.
- **PROOF:** William Penn Life Insurance Company of New York v. James Sands, 912 F.2d 1359 (11th Cir. 1990), vacating summary judgment for the insurer on two $250,000 life policies because Anthony Pellegrino truthfully denied cancer and blood disorders to the best of his knowledge and belief prior to his 1988 HIV/AIDS diagnosis. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INS-040` — auto_for_a_fee_exclusion_ambiguity (`PRIMARY`)
- **DON'T:** DO NOT rely on an undefined "carry persons or property for a fee" exclusion in a personal auto policy to deny uninsured motorist claims by salaried delivery employees
- **WHEN:** When an insured employee operates a personally insured vehicle on a compensated delivery route (such as a USPS rural mail route) and suffers an uninsured motorist loss
- **WHY:** Courts find generic "carry persons or property for a fee" exclusions ambiguous when applied to salaried or employee delivery work and construe the ambiguity in the insured's favor, neutralizing the exclusion as a coverage defense.
- **PROOF:** Mooney v. Nationwide Mutual Insurance (N.H. 2003), holding that an uninsured motorist exclusion for "use of any vehicle by an insured to carry persons or property for a fee" was ambiguous and did not exclude coverage for a rural USPS mail deliverer's hit-and-run claim. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INS-041` — personal_auto_occupational_use_misrepresentation (`PRIMARY`)
- **DON'T:** NEVER misclassify a route-delivery job as a management role or omit commercial delivery use when adding a vehicle to a personal auto policy
- **WHEN:** When an applicant or insured adds a vehicle (such as a 1975 Jeep) to a personal auto policy with $300,000 UM limits while using it for regular mail or cargo route delivery
- **WHY:** Misrepresenting route-delivery work as a management job induces the insurer to issue a personal auto policy rather than a higher-premium commercial policy, establishing a material misrepresentation that entitles the insurer to rescind the entire policy even when policy exclusions fail.
- **PROOF:** Mooney v. Nationwide Mutual Insurance (N.H. 2003), affirming rescission of a personal auto policy with $300,000 uninsured motorist limits after the insured reported a USPS "management position" and failed to disclose his 1975 Jeep was used to deliver mail on a rural route. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INS-042` — agent_filled_application_signature_binding (`PRIMARY`)
- **DON'T:** DO NOT sign an agent-completed life insurance application after only a glance without verifying every recorded biometric measurement such as height
- **WHEN:** When an insurance agent fills in application answers and warns that statements are important, may void the policy if incorrect, and should be read before signing
- **WHY:** Even when the insurer's own agent entered the incorrect height, signing the application without correcting it legally binds the insured to the material misstatement, allowing the insurer to void the policy after a subsequent claim such as a non-fatal stroke.
- **PROOF:** Mulrooney v. Life Insurance Co. of the Southwest, C.A. No. N11C-04-192 JAP (Del. Super. Ct. Sept. 3, 2014), holding the insureds bound by an agent-written misstatement of Mrs. Mulrooney's height on a signed application and allowing policy voidance after her stroke four months later. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INS-043` — mediation_advance_clawback_term_sheet (`PRIMARY`)
- **DON'T:** NEVER disburse partial mediation settlement funds on a disputed environmental liability claim without an explicit written reimbursement clause conditioned on a no-coverage judgment
- **WHEN:** When an environmental liability insurer advances interim cleanup funds during mediation under primary and umbrella policies while contesting application misrepresentations or exclusions
- **WHY:** Disbursing millions without an express Payment Term Sheet obligating repayment upon a no-coverage judgment jeopardizes recovery of the advance; securing that clause supports cross-claims for reimbursement and unjust enrichment plus prejudgment attachment on the insured's assets.
- **PROOF:** Santa Clara Waste Water Co. v. Allied World Nat'l Assurance Co. (Cal. Ct. App. 2017), affirming prejudgment attachment under Code Civ. Proc. § 484.090(a) for Allied to recover a $2.5 million partial mediation payout made under a Payment Term Sheet requiring reimbursement upon a no-coverage judgment. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INS-044` — environmental_hazwaste_misrepresentation_exclusion (`PRIMARY`)
- **DON'T:** NEVER represent on an environmental liability application that a facility handles no hazardous waste while drivers mix wastewater with reactive chemicals like sodium chlorite
- **WHEN:** When a wastewater facility and its trucking subsidiary apply for primary ($2M) and umbrella ($5M) environmental liability coverage containing an intentional-noncompliance exclusion
- **WHY:** Falsely stating the operation does not accept, process, transport, or discharge hazardous waste—followed by a chemical explosion and spontaneous-combustion fire from mixing sodium chlorite—triggers misrepresentation and intentional-noncompliance defenses that expose the insured to prejudgment attachment for advanced cleanup payouts.
- **PROOF:** Santa Clara Waste Water Co. v. Allied World Nat'l Assurance Co. (Cal. Ct. App. 2017), affirming prejudgment attachment against SCWW and GCES after a vacuum truck exploded from mixing wastewater with sodium chlorite despite application statements denying hazardous-waste handling. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INS-045` — innocent_coinsured_arson_declaratory_judgment (`PRIMARY`)
- **DON'T:** DO NOT allege bad-faith delay against a homeowner's insurer that withholds payout pending a declaratory judgment action when a co-insured commits arson
- **WHEN:** When joint owners submit a fire proof of loss under a shared homeowner's policy and investigation indicates one co-insured intentionally burned the property while the other is innocent
- **WHY:** Because co-insured arson and claim misrepresentation create a legitimate coverage dispute over the extent of the innocent co-insured's severable interest in policy proceeds, filing a declaratory judgment action defeats bad-faith delay claims on summary judgment.
- **PROOF:** Morton v. Allstate Ins. Co., 486 So. 2d 1263 (Ala. 1986), affirming summary judgment for Allstate on Mary Ann Morton's bad-faith delay claim after Allstate investigated a $36,697.52 fire loss, found Charles Morton intentionally set the fire, and sought declaratory relief regarding the innocent spouse's interest. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INS-046` — malpractice_severability_rescission (`PRIMARY`)
- **DON'T:** NEVER rely on a culpable partner's renewal omission to rescind coverage as to innocent co-insureds when a malpractice policy includes a severability clause.
- **WHEN:** When underwriting or seeking rescission of a multi-insured legal malpractice policy containing a severability clause after one partner fails to disclose known potential claims on a renewal form.
- **WHY:** A severability clause operates to create separate and distinct contracts for each insured; combined with the innocent insured doctrine, a court can only partially rescind the culpable partner's contract while preserving coverage for innocent partners.
- **PROOF:** Illinois State Bar Ass'n Mutual Insurance Co. v. Law Office of Tuzzolino & Terpinas, 2013 IL App (1st) 122660 (reversing judgment and preserving innocent attorney coverage via partial rescission) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INS-070` — reinsurance_late_notice_prejudice (`PRIMARY`)
- **DON'T:** NEVER assume a cedent's late loss notice or omitted notice of an industry settlement agreement automatically forfeits facultative reinsurance coverage under New York law.
- **WHEN:** When a reinsurer raises a late-notice defense under a facultative reinsurance certificate governed by New York law, including multi-month delays or omitted notice of signing the Wellington Agreement.
- **WHY:** Following certification to the New York Court of Appeals (79 N.Y.2d 576), a reinsurer must affirmatively prove actual prejudice resulting from delayed notice to prevail; even a five-month late loss notice and failure to notify the reinsurer of signing the Wellington Agreement did not defeat coverage where the reinsurer failed to prove prejudice.
- **PROOF:** Unigard Security Insurance Co. v. North River Insurance Co., 4 F.3d 1049 (2d Cir. 1993), citing certified holding at 79 N.Y.2d 576 (1992) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INS-071` — facultative_reinsurance_expense_limits (`PRIMARY`)
- **DON'T:** DO NOT reserve, price, or demand facultative reinsurance recoveries assuming the reinsurer must pay loss-adjustment or defense expenses in excess of stated policy liability limits.
- **WHEN:** When cumulative claim and expense costs under a facultative reinsurance certificate exceed the stated reinsurance policy liability limits.
- **WHY:** Although the district court (762 F.Supp. 566) held the facultative reinsurer liable for expense costs exceeding policy liability limits, the Second Circuit reversed in part, holding that the reinsurer is not liable for expenses that exceed the reinsurance policy liability limits.
- **PROOF:** Unigard Security Insurance Co. v. North River Insurance Co., 4 F.3d 1049 (2d Cir. 1993), reversing in part 762 F.Supp. 566 (S.D.N.Y. 1991) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INS-072` — historical_lost_policy_exposure (`PRIMARY`)
- **DON'T:** DO NOT write off long-tail environmental liability exposure or decline reserves solely because physical primary policy documents from prior decades are missing.
- **WHEN:** When insureds face long-tail environmental contamination suits decades after historical policy periods and neither party retains original physical policy contracts.
- **WHY:** In a dedicated jury-waived 'lost policies trial,' the court can establish by secondary evidence that an insurer's predecessors issued multi-year policies (here four policies spanning October 30, 1969 through October 4, 1977), exposing the successor insurer to jury indemnity trials on a $425,000 settlement and unreimbursed defense fee claims.
- **PROOF:** Rubenstein v. Liberty Mutual Insurance, Mass. Super. Ct. (Aug. 23, 1995) (1993 lost policies bench trial establishing four 1969-1977 Royal predecessor policies) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INS-073` — contestability_period_rescission (`PRIMARY`)
- **DON'T:** DO NOT abandon rescission of a disability policy inside the two-year contestability period merely because the undisclosed medical history involves a different body part than the claimed disability.
- **WHEN:** When a disability income policyholder files a claim within the two-year contestability window and investigation reveals undisclosed prior surgeries or contemplated procedures unrelated to the disabling condition.
- **WHY:** A lack of causal nexus between the omitted condition (e.g., an undisclosed right medial meniscectomy and ongoing knee surgical consultations) and the claimed disability (severe lower back condition) does not mean the insurer was unaffected; the New Jersey Appellate Division reversed a motion judge who denied summary judgment rescission on that rationale.
- **PROOF:** Weinstein v. Mutual Benefit Life in Rehabilitation (N.J. Super. Ct. App. Div. 1998-07-10) — Appellate Division reversed judgment of $81,508 where insured claimed lower back disability within the two-year contestability period after omitting a 1981 right medial meniscectomy and ongoing knee surgery discussions. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INS-074` — policy_reformation_vs_rescission (`PRIMARY`)
- **DON'T:** DO NOT accept equitable policy reformation as a substitute remedy for full rescission when material income and medical history misrepresentations are uncovered during contestability.
- **WHEN:** When an insured seeks benefits within a policy's two-year contestability clause after omitting material medical history and misstating income on the disability application.
- **WHY:** Treating equitable reformation as preferable to rescission deprives the insurer of its contractual and legal right to void coverage obtained through material misstatements during the contestability period, which the New Jersey Appellate Division rejected by reversing the trial court's $81,508 judgment for the insured.
- **PROOF:** Weinstein v. Mutual Benefit Life in Rehabilitation (N.J. Super. Ct. App. Div. 1998-07-10) — reversed the motion judge's ruling that reformation was a more equitable remedy than rescission and denial of Mutual Benefit's summary judgment counterclaim. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INS-075` — mortgage_insurance_economic_loss_rule (`PRIMARY`)
- **DON'T:** DO NOT plead or rely on tort or statutory claims to recover from lenders or securitization trustees for origination and underwriting breaches already governed by mortgage insurance contracts.
- **WHEN:** When a mortgage insurer sues affiliated mortgage originators and a securitization trustee over alleged underwriting or policy-related misconduct covered by an existing insurance contract.
- **WHY:** The economic loss rule generally bars tort claims for contractual breaches, causing courts to dismiss tort and reasserted statutory claims in their entirety and restricting the insurer's viable remedies to breach of contract and breach of the implied covenant.
- **PROOF:** United Guaranty Mortgage Indemnity Co. v. Countrywide Financial Corp., 660 F. Supp. 2d 1163 (C.D. Cal. 2009) — court granted motions to dismiss reasserted tort and statutory claims in the Amended Complaint in their entirety under the economic loss rule while contract and implied-covenant claims survived. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INS-076` — agent_application_omission_estoppel (`PRIMARY`)
- **DON'T:** NEVER allow a selling agent completing a life insurance application to instruct an applicant to omit a disclosed prior medical event based on an asserted company age-cutoff practice.
- **WHEN:** When an applicant orally discloses an older medical condition (such as a heart attack seven years earlier) during application intake and the agent records answers while advising that conditions over five years old are disregarded.
- **WHY:** An insurer cannot obtain summary judgment denying policy proceeds based on the resulting omission when the applicant disclosed the condition to the selling agent and relied on the agent's representation; the Utah Supreme Court reversed summary judgment for Prudential on a $300,000 mortgage life policy.
- **PROOF:** Hardy v. Prudential Insurance Co. of America, 763 P.2d 761 (Utah 1988) — reversed and remanded summary judgment for Prudential where agent Wayne Rigby told applicant Lynn Hardy his 1974 heart attack did not have to be listed under an alleged five-year disregard practice. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INS-077` — duty_to_defend_reservation_of_rights (`PRIMARY`)
- **DON'T:** NEVER refuse an insured's defense outright while litigating a declaratory judgment to void a policy over application misstatements or disputed employer coverage.
- **WHEN:** When an insured is sued by a third party (such as a crew member under the Jones Act) and the insurer disputes policy validity over ownership or home-port representations and challenges employer status.
- **WHY:** If the court finds the policy enforceable after trial, refusing to defend under a reservation of rights breaches the contractual duty to defend and exposes the insurer to damages for the insured's settlement ($600,000) and substantial defense attorneys' fees and costs.
- **PROOF:** Connecticut Indemnity Co. v. Perrotti, 390 F. Supp. 2d 158 (D. Conn. 2005) — after bench trial, court held the 121-foot yacht policy enforceable and ruled CIC breached the policy by failing to defend under a reservation of rights in a Jones Act suit settled for $600,000. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INS-078` — auto_underwriting_household_co_owners (`PRIMARY`)
- **DON'T:** DO NOT treat undisclosed joint vehicle ownership by household youths or youths temporarily away from home and their driving convictions as immaterial under statutory auto rescission rules.
- **WHEN:** When an auto liability applicant insures multiple vehicles without identifying youthful children who co-own insured vehicles or are temporarily away from home, omitting speeding and alcohol-related convictions.
- **WHY:** Misconstruing statutory materiality (such as 24-A M.R.S.A. § 2411) to excuse undisclosed joint ownership with high-risk young drivers who hold multiple speeding, unnecessary tire noise, failure-to-keep-right, and BAC 0.02+ convictions misprices auto liability risk and constitutes reversible legal error.
- **PROOF:** York Mutual Insurance Co. v. Bowman, 746 A.2d 906, 2000 ME 27 (Me. 2000) — vacated Superior Court judgment denying rescission where applicant omitted sons Chad (age 17, two speeding convictions) and Shawn (age 20, four convictions including BAC 0.02+) who jointly owned two of five vehicles. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INS-079` — criminal_plea_collateral_rescission (`PRIMARY`)
- **DON'T:** DO NOT withhold summary-judgment rescission of a professional liability policy out of concern for third-party claimants when a physician's criminal guilty plea admissions prove pre-application knowledge of a fatal overdose and coroner inquiry.
- **WHEN:** When a physician applies for malpractice coverage after a patient's overdose death, prior prescribing warnings, and a coroner's medical-records request, and later pleads guilty to criminal charges including involuntary manslaughter.
- **WHY:** Factual admissions supporting a criminal guilty plea bind the insured and legally compel rescission of the liability policy on summary judgment, even though the court explicitly recognizes that rescinding the policy does not inure to the benefit of the deceased patient's family or other injured third parties.
- **PROOF:** Medchoice Retention Grp., Inc. v. Rand (D. Nev. 2018-09-25) — granted summary judgment for rescission against M.D. Rand after his involuntary manslaughter guilty plea, where December 2015 application followed an October 2, 2015 coroner records request and patient Michael Yenick's oxycodone overdose death. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INS-080` — post_loss_fraud_voiding (`PRIMARY`)
- **DON'T:** DO NOT ignore or under-investigate false statements made by the policy applicant during post-loss claims handling even when pre-loss application misstatements are contested.
- **WHEN:** When a homeowners insurer investigates a property loss and faces breach-of-contract and bad-faith claims from a plaintiff tied to a policy obtained by another individual who makes multiple post-loss misstatements.
- **WHY:** Multiple misrepresentations during the post-loss investigation that evidence an actual intent to deceive independently void the homeowners policy and entitle the insurer to summary judgment defeating both breach-of-contract and bad-faith claims.
- **PROOF:** Baker v. Travelers Insurance Co. (N.D. Ala. 2016-09-13) — Judge Kallon granted summary judgment to Travelers on all breach-of-contract and bad-faith claims because multiple misrepresentations by policyholder Soquetta Griffin during the post-loss investigation evidenced actual intent to deceive. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INS-081` — delivery_health_condition_precedent (`PRIMARY`)
- **DON'T:** NEVER omit an explicit condition precedent requiring the insured's health at policy delivery to match application representations in life insurance contracts.
- **WHEN:** When underwriting and drafting life insurance policies where an applicant's health may deteriorate or reveal undisclosed conditions between application submission and physical policy delivery.
- **WHY:** Without a delivery-health condition precedent, the insurer must rely on proving material misrepresentation or lack of insurable interest, both of which frequently fail summary judgment on disputed facts; an unsatisfied health-at-delivery condition precedent means the contract never took effect as a matter of law.
- **PROOF:** Berger v. Manhattan Life Insurance Co., 805 F. Supp. 1097 (S.D.N.Y. 1992) — granted summary judgment to Manhattan Life and American International solely because the condition precedent that Seppinni's health at delivery match the application was not satisfied as a matter of law. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INS-082` — life_rescission_summary_judgment_defenses (`PRIMARY`)
- **DON'T:** DO NOT rely exclusively on application misrepresentation and lack-of-insurable-interest defenses to win summary judgment against a disputed life insurance claim.
- **WHEN:** When moving for summary judgment to defeat unpaid benefit claims under life insurance policies where factual disputes surround what the insured disclosed or the beneficiary's insurable interest.
- **WHY:** Evidence supporting material application misrepresentations and absence of insurable interest at policy issuance can be ruled insufficient as a matter of law at summary judgment, forcing the insurer to trial unless an independent contractual condition precedent (such as unchanged health at delivery) defeats policy formation.
- **PROOF:** Berger v. Manhattan Life Insurance Co., 805 F. Supp. 1097 (S.D.N.Y. 1992) — Judge Sand expressly held that the defendants' evidence on (1) material application misrepresentations and (2) lack of insurable interest was insufficient to sustain summary judgment, granting judgment only on the condition precedent. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INS-083` — application_attachment_rescission_bar (`PRIMARY`)
- **DON'T:** NEVER raise applicant fraud or misrepresentation to defend a policy rescission in California unless the application was physically attached to or endorsed on the policy when issued.
- **WHEN:** When underwriting, administering, or rescinding California life or health insurance policies subject to California Insurance Code §§ 10113 and 10381.5.
- **WHY:** California Insurance Code §§ 10113 and 10381.5 strip an insurer of any fraud defense based on application statements that were neither attached to nor endorsed on the issued policy, rendering post-claims rescission unenforceable regardless of applicant misstatements.
- **PROOF:** Ticconi v. Blue Shield of California Life & Health Ins. Co., 157 Cal. App. 4th 707, 68 Cal. Rptr. 3d 785 (Cal. Ct. App. Dec. 4, 2007) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INS-084` — ucl_equitable_defense_bar (`PRIMARY`)
- **DON'T:** NEVER assert equitable defenses such as unclean hands or fraud to defeat a California Unfair Competition Law (§ 17200) claim challenging unlawful policy rescissions.
- **WHEN:** When defending an insurer against a California Business & Professions Code § 17200 (UCL) action alleging statutory violations in underwriting or rescission.
- **WHY:** Under California appellate precedent, equitable defenses cannot be used to defeat a statutory UCL cause of action as a matter of law, causing trial-court rulings that credit unclean hands or fraud defenses against UCL liability to be reversed.
- **PROOF:** Ticconi v. Blue Shield of California Life & Health Ins. Co., 157 Cal. App. 4th 707, 68 Cal. Rptr. 3d 785 (Cal. Ct. App. Dec. 4, 2007) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INS-085` — class_certification_fraud_predominance (`PRIMARY`)
- **DON'T:** DO NOT oppose Proposition 64 UCL class certification by arguing individual insured fraud issues predominate when statutory non-attachment bars the fraud defense.
- **WHEN:** When opposing class certification under Proposition 64 in a California UCL suit over rescissions of policies issued without attached or endorsed applications.
- **WHY:** Because Insurance Code §§ 10113 and 10381.5 preclude the fraud defense when applications are unattached and unendorsed, and equitable defenses cannot defeat a UCL claim, individual fraud questions drop out and cannot predominate over common liability issues.
- **PROOF:** Ticconi v. Blue Shield of California Life & Health Ins. Co., 157 Cal. App. 4th 707, 68 Cal. Rptr. 3d 785 (Cal. Ct. App. Dec. 4, 2007) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INS-086` — integration_clause_fraud_inducement (`PRIMARY`)
- **DON'T:** NEVER assume a policy's "declarations" integration clause bars rescission for application fraud merely because the application was not made part of the issued policy.
- **WHEN:** When evaluating or litigating rescission of an auto liability policy where the application containing false health disclosures was not incorporated into the policy.
- **WHY:** Where fraudulent misrepresentation or concealment in the application induces the contract of insurance itself, the policy's integration provision does not apply as a matter of law to shield the contract from rescission for fraud in the inducement.
- **PROOF:** Brook J. Jones and J. Fred Jones v. State Farm Mutual Automobile Insurance Company, 402 F.2d 65 (5th Cir. Oct. 14, 1968), adhering to 343 F.2d 55 ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INS-087` — third_party_creditor_rescission_exposure (`PRIMARY`)
- **DON'T:** DO NOT assume injured third-party judgment creditors retain enforceable coverage under an auto liability policy when the insured concealed congenital physical defects on the application.
- **WHEN:** When third-party accident claimants obtain judgments against a defaulting insured who answered "no" to application physical-defect questions despite lifelong epilepsy.
- **WHY:** A jury verdict and declaratory judgment validating policy rescission for fraudulent concealment of a material physical defect extinguishes the insurer's obligation not only to the defaulting policyholder, but also to any judgment creditors claiming under the policy.
- **PROOF:** Brook J. Jones and J. Fred Jones v. State Farm Mutual Automobile Insurance Company, 402 F.2d 65 (5th Cir. Oct. 14, 1968) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INS-088` — pleading_stage_integration_trap (`PRIMARY`)
- **DON'T:** NEVER rely on judgment on the pleadings to defeat an insurer's fraudulent-concealment rescission claim solely because the application was omitted from an integrated policy.
- **WHEN:** When third-party judgment creditors challenge an insurer's declaratory-judgment rescission action after the policyholder defaults and the application is unattached.
- **WHY:** A district court's judgment on the pleadings treating the declarations clause as a bar to unattached-application fraud is reversible legal error on appeal, exposing claimants to remand and an adverse jury verdict sustaining full policy rescission.
- **PROOF:** Brook J. Jones and J. Fred Jones v. State Farm Mutual Automobile Insurance Company, 402 F.2d 65 (5th Cir. Oct. 14, 1968), noting prior reversal at 343 F.2d 55 ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INS-089` — sole_ownership_fractional_interest_forfeiture (`PRIMARY`)
- **DON'T:** DO NOT issue or accept a sole-name fire policy when the named insured owns only a fractional share (e.g., 1/8) and minor co-owners hold the rest without stating it in the written policy.
- **WHEN:** When insuring co-owned property under a fire policy containing unconditional sole-ownership and interest-disclosure conditions (such as Sections 4 and 14).
- **WHY:** Policy conditions requiring entire, unconditional, and sole ownership and full disclosure of any lesser insurable interest form part of the contract and render coverage void if a 1/8 co-owner omits the remaining 7/8 share held by a minor child.
- **PROOF:** Adema v. Lafayette Fire Insurance (Supreme Court of Louisiana, May 15, 1884) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INS-090` — unreferenced_sheet_conditions_estoppel (`PRIMARY`)
- **DON'T:** NEVER treat forfeiture conditions printed on the opposite half of a policy sheet or on the policy face as unenforceable merely because the main body lacks an explicit cross-reference.
- **WHEN:** When underwriting or contesting property policy conditions printed on a split sheet or on the face of an accepted fire insurance contract.
- **WHY:** When a policy is printed on one half of a sheet and conditions on the other, those conditions are construed together as part of the contract even without cross-reference, and accepting a policy with face-printed conditions estops the assured from denying assent.
- **PROOF:** Adema v. Lafayette Fire Insurance (Supreme Court of Louisiana, May 15, 1884) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INS-091` — policy_transferee_title_defect_risk (`PRIMARY`)
- **DON'T:** NEVER accept transfer of an existing fire insurance policy without auditing whether the original insured held unconditional sole ownership matching the policy's title disclosures.
- **WHEN:** When taking an assignment or transfer of a $1,500 property policy containing sole-ownership and interest-disclosure voidness clauses after issuance to an individual.
- **WHY:** Because Sections 4 and 14 void the policy at inception when the original insured fails to disclose partial ownership (owning only 1/8 while a minor child owns 7/8), a subsequent transferee suing after a fire loss faces an adverse defense judgment on the void contract.
- **PROOF:** Adema v. Lafayette Fire Insurance (Supreme Court of Louisiana, May 15, 1884) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INS-092` — statutory_auto_termination_vs_rescission (`PRIMARY`)
- **DON'T:** DO NOT assume unilateral common-law rescission and premium refund for undisputed driving-record fraud avoids administrative reinstatement under Pennsylvania Act 78.
- **WHEN:** When an insurer discovers material driving-record misrepresentations (speeding fine and license suspension) after an early claim on an issued Pennsylvania auto policy and unilaterally rescinds.
- **WHY:** Refusing an early $878 vandalism claim and unilaterally notifying the insured of rescission with a premium return outside Act 78 termination rules allowed the insured to seek Section 8 review, resulting in a PA Insurance Commissioner order to reinstate the policy until terminated under Act 78.
- **PROOF:** Metropolitan Property & Liability Insurance Co. v. Commonwealth of Pennsylvania, Insurance Commissioner, 97 Pa. Commw. 219, 509 A.2d 1346 (Pa. Commw. Ct. May 13, 1986) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `INS-099` — medical_necessity_evidence_review (`PRIMARY`)
- **DON'T:** DO NOT base medical-necessity coverage mandates solely on treating physicians' clinical intuition without randomized or sham-controlled efficacy evidence.
- **WHEN:** When an insurer, PBM, or health technology assessment body evaluates whether an established high-cost procedure warrants routine reimbursement.
- **WHY:** Clinicians can be genuinely convinced a widely performed intervention helps patients even when it has zero physiological benefit over placebo—as demonstrated when sham-surgery trials proved knee arthroscopy ineffective for certain patients—wasting premium pools on non-efficacious care.
- **PROOF:** HN practitioner DanBC on evidence-based coverage oversight (HN item 20601011): cites landmark sham-surgery trials for knee arthroscopy showing doctors' certainty failed empirical placebo testing. ([source](https://news.ycombinator.com/item?id=20601011))

### `INS-100` — aca_mlr_underwriting_margins (`PRIMARY`)
- **DON'T:** DO NOT model or incentivize health-plan profitability by assuming unlimited claim denials can be retained as underwriting profit or executive performance bonuses.
- **WHEN:** When structuring insurer financial incentives, pricing plans, or projecting underwriting margins under ACA Medical Loss Ratio (MLR) regulations.
- **WHY:** Pre-ACA carriers could deny claims aggressively and convert the retained premium spread directly into executive bonuses, whereas ACA MLR rules mandate that a minimum percentage of collected premiums be spent on actual healthcare claims, capping pure denial-driven margin expansion.
- **PROOF:** HN practitioner fencepost on ACA underwriting rules (HN item 20601011): explains that requiring insurers to pay a minimum percentage of premiums toward healthcare ended the pre-ACA model of denying claims to fund executive performance bonuses. ([source](https://news.ycombinator.com/item?id=20601011))

### `INS-001` — adverse_selection_and_pricing (`ENCYC`)
- **DON'T:** NEVER offer a single pooled price for heterogeneous-quality risks or goods when only the counterparty observes true quality.
- **WHEN:** Markets or insurance pools operating under one-sided asymmetric information where quality or risk level is private to the seller or applicant and unobservable to the buyer or underwriter.
- **WHY:** Because the uninformed party cannot verify quality, its willingness to pay drops below the true value of high-quality offerings to price in the risk of hidden "lemons"; high-quality holders refuse the discounted price and exit, concentrating low-quality risks until mutually beneficial trades collapse into market failure.
- **PROOF:** George Akerlof's "The Market for 'Lemons'" adverse selection model and life insurance adverse selection documented since the 1860s. ([source](https://en.wikipedia.org/wiki/Adverse_selection))

### `INS-002` — bond_financial_guaranty (`ENCYC`)
- **DON'T:** NEVER allow a statutory financial guaranty ("monoline") bond insurer to simultaneously underwrite life, health, or property-and-casualty insurance lines.
- **WHEN:** Licensing, structuring, or capitalizing a bond ("financial guaranty") insurer under statutory monoline rules.
- **WHY:** Statutes restrict bond insurers to monoline status specifically to forbid participation in unrelated lines (life, health, P&C) whose claim shocks could cross-contaminate and impair reserves backing guaranteed principal and interest payments.
- **PROOF:** Statutory monoline insurance regulation governing bond/financial guaranty insurers ("the monolines") separating bond wraps from life, health, and P&C lines. ([source](https://en.wikipedia.org/wiki/Bond_insurance))

### `INS-003` — bond_financial_guaranty (`ENCYC`)
- **DON'T:** DO NOT pay a bond insurance premium for credit enhancement when the insurer's claims-paying rating does not exceed the security's underlying ("shadow") rating.
- **WHEN:** Evaluating lump-sum or installment premiums for financial guaranty credit enhancement relative to issuer interest savings or security value uplift.
- **WHY:** Because a wrapped security takes the higher of the guarantor's claims-paying rating or its unenhanced shadow rating, buying a wrap from an insurer rated at or below the bond's shadow rating delivers zero rating uplift, zero interest savings, and negative net economics after premium cost.
- **PROOF:** Bond credit-enhancement rating rule: insured security rating equals max(insurer claims-paying rating, underlying shadow rating). ([source](https://en.wikipedia.org/wiki/Bond_insurance))

### `INS-004` — capital_adequacy_and_hedging (`ENCYC`)
- **DON'T:** NEVER sell mass volumes of unhedged insurance protection without offsetting hedges or matched risk-bearing capacity.
- **WHEN:** Underwriting large-scale commercial, casualty, or financial insurance portfolios exposed to correlated systemic crises.
- **WHY:** Unhedged liabilities trigger simultaneously without offsetting hedge cash flows during a systemic shock, exhausting insurer capital and liquidity and forcing insolvency or state takeover.
- **PROOF:** AIG's 2008 collapse—attributed by the Financial Crisis Inquiry Commission to mass sales of unhedged insurance—requiring a $180 billion U.S. Federal Reserve bailout, controlling government ownership, and $205 billion in restructuring repayments through 2012. ([source](https://en.wikipedia.org/wiki/American_International_Group))

### `INS-005` — catastrophe_and_contract_liability (`ENCYC`)
- **DON'T:** NEVER treat a standard contractual force majeure clause as a permanent discharge of performance obligations.
- **WHEN:** An extraordinary event beyond the parties' control prevents fulfillment of an active contract containing a standard force majeure clause.
- **WHY:** In practice, most force majeure clauses do not permanently excuse non-performance but merely suspend obligations for the duration of the event, putting a party in breach if it refuses to resume performance once the force majeure subsides.
- **PROOF:** Contract-law doctrine governing force majeure clauses across war, strike, riot, crime, epidemic, natural disaster, and sudden legal change events. ([source](https://en.wikipedia.org/wiki/Force_majeure))

### `INS-006` — catastrophe_and_contract_liability (`ENCYC`)
- **DON'T:** NEVER invoke force majeure to excuse contractual non-performance caused by your own negligence or malfeasance.
- **WHEN:** A contracting party fails to meet obligations after its own negligent operations or misconduct materially impaired performance.
- **WHY:** Force majeure covers only extraordinary events beyond a party's reasonable control; adverse effects caused by the party's own negligence or malfeasance fail that threshold test and leave full breach liability intact.
- **PROOF:** Contract-law force majeure exclusion barring relief where a party's negligence or malfeasance materially impairs its ability to perform. ([source](https://en.wikipedia.org/wiki/Force_majeure))

### `INS-007` — catastrophe_and_contract_liability (`ENCYC`)
- **DON'T:** DO NOT rely on force majeure to excuse cancellation or non-performance caused by ordinary, predictable natural forces such as routine rain.
- **WHEN:** Executing weather-exposed contracts (such as outdoor public events) without a specific contractual weather-cancellation clause.
- **WHY:** Force majeure excludes usual and natural consequences of external forces; ordinary predictable rain is foreseeable rather than extraordinary, so canceling under force majeure leaves the canceling party liable for breach.
- **PROOF:** Contract-law outdoor public event cancellation rule classifying ordinary predictable rain as outside force majeure. ([source](https://en.wikipedia.org/wiki/Force_majeure))

### `INS-008` — catastrophe_and_contract_liability (`ENCYC`)
- **DON'T:** NEVER expect force majeure protection for a flash flood or torrential-rain disruption if the venue was sited on a known flood plain or in a known torrential-rain area.
- **WHEN:** Selecting or contracting outdoor venues or physical sites in areas with documented flood-plain or torrential-rain exposure.
- **WHY:** While a flash flood damaging a venue normally qualifies as force majeure, pre-existing site knowledge of flood-plain or torrential-rain risk removes the element of unforeseeability beyond reasonable control and voids force majeure immunity.
- **PROOF:** Contract-law flood-plain exception barring force majeure relief for flash-flood event cancellations on known flood plains or torrential-rain zones. ([source](https://en.wikipedia.org/wiki/Force_majeure))

### `INS-009` — catastrophe_and_contract_liability (`ENCYC`)
- **DON'T:** DO NOT invoke a general force majeure clause to excuse or reallocate a risk specifically contemplated elsewhere in the contract.
- **WHEN:** A contract already contains express terms governing cancellation, suspension, or liability for a named contingency (e.g., an explicit rain-cancellation clause).
- **WHY:** Force majeure does not apply to circumstances specifically contemplated in the agreement; express risk-allocation provisions supersede general force majeure relief and enforce the contract's stated remedies.
- **PROOF:** Contract-law exclusion denying force majeure relief where an outdoor event contract expressly permits or requires cancellation for rain. ([source](https://en.wikipedia.org/wiki/Force_majeure))

### `INS-010` — catastrophe_and_contract_liability (`ENCYC`)
- **DON'T:** NEVER conflate "act of God" with a contractual force majeure clause as legally interchangeable doctrines.
- **WHEN:** Drafting or litigating liability excuses involving natural disasters alongside human-made disruptions (war, strikes, riots, sudden legal changes).
- **WHY:** Acts of God and force majeure remain legally distinct categories; force majeure encompasses non-natural extraordinary events and operates under contract-specific suspension rules, so treating them as identical misstates scope and legal defenses.
- **PROOF:** Contract-law distinction holding that acts of God remain legally distinct from force majeure clauses even when included within them. ([source](https://en.wikipedia.org/wiki/Force_majeure))

### `INS-011` — catastrophe_and_contract_liability (`ENCYC`)
- **DON'T:** DO NOT assume mere increased difficulty or hazard automatically triggers force majeure when performance remains possible.
- **WHEN:** Asserting force majeure under international-law obligations or borderline commercial disruptions such as unusually heavy rain that impedes but does not prevent performance.
- **WHY:** Under international law, force majeure requires an irresistible force making performance materially impossible, while commercial cases where performance is merely more difficult fall into fact-intensive borderline disputes rather than assured legal excuse.
- **PROOF:** Borderline heavy-rain contract-law standard ("significantly more difficult, but not impossible") and the international-law requirement that force majeure render fulfillment "materially impossible." ([source](https://en.wikipedia.org/wiki/Force_majeure))

### `INS-012` — credit_derivatives_cds (`ENCYC`)
- **DON'T:** NEVER treat a Credit Default Swap (CDS) as regulated indemnity insurance or assume the protection buyer holds an insurable interest in the underlying debt.
- **WHEN:** Over-the-counter credit derivative trading under ISDA forms, especially post-2000 US regulatory exemption.
- **WHY:** Unlike indemnity insurance, CDSs require neither debt ownership nor an actual suffered loss and fall outside insurance regulation, allowing "naked" speculative buyers to dominate the market and scale credit exposure far beyond the underlying debt's face value.
- **PROOF:** 2000 US statutory exemption of CDSs from regulation and market dominance of "naked" CDS contracts (buyers not owning the debt) held by speculators by 2002 under ISDA standard forms. ([source](https://en.wikipedia.org/wiki/Credit_default_swap))

### `INS-013` — credit_derivatives_cds (`ENCYC`)
- **DON'T:** NEVER sell concentrated bilateral CDS protection in an opaque, non-cleared market without central clearing and systemic counterparty transparency.
- **WHEN:** Writing bilateral OTC credit default swaps without central clearinghouses or aggregate market position visibility.
- **WHY:** Lack of transparency hides concentrated protection-seller obligations across interconnected counterparties; when correlated credit events (bankruptcy or failure to pay) trigger simultaneous payouts, unreserved sellers suffer systemic insolvency requiring emergency state intervention.
- **PROOF:** 2008 financial crisis collapse of the $62.2 trillion end-2007 bilateral CDS market, forcing an $85 billion US government loan to bail out major protection seller AIG. ([source](https://en.wikipedia.org/wiki/Credit_default_swap))

### `INS-014` — management_liability_underwriting (`ENCYC`)
- **DON'T:** NEVER rely on Directors and Officers (D&O) liability insurance to indemnify losses arising from intentional illegal acts.
- **WHEN:** Directors, officers, or organizations facing claims or judgments for deliberate unlawful conduct committed in an official corporate capacity.
- **WHY:** Although D&O policies cover alleged wrongful acts and may advance defense costs, intentional illegal acts are typically excluded from coverage, stripping executives and the company of indemnification once intentional illegality is established.
- **PROOF:** Standard D&O liability policy exclusions barring indemnification for intentional illegal acts by corporate directors or officers. ([source](https://en.wikipedia.org/wiki/Directors_and_officers_liability_insurance))

### `INS-015` — moral_hazard_and_incentives (`ENCYC`)
- **DON'T:** NEVER assume an insured party will maintain pre-coverage risk discipline after insurance shifts full loss costs away from it under unobservable behavior.
- **WHEN:** Post-transaction insurance contracts where the insured knows more about its intentions than the cost-bearing insurer and does not bear full downside costs.
- **WHY:** Once the transaction transfers financial consequences to the insurer, asymmetric information gives the insured a direct incentive to increase risk exposure after binding coverage, degrading loss experience to the detriment of the cost-bearing party.
- **PROOF:** Economic moral hazard theory detailing post-transaction behavioral shifts by insured corporations taking higher risks when insurance covers associated costs. ([source](https://en.wikipedia.org/wiki/Moral_hazard))

### `INS-016` — moral_hazard_and_incentives (`ENCYC`)
- **DON'T:** NEVER delegate risk-bearing decisions to an agent with misaligned incentives while the agent holds private information about its actions or intentions.
- **WHEN:** Principal–agent relationships in which an agent acts on a principal's behalf, costs fall on the principal, and the principal cannot fully observe the agent's actions or intentions.
- **WHY:** Because the agent does not bear the full cost of failure and its behavior is unobservable, misaligned incentives induce the agent to take excessive risk relative to the principal's tolerance.
- **PROOF:** Agency theory principal–agent moral hazard model where unaligned agent incentives and private information drive excessive risk-taking against the principal. ([source](https://en.wikipedia.org/wiki/Moral_hazard))

### `INS-017` — reinsurance_capacity (`ENCYC`)
- **DON'T:** DO NOT attempt to expand a primary insurer's policy-writing volume beyond its balance-sheet underwriting capacity without ceding policy liabilities through reinsurance.
- **WHEN:** Primary insurance carriers operating near statutory or capital-backed underwriting capacity limits.
- **WHY:** Retained policy liabilities directly consume the primary insurer's underwriting capacity ceiling, capping new policy issuance; ceding all or part of policy risk to a reinsurer removes those assumed liabilities from the primary insurer's capacity count and unlocks room to underwrite additional policies.
- **PROOF:** Reinsurance capacity-relief rule: liabilities assumed by a reinsurer in exchange for cash or a percentage of policy premiums no longer count against the primary insurer's underwriting capacity. ([source](https://en.wikipedia.org/wiki/Reinsurance))

### `INS-018` — risk_pooling_and_plan_design (`ENCYC`)
- **DON'T:** NEVER structure insurance plans with pooled premiums that allow lower-risk policyholders to switch plans or drop coverage without risk-adjustment or retention mechanisms.
- **WHEN:** Voluntary or multi-plan insurance markets (such as health insurance pools) where lower-risk members pay pooled rates above their individual risk.
- **WHY:** Lower-risk policyholders exit for cheaper policies or uninsurance, raising the average risk of the remaining covered population; insurers must rapidly raise premiums, triggering further defections by remaining lower-risk members until costs supposedly covered by insurance are pushed back onto the insured.
- **PROOF:** Cutler and Zeckhauser (1998), "Adverse Selection in Health Insurance," defining the "adverse selection death spiral." ([source](https://en.wikipedia.org/wiki/Death_spiral_%28insurance%29))

### `INS-019` — self_insurance_compliance (`ENCYC`)
- **DON'T:** DO NOT self-insure statutory compulsory lines or regulated benefit exposures without verifying legal permissibility and obtaining required special self-insurance licenses.
- **WHEN:** Operating in jurisdictions with mandatory third-party auto liability laws or sponsoring regulated lines such as employee benefits insurance.
- **WHY:** Compulsory third-party statutes legally prohibit unapproved self-retention outright, and self-insuring regulated benefit programs without the required special license violates regulatory authorization requirements.
- **PROOF:** Statutory compulsory insurance restrictions (e.g., mandatory third-party car insurance in certain jurisdictions) and special licensing mandates for self-insured employee benefits insurance. ([source](https://en.wikipedia.org/wiki/Self-insurance))

### `INS-020` — self_insurance_reserving (`ENCYC`)
- **DON'T:** NEVER treat unreserved risk retention ("going bare") as self-insurance without funding captive or on-balance-sheet provisions calibrated to actuarial data and the law of large numbers.
- **WHEN:** Organizations replacing commercial insurance policies with internal risk retention to save on commercial carrying-costs.
- **WHY:** Savings come only from eliminating commercial insurer carrying-costs, not from eliminating expected loss funding; skipping actuarially provisioned reserves leaves future claims unfunded and forces emergency liquidation of operating assets when losses hit.
- **PROOF:** Prudent self-insurance reserving rule requiring captive or on-balance-sheet provisions sized via actuarial calculations and the law of large numbers to match future uncertain losses. ([source](https://en.wikipedia.org/wiki/Self-insurance))

### `INS-021` — subrogation_recovery (`ENCYC`)
- **DON'T:** DO NOT assume an indemnity payout or debt satisfaction extinguishes legal recovery rights against a third party, nor assume subrogation requires an express contractual clause.
- **WHEN:** Third-party insurers or second creditors (subrogees) paying claims or satisfying obligations on behalf of an insured or primary obligee (subrogor).
- **WHY:** Subrogation typically arises automatically by operation of law or statute—not solely by contract—transferring and keeping alive the subrogor's subsisting or revived legal rights so the subrogee can enforce debt or damage collection for its own benefit.
- **PROOF:** Common-law equitable doctrine of subrogation developed in the English Court of Chancery (with analogous civil-law doctrines), operating by law, statute, or agreement between subrogee and subrogor. ([source](https://en.wikipedia.org/wiki/Subrogation))

### `INS-022` — title_insurance (`ENCYC`)
- **DON'T:** NEVER assume recording a deed at a US state recorder of deeds office grants indefeasible title or eliminates the need for title insurance.
- **WHEN:** Acquiring real property or originating real-estate-backed mortgages in US jurisdictions using county/state recorders of deeds.
- **WHY:** Unlike indefeasible title registration systems outside the US, US state recorders of deeds generally do not guarantee indefeasible title, leaving un-insured owners and lenders exposed to prior title defects, mortgage unenforceability, and title-attack litigation costs.
- **PROOF:** US deed recording framework contrasted with guaranteed land registration systems (prompting formation of the first title insurer, Law Property Assurance and Trust Society, in Pennsylvania in 1853). ([source](https://en.wikipedia.org/wiki/Title_insurance))

### `INS-023` — title_insurance (`ENCYC`)
- **DON'T:** NEVER assume a mortgage lender's loan title policy provides any defense or financial loss coverage for the property buyer/owner.
- **WHEN:** Closing a financed real estate purchase where an institutional mortgage lender mandates a lender's title policy.
- **WHY:** A loan policy protects solely the lender's collateral interest in the mortgage loan and provides zero coverage for the buyer/owner; without purchasing a separate owner policy, the buyer bears full monetary loss and legal defense costs from title defects.
- **PROOF:** US/Canada title insurance dual-policy structure separating lender loan policies from independent buyer owner policies (often issued together at a simultaneous-issue discount). ([source](https://en.wikipedia.org/wiki/Title_insurance))

### `INS-024` — underinsurance_average (`ENCYC`)
- **DON'T:** NEVER underinsure property (Sum Insured < Current Value) on a policy subject to the condition of average while expecting partial losses up to Sum Insured to be paid in full.
- **WHEN:** Partial loss claims on property or indemnity policies containing an average/underinsurance clause where Sum Insured is less than Current Value.
- **WHY:** Insurers price premiums on total-destruction exposure; under the condition of average, Sum Insured is paid in full only upon total destruction, while more frequent partial losses are reduced pro rata by (Sum Insured / Current Value), forcing the policyholder to absorb the proportional shortfall even on claims below Sum Insured.
- **PROOF:** Condition of average / US underinsurance / Commonwealth pro rata condition of average formula: Payout = Adjusted Loss * (Sum Insured / Current Value). ([source](https://en.wikipedia.org/wiki/Condition_of_average))

## Tier A — Empirical Failure Modes & Postmortems (79)

### `INS-047` — parisian_ruin_hjb_control (`PRIMARY`)
- **DON'T:** DO NOT apply standard continuous-Hamiltonian viscosity comparison theorems to HJB equations minimizing exponential Parisian ruin
- **WHEN:** Controlling surplus via mean-variance-priced reinsurance to minimize discounted exponential Parisian ruin probability in a classical risk model
- **WHY:** The Hamilton-Jacobi-Bellman Hamiltonian exhibits a discontinuity that invalidates standard comparison principle proofs for viscosity solutions, requiring stochastic Perron's method instead.
- **PROOF:** Minimizing the Discounted Probability of Exponential Parisian Ruin via Reinsurance (arXiv:2001.08344v2): proves uniqueness via stochastic Perron's method due to Hamiltonian discontinuity. ([source](http://arxiv.org/abs/2001.08344v2))

### `INS-048` — reinsurance_adverse_selection_screening (`PRIMARY`)
- **DON'T:** DO NOT offer quota-share reinsurance menus to screen ceding insurers holding private multi-dimensional exposure and VaR risk preferences
- **WHEN:** A monopolistic reinsurer designing risk-minimizing treaties under asymmetric information across a continuum of insurer types
- **WHY:** Unlike stop-loss treaties that separate participating types via type-dependent deductibles, quota-share contracts fail to screen private risk types and collapse into complete pooling at full coverage.
- **PROOF:** Risk-minimizing reinsurance with adverse selection (arXiv:2504.17468v3): proves quota-share contracts induce complete pooling at full coverage under multi-dimensional VaR screening. ([source](http://arxiv.org/abs/2504.17468v3))

### `INS-049` — reinsurance_contract_space_design (`PRIMARY`)
- **DON'T:** DO NOT expand screening reinsurance menus from optimal stop-loss designs to change-loss policies expecting extra reinsurer profit
- **WHEN:** Designing optimal reinsurance contracts under adverse selection with VaR preferences and continuous multi-dimensional loss-exposure types
- **WHY:** Because optimal indirect utility takes a hinge form via a Breeden-Litzenberger representation with an endogenous market-exclusion threshold, change-loss policies yield no extra profit beyond optimal stop-loss designs under mild conditions.
- **PROOF:** Risk-minimizing reinsurance with adverse selection (arXiv:2504.17468v3): shows change-loss policies add zero profit over optimal stop-loss contracts and leave low-exposure types excluded. ([source](http://arxiv.org/abs/2504.17468v3))

### `INS-050` — life_catastrophe_reinsurance_pricing (`PRIMARY`)
- **DON'T:** DO NOT price excess life catastrophe reinsurance using a single-regime aggregate death process without contract-level microsimulation
- **WHEN:** Modeling accidental catastrophic mortality and pricing excess life catastrophe reinsurance treaties with complex contract features
- **WHY:** A single-regime marked Poisson process fails to flexibly capture both small and big accidents across the full death-count range, and aggregate-only pricing ignores contract-specific insured mortality effects that require simulating population accidents down to individual policies.
- **PROOF:** Modeling catastrophic deaths using EVT with a microsimulation approach to reinsurance pricing (arXiv:1310.8604v1): separates small and big accidents in a combined MPP model and simulates individual insured deaths. ([source](http://arxiv.org/abs/1310.8604v1))

### `INS-051` — reinsurance_network_rvar_optimality (`PRIMARY`)
- **DON'T:** DO NOT assume layer reinsurance treaties remain socially optimal under Range-Value-at-Risk without verifying positive risk dependence
- **WHEN:** Minimizing aggregate capital requirements across n insurers and a representative reinsurer using Range-Value-at-Risk (RVaR)
- **WHY:** While VaR guarantees social optimality of layer treaties with no dependence assumptions under monotone reinsurance pricing, extending optimality to general RVaR breaks unless individual insurer risks are positively dependent through stochastic ordering.
- **PROOF:** Optimal Risk Allocation in Reinsurance Networks (arXiv:1711.10210v1): establishes dependence-free layer optimality for VaR but requires positive stochastic-ordering dependence for RVaR. ([source](http://arxiv.org/abs/1711.10210v1))

### `INS-052` — reinsurance_social_vs_individual_optima (`PRIMARY`)
- **DON'T:** DO NOT equate individually optimal reinsurance treaties with socially optimal network treaties across interconnected insurers
- **WHEN:** Allocating risk across multiple insurers sharing a representative reinsurer under VaR or RVaR capital requirements
- **WHY:** Treaties that minimize a single insurer's standalone capital requirement diverge systematically from the layer treaties that minimize the macroeconomic sum of capital requirements across all insurers in the network.
- **PROOF:** Optimal Risk Allocation in Reinsurance Networks (arXiv:1711.10210v1): demonstrates divergence between socially optimal network treaties and individually optimal treaties in special cases. ([source](http://arxiv.org/abs/1711.10210v1))

### `INS-053` — nested_portfolio_tail_simulation (`PRIMARY`)
- **DON'T:** DO NOT allocate uniform inner-level Monte Carlo budgets or ignore simulation noise when estimating portfolio VaR and TVaR
- **WHEN:** Running two-level nested simulations to measure tail-risk capital requirements over outer economic factor scenarios
- **WHY:** Unadjusted inner Monte Carlo noise and uniform outer-scenario sampling waste compute far from the tail boundary and inflate bias and variance in VaR/TVaR estimators, whereas Gaussian Process spatial emulation with quantile-targeted sequential allocation quantifies noise and cuts error.
- **PROOF:** Sequential Design and Spatial Modeling for Portfolio Tail Risk Measurement (arXiv:1710.05204v2): reduces VaR/TVaR bias and variance by modeling simulation noise with GP regression and adaptive quantile targeting. ([source](http://arxiv.org/abs/1710.05204v2))

### `INS-054` — reserve_depletion_risk_metrics (`PRIMARY`)
- **DON'T:** DO NOT rely exclusively on ruin-based metrics like the Expected Discounted Penalty Function to evaluate insurer reserve health
- **WHEN:** Monitoring solvency and reserve dynamics for Lévy or Cramér-Lundberg insurance risk processes
- **WHY:** Classical ruin quantities fail to capture path-dependent reserve trajectories before or without crossing zero, omitting critical operational risk exposures such as drawdown magnitude and speed of reserve depletion.
- **PROOF:** On the Depletion Problem for an Insurance Risk Process: New Non-ruin Quantities in Collective Risk Theory (arXiv:1406.6952v1): shows ruin metrics miss path-dependent drawdowns and depletion speed. ([source](http://arxiv.org/abs/1406.6952v1))

### `INS-055` — heavy_tailed_lundberg_ruin_bounds (`PRIMARY`)
- **DON'T:** NEVER apply Lundberg adjustment-coefficient upper bounds to estimate finite-time ruin probability when periodic claims are Pareto-distributed
- **WHEN:** Evaluating discrete-time risk processes with proportional reinsurance and surplus investment under heavy-tailed claims
- **WHY:** Unlike light-tailed exponential claims where a Lundberg adjustment coefficient exists to bound ruin probability, the adjustment coefficient does not exist for heavy-tailed Pareto distributions, requiring exact recurrence or large-initial-capital asymptotic approximations instead.
- **PROOF:** Ruin probability of a discrete-time risk process with proportional reinsurance and investment for exponential and Pareto distributions (arXiv:1306.3479v2): proves Lundberg adjustment coefficient non-existence for Pareto losses. ([source](http://arxiv.org/abs/1306.3479v2))

### `INS-056` — epidemic_heterogeneous_risk_modeling (`PRIMARY`)
- **DON'T:** DO NOT evaluate portfolio claims or ruin probabilities using static homogeneous-population risk models during active epidemic dynamics
- **WHEN:** Modeling insured populations exposed to contagion dynamics (such as SIS epidemics) where health status shifts over time
- **WHY:** Contagion creates time-varying population heterogeneity across interacting subpopulations with distinct claim frequencies and severities, invalidating classical homogeneous aggregate claim assumptions and distorting insurer solvency bounds.
- **PROOF:** Insurance risk models in a heterogeneous time-dependent population: scaling limits and ruin probabilities (arXiv:2606.28031v1): links claim processes to stochastic population dynamics to capture SIS contagion heterogeneity. ([source](http://arxiv.org/abs/2606.28031v1))

### `INS-057` — lapse_supported_life_pricing (`PRIMARY`)
- **DON'T:** NEVER price long-duration life products like Term to 100 with lapse-supported premiums when high-mortality lives are least likely to lapse
- **WHEN:** Designing or pricing lapse-supported life insurance contracts in populations with unobservable mortality heterogeneity
- **WHY:** Prospective disposal of assumed lapse surplus locks in lower premiums funded by expected healthy-policyholder exits; because the highest-mortality risks persist longest, anti-selective retention strips away the lapse subsidy and magnifies adverse selection costs.
- **PROOF:** Lapse-supported life insurance and adverse selection (arXiv:2409.01843v1): demonstrates that lapse-supported premiums in Term to 100 contracts magnify adverse selection when high-risk policyholders do not lapse. ([source](http://arxiv.org/abs/2409.01843v1))

### `INS-058` — life_settlement_secondary_markets (`PRIMARY`)
- **DON'T:** DO NOT extrapolate small asymmetric-information adverse selection loss estimates to markets with active secondary life-settlement trading
- **WHEN:** Modeling lapse-supported life insurance portfolios where insurers cannot observe private mortality risk such as genetic test results
- **WHY:** While direct asymmetric-information losses alone may remain small, a secondary market buys and keeps impaired policies in force instead of letting them lapse, destroying expected lapse gains and multiplying adverse selection losses several-fold.
- **PROOF:** Lapse-supported life insurance and adverse selection (arXiv:2409.01843v1): shows secondary markets prevent high-risk policies from lapsing and increase adverse selection losses by multiples. ([source](http://arxiv.org/abs/2409.01843v1))

### `INS-059` — stoli_financial_underwriting (`PRIMARY`)
- **DON'T:** NEVER relax financial underwriting or permit third-party investor-originated policies (STOLI) on lapse-supported life insurance contracts
- **WHEN:** Underwriting lapse-supported life policies where secondary markets exist or third parties can originate coverage as a financial investment
- **WHY:** Without strict insurable-interest and financial underwriting gates, Stranger-Originated Life Insurance (STOLI) allows third-party investors to systematically target high-mortality risks and hold policies to maturity without lapsing, causing adverse selection losses to escalate almost without limit.
- **PROOF:** Lapse-supported life insurance and adverse selection (arXiv:2409.01843v1): proves lax financial underwriting and third-party STOLI origination expand adverse selection losses almost without limit. ([source](http://arxiv.org/abs/2409.01843v1))

### `INS-060` — reinsurance_pricing (`PRIMARY`)
- **DON'T:** NEVER price a post-ruin capital-injection reinsurance contract solely off the first ruin event without summing expected discounted injections over successive ruin events.
- **WHEN:** Actuarial pricing of capital-injection reinsurance contracts intended to keep an insurer surviving after ruin under subordinator-plus-Brownian claim dynamics.
- **WHY:** Because capital injections restore the insurer after a qualifying ruin instead of terminating the business, the surplus process remains exposed to repeated future deficits; pricing only the first ruin event omits subsequent capital injections and systematically underprices the fair net reinsurance premium.
- **PROOF:** arXiv paper "On Fair Reinsurance Premiums; Capital Injections in a Perturbed Risk Model" — establishes that fair net premiums for survival-enabling treaties must equal the discounted expected value of all future capital injections across successive ruin events. ([source](http://arxiv.org/abs/1710.11065v4))

### `INS-061` — capital_injection_treaties (`PRIMARY`)
- **DON'T:** DO NOT rely on retention-triggered capital-injection reinsurance to absorb Brownian-oscillation ruin or sub-retention claim deficits without shareholder recapitalization.
- **WHEN:** Structuring capital-injection reinsurance in a perturbed risk model (subordinator claims plus Brownian perturbation) where reinsurer injections trigger only on jumps exceeding a retention level.
- **WHY:** Ruin arises from two distinct mechanisms—continuous Brownian oscillations or discrete claim jumps—and the treaty injects capital exclusively when ruin is caused by jumps above the retention threshold, leaving oscillatory ruin and small sub-retention deficits completely uncovered and forcing shareholders to raise equity.
- **PROOF:** arXiv paper "On Fair Reinsurance Premiums; Capital Injections in a Perturbed Risk Model" — restricts reinsurer capital injections to ruin events from jumps exceeding the retention level while requiring shareholders to fund small deficits and Brownian-oscillation ruin. ([source](http://arxiv.org/abs/1710.11065v4))

### `INS-062` — stackelberg_reinsurance_pricing (`PRIMARY`)
- **DON'T:** NEVER charge the exact theoretical Stackelberg equilibrium reinsurance premium when pricing coverage for power-utility insurers on equity-linked products.
- **WHEN:** Setting the safety loading as a leader reinsurer in a Stackelberg game against a rational follower insurer with power utility selling capital-guaranteed equity-linked products.
- **WHY:** In the explicit power-utility Stackelberg equilibrium, the reinsurer selects the highest safety loading at which the insurer can still purchase maximal reinsurance, rendering the insurer strictly indifferent to the reinsurance amount purchased; without discounting below equilibrium, the insurer lacks any strict incentive to buy full coverage.
- **PROOF:** arXiv paper "Risk sharing in equity-linked insurance products: Stackelberg equilibrium between an insurer and a reinsurer" — proves insurer indifference at the explicit power-utility Stackelberg equilibrium and recommends charging a discounted premium below equilibrium. ([source](http://arxiv.org/abs/2203.04053v2))

### `INS-063` — equity_linked_reinsurance (`PRIMARY`)
- **DON'T:** DO NOT set reinsurance safety loadings for capital-guaranteed equity-linked products without modeling the insurer's joint investment-and-reinsurance best response.
- **WHEN:** Optimizing reinsurance contract pricing and portfolio investment as a leader reinsurer transacting with a utility-maximizing primary insurer offering capital guarantees.
- **WHY:** The primary insurer reacts rationally to both the offered safety loading and the reinsurer's strategy by jointly adjusting its asset allocation and ceded reinsurance quantity; ignoring this coupled follower best response mispredicts reinsurance demand and misaligns wealth-equivalent expected utilities.
- **PROOF:** arXiv paper "Risk sharing in equity-linked insurance products: Stackelberg equilibrium between an insurer and a reinsurer" — formulates equity-linked risk sharing as a Stackelberg game where the follower simultaneously optimizes investment strategy and reinsurance demand in reaction to the leader's safety loading. ([source](http://arxiv.org/abs/2203.04053v2))

### `INS-064` — capital_allocation_alarms (`PRIMARY`)
- **DON'T:** NEVER benchmark a dynamic alarm-triggered capital augmentation strategy against a no-alarm baseline that starts with the same initial capital and receives no injections.
- **WHEN:** Evaluating whether early-warning solvency alarm times and triggered capital augmentations reduce ruin probability across simulated loss-severity distributions.
- **WHY:** Because an alarm system injects extra capital whenever an alarm fires, comparing it against an un-augmented system with identical starting capital confounds capital-injection timing with greater total capital committed; a fair effectiveness test requires comparing against a no-alarm baseline endowed with equivalently higher initial capital.
- **PROOF:** arXiv paper "Alarm System for Insurance Companies: A Strategy for Capital Allocation" — explicitly requires benchmarking alarm-based capital augmentation against a corresponding no-alarm system with equivalently higher initial capital to obtain a fair effectiveness measure. ([source](http://arxiv.org/abs/1006.5473v1))

### `INS-065` — longevity_risk_modeling (`PRIMARY`)
- **DON'T:** NEVER assume country-specific mortality deviations mean-revert in Li-Lee multi-population longevity models when pricing high-longevity clusters.
- **WHEN:** Forecasting mortality and pricing longevity risk in high-longevity populations such as Sweden and West Germany where historical residuals exhibit non-stationary drift.
- **WHY:** Mortality residuals in Sweden and West Germany exhibit persistent unit roots—a stationarity paradox marking a systemic break from mean reversion—which causes linear Li-Lee models to systematically misprice longevity risk and trail non-linear Hybrid-Lift forecasts by 17.40% and 12.57% out-of-sample (2012–2020).
- **PROOF:** arXiv paper "Neural-Actuarial Longevity Forecasting: Anchoring LSTMs for Explainable Risk Management" — identifies persistent unit roots in Sweden and West Germany mortality residuals and documents 17.40% and 12.57% Li-Lee out-of-sample underperformance (2012–2020). ([source](http://arxiv.org/abs/2605.06438v1))

### `INS-066` — neural_actuarial_forecasting (`PRIMARY`)
- **DON'T:** DO NOT deploy unanchored LSTM neural networks for mortality forecasting without a Mean-Bias Correction (MBC) anchoring mechanism.
- **WHEN:** Building neural-actuarial longevity models intended for risk management and regulatory capital scrutiny under Solvency II or the Swiss Solvency Test (SST).
- **WHY:** Unanchored deep sequence models lack structural actuarial anchoring to stabilize long-horizon mortality levels and satisfy governance requirements; coupling Hierarchical LSTMs with Mean-Bias Correction (MBC) anchoring is required to capture non-linear unit-root regimes without losing actuarial grounding.
- **PROOF:** arXiv paper "Neural-Actuarial Longevity Forecasting: Anchoring LSTMs for Explainable Risk Management" — demonstrates that Hierarchical LSTMs require a Mean-Bias Correction (MBC) anchoring mechanism (Hybrid-Lift) to serve as effective longevity risk tools under SST and Solvency II. ([source](http://arxiv.org/abs/2605.06438v1))

### `INS-067` — actuarial_model_governance (`PRIMARY`)
- **DON'T:** NEVER replace classical longevity models outright with neural networks in SST or Solvency II risk frameworks instead of deploying an explainable model challenger.
- **WHEN:** Integrating neural-actuarial longevity forecasters into regulated insurer capital and risk-management workflows subject to SST or Solvency II governance.
- **WHY:** Replacing classical actuarial baselines outright with opaque neural models undermines regulatory auditability and cross-population attribution; positioning the neural-actuarial system as a governance-friendly model challenger paired with SHAP cross-country influence mapping preserves explainability while flagging linear-model blind spots.
- **PROOF:** arXiv paper "Neural-Actuarial Longevity Forecasting: Anchoring LSTMs for Explainable Risk Management" — positions Hybrid-Lift strictly as a governance-friendly model challenger augmented with SHAP-based cross-country influence mapping rather than a standalone replacement under SST and Solvency II. ([source](http://arxiv.org/abs/2605.06438v1))

### `INS-068` — multi_population_longevity (`PRIMARY`)
- **DON'T:** NEVER justify replacing classical Li-Lee mortality models across near-linear country regimes on the expectation of uniform neural-network accuracy gains.
- **WHEN:** Validating or rolling out hierarchical LSTM longevity challengers across multi-country books containing both unit-root clusters (Sweden, West Germany) and near-linear clusters (Switzerland, Japan).
- **WHY:** Out-of-sample validation (2012–2020) shows neural-actuarial superiority is strictly regime-selective: Hybrid-Lift beats Li-Lee by 17.40% in Sweden and 12.57% in West Germany, but delivers only comparable performance in near-linear regimes such as Switzerland and Japan where linear assumptions still hold.
- **PROOF:** arXiv paper "Neural-Actuarial Longevity Forecasting: Anchoring LSTMs for Explainable Risk Management" — shows Hybrid-Lift achieves selective superiority in Sweden (17.40%) and West Germany (12.57%) while remaining only comparable to Li-Lee in Switzerland and Japan (2012–2020). ([source](http://arxiv.org/abs/2605.06438v1))

### `INS-069` — solvency_capital_calibration (`PRIMARY`)
- **DON'T:** DO NOT calibrate regulatory longevity capital buffers from point forecasts alone without dual uncertainty quantification and reverse stress testing.
- **WHEN:** Determining regulatory longevity capital requirements such as Swiss ES 99.0% (+1.153 years) under the Swiss Solvency Test (SST) or Solvency II.
- **WHY:** Point mortality projections omit tail uncertainty and fail to expose the exact shock magnitude that exhausts solvency reserves; pairing a dual uncertainty framework with reverse stress testing is necessary to calibrate tail capital metrics (e.g., Swiss ES 99.0% of +1.153 years) and identify critical buffer-exhaustion shock thresholds.
- **PROOF:** arXiv paper "Neural-Actuarial Longevity Forecasting: Anchoring LSTMs for Explainable Risk Management" — integrates a dual uncertainty framework (calibrating Swiss ES 99.0% at +1.153 years) and a reverse stress test identifying the critical shock threshold for solvency buffer exhaustion. ([source](http://arxiv.org/abs/2605.06438v1))

### `INS-094` — out_of_network_ucr_pricing (`PRIMARY`)
- **DON'T:** DO NOT apply a single flat national reimbursement cap or assume uniform UCR rates across insurers when underwriting or auditing out-of-network claims without pre-negotiated contracts.
- **WHEN:** When actuaries set out-of-network maximum allowable charges or providers and patients contest reimbursement for an out-of-network treatment.
- **WHY:** Actuaries calibrate UCR ceilings to specific ZIP-code price distributions and different payers select different percentiles—commonly the 75th percentile, ranging up to the 90th—so ignoring local geography or payer-specific schedules causes severe mispricing or balance-billing disputes.
- **PROOF:** HN practitioner bhupy dissecting UCR determination (HN item 35887281): explains UCR is calculated by actuaries per ZIP code, typically pegged at the 75th percentile and varying by payer up to the 90th percentile for unfamiliar providers. ([source](https://news.ycombinator.com/item?id=35887281))

### `INS-095` — claims_denial_regulatory_escalation (`PRIMARY`)
- **DON'T:** DO NOT escalate an urgent or questionable health insurance claim denial by writing to federal senators or congressmen instead of filing with the State Insurance Commission.
- **WHEN:** When a private insurer stalls on or improperly denies a covered medical claim or prescription and you need a rapid operational response.
- **WHY:** Federal legislators have no direct operational mechanism to compel a private carrier to reconsider an individual claim quickly, whereas every state maintains an insurance commission with dedicated phone and email intake that exercises direct regulatory oversight over licensed insurers.
- **PROOF:** HN practitioner ecommerceguy on ProPublica claim-denial thread (HN item 35887281): contrasts futile appeals to Congress with contacting the State Insurance Commission via phone or email to force rapid insurer responsiveness. ([source](https://news.ycombinator.com/item?id=35887281))

### `INS-096` — step_therapy_utilization_management (`PRIMARY`)
- **DON'T:** DO NOT enforce step-therapy prior-authorization denials by forcing a patient to trial a cheaper, unrelated medication that has no reasonable clinical expectation of treating their condition.
- **WHEN:** When designing or enforcing utilization-management step-therapy protocols before approving expensive or invasive specialty therapies.
- **WHY:** Step therapy is only clinically and contractually defensible when testing cheaper, less invasive options with plausible efficacy for the indication; substituting unrelated low-cost drugs delays effective care without clinical justification and exposes the denial to bad-faith challenges.
- **PROOF:** HN practitioner Volundr on Blue Cross step-therapy dispute (HN item 35887281): distinguishes valid step therapy (cheaper or less invasive options expected to help) from demanding unrelated drugs for severe illness such as cancer. ([source](https://news.ycombinator.com/item?id=35887281))

### `INS-097` — claims_adjudication_rule_governance (`PRIMARY`)
- **DON'T:** DO NOT layer incremental payout-reduction rules onto claims adjudication workflows without auditing cumulative contract compliance against promised coverage.
- **WHEN:** When payers or PBMs continuously add new prior-authorization, formulary, or utilization rules to optimize claims payout ratios.
- **WHY:** Even without a single explicit decision to breach policy terms, stacking narrow cost-containment rules creates constructive contract reneging—causing active policyholders with valid specialist prescriptions (such as cancer patients) to be systematically denied covered drugs.
- **PROOF:** HN practitioner mindslight on cancer drug denials (HN item 20601011): describes how iteratively adding payout-optimizing rules constructively reneges on the insurance contract even when patients hold prescriptions and active coverage. ([source](https://news.ycombinator.com/item?id=20601011))

### `INS-098` — pbm_specialty_pharmacy_steering (`PRIMARY`)
- **DON'T:** DO NOT assume a PBM's push to steer prescriptions to its own mail-order or captive specialty pharmacy is purely an inventory or stocking necessity.
- **WHEN:** When evaluating PBM network contracts, specialty drug fulfillment mandates, or insurer-PBM acquisitions of specialty pharmacies.
- **WHY:** While rare specialty drugs genuinely are not stocked at every local retail branch, PBMs like CVS and competitors actively acquire specialty pharmacies and pressure patients into captive mail-order channels to capture vertical margin rather than optimize neutral access.
- **PROOF:** HN practitioner mindslight on PBM vertical integration (HN item 20601011): observes non-CVS PBMs pushing their own mail-order pharmacies and CVS buying up specialty pharmacies beyond simple retail-stocking constraints. ([source](https://news.ycombinator.com/item?id=20601011))

### `INS-101` — healthcare_trend_actuarial_benchmarking (`PRIMARY`)
- **DON'T:** DO NOT attribute post-2010 health insurance premium increases to the ACA without comparing annual growth rates against multi-decade pre-ACA actuarial trend baselines.
- **WHEN:** When analyzing long-term medical cost inflation, pricing multi-year premium trends, or auditing regulatory impact on health insurance rates.
- **WHY:** Confusing rising absolute prices with regulatory causation ignores that US health insurance costs grew faster than inflation for decades—averaging ~9.9% (1983-1992) and ~6.4% (1993-2010) before slowing to ~4.3% (2010-2017) and ~5% (2019)—leading to inverted risk attribution.
- **PROOF:** HN practitioner fencepost citing Kiplinger and historical premium series (HN item 20601011): documents 9.9% (1983-1992) and 6.4% (1993-2010) pre-ACA growth slowing to 4.3% (2010-2017) and ~5% (2019). ([source](https://news.ycombinator.com/item?id=20601011))

### `INS-102` — pbm_prior_auth_clinical_scope (`PRIMARY`)
- **DON'T:** DO NOT allow PBM utilization reviewers who have never examined the patient to dispute or override the treating physician's clinical diagnosis during drug authorization.
- **WHEN:** When a Pharmacy Benefit Manager reviews a specialist's prescription for prior authorization or formulary exception.
- **WHY:** A remote PBM reviewer operating without direct patient examination and with opaque clinical credentials lacks the diagnostic context to countermand an attending physician's diagnosis, turning benefit administration into unauthorized, error-prone clinical second-guessing.
- **PROOF:** HN practitioner illumin8 on cancer-drug prior authorization (HN item 20601011): flags the breakdown when a PBM tells an attending doctor their diagnosis is wrong without ever seeing the patient. ([source](https://news.ycombinator.com/item?id=20601011))

### `INS-103` — commercial_property_policy_forms (`PRIMARY`)
- **DON'T:** DO NOT place a Basic Form commercial property policy expecting coverage for theft or water damage unless those perils are explicitly named in the policy.
- **WHEN:** Quoting or binding commercial property coverage for a retail store or business holding stealable inventory or water-sensitive stock.
- **WHY:** Basic Form is strict named-perils coverage (typically limited to fire, lightning, windstorm, hail, explosion, vandalism, smoke, aircraft, vehicles, and civil unrest), so insurers deny theft or water claims outright and force the insured to pay out of pocket.
- **PROOF:** Fusco On Insurance ("Everything You Need to Know About Commercial Property Insurance") cites a retail store owner on a Basic Form policy whose break-in theft claim for stolen valuables was denied because theft was not a named peril. ([source](https://www.youtube.com/watch?v=EVpr7s0kPFo))

### `INS-104` — commercial_property_policy_forms (`PRIMARY`)
- **DON'T:** DO NOT bind a Basic Form or Broad Form commercial property policy when a client asks for "all risk" property protection.
- **WHEN:** Translating a commercial prospect's request for "all risk" property coverage into an ISO commercial property cause-of-loss form.
- **WHY:** In commercial property underwriting, "all risk" refers exclusively to the Special Form (which covers any peril unless specifically excluded and can include sewer/drain backup and equipment breakdown), whereas Basic and Broad forms leave gaps that trigger unexpected claim denials.
- **PROOF:** Fusco On Insurance notes that prospects frequently ask for "all risk property" coverage and states that Special Form—not Basic or Broad Form—is the exact policy form required to fulfill that request. ([source](https://www.youtube.com/watch?v=EVpr7s0kPFo))

### `INS-105` — commercial_property_exclusions (`PRIMARY`)
- **DON'T:** DO NOT assume a fire loss is automatically covered under a Broad Form commercial property policy without checking excluded-peril causation clauses such as terrorism.
- **WHEN:** Reviewing fire coverage and policy exclusions on a commercial property Broad Form policy prior to binding or submitting a loss.
- **WHY:** Even when fire damage occurs, the insurer will deny the claim if the proximate or triggering cause of the fire is an explicitly excluded peril like terrorism, leaving the policyholder with an uncompensated total or partial property loss.
- **PROOF:** Fusco On Insurance describes a business owner on a Broad Form policy whose building suffered significant fire damage, only for the insurer to deny the claim because an excluded peril—an act of terrorism—caused the fire. ([source](https://www.youtube.com/watch?v=EVpr7s0kPFo))

### `INS-106` — commercial_property_flood_exclusion (`PRIMARY`)
- **DON'T:** DO NOT rely on a Special Form ("all risk") commercial property policy to cover flood damage, even when the flooding was caused by heavy rain.
- **WHEN:** Evaluating storm and water-damage exposure for a commercial building insured under an "all risk" Special Form property policy.
- **WHY:** Special Form covers all perils except those explicitly excluded, and because flood is a standard exclusion, arguing that heavy rain triggered the flood fails—allowing the insurer to deny the flood claim in full.
- **PROOF:** Fusco On Insurance gives the example of a Special Form commercial property policyholder whose building flooded; despite arguing the flood was caused by heavy rain, the insurer denied the claim because flood was an excluded peril. ([source](https://www.youtube.com/watch?v=EVpr7s0kPFo))

### `INS-107` — commercial_property_catastrophe_gap (`PRIMARY`)
- **DON'T:** DO NOT insure a commercial building in a flood- or earthquake-prone area on a Special Form policy alone without adding a Difference in Conditions (DIC) or standalone flood policy.
- **WHEN:** Structuring commercial property coverage for facilities located in flood zones or earthquake-exposed regions.
- **WHY:** Even the broadest standard commercial property form (Special Form) excludes flood and earthquake perils, leaving a catastrophic uninsured exposure unless bridged with a DIC policy or dedicated standalone peril policies.
- **PROOF:** Fusco On Insurance warns that Special Form policies exclude flooding and recommends purchasing additional standalone flood insurance or a Difference in Conditions (DIC) policy to pick up flood and earthquake exposures. ([source](https://www.youtube.com/watch?v=EVpr7s0kPFo))

### `INS-109` — commercial_property_tier_selection (`PRIMARY`)
- **DON'T:** DO NOT choose Basic Form commercial property insurance solely to save premium on a business with moderate or high property-loss exposure.
- **WHEN:** Balancing upfront premium cost against coverage scope for commercial accounts with meaningful equipment, plumbing, or theft exposures.
- **WHY:** Basic Form achieves its lower price by stripping out broad perils, sewer and drain backup, and equipment breakdown coverage, turning modest premium savings into severe uninsured out-of-pocket repair bills after a loss.
- **PROOF:** Fusco On Insurance explains that Basic Form is cheaper only because it offers the narrowest protection for low-risk businesses, whereas Special Form adds critical protections like sewer/drain backup and equipment breakdown for higher-exposure risks. ([source](https://www.youtube.com/watch?v=EVpr7s0kPFo))

### `INS-110` — cyber_insurance_coverage_boundaries (`PRIMARY`)
- **DON'T:** DO NOT rely on a standalone cyber insurance policy to cover bodily injury claims or physical property damage arising from a cyber event.
- **WHEN:** Designing risk transfer for organizations whose connected systems or OT/IT failures could trigger physical property destruction or human injury.
- **WHY:** With roughly $10B in gross written premiums compared to $7T across the broader insurance industry, the cyber insurance market is not sufficiently capitalized to absorb bodily injury or physical property losses, leaving those claims uncovered unless General Liability and Property policies respond.
- **PROOF:** Monica (12-year cyber insurance underwriter at S4 Events) states that cyber insurance does not cover property damage or bodily injury because the ~$10B GWP cyber market lacks the capital base for those exposures, requiring separate Property and General Liability policies. ([source](https://www.youtube.com/watch?v=L-1vjCPZ91Y))

### `INS-111` — cyber_insurance_tower_structuring (`PRIMARY`)
- **DON'T:** DO NOT assume a policy labeled "cyber insurance" covers all executive, shareholder, and fraud losses from a cyber incident without complementary D&O and Crime policies.
- **WHEN:** Advising leadership or assembling an insurance tower to cover the full spectrum of financial, executive, and fraud fallout from a cyberattack.
- **WHY:** "Cyber insurance" is a marketing umbrella for internet/information-security liability rather than an all-lines policy; executive and shareholder claims fall under Directors & Officers (D&O) coverage and theft/fraud exposures require Crime coverage operating alongside the cyber policy.
- **PROOF:** Monica (S4 Events) explains that AIG marketing coined "cyber insurance" as a catchy but confusing name in the 1990s and emphasizes that D&O, Crime, and other specialty products must work together because cyber insurance alone does not cover all cyber-event losses. ([source](https://www.youtube.com/watch?v=L-1vjCPZ91Y))

### `INS-112` — cyber_insurance_first_vs_third_party (`PRIMARY`)
- **DON'T:** DO NOT assume third-party cyber liability coverage will pay for the policyholder's own direct incident-response costs and expenses unless first-party coverage is included.
- **WHEN:** Reviewing cyber policy insuring agreements to confirm coverage for internal breach response, forensics, and business-interruption expenses.
- **WHY:** Third-party cyber liability only pays claims brought by external parties such as customers or shareholders; without explicit first-party insuring agreements, the insured organization must pay its own direct response and recovery expenses out of pocket.
- **PROOF:** Monica (S4 Events) contrasts early third-party-only cyber policies with the 2014 Lloyd's of London introduction of first-party coverage ("your own cost and expenses being covered"), noting that this coverage shift transformed how cyber losses develop. ([source](https://www.youtube.com/watch?v=L-1vjCPZ91Y))

### `INS-114` — cyber_actuarial_pricing_and_aggregation (`PRIMARY`)
- **DON'T:** DO NOT expect cyber insurance pricing and loss predictability to behave like mature, legally mandated lines such as auto liability.
- **WHEN:** Forecasting cyber insurance premiums, market capacity, or loss stability using assumptions borrowed from traditional casualty lines.
- **WHY:** Unlike mandated auto liability ($400B GWP) or mature D&O (1930s origin), cyber's smaller unmandated premium pool (~$10B GWP), shared systemic connectivity, and omnipresent human error produce volatile, hard-to-predict loss accumulation that destabilizes pricing and capacity.
- **PROOF:** Monica (S4 Events) explains that universal connectivity and omnipresent human error make cyber risk very hard to predict, contrasting the ~$10B unmandated cyber market with the $400B legally mandated auto liability market and 90-year-old D&O line. ([source](https://www.youtube.com/watch?v=L-1vjCPZ91Y))

### `INS-115` — cyber_actuarial_costing (`PRIMARY`)
- **DON'T:** DO NOT price cyber insurance using historical loss-ratio statistics alone without conducting direct exposure-discovery conversations with the policyholder.
- **WHEN:** Performing actuarial costing and underwriting evaluation for a cyber insurance submission.
- **WHY:** Actuarial pricing requires both loss-ratio basis costing and pure-premium costing per unit of exposure; relying solely on backward-looking loss ratios without interviewing the policyholder about their current assets and exposures misprices the underlying risk.
- **PROOF:** Monica (S4 Events) details how cyber actuaries and underwriters combine loss-ratio basis costing (past loss experience) with pure-premium costing (cost per unit of exposure derived from direct policyholder conversations about assets and exposures). ([source](https://www.youtube.com/watch?v=L-1vjCPZ91Y))

### `INS-116` — commercial_policy_form_review (`PRIMARY`)
- **DON'T:** DO NOT treat a commercial policy's declarations page as the coverage contract without reading the underlying policy form, exclusions, and endorsements.
- **WHEN:** Evaluating a new quote, renewal binder, or existing small-business insurance policy to verify what losses are covered.
- **WHY:** The declarations page only summarizes named insureds, policy periods, coverages, and limits, while endorsements and exclusions strip away specific perils and trigger the costly gap of assuming something was covered.
- **PROOF:** Clause & Cover ('Business Insurance Explained (US)') warns that the declarations page is only a summary, not the contract, and urges reading exclusions and endorsements before needing them because 'I thought that was covered' is the most expensive sentence in insurance. ([source](https://www.youtube.com/watch?v=ox3fC31E-no))

### `INS-117` — professional_liability_limits (`PRIMARY`)
- **DON'T:** DO NOT size professional liability (E&O), employment practices (EPLI), or management liability limits the same way as general liability without checking if defense costs erode the limit.
- **WHEN:** Selecting occurrence, claim, or aggregate dollar limits on E&O, EPLI, D&O, or management liability policies for a small business.
- **WHY:** While standard general liability pays lawyer fees on top of the limit, E&O and management liability forms frequently deduct defense bills directly from the policy limit, draining funds needed to pay a settlement or judgment during a prolonged lawsuit.
- **PROOF:** Chris Kush (American Legacy Insurance Group, on Pocketknife) highlights that owners rarely ask whether defense eats into the limit, noting that when attorney bills come out of E&O or management limits, a long fight leaves less money for a judgment. ([source](https://www.youtube.com/watch?v=nshhikY04hc))

### `INS-118` — general_liability_defense_duty (`PRIMARY`)
- **DON'T:** NEVER forgo general liability coverage or ignore a lawsuit on the assumption that being factually innocent or running a small operation prevents major legal losses.
- **WHEN:** Operating a small contracting or service business where a client or third party could allege property damage or injury you did not cause.
- **WHY:** Ignoring a summons results in a default court judgment against you, and defending even a meritless claim over a year until dismissal can consume most of a year's profit in attorney fees if no insurer is providing a defense.
- **PROOF:** Chris Kush (American Legacy Insurance Group, on Pocketknife) cites a landscaping company sued over a cracked glass door nowhere near where its crew worked; the case dragged on for over a year before being dropped, and the insurer covered defense bills that otherwise would have eaten most of a year's profit. ([source](https://www.youtube.com/watch?v=nshhikY04hc))

### `INS-119` — business_interruption_renewal (`PRIMARY`)
- **DON'T:** DO NOT lower commercial property deductibles by dropping business income coverage at renewal to trim annual insurance premiums.
- **WHEN:** Cutting costs during a commercial property or BOP renewal for a single-location brick-and-mortar business like a cafe or shop.
- **WHY:** Property coverage pays only for damaged equipment or structure, leaving ongoing rent, loan payments, key staff retention payroll, and lost profit unfunded during a multi-week closure—far exceeding the small premium savings from skipping business income.
- **PROOF:** Chris Kush (American Legacy Insurance Group, on Pocketknife) recounts cafe owner Rosa dropping business income for a lower property deductible before a kitchen fire shut her cafe for about 14 weeks, leaving rent, loans, lost profit, and pay for her head cook and assistant manager uncovered ('insuring the stub toe and self-insuring the heart attack'). ([source](https://www.youtube.com/watch?v=nshhikY04hc))

### `INS-120` — business_income_triggers_limits (`PRIMARY`)
- **DON'T:** NEVER assume standard business income coverage pays from day one of a disruption or responds to revenue drops without direct physical loss from a covered cause.
- **WHEN:** Counting on commercial property or BOP business interruption coverage during a slow period, utility/supplier disruption, or immediate post-loss closure.
- **WHY:** Standard business income requires direct physical loss from a covered cause, enforces an initial waiting period before payments start, caps payouts by time or dollar limits, and excludes off-premises supplier or neighbor closures unless endorsed.
- **PROOF:** Clause & Cover ('Business Insurance Explained (US)') explains that a slow month is not a claim, business income usually requires direct physical loss from a covered cause, and policies enforce a waiting period before paying. ([source](https://www.youtube.com/watch?v=ox3fC31E-no))

### `INS-121` — workers_comp_contractor_certificates (`PRIMARY`)
- **DON'T:** DO NOT rely solely on a general liability policy purchased to satisfy a general contractor's certificate request when you have apprentices or employees on site.
- **WHEN:** Running a small trade or contracting crew (such as electrical work) where general contractors only check for a GL certificate of insurance.
- **WHY:** General liability excludes injuries to your own workers, so when an apprentice or employee is hurt on the job without state-required workers' compensation, the employer faces uncovered medical bills, lost wages, and statutory violations.
- **PROOF:** Chris Kush (American Legacy Insurance Group, on Pocketknife) describes Darnell, a small electrical contractor who bought only general liability for GC certificate requests and had no workers' compensation when his apprentice fell off a ladder and broke a wrist in March. ([source](https://www.youtube.com/watch?v=nshhikY04hc))

### `INS-122` — workers_comp_misclassification (`PRIMARY`)
- **DON'T:** NEVER skip workers' compensation coverage based solely on calling workers 'independent contractors' without verifying how your state classifies them.
- **WHEN:** Hiring or paying workers as contractors in jurisdictions with state-specific employee-count triggers, exemptions, or statutory worker-classification tests.
- **WHY:** Your internal or contractual label does not override state law; if the state treats an injured worker as an employee, general liability still excludes the claim and the uninsured business absorbs medical, wage, and employer-liability exposure.
- **PROOF:** Clause & Cover ('Business Insurance Explained (US)') warns that calling somebody an independent contractor does not settle the question if your state treats them as an employee, and mixing up customer GL injuries with employee workers' comp injuries is a costly mistake. ([source](https://www.youtube.com/watch?v=ox3fC31E-no))

### `INS-123` — commercial_vs_personal_auto (`PRIMARY`)
- **DON'T:** DO NOT insure a vehicle titled to the business, branded with a company logo, or regularly carrying tools and roof ladders under a personal auto policy.
- **WHEN:** Using vans, trucks, or personally titled vehicles full-time for job sites, deliveries, client visits, or hauling work equipment.
- **WHY:** After an at-fault collision, the personal auto carrier investigates commercial usage signals such as business logos, tools inside, and ladders on the roof, triggering a coverage fight or claim denial.
- **PROOF:** Chris Kush (American Legacy Insurance Group, on Pocketknife) details Darnell's van rear-ending a car in June while insured on a personal auto policy in his own name; once the insurer saw his company logo and tools inside, coverage turned into a fight. ([source](https://www.youtube.com/watch?v=nshhikY04hc))

### `INS-124` — hired_non_owned_auto_errands (`PRIMARY`)
- **DON'T:** DO NOT let employees drive their personal cars for bank runs, supply pickups, or work errands without adding Hired and Non-Owned Auto (HNOA) coverage.
- **WHEN:** Operating a business that owns zero company vehicles while staff periodically drive personal cars on company business.
- **WHY:** If an employee causes a crash while running a work errand in their own vehicle, the injured third party can sue the business directly, and standard general liability excludes auto accidents.
- **PROOF:** Pocketknife (with Chris Kush and licensed agent guest) notes that when an employee runs to the bank or a supply store in their own car and causes a crash, the other driver can come after the business unless Hired and Non-Owned Auto coverage is in place. ([source](https://www.youtube.com/watch?v=nshhikY04hc))

### `INS-125` — hired_non_owned_auto_physical_damage (`PRIMARY`)
- **DON'T:** DO NOT expect Hired and Non-Owned Auto (HNOA) coverage to pay for repairs to an employee's own car or a rented vehicle damaged during work travel.
- **WHEN:** Relying on an HNOA policy or endorsement when employees drive personal or rented vehicles for business tasks.
- **WHY:** HNOA is strictly a third-party liability policy protecting the business against claims from others; it excludes physical damage to the employee's vehicle and leaves rental car damage uncovered without separate physical damage coverage or a rental waiver.
- **PROOF:** Clause & Cover ('Business Insurance Explained (US)') explicitly notes that HNOA is liability coverage—it does not repair the employee's car, and rental damage requires separate physical damage coverage or a waiver. ([source](https://www.youtube.com/watch?v=ox3fC31E-no))

### `INS-126` — underwriting_application_operations (`PRIMARY`)
- **DON'T:** NEVER simplify or omit higher-risk side work—such as software installation or electrical tasks—by using a broad label like 'consultant' or 'handyman' on an insurance application.
- **WHEN:** Filling out commercial liability or professional liability underwriting applications for a multi-service small business or trade.
- **WHY:** The insurer prices and binds coverage strictly for the operations disclosed; when a loss arises from an unmentioned task like electrical work or installation, the carrier can deny the claim for misdescribing and underpricing the risk.
- **PROOF:** Chris Kush (American Legacy Insurance Group, on Pocketknife) warns against calling yourself a consultant when you also install software or a handyman when you do electrical work, because misdescribing operations lets the insurer deny claims from unmentioned work. ([source](https://www.youtube.com/watch?v=nshhikY04hc))

### `INS-127` — gl_vs_eo_coverage_boundary (`PRIMARY`)
- **DON'T:** DO NOT rely on a commercial general liability (GL) policy to cover a client's purely financial loss from bad advice, design errors, or the cost of redoing your own faulty work.
- **WHEN:** Delivering advice, designs, IT work, inspections, or contracted builds where a mistake causes economic loss or rework without third-party bodily injury or property damage.
- **WHY:** GL is restricted to third-party bodily injury, third-party property damage, and certain advertising injuries; purely financial client losses require professional liability (E&O), and redoing your own defective work is excluded from GL.
- **PROOF:** Clause & Cover ('Business Insurance Explained (US)') defines GL's boundary as excluding purely financial loss from advice, redoing your own faulty work, and damage to your own property—requiring a separate E&O layer for missed deadlines, errors, or redone designs. ([source](https://www.youtube.com/watch?v=ox3fC31E-no))

### `INS-128` — commercial_property_valuation_exclusions (`PRIMARY`)
- **DON'T:** DO NOT buy Actual Cash Value (ACV) property valuation or assume standard commercial property policies cover flood, earthquake, wear and tear, or slow leaks.
- **WHEN:** Insuring commercial buildings, equipment, or inventory under a property policy or BOP where depreciation or water/earth perils exist.
- **WHY:** ACV deducts depreciation for age and wear so payouts fall short of buying new replacements, while standard property forms only cover sudden accidental losses and exclude flood, earthquake, gradual wear, and slow leaks unless separately endorsed.
- **PROOF:** Pocketknife (with Chris Kush and licensed agent guest) explains that ACV subtracts for wear and age instead of paying replacement cost, insurance excludes wear and tear and slow leaks, and flood and earthquake require separate coverage. ([source](https://www.youtube.com/watch?v=nshhikY04hc))

### `INS-129` — bop_bundle_coverage_gaps (`PRIMARY`)
- **DON'T:** NEVER treat a Business Owner's Policy (BOP) as a complete insurance shield or assume its bundled limits and sublimits match stand-alone commercial policies.
- **WHEN:** Buying a packaged BOP for a small office, shop, or restaurant that employs staff, operates vehicles, sells advice, or holds customer data.
- **WHY:** A standard BOP only combines GL, property, and limited business income—omitting workers' comp, commercial auto for owned vehicles, E&O, flood, earthquake, and full cyber—while often imposing lower limits and tighter sublimits against one large claim.
- **PROOF:** Clause & Cover ('Business Insurance Explained (US)') calls a BOP 'the foundation slab, not the whole building,' noting it excludes workers' comp, commercial auto, E&O, flood, and earthquake, and warns owners to check large claims against its lower limits and sublimits. ([source](https://www.youtube.com/watch?v=ox3fC31E-no))

### `INS-130` — cyber_vs_crime_social_engineering (`PRIMARY`)
- **DON'T:** DO NOT assume a standard cyber insurance policy covers social-engineering or vendor-impersonation wire fraud without checking explicit policy wording and sublimits.
- **WHEN:** Selecting or relying on cyber coverage for a business that sends invoices by email, processes card payments, or executes vendor wire transfers.
- **WHY:** Social engineering and funds-transfer fraud are routinely excluded, heavily sublimited, or pushed into separate crime coverage with strict verification clauses, leaving fraudulent wire payouts largely unrecovered under a generic cyber form.
- **PROOF:** Clause & Cover ('Business Insurance Explained (US)') warns that social engineering and funds-transfer fraud are often excluded, sublimited, or placed in crime coverage unless expressly included in the cyber form. ([source](https://www.youtube.com/watch?v=ox3fC31E-no))

### `INS-131` — home_based_business_property_liability (`PRIMARY`)
- **DON'T:** DO NOT rely on a personal homeowner's policy to protect business equipment, inventory, or third-party business liability for a home-based company.
- **WHEN:** Running a consulting practice, e-commerce store, or small service business out of a residence or spare bedroom.
- **WHY:** Homeowner's policies impose low caps on business property and exclude almost all commercial liability, leaving business tools, stock, and client or visitor injury/financial lawsuits effectively uninsured.
- **PROOF:** Chris Kush (American Legacy Insurance Group, on Pocketknife) debunks the myth that a homeowner's policy covers a home-based business, noting it covers very little business property and almost no business liability. ([source](https://www.youtube.com/watch?v=nshhikY04hc))

### `INS-132` — dno_policy_seam_coordination (`PRIMARY`)
- **DON'T:** DO NOT place or renew D&O, EPLI, professional liability, and cyber policies with different brokers or on staggered schedules.
- **WHEN:** Structuring or renewing management and specialty liability insurance for an operating business with employees, clients, and data exposure.
- **WHY:** Coverage gaps live in the seams between standalone policies—such as a lawsuit alleging leadership ignored safety warnings after a warehouse injury—letting carriers point at each other's exclusions and deny the claim.
- **PROOF:** Gordon Coyle (The Coyle Group - Business Insurance, "What Does D&O Insurance Not Cover?") explains how a warehouse injury handled by workers' comp can spawn a management-negligence lawsuit that falls into the seam between policies if D&O, EPLI, E&O, and cyber are not renewed together by one broker. ([source](https://www.youtube.com/watch?v=q01Ng0inYME))

### `INS-133` — dno_bodily_injury_exclusion (`PRIMARY`)
- **DON'T:** NEVER assume a D&O policy covers executive negligence claims tied to a physical injury without verifying a bodily-injury exclusion give-back.
- **WHEN:** Evaluating D&O protection for operations with physical facilities, warehouses, or job sites where workplace injuries can trigger leadership suits.
- **WHY:** Standard D&O policies exclude bodily injury and property damage claims meant for GL or workers' comp; without narrow exclusion wording or a coverage give-back, a lawsuit claiming leadership ignored safety warnings for years gets denied.
- **PROOF:** Gordon Coyle (The Coyle Group - Business Insurance) illustrates this with a badly hurt warehouse employee whose workers' comp claim is followed by a lawsuit alleging leadership ignored safety warnings for years, turning on how the D&O bodily injury exclusion and give-back are worded. ([source](https://www.youtube.com/watch?v=q01Ng0inYME))

### `INS-134` — dno_policy_wording_audit (`PRIMARY`)
- **DON'T:** NEVER bind or renew a D&O policy based solely on the declarations page without inspecting the full policy wording for exclusions and carve-backs.
- **WHEN:** Reviewing D&O quotes, comparing competing carriers, or auditing existing management liability coverage before a claim occurs.
- **WHY:** Critical coverage determinants—including contract exclusion triggers, defense-cost sublimits, former-officer waiting periods, and major shareholder cutoffs—never appear on the dec page, so skipped wording reviews only surface in a denial letter.
- **PROOF:** Gordon Coyle (The Coyle Group - Business Insurance) warns that contract exclusion phrasing, defense carve-backs, and sublimits are never on the dec page and that few brokers ever go into the policy wording to check before a denial letter arrives. ([source](https://www.youtube.com/watch?v=q01Ng0inYME))

### `INS-135` — dno_contractual_liability_exclusion (`PRIMARY`)
- **DON'T:** DO NOT accept a D&O contractual liability exclusion phrased as "arising out of" a contract instead of narrow "for" breach-of-contract wording.
- **WHEN:** Negotiating D&O policy language for a business that relies on commercial contracts, vendor agreements, or distributor deals.
- **WHY:** When a counterparty sues for breach of contract alongside an executive tort claim like pre-deal misrepresentation, broad "arising out of" wording lets the insurer exclude the entire lawsuit, whereas "for" wording leaves the misrepresentation claim a chance at coverage.
- **PROOF:** Gordon Coyle (The Coyle Group - Business Insurance) cites a distributor suing for breach of agreement plus alleging the president misrepresented the product line: narrow "for" wording gives the misrepresentation count a shot, while broad "arising out of" wording lets the carrier deny it. ([source](https://www.youtube.com/watch?v=q01Ng0inYME))

### `INS-136` — dno_contract_defense_sublimit (`PRIMARY`)
- **DON'T:** NEVER accept a D&O contractual liability exclusion without checking or negotiating for a defense-cost carve-back on contract-related lawsuits.
- **WHEN:** Placing D&O coverage for companies exposed to commercial counterparties alleging both broken agreements and executive misconduct.
- **WHY:** Even though D&O will not indemnify contract damages for promises a company failed to keep, omitting a defense-cost carve-back (typically subject to a smaller sublimit) forces leadership to fund 100% of legal defense out of pocket from day one.
- **PROOF:** Gordon Coyle (The Coyle Group - Business Insurance) notes that brokers should specifically check contract exclusions for a carve-back providing defense costs on a contract claim—typically with a smaller limit—even when indemnity damages are excluded. ([source](https://www.youtube.com/watch?v=q01Ng0inYME))

### `INS-137` — dno_insured_vs_insured_cofounders (`PRIMARY`)
- **DON'T:** DO NOT bind D&O insurance for a founder-led or partner-owned company without negotiating Insured-vs-Insured carve-backs for co-founder lawsuits.
- **WHEN:** Insuring leadership at startups, closely held firms, or multi-founder businesses where internal governance disputes are realistic.
- **WHY:** Standard Insured-vs-Insured exclusions bar suits between people insured by the policy; when co-founders fall out and a voted-out COO sues the company and remaining partner, the ousted officer is an insured and the entire claim gets excluded unless carved back.
- **PROOF:** Gordon Coyle (The Coyle Group - Business Insurance) gives the example of two co-founders having a falling out where the voted-out COO sues his former partner and the company—an internal suit excluded under Insured vs. Insured unless explicitly carved back. ([source](https://www.youtube.com/watch?v=q01Ng0inYME))

### `INS-138` — dno_former_officer_waiting_period (`PRIMARY`)
- **DON'T:** NEVER accept a multi-year waiting period on the former-director-and-officer carve-back in a D&O Insured-vs-Insured exclusion.
- **WHEN:** Reviewing or negotiating the former-executive exception to an Insured-vs-Insured exclusion during D&O policy placement.
- **WHY:** Many D&O policies restore coverage for claims brought by former directors or officers only after a waiting period that can run for years; an ousted partner or executive will sue immediately rather than waiting, voiding protection when the dispute hits.
- **PROOF:** Gordon Coyle (The Coyle Group - Business Insurance) warns that former-D&O carve-backs often carry waiting periods running for years—longer than an ousted co-founder will wait—and advises negotiating either no waiting period or a short one. ([source](https://www.youtube.com/watch?v=q01Ng0inYME))

### `INS-139` — dno_insured_vs_insured_carvebacks (`PRIMARY`)
- **DON'T:** DO NOT bind a D&O policy without confirming Insured-vs-Insured carve-backs for shareholder derivative suits, whistleblowers, and bankruptcy trustees.
- **WHEN:** Evaluating D&O policy terms for companies with outside shareholders, regulatory exposure, or downside insolvency risk.
- **WHY:** Without explicit carve-backs, derivative suits brought on the company's behalf, insider whistleblower actions, and claims filed by a bankruptcy trustee if the company fails can trigger the Insured-vs-Insured bar and strip executives of coverage.
- **PROOF:** Gordon Coyle (The Coyle Group - Business Insurance) highlights that good D&O policies carve back shareholder derivative suits, whistleblower claims, and bankruptcy trustee claims if the company goes under—and stresses that all of these are negotiable if asked for. ([source](https://www.youtube.com/watch?v=q01Ng0inYME))

### `INS-140` — dno_investor_board_seat_exclusion (`PRIMARY`)
- **DON'T:** NEVER assume investor lawsuits are covered by D&O when an investor holds a seat on your board without checking the Insured-vs-Insured carve-back.
- **WHEN:** Placing D&O coverage for venture-backed, PE-backed, or closely held companies where major investors appoint board directors.
- **WHY:** Although shareholder suits are a core reason D&O exists, a board director is an insured under the policy, so a lawsuit brought by an investor who sits on the board can run straight into the Insured-vs-Insured exclusion unless explicitly carved out.
- **PROOF:** Gordon Coyle (The Coyle Group - Business Insurance) flags investor board seats as one of two hidden exceptions to D&O investor-lawsuit coverage, warning that an investor-director triggers the Insured-vs-Insured exclusion. ([source](https://www.youtube.com/watch?v=q01Ng0inYME))

### `INS-141` — dno_major_shareholder_exclusion (`PRIMARY`)
- **DON'T:** DO NOT accept a D&O major shareholder exclusion without checking its ownership percentage cutoff against your largest investors and requesting removal or a higher threshold.
- **WHEN:** Binding or renewing D&O coverage for a company with concentrated equity stakes, anchor VC funds, or large minority shareholders.
- **WHY:** A major shareholder exclusion bars claims from any investor owning above a fixed equity percentage; if your largest investors sit above that line, the shareholders most likely to sue leadership for mismanagement are completely excluded unless the threshold is raised or removed.
- **PROOF:** Gordon Coyle (The Coyle Group - Business Insurance) identifies the major shareholder exclusion as a key investor-suit trap: if major investors exceed the set ownership percentage, the people most likely to sue aren't covered unless someone asks to remove or raise the threshold. ([source](https://www.youtube.com/watch?v=q01Ng0inYME))

### `INS-142` — dno_prior_litigation_exclusion (`PRIMARY`)
- **DON'T:** NEVER wait until litigation has started or leadership already has knowledge of an active dispute before binding D&O coverage.
- **WHEN:** Obtaining initial D&O coverage or switching carriers while facing founder conflict, investor threats, or pending legal demands.
- **WHY:** D&O policies exclude any matter already in litigation or already known before policy inception, so delaying coverage until a dispute surfaces guarantees a prior-knowledge or pending-litigation denial.
- **PROOF:** Gordon Coyle (The Coyle Group - Business Insurance) notes at the outset of his D&O exclusions breakdown that policies will not cover anything already in litigation or already known before the policy started. ([source](https://www.youtube.com/watch?v=q01Ng0inYME))

### `INS-025` — bond_financial_guaranty (`ENCYC`)
- **DON'T:** DO NOT underwrite bond insurance ("wraps") on sub-investment-grade securities whose underlying ("shadow") rating falls below triple-B.
- **WHEN:** Underwriting financial guaranty credit enhancement for municipal or structured debt securities.
- **WHY:** Bond wrapping guarantees timely principal and interest payments on issuer default and depends on preserving the insurer's top claims-paying rating; insuring speculative-grade debt below triple-B exposes the guarantor to elevated default rates that erode its claims-paying rating.
- **PROOF:** Bond insurer investment-grade underwriting standard limiting wraps to securities with unenhanced shadow ratings between triple-B and triple-A. ([source](https://en.wikipedia.org/wiki/Bond_insurance))

### `INS-026` — bond_financial_guaranty (`ENCYC`)
- **DON'T:** DO NOT misconstrue "monoline" bond insurers as legally restricted to a single securities market such as municipal bonds.
- **WHEN:** Analyzing counterparty concentration and asset-class diversification of monoline bond insurers.
- **WHY:** "Monoline" prohibits mixing insurance lines (life, health, P&C), not underwriting across multiple distinct securities markets; assuming a monoline only wraps municipal bonds hides multi-market credit exposure across other wrapped securities.
- **PROOF:** Statutory definition of monoline financial guaranty insurers contrasted against the common misconception limiting them to municipal bonds. ([source](https://en.wikipedia.org/wiki/Bond_insurance))

### `INS-027` — catastrophe_risk_pooling (`ENCYC`)
- **DON'T:** DO NOT rely on a purely voluntary, unsubsidized risk pool to aggregate risks where participation fails without financial incentives.
- **WHEN:** Designing voluntary insurance brackets without external premium subsidies to drive broad enrollment.
- **WHY:** Risk pooling is necessary for insurance to function, yet voluntary brackets fail to attract sufficient healthy or low-risk participants for certain risks without a subsidy, breaking pool diversification and sustainability.
- **PROOF:** Actuarial risk-pooling constraint on voluntary insurance brackets: certain risks cannot be effectively pooled voluntarily unless a subsidy encourages participation. ([source](https://en.wikipedia.org/wiki/Risk_pool))

### `INS-028` — catastrophe_risk_pooling (`ENCYC`)
- **DON'T:** DO NOT retain correlated catastrophic exposures such as floods or earthquakes on a single insurer's balance sheet without multi-insurer risk pooling.
- **WHEN:** Underwriting correlated catastrophe lines (floods, earthquakes) capable of inflicting simultaneous losses across a portfolio.
- **WHY:** Unlike independent risks that average out within one book, catastrophic events hit correlated policyholders simultaneously, requiring multiple insurers to band together into a shared risk pool to prevent single-carrier exhaustion.
- **PROOF:** Multi-insurer catastrophic risk-pool structure used by insurance companies to jointly cover flood and earthquake perils. ([source](https://en.wikipedia.org/wiki/Risk_pool))

### `INS-029` — credit_derivatives_cds (`ENCYC`)
- **DON'T:** DO NOT conflate gross uncancelled bilateral CDS notional volume with net cleared credit risk exposure.
- **WHEN:** Evaluating aggregate counterparty exposure in bilateral OTC derivatives books vs centrally cleared portfolios.
- **WHY:** Uncancelled offsetting bilateral trades stack up gross notional figures without netting economic exposure, obscuring true net risk until central clearing compresses redundant contracts.
- **PROOF:** Post-2008 introduction of central clearing and cancellation of offsetting contracts, which shrank total CDS notional value from $62.2 trillion at end-2007 to roughly $8 trillion by mid-2018. ([source](https://en.wikipedia.org/wiki/Credit_default_swap))

### `INS-030` — credit_derivatives_cds (`ENCYC`)
- **DON'T:** DO NOT assume the borrower (reference entity) is a party to a CDS contract or that overlapping credit-event contracts can settle physically without an auction.
- **WHEN:** Credit event settlement (failure to pay or bankruptcy) when numerous CDS contracts—including naked positions—reference the same corporate or government borrower.
- **WHY:** Because the borrower is not a contract party and total CDS notional often exceeds physical deliverable bonds, physical delivery of defaulted bonds for face value fails at scale and requires a unified settlement auction to set a single cash payout price (face value minus bond market value).
- **PROOF:** ISDA standard CDS settlement mechanics: reference entities are non-parties, and multi-contract credit events trigger market-wide settlement auctions to fix one cash settlement price. ([source](https://en.wikipedia.org/wiki/Credit_default_swap))

### `INS-031` — flood_underwriting (`ENCYC`)
- **DON'T:** DO NOT underwrite or price property flood exposure without consulting property-level topographical maps denoting lowlands and floodplains, nor assume standard property policies cover flooding.
- **WHEN:** Assessing or underwriting real property flood loss risk in lowlands, floodplains, or terrain-variable zones.
- **WHY:** Flood susceptibility varies sharply with local elevation and floodplain boundaries; omitting property-specific topographical mapping misprices concentrated inundation risk, and non-specific property policies leave flood losses uncovered unless dedicated flood insurance is issued.
- **PROOF:** Flood insurance underwriting standard relying on property-specific topographical maps identifying floodplains and lowlands alongside dedicated flood coverage. ([source](https://en.wikipedia.org/wiki/Flood_insurance))

### `INS-032` — management_liability_underwriting (`ENCYC`)
- **DON'T:** DO NOT procure D&O coverage limited strictly to civil lawsuits without defense-cost advancement for criminal and regulatory investigations or trials.
- **WHEN:** Structuring D&O and broader management liability insurance for corporate executives facing enforcement-exposed wrongful-act allegations.
- **WHY:** Civil and criminal actions are frequently filed against directors and officers simultaneously alongside regulatory investigations; civil-only defense wording leaves executives unfunded during parallel criminal and regulatory proceedings.
- **PROOF:** D&O liability coverage practice extending defense-cost advancement to criminal and regulatory proceedings because civil and criminal actions are often brought against directors and officers simultaneously. ([source](https://en.wikipedia.org/wiki/Directors_and_officers_liability_insurance))

### `INS-033` — self_insurance_reserving (`ENCYC`)
- **DON'T:** NEVER attempt to self-insure large uncertain risks as an individual or undercapitalized entity when third-party commercial insurance is available.
- **WHEN:** Personal or small-balance-sheet risk management facing low-frequency, high-severity uncertain losses where third-party insurance exists.
- **WHY:** Individuals rarely hold liquid assets large enough to absorb tail losses, and eliminating a commercial insurer's carrying-costs yields too little premium savings to compensate for catastrophic balance-sheet ruin.
- **PROOF:** Self-insurance capitalization and risk-pooling threshold documented in actuarial risk-retention practice: individuals lack sufficient capital and premium carrying-cost savings to justify retaining large uncertain losses. ([source](https://en.wikipedia.org/wiki/Self-insurance))

### `INS-034` — syndicate_and_reinsurance_markets (`ENCYC`)
- **DON'T:** DO NOT model or underwrite counterparty exposure at Lloyd's of London as a single balance-sheet insurance company.
- **WHEN:** Placing specialty, marine, or reinsurance "slips" or evaluating claim-paying solvency across the Lloyd's marketplace.
- **WHY:** Lloyd's is not an insurance company but a statutory partially mutualised marketplace of independent syndicates backed by corporate and private "Names" through a three-tier chain of security (syndicate assets, members' funds at Lloyd's, and the Council-controlled Central Fund), so solvency and risk backing reside at syndicate and layered mutual tiers rather than one corporate balance sheet.
- **PROOF:** Lloyd's Act 1871 governance and 31 December 2024 "chain of security" (£92.5 billion syndicate-level assets, £30.5 billion members' funds at Lloyd's, and £2.9 billion third mutual link including the Central Fund across 78 syndicates and 51 managing agencies). ([source](https://en.wikipedia.org/wiki/Lloyd%27s_of_London))

### `INS-035` — title_insurance (`ENCYC`)
- **DON'T:** DO NOT assume title insurance applies only to fee simple deeds or mortgages while leaving easements, leases, or life estates uninsured.
- **WHEN:** Acquiring, encumbering, or financing non-freehold or partial real property interests in US or Canadian transactions.
- **WHY:** Title defects and enforceability challenges impair easements, leases, and life estates just like fee simple titles, leaving partial-interest holders undefended and unindemnified if they skip dedicated title coverage.
- **PROOF:** Real property title insurance scope covering fee simple ownership, mortgages, easements, leases, and life estates in US and Canadian indemnity practice. ([source](https://en.wikipedia.org/wiki/Title_insurance))

## Tier B — Behavioral, Cognitive & Social Mechanics (3)

### `INS-093` — ucr_fee_schedule_disclosure (`PRIMARY`)
- **DON'T:** NEVER publicly advertise or disclose the exact ZIP-code UCR (Usual, Customary, and Reasonable) percentile threshold (e.g., 50th, 75th, or 90th percentile) used to cap out-of-network reimbursements.
- **WHEN:** When publishing out-of-network reimbursement policies or communicating UCR pricing methodology to healthcare providers.
- **WHY:** Providers immediately treat any disclosed percentile ceiling as a pricing anchor and raise their billed charges up to that exact threshold even when they would otherwise charge less, systematically inflating out-of-network claim payouts.
- **PROOF:** HN practitioner bhupy on insurer UCR pricing (HN item 35887281): notes actuaries peg UCR around the 75th (or 50th-90th) ZIP-code percentile and payers deliberately hide the exact percentile so providers cannot anchor bills to it. ([source](https://news.ycombinator.com/item?id=35887281))

### `INS-108` — commercial_property_underwriting_eligibility (`PRIMARY`)
- **DON'T:** DO NOT promise a commercial property client Special Form coverage before underwriting reviews their loss history and risk exposures.
- **WHEN:** Setting coverage expectations with a commercial property prospect during initial discovery or quoting.
- **WHY:** Carriers retain discretion to offer only Basic or Broad Form when an account has adverse loss history or elevated property hazards, forcing the broker to walk back promised "all risk" Special Form terms.
- **PROOF:** Fusco On Insurance notes that although their agency places Special Form ~99% of the time when requested, clients sometimes cannot choose because carriers restrict them to Basic or Broad Form based on loss history or risk exposures. ([source](https://www.youtube.com/watch?v=EVpr7s0kPFo))

### `INS-113` — cyber_risk_qualification (`PRIMARY`)
- **DON'T:** DO NOT skip or defer cyber insurance on the assumption that only technology companies carry cyber risk or that coverage is only needed when contractually mandated.
- **WHEN:** Evaluating whether a non-technology enterprise needs cyber risk transfer when no statute or customer contract explicitly requires it.
- **WHY:** Because business operations across all sectors are digitally interconnected and human error is omnipresent, non-tech companies suffer major regulatory and breach losses while remaining completely self-insured if they wait for a contractual mandate.
- **PROOF:** Monica (S4 Events) recounts that during cyber insurance's first decade most organizations ignored it thinking only tech firms faced cyber risk or bought it only when forced by contract, before post-2014 privacy laws and losses proved universal exposure. ([source](https://www.youtube.com/watch?v=L-1vjCPZ91Y))
