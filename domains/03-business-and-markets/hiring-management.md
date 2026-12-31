# Hiring, Management & Org Design (`183` constraints)

> Broken incentives, interview traps, retention killers & org pathologies  
> Pillar: [Business, Finance, Sales & Law](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (25)

### `ORG-001` — shift_staffing_and_supervisory_coverage (`PRIMARY`)
- **DON'T:** Do NOT eliminate redundant control-board operator positions, schedule operators for 30 consecutive 12-hour shifts, allow early lead-operator departures with brief verbal handovers, or leave an active unit startup without replacing a departing supervisor.
- **WHEN:** Staffing and supervising high-workload refinery unit startups across multiple concurrent process units.
- **WHY:** Cumulative 30-day fatigue, abbreviated handoffs, removed peer board operators, and unreplaced supervisory absences strip away cross-checking and cognitive bandwidth precisely when abnormal process trends require diagnosis.
- **PROOF:** US CSB BP Texas City (2005) investigation: after 1999 budget cuts eliminated a second board operator, on March 23, 2005 the lead operator briefly updated the night operator and left an hour early, an operator starting his 30th straight workday took the board at 6:00 a.m., and the day supervisor left at ~11:00 a.m. for a family medical emergency with no replacement assigned, leaving one operator overseeing three units including the ISOM startup. ([source](https://www.youtube.com/watch?v=goSEyGNfiPM))

### `ORG-056` — ma_franchise_ic_misclassification (`PRIMARY`)
- **DON'T:** NEVER classify service workers in Massachusetts as independent contractors under a franchise agreement when the company bills clients and remits net payouts.
- **WHEN:** When operating a service business (such as commercial janitorial cleaning) in Massachusetts using franchise agreements that route customer billing through the franchisor and deduct fees before paying workers.
- **WHY:** Under Mass. Gen. Laws ch. 149, § 148B (the Massachusetts Independent Contractor Statute), courts disregard the franchise label and hold the franchisees misclassified as employees, exposing the company to exemplar trials, class-action claims, and statutory employee damages.
- **PROOF:** Awuah v. Coverall North America, Inc., 740 F. Supp. 2d 240 (D. Mass. 2010) (citing 707 F. Supp. 2d 80, 85, holding Massachusetts Coverall janitorial franchisees misclassified under M.G.L. ch. 149, § 148B). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ORG-057` — ic_misclassification_erisa_coverage_denial (`PRIMARY`)
- **DON'T:** NEVER assume general casualty or liability insurance will defend the company, CEO, or 401(k) plan against ERISA claims tied to contractor misclassification.
- **WHEN:** When classifying workers as independent contractors outside a company's 401(k) or ERISA benefit plans and relying on general corporate casualty coverage for employment disputes.
- **WHY:** Misclassified former workers can bring ERISA benefit-violation suits naming the employer, executive officers (such as the CEO), and the 401(k) plan, and casualty insurers may refuse to defend or indemnify—winning summary judgment on coverage denial and leaving the company and fiduciaries unshielded.
- **PROOF:** Euchner-USA, Inc. v. Hartford Cas. Ins. Co., Docket No. 13-2021-cv (2d Cir. 2014) (Hartford denied coverage and refused to defend Euchner-USA, CEO Michael Ladd, and the 401-k Plan in an ERISA misclassification suit; N.D.N.Y. granted summary judgment to Hartford). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ORG-058` — flsa_enterprise_shell_partnership (`PRIMARY`)
- **DON'T:** NEVER route sales or labor through a separate general partnership that produces nothing itself to avoid FLSA enterprise coverage or treat workers as independent contractors.
- **WHEN:** When an operating corporate enterprise uses a nominally separate partnership as its sales predecessor or affiliate to engage workers without paying FLSA or state overtime.
- **WHY:** Courts pierce the artificial separation by treating the non-producing partnership as merely a predecessor or affiliate of the FLSA-covered corporate enterprise and the worker as an employee of all entities, granting summary judgment for unpaid overtime.
- **PROOF:** Fegley v. Higgins, 760 F. Supp. 617 (E.D. Mich. 1991) (court granted plaintiff summary judgment on FLSA and Michigan Minimum Wage Act overtime liability against Foremost Industries, Inc., CMRA, Inc., and CMR Associates, rejecting the non-enterprise and independent-contractor defenses). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ORG-059` — general_partner_personal_overtime_liability (`PRIMARY`)
- **DON'T:** DO NOT list non-operating family members or passive affiliates as general partners in a sales or staffing partnership that engages workers without overtime pay.
- **WHEN:** When structuring a general partnership alongside operating businesses to handle sales or labor where workers claim unpaid FLSA or state overtime.
- **WHY:** General partnership status exposes every named partner—even family members who do not run the underlying production—to joint and several personal liability for unpaid FLSA and state minimum-wage/overtime judgments alongside the corporate entities.
- **PROOF:** Fegley v. Higgins, 760 F. Supp. 617 (E.D. Mich. 1991) (summary judgment on overtime liability entered jointly and severally against Ronald Higgins, Sr., corporate entities, and CMR Associates general partners Cynthia Higgins, Ronald Higgins, Jr., and Marcy Pakizer). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ORG-060` — venue_performer_ic_minimum_wage (`PRIMARY`)
- **DON'T:** NEVER classify recurring venue performers as independent contractors without paying at least the federal and local hourly minimum wage.
- **WHEN:** When operating nightclubs or hospitality venues through one or more LLCs where performers (such as exotic dancers) work without an hourly wage meeting FLSA and local minimum-wage rates.
- **WHY:** Paying zero hourly base wage under an independent-contractor label violates both FLSA and municipal wage statutes (such as the D.C. Minimum Wage Act Revision Act), enabling workers to obtain conditional certification of a collective action and court-facilitated notice to all similarly situated performers.
- **PROOF:** Eley v. Stadium Group, LLC, No. 14-cv-1594 (KBJ) (D.D.C. Sept. 22, 2015) (court granted conditional FLSA collective-action certification and notice for exotic dancers suing Stadium Group, LLC and RCX, LLC over independent-contractor misclassification and unpaid FLSA/DCMWA minimum wages). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ORG-063` — flsa_admin_exemption_owner_liability (`PRIMARY`)
- **DON'T:** NEVER treat an administrative employee as FLSA-exempt on a fixed salary with zero overtime pay without confirming the role satisfies the statutory administrative exemption.
- **WHEN:** When paying administrative or property-services staff a flat weekly salary without tracking or paying 1.5x overtime for hours worked above 40 per week.
- **WHY:** Mistakenly treating a non-exempt administrative worker as exempt violates the FLSA overtime mandate and results in bench-trial liability not only for the business entity, but also personally against company owners and officers—plus protracted appellate litigation over overtime-calculation methods.
- **PROOF:** Urnikis-Negro v. American Family Property Services, 616 F.3d 665 (7th Cir. 2010) (after bench trial, district court held both the company and owners/officers Todd and Nicole Lash violated the FLSA by misclassifying an administrative employee as exempt without overtime pay). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ORG-066` — dual_classification_surge_labor (`PRIMARY`)
- **DON'T:** NEVER classify surge or project-based workers as overtime-ineligible independent contractors while W-2 employees perform the exact same operational work.
- **WHEN:** During high-volume or tight-deadline projects where an employer supplements regular W-2 staff with additional workers performing identical manual, scanning, or production duties over 40 hours per week.
- **WHY:** Maintaining parallel W-2 employees and independent contractors on the same core tasks defeats contractor-differentiation arguments and leads courts to grant conditional FLSA collective-action certification and notice for all surge workers denied 1.5x overtime.
- **PROOF:** Vaughn v. Document Group Inc. (S.D. Tex. Apr. 20, 2017) (court granted conditional FLSA collective certification for Manual Laborers and Scanner Operators classified as independent contractors without 1.5x overtime while TDG classified other workers doing the same litigation-support work as employees). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ORG-067` — flsa_nonexempt_salary_overtime (`PRIMARY`)
- **DON'T:** DO NOT pay non-exempt employees a fixed salary for all hours worked or straight-time hourly rates past 40 hours per week without yielding 1.5x their regular rate for overtime.
- **WHEN:** When compensating FLSA non-exempt hourly or salaried employees who work more than 40 hours in a workweek.
- **WHY:** Under FLSA § 7 (29 U.S.C. § 207), neither straight-time hourly pay nor a fixed salary for all hours worked satisfies overtime obligations unless the salary actually yields 1.5x the regular rate for hours over 40, exposing the employer and individual defendants to 29 U.S.C. § 217 restitutionary injunctions for back pay plus interest and prospective injunctions.
- **PROOF:** McLaughlin v. Stineco, Inc., 697 F. Supp. 436 (M.D. Fla. 1988) (bench trial finding corporate and individual defendants violated 29 U.S.C. § 207 by paying straight time over 40 hours and salaries for all hours worked that failed to yield 1.5x the regular rate). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ORG-068` — flsa_wage_hour_recordkeeping (`PRIMARY`)
- **DON'T:** DO NOT omit formal creation and preservation of employee rosters, wage rates, hours worked, and employment condition records for any worker.
- **WHEN:** When onboarding, paying, or scheduling any FLSA-covered workers across hourly or salaried roles.
- **WHY:** Failing to make, keep, and preserve records of employed persons, wages, hours, and practices of employment is an independent statutory and regulatory violation under FLSA § 11(c) (29 U.S.C. § 211(c)) and 29 C.F.R. § 516, subjecting both the business and individual defendants to Department of Labor injunctive enforcement under 29 U.S.C. § 217.
- **PROOF:** McLaughlin v. Stineco, Inc., 697 F. Supp. 436 (M.D. Fla. 1988) (finding defendants violated 29 U.S.C. § 211(c) and 29 C.F.R. § 516 by failing to make, keep, and preserve records of persons employed, wages, hours, and conditions of employment). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ORG-069` — flsa_minor_hazardous_roofing_ban (`PRIMARY`)
- **DON'T:** NEVER assign or employ workers under age 18 in roofing work or other federally designated particularly hazardous occupations.
- **WHEN:** When hiring or assigning workers under 18 years of age to construction, roofing, or trade job sites.
- **WHY:** 29 C.F.R. § 570.67 classifies roofing as a particularly hazardous occupation barred to minors under 18; assigning an under-18 employee to such work violates FLSA § 12(c) (29 U.S.C. § 212(c)) regardless of wages paid, triggering Department of Labor injunctive liability under 29 U.S.C. § 217.
- **PROOF:** McLaughlin v. Stineco, Inc., 697 F. Supp. 436 (M.D. Fla. 1988) (holding defendants violated 29 U.S.C. § 212(c) and 29 C.F.R. § 570.67 by employing minors under age 18 in a particularly hazardous occupation involving roofing). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ORG-070` — flsa_minor_under16_hours_limit (`PRIMARY`)
- **DON'T:** DO NOT schedule or permit employed minors under age 16 to work during hours outside federal child-labor time windows.
- **WHEN:** When scheduling shifts or permitting work by any employee under 16 years of age.
- **WHY:** Under FLSA § 12(c) (29 U.S.C. § 212(c)) and 29 C.F.R. § 570.35, employing a minor under 16 during non-permitted hours constitutes a standalone federal child-labor violation enforceable by the Secretary of Labor through prospective injunctive relief under 29 U.S.C. § 217.
- **PROOF:** McLaughlin v. Stineco, Inc., 697 F. Supp. 436 (M.D. Fla. 1988) (holding defendants violated 29 U.S.C. § 212(c) and 29 C.F.R. § 570.35 by employing a minor under age 16 during hours not permitted by regulation). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ORG-071` — flsa_uniform_ic_collective_certification (`PRIMARY`)
- **DON'T:** DO NOT classify a large uniform remote workforce as independent contractors while requiring centralized portal logins for work routing without minimum-wage or overtime pay.
- **WHEN:** When operating a distributed workforce (e.g., thousands of home agents) performing uniform tasks through a company portal under independent-contractor agreements.
- **WHY:** Uniform contractor classification coupled with standardized portal-login call routing renders workers similarly situated under the FLSA, enabling a single plaintiff with evidence that others wish to opt in to secure conditional collective-action certification and court-facilitated notice across tens of thousands of workers.
- **PROOF:** Kerce v. West Telemarketing Corp., No. CV207-081 (S.D. Ga. May 21, 2008) (granting FLSA conditional collective-action certification and court-facilitated notice across a putative class of 30,000 home telemarketing agents classified as independent contractors who logged into West's website for call routing). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ORG-104` — plant_closure_warn_notice (`PRIMARY`)
- **DON'T:** NEVER order a permanent plant closure without issuing the mandatory 60-day advance WARN Act notice to affected employees and their unions.
- **WHEN:** When a covered employer permanently closes a manufacturing plant or facility subject to the WARN Act (29 U.S.C. §§ 2101-2109).
- **WHY:** Failing to provide 60 days' prior notice before ordering a permanent plant shutdown defeats employer summary judgment on appeal and triggers remand for statutory WARN Act damages owed to the displaced unionized workforce.
- **PROOF:** Graphic Communications International Union, Local 31-N v. Quebecor Printing (USA) Corp., No. 00-2032 (4th Cir. June 4, 2001) (reversing summary judgment for employer after permanent closure of Glen Burnie, Maryland plant without 60-day notice). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ORG-105` — bankruptcy_layoff_eligibility (`PRIMARY`)
- **DON'T:** DO NOT treat WARN Act severance and statutory damages claims in Chapter 11 restructuring as valid liabilities unless the claimant fits a WARN-protected class.
- **WHEN:** When evaluating individual or pro se employee proofs of claim for severance pay and damages under 29 U.S.C. §§ 2101-2109 during Chapter 11 bankruptcy.
- **WHY:** WARN Act remedies are strictly gated by statutory protected-class definitions; claimants who fall outside those protected classes fail to state a claim under Fed.R.Civ.P. 12(b) (made applicable by Fed.R.Bankr.P. 7012), resulting in complaint dismissal and expungement of the bankruptcy proof of claim.
- **PROOF:** Goodman v. Mr. Goodbuys of New York Corp. (In re Mr. Goodbuys of New York Corp.), 164 B.R. 24 (Bankr. E.D.N.Y. Feb. 18, 1994) (dismissing pro se WARN severance/damages complaint under Rule 12(b) and expunging Proof of Claim No. 833). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ORG-106` — executive_poaching_injunctions (`PRIMARY`)
- **DON'T:** NEVER onboard a competitor's departing Chief Technology Officer or Executive Vice President before clearing their active employment contract restrictions.
- **WHEN:** When recruiting C-suite or senior technical executives from a direct industry competitor into a rival product organization.
- **WHY:** Accepting a rival position in breach of a prior executive employment contract allows the former employer to obtain an immediate preliminary injunction, sidelining the newly hired executive and disrupting leadership and technical roadmaps.
- **PROOF:** Aspect Software, Inc. v. Barnett, 787 F.Supp.2d 118 (D. Mass. May 27, 2011) (granting preliminary injunction against former EVP and CTO Gary Barnett after he accepted a position with a rival corporation). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ORG-107` — injunction_evidentiary_defense (`PRIMARY`)
- **DON'T:** DO NOT leave a former employer's verified allegations or supporting affidavits uncontroverted when contesting a preliminary injunction over a senior hire.
- **WHEN:** When opposing a Federal Rule 52(a)(2) preliminary injunction motion in federal court over an executive's departure to a competitor.
- **WHY:** Unless the parties' competing versions of events are in sharp dispute such that injunctive relief hinges on credibility determinations, the court may accept well-pleaded complaint allegations and uncontroverted affidavits as true and enter the injunction.
- **PROOF:** Aspect Software, Inc. v. Barnett, 787 F.Supp.2d 118, 121 (D. Mass. May 27, 2011) (applying Fed.R.Civ.P. 52(a)(2) standard for accepting well-pleaded allegations and uncontroverted affidavits in granting preliminary injunction). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ORG-108` — employee_spinout_antitrust_risk (`PRIMARY`)
- **DON'T:** NEVER impose restrictive IP licensing agreements on departing technical employees' spinouts to block them from practicing industry manufacturing processes.
- **WHEN:** When former engineers or researchers form a competing startup in a specialized manufacturing market where the prior employer holds market power.
- **WHY:** Coercive licensing agreements used to restrain former employees' competing ventures can violate Sherman Act § 1 (unreasonable restraint of trade) and § 2 (attempted monopolization), triggering dismissal of employer counterclaims, declaratory relief, treble damages, and mandatory attorneys' fees.
- **PROOF:** CVD, Incorporated v. Raytheon Company, 769 F.2d 842 (1st Cir. July 30, 1985) (affirming special jury verdict awarding former Raytheon employees Robert Donadio, Joseph Connolly, and CVD, Inc. treble damages, attorneys' fees, declaratory relief, and dismissing Raytheon's counterclaims). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ORG-109` — noncompete_vs_tradesecret_decoupling (`PRIMARY`)
- **DON'T:** DO NOT assume winning a preliminary injunction on a post-employment non-compete establishes statutory trade-secret or fiduciary-duty liability.
- **WHEN:** When suing a departing employee and their new employer for both covenant-not-to-compete breach and statutory trade-secret or fiduciary-duty claims.
- **WHY:** Courts evaluate contractual non-compete enforcement separately from statutory trade-secret and fiduciary-duty claims; a trial court can grant a non-compete preliminary injunction while simultaneously denying relief under the Illinois Trade Secrets Act (765 ILCS 1065/1 et seq.) and fiduciary-duty counts.
- **PROOF:** Stenstrom Petroleum Services Group, Inc. v. Mesch, No. 2-07-0504 (Ill. App. Ct. 2d Dist. Sept. 7, 2007) (trial court granted preliminary injunction on covenant not to compete against former employee Robert Mesch and Precision Petroleum Installation, Inc. while denying relief on Trade Secrets Act and fiduciary duty counts). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ORG-110` — spinout_colleague_recruiting (`PRIMARY`)
- **DON'T:** NEVER allow former employees launching a competing startup to recruit an ex-colleague who signed a post-employment non-competition agreement.
- **WHEN:** When founders who themselves only signed NDAs leave an employer to form a rival company and seek to hire additional staff from the same employer.
- **WHY:** Even if the founders lack non-competes, inducing a colleague bound by a non-competition agreement to leave the prior employer exposes both the founders and the new entity to surviving intentional-interference-with-contractual-and-advantageous-relations claims.
- **PROOF:** Cambridge Internet Solutions, Inc. v. Avicon Group, Mass. Super. Ct. (1999) (C-Bridge sued founders Leary, Peters, and Brown—who signed NDAs—and their startup Avicon for intentional interference after inducing Casgar, who also signed a non-competition agreement, to leave C-Bridge). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ORG-111` — onboarding_strategy_artifact_hygiene (`PRIMARY`)
- **DON'T:** NEVER use a former employer's written business plan or off-site workshop documents as the template for a competing venture's business plan.
- **WHEN:** When departing employees bound by Proprietary Information, Invention and Non-Disclosure Agreements establish a competing business.
- **WHY:** Repurposing internal business plans and off-site workshop materials into a rival startup's founding documents breaches NDAs and grounds claims for trade-secret misappropriation, intentional interference with clients and investors, and state unfair-competition violations.
- **PROOF:** Cambridge Internet Solutions, Inc. v. Avicon Group, Mass. Super. Ct. (1999) (C-Bridge sued former employees Leary, Peters, Brown, and Avicon for breach of NDA, trade-secret misappropriation, client/investor interference, and G.L. c. 93A over alleged use of C-Bridge's written business plan and off-site workshop documents). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ORG-112` — poached_employee_counterclaims (`PRIMARY`)
- **DON'T:** DO NOT assume filing an enforcement suit against a poached ex-employee shields the former employer from counterclaims for interfering with their new career.
- **WHEN:** When an employer litigates against a departing employee who left to join a startup founded by former colleagues.
- **WHY:** Aggressive litigation or interference around a departing hire's transition can give rise to a viable employee counterclaim for intentional interference with advantageous relations that survives a Rule 12 motion to dismiss.
- **PROOF:** Cambridge Internet Solutions, Inc. v. Avicon Group, Mass. Super. Ct. (1999) (denying C-Bridge's motion to dismiss Count III of former employee Christopher W. Casgar's counterclaim alleging intentional interference with advantageous relations). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ORG-113` — rehire_noncompete_summary_judgment (`PRIMARY`)
- **DON'T:** DO NOT expect summary judgment enforcing a non-compete against a departing re-hire merely because their second employment term had a signed agreement.
- **WHEN:** When a previously employed worker returns for a second employment term governed by confidentiality warnings and a post-employment covenant not to compete.
- **WHY:** Even with an undisputed second-term employment agreement, summary judgment fails if material factual disputes remain over whether the non-compete is enforceable, whether taken data qualifies as a trade secret, and whether the employer suffered provable harm.
- **PROOF:** Proctor Group Insurance Agency, Inc. v. Jones, Mass. Super. Ct. (denying plaintiff's summary judgment motion against former two-term employee Michael K. Jones due to material fact issues on non-compete enforceability, trade-secret status, and provable harm). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ORG-114` — employee_interference_pleading_proof (`PRIMARY`)
- **DON'T:** NEVER seek summary judgment on intentional interference against a former employee without undisputed proof of improper purpose or improper means and provable harm.
- **WHEN:** When an employer pairs breach-of-contract claims with an intentional-interference count against a former employee over post-departure conduct.
- **WHY:** Intentional interference with contractual or advantageous relations requires proof of both improper purpose or improper means and provable harm; unresolved factual disputes on either element defeat summary judgment even when an employment contract existed.
- **PROOF:** Proctor Group Insurance Agency, Inc. v. Jones, Mass. Super. Ct. (denying summary judgment because material factual issues remained on provable harm and whether defendant's actions involved the necessary improper purpose and/or improper means). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ORG-115` — executive_trade_secret_litigation_exposure (`PRIMARY`)
- **DON'T:** NEVER assume a trade-secret suit against a former executive's rival venture keeps your own trade secrets shielded from the rival's senior employees.
- **WHEN:** When pursuing misappropriation litigation against a competitor or former executive's company alongside bankruptcy proceedings.
- **WHY:** To defend itself against a trade-secret misappropriation claim, a competing corporate defendant can obtain court-approved disclosure of the plaintiff's protected trade-secret information to its own high-level employees.
- **PROOF:** In re Jon S. Wilson (Cook Group, Inc. v. C.R. Bard, Inc.), 149 F.3d 249 (4th Cir. June 26, 1998) (affirming Bankruptcy Court order allowing disclosure of protected trade-secret information to two high-level C.R. Bard employees so Bard could defend against Cook's misappropriation suit). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

## Tier A — Empirical Failure Modes & Postmortems (120)

### `ORG-002` — co-founder conflict & governance (`PRIMARY`)
- **DON'T:** Do NOT treat co-founder harmony as surface concordance—never suppress product disagreements or capitulate on core pivots simply because you hold the CTO title or a minority equity split (e.g., 40/60).
- **WHEN:** During deep strategic or product disagreements between co-founders, especially when user growth flatlines and one founder pushes a major pivot.
- **WHY:** Substituting compliance for real alignment amounts to self-abandonment: strategic conflict goes unresolved while resentment and stress accumulate internally until the working relationship breaks down.
- **PROOF:** Former Posterous CTO in YC 'How Top 1% Founders Navigate Co-founder Conflict (Part 3)'—capitulated to his co-founder's Google Groups pivot due to holding 40% equity, resulting in unresolved conflict and eventual departure despite a $20M Twitter acquisition. ([source](https://www.youtube.com/watch?v=bvjyaz4ZiVI))

### `ORG-003` — cofounder_conflict_decision_making (`PRIMARY`)
- **DON'T:** Do not dismiss co-founder interpersonal dynamics and conflict resolution as irrelevant "emotional" distractions in order to focus solely on writing code.
- **WHEN:** Building an early-stage startup where co-founders must jointly make hundreds of high-stakes decisions per week (tens of thousands per year).
- **WHY:** Startup trajectories are the compounded output of co-founder decisions in a room; unresolved people problems and fighting unfairly corrupt those decisions at the source, becoming the primary bottleneck holding the company back.
- **PROOF:** Y Combinator Light Cone ("How Top 1% Founders Navigate Co-founder Conflict", Garry Tan, Jared Friedman, Harj Taggar, Diana Hu), reflecting on companies funded from a few people to hundreds of billions in value. ([source](https://www.youtube.com/watch?v=bvjyaz4ZiVI))

### `ORG-004` — cofounder_governance (`PRIMARY`)
- **DON'T:** Do not leave co-founder alignment on work effort, shared goals, and role ownership (engineering vs. product vs. customer contact) unspoken.
- **WHEN:** Co-founding and scaling a startup team as effort levels, long-term ambitions, and functional duties evolve.
- **WHY:** Avoiding blunt discussions over asymmetric effort, divergent end goals, or ambiguous division of engineering/product/sales ownership allows quiet resentment to compound until delayed confrontation fractures the founding team.
- **PROOF:** Michael Seibel (YC) talk "The Biggest Mistakes First-Time Founders Make": Seibel identifies three recurring drama triggers—performance ("is my co-founder working as hard as I am"), goals, and roles—and warns that avoiding transparent conversations causes resentment to silently build until the relationship degrades. ([source](https://www.youtube.com/watch?v=D56QeyyQMLI))

### `ORG-005` — cofounder_matching_vetting (`PRIMARY`)
- **DON'T:** Do not enter a "shotgun marriage" co-founder merger after a single pleasant weekend just because you need another programmer and share a broad target market.
- **WHEN:** A pivoted startup needing engineering capacity merges with a prospective founder working on a superficially adjacent idea (both targeting eBay) after brief social chemistry.
- **WHY:** Getting along socially for a weekend masks shallow conviction in the combined product and mismatched role fit, causing morale to erode within a year when growth or fundraising stalls.
- **PROOF:** Harj Taggar on Y Combinator Light Cone ("How Top 1% Founders Navigate Co-founder Conflict"), recounting his 2007 YC co-founder match with Patrick Collison after one weekend in London (acquihired within a year). ([source](https://www.youtube.com/watch?v=bvjyaz4ZiVI))

### `ORG-006` — cofounder_selection (`PRIMARY`)
- **DON'T:** Do not co-found or hire unemployed friends into an early venture funded by a small family seed round simply because everyone is out of work and covers business/software roles.
- **WHEN:** Raising small personal/family seed capital (e.g., $25k) while unemployed and assembling a team from jobless friends for sales and software development.
- **WHY:** Friends motivated primarily by temporary unemployment lose interest within months and quit the moment the $25k runway runs out, leaving the capital-accountable founder grinding alone for a year just to break even and repay family debt.
- **PROOF:** Ask HN thread "Founders whose startups have failed, where did life take you afterwards?" (id=8578514), comment by [xinterp] (Variant 1) on a local real estate startup with $25k family seed money. ([source](https://news.ycombinator.com/item?id=8578514))

### `ORG-007` — cofounder_selection (`PRIMARY`)
- **DON'T:** Do not partner with a co-founder with whom you have no pre-existing relationship context (such as prior friendship, co-working, or a shared school project).
- **WHEN:** Forming an initial startup founding team before encountering acute financial, product, or interpersonal stress.
- **WHY:** Without prior shared history under real tasks or social friction, you lack empirical evidence on how a co-founder behaves under crisis, elevating the odds of a catastrophic team split when startup stress hits.
- **PROOF:** Michael Seibel (YC) talk "The Biggest Mistakes First-Time Founders Make": Seibel warns against choosing co-founders "you didn't just find on the street yesterday," emphasizing that pre-existing context from friendship, work, or school projects reveals whether you can survive hard times together. ([source](https://www.youtube.com/watch?v=D56QeyyQMLI))

### `ORG-008` — compensation_and_labor_law (`PRIMARY`)
- **DON'T:** NEVER withhold or dock an employed worker's wages because a task took longer than its initial time estimate.
- **WHEN:** For salaried or employed staff (e.g., in EU member states such as Slovakia) working against non-binding estimates while management stays updated daily and approves ongoing development and post-completion refactoring.
- **WHY:** Employment contracts compensate time employed rather than guaranteed estimate accuracy. Under EU employment law, withholding pay for time actually worked is illegal regardless of schedule overruns, exposing the employer to small-claims recovery and making any subsequent retaliatory termination substantially costlier.
- **PROOF:** Workplace StackExchange legal/compensation case (312 upvotes) of a junior programmer in Slovakia whose boss approved daily progress and ~1 week of refactoring over a 1-week estimate (3 weeks total) before attempting to withhold pay. ([source](https://workplace.stackexchange.com/a/91406))

### `ORG-009` — compensation_negotiation (`PRIMARY`)
- **DON'T:** DO NOT lobby a manager on an underpaid coworker's behalf instead of informing the coworker directly about market salary benchmarks.
- **WHEN:** When you discover a competent or senior colleague is paid below competitor starting pay (e.g., posted junior ranges exceeding their salary) and they have not raised the discrepancy with management.
- **WHY:** Compensation operates on supply-and-demand leverage: managers seek to pay as little as possible up to replacement cost. Unless the underpaid employee personally expresses dissatisfaction and signals credible external market alternatives, the employer has zero economic incentive to proactively grant a raise.
- **PROOF:** Workplace StackExchange compensation thread (269 upvotes) analyzing a US senior coworker earning less than a competitor's advertised junior starting range. ([source](https://workplace.stackexchange.com/a/113392))

### `ORG-010` — engineering_management (`PRIMARY`)
- **DON'T:** NEVER assign a junior engineer a novel task that no senior engineer has attempted or can cover and assist on.
- **WHEN:** When delegating implementation work to junior hires (<1 year experience) in software engineering teams.
- **WHY:** Tasks with unknown technical paths require senior domain pattern-recognition and fallback assistance; assigning unmapped work to juniors removes senior safety nets, guaranteeing prolonged stalls and compounding implementation errors.
- **PROOF:** Hacker News engineering-management analysis of a struggling junior developer assigned unprecedented tasks without senior coverage or onboarding docs. ([source](https://news.ycombinator.com/item?id=30974544))

### `ORG-011` — engineering_management (`PRIMARY`)
- **DON'T:** NEVER allow junior developer mistakes to delay production releases by shipping without strict senior code review, close monitoring, and QA testing gates.
- **WHEN:** Whenever junior engineers push code toward production release pipelines.
- **WHY:** All engineers—and especially juniors—inevitably make mistakes. When two consecutive junior errors push a production release back by a month, the failure is systemic: missing code review, absent QA verification, and uncontained blast radius turn routine learning mistakes into multi-week delivery failures.
- **PROOF:** Hacker News thread detailing a junior engineer whose two back-to-back mistakes delayed a production feature release by a full month due to weak code review and QA gates. ([source](https://news.ycombinator.com/item?id=30974544))

### `ORG-012` — executive_customer_exposure (`PRIMARY`)
- **DON'T:** Do not isolate non-sales executives (such as the CFO) from customer sales calls, and do not place the entire executive team on the same call or allow observing execs to speak over it.
- **WHEN:** Running an enterprise startup where functional executives (finance, ops, product) make quarterly strategic decisions without direct customer contact.
- **WHY:** Keeping executives off sales calls creates severe blind spots in how leadership thinks customers perceive the product (as demonstrated by a CFO admitting he had no idea what customers thought of the company); conversely, crowding all execs onto one call or letting observers talk distorts the sales conversation.
- **PROOF:** Comment by [gumby] in HN thread 'Ask HN: Important nonobvious startup/business lessons you've learned?' recounting a CFO attending a customer sales call for the first time in his career. ([source](https://news.ycombinator.com/item?id=31312820))

### `ORG-013` — field_operations_management (`PRIMARY`)
- **DON'T:** DO NOT run real-time operational algorithms on remote vessels or field crews without protocols for prolonged outages and stale-data reconciliation.
- **WHEN:** Maritime or remote crew operations accessed onboard vessels in transit where inclement weather or network interference causes extended connectivity loss.
- **WHY:** Without outage-handling protocols and stale-data reconciliation, prolonged connectivity dropouts leave real-time operational algorithms running on outdated state, compromising crew and vessel coordination.
- **PROOF:** HN Launch critique of Greywing (YC W21) by smlss_sftwr flagging at-sea weather/network outages and stale-data algorithm risks. ([source](https://news.ycombinator.com/item?id=26621266))

### `ORG-014` — firing (`PRIMARY`)
- **DON'T:** DO NOT sacrifice interview time or work crunch hours to finish a complex project after management gives you a fixed termination date prior to feasible completion.
- **WHEN:** Management eliminates your position and sets an end date earlier than the project's realistic completion window.
- **WHY:** By cutting you off before completion, management has created the deadline shortfall and eliminated your future stake in the project; working unpaid or extra hours burns the finite time you need to interview elsewhere while yielding zero job security.
- **PROOF:** Workplace StackExchange #128884 (347 upvotes): software contractor rolled off at end of March while management still demanded full completion, testing, and documentation of a complex project. ([source](https://workplace.stackexchange.com/a/128884))

### `ORG-015` — firing (`PRIMARY`)
- **DON'T:** DO NOT negotiate a temporary extension contingent on completing a project with an employer that has already broken prior commitments.
- **WHEN:** An employer with a track record of unfulfilled promises (such as months of stalled full-time conversion) pressures you after issuing a termination date or offers to keep you until delivery.
- **WHY:** An actor who has already demonstrated bad faith faces no penalty for accepting your crunch output and having security escort you out 30 seconds after verifying the deliverable is complete.
- **PROOF:** Workplace StackExchange #128884 (347 upvotes): contractor promised full-time onboarding for 7 months before suddenly being rolled off ahead of project completion. ([source](https://workplace.stackexchange.com/a/128884))

### `ORG-016` — firing (`PRIMARY`)
- **DON'T:** DO NOT spend development time refactoring legacy code or removing technical debt without first pitching management and securing explicit approval.
- **WHEN:** Employed on a commercial engineering team working with legacy code where management is pushing forward on feature delivery.
- **WHY:** Because management evaluates progress against requested deliverables rather than unrequested code cleanliness, unauthorized refactoring registers externally as stalled output and triggers formal performance warnings and termination.
- **PROOF:** Workplace StackExchange #120966 (267 upvotes): software developer who spent substantial time refactoring and cleaning technical debt and received a verbal warning for under-performing before termination. ([source](https://workplace.stackexchange.com/a/120966))

### `ORG-017` — firing (`PRIMARY`)
- **DON'T:** DO NOT conceal an erratic or invalid verbal firing by an intoxicated manager when that manager is placed on leave and a new manager takes over.
- **WHEN:** An impaired superior verbally fires you without formal HR/access revocation and is immediately placed on medical leave under a replacement manager.
- **WHY:** Hiding the episode creates an undisclosed vulnerability ("skeleton in the closet") that damages your trustworthiness if discovered later, whereas immediately disclosing it provides the new manager actionable evidence of the outgoing manager's misconduct while protecting your standing.
- **PROOF:** Workplace StackExchange #83147 (264 upvotes): boss visibly intoxicated at work verbally fired an employee over eating KFC, left IT/badge access intact, and went on indefinite medical leave the next day. ([source](https://workplace.stackexchange.com/a/83147))

### `ORG-018` — firing (`PRIMARY`)
- **DON'T:** DO NOT arbitrarily terminate one partner of an engaged or married workplace couple expecting to retain the other partner.
- **WHEN:** Two employees with no written anti-fraternization policy become engaged (especially in non-supervisory peer roles) and leadership wants to dismiss one to prevent perceived favoritism.
- **WHY:** Arbitrarily firing one partner triggers retaliatory resignation by the remaining partner—costing the company both employees—destroys broader team morale, and creates illegal arbitrary-termination liability where transferring one partner to a separate reporting line preserves both.
- **PROOF:** Workplace StackExchange #41792 (146 upvotes): CEO ordered a technical manager to illegally fire a QA employee upon her engagement to a high-performing male developer despite having no anti-relationship policy. ([source](https://workplace.stackexchange.com/a/41792))

### `ORG-019` — founder_role_allocation (`PRIMARY`)
- **DON'T:** Do not slot an outlier founder/CEO archetype into a subordinate CTO or "extra programmer" role simply to fill an immediate coding gap.
- **WHEN:** Merging founders by assigning a prospective high-agency founder to act as technical second/CTO for an already-pivoted startup.
- **WHY:** Forcing an extreme-outlier CEO-caliber founder into a narrow technical-execution seat on someone else's pivot misallocates leadership leverage and undermines shared ownership.
- **PROOF:** Harj Taggar on Y Combinator Light Cone ("How Top 1% Founders Navigate Co-founder Conflict"), noting that Patrick Collison (later Stripe CEO) was not suited to a CTO role in their 2007 eBay-tools merger. ([source](https://www.youtube.com/watch?v=bvjyaz4ZiVI))

### `ORG-021` — hiring (`PRIMARY`)
- **DON'T:** DO NOT hire an overqualified applicant for an entry-level role solely on the assumption of getting "biggest bang for its buck" without probing their exact motive for applying.
- **WHEN:** Hiring for an entry-level technical role when interviewing candidates who qualify for senior roles or previously earned substantially higher pay.
- **WHY:** Overqualified applicants who apply out of short-term desperation or merely to get a "foot in the door" treat the junior role as a temporary bridge and quit as soon as an offer matching their market level arrives, destroying onboarding ROI; only candidates intentionally seeking reduced responsibility stay.
- **PROOF:** Workplace StackExchange #95785 (280 upvotes): entry-level programming interview pool including senior-level applicants and a company founder previously earning far more. ([source](https://workplace.stackexchange.com/a/95785))

### `ORG-022` — hiring (`PRIMARY`)
- **DON'T:** DO NOT withhold objective track-record warnings when a toxic former manager from another company interviews to become your current team's leader.
- **WHEN:** A former manager under whom your prior team suffered a mass exodus is being seriously considered by your current hiring director for a leadership vacancy on your team.
- **WHY:** Staying silent lets an incompetent manager repeat the same stakeholder overpromising and team attrition at your current organization, and revealing "I knew this was coming" only after the team collapses triggers severe blame from leadership.
- **PROOF:** Workplace StackExchange #103735 (254 upvotes): employee whose former manager "Mr Jones" failed to shield reports, broke promises, and caused an entire team to resign before interviewing to lead the employee's new team. ([source](https://workplace.stackexchange.com/a/103735))

### `ORG-023` — hiring (`PRIMARY`)
- **DON'T:** DO NOT conceal a communication-affecting disability such as profound deafness until a live phone screen or video interview begins.
- **WHEN:** Applying to software or corporate roles where initial recruiter outreach happens via email and HR staff lack experience with deaf communication practices.
- **WHY:** Springing VRS or captioning needs unannounced during a live call creates friction and acts as an unexpected "warning sign" for unprepared recruiters, blocks supportive firms from routing you to sign-language-capable recruiters or captioning tools, and delays filtering out illegally discriminatory employers.
- **PROOF:** Workplace StackExchange #71225 (173 upvotes): legally deaf software engineer advising a profoundly deaf CS graduate struggling with HR Video Relay Service (VRS) phone screens. ([source](https://workplace.stackexchange.com/a/71225))

### `ORG-024` — hiring_and_offers (`PRIMARY`)
- **DON'T:** NEVER unilaterally reduce a candidate's job-offer salary after extension or acceptance without an immediate, transparent company-wide justification.
- **WHEN:** Between offer acceptance and start date at a small or hiring company when no across-the-board pay cut or explicit financing shock is communicated as the reason.
- **WHY:** An unexplained post-offer pay cut destroys pre-employment trust during peak goodwill and signals bad-faith opportunism ('just because we can get away with it'). Informed candidates who have not yet resigned their prior jobs walk away and warn friends and associates to avoid the company.
- **PROOF:** Workplace StackExchange offer-cut report (113 upvotes) where a small company reduced an accepted offer by ~10% pre-start without explanation, causing the candidate to reject the offer and prompting advice to warn peers away. ([source](https://workplace.stackexchange.com/a/31328))

### `ORG-025` — hiring_and_offers (`PRIMARY`)
- **DON'T:** DO NOT resign from your current employer before final offer terms are settled, and DO NOT accept an offer after an unexplained post-offer salary reduction.
- **WHEN:** When a prospective employer calls after initial offer acceptance to lower the agreed salary without citing an across-the-board company pay reduction.
- **WHY:** An employer willing to extract unannounced compensation concessions before day one—while the candidate still retains maximum external leverage—demonstrates a willingness to breach agreements once the employee is locked in and dependent, creating high risk of steeper unilateral cuts (e.g., 50%) after resigning.
- **PROOF:** Workplace StackExchange case (113 upvotes) where holding off on giving notice allowed the candidate to walk away from an unexplained 10% pre-start pay cut rather than risk a 50% cut after joining. ([source](https://workplace.stackexchange.com/a/31328))

### `ORG-026` — ic_to_management_transition (`PRIMARY`)
- **DON'T:** Do not accept an engineering management or director role for title prestige unless your core strength and willingness is absorbing organizational friction to unblock people who build or sell.
- **WHEN:** An experienced individual contributor is offered or pursues a management, director, or leadership title in a technology organization.
- **WHY:** Businesses separate essential value creation (building and selling) from expendable cost centers; managers driven by title vanity rather than removing bullshit from builders' paths end up shuffling JIRA tickets as replaceable overhead and regretting the lost technical leverage.
- **PROOF:** Ask HN thread "Dealing with Career Mistakes" (id=31203186), comments by [blakewatters] and [NikolaNovak] on tech experts regretting management transitions. ([source](https://news.ycombinator.com/item?id=31203186))

### `ORG-028` — job_search_and_hiring_channels (`PRIMARY`)
- **DON'T:** DO NOT rely solely on submitting resumes to generic HR or office email inboxes during severe hiring downturns.
- **WHEN:** During tight labor markets or economic crises (e.g., 2000s EU crisis) when even small firms receive hundreds of applications per opening.
- **WHY:** High applicant volume turns generic HR resume queues into commodity filters where strong candidates disappear among hundreds of resumes. Bypassing HR to reach the hiring technical leader directly and offering solutions to real company problems shifts evaluation from paper screening to live problem-solving.
- **PROOF:** Hacker News account contrasting a 50%-interview / 75%-offer rate in normal markets against needing direct outreach to technical leaders to get hired during the 2000s EU crisis. ([source](https://news.ycombinator.com/item?id=20708026))

### `ORG-029` — management (`PRIMARY`)
- **DON'T:** DO NOT directly ask a workplace couple whether they plan to have a baby or become a stay-at-home parent when negotiating an organizational workaround.
- **WHEN:** Discussing role transfers or voluntary separation options with an engaged or married couple employed at the same firm.
- **WHY:** Directly probing reproductive or parental intentions exposes the employer to severe discrimination and employment-law liability even when one partner might otherwise have volunteered to leave.
- **PROOF:** Workplace StackExchange #41792 (146 upvotes): explicit warning against asking an engaged QA/developer couple about family or stay-at-home parenting plans while exploring internal transfers. ([source](https://workplace.stackexchange.com/a/41792))

### `ORG-030` — marketplace-supply-acquisition (`PRIMARY`)
- **DON'T:** DO NOT require multi-day unpaid take-home assignments—or conceal assessment structure, task ownership, and scoring rubrics on your site—when acquiring working career-switchers.
- **WHEN:** When recruiting supply-side candidates on an "internships instead of interviews" marketplace aimed at non-traditional applicants who currently hold full-time bill-paying jobs.
- **WHY:** Working career-switchers cannot sacrifice bill-paying hours for unbounded unpaid projects; combining multi-day unpaid homework with opaque assessment rules and unknown rubrics raises perceived waste risk, filtering out the exact underserved talent pool the positioning promises to reach.
- **PROOF:** In Hatchways' Launch HN (#20578850), [d0paware] pointed out that the landing page omitted assessment details, employer-vs-platform ownership, and scoring rubrics, and warned that days of unpaid homework exclude working career-switchers who must pay bills via existing jobs. ([source](https://news.ycombinator.com/item?id=20578850))

### `ORG-031` — offer-and-pricing-design (`PRIMARY`)
- **DON'T:** DO NOT package career-transition recruiting offers as multi-year steep pay-cuts (e.g., 60% below market for 2 years) framed as "work/training."
- **WHEN:** When pitching career-pivoting opportunities to employed quantitative or technical workers who already earn a living wage and have alternative internal mobility paths.
- **WHY:** Employed candidates evaluate the pay cut against their current living expenses and opportunity cost, perceiving steep multi-year discounts as exploitative; rather than converting into captive trainees, they reject the offer or weaponize it as bargaining leverage with their current employer.
- **PROOF:** In HN #20578850, [smoll] (a stats graduate working in IT helpdesk/sysadmin) rejected a 2-year, ~60%-pay-cut work/training gig as "totally exploitative" and instead used the offer as leverage to secure a lateral transfer into his existing employer's QA department. ([source](https://news.ycombinator.com/item?id=20578850))

### `ORG-032` — onboarding_and_performance_management (`PRIMARY`)
- **DON'T:** NEVER expect a junior engineer to reach autonomous productivity within their first 8 months or place them on a PIP for slow ramp-up when onboarding and documentation are missing.
- **WHEN:** During the first ~12 months of a junior software engineer's tenure on teams lacking a formal onboarding process or project documentation.
- **WHY:** Junior engineers typically require about one year to become independently productive. Without onboarding or documentation, juniors stall on basic task initiation and require constant senior input—turning normal organizational ramp-up costs into an artificial failure loop driven by management incompetence rather than hire quality.
- **PROOF:** Hacker News engineering-management postmortem on an 8-month junior struggling without onboarding or documentation while facing potential PIP pressure. ([source](https://news.ycombinator.com/item?id=30974544))

### `ORG-034` — organizational_design (`PRIMARY`)
- **DON'T:** DO NOT rely on voluntary individual documentation or store docs separately from the codebase in a team lacking peer review and merge-gated documentation rules.
- **WHEN:** Operating on small engineering teams with lax policy, no mandatory branch-merge documentation checks, and no peer review.
- **WHY:** Without merge-gated enforcement and peer review, both junior and senior developers skip doc updates under delivery pressure and separate documentation drifts or gets lost, leaving single-point-of-failure knowledge unrecoverable if the lead is incapacitated.
- **PROOF:** Workplace StackExchange #9133 (222 upvotes): analysis of sole technical leads ("bus factor of 1") preparing small teams for sudden incapacitation. ([source](https://workplace.stackexchange.com/a/9133))

### `ORG-037` — resignation (`PRIMARY`)
- **DON'T:** DO NOT inform your current employer that you are interviewing elsewhere before you hold a signed, written job offer with confirmed start date and salary.
- **WHEN:** Job hunting while employed at a consultancy or project-based firm assigning multi-month client engagements.
- **WHY:** Disclosing interviews prior to a signed offer destroys your internal standing and invites sidelining or retaliation if the prospective offer falls through, with zero reciprocal obligation from the employer.
- **PROOF:** Workplace StackExchange #79459 (784 upvotes): consultancy HR reprimanded a resigning consultant for not disclosing external interviews before being assigned to a new 3-4 month client engagement. ([source](https://workplace.stackexchange.com/a/79459))

### `ORG-038` — resignation (`PRIMARY`)
- **DON'T:** DO NOT extend your resignation notice period out of guilt to cover an employer's single-point-of-failure staffing gap at the risk of your new job.
- **WHEN:** Resigning from a role where management has allowed a bus factor of 1 and guilt-trips you because no replacement is ready before your final date.
- **WHY:** The coverage gap stems from management's failure to maintain redundancy; delaying your exit endangers your signed start date at the new employer while the current employer would never reciprocate with extra pay during a layoff.
- **PROOF:** Workplace StackExchange #79459 (784 upvotes): consultant pressured to stay past notice period because no replacement existed on a client contract with a bus factor of 1. ([source](https://workplace.stackexchange.com/a/79459))

### `ORG-039` — resignation (`PRIMARY`)
- **DON'T:** DO NOT handle a forged resignation letter informally after returning from verbally approved emergency leave; retain an employment lawyer immediately.
- **WHEN:** You return from open-ended, verbally approved family/medical leave and the employer refuses to investigate or reinstate you over a forged resignation letter.
- **WHY:** Once an employer relies on a forged resignation, its default defense is accusing you of regretting your resignation and lying about it; without immediate legal intervention, proving non-resignation becomes the hardest hurdle and forfeits severance and wrongful-dismissal damages.
- **PROOF:** Workplace StackExchange #91647 (300 upvotes): employee took verbally approved leave with CEO for a dying mother, returned after the funeral, and discovered someone forged a resignation letter. ([source](https://workplace.stackexchange.com/a/91647))

### `ORG-040` — resignation (`PRIMARY`)
- **DON'T:** DO NOT disclose your new employer's name (or even industry contrast), sign post-resignation paperwork, or update LinkedIn during probation when leaving a hostile employer.
- **WHEN:** Departing a critical role where management turned hostile after you rejected counter-offers and tries to pressure you with noncompete threats.
- **WHY:** Sharing any clue—even "not the same industry"—gives a hostile ex-employer leverage to harass you or pressure your next workplace before your probation clears; withholding all target details, signing nothing further, blocking ex-colleagues on social media, and delaying LinkedIn updates for 3 months or probation removes their pre-tenure leverage.
- **PROOF:** Workplace StackExchange #174700 (201 upvotes): Canadian senior engineer harassed by hostile managers demanding the new employer's name and threatening unenforceable broad noncompetes after counter-offers were declined. ([source](https://workplace.stackexchange.com/a/174700))

### `ORG-041` — retention_and_compensation (`PRIMARY`)
- **DON'T:** NEVER deny a proactive raise or promotion request expecting the employee to stay simply because they accept the refusal quietly in the meeting.
- **WHEN:** When an employee proactively initiates a raise or promotion request outside passive review cycles, driven by fast career ambition, new personal financial obligations (house payments, children), unrewarded extra effort, or accumulated burnout from perceived exploitation.
- **WHY:** Content employees do not proactively ask for raises or promotions; an active request signals an unmet structural need or breaking point. Refusing tells growth seekers they are capped, financially pressured staff you cannot support them, high performers their extra effort is unappreciated (breeding animosity), and overworked staff that their exploitation is deliberate—triggering an immediate external job search where the ~2-month lag before quitting is merely hiring-cycle latency.
- **PROOF:** Workplace StackExchange compensation postmortem (334 upvotes) documenting a recurring ~2-month post-denial exit pattern across four requester archetypes, corroborated by the top answerer's own departure. ([source](https://workplace.stackexchange.com/a/160066))

### `ORG-043` — technical_hiring (`PRIMARY`)
- **DON'T:** NEVER use low-effort, generic algorithmic puzzles to screen experienced engineers as interchangeable hires.
- **WHEN:** When interviewing experienced software engineers who have production track records and alternative employment options.
- **WHY:** Cheap puzzle screens signal that the organization treats engineers as interchangeable ('one person is as good as another') and refuses to invest effort in hiring. Seasoned candidates infer a toxic, politicized, poorly time-managed culture ('bro coders') from the first puzzle question and immediately self-select out.
- **PROOF:** Hacker News developer hiring critique ('Hiring Is Broken') where senior engineers report immediately rejecting companies upon encountering low-effort puzzle screens. ([source](https://news.ycombinator.com/item?id=20708026))

### `ORG-044` — technical_hiring (`PRIMARY`)
- **DON'T:** NEVER evaluate candidates using solo whiteboard algorithm interviews when the actual job requires collaborative full-project development.
- **WHEN:** When designing technical interview loops for engineering roles centered on multi-part project execution and interpersonal team interaction rather than isolated algorithm coding.
- **WHY:** Interview predictive validity depends on fidelity to day-to-day work; testing candidates in an unrelated medium (whiteboard trivia) selects for isolated test-taking performance instead of full-project execution and team collaboration.
- **PROOF:** Hacker News thread ('Hiring Is Broken') summarizing lessons from technical interviewing practice on aligning interview exercises with actual job duties. ([source](https://news.ycombinator.com/item?id=20708026))

### `ORG-045` — technical_hiring_and_stack_choice (`PRIMARY`)
- **DON'T:** DO NOT build core company CLI and backend infrastructure in niche languages like Clojure or ClojureScript if you expect broad developer hiring or external contributions.
- **WHEN:** Early-stage infrastructure startups building developer or operations tools where recruiting engineers or enabling external contributors to modify the codebase matters.
- **WHY:** The pool of available Lisp/Clojure/ClojureScript developers is narrow compared to mainstream stacks, limiting hiring velocity and preventing regular engineers from contributing to or modifying the tooling.
- **PROOF:** HN Launch feedback on Runops (YC W21) by 0xbadcafebee questioning Lisp/Clojure developer supply and contribution viability. ([source](https://news.ycombinator.com/item?id=26385434))

### `ORG-047` — two_sided_recruiting_morale_asymmetry (`PRIMARY`)
- **DON'T:** Do not pair high-touch personal candidate relationship building with an impersonal, transactional enterprise contingency recruiting funnel.
- **WHEN:** Running a curated recruiting business (Starfighter) where founders build close personal relationships with early candidates while submitting them into standard big-tech hiring pipelines.
- **WHY:** Clients feel no personal connection to submitted candidates and reject them routinely, creating a severe emotional impedance mismatch in which founders experience every standard client rejection as a demoralizing personal failure.
- **PROOF:** Postmortem by [tptacek] on Starfighter in HN thread 'Ask HN: Was any Starfighter postmortem ever published?'. ([source](https://news.ycombinator.com/item?id=37985450))

### `ORG-061` — post_reclassification_standby_payroll_gap (`PRIMARY`)
- **DON'T:** NEVER reclassify a 24/7 on-call technical role from FLSA-exempt to non-exempt without immediately enabling standby and overtime pay tracking in payroll.
- **WHEN:** When converting an on-site IT or operations lead subject to round-the-clock on-call duties from exempt salary classification to non-exempt status.
- **WHY:** Leaving standby and overtime compensation unpaid even for a short transition window (such as four weeks) after formally marking the role non-exempt compounds historical misclassification claims with post-reclassification FLSA, state-wage, and breach-of-contract claims.
- **PROOF:** Kuncl v. International Business Machines Corp., 660 F. Supp. 2d 1246 (N.D. Okla. 2009) (on-site IT Lead on-call 24/7 sued IBM for unpaid FLSA and Oklahoma standby and overtime pay both during his 2003–2008 exempt tenure and during a four-week July 2008 non-exempt window). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ORG-062` — subcontractor_tier_wage_exposure (`PRIMARY`)
- **DON'T:** DO NOT assume hiring a specialty subcontractor as an independent contractor who further subcontracts labor shields the general contractor from FLSA and state wage-and-hour suits.
- **WHEN:** When a general contractor delegates construction or trade work (such as residential framing) to an LLC independent contractor that in turn engages sub-subcontractors and hourly crews.
- **WHY:** If a lower-tier subcontractor fails to pay agreed hourly wages, minimum wage, overtime, or final termination wages, the crew can sue every entity up the contracting chain—including the top-level general contractor—under the FLSA and state wage-and-hour laws.
- **PROOF:** De Paz-Escobar v. Muskevitsch, 561 F. Supp. 2d 1209 (D. Or. 2008) (framing crew sued general contractor Northridge Remodeling Co., first-tier subcontractor AB & KH Construction LLC, and sub-subcontractors Rosebud/Muskevitsch under FLSA and Oregon wage laws for unpaid wages, overtime, and termination pay). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ORG-064` — rolling_short_term_ic_agreements (`PRIMARY`)
- **DON'T:** DO NOT retain a worker continuously for multiple years in an ongoing engineering or management role using a series of back-to-back short-term independent-contractor agreements.
- **WHEN:** When renewing sequential short-term independent-contractor contracts for core operational roles (such as Facilities Engineer/Project Manager) continuously across years.
- **WHY:** Continuous multi-year service under rolling short-term contracts undermines temporary-vendor independence and triggers multi-statute misclassification lawsuits seeking 1.5x FLSA/state overtime plus retroactive inclusion in ERISA employee benefit plans.
- **PROOF:** Bolduc v. National Semiconductor Corp., 35 F. Supp. 2d 106 (D. Me. 1998) (worker engaged continuously from March 1991 to June 1996 under rolling short-term independent-contractor agreements as Facilities Engineer/Project Manager sued under FLSA, Maine overtime law 26 M.R.S.A. § 664, and ERISA). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ORG-065` — erisa_plan_request_penalty_trap (`PRIMARY`)
- **DON'T:** NEVER ignore or refuse a written request for employee benefit plan documents solely because the requester was classified as an independent contractor.
- **WHEN:** When a current or former contractor claiming employee status submits a written demand for copies of the company's ERISA employee benefit plan documents.
- **WHY:** If the worker establishes participant or employee eligibility, failing to furnish requested benefit plan copies exposes the employer to standalone statutory penalties under ERISA § 1132(c) on top of underlying unpaid-benefit claims.
- **PROOF:** Bolduc v. National Semiconductor Corp., 35 F. Supp. 2d 106 (D. Me. 1998) (Count III sought statutory penalties under ERISA 29 U.S.C. § 1132(c) after National Semiconductor failed to provide benefit-plan copies upon written request from a five-year contractor claiming employee status). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ORG-072` — llm_resume_screening (`PRIMARY`)
- **DON'T:** NEVER deploy debiased LLMs as autonomous resume scorers assuming bias only penalizes historically underrepresented groups
- **WHEN:** When using state-of-the-art LLMs to score or rank candidate resumes across industries without counterfactual gender auditing
- **WHY:** Overdebiasing induces statistically significant reverse gender hiring bias; in JobFair benchmarks, 7 out of 10 SOTA LLMs exhibited significant bias against male applicants in at least one industry.
- **PROOF:** JobFair: A Framework for Benchmarking Gender Hiring Bias in Large Language Models (7 of 10 SOTA LLMs biased against males) ([source](http://arxiv.org/abs/2406.15484v2))

### `ORG-073` — llm_resume_screening (`PRIMARY`)
- **DON'T:** DO NOT extrapolate an LLM resume scorer's fairness audit from one sector to healthcare or other vertical-skewed roles
- **WHEN:** When rolling out an automated LLM resume scoring pipeline across multiple industry verticals using a single aggregate bias pass
- **WHY:** Hiring bias varies sharply by domain; industry-effect regression in JobFair found the healthcare industry exhibits the strongest LLM scoring bias against male candidates.
- **PROOF:** JobFair: A Framework for Benchmarking Gender Hiring Bias in Large Language Models (industry-effect regression) ([source](http://arxiv.org/abs/2406.15484v2))

### `ORG-074` — llm_resume_screening (`PRIMARY`)
- **DON'T:** NEVER assume stronger candidate qualifications or different resume quality distributions will eliminate LLM gender scoring bias
- **WHEN:** When auditing or prompting LLM resume evaluators under the assumption that observed demographic skew is purely statistical bias
- **WHY:** In 8 out of 10 SOTA LLMs tested, gender hiring bias is taste-based rather than statistical, remaining invariant to non-demographic resume content and persisting across datasets of varying quality.
- **PROOF:** JobFair: A Framework for Benchmarking Gender Hiring Bias in Large Language Models (taste-based vs statistical bias) ([source](http://arxiv.org/abs/2406.15484v2))

### `ORG-075` — hiring_fairness_metrics (`PRIMARY`)
- **DON'T:** DO NOT certify an automated resume ranking system as unbiased using only mean score parity across demographic groups
- **WHEN:** When evaluating counterfactual demographic fairness in LLM or algorithmic resume scoring pipelines that feed ranked candidate shortlists
- **WHY:** Mean outcome parity (Level bias) misses Spread bias (variance differences across groups) and rank-threshold distortions captured only by Rank After Scoring (RAS), Rank-based Impact Ratio, Permutation Tests, and Fixed Effects models.
- **PROOF:** JobFair: A Framework for Benchmarking Gender Hiring Bias in Large Language Models (Level vs Spread bias, RAS) ([source](http://arxiv.org/abs/2406.15484v2))

### `ORG-076` — ai_interviewing (`PRIMARY`)
- **DON'T:** NEVER treat higher question volume or longer total transcript length from an AI chat interviewer as proof of fuller candidate elicitation
- **WHEN:** When substituting synchronous text-chat AI interviewers for human interviewers and evaluating performance via total word count or question count
- **WHY:** In a randomized comparison (N = 41), AI interviewers asked over 2x as many questions and elicited roughly 65% more total text in similar duration, yet only AI-condition respondents skipped questions and raw per-question responses were shorter than with human interviewers.
- **PROOF:** Can AI interview? Comparing AI-led to Human-led Chat Interviews (N = 41 randomized experiment) ([source](http://arxiv.org/abs/2610.23149v1))

### `ORG-077` — ai_interviewing (`PRIMARY`)
- **DON'T:** DO NOT declare AI-led interviews equivalent to human interviews in response specificity based on a null result from a small pilot
- **WHEN:** When running small-sample validation trials (around N = 41) comparing AI chatbot interviewers against human interviewers on answer specificity
- **WHY:** Small-N trials lack statistical power to rule out meaningful quality loss; the N = 41 randomized comparison found no statistically significant difference in specificity while explicitly noting the design could not exclude a degradation of up to 0.75 points.
- **PROOF:** Can AI interview? Comparing AI-led to Human-led Chat Interviews (specificity power bound) ([source](http://arxiv.org/abs/2610.23149v1))

### `ORG-078` — interview_data_privacy (`PRIMARY`)
- **DON'T:** NEVER route regulated candidate or respondent chat interviews through external third-party LLM APIs by assuming only frontier cloud models work
- **WHEN:** When deploying automated text-chat interviewing systems under GDPR or strict enterprise data-security and reproducibility requirements
- **WHY:** External hosted APIs create avoidable GDPR compliance, data-security, and reproducibility exposure when a locally hosted 7B open-weight model already matches non-expert human chat interviewers on duration and topical relevance.
- **PROOF:** Can AI interview? Comparing AI-led to Human-led Chat Interviews (7B locally hosted model GDPR/security finding) ([source](http://arxiv.org/abs/2610.23149v1))

### `ORG-079` — engineering_retention (`PRIMARY`)
- **DON'T:** NEVER use self-reported or perceived professional efficacy drops as a diagnostic proxy for task-instability burnout in software teams
- **WHEN:** When monitoring engineering teams experiencing frequent requirement shifts, priority thrash, or unstable task scopes for early burnout signs
- **WHY:** Across 411 software engineers, task instability was the most perceived instability and significantly correlated with exhaustion and cynicism, yet showed zero correlation with perceived efficacy, causing efficacy-based monitoring to miss active burnout.
- **PROOF:** Understanding the relationships between the perceptions of burnout and instability in Software Engineering (N = 411 CFA survey) ([source](http://arxiv.org/abs/2502.10249v1))

### `ORG-080` — engineering_retention (`PRIMARY`)
- **DON'T:** DO NOT treat continuous team reorganizations, tech-stack churn, and shifting task definitions as burnout-neutral operating costs
- **WHEN:** When engineering management runs frequent squad restructurings, tooling migrations, or mid-sprint scope changes on software delivery teams
- **WHY:** Confirmatory factor analysis on 411 developers establishes a significant positive link between team, technological, and task instability and burnout dimensions (exhaustion and cynicism), with exhaustion emerging as the most prevalent symptom driving productivity and turnover risk.
- **PROOF:** Understanding the relationships between the perceptions of burnout and instability in Software Engineering (CFA on 411 developers) ([source](http://arxiv.org/abs/2502.10249v1))

### `ORG-081` — hiring_audit_governance (`PRIMARY`)
- **DON'T:** NEVER rely solely on aggregate institutional output assessments to evaluate hiring quality or deter organizational favoritism
- **WHEN:** When auditing universities, R&D labs, or large multi-unit organizations in environments susceptible to local hiring cronyism or favoritism
- **WHY:** Aggregate output metrics conflate legacy research stock with hiring quality; Italian university data (2008-2012) shows explicit recruitment and turnover effectiveness metrics are needed alongside overall assessments to expose and deter favoritism.
- **PROOF:** A methodology to measure the effectiveness of academic recruitment and turnover (Italian universities 2008-2012) ([source](http://arxiv.org/abs/1810.12669v1))

### `ORG-082` — organizational_culture_retention (`PRIMARY`)
- **DON'T:** DO NOT attempt to curb developer burnout solely with workload tweaks while maintaining a culture that penalizes sharing bad news
- **WHEN:** When managing large multi-team software delivery organizations (such as n = 3281 enterprise engineering cohorts) facing burnout-driven attrition
- **WHY:** Structural equation modeling at Globant (n = 3281) shows reduced burnout operates via work satisfaction driven by inclusiveness, belonging, learning climate, and a generative culture where bad news can be shared without fear; suppressing bad news erodes satisfaction and sustains burnout.
- **PROOF:** A Model for Understanding and Reducing Developer Burnout (Globant n = 3281 SEM study) ([source](http://arxiv.org/abs/2301.09103v2))

### `ORG-083` — unfamiliar_task_recalibration (`PRIMARY`)
- **DON'T:** DO NOT anchor project schedules on a first-pass formulaic estimate for unfamiliar work or let excess slack linger when early trials disprove it
- **WHEN:** Scheduling tasks where neither the manager nor assigned staff have prior execution experience
- **WHY:** Time-estimation errors follow a lognormal distribution with a heavy right tail, so initial formulaic point guesses are systematically wrong until 3–4 empirical revisions; unadjusted conservative slack also corrupts downstream task completion while delayed adjustments hide overruns from stakeholders
- **PROOF:** Practitioner analysis on unfamiliar-task estimation noting lognormal time-error distributions and that estimates only stabilize by the 3rd or 4th revision after trial data ([source](https://pm.stackexchange.com/questions/25/how-to-estimate-amount-of-work-man-hours-for-an-unfamiliar-task))

### `ORG-086` — fixed_date_release_forecasting (`PRIMARY`)
- **DON'T:** NEVER lock both fixed delivery date and fixed feature scope simultaneously in Scrum release planning, nor omit a cone-of-uncertainty fudge factor on initial velocity
- **WHEN:** Forecasting client go-live dates from an epic-level Product Backlog for a newly formed team or uncertain domain
- **WHY:** Iterative fixed-length cycles have variable capacity under high initial uncertainty, so fixing both date and scope violates basic capacity math; omitting a ~0.6 uncertainty multiplier or changing the 2–4 week sprint cadence mid-flight without recalculating capacity invalidates all release dates
- **PROOF:** Scrum release-planning formula `i = e / (velocity * fudge_factor)` requiring ~0.6 fudge factor for new teams and dynamic scope control to hit fixed dates ([source](https://pm.stackexchange.com/questions/16372/how-do-you-schedule-delivery-dates-in-scrum))

### `ORG-088` — team_vs_individual_metrics (`PRIMARY`)
- **DON'T:** DO NOT use Story Points to schedule or track individual developer task assignments, nor use raw hours for multi-sprint Product Backlog forecasting
- **WHEN:** Operating two-level planning across Product Backlog Refinement and Sprint task decomposition with engineers of differing speeds
- **WHY:** Story Points measure relative team-level output and break down at the individual level where 1 SP can take 1 hour for one engineer and 2 hours for another; conversely, absolute-hour backlogs force constant manual re-estimation whenever team-wide tooling like CI changes throughput
- **PROOF:** Practitioner breakdown showing one developer implements 1 SP in 1 hour while another takes 2 hours, whereas CI productivity gains shift total SP velocity without re-estimating backlog hours ([source](https://pm.stackexchange.com/questions/15516/why-use-both-story-points-and-hours))

### `ORG-089` — hidden_capacity_drag (`PRIMARY`)
- **DON'T:** NEVER rely on feature-only velocity tracking to forecast milestone dates when bugs or technical chores block prerequisite feature work
- **WHEN:** Predicting milestone delivery dates on projects with unpointed prerequisite chores, infrastructure work, or ongoing bug triage
- **WHY:** Assuming non-feature work is an evenly amortized constant drag hides actual capacity consumed by blocking chores and bugs, causing milestone projections on management dashboards to systematically miss when prerequisite chores must finish before features start
- **PROOF:** Critique of Pivotal Tracker's default feature-only velocity model hiding the capacity drag of blocking chores and emergent bug fixes ([source](https://pm.stackexchange.com/questions/8809/why-does-pivotal-tracker-discourage-estimating-points-for-bugs-and-chores))

### `ORG-090` — underresourced_project_turnaround (`PRIMARY`)
- **DON'T:** DO NOT assign an inexperienced part-time lead capped at 1–2 hours per week to rescue an already failing, cross-boundary project
- **WHEN:** Staffing leadership for an out-of-tolerance project bridging domain-siloed internal staff and external contractors
- **WHY:** An already-ailing project cannot be brought back within tolerance via minimal weekly status emails; without dedicated PM bandwidth, process fluency, and formal senior management backing, communication gaps between internal staff and contractors widen into guaranteed project failure
- **PROOF:** Case of a beginning scientist with zero PM training given 1–2 hours/week max to manage 5 internal scientists and 1–2 external software contractors on an off-track project ([source](https://pm.stackexchange.com/questions/6549/how-can-a-new-pm-manage-a-failing-project-in-a-few-hours-per-week))

### `ORG-092` — cross_functional_sprint_gating (`PRIMARY`)
- **DON'T:** DO NOT track UX design work as separate point-estimated user stories inside the same sprint backlog as their dependent engineering stories
- **WHEN:** Running short Scrum sprints with external stakeholder design approvals where development depends on completed UI/UX specs
- **WHY:** Design yields zero standalone shippable value while development cannot start without signed-off designs, so splitting them into concurrent sprint stories creates blocking intra-sprint dependencies and distorts velocity; design sign-off must be enforced upstream as a Definition of Ready gate
- **PROOF:** Team retrospective after shortening sprints from 4 weeks: separate design stories created cross-story dependencies, skewed velocity, and stalled dev stories awaiting stakeholder sign-off ([source](https://pm.stackexchange.com/questions/3017/where-should-design-be-incorporated-in-an-agile-process))

### `ORG-093` — uncertainty_timeboxing (`PRIMARY`)
- **DON'T:** NEVER assign Story Points to exploratory research Spikes instead of strict hour-based time-boxes with explicit acceptance outputs
- **WHEN:** Scheduling technical investigations or architecture spikes to resolve implementation unknowns before committing to feature delivery
- **WHY:** Story points measure relative business-value throughput for known implementation classes, whereas Spikes have unknown effort and ship zero working software; pointing Spikes corrupts velocity calibration instead of capping exploration risk via a fixed time-box
- **PROOF:** Agile Spike sizing rule contrasting unestimable research work (zero shippable software) against relative business-value Story Points ([source](https://pm.stackexchange.com/questions/8611/in-scrum-how-to-estimate-research-stories))

### `ORG-095` — fixed_price_scoping_risk (`PRIMARY`)
- **DON'T:** NEVER commit to a single-point fixed-price bid on vague feature requests without BDD done criteria, probability ranges, and historical calibration
- **WHEN:** Negotiating fixed-cost software contracts at project inception before detailed specifications exist
- **WHY:** Project knowledge is at its absolute minimum at contract signing, so pricing vague requests with single-point guesses exposes the vendor to catastrophic unpriced scope variance unless anchored in explicit BDD done conditions, probability-weighted ranges, and past actuals
- **PROOF:** Fixed-cost proposal risk analysis noting the point of lowest project knowledge occurs at inception and requires PERT/Monte Carlo probability ranges plus historical actuals ([source](https://pm.stackexchange.com/questions/5376/is-estimating-a-project-without-basic-requirements-or-user-stories-a-good-idea-f))

### `ORG-096` — historical_forecasting_hygiene (`PRIMARY`)
- **DON'T:** DO NOT run Evidence-Based Scheduling or Monte Carlo forecasting across mismatched task granularities or dump unplanned bug-fixing into zero-estimate catch-all tasks
- **WHEN:** Using historical actual-vs-estimate ratios and Monte Carlo simulation to project multi-month, multi-developer schedules
- **WHY:** Monte Carlo calibration breaks unless historical records and future estimates share uniform ~8-hour task granularity, and dumping production bug-fixing into zero-estimate catch-all tasks corrupts individual estimator distributions while forcing heavy upfront WBS design that breaks under shifting agile priorities
- **PROOF:** Real-world FogBugz EBS adoption report showing ~8-hour WBS uniformity is required for Monte Carlo validity and 0-estimate testing tasks mask estimator accuracy ([source](https://pm.stackexchange.com/questions/4058/fogbugz-evidence-based-scheduling))

### `ORG-097` — carryover_velocity_distortion (`PRIMARY`)
- **DON'T:** NEVER burn down the full original Story Point estimate in a later sprint or carry historical progress balances on rolled-over incomplete stories
- **WHEN:** Planning a new Sprint containing partially completed user stories rolled over from an expired iteration
- **WHY:** Velocity is a forward-looking capacity proxy rather than historical time accounting; burning down full original points or preserving prior estimates distorts current sprint capacity, hides mid-sprint scope shifts, and misstates how much new effort the team can actually absorb today
- **PROOF:** Scrum carryover accounting analysis showing a 10-point story 80% done must not carry historical time-accounting into next-sprint velocity ([source](https://pm.stackexchange.com/questions/15707/in-scrum-should-incomplete-stories-be-re-estimated-or-does-the-original-estimate))

### `ORG-099` — estimation_deadlock_triage (`PRIMARY`)
- **DON'T:** NEVER force a story-point consensus vote or pick a compromise number when team estimates diverge by an order of magnitude (e.g., 2 vs 20 points).
- **WHEN:** During Scrum backlog estimation or planning poker when developers deadlock with wide spread over whether historical technical complications apply, unless the work is critical and must start immediately.
- **WHY:** An order-of-magnitude spread proves the story is not ready for estimation because the team lacks a shared definition of required tasks and unquantified risks such as technical debt; forcing a point number masks hidden work until mid-sprint. Pausing for backlog refinement or a timeboxed Spike forces a concrete task list and risk quantification before re-estimating.
- **PROOF:** Project Management StackExchange Q28228 (+33 answer): team deadlocked between 2-point and 20-point estimates over disputed technical complications resolved only by stopping estimation for backlog refinement or a timeboxed Spike to enumerate steps to done and quantify technical debt. ([source](https://pm.stackexchange.com/questions/28228/how-should-a-scrum-master-handle-disagreements-about-story-point-estimates-in-sc))

### `ORG-100` — cross_functional_story_points (`PRIMARY`)
- **DON'T:** NEVER track development and QA/testing story-point estimates separately or allow programmer implementation effort alone to anchor a story's size.
- **WHEN:** When transitioning from separate discipline duration tracking to Scrum story-point estimation across programmers, manual testers, and test automation engineers.
- **WHY:** Complexity, effort, and doubt diverge sharply between writing code and building test fixtures or automated checks (e.g., adding a database column is 2 dev points while gathering dangerous fixture data is 13 QA points). Separate tallies violate Scrum's single Definition of Done and conceal total cross-functional delivery risk.
- **PROOF:** Project Management StackExchange Q8664 (+23 answer): separating dev and test effort hides cases where a 2-point database column change for programmers requires 13 points of fixture gathering for testers to meet the Definition of Done. ([source](https://pm.stackexchange.com/questions/8664/how-can-developers-and-testers-agree-on-story-point-estimates))

### `ORG-101` — composite_effort_synthesis (`PRIMARY`)
- **DON'T:** DO NOT resolve divergent developer and tester estimates by mechanically taking the largest, smallest, or additive sum of siloed discipline guesses.
- **WHEN:** During joint cross-functional story estimation when one role estimates low implementation effort and another estimates high verification effort.
- **WHY:** Mechanical min/max/sum rules skip the cross-team discussion that exposes compound operational prerequisites needed to reach the Definition of Done—such as discovering that a 2-point code change plus 13-point testing actually becomes 21 points once an emergency standby team is factored in.
- **PROOF:** Project Management StackExchange Q8664 (+23 answer): joint discussion of a 2-point dev vs 13-point QA Jabberwock tooth-count story reveals true whole-team effort is 21 points once emergency standby support is included. ([source](https://pm.stackexchange.com/questions/8664/how-can-developers-and-testers-agree-on-story-point-estimates))

### `ORG-102` — prerequisite_uncertainty_splitting (`PRIMARY`)
- **DON'T:** NEVER commit a bloated, high-doubt story into the current sprint as-is when a smaller prerequisite enabler can remove the underlying operational risk.
- **WHEN:** When joint estimation reveals a large story-point spike (e.g., 13 to 21 points) driven by high testing or environmental uncertainty.
- **WHY:** Pulling an unmitigated high-doubt story into a sprint forces the team to absorb maximum complexity and contingency overhead all at once, whereas swapping in a smaller prerequisite story first (e.g., a 5-point enabler) collapses uncertainty and reduces the follow-on story (e.g., from 13 down to 8 points) in the next sprint.
- **PROOF:** Project Management StackExchange Q8664 (+23 answer): swapping in a 5-point prerequisite story ("Vorpal Sword") reduces uncertainty and lowers the main story estimate from 13 points to 8 points in the following sprint. ([source](https://pm.stackexchange.com/questions/8664/how-can-developers-and-testers-agree-on-story-point-estimates))

### `ORG-103` — planning_poker_timeboxing (`PRIMARY`)
- **DON'T:** DO NOT let Planning Poker consensus-building run unbounded when developers and testers fail to converge on complexity, effort, and doubt.
- **WHEN:** During sprint planning or estimation sessions where cross-functional team members remain deadlocked after initial rounds of Planning Poker.
- **WHY:** Unbounded consensus debates consume sprint capacity without resolving ambiguity in the underlying requirement; Planning Poker relies on strict time-boxing and escalation to the Product Owner to clarify scope, decompose the story, or swap it out before estimation resumes.
- **PROOF:** Project Management StackExchange Q8664 (+23 answer): Planning Poker requires strict time-boxing so consensus-building does not take infinite time, escalating stalled stories to the Product Owner to clarify, decompose, or swap out. ([source](https://pm.stackexchange.com/questions/8664/how-can-developers-and-testers-agree-on-story-point-estimates))

### `ORG-116` — em_interview_storytelling (`PRIMARY`)
- **DON'T:** DO NOT tell an engineer promotion story in a people management interview where the report was already a motivated self-learner without isolating your causal delta.
- **WHEN:** Answering behavioral interview prompts such as 'tell me about a time you helped an engineer grow in their career' in senior EM loops.
- **WHY:** Interviewers apply a counterfactual test—asking whether the engineer would have been promoted just as quickly without you—so claiming credit for a self-starter's natural trajectory makes your managerial contribution look negligible and fails to prove leverage.
- **PROOF:** Gilad (ex-Meta and Amazon EM) on Hello Interview ('The Art of People Manager Interviews') compares taking credit for a self-motivated engineer's promotion to telling someone who already exercises and counts calories to 'drink lemon juice twice a day' before showing a before-and-after weight-loss photo. ([source](https://www.youtube.com/watch?v=dYrMSHZnqw0))

### `ORG-117` — em_impact_framing (`PRIMARY`)
- **DON'T:** DO NOT frame your management track record around your organization's steady-state output instead of the measurable performance delta you created.
- **WHEN:** Presenting your engineering leadership impact during Meta or Amazon style people-manager interviews.
- **WHY:** Presenting static team output fails to separate inherited momentum or strong individual contributors from your own interventions; interviewers specifically evaluate the derivative—a positive, sustainable change in organizational performance caused by you.
- **PROOF:** Gilad (ex-Meta and Amazon EM) on Hello Interview refines Andy Grove's 'manager's output is the output of the organization' framing, explaining that current org output is uninteresting compared to the derivative or lift the manager created. ([source](https://www.youtube.com/watch?v=dYrMSHZnqw0))

### `ORG-120` — em_goal_optimization (`PRIMARY`)
- **DON'T:** DO NOT allow engineering managers to optimize simultaneously for multiple objectives instead of optimizing solely for growing their reports to replace them subject to delivery constraints.
- **WHEN:** Setting expectations, coaching engineering managers, or evaluating EM leadership candidates across an engineering org.
- **WHY:** Because a manager can optimize only one objective at a time, splitting optimization across competing goals prevents them from systematically developing a successor on their team over a couple of years—blocking both team advancement and their own move into larger scope.
- **PROOF:** Dave Renson (SVP of Engineering at Pendo, ex-Director at Google and Amazon) on Aced/Exponent states that you can only ever optimize for one thing at a time subject to constraints, and he explicitly instructs his managers to optimize for working themselves out of a job subject to keeping delivery promises. ([source](https://www.youtube.com/watch?v=Yk5XC6ZMsf8))

### `ORG-121` — em_hiring_bar_calibration (`PRIMARY`)
- **DON'T:** DO NOT hire or invest in an engineering manager as 'great' solely because their team ships on time and avoids attrition.
- **WHEN:** Calibrating external EM interview rubrics or deciding which existing engineering managers warrant high-leverage investment.
- **WHY:** Hitting delivery commitments and retaining staff only meets the baseline for an acceptable manager; hiring or promoting managers who do not actively build their own replacements starves the organization of leadership succession and stalls upward mobility.
- **PROOF:** Dave Renson (SVP of Engineering at Pendo, ex-Google/Amazon Director) on Aced/Exponent distinguishes an acceptable manager (roughly keeping promises and not losing people) from a great manager he wants to hire and invest in (actively growing someone to take over their job). ([source](https://www.youtube.com/watch?v=Yk5XC6ZMsf8))

### `ORG-122` — em_performance_tradeoffs (`PRIMARY`)
- **DON'T:** DO NOT excuse an engineering manager's consistent attrition because they hit delivery dates, or excuse missed team commitments because retention is high.
- **WHEN:** Evaluating EM performance reviews or vetting engineering manager track records during executive hiring loops.
- **WHY:** Treating strong delivery as a counterweight to chronic attrition—or high retention as an excuse for repeatedly broken team promises—masks a failing manager, because breaking down on either axis alone disqualifies them from acceptable management.
- **PROOF:** Dave Renson (SVP of Engineering at Pendo, ex-Google/Amazon Director) on Aced/Exponent defines a bad engineering manager as one who either consistently fails to fulfill team delivery promises or is consistently losing people—explicitly stating that 'one or both' makes a bad manager. ([source](https://www.youtube.com/watch?v=Yk5XC6ZMsf8))

### `ORG-123` — em_situational_leadership (`PRIMARY`)
- **DON'T:** DO NOT lock yourself into a single rigid leadership style across hiring, layoffs, 1-on-1 coaching, and day-to-day technical execution.
- **WHEN:** Answering leadership-style prompts in EM interviews or managing engineering teams across shifting operational phases.
- **WHY:** Applying a single static style across all contexts creates predictable failures: day-to-day architectural and tech-debt trade-offs lose buy-in without democratic input, 1-on-1 growth stalls without coaching frameworks, and teams lose direction during crises without visionary framing.
- **PROOF:** An eBay Engineering Manager on Aced/Exponent ('What is your leadership style?') demonstrates switching between Visionary (project kickoff and layoffs/reorgs), Coaching (1-on-1s, reviews, delegation with SBI/WWW-EBI), and Democratic (architecture, tech debt, retros) styles depending on the situation and org needs. ([source](https://www.youtube.com/watch?v=wWPSz7o2RJs))

### `ORG-125` — engineering_task_delegation (`PRIMARY`)
- **DON'T:** DO NOT delegate engineering tasks based solely on an engineer's existing skills and project timeline while ignoring their personal career interests.
- **WHEN:** Assigning project scopes, feature ownership, or growth tasks to direct reports during sprint planning and 1-on-1s.
- **WHY:** Routing work strictly by current skill proficiency and immediate delivery timelines turns delegation into short-term extraction rather than career coaching, starving engineers of stretch paths aligned with their destination and eroding motivation.
- **PROOF:** An eBay Engineering Manager on Aced/Exponent specifies that when delegating tasks in a coaching style, assignment must factor in the engineer's interests—'not just their skills and timeline'—acting as a GPS toward where they want to go. ([source](https://www.youtube.com/watch?v=wWPSz7o2RJs))

### `ORG-126` — technical_decision_governance (`PRIMARY`)
- **DON'T:** DO NOT dictate architecture decisions, tech debt prioritization, or sprint retrospective actions unilaterally without giving engineers a voice.
- **WHEN:** Running day-to-day execution ceremonies including architecture reviews, tech-debt backlog grooming, and sprint retrospectives.
- **WHY:** Making unilateral top-down calls on technical trade-offs and sprint process lessons strips engineers of decision ownership, undermining team collaboration and shutting down continuous learning from prior sprints.
- **PROOF:** An eBay Engineering Manager on Aced/Exponent explains using a democratic leadership style for architecture decisions, tech debt prioritization, sprint demos, and sprint retrospectives so team members have a say in decision-making and continuous learning. ([source](https://www.youtube.com/watch?v=wWPSz7o2RJs))

### `ORG-128` — underperformance_root_cause (`PRIMARY`)
- **DON'T:** DO NOT jump to conclusions or react with frustration when an engineer misses deadlines before holding a 1-on-1 to diagnose the root cause.
- **WHEN:** Handling a direct report who is slipping on deadlines or presenting a performance-management story in an EM loop.
- **WHY:** Acting on assumptions or frustration misses the actual underlying blocker behind missed deadlines and, in interview evaluations, fails the hiring manager's explicit check for root-cause diagnosis before intervention.
- **PROOF:** Doug Howard (Leadership Training for Engineering Managers) contrasts getting frustrated over missed deadlines with scheduling a 1-on-1 open discussion to uncover the root cause first, noting interviewers specifically check whether you understood the root cause versus jumping to conclusions. ([source](https://www.youtube.com/watch?v=WKwsEkMLPLM))

### `ORG-129` — em_interview_preparation (`PRIMARY`)
- **DON'T:** DO NOT rely on showcasing your technical engineering skills to carry an engineering manager interview.
- **WHEN:** Preparing for engineering manager interviews whether transitioning from senior IC or interviewing as an experienced EM.
- **WHY:** Because technical competence is assumed as baseline table stakes in EM loops, leaning on technical depth leaves candidates unprepared for deep probing on conflict resolution, coaching, and people leadership—resulting in failed loops even for seasoned managers.
- **PROOF:** Doug Howard (Leadership Training for Engineering Managers) warns both transitioning ICs and experienced managers that in EM interview rooms 'the technical skills are given,' which is why management loops dig deep into leadership and people skills instead. ([source](https://www.youtube.com/watch?v=WKwsEkMLPLM))

### `ORG-131` — engineering_hiring_evaluation (`PRIMARY`)
- **DON'T:** DO NOT use a developer's primary language like PHP as a derogatory hiring filter or scapegoat for company failure.
- **WHEN:** When conducting engineering hiring postmortems or evaluating technical talent after a product growth stall or major redesign failure.
- **WHY:** Blaming programming-language stereotypes blinds leadership to actual product-direction blunders like Digg's site overhaul and needlessly disqualifies capable engineers.
- **PROOF:** HN veteran jakejake in 'Kevin Rose: We Made Lots of Hiring Mistakes at Digg', noting Digg's decline came from its major site update fiasco rather than PHP developers. ([source](https://news.ycombinator.com/item?id=3323363))

### `ORG-132` — contractor_spec_management (`PRIMARY`)
- **DON'T:** DO NOT hire external software consultants on pure spec-completion contracts expecting maintainable production code without staff oversight.
- **WHEN:** When engaging external software consultants to deliver features or systems that internal full-time developers will later maintain.
- **WHY:** Because software is never 'done,' payment tied strictly to spec completion forces consultants to stop at the contract boundary rather than work indefinitely, leaving messes for staff engineers.
- **PROOF:** HN veteran jakejake (former staff developer and multi-year consultant) on the Digg hiring mistakes thread, warning how spec-driven incentives leave huge messes for clients. ([source](https://news.ycombinator.com/item?id=3323363))

### `ORG-133` — engineering_knowledge_retention (`PRIMARY`)
- **DON'T:** DO NOT outsource core product engineering to rotating contractors on the assumption that handoff documents replace experienced employees.
- **WHEN:** When deciding whether to staff ongoing core product engineering with external contractors instead of building experienced full-time staff.
- **WHY:** Replacing experienced employees with contractor-written docs forces incoming contractors to decipher static artifacts without lived system context, hollowing out engineering management and adaptability.
- **PROOF:** HN veteran dextorious in the Digg hiring mistakes thread, arguing against moving core experience outside and relying on contractor documents for new contractors to decipher. ([source](https://news.ycombinator.com/item?id=3323363))

### `ORG-134` — engineering_process_documentation (`PRIMARY`)
- **DON'T:** DO NOT rely on full-time employment status to retain product expertise while leaving engineering processes and tribal knowledge undocumented.
- **WHEN:** When scaling an engineering organization and assuming full-time hires automatically preserve institutional product knowledge inside the company.
- **WHY:** Undocumented operational and architectural expertise walks out the door whenever an employee or contractor resigns, preventing new hires from onboarding quickly or adapting to changing needs.
- **PROOF:** HN veteran mgkimsal in the Digg hiring mistakes thread, observing that 'expertise' is often undocumented knowledge that leaves equally when employees or contractors depart. ([source](https://news.ycombinator.com/item?id=3323363))

### `ORG-135` — headcount_scaling_contracts (`PRIMARY`)
- **DON'T:** DO NOT lock in permanent full-time hires for uncertain growth workloads when 6-to-12-month contractor trials can validate demand first.
- **WHEN:** When expanding headcount rapidly during a traffic or growth surge before long-term role demand and organizational structure are proven.
- **WHY:** Committing immediately to permanent full-time payroll during peak hype locks in excess headcount and organizational bloat instead of allowing leadership to reassess fit after 6 to 12 months.
- **PROOF:** HN veteran mgkimsal analyzing Kevin Rose's admission that Digg hired too many people, stating some roles should have been contractors revisited after 6 or 12 months. ([source](https://news.ycombinator.com/item?id=3323363))

### `ORG-137` — early_stage_design_hiring (`PRIMARY`)
- **DON'T:** DO NOT hire a full-time visual designer for an early launch when targeted UX wireframes for your n most common workflows suffice.
- **WHEN:** When launching an early-stage product with technical builders and deciding whether to hire a full-time designer before product-market fit.
- **WHY:** Over-hiring full-time visual design early burns runway and irritates engineers who want to roll their own UI, whereas targeted UX wireframes yield concrete research data for investors and unblocked builds.
- **PROOF:** HN veteran gopher_space on 'Launch HN: Parade (YC S20)', recommending hiring a UX pro only for wireframes of the n most common workflows and building the UI in-house. ([source](https://news.ycombinator.com/item?id=29382127))

### `ORG-139` — design_agency_cost_control (`PRIMARY`)
- **DON'T:** DO NOT pay a brand studio for multi-hour manual style-guide deck assembly at launch when automated tools reach 85% studio quality.
- **WHEN:** When budgeting initial brand collateral for a seed or pre-launch startup that needs a presentable style guide deck on limited capital.
- **WHY:** Commissioning full manual studio decks spends substantial cash and weeks of billable hours on commodity layout assembly that automated style-guide generators replicate at roughly 85% quality.
- **PROOF:** HN veteran habosa and his former top-agency brand-strategist wife on 'Launch HN: Parade (YC S20)', noting Parade's auto-generated deck hits ~85% of expensive manual studio decks. ([source](https://news.ycombinator.com/item?id=29382127))

### `ORG-140` — automated_branding_qa (`PRIMARY`)
- **DON'T:** DO NOT accept algorithmically generated brand color palettes into production without human design-strategist review.
- **WHEN:** When using automated branding software instead of hiring a brand designer to generate launch fonts, decks, and color schemes.
- **WHY:** While automated tools reliably structure decks and select usable fonts, algorithmic color pickers frequently output weak or disharmonious palettes that fail basic brand-quality standards.
- **PROOF:** HN veteran habosa and his brand-strategist spouse on 'Launch HN: Parade (YC S20)', praising the fonts and deck structure while rejecting the color-picking algorithm's outputs. ([source](https://news.ycombinator.com/item?id=29382127))

### `ORG-141` — template_brand_integration (`PRIMARY`)
- **DON'T:** DO NOT select and build on a rigid frontend UI template like Bootstrap before defining your brand aesthetic and typography guidelines.
- **WHEN:** When launching without a designer by pairing an off-the-shelf frontend template with external or automated brand guidelines.
- **WHY:** Locking into a UI template first forces painful manual reconciliation with mismatched brand guidelines later, whereas finalizing aesthetic guidelines first lets you pick a matching template and simply override colors and fonts.
- **PROOF:** HN veterans kareemm and alexray on 'Launch HN: Parade (YC S20)', contrasting the integration friction of retrofitting brand assets into a pre-picked Bootstrap template versus picking templates after aesthetic guidelines. ([source](https://news.ycombinator.com/item?id=29382127))

### `ORG-142` — technical_interview_panel_design (`PRIMARY`)
- **DON'T:** NEVER allow a single manager or fewer than six interviewers (including at least five engineering peers) to approve a programmer hire.
- **WHEN:** When designing the on-site or final interview loop for a software engineering candidate.
- **WHY:** One interviewer—especially a non-programmer manager—is far too easy for a candidate to charm or bluff through, causing companies relying on single-manager decisions to accumulate weak engineers who pass superficial checks.
- **PROOF:** Joel Spolsky in "The Guerrilla Guide to Interviewing (version 3.0)", warning against companies where "some salty old manager" makes the sole hiring decision and prescribing at least six interviewers with five peers. ([source](https://www.joelonsoftware.com/2006/10/25/the-guerrilla-guide-to-interviewing-version-30/))

### `ORG-143` — technical_interview_debrief (`PRIMARY`)
- **DON'T:** DO NOT hire a candidate if two or more of the six interviewers vote No Hire, and do not force remaining rounds once two rejections land.
- **WHEN:** When collecting interview feedback across a six-person engineering interview loop.
- **WHY:** Once two interviewers conclude a candidate is not worth hiring, continuing the loop wastes four engineers' time on a doomed hire, whereas overriding those rejections lets a weak hire slip through who costs months to fire and demoralizes the team.
- **PROOF:** Joel Spolsky in "The Guerrilla Guide to Interviewing (version 3.0)", stating that if even two of six interviewers reject a candidate you should end the interview day early without disclosing total round count upfront. ([source](https://www.joelonsoftware.com/2006/10/25/the-guerrilla-guide-to-interviewing-version-30/))

### `ORG-146` — technical_interview_format (`PRIMARY`)
- **DON'T:** DO NOT schedule technical 1-on-1 interviews for less than one full hour per interviewer.
- **WHEN:** When setting session durations on an engineering interview schedule.
- **WHY:** Shorter slots do not provide enough time to separate true superstars from plausible "maybes," forcing interviewers either to guess with incomplete signal or pass borderline candidates by default.
- **PROOF:** Joel Spolsky in "The Guerrilla Guide to Interviewing (version 3.0)", stating from extensive experience that "if you spend less than one hour on an interview you're not going to be able to make a decision." ([source](https://www.joelonsoftware.com/2006/10/25/the-guerrilla-guide-to-interviewing-version-30/))

### `ORG-148` — hiring_bar_calibration (`PRIMARY`)
- **DON'T:** DO NOT hire "maybe" candidates or record hedged verdicts like "I can't tell" or "Hire, with concerns"—mechanically translate all waffling to No Hire.
- **WHEN:** When an interviewer finishes a technical session feeling uncertain or on the fence about a candidate.
- **WHY:** A bad hire drains engineering salaries, consumes peers' time fixing bugs, demoralizes strong performers, and takes months or litigation risk to fire—especially when the person is likable—far outweighing the cost of a false-negative rejection.
- **PROOF:** Joel Spolsky in "The Guerrilla Guide to Interviewing (version 3.0)", arguing that rejecting a good candidate merely sends them to other offers, whereas hiring a "maybe" creates nightmarishly difficult firing scenarios. ([source](https://www.joelonsoftware.com/2006/10/25/the-guerrilla-guide-to-interviewing-version-30/))

### `ORG-152` — engineering_migration_execution (`PRIMARY`)
- **DON'T:** NEVER pilot a cross-team technical migration with the easiest teams first; embed directly with the one or two hardest edge-case teams instead.
- **WHEN:** When derisking a new platform or infrastructure architecture after drafting and shopping the initial design doc.
- **WHY:** Starting with simple teams creates a false sense of security that hides fatal design flaws until broad rollout, forcing teams to revert or abandon half-finished migrations and destroying organizational trust for future migrations.
- **PROOF:** Will Larson in "Migrations: the sole scalable fix to tech debt", drawing on Uber's Puppet-to-self-service migration to warn that leaving one migration partially finished makes teams "exceedingly suspicious" of the next. ([source](https://lethain.com/migrations/))

### `ORG-153` — engineering_migration_execution (`PRIMARY`)
- **DON'T:** DO NOT kick off a broad engineering migration by generating manual tracking tickets for product teams before building tooling to programmatically migrate the easy 90%.
- **WHEN:** When entering the Enable phase of a company-wide infrastructure or codebase migration after initial derisking.
- **WHY:** Dumping raw tracking tickets onto every team balloons the organization-wide engineering cost of the migration, causing product teams to deprioritize or stall the effort and killing migration throughput.
- **PROOF:** Will Larson in "Migrations: the sole scalable fix to tech debt", noting that slowing down to programmatically migrate the "easy ninety-percent" radically lowers org cost and boosts completion rates. ([source](https://lethain.com/migrations/))

### `ORG-154` — engineering_migration_tooling (`PRIMARY`)
- **DON'T:** NEVER ship non-incremental or irreversible migration tooling, and do not publish self-service migration docs without watching real teams follow them live.
- **WHEN:** When building self-service migration scripts, workflows, and documentation for the remaining 10% of teams.
- **WHY:** If teams cannot incrementally test and immediately roll back on failure, or hit undocumented snags in instructions, they stall indefinitely; skipping two days of live user observation wastes engineering years across a large org.
- **PROOF:** Will Larson in "Migrations: the sole scalable fix to tech debt", treating docs and tooling as products where sitting beside two teams to watch and iterate saves years in large migrations. ([source](https://lethain.com/migrations/))

### `ORG-155` — engineering_migration_execution (`PRIMARY`)
- **DON'T:** DO NOT start pushing tracking tickets for final legacy deprecation without first installing linter ratchets or guardrails that stop new code from using the old pattern.
- **WHEN:** When transitioning from enabling self-service adoption into the Finish phase of deprecating a legacy system.
- **WHY:** Without a ratchet blocking newly written legacy code, product teams continuously create fresh migration debt faster than your finish push can retire it, forcing the migration team to run to stand still.
- **PROOF:** Will Larson in "Migrations: the sole scalable fix to tech debt", emphasizing "stopping the bleeding" with linter ratchets first so time works for you by default instead of falling further behind. ([source](https://lethain.com/migrations/))

### `ORG-157` — engineering_org_sizing (`PRIMARY`)
- **DON'T:** NEVER leave an engineering manager supporting fewer than four engineers or more than eight to nine engineers as a steady-state team configuration.
- **WHEN:** When designing engineering team boundaries, hiring plans, or reorganizations for front-line engineering managers.
- **WHY:** Managers with under four reports slip into Tech Lead Manager (TLM) work that starves both management growth and staff-level technical depth, while managers above eight or nine become pure reactive coaches unable to invest proactively in strategy or their domain.
- **PROOF:** Will Larson in "Sizing engineering teams", setting steady-state front-line manager span at 6-8 engineers and diagnosing <4 as career-limiting TLMs and >8-9 as overloaded safety-net coaches. ([source](https://lethain.com/sizing-engineering-teams/))

### `ORG-159` — engineering_org_sizing (`PRIMARY`)
- **DON'T:** DO NOT require an engineering team with fewer than eight engineers to staff an independent two-tier 24/7 production on-call rotation.
- **WHEN:** When sizing teams that hold their own production pagers and operational responsibilities.
- **WHY:** Two-tier 24/7 production support requires at least eight engineers to stay sustainable; under-sized teams holding their own pagers face excessive rotation frequency, operational overload, and staffing fragility.
- **PROOF:** Will Larson in "Sizing engineering teams", stating as a hard sizing constraint that "two-tier 24/7 support requires eight folks" when teams hold their own pagers. ([source](https://lethain.com/sizing-engineering-teams/))

### `ORG-160` — engineering_team_sizing (`PRIMARY`)
- **DON'T:** NEVER size an engineering team below 4 engineers; keep steady-state teams at 6 to 8 engineers.
- **WHEN:** When forming, staffing, or reorganizing an engineering team that owns product delivery and oncall.
- **WHY:** Teams with fewer than four engineers are a leaky abstraction that behaves indistinguishably from individuals: leadership must track every oncall shift, vacation, and interruption to forecast delivery, and a single departure easily knocks the team out of innovation work and back into maintaining technical debt.
- **PROOF:** Will Larson in 'Sizing engineering teams [part 2]' warns that sub-4-person teams fail as an abstraction, require tracking individual vacations and oncall shifts, and collapse back into tech-debt toil after one departure. ([source](https://lethain.com/sizing-engineering-teams/))

### `ORG-161` — engineering_team_splitting (`PRIMARY`)
- **DON'T:** DO NOT bud a new engineering team until an existing team has grown to 8 to 10 engineers, then split into two teams of 4 or 5.
- **WHEN:** When organizational growth requires spinning up a new engineering team to take on additional scope.
- **WHY:** Splitting a team prematurely before it hits 8 to 10 people leaves at least one resulting team below the 4-person floor, creating fragile delivery, high interruption sensitivity, and immediate regression into maintenance toil if anyone leaves.
- **PROOF:** Will Larson's sizing playbook in 'Sizing engineering teams [part 2]' prescribes growing to 8–10 and budding into teams of 4–5 rather than creating small splinter teams early. ([source](https://lethain.com/sizing-engineering-teams/))

### `ORG-162` — engineering_team_sizing (`PRIMARY`)
- **DON'T:** NEVER create empty engineering teams as organizational placeholders before staffing them via team budding.
- **WHEN:** When planning new engineering org charts, charters, or headcount allocations ahead of hiring.
- **WHY:** Empty teams lack an established working abstraction and bypass the steady-state 6–8 / bud-at-8–10 growth model; Will Larson explicitly notes he has regretted creating empty teams every single time because the long-term operational cost outweighs perceived short-term clarity.
- **PROOF:** Will Larson in 'Sizing engineering teams [part 2]' explicitly states 'Never create empty teams' and notes he has regretted doing so every single time. ([source](https://lethain.com/sizing-engineering-teams/))

### `ORG-163` — org_design_innovation_allocation (`PRIMARY`)
- **DON'T:** DO NOT spin up a separate greenfield team to innovate while leaving existing teams bogged down in maintenance.
- **WHEN:** When launching new strategic initiatives or greenfield projects inside an organization with legacy maintenance load.
- **WHY:** Isolating innovation in a newly created team establishes a two-tiered class system of 'innovators' and 'maintainers', which degrades morale across existing teams and prevents building a shared culture of learning compared to innovating inside existing teams.
- **PROOF:** Will Larson in 'Sizing engineering teams [part 2]' recounts moving away from his own past practice of spinning up separate innovation teams toward innovating inside existing teams. ([source](https://lethain.com/sizing-engineering-teams/))

### `ORG-164` — engineering_manager_span_of_control (`PRIMARY`)
- **DON'T:** NEVER leave an engineering manager supporting more than 8 direct reports.
- **WHEN:** When assigning team reporting lines, absorbing headcount growth, or delaying team splits under management capacity constraints.
- **WHY:** Extending a manager's span of control beyond 8 engineers breaks the steady-state 6–8 team structure and overloads managerial support capacity; Larson notes that the long-term organizational cost of such sizing exceptions consistently outweighs their short-term convenience.
- **PROOF:** Will Larson in 'Sizing engineering teams [part 2]' sets 'Never leave managers supporting more than eight folks' as a hard boundary in his org-sizing playbook. ([source](https://lethain.com/sizing-engineering-teams/))

### `ORG-166` — frontline_manager_technical_currency (`PRIMARY`)
- **DON'T:** NEVER trap engineers or managers in a single permanent career lane, and DO NOT keep frontline engineering managers more than 2 to 3 years away from full-time hands-on work.
- **WHEN:** When planning multi-year career development or staffing frontline engineering managers in technical organizations.
- **WHY:** Frontline managers removed more than 2–3 years from hands-on trench work suffer decaying technical skills and context-sharpness, while career ICs who never do time in management remain leaf nodes reverse-engineering company and people dynamics with minimal information.
- **PROOF:** Charity Majors in 'The Engineer/Manager Pendulum' documents swinging serially between early infra IC work and management, noting the best frontline managers are within 2–3 years of full-time trench work. ([source](https://charity.wtf/2017/05/11/the-engineer-manager-pendulum/))

### `ORG-167` — hybrid_manager_tech_lead_roles (`PRIMARY`)
- **DON'T:** NEVER attempt to run a hybrid manager-plus-tech-lead role permanently or try to improve at hands-on engineering and people management simultaneously.
- **WHEN:** When promoting the engineer who built a system to manage the team, or staffing combined tech-lead and people-manager ownership.
- **WHY:** Management is highly interruptive because you must stay available to your team, whereas deep engineering requires blocking out interruptions for sustained focus; doing both at once is unstable, decays engineering context-sharpness, and prevents growing in either craft.
- **PROOF:** Charity Majors and Sarah Mei in 'The Engineer/Manager Pendulum' warn that hybrid manager+tech lead is only temporary and unstable because code and people require opposing interruption profiles. ([source](https://charity.wtf/2017/05/11/the-engineer-manager-pendulum/))

### `ORG-170` — tech_lead_time_allocation (`PRIMARY`)
- **DON'T:** DO NOT optimize for personal coding time as a tech lead when the project requires aligning business objectives, breaking down work, and guiding contributors.
- **WHEN:** When serving as tech lead over a larger group (such as 20 contributors), onboarding junior engineers, or restarting a stalled, dreaded project.
- **WHY:** In multi-contributor leadership, technology is the easy part and herding humans is the bottleneck; prioritizing personal code over meetings, component breakdown, and calibrating stretch assignments for junior engineers leaves business and technical goals disconnected and projects stalled.
- **PROOF:** Charity Majors in 'The Engineer/Manager Pendulum [part 2]' notes effective tech leads spend more time in meetings than building things because writing code is not the best use of their time across ~20 contributors. ([source](https://charity.wtf/2017/05/11/the-engineer-manager-pendulum/))

### `ORG-172` — counteroffer_retention_risk (`PRIMARY`)
- **DON'T:** DO NOT accept a counteroffer from your current employer once you have landed an external offer to escape a bad boss, toxic culture, poor work-life balance, bad commute, or weak benefits.
- **WHEN:** When you have already interviewed externally, received a competing job offer, and your current employer scrambles with higher pay or a new title to keep you.
- **WHY:** After a brief honeymoon period wears off, the underlying structural causes that pushed you to search—your manager, company culture, workload, commute, and benefits—remain unchanged, driving 80%+ of accepters out within 6 months and 93% within a year.
- **PROOF:** Brian (A Life After Layoff, 20+ year corporate recruiter) cites LinkedIn data showing 80%+ of counteroffer accepters leave within 6 months and 93% within 1 year, and recounts a candidate who turned a cross-country moving truck around for a counteroffer only to call back within 6 months admitting it was a big mistake. ([source](https://www.youtube.com/watch?v=HqnMQOZnl6E))

### `ORG-173` — counteroffer_layoff_vulnerability (`PRIMARY`)
- **DON'T:** NEVER accept a reactive counteroffer believing your employer will remain loyal to you long-term after you threatened to resign.
- **WHEN:** When your employer was caught off guard by your resignation and offers extra pay to retain you before a succession or backup plan exists.
- **WHY:** Your resignation alerts leadership that they lacked a contingency plan; they use the counteroffer to buy time to transfer your knowledge and recruit your replacement, while tagging you as dissatisfied and higher-cost—making you a prime target during the next layoff or downturn.
- **PROOF:** Brian (A Life After Layoff, corporate recruiter) explains that counteroffers occur when an employer had no contingency plan and subsequently labels the employee a non-committed flight risk with higher compensation when layoffs hit. ([source](https://www.youtube.com/watch?v=HqnMQOZnl6E))

### `ORG-178` — final_panel_candidate_selection (`PRIMARY`)
- **DON'T:** DO NOT assume advancing to a three-person final on-site interview gives you an equal one-in-three chance of winning the role.
- **WHEN:** When a recruiting team invites you to a final on-site interview round alongside two other finalists.
- **WHY:** Hiring panels routinely require three finalists to get multiple perspectives and a comparison baseline, meaning a hirable 'third-place candidate' is often moved forward solely as a benchmark while the team already intends to hire candidate A or backup B.
- **PROOF:** Ben (Ben Talks Talent, 13-year recruiter) describes the 'third place candidate' phenomenon where teams advance candidate C strictly for comparison alongside primary choice A and backup B to fill a 3-person on-site panel. ([source](https://www.youtube.com/watch?v=P-GoorT5UQE))

### `ORG-180` — salary_anchoring_below_midpoint (`PRIMARY`)
- **DON'T:** NEVER state a conservative or lowballed salary expectation out of fear of pricing yourself out of consideration.
- **WHEN:** When a recruiter or application form asks for your compensation expectations early in the hiring process before a formal offer is drafted.
- **WHY:** Rather than correcting upward to fair market value or even the midpoint of their own compensation band, employers routinely take your understated number literally and lock in a significantly lower offer.
- **PROOF:** Ben (Ben Talks Talent) observes that many employers do not voluntarily pay fair market value and instead take a candidate's low stated figure at face value, extending an offer below the salary band midpoint. ([source](https://www.youtube.com/watch?v=P-GoorT5UQE))

### `ORG-181` — new_hire_lifo_layoff_risk (`PRIMARY`)
- **DON'T:** DO NOT assume landing a new, higher-paying job protects you from near-term layoffs if the employer hits financial turbulence.
- **WHEN:** When you accept and start a new role at a company that subsequently encounters unexpected revenue or budget difficulties.
- **WHY:** Under last-in-first-out workforce reductions, recent hires lack institutional knowledge, deep internal tenure, and sunk training investment, placing them at the top of the cutting block ahead of tenured staff.
- **PROOF:** Ben (Ben Talks Talent) highlights the 'last in, first out' (LIFO) reality where newly hired employees without historical knowledge or training investment are cut first during unanticipated financial trouble. ([source](https://www.youtube.com/watch?v=P-GoorT5UQE))

### `ORG-182` — recruiting_timeline_delays (`PRIMARY`)
- **DON'T:** DO NOT make financial, relocation, or resignation commitments assuming an active hiring process will close quickly or linearly.
- **WHEN:** When you are awaiting feedback, final approvals, or a written offer during an active interview loop.
- **WHY:** Even when initial stages feel promising, internal offer-approval red tape, evaluation of secondary candidates, stakeholder second thoughts, and changing positional requirements routinely stall timelines well beyond expectations.
- **PROOF:** Ben (Ben Talks Talent, 13 years recruiting) explains that recruiting almost always takes longer than candidates expect due to offer delays, internal red tape, backup candidates, second thoughts, and shifting role needs. ([source](https://www.youtube.com/watch?v=P-GoorT5UQE))

### `ORG-183` — ats_and_pipeline_timing (`PRIMARY`)
- **DON'T:** DO NOT stake your job search on cold online applications or interpret application silence as proof you lack the qualifications for the role.
- **WHEN:** When submitting resumes through online job portals and waiting for recruiter outreach without direct referral or pipeline visibility.
- **WHY:** Applicant tracking systems filter out resumes with low keyword/match scores before a human ever reads them, late applicants arrive after finalists are already chosen, and recruiters misassess transferable fit—producing silent rejections unrelated to actual capability.
- **PROOF:** Ben (Ben Talks Talent) notes candidates routinely never hear back because they applied after pipelines already advanced, the ATS assigned a low match score before human review, or a recruiter misread their fit. ([source](https://www.youtube.com/watch?v=P-GoorT5UQE))

### `ORG-020` — headcount_and_bureaucracy (`ENCYC`)
- **DON'T:** DO NOT allow administrative departments to grow headcount without tying staffing strictly to external workload.
- **WHEN:** Public administration and hierarchical bureaucracies where managers add subordinates and internal administrative processes.
- **WHY:** Through 'The Law of Multiplication of Subordinates' and 'The Law of Multiplication of Work,' managers generate subordinates and internal work for each other, causing staff count to expand regardless of the actual volume of underlying work to be done.
- **PROOF:** C. Northcote Parkinson's 1955 The Economist analysis following the report of the Royal Commission on the Civil Service. ([source](https://en.wikipedia.org/wiki/Parkinson%27s_Law))

### `ORG-027` — incentives_and_metrics (`ENCYC`)
- **DON'T:** NEVER use a quantitative social or performance indicator directly for high-stakes rewards, penalties, or institutional decisions.
- **WHEN:** Education, management, commerce, healthcare, or public policy regimes where a quantitative monitoring indicator becomes the basis for high-stakes decisions.
- **WHY:** Concentrating decision-making pressure on a quantitative indicator subjects it to corruption pressures (related to the cobra effect), both destroying its validity as a measure of the underlying state and distorting the social process it monitors—such as teaching to test scores rather than general competence.
- **PROOF:** Donald T. Campbell (1976), documenting metric distortion and loss of diagnostic validity under high-stakes achievement and objective testing in U.S. education. ([source](https://en.wikipedia.org/wiki/Campbell%27s_law))

### `ORG-033` — organizational_architecture (`ENCYC`)
- **DON'T:** DO NOT design a technical system architecture whose component boundaries conflict with the communication structure of the organization building it.
- **WHEN:** Multi-team or multi-department organizations building complex systems whose components must interoperate across social boundaries.
- **WHY:** Authors of interdependent components must communicate to maintain compatibility; wherever communication is impeded across organizational boundaries, technical coordination degrades, constraining the final product architecture to mirror the organization's communication structure rather than the intended design.
- **PROOF:** Melvin Conway (1967), formulating Conway's law across software architecture and complex technical organizations. ([source](https://en.wikipedia.org/wiki/Conway%27s_law))

### `ORG-035` — project_staffing (`ENCYC`)
- **DON'T:** DO NOT add new engineers to an already late, complex software project to accelerate delivery.
- **WHEN:** Late-stage complex software projects where new workers require codebase education and integration into an existing engineering team.
- **WHY:** New hires need ramp-up time before contributing meaningfully, and experienced engineers already on the project must divert their own time day by day to educate and integrate each newcomer in their areas of the codebase—temporarily cutting total productive output and pushing completion even later.
- **PROOF:** Fred Brooks, The Mythical Man-Month (1975), formulating Brooks's law on software ramp-up and coordination drag. ([source](https://en.wikipedia.org/wiki/Brooks%27s_law))

### `ORG-036` — promotions_and_career_ladders (`ENCYC`)
- **DON'T:** NEVER promote employees solely based on performance in their current role when the next hierarchy level requires different skills.
- **WHEN:** Hierarchical organizations using upward promotion as the standard reward for competence in an existing job.
- **WHY:** Competence in one job does not translate to competence in a role requiring different skills; successful performers keep getting promoted until they land in a position whose required skills they lack, halting further promotion and leaving them permanently stuck at their level of incompetence.
- **PROOF:** Laurence J. Peter and Raymond Hull, The Peter Principle (1969), based on Peter's research into hierarchical organizations. ([source](https://en.wikipedia.org/wiki/Peter_principle))

### `ORG-042` — safety_culture_and_governance (`ENCYC`)
- **DON'T:** NEVER allow procedural or safety rule deviations to become accepted baseline practice merely because prior violations caused no immediate catastrophe.
- **WHEN:** High-consequence engineering, aviation, clinical, or executive environments with long incubation periods and unspoken silence norms ('corporate omerta').
- **WHY:** When clearly unsafe deviance does not immediately trigger failure, teams misinterpret, ignore, or miss early warning signs and culturally normalize the deviation; a code of silence or unspoken executive agreement locks in the degraded standard until accumulated risk causes a catastrophic failure.
- **PROOF:** Diane Vaughan's analysis of the 1986 Space Shuttle Challenger disaster, alongside aviation safety, clinical medicine, and executive 'corporate omerta'. ([source](https://en.wikipedia.org/wiki/Normalization_of_deviance))

### `ORG-046` — time_and_capacity_management (`ENCYC`)
- **DON'T:** DO NOT grant open-ended or inflated time budgets for discrete tasks expecting proportional quality or early completion.
- **WHEN:** Individual or organizational task scheduling where allocated time exceeds the minimum effort needed to complete the work.
- **WHY:** Work expands so as to fill the time available for its completion, causing the task to consume the entire time budget without increasing output.
- **PROOF:** C. Northcote Parkinson's 1955 The Economist essay 'Parkinson's Law' and 1957 book Parkinson's Law or The Pursuit of Progress. ([source](https://en.wikipedia.org/wiki/Parkinson%27s_Law))

## Tier B — Behavioral, Cognitive & Social Mechanics (38)

### `ORG-048` — firing (`PRIMARY`)
- **DON'T:** DO NOT rely on "good company culture" to sustain your job performance when you lack interest in both the business domain and the technology stack.
- **WHEN:** Joining a company whose workplace culture is appealing while the core business domain and daily tech stack fail to motivate you.
- **WHY:** Positive social culture cannot substitute for intrinsic engagement with daily engineering work; motivational collapse erodes execution speed fast enough to trigger performance-based firing within two months.
- **PROOF:** Workplace StackExchange #120966 (267 upvotes): software developer fired in month 2 from a fintech company for non-performance after assuming good culture would offset domain and technology disinterest. ([source](https://workplace.stackexchange.com/a/120966))

### `ORG-049` — founder_and_team_evaluation (`PRIMARY`)
- **DON'T:** NEVER treat polished startup branding or UI themes as reliable proof of a founding team's commitment or execution skill.
- **WHEN:** Evaluating or competing with early-stage startups in ecosystems with off-the-shelf UI themes and automated brand-generation tools.
- **WHY:** Templated themes and automated branding decouple surface presentation from team skill or dedication, enabling low-commitment market-test smoke screens to mimic serious, committed startups and mislead observers.
- **PROOF:** HN Launch discussion on Parade (YC S20) by mottosso warning that Bootstrap themes and automated branding create market-test smoke screens that fool evaluators. ([source](https://news.ycombinator.com/item?id=29382127))

### `ORG-052` — hiring (`PRIMARY`)
- **DON'T:** DO NOT attach personal ultimatums (such as "I'd quit if you hire him") or personal pay grievances when warning a hiring director against a managerial candidate.
- **WHEN:** Providing adverse backchannel feedback to a hiring director about a former manager you personally disliked.
- **WHY:** Personal grievances and ultimatums frame your warning as an interpersonal vendetta rather than organizational risk, causing decision-makers to discount even hard empirical evidence like an entire previous team resigning.
- **PROOF:** Workplace StackExchange #103735 (254 upvotes): guidance to omit an 18-month personal salary dispute and quit-threats while reporting the objective mass exodus under the candidate. ([source](https://workplace.stackexchange.com/a/103735))

### `ORG-053` — hiring (`PRIMARY`)
- **DON'T:** DO NOT invite a junior employee of the opposite sex to a 1-on-1 off-site coffee meeting without explicitly stating it is a non-romantic career discussion.
- **WHEN:** A male manager arranges an informal off-site 1-on-1 meeting with a female intern or junior subordinate to deliver sensitive career advice.
- **WHY:** An unframed off-site coffee invitation across a power differential can be perceived as romantic interest, intimidating the junior employee and derailing candid career communication.
- **PROOF:** Workplace StackExchange #122647 (228 upvotes): male manager at a 12-person tech firm meeting a rising-senior female intern off-site to discuss a full-time job offer. ([source](https://workplace.stackexchange.com/a/122647))

### `ORG-054` — hiring (`PRIMARY`)
- **DON'T:** DO NOT explicitly tell a candidate to reject an offer or disparage your employer on the record when tasked with extending an offer at a failing company.
- **WHEN:** You are the sole manager handling a job offer at a small, HR-less, dysfunctional company on a trajectory toward failure.
- **WHY:** Direct disparagement or explicit advice to decline creates firing-level liability for disloyalty, whereas hiding dysfunction completely causes high performers to quit soon after joining anyway; indirect 1-on-1 cues (noting impending changes, differing future management styles, and offering external references) let an astute candidate self-select out safely.
- **PROOF:** Workplace StackExchange #122647 (228 upvotes): manager at a 12-person firm with no HR department tasked by the CEO to extend a full-time offer to a talented intern despite expecting the firm to fail. ([source](https://workplace.stackexchange.com/a/122647))

### `ORG-055` — team_governance_and_mechanisms (`PRIMARY`)
- **DON'T:** Do not capture organizational lessons as passive reference notes instead of binding 'when X happens, our team will act Y' working agreements and built-in structural mechanisms.
- **WHEN:** Engineering or product organizations suffering recurring complaints and repeat design mistakes despite maintaining documentation and design reviews.
- **WHY:** Passive lessons float unread without altering daily execution; unless translated into explicit behavioral governance ('when this happens, our team acts this way') or baked directly into team mechanisms, teams repeatedly complain about and re-commit the same errors.
- **PROOF:** Comments by [jrhusney] and [jkingsbery] in HN thread 'Ask HN: How does your company keep track of lessons learned?'. ([source](https://news.ycombinator.com/item?id=22297780))

### `ORG-084` — estimate_compression_coercion (`PRIMARY`)
- **DON'T:** NEVER pressure engineers to shave down padded estimates into tight hour targets and then enforce unpaid overtime to hit those compressed dates
- **WHEN:** Managing engineering teams building unique, non-repetitive software under external customer deadlines and budgets
- **WHY:** Coercing uncertainty padding out of estimates turns risk buffers into unpaid overtime, producing fake delivery optics for upper management while driving developer disengagement and estimation sandbagging; the proper fix is decomposing work into small, sustainable batches with predictable cadence
- **PROOF:** Developer report of management squeezing wide padded estimates down, enforcing unpaid overtime, and getting praised by upper management for running a tight ship ([source](https://pm.stackexchange.com/questions/34768/why-are-developers-expected-to-estimate-tasks-at-all))

### `ORG-085` — skill_heterogeneity_commitments (`PRIMARY`)
- **DON'T:** DO NOT average Planning Poker estimates across mixed-seniority teams in fractional hours and enforce the mean as a uniform individual commitment
- **WHEN:** Running Agile estimation sessions with teams containing both junior and senior engineers and 3-week sprint boundaries
- **WHY:** Using spurious hour precision (e.g., 3.75 hours) and averaging across unequal skill levels makes managers treat approximations as hard deadlines, forcing juniors to match senior pace and converting sprint boundaries into high-stress morale-destroying mandates
- **PROOF:** Team postmortem where 3.75-hour task estimates and averaged Planning Poker hours were enforced as 1-day sprint deadlines across varying skill levels ([source](https://pm.stackexchange.com/questions/28192/is-planning-poker-bad-for-software-development-teams))

### `ORG-087` — utilization_burnout_attrition (`PRIMARY`)
- **DON'T:** NEVER staff engineers or QA at 100% continuous utilization by stripping their contingency buffers across back-to-back releases
- **WHEN:** Assigning sprint and release workloads to technical staff when managers strip contingency from task estimates
- **WHY:** While staff can temporarily sustain >100% output, permanent 100% loading eliminates skill sharpening and recovery, causing degrading performance, burnout, and attrition that forces experienced staff to be replaced by inexperienced freshmen, permanently eroding team competence
- **PROOF:** QA engineer case where 3-day estimates were repeatedly cut to the 2-day continuous-work maximum with zero post-release recovery windows ([source](https://pm.stackexchange.com/questions/566/how-do-you-deal-with-continuous-work-pressure))

### `ORG-091` — dissent_and_risk_surfacing (`PRIMARY`)
- **DON'T:** NEVER force premature consensus or silently average massive estimation splits in Planning Poker without structured outlier-defense rounds
- **WHEN:** Running backlog estimation where experienced dissenters flag major technical risk (e.g., 20 points) against optimistic peers (e.g., 2 points)
- **WHY:** Averaging or overriding outliers buries critical technical risk signals that the Product Owner needs to see, inflating the cone of uncertainty; teams must time-box outlier explanations and re-vote until convergence or explicitly trim outliers per pre-agreed rules
- **PROOF:** Scrum estimation scenario with an unresolved 2-point vs 20-point split caused by senior/dissenting members foreseeing hidden technical complications ([source](https://pm.stackexchange.com/questions/8410/how-should-a-team-handle-disagreements-about-story-point-estimates-in-scrum))

### `ORG-094` — estimation_ownership_delegation (`PRIMARY`)
- **DON'T:** DO NOT allow non-technical project managers to estimate engineering tasks on behalf of the developers who will execute them
- **WHEN:** Managing software teams led by non-developer PMs or managers under Agile delivery schedules
- **WHY:** Non-practitioners lack the implementation knowledge required to foresee technical work, guaranteeing inaccurate numbers, while engineers excluded from estimation feel zero psychological ownership or commitment toward the resulting targets and deadlines
- **PROOF:** Agile task-ownership rule showing non-developer PM estimates suffer dual failure: technical inaccuracy and zero developer deadline buy-in ([source](https://pm.stackexchange.com/questions/25756/task-estimation-for-pms-who-are-not-developers))

### `ORG-098` — stakeholder_date_anchoring (`PRIMARY`)
- **DON'T:** DO NOT communicate uncertain project estimates to clients or stakeholders as exact single-day calendar dates without probability-weighted ranges
- **WHEN:** Presenting initial effort or delivery timelines to clients and executives for novel, incompletely specified software work
- **WHY:** Spurious precision anchors non-technical stakeholders to treat an expert's approximation as a hard contractual deadline, converting a normal two-week variance into a perceived breach of trust, whereas explicit likelihood windows keep slips inside pre-agreed bounds
- **PROOF:** Client-anchoring case contrasting exact date 'November 6th' (triggering outrage on slip to Nov 20) vs 'Oct–Nov, 75% first week of Nov' range framing ([source](https://pm.stackexchange.com/questions/12403/why-are-estimates-treated-like-deadlines))

### `ORG-118` — interview_candidate_qa (`PRIMARY`)
- **DON'T:** DO NOT skip or rush the candidate Q&A block at the end of an engineering interview even when you are exhausted after 30 minutes of cross-examination.
- **WHEN:** Reaching the final Q&A portion of an engineering or management interview after sustained technical or behavioral cross-examination.
- **WHY:** Bailing out of end-of-interview questions forfeits your only opportunity to steer the conversation, establish personal connection with the interviewer, and demonstrate engagement—frequently costing candidates the final offer decision.
- **PROOF:** Doug Howard (EM who interviewed over 100 engineers, Leadership Training for Engineering Managers) notes that most candidates waste the end-of-interview Q&A because they are exhausted from 30 minutes of questioning and just want to leave, even though the questions asked often dictate whether you get an offer. ([source](https://www.youtube.com/watch?v=MV4Cy9V2guc))

### `ORG-119` — interview_bidirectional_vetting (`PRIMARY`)
- **DON'T:** DO NOT treat an engineering job interview as a one-way tryout where you only hustle to prove your skills without vetting your future manager and team.
- **WHEN:** Preparing for and conducting interviews with a hiring manager and prospective engineering teammates.
- **WHY:** Operating purely in tryout mode blinds you to mismatched team culture and poor manager fit—since the interview is your only pre-hire window into the people you will work for—while also underperforming the active inquiry interviewers look for.
- **PROOF:** Doug Howard (Leadership Training for Engineering Managers, '8 Questions You MUST ASK in EVERY Interview') warns against treating interviews like a tryout instead of a two-way street to evaluate company culture and whether you would enjoy working for the interviewer. ([source](https://www.youtube.com/watch?v=MV4Cy9V2guc))

### `ORG-124` — reorg_layoff_communication (`PRIMARY`)
- **DON'T:** DO NOT dwell on past events or what was lost when leading an engineering team through layoffs or reorganizations.
- **WHEN:** Leading and re-aligning an engineering team immediately during or after company layoffs or organizational restructurings.
- **WHY:** Focusing backward on what happened keeps surviving engineers anchored in morale loss and uncertainty instead of mobilizing them around forward-looking opportunities, customer impact, and solvable blockers.
- **PROOF:** An eBay Engineering Manager on Aced/Exponent explains that during layoffs or reorgs, a visionary style is critical specifically to inspire the team toward the opportunities in front of them 'rather than looking back of what happened.' ([source](https://www.youtube.com/watch?v=wWPSz7o2RJs))

### `ORG-127` — behavioral_conflict_framing (`PRIMARY`)
- **DON'T:** DO NOT badmouth a former colleague or direct report in an EM interview even when they were legitimately wrong or objectively a poor performer.
- **WHEN:** Answering conflict-resolution and difficult-teammate behavioral questions in an engineering manager interview.
- **WHY:** Interviewers evaluate your conflict process, communication, and ability to drive positive outcomes; speaking negatively about an ex-colleague—even when factually justified—alienates the interviewer and signals immature leadership judgment.
- **PROOF:** Doug Howard (Leadership Training for Engineering Managers, '10 Most Common Questions') explicitly warns candidates answering 'tell me about a time you had to deal with a difficult team member' never to badmouth a former colleague, even if they were legitimately wrong or a poor performer. ([source](https://www.youtube.com/watch?v=WKwsEkMLPLM))

### `ORG-130` — conflict_resolution_storytelling (`PRIMARY`)
- **DON'T:** DO NOT dwell on the negative details of a team conflict without pivoting to the specific steps taken and the growth achieved by both you and the report.
- **WHEN:** Structuring behavioral answers about interpersonal friction or performance issues in engineering management interviews.
- **WHY:** Over-indexing on the interpersonal drama crowds out the three signals hiring managers score—your resolution process, your communication mechanics, and your ability to convert conflict into a constructive outcome with mutual growth.
- **PROOF:** Doug Howard (Leadership Training for Engineering Managers) instructs candidates not to dwell on the negative side of a difficult-teammate situation, and instead briefly state the situation, detail communication steps, and emphasize the solution and growth for both the manager and team member. ([source](https://www.youtube.com/watch?v=WKwsEkMLPLM))

### `ORG-136` — consultant_business_context (`PRIMARY`)
- **DON'T:** DO NOT isolate hired technical consultants from your underlying business model and industry context during onboarding.
- **WHEN:** When onboarding external technical consultants or fractional engineers onto product work that touches core customer or revenue flows.
- **WHY:** Withholding business and industry context reduces consultants to mechanical spec-checkers who cannot make informed architectural trade-offs aligned with how the company actually makes money.
- **PROOF:** HN veteran mgkimsal in the Digg hiring mistakes thread, contrasting clients who help consultants dive deep into the business and industry against those who block it. ([source](https://news.ycombinator.com/item?id=3323363))

### `ORG-138` — brand_brief_sequencing (`PRIMARY`)
- **DON'T:** DO NOT start a branding or design-contractor brief by picking colors and symbols before locking down company adjectives and attributes.
- **WHEN:** When kicking off a brand-identity engagement with a freelance strategist, studio, or automated branding workflow before launch.
- **WHY:** Jumping straight to visual tokens like logos and palettes produces arbitrary aesthetics untethered from what the company wants to stand for, forcing costly creative restarts later.
- **PROOF:** HN veteran habosa (engineer married to a former top-agency brand strategist) on 'Launch HN: Parade (YC S20)', praising starting with adjectives and attributes over colors and symbols. ([source](https://news.ycombinator.com/item?id=29382127))

### `ORG-144` — technical_interview_governance (`PRIMARY`)
- **DON'T:** DO NOT reject an engineering candidate solely because a single junior interviewer disliked them without a second or senior vote.
- **WHEN:** When calibrating veto power across mixed-seniority engineering interviewers on a hiring panel.
- **WHY:** Granting unilateral single-person veto power to junior interviewers makes the funnel overly aggressive and discards strong candidates due to a single uncalibrated evaluator's personal friction or misjudgment.
- **PROOF:** Joel Spolsky in "The Guerrilla Guide to Interviewing (version 3.0)", noting that while any senior person can reject a candidate, rejecting solely because "one junior person didn't like them" is too aggressive. ([source](https://www.joelonsoftware.com/2006/10/25/the-guerrilla-guide-to-interviewing-version-30/))

### `ORG-145` — technical_interview_format (`PRIMARY`)
- **DON'T:** NEVER interview multiple candidates simultaneously or conduct technical interviews outside a closed-door room equipped with a whiteboard.
- **WHEN:** When scheduling and setting up physical spaces for in-person software engineering interviews.
- **WHY:** Group interviews distort individual signal and are unfair to candidates, while open spaces without a closable door and whiteboard prevent focused 1-on-1 problem-solving and candid technical evaluation.
- **PROOF:** Joel Spolsky in "The Guerrilla Guide to Interviewing (version 3.0)", specifying that each session must be strictly 1-on-1 in a room with a door that closes and a whiteboard. ([source](https://www.joelonsoftware.com/2006/10/25/the-guerrilla-guide-to-interviewing-version-30/))

### `ORG-147` — hiring_bar_calibration (`PRIMARY`)
- **DON'T:** NEVER submit a "Hire, but not for my team" verdict on an interview debrief; convert it directly into No Hire.
- **WHEN:** When an interviewer feels a candidate is weak for their own team but suggests placing them on another team.
- **WHY:** Passing a sub-bar candidate to a sibling team insults both the candidate and the other team, trading short-term discomfort in saying no for long-term organizational drag, bugs, and painful performance termination.
- **PROOF:** Joel Spolsky in "The Guerrilla Guide to Interviewing (version 3.0)", explaining that "Hire, but not for my team" implies the other team are "losers" and trades short-term pain for long-term pain. ([source](https://www.joelonsoftware.com/2006/10/25/the-guerrilla-guide-to-interviewing-version-30/))

### `ORG-149` — hiring_bar_calibration (`PRIMARY`)
- **DON'T:** NEVER lower your hiring standards inside an interview out of fear that rejecting too many candidates will leave headcount unfilled.
- **WHEN:** When hiring in a tight market or under pressure to fill urgent open engineering roles.
- **WHY:** Worrying about recruiting funnel volume during the evaluation biases interviewers into accepting mediocre "maybes," locking in permanent talent dilution to solve temporary staffing anxiety.
- **PROOF:** Joel Spolsky in "The Guerrilla Guide to Interviewing (version 3.0)", advising interviewers to pretend "900 more people [are] lined up outside the door" during every interview regardless of sourcing difficulty. ([source](https://www.joelonsoftware.com/2006/10/25/the-guerrilla-guide-to-interviewing-version-30/))

### `ORG-150` — technical_interview_evaluation (`PRIMARY`)
- **DON'T:** DO NOT spend 1-hour technical interviews evaluating "airport test" likability or testing whether candidates memorized specific APIs like ATL or COM.
- **WHEN:** When choosing what questions and signals to prioritize inside a time-boxed engineering interview.
- **WHY:** A single hour leaves no margin for non-predictive signals; optimizing for pleasant chat or easily faked framework trivia lets plausible candidates pass while failing to screen for "Smart and Gets Things Done."
- **PROOF:** Joel Spolsky in "The Guerrilla Guide to Interviewing (version 3.0)", warning interviewers not to waste limited time on whether someone is "pleasant to be stuck in an airport with" or knows ATL/COM trivia. ([source](https://www.joelonsoftware.com/2006/10/25/the-guerrilla-guide-to-interviewing-version-30/))

### `ORG-151` — technical_interview_evaluation (`PRIMARY`)
- **DON'T:** NEVER hire candidates who exhibit high theoretical abstraction ("Smart") without demonstrated practicality and drive to ship on schedule ("Gets Things Done").
- **WHEN:** When evaluating articulate, academically credentialed candidates (such as PhDs from large companies) during engineering interviews.
- **WHY:** Engineers who are smart without shipping bias waste beta-launch days debating esoteric abstractions (like Java introspection vs. COM type libraries) or writing theoretical whitepapers instead of delivering working software on time.
- **PROOF:** Joel Spolsky in "The Guerrilla Guide to Interviewing (version 3.0)", describing "Smart, but not useful" engineers who argue spreadsheets are programming languages or debate type libraries on beta ship day. ([source](https://www.joelonsoftware.com/2006/10/25/the-guerrilla-guide-to-interviewing-version-30/))

### `ORG-156` — engineering_incentives_management (`PRIMARY`)
- **DON'T:** NEVER grant promotion credit or organizational recognition for initiating a migration before it reaches 100% completion and legacy deprecation.
- **WHEN:** When structuring performance incentives, recognition, and project milestones for multi-team technical migrations.
- **WHY:** Rewarding launches rather than deprecation creates a perverse incentive to spin up shiny new platforms and abandon them at 80%, saddling the company with two parallel systems and permanent technical debt.
- **PROOF:** Will Larson in "Migrations: the sole scalable fix to tech debt", warning that starting without finishing incurs significant tech debt and "recognition should be reserved for its successful completion." ([source](https://lethain.com/migrations/))

### `ORG-158` — engineering_org_sizing (`PRIMARY`)
- **DON'T:** DO NOT assign a manager-of-managers fewer than four or more than six reporting managers in steady state.
- **WHEN:** When structuring middle-management layers or transitioning engineering managers into supporting other managers.
- **WHY:** Supporting fewer than four managers in steady state leaves leaders underutilized and tempted to meddle in daily operations or invent unnecessary work, whereas exceeding six managers strips away time to coach, align stakeholders, and invest in the org.
- **PROOF:** Will Larson in "Sizing engineering teams", specifying an optimal span of 4-6 managers and noting that <4 in steady state causes underutilization and operational meddling. ([source](https://lethain.com/sizing-engineering-teams/))

### `ORG-165` — engineering_career_ladders (`PRIMARY`)
- **DON'T:** DO NOT structure or message the move from senior individual contributor to engineering manager as a promotion.
- **WHEN:** When designing engineering career ladders or advising senior engineers seeking growth beyond solving repeated technical problems.
- **WHY:** Treating management as a promotion—rather than a lateral move onto a parallel track where you start back at junior level—pushes people who hate managing into leadership for progression or ego, leaving reports managed by someone miserable and starving the senior IC pool of elder mentors.
- **PROOF:** Charity Majors and Sarah Mei in 'The Engineer/Manager Pendulum' call 'management is a promotion' an insidious myth, emphasizing it is a lateral move onto a parallel track back at junior level. ([source](https://charity.wtf/2017/05/11/the-engineer-manager-pendulum/))

### `ORG-168` — new_manager_task_delegation (`PRIMARY`)
- **DON'T:** DO NOT cling to challenging hands-on coding assignments after transitioning into an engineering manager role.
- **WHEN:** When a newly transitioned engineering manager allocates complex or high-visibility technical work across their team.
- **WHY:** Hoarding tough technical tasks to chase the dopamine hit of fixing things blocks engineers from getting the stretch assignments needed to level up, makes the manager unavailable for interruptions, and stalls the manager's own growth at a junior-level craft.
- **PROOF:** Charity Majors in 'The Engineer/Manager Pendulum' instructs new managers not to cling to former IC glory and to deliberately hand off challenging assignments so engineers grow. ([source](https://charity.wtf/2017/05/11/the-engineer-manager-pendulum/))

### `ORG-169` — engineering_management_motivation (`PRIMARY`)
- **DON'T:** DO NOT enter or stay in engineering management to feed your ego or while refusing to admit you are bad at the job early on.
- **WHEN:** When deciding whether to become a manager or self-assessing during the first months or years in a management role.
- **WHY:** Management is a full change of profession where new practitioners are incompetent at key skills for a long time; refusing to confront that discomfort or managing for ego produces a miserable, resentful manager who should still be writing code and harms everyone reporting to them.
- **PROOF:** Charity Majors in 'The Engineer/Manager Pendulum' warns that new managers are bad at management for a long time and managing for ego produces miserable, resentful managers. ([source](https://charity.wtf/2017/05/11/the-engineer-manager-pendulum/))

### `ORG-171` — engineering_conflict_management (`PRIMARY`)
- **DON'T:** DO NOT avoid straightforward conflict or uncomfortable conversations with engineers who are irritated, resentful, or hostile.
- **WHEN:** When managing interpersonal friction, alignment disputes, or strained working relationships within an engineering team.
- **WHY:** Ducking uncomfortable conversations lets resentment fester into unspoken, passive, or political dysfunction that is far worse than direct conflict and prevents a manager from still getting good work out of strained team members.
- **PROOF:** Charity Majors in 'The Engineer/Manager Pendulum [part 2]' emphasizes managers learn to yearn for straightforward conflict because every alternative is worse when getting good work out of resentful people. ([source](https://charity.wtf/2017/05/11/the-engineer-manager-pendulum/))

### `ORG-174` — counteroffer_career_standing (`PRIMARY`)
- **DON'T:** DO NOT stay on a counteroffer for a promised promotion or expanded scope while continuing to report to the manager you threatened to leave.
- **WHEN:** When you previously got passed over for advancement because you were too useful in your current seat and now receive a sudden promotional counteroffer.
- **WHY:** Working alongside a boss you effectively threatened to quit on permanently alters trust; senior leaders view you as less dedicated to company goals, pass on you for future promotions, and often treat the promised role merely as a temporary pacifier.
- **PROOF:** Brian (A Life After Layoff) documents cases where employees previously locked in roles by managers who didn't want to lose them accept counteroffer promotion promises, only to be passed over by senior leaders who question their dedication. ([source](https://www.youtube.com/watch?v=HqnMQOZnl6E))

### `ORG-175` — salary_renegotiation_delivery (`PRIMARY`)
- **DON'T:** NEVER soften a salary renegotiation request with apologetic hedging or immediate fallback concessions such as saying lower pay is also okay.
- **WHEN:** When you previously lowballed your salary expectation or agreed to a lower figure earlier in the interview loop and now ask to revise your target upward.
- **WHY:** Negotiating against yourself signals low confidence in your market value and hands the hiring manager an immediate, frictionless excuse to decline your increase and hold you to the lower anchor.
- **PROOF:** Madeline Mann (Self Made Millennial, HR hiring insider) warns against candidates saying 'Sorry, is there any way... But if not, that's okay, we could also do less' when attempting to raise a previously stated target salary. ([source](https://www.youtube.com/watch?v=JtlcMy3PnbU))

### `ORG-176` — competing_offer_leverage (`PRIMARY`)
- **DON'T:** DO NOT hide or delay disclosing competing offers or late-stage interviews from other companies currently interviewing you.
- **WHEN:** When you are simultaneously advancing into late-stage interviews or holding a written offer while still active in another employer's hiring process.
- **WHY:** Withholding competing interest removes urgency and competitive FOMO; revealing active demand or an offer early forces the employer to compete and gives them a concrete reason to raise their compensation package.
- **PROOF:** Madeline Mann (Self Made Millennial) compares employers to children on a playground who suddenly want the 'Tonka truck' once another kid wants it, advising candidates to disclose competing offers as soon as humanly possible. ([source](https://www.youtube.com/watch?v=JtlcMy3PnbU))

### `ORG-177` — salary_renegotiation_framing (`PRIMARY`)
- **DON'T:** DO NOT justify raising a previously stated salary number with personal financial reasons or verbose emotional explanations.
- **WHEN:** When you need to adjust your compensation target upward mid-process without making the employer feel yanked around or arbitrary.
- **WHY:** Personal or wordy justifications trigger suspicion that you are moving goalposts arbitrarily; grounding the revision in objective market salary data and demand observed in parallel interviews preserves high-value credibility.
- **PROOF:** Madeline Mann (Self Made Millennial) cites an example of a candidate who successfully renegotiated upward and still got hired by framing the change strictly around market rates observed while interviewing elsewhere. ([source](https://www.youtube.com/watch?v=JtlcMy3PnbU))

### `ORG-179` — hiring_manager_affinity_bias (`PRIMARY`)
- **DON'T:** DO NOT rely solely on superior resume credentials and technical qualifications while neglecting personal rapport with the hiring manager.
- **WHEN:** When competing in a pool of qualified finalists where multiple candidates meet the baseline technical and experience bar.
- **WHY:** Once baseline competence is met, hiring managers frequently override objective qualification rankings to pick the candidate they personally bond with, causing stronger technical resumes without rapport to lose the offer.
- **PROOF:** Ben (Ben Talks Talent) reports that even after bias training, hiring managers routinely pass over more qualified candidates in favor of someone they personally connect with over shared schools, interests, or seeing themselves in the candidate. ([source](https://www.youtube.com/watch?v=P-GoorT5UQE))

### `ORG-050` — group_decision_making (`ENCYC`)
- **DON'T:** NEVER suppress objections or express false agreement in a group decision merely to avoid 'rocking the boat' when assuming others want the proposal.
- **WHEN:** Group or management decision-making where individuals cannot perceive others' private preferences and rely on surface consensus.
- **WHY:** Each member mistakenly believes their own objection contradicts the group's preference, withholds dissent, and even voices support to avoid rocking the boat; the group then collectively commits to a course of action opposed by most or all of its individuals.
- **PROOF:** Jerry B. Harvey (1974), 'The Abilene Paradox: The Management...' analyzing collective agreement breakdowns in groups. ([source](https://en.wikipedia.org/wiki/Abilene_paradox))

### `ORG-051` — group_decision_making (`ENCYC`)
- **DON'T:** NEVER prioritize group cohesiveness and consensus harmony over critical evaluation during collective decisions.
- **WHEN:** Cohesive teams or organizations where members value conformity and minimizing conflict above structured dissent.
- **WHY:** The desire for cohesiveness pressures members to agree at all costs and engage in self-deception—distorting their own views to avoid conflict they sense they cannot escape by speaking out—producing irrational or dysfunctional decisions without critical evaluation.
- **PROOF:** Irving Janis's groupthink research and William H. Whyte Jr. (1952) across management, organizational theory, and political decision-making. ([source](https://en.wikipedia.org/wiki/Groupthink))
