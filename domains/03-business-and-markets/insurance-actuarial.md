# Insurance & Actuarial Risk (`46` constraints)

> Death spirals, correlated catastrophes, LMX/CDS spirals & long-tail liability  
> Pillar: [Business, Finance, Sales & Law](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (35)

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

## Tier A — Empirical Failure Modes & Postmortems (11)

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
