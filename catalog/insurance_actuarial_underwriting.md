# Insurance, Underwriting & Actuarial Risk — Negative-Space Constraints (`35` verified)

> Death spirals, correlated catastrophes, LMX/CDS spirals, exclusions & long-tail liability  
> **Compressed constraints:** `35` | **Back to:** [README.md](../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (24)

### `INS-001` — adverse_selection_and_pricing
- **DON'T:** NEVER offer a single pooled price for heterogeneous-quality risks or goods when only the counterparty observes true quality.
- **WHEN (Context/Regime):** Markets or insurance pools operating under one-sided asymmetric information where quality or risk level is private to the seller or applicant and unobservable to the buyer or underwriter.
- **WHY IT BREAKS:** Because the uninformed party cannot verify quality, its willingness to pay drops below the true value of high-quality offerings to price in the risk of hidden "lemons"; high-quality holders refuse the discounted price and exit, concentrating low-quality risks until mutually beneficial trades collapse into market failure.
- **PROOF:** George Akerlof's "The Market for 'Lemons'" adverse selection model and life insurance adverse selection documented since the 1860s. ([source](https://en.wikipedia.org/wiki/Adverse_selection))

### `INS-002` — bond_financial_guaranty
- **DON'T:** NEVER allow a statutory financial guaranty ("monoline") bond insurer to simultaneously underwrite life, health, or property-and-casualty insurance lines.
- **WHEN (Context/Regime):** Licensing, structuring, or capitalizing a bond ("financial guaranty") insurer under statutory monoline rules.
- **WHY IT BREAKS:** Statutes restrict bond insurers to monoline status specifically to forbid participation in unrelated lines (life, health, P&C) whose claim shocks could cross-contaminate and impair reserves backing guaranteed principal and interest payments.
- **PROOF:** Statutory monoline insurance regulation governing bond/financial guaranty insurers ("the monolines") separating bond wraps from life, health, and P&C lines. ([source](https://en.wikipedia.org/wiki/Bond_insurance))

### `INS-003` — bond_financial_guaranty
- **DON'T:** DO NOT pay a bond insurance premium for credit enhancement when the insurer's claims-paying rating does not exceed the security's underlying ("shadow") rating.
- **WHEN (Context/Regime):** Evaluating lump-sum or installment premiums for financial guaranty credit enhancement relative to issuer interest savings or security value uplift.
- **WHY IT BREAKS:** Because a wrapped security takes the higher of the guarantor's claims-paying rating or its unenhanced shadow rating, buying a wrap from an insurer rated at or below the bond's shadow rating delivers zero rating uplift, zero interest savings, and negative net economics after premium cost.
- **PROOF:** Bond credit-enhancement rating rule: insured security rating equals max(insurer claims-paying rating, underlying shadow rating). ([source](https://en.wikipedia.org/wiki/Bond_insurance))

### `INS-004` — capital_adequacy_and_hedging
- **DON'T:** NEVER sell mass volumes of unhedged insurance protection without offsetting hedges or matched risk-bearing capacity.
- **WHEN (Context/Regime):** Underwriting large-scale commercial, casualty, or financial insurance portfolios exposed to correlated systemic crises.
- **WHY IT BREAKS:** Unhedged liabilities trigger simultaneously without offsetting hedge cash flows during a systemic shock, exhausting insurer capital and liquidity and forcing insolvency or state takeover.
- **PROOF:** AIG's 2008 collapse—attributed by the Financial Crisis Inquiry Commission to mass sales of unhedged insurance—requiring a $180 billion U.S. Federal Reserve bailout, controlling government ownership, and $205 billion in restructuring repayments through 2012. ([source](https://en.wikipedia.org/wiki/American_International_Group))

### `INS-005` — catastrophe_and_contract_liability
- **DON'T:** NEVER treat a standard contractual force majeure clause as a permanent discharge of performance obligations.
- **WHEN (Context/Regime):** An extraordinary event beyond the parties' control prevents fulfillment of an active contract containing a standard force majeure clause.
- **WHY IT BREAKS:** In practice, most force majeure clauses do not permanently excuse non-performance but merely suspend obligations for the duration of the event, putting a party in breach if it refuses to resume performance once the force majeure subsides.
- **PROOF:** Contract-law doctrine governing force majeure clauses across war, strike, riot, crime, epidemic, natural disaster, and sudden legal change events. ([source](https://en.wikipedia.org/wiki/Force_majeure))

### `INS-006` — catastrophe_and_contract_liability
- **DON'T:** NEVER invoke force majeure to excuse contractual non-performance caused by your own negligence or malfeasance.
- **WHEN (Context/Regime):** A contracting party fails to meet obligations after its own negligent operations or misconduct materially impaired performance.
- **WHY IT BREAKS:** Force majeure covers only extraordinary events beyond a party's reasonable control; adverse effects caused by the party's own negligence or malfeasance fail that threshold test and leave full breach liability intact.
- **PROOF:** Contract-law force majeure exclusion barring relief where a party's negligence or malfeasance materially impairs its ability to perform. ([source](https://en.wikipedia.org/wiki/Force_majeure))

### `INS-007` — catastrophe_and_contract_liability
- **DON'T:** DO NOT rely on force majeure to excuse cancellation or non-performance caused by ordinary, predictable natural forces such as routine rain.
- **WHEN (Context/Regime):** Executing weather-exposed contracts (such as outdoor public events) without a specific contractual weather-cancellation clause.
- **WHY IT BREAKS:** Force majeure excludes usual and natural consequences of external forces; ordinary predictable rain is foreseeable rather than extraordinary, so canceling under force majeure leaves the canceling party liable for breach.
- **PROOF:** Contract-law outdoor public event cancellation rule classifying ordinary predictable rain as outside force majeure. ([source](https://en.wikipedia.org/wiki/Force_majeure))

### `INS-008` — catastrophe_and_contract_liability
- **DON'T:** NEVER expect force majeure protection for a flash flood or torrential-rain disruption if the venue was sited on a known flood plain or in a known torrential-rain area.
- **WHEN (Context/Regime):** Selecting or contracting outdoor venues or physical sites in areas with documented flood-plain or torrential-rain exposure.
- **WHY IT BREAKS:** While a flash flood damaging a venue normally qualifies as force majeure, pre-existing site knowledge of flood-plain or torrential-rain risk removes the element of unforeseeability beyond reasonable control and voids force majeure immunity.
- **PROOF:** Contract-law flood-plain exception barring force majeure relief for flash-flood event cancellations on known flood plains or torrential-rain zones. ([source](https://en.wikipedia.org/wiki/Force_majeure))

### `INS-009` — catastrophe_and_contract_liability
- **DON'T:** DO NOT invoke a general force majeure clause to excuse or reallocate a risk specifically contemplated elsewhere in the contract.
- **WHEN (Context/Regime):** A contract already contains express terms governing cancellation, suspension, or liability for a named contingency (e.g., an explicit rain-cancellation clause).
- **WHY IT BREAKS:** Force majeure does not apply to circumstances specifically contemplated in the agreement; express risk-allocation provisions supersede general force majeure relief and enforce the contract's stated remedies.
- **PROOF:** Contract-law exclusion denying force majeure relief where an outdoor event contract expressly permits or requires cancellation for rain. ([source](https://en.wikipedia.org/wiki/Force_majeure))

### `INS-010` — catastrophe_and_contract_liability
- **DON'T:** NEVER conflate "act of God" with a contractual force majeure clause as legally interchangeable doctrines.
- **WHEN (Context/Regime):** Drafting or litigating liability excuses involving natural disasters alongside human-made disruptions (war, strikes, riots, sudden legal changes).
- **WHY IT BREAKS:** Acts of God and force majeure remain legally distinct categories; force majeure encompasses non-natural extraordinary events and operates under contract-specific suspension rules, so treating them as identical misstates scope and legal defenses.
- **PROOF:** Contract-law distinction holding that acts of God remain legally distinct from force majeure clauses even when included within them. ([source](https://en.wikipedia.org/wiki/Force_majeure))

### `INS-011` — catastrophe_and_contract_liability
- **DON'T:** DO NOT assume mere increased difficulty or hazard automatically triggers force majeure when performance remains possible.
- **WHEN (Context/Regime):** Asserting force majeure under international-law obligations or borderline commercial disruptions such as unusually heavy rain that impedes but does not prevent performance.
- **WHY IT BREAKS:** Under international law, force majeure requires an irresistible force making performance materially impossible, while commercial cases where performance is merely more difficult fall into fact-intensive borderline disputes rather than assured legal excuse.
- **PROOF:** Borderline heavy-rain contract-law standard ("significantly more difficult, but not impossible") and the international-law requirement that force majeure render fulfillment "materially impossible." ([source](https://en.wikipedia.org/wiki/Force_majeure))

### `INS-012` — credit_derivatives_cds
- **DON'T:** NEVER treat a Credit Default Swap (CDS) as regulated indemnity insurance or assume the protection buyer holds an insurable interest in the underlying debt.
- **WHEN (Context/Regime):** Over-the-counter credit derivative trading under ISDA forms, especially post-2000 US regulatory exemption.
- **WHY IT BREAKS:** Unlike indemnity insurance, CDSs require neither debt ownership nor an actual suffered loss and fall outside insurance regulation, allowing "naked" speculative buyers to dominate the market and scale credit exposure far beyond the underlying debt's face value.
- **PROOF:** 2000 US statutory exemption of CDSs from regulation and market dominance of "naked" CDS contracts (buyers not owning the debt) held by speculators by 2002 under ISDA standard forms. ([source](https://en.wikipedia.org/wiki/Credit_default_swap))

### `INS-013` — credit_derivatives_cds
- **DON'T:** NEVER sell concentrated bilateral CDS protection in an opaque, non-cleared market without central clearing and systemic counterparty transparency.
- **WHEN (Context/Regime):** Writing bilateral OTC credit default swaps without central clearinghouses or aggregate market position visibility.
- **WHY IT BREAKS:** Lack of transparency hides concentrated protection-seller obligations across interconnected counterparties; when correlated credit events (bankruptcy or failure to pay) trigger simultaneous payouts, unreserved sellers suffer systemic insolvency requiring emergency state intervention.
- **PROOF:** 2008 financial crisis collapse of the $62.2 trillion end-2007 bilateral CDS market, forcing an $85 billion US government loan to bail out major protection seller AIG. ([source](https://en.wikipedia.org/wiki/Credit_default_swap))

### `INS-014` — management_liability_underwriting
- **DON'T:** NEVER rely on Directors and Officers (D&O) liability insurance to indemnify losses arising from intentional illegal acts.
- **WHEN (Context/Regime):** Directors, officers, or organizations facing claims or judgments for deliberate unlawful conduct committed in an official corporate capacity.
- **WHY IT BREAKS:** Although D&O policies cover alleged wrongful acts and may advance defense costs, intentional illegal acts are typically excluded from coverage, stripping executives and the company of indemnification once intentional illegality is established.
- **PROOF:** Standard D&O liability policy exclusions barring indemnification for intentional illegal acts by corporate directors or officers. ([source](https://en.wikipedia.org/wiki/Directors_and_officers_liability_insurance))

### `INS-015` — moral_hazard_and_incentives
- **DON'T:** NEVER assume an insured party will maintain pre-coverage risk discipline after insurance shifts full loss costs away from it under unobservable behavior.
- **WHEN (Context/Regime):** Post-transaction insurance contracts where the insured knows more about its intentions than the cost-bearing insurer and does not bear full downside costs.
- **WHY IT BREAKS:** Once the transaction transfers financial consequences to the insurer, asymmetric information gives the insured a direct incentive to increase risk exposure after binding coverage, degrading loss experience to the detriment of the cost-bearing party.
- **PROOF:** Economic moral hazard theory detailing post-transaction behavioral shifts by insured corporations taking higher risks when insurance covers associated costs. ([source](https://en.wikipedia.org/wiki/Moral_hazard))

### `INS-016` — moral_hazard_and_incentives
- **DON'T:** NEVER delegate risk-bearing decisions to an agent with misaligned incentives while the agent holds private information about its actions or intentions.
- **WHEN (Context/Regime):** Principal–agent relationships in which an agent acts on a principal's behalf, costs fall on the principal, and the principal cannot fully observe the agent's actions or intentions.
- **WHY IT BREAKS:** Because the agent does not bear the full cost of failure and its behavior is unobservable, misaligned incentives induce the agent to take excessive risk relative to the principal's tolerance.
- **PROOF:** Agency theory principal–agent moral hazard model where unaligned agent incentives and private information drive excessive risk-taking against the principal. ([source](https://en.wikipedia.org/wiki/Moral_hazard))

### `INS-017` — reinsurance_capacity
- **DON'T:** DO NOT attempt to expand a primary insurer's policy-writing volume beyond its balance-sheet underwriting capacity without ceding policy liabilities through reinsurance.
- **WHEN (Context/Regime):** Primary insurance carriers operating near statutory or capital-backed underwriting capacity limits.
- **WHY IT BREAKS:** Retained policy liabilities directly consume the primary insurer's underwriting capacity ceiling, capping new policy issuance; ceding all or part of policy risk to a reinsurer removes those assumed liabilities from the primary insurer's capacity count and unlocks room to underwrite additional policies.
- **PROOF:** Reinsurance capacity-relief rule: liabilities assumed by a reinsurer in exchange for cash or a percentage of policy premiums no longer count against the primary insurer's underwriting capacity. ([source](https://en.wikipedia.org/wiki/Reinsurance))

### `INS-018` — risk_pooling_and_plan_design
- **DON'T:** NEVER structure insurance plans with pooled premiums that allow lower-risk policyholders to switch plans or drop coverage without risk-adjustment or retention mechanisms.
- **WHEN (Context/Regime):** Voluntary or multi-plan insurance markets (such as health insurance pools) where lower-risk members pay pooled rates above their individual risk.
- **WHY IT BREAKS:** Lower-risk policyholders exit for cheaper policies or uninsurance, raising the average risk of the remaining covered population; insurers must rapidly raise premiums, triggering further defections by remaining lower-risk members until costs supposedly covered by insurance are pushed back onto the insured.
- **PROOF:** Cutler and Zeckhauser (1998), "Adverse Selection in Health Insurance," defining the "adverse selection death spiral." ([source](https://en.wikipedia.org/wiki/Death_spiral_%28insurance%29))

### `INS-019` — self_insurance_compliance
- **DON'T:** DO NOT self-insure statutory compulsory lines or regulated benefit exposures without verifying legal permissibility and obtaining required special self-insurance licenses.
- **WHEN (Context/Regime):** Operating in jurisdictions with mandatory third-party auto liability laws or sponsoring regulated lines such as employee benefits insurance.
- **WHY IT BREAKS:** Compulsory third-party statutes legally prohibit unapproved self-retention outright, and self-insuring regulated benefit programs without the required special license violates regulatory authorization requirements.
- **PROOF:** Statutory compulsory insurance restrictions (e.g., mandatory third-party car insurance in certain jurisdictions) and special licensing mandates for self-insured employee benefits insurance. ([source](https://en.wikipedia.org/wiki/Self-insurance))

### `INS-020` — self_insurance_reserving
- **DON'T:** NEVER treat unreserved risk retention ("going bare") as self-insurance without funding captive or on-balance-sheet provisions calibrated to actuarial data and the law of large numbers.
- **WHEN (Context/Regime):** Organizations replacing commercial insurance policies with internal risk retention to save on commercial carrying-costs.
- **WHY IT BREAKS:** Savings come only from eliminating commercial insurer carrying-costs, not from eliminating expected loss funding; skipping actuarially provisioned reserves leaves future claims unfunded and forces emergency liquidation of operating assets when losses hit.
- **PROOF:** Prudent self-insurance reserving rule requiring captive or on-balance-sheet provisions sized via actuarial calculations and the law of large numbers to match future uncertain losses. ([source](https://en.wikipedia.org/wiki/Self-insurance))

### `INS-021` — subrogation_recovery
- **DON'T:** DO NOT assume an indemnity payout or debt satisfaction extinguishes legal recovery rights against a third party, nor assume subrogation requires an express contractual clause.
- **WHEN (Context/Regime):** Third-party insurers or second creditors (subrogees) paying claims or satisfying obligations on behalf of an insured or primary obligee (subrogor).
- **WHY IT BREAKS:** Subrogation typically arises automatically by operation of law or statute—not solely by contract—transferring and keeping alive the subrogor's subsisting or revived legal rights so the subrogee can enforce debt or damage collection for its own benefit.
- **PROOF:** Common-law equitable doctrine of subrogation developed in the English Court of Chancery (with analogous civil-law doctrines), operating by law, statute, or agreement between subrogee and subrogor. ([source](https://en.wikipedia.org/wiki/Subrogation))

### `INS-022` — title_insurance
- **DON'T:** NEVER assume recording a deed at a US state recorder of deeds office grants indefeasible title or eliminates the need for title insurance.
- **WHEN (Context/Regime):** Acquiring real property or originating real-estate-backed mortgages in US jurisdictions using county/state recorders of deeds.
- **WHY IT BREAKS:** Unlike indefeasible title registration systems outside the US, US state recorders of deeds generally do not guarantee indefeasible title, leaving un-insured owners and lenders exposed to prior title defects, mortgage unenforceability, and title-attack litigation costs.
- **PROOF:** US deed recording framework contrasted with guaranteed land registration systems (prompting formation of the first title insurer, Law Property Assurance and Trust Society, in Pennsylvania in 1853). ([source](https://en.wikipedia.org/wiki/Title_insurance))

### `INS-023` — title_insurance
- **DON'T:** NEVER assume a mortgage lender's loan title policy provides any defense or financial loss coverage for the property buyer/owner.
- **WHEN (Context/Regime):** Closing a financed real estate purchase where an institutional mortgage lender mandates a lender's title policy.
- **WHY IT BREAKS:** A loan policy protects solely the lender's collateral interest in the mortgage loan and provides zero coverage for the buyer/owner; without purchasing a separate owner policy, the buyer bears full monetary loss and legal defense costs from title defects.
- **PROOF:** US/Canada title insurance dual-policy structure separating lender loan policies from independent buyer owner policies (often issued together at a simultaneous-issue discount). ([source](https://en.wikipedia.org/wiki/Title_insurance))

### `INS-024` — underinsurance_average
- **DON'T:** NEVER underinsure property (Sum Insured < Current Value) on a policy subject to the condition of average while expecting partial losses up to Sum Insured to be paid in full.
- **WHEN (Context/Regime):** Partial loss claims on property or indemnity policies containing an average/underinsurance clause where Sum Insured is less than Current Value.
- **WHY IT BREAKS:** Insurers price premiums on total-destruction exposure; under the condition of average, Sum Insured is paid in full only upon total destruction, while more frequent partial losses are reduced pro rata by (Sum Insured / Current Value), forcing the policyholder to absorb the proportional shortfall even on claims below Sum Insured.
- **PROOF:** Condition of average / US underinsurance / Commonwealth pro rata condition of average formula: Payout = Adjusted Loss * (Sum Insured / Current Value). ([source](https://en.wikipedia.org/wiki/Condition_of_average))

## Tier A — Repeated Empirical Failure Modes & Postmortems (11)

### `INS-025` — bond_financial_guaranty
- **DON'T:** DO NOT underwrite bond insurance ("wraps") on sub-investment-grade securities whose underlying ("shadow") rating falls below triple-B.
- **WHEN (Context/Regime):** Underwriting financial guaranty credit enhancement for municipal or structured debt securities.
- **WHY IT BREAKS:** Bond wrapping guarantees timely principal and interest payments on issuer default and depends on preserving the insurer's top claims-paying rating; insuring speculative-grade debt below triple-B exposes the guarantor to elevated default rates that erode its claims-paying rating.
- **PROOF:** Bond insurer investment-grade underwriting standard limiting wraps to securities with unenhanced shadow ratings between triple-B and triple-A. ([source](https://en.wikipedia.org/wiki/Bond_insurance))

### `INS-026` — bond_financial_guaranty
- **DON'T:** DO NOT misconstrue "monoline" bond insurers as legally restricted to a single securities market such as municipal bonds.
- **WHEN (Context/Regime):** Analyzing counterparty concentration and asset-class diversification of monoline bond insurers.
- **WHY IT BREAKS:** "Monoline" prohibits mixing insurance lines (life, health, P&C), not underwriting across multiple distinct securities markets; assuming a monoline only wraps municipal bonds hides multi-market credit exposure across other wrapped securities.
- **PROOF:** Statutory definition of monoline financial guaranty insurers contrasted against the common misconception limiting them to municipal bonds. ([source](https://en.wikipedia.org/wiki/Bond_insurance))

### `INS-027` — catastrophe_risk_pooling
- **DON'T:** DO NOT rely on a purely voluntary, unsubsidized risk pool to aggregate risks where participation fails without financial incentives.
- **WHEN (Context/Regime):** Designing voluntary insurance brackets without external premium subsidies to drive broad enrollment.
- **WHY IT BREAKS:** Risk pooling is necessary for insurance to function, yet voluntary brackets fail to attract sufficient healthy or low-risk participants for certain risks without a subsidy, breaking pool diversification and sustainability.
- **PROOF:** Actuarial risk-pooling constraint on voluntary insurance brackets: certain risks cannot be effectively pooled voluntarily unless a subsidy encourages participation. ([source](https://en.wikipedia.org/wiki/Risk_pool))

### `INS-028` — catastrophe_risk_pooling
- **DON'T:** DO NOT retain correlated catastrophic exposures such as floods or earthquakes on a single insurer's balance sheet without multi-insurer risk pooling.
- **WHEN (Context/Regime):** Underwriting correlated catastrophe lines (floods, earthquakes) capable of inflicting simultaneous losses across a portfolio.
- **WHY IT BREAKS:** Unlike independent risks that average out within one book, catastrophic events hit correlated policyholders simultaneously, requiring multiple insurers to band together into a shared risk pool to prevent single-carrier exhaustion.
- **PROOF:** Multi-insurer catastrophic risk-pool structure used by insurance companies to jointly cover flood and earthquake perils. ([source](https://en.wikipedia.org/wiki/Risk_pool))

### `INS-029` — credit_derivatives_cds
- **DON'T:** DO NOT conflate gross uncancelled bilateral CDS notional volume with net cleared credit risk exposure.
- **WHEN (Context/Regime):** Evaluating aggregate counterparty exposure in bilateral OTC derivatives books vs centrally cleared portfolios.
- **WHY IT BREAKS:** Uncancelled offsetting bilateral trades stack up gross notional figures without netting economic exposure, obscuring true net risk until central clearing compresses redundant contracts.
- **PROOF:** Post-2008 introduction of central clearing and cancellation of offsetting contracts, which shrank total CDS notional value from $62.2 trillion at end-2007 to roughly $8 trillion by mid-2018. ([source](https://en.wikipedia.org/wiki/Credit_default_swap))

### `INS-030` — credit_derivatives_cds
- **DON'T:** DO NOT assume the borrower (reference entity) is a party to a CDS contract or that overlapping credit-event contracts can settle physically without an auction.
- **WHEN (Context/Regime):** Credit event settlement (failure to pay or bankruptcy) when numerous CDS contracts—including naked positions—reference the same corporate or government borrower.
- **WHY IT BREAKS:** Because the borrower is not a contract party and total CDS notional often exceeds physical deliverable bonds, physical delivery of defaulted bonds for face value fails at scale and requires a unified settlement auction to set a single cash payout price (face value minus bond market value).
- **PROOF:** ISDA standard CDS settlement mechanics: reference entities are non-parties, and multi-contract credit events trigger market-wide settlement auctions to fix one cash settlement price. ([source](https://en.wikipedia.org/wiki/Credit_default_swap))

### `INS-031` — flood_underwriting
- **DON'T:** DO NOT underwrite or price property flood exposure without consulting property-level topographical maps denoting lowlands and floodplains, nor assume standard property policies cover flooding.
- **WHEN (Context/Regime):** Assessing or underwriting real property flood loss risk in lowlands, floodplains, or terrain-variable zones.
- **WHY IT BREAKS:** Flood susceptibility varies sharply with local elevation and floodplain boundaries; omitting property-specific topographical mapping misprices concentrated inundation risk, and non-specific property policies leave flood losses uncovered unless dedicated flood insurance is issued.
- **PROOF:** Flood insurance underwriting standard relying on property-specific topographical maps identifying floodplains and lowlands alongside dedicated flood coverage. ([source](https://en.wikipedia.org/wiki/Flood_insurance))

### `INS-032` — management_liability_underwriting
- **DON'T:** DO NOT procure D&O coverage limited strictly to civil lawsuits without defense-cost advancement for criminal and regulatory investigations or trials.
- **WHEN (Context/Regime):** Structuring D&O and broader management liability insurance for corporate executives facing enforcement-exposed wrongful-act allegations.
- **WHY IT BREAKS:** Civil and criminal actions are frequently filed against directors and officers simultaneously alongside regulatory investigations; civil-only defense wording leaves executives unfunded during parallel criminal and regulatory proceedings.
- **PROOF:** D&O liability coverage practice extending defense-cost advancement to criminal and regulatory proceedings because civil and criminal actions are often brought against directors and officers simultaneously. ([source](https://en.wikipedia.org/wiki/Directors_and_officers_liability_insurance))

### `INS-033` — self_insurance_reserving
- **DON'T:** NEVER attempt to self-insure large uncertain risks as an individual or undercapitalized entity when third-party commercial insurance is available.
- **WHEN (Context/Regime):** Personal or small-balance-sheet risk management facing low-frequency, high-severity uncertain losses where third-party insurance exists.
- **WHY IT BREAKS:** Individuals rarely hold liquid assets large enough to absorb tail losses, and eliminating a commercial insurer's carrying-costs yields too little premium savings to compensate for catastrophic balance-sheet ruin.
- **PROOF:** Self-insurance capitalization and risk-pooling threshold documented in actuarial risk-retention practice: individuals lack sufficient capital and premium carrying-cost savings to justify retaining large uncertain losses. ([source](https://en.wikipedia.org/wiki/Self-insurance))

### `INS-034` — syndicate_and_reinsurance_markets
- **DON'T:** DO NOT model or underwrite counterparty exposure at Lloyd's of London as a single balance-sheet insurance company.
- **WHEN (Context/Regime):** Placing specialty, marine, or reinsurance "slips" or evaluating claim-paying solvency across the Lloyd's marketplace.
- **WHY IT BREAKS:** Lloyd's is not an insurance company but a statutory partially mutualised marketplace of independent syndicates backed by corporate and private "Names" through a three-tier chain of security (syndicate assets, members' funds at Lloyd's, and the Council-controlled Central Fund), so solvency and risk backing reside at syndicate and layered mutual tiers rather than one corporate balance sheet.
- **PROOF:** Lloyd's Act 1871 governance and 31 December 2024 "chain of security" (£92.5 billion syndicate-level assets, £30.5 billion members' funds at Lloyd's, and £2.9 billion third mutual link including the Central Fund across 78 syndicates and 51 managing agencies). ([source](https://en.wikipedia.org/wiki/Lloyd%27s_of_London))

### `INS-035` — title_insurance
- **DON'T:** DO NOT assume title insurance applies only to fee simple deeds or mortgages while leaving easements, leases, or life estates uninsured.
- **WHEN (Context/Regime):** Acquiring, encumbering, or financing non-freehold or partial real property interests in US or Canadian transactions.
- **WHY IT BREAKS:** Title defects and enforceability challenges impair easements, leases, and life estates just like fee simple titles, leaving partial-interest holders undefended and unindemnified if they skip dedicated title coverage.
- **PROOF:** Real property title insurance scope covering fee simple ownership, mortgages, easements, leases, and life estates in US and Canadian indemnity practice. ([source](https://en.wikipedia.org/wiki/Title_insurance))
