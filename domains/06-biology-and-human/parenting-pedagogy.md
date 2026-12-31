# Parenting & Child Development (`156` constraints)

> Whole-language failures, learned helplessness, fixed-mindset praise & SIDS  
> Pillar: [Biology, Medicine & Human Dynamics](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (52)

### `PED-056` — education_research_statistics (`PRIMARY`)
- **DON'T:** NEVER fit single-level linear or logistic regression models to nested student-within-course datasets expecting a post hoc statistical fix.
- **WHEN:** Analyzing multi-classroom or multi-institutional education datasets where individual students are hierarchically clustered within courses or instructors.
- **WHY:** Single-level regression ignores the nested dependency structure across courses—demonstrated by divergent findings on a 112-course introductory physics dataset compared against hierarchical linear modeling—producing biased parameter estimates and policy implications for which no post hoc correction exists.
- **PROOF:** Modernizing use of regression models in physics education research: a review of hierarchical linear modeling (112 introductory physics courses comparison) ([source](http://arxiv.org/abs/1807.06510v5))

### `PED-061` — edtech_study_sampling (`PRIMARY`)
- **DON'T:** DO NOT report cumulative evaluation participation counts across sequential tool studies as independent participant sample sizes.
- **WHEN:** Synthesizing multi-stage formative evaluations of educational software components where the same cohort participates across iterations.
- **WHY:** In MetaSEE's evaluations (16 framework, 15 feature-model, 9 UML, and 14 platform participations), the same 12 developers took part in the first two studies; treating participation totals as independent subjects conceals repeated-measures dependence and artificially inflates credibility.
- **PROOF:** Designing Collaborative Virtual Environments for Software Engineering Education (MetaSEE 16/15/9/14 participation overlap audit) ([source](http://arxiv.org/abs/2611.14578v1))

### `PED-062` — usability_measurement_auditing (`PRIMARY`)
- **DON'T:** NEVER publish aggregate System Usability Scale (SUS) means without verifying arithmetic against complete, publicly recoverable item-level response distributions.
- **WHEN:** Reporting quantitative usability benchmarks from small-cohort teacher and student educational technology evaluations.
- **WHY:** A numerical audit of MetaSEE reconstructed a student SUS mean of 67.50 from published item frequencies that contradicted the paper's reported 79.38, while an incomplete teacher item distribution made it impossible to verify or recover the teacher group's true mean at all.
- **PROOF:** Designing Collaborative Virtual Environments for Software Engineering Education (MetaSEE SUS 67.50 vs. 79.38 numerical audit) ([source](http://arxiv.org/abs/2611.14578v1))

### `PED-064` — special_education_medical_accommodations (`PRIMARY`)
- **DON'T:** NEVER maintain a medically fragile student requiring gastrostomy-tube (G-tube) feedings in a school program without a legally compliant G-tube feeding protocol.
- **WHEN:** When a school district places or serves a disabled student who depends on gastrostomy-tube (G-tube) feedings under an IDEA educational program.
- **WHY:** Failing to provide a legally adequate way to administer G-tube feedings denies the student a free appropriate public education (FAPE) in the least restrictive environment under the IDEA, triggering administrative liability, ADA/Section 504 claims, and attorneys' fee exposure.
- **PROOF:** T.B. v. San Diego Unified School District, No. 12-56060 (9th Cir. Nov. 19, 2015) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PED-065` — iep_extended_school_year_continuity (`PRIMARY`)
- **DON'T:** DO NOT assume compliant programming in prior or subsequent school years excuses a FAPE gap during an interim academic year or summer periods.
- **WHEN:** When a school district delivers multi-year special-education services under the IDEA spanning consecutive school years and intervening summers.
- **WHY:** Hearing officers and federal courts adjudicate FAPE compliance independently for each school year and summer period; delivering FAPE in 2002–2003 and 2004–2005 does not cure or insulate a district's failure to provide FAPE during 2003–2004 or two intervening summers.
- **PROOF:** Brennan v. Regional School District No. 1 Board of Education, 531 F. Supp. 2d 245 (D. Conn. 2008) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PED-066` — after_school_custody_dismissal (`PRIMARY`)
- **DON'T:** NEVER run an elementary after-school homework program with a sign-in-only sheet that allows young children to come and go freely or self-dismiss without adult pickup verification.
- **WHEN:** When supervising elementary-aged children (such as second graders) in a community-center after-school program operating into evening dusk (4:00–5:30 p.m.) near roadways.
- **WHY:** A passive sign-in log without checkout or adult-release controls creates an illusion of custodial care while allowing young children to exit unaccompanied or rely informally on older siblings, directly exposing them to fatal pedestrian-vehicle collisions after leaving the building.
- **PROOF:** Nawuoh v. Venice Ashby Community Center (E.D. Pa. July 20, 2011), arising from the Dec. 6, 2007 fatal vehicle strike of second-grader Emerson Nawuoh ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PED-067` — iep_surrogate_parent_advocacy (`PRIMARY`)
- **DON'T:** DO NOT rely exclusively on school district administrators during IEP development to represent a disabled child's interests without independent parent or surrogate-parent advocacy.
- **WHEN:** When an IEP team formulates an Individualized Educational Program for a handicapped child under federal special-education funding mandates amid competing district budget demands.
- **WHY:** IEP team interests are structurally non-identical: school administrators must weigh district-wide economic impacts and resource demands across all students, creating fiscal pressure against individualized services unless an independent parent or surrogate parent advocates solely for the child's best interests.
- **PROOF:** Oklahoma Attorney General Opinion No. (1979) (Apr. 30, 1979), analyzing IEP conflicts under P.L. 94-142 (20 U.S.C. § 1401 et seq.) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PED-068` — school_violence_legal_remedies (`PRIMARY`)
- **DON'T:** DO NOT plead a wrongful-death school-shooting lawsuit against a public school district solely under federal Section 1983 affirmative-protection theories and state tort law while omitting state-constitutional claims.
- **WHEN:** When seeking damages after a non-student assailant fatally shoots a student inside a public school in a state with statutory school-district tort immunity (such as Texas).
- **WHY:** Federal courts recognize no Fourteenth Amendment right not to be placed in danger of deadly violence at school or general right to affirmative school protection under § 1983, while state immunity statutes bar tort claims—leaving plaintiffs with zero damage remedy when state-constitutional claims are omitted.
- **PROOF:** Johnson v. Dallas Independent School District, No. 93-1214 (5th Cir. Nov. 16, 1994) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PED-069` — idea_pendency_placement_funding (`PRIMARY`)
- **DON'T:** DO NOT terminate public funding for a disabled child's pendency placement via an adverse administrative pendency order before the underlying IDEA due process complaint is finally adjudicated.
- **WHEN:** When parents of a disabled student (such as a child with a serious brain injury) file an IDEA due process complaint disputing appropriate placement and seek stay-put pendency funding.
- **WHY:** Under IDEA pendency jurisprudence, a school district cannot cut off funding for the child's established pendency placement while the appropriateness dispute is pending; an adverse pendency order is subject to a federal preliminary injunction vacating it and ordering continued public funding through final adjudication.
- **PROOF:** Navarro Carrilo v. New York City Department of Education (June 13, 2019), granting preliminary injunction funding M.G.'s pendency placement at iBrain ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PED-070` — special_education_disability_evaluation (`PRIMARY`)
- **DON'T:** DO NOT omit a formal Specific Learning Disability (SLD) evaluation for a struggling student or assume a favorable administrative Hearing Officer decision shields the IEP on appeal.
- **WHEN:** When a student displays indicators of a specific learning disability and a school district defends its evaluation and FAPE compliance under the IDEA.
- **WHY:** Failing to evaluate the child for a specific learning disability violates the IDEA and constitutes a denial of FAPE; on judicial review, the district court will reverse a Hearing Officer's erroneous ruling for the school board, grant summary judgment to the parents, and invite statutory attorneys' fees petitions under 20 U.S.C. § 1415(i)(3)(B).
- **PROOF:** D.B. v. Bedford County School Board, 708 F. Supp. 2d 564 (W.D. Va. 2010) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PED-071` — idea_judicial_review_record_discipline (`PRIMARY`)
- **DON'T:** DO NOT attempt to inject unsubmitted additional evidence or late supplemental exhibits into federal IDEA summary judgment briefing without proper procedural grounds.
- **WHEN:** When parents appeal an IDEA due process Hearing Officer decision to federal district court and litigate cross-motions for summary judgment.
- **WHY:** District courts confine summary judgment review to the properly constituted administrative record and authorized submissions; late or procedurally improper additional evidence and supplemental exhibits are vulnerable to motions to strike and denial of leave to file.
- **PROOF:** D.B. v. Bedford County School Board, 708 F. Supp. 2d 564 (W.D. Va. 2010), granting Defendant's motion to strike Plaintiffs' additional evidence and denying leave to file supplemental exhibits ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PED-072` — idea_parent_cooperation_reimbursement (`PRIMARY`)
- **DON'T:** NEVER obstruct or stall a school system's IEP development process before unilaterally placing a disabled child in a private school if seeking IDEA reimbursement or compensatory education.
- **WHEN:** When parents participate in formulating an IDEA Individualized Education Program (IEP) and subsequently place the child unilaterally in a private school seeking public reimbursement.
- **WHY:** If parental obstruction causes the school district's proposed IEP to remain incomplete, courts examine extrinsic evidence to find that the district would have provided a satisfactory IEP had the process run its course, forfeiting both private-placement tuition reimbursement and compensatory education benefits.
- **PROOF:** C.G. ex rel. A.S. v. Five Town Community School District, 513 F.3d 279 (1st Cir. 2008) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PED-073` — idea_litigation_mootness_transfer (`PRIMARY`)
- **DON'T:** DO NOT transfer a disabled child to a new school district and agree to a new IEP while an appeal over the prior district's IEP is pending if you require a live appellate ruling on that IEP.
- **WHEN:** When parents appeal an administrative special-education board and district court ruling challenging a prior school year's IEP to a federal court of appeals.
- **WHY:** Enrolling the student in a different school district and consenting to a new IEP for the upcoming year extinguishes any live controversy over the former district's prospective program, rendering the appeal moot and forcing the appellate court to vacate the lower order.
- **PROOF:** Brown v. Bartholomew Consolidated School Corp., 442 F.3d 588 (7th Cir. 2006) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PED-074` — foster_care_peer_abuse_liability (`PRIMARY`)
- **DON'T:** NEVER leave minor children held involuntarily in state foster-care custody exposed to a known risk of child-on-child sexual abuse without protective separation or supervision.
- **WHEN:** When state child-welfare employees oversee minor children placed involuntarily in foster-care custody and know of a substantial risk of child-on-child sexual abuse.
- **WHY:** Involuntary state custody triggers a Fourteenth Amendment substantive due process duty to protect the children's physical safety; deliberate indifference to a known substantial risk of peer sexual abuse violates clearly established constitutional rights, stripping caseworkers of qualified immunity in individual-capacity § 1983 suits.
- **PROOF:** H.A.L. ex rel. Lewis v. Foltz, 551 F.3d 1227 (11th Cir. 2008) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PED-075` — child_neglect_mens_rea_causation (`PRIMARY`)
- **DON'T:** DO NOT equate generalized household filth or un-vacuumed carpets with criminal recklessness or an affirmative causal act in a child medication-ingestion fatality without proof of how the pill became accessible.
- **WHEN:** When prosecuting or adjudicating caregiver criminal liability after a crawling child ingests a fatal prescription pill in a dirty home where pills were stored in a child-proof vial on a high closet shelf.
- **WHY:** Speculating that a stray pill fell onto an un-vacuumed carpet does not prove an affirmative harmful act or criminal recklessness; relying on deplorable kitchen, bathroom, or carpet conditions without causal evidence connecting housekeeping to pill access results in vacatur of the conviction.
- **PROOF:** People v. Murphy, No. 331620 (Mich. Ct. App. Sept. 19, 2017) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PED-076` — idea_annual_iep_renewal (`PRIMARY`)
- **DON'T:** DO NOT skip creating an Individualized Education Program (IEP) for a new school year on the basis that the district already offered a valid IEP for the preceding school year.
- **WHEN:** When a school district satisfies its IDEA obligation by offering an IEP for one academic year (e.g., 2010–2011) and enters the subsequent school year (e.g., 2011–2012).
- **WHY:** The IDEA imposes a distinct annual duty to have a current IEP in place; even when a court confirms the district satisfied its obligations by offering a valid IEP for the prior year, failing to create an IEP for the new school year violates the IDEA.
- **PROOF:** District of Columbia v. Vinyard, No. 12-1604 (D.D.C. Sept. 22, 2013) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PED-077` — daycare_pickup_highway_tort_duty (`PRIMARY`)
- **DON'T:** DO NOT base a highway collision negligence claim against an in-home daycare on children gathering near its driveway.
- **WHEN:** When litigating or assessing daycare third-party tort liability for a pickup-hour motor vehicle crash on an adjacent public road.
- **WHY:** Under Minnesota appellate precedent, a licensed in-home daycare operator owes no legal duty to passing motorists on an adjacent county highway to prevent daycare children from gathering on or near the driveway, even if a parent driving to pick up children claims the children distracted her before colliding with another vehicle; summary judgment for the daycare operator will be affirmed.
- **PROOF:** Kuhl v. Heinen, 672 N.W.2d 590 (Minn. Ct. App. 2003) — summary judgment affirmed for licensed in-home daycare operator Elenore Torborg after a 5:00 p.m. SUV-motorcycle collision on County Road 71. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PED-078` — daycare_unwitnessed_injury_liability (`PRIMARY`)
- **DON'T:** NEVER assume a daycare or primary caregiver escapes negligence liability for a child's head injury solely due to lacking eyewitnesses.
- **WHEN:** When defending a childcare center or evaluating supervision liability for an unwitnessed traumatic head injury noticed at pickup.
- **WHY:** A factfinder can hold a daycare center and primary caregiver liable for negligence as a substantial factor in causing traumatic head injuries even without eyewitnesses or medical proof of exact timing and mechanism, where circumstantial baseline-versus-pickup evidence—such as the child's head being fine at drop-off, red and wet at pickup, and the caregiver acting 'nervous or weird'—outweighs a defense theory of prior at-home injury.
- **PROOF:** Spath v. Storybook Child Care, Inc. (N.Y. App. Div. Mar. 25, 2016) — affirmed Monroe County bench-trial liability order against Storybook Child Care, Inc. and caregiver Michael Ross despite zero eyewitnesses and undetermined medical timing or mechanism. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PED-113` — infant_safe_sleep_environment (`PRIMARY`)
- **DON'T:** DO NOT place pillows, cot bumpers, soft toys, or loose blankets inside an infant's cot or sleep space.
- **WHEN:** When setting up an infant's crib or cot during the first year of life, even when aiming for decorative nursery aesthetics.
- **WHY:** Soft objects, bumpers, and loose fabric obstruct airflow around the infant's face and trap heat, directly increasing the risk of accidental suffocation, overheating, and SIDS.
- **PROOF:** Little Health Matters doctor in 'Toddler Won't Stay in Bed? Here's What Actually Works' warns against aesthetic nursery bedding and clutter inside the cot. ([source](https://www.youtube.com/watch?v=8QUqtJWuw74))

### `PED-114` — infant_safe_sleep_positioning (`PRIMARY`)
- **DON'T:** NEVER place a baby on their stomach or side to sleep instead of flat on their back on a firm mattress.
- **WHEN:** When putting an infant down for naps or overnight sleep in their cot or bassinet.
- **WHY:** Non-supine sleep positions bypass the primary protective factor against SIDS, compromising infant airway patency and increasing fatal sleep-related mortality risk.
- **PROOF:** Little Health Matters doctor in 'Toddler Won't Stay in Bed? Here's What Actually Works' identifies back-sleeping on a firm flat surface as the single best SIDS risk reducer. ([source](https://www.youtube.com/watch?v=8QUqtJWuw74))

### `PED-115` — infant_swaddle_transition (`PRIMARY`)
- **DON'T:** NEVER continue swaddling a baby once they show signs of starting to roll over; transition to a sleeveless sleep sack.
- **WHEN:** When a young infant begins attempting or achieving rolling movements in their sleep space.
- **WHY:** Swaddling pins the infant's arms so they cannot push up, reposition their head, or roll back over if they flip prone, creating an acute suffocation hazard.
- **PROOF:** Little Health Matters doctor in 'Toddler Won't Stay in Bed? Here's What Actually Works' specifies dropping the swaddle as soon as rolling begins so the baby has free arms. ([source](https://www.youtube.com/watch?v=8QUqtJWuw74))

### `PED-116` — infant_sleep_thermoregulation (`PRIMARY`)
- **DON'T:** DO NOT allow nursery temperature to overheat (target ~20°C) or dress a baby in heavy/tight layers that cause sweating or flushing.
- **WHEN:** When dressing an infant for sleep in a swaddle or sleep sack or setting nursery room climate.
- **WHY:** Excessive insulation or overly tight wrapping traps body heat and causes overheating, which is a direct physiological risk factor for SIDS.
- **PROOF:** Little Health Matters doctor in 'Toddler Won't Stay in Bed? Here's What Actually Works' cites ~20°C as ideal and instructs stripping a layer immediately if the baby feels sweaty or flushed. ([source](https://www.youtube.com/watch?v=8QUqtJWuw74))

### `PED-117` — infant_room_sharing_safety (`PRIMARY`)
- **DON'T:** DO NOT place a baby to sleep in a separate room from caregivers during the first 6 months of life.
- **WHEN:** During the first 6 months postpartum when deciding where the infant's cot is placed overnight.
- **WHY:** Room-sharing in a separate cot allows caregivers to detect distress and breathing changes rapidly; premature room separation removes this protective monitoring buffer against SIDS.
- **PROOF:** Little Health Matters doctor in 'Toddler Won't Stay in Bed? Here's What Actually Works' mandates sharing a room (in their own cot) for the first 6 months for safety. ([source](https://www.youtube.com/watch?v=8QUqtJWuw74))

### `PED-120` — infant_night_feeding_schedule (`PRIMARY`)
- **DON'T:** DO NOT drop night feeds abruptly before 6 to 9 months or skip tapering volume first and frequency second.
- **WHEN:** When feeding a newborn (who needs feeds every 2-3 hours) or weaning night bottles once an infant reaches 6-9 months.
- **WHY:** Newborns have tiny stomachs requiring round-the-clock calories for growth and brain wiring; cutting feeds prematurely or cold-turkey leaves genuine nutritional and caloric hunger unmet.
- **PROOF:** Little Health Matters doctor in 'Toddler Won't Stay in Bed? Here's What Actually Works' advises waiting for 6-9 month readiness cues (good day feeds, growth, self-settling) and tapering gradually. ([source](https://www.youtube.com/watch?v=8QUqtJWuw74))

### `PED-122` — pediatric_sleep_medical_red_flags (`PRIMARY`)
- **DON'T:** DO NOT dismiss persistent loud snoring, breathing pauses, choking sounds, constant vomiting, or poor weight gain as behavioral sleep trouble.
- **WHEN:** When behavioral sleep consistency fails and the infant or toddler shows noisy breathing, pauses, or feeding distress overnight.
- **WHY:** Treating pediatric sleep apnea, airway obstruction, or pathological reflux as behavioral resistance delays airway and GI treatment while leaving chronic sleep fragmentation and growth failure unaddressed.
- **PROOF:** Little Health Matters doctor in 'Toddler Won't Stay in Bed? Here's What Actually Works' flags snoring, apnea pauses, choking, and ongoing reflux as medical red flags requiring doctor review. ([source](https://www.youtube.com/watch?v=8QUqtJWuw74))

### `PED-126` — infant_cranial_symmetry_prevention (`PRIMARY`)
- **DON'T:** DO NOT lay a young infant on their back with their head facing the exact same side at every sleep session.
- **WHEN:** When placing a young infant with soft, malleable skull bones onto their back for sleep in a crib.
- **WHY:** Habitually orienting the baby's head toward the same side concentrates constant gravitational pressure on one cranial region, producing positional plagiocephaly (flat head spots).
- **PROOF:** Dr. Jacqueline Winkelmann (Fathercraft Reviews) notes Back-to-Sleep increases flat heads unless parents alternate which direction the baby faces in the crib and encourage supervised tummy time. ([source](https://www.youtube.com/watch?v=Fn50djM7wI4))

### `PED-127` — infant_bed_sharing_prevention (`PRIMARY`)
- **DON'T:** NEVER bed-share with a young infant; strictly follow the AAP ABCs of safe sleep (Alone, on Back, in own Crib).
- **WHEN:** During nighttime or daytime infant sleep, especially when caregiver exhaustion tempts bringing the baby into an adult bed.
- **WHY:** Adult beds introduce soft mattresses, bedding, pillows, and caregiver overlay hazards that violate core AAP safe-sleep safeguards and sharply elevate suffocation and SIDS risk.
- **PROOF:** Dr. Jacqueline Winkelmann (Fathercraft Reviews) specifies the ABCs: Alone, on their Back, in their own Crib with firm mattress and no pillows, blankets, stuffed animals, or bed-sharing. ([source](https://www.youtube.com/watch?v=Fn50djM7wI4))

### `PED-132` — infant_safe_sleep_surfaces (`PRIMARY`)
- **DON'T:** NEVER sleep with an infant on a sofa, soft armchair, cushion, bean bag, water bed, saggy mattress, or lambswool underlay.
- **WHEN:** When settling down for planned or accidental sleep while holding or lying beside an infant under 12 months old.
- **WHY:** Soft, yielding, or contoured surfaces let the infant's face sink into fabric or wedge against cushions and adult bodies, causing rapid overheating, airway obstruction, and suffocation—driving sleep-related infant death risk up to 67 times higher on couches, armchairs, and cushions.
- **PROOF:** Emma Hubbard ('7 Essential Tips to Make Co-Sleeping Safer') citing safe-sleep mortality data showing sleep-related infant death risk is up to 67 times higher when infants sleep with someone on a couch, soft armchair, or cushion. ([source](https://www.youtube.com/watch?v=QapnU6Zz-48))

### `PED-133` — co_sleeping_entrapment_prevention (`PRIMARY`)
- **DON'T:** DO NOT leave a co-sleeping mattress flush against a wall or furniture, and NEVER place pillows along the bed edge as roll barriers.
- **WHEN:** When configuring an adult bed or floor mattress for co-sleeping with an infant to prevent falls.
- **WHY:** Gaps between a mattress and wall or furniture create lethal wedging and entrapment zones, while edge pillows trap heat and obstruct the baby's airway, raising overheating (a SIDS risk factor) and suffocation risks; placing the mattress directly on the floor reduces fall injury instead.
- **PROOF:** Emma Hubbard ('7 Essential Tips to Make Co-Sleeping Safer') warning against mattress-to-wall/furniture entrapment and edge roll-barrier pillows, recommending placing the mattress directly on the floor to mitigate fall risk instead. ([source](https://www.youtube.com/watch?v=QapnU6Zz-48))

### `PED-134` — co_sleeping_positioning (`PRIMARY`)
- **DON'T:** NEVER position a bed-sharing infant in the middle between two caregivers instead of to the outer side of one informed caregiver.
- **WHEN:** When two adults share a bed with a sleeping infant during the first 12 months of life.
- **WHY:** Sleeping an infant between two adults increases the likelihood of the baby's head becoming covered, the infant slipping beneath adult bedding, and excess heat accumulation—driving both accidental suffocation and overheating-linked SIDS.
- **PROOF:** Emma Hubbard ('7 Essential Tips to Make Co-Sleeping Safer') detailing head-covering, bedding-slip, and overheating hazards when an infant sleeps between two adults and requiring explicit partner awareness when placing the baby in bed. ([source](https://www.youtube.com/watch?v=QapnU6Zz-48))

### `PED-135` — infant_sleep_environment_clearance (`PRIMARY`)
- **DON'T:** NEVER keep blankets, pillows, loose sheets, doonas, lambswools, or soft toys within reach of a bed-sharing infant.
- **WHEN:** When preparing a shared adult bed for an infant under 12 months old, including during cold weather.
- **WHY:** Loose bedding and soft objects near the infant's sleep space cause accidental head covering, wedging, entrapment, strangulation, and overheating—multiplying sleep-related infant death risk 2 to 5 times whenever adult bedding is present.
- **PROOF:** Emma Hubbard ('7 Essential Tips to Make Co-Sleeping Safer') citing a 2x to 5x increase in sleep-related infant death when adult bedding, doonas, or pillows are used during bed sharing. ([source](https://www.youtube.com/watch?v=QapnU6Zz-48))

### `PED-136` — co_sleeping_thermal_and_mobility_safety (`PRIMARY`)
- **DON'T:** NEVER wrap or swaddle an infant when bed sharing; dress them in an arms-out safe sleeping bag instead of loose blankets.
- **WHEN:** When keeping an infant warm during bed sharing or co-sleeping on a cold night.
- **WHY:** Swaddling restricts the infant's arm movement while sharing an adult sleep surface and compounds thermal insulation from caregiver body heat, elevating overheating, entrapment, and suffocation hazards compared to an arms-out safe sleeping bag.
- **PROOF:** Emma Hubbard ('7 Essential Tips to Make Co-Sleeping Safer') explicitly prohibiting wrapping or swaddling during bed sharing and instructing caregivers to use an arms-out safe sleeping bag on cold nights. ([source](https://www.youtube.com/watch?v=QapnU6Zz-48))

### `PED-137` — high_risk_infant_bed_sharing (`PRIMARY`)
- **DON'T:** NEVER bed share with an infant who is under 4 months old, was born prematurely, or had a low birth weight.
- **WHEN:** When deciding sleep arrangements for newborns, preemies, or small infants even if the mattress and bedding are cleared.
- **WHY:** Younger, premature, and low-birth-weight infants have immature arousal and airway-defense responses; bed sharing increases sleep-related infant death risk 5 to 10 times under 4 months of age and 2 to 5 times for premature or low-birth-weight babies.
- **PROOF:** Emma Hubbard ('7 Essential Tips to Make Co-Sleeping Safer') listing absolute bed-sharing contraindications with mortality multipliers of 5x-10x under 4 months and 2x-5x for premature or low-birth-weight infants. ([source](https://www.youtube.com/watch?v=QapnU6Zz-48))

### `PED-138` — co_sleeping_arousal_and_occupant_limits (`PRIMARY`)
- **DON'T:** NEVER allow an infant to share a bed with a heavily fatigued or medicated caregiver, or with other children or pets.
- **WHEN:** When an adult in the bed is exhausted or has taken arousal-impairing medication, or when siblings or pets sleep on the same mattress.
- **WHY:** Fatigue and sedating medications blunt a caregiver's ability to wake if they roll onto or obstruct the infant, while unpredictable movement from other children or pets raises sleep-related infant death risk 5 to 10 times over parent-only bed-sharing baseline.
- **PROOF:** Emma Hubbard ('7 Essential Tips to Make Co-Sleeping Safer') prohibiting bed sharing with fatigued/medicated caregivers and noting a 5x to 10x higher death risk over parent-infant baseline when sharing a bed with siblings or pets. ([source](https://www.youtube.com/watch?v=QapnU6Zz-48))

### `PED-140` — newborn_infection_control (`PRIMARY`)
- **DON'T:** NEVER allow visitors to hold or cuddle a newborn under 30 days old, and NEVER touch or feed the baby without washing hands or using alcohol hand rub.
- **WHEN:** During the first 30 days at home when relatives visit or caregivers handle and feed the newborn.
- **WHY:** Neonates under 30 days have vulnerable, immature immune systems; visitor cuddling and unwashed caregiver hands directly transmit pathogens that cause severe, detrimental neonatal infections.
- **PROOF:** Consultant neonatologist Dr. Satyaprakash (Yashoda Hospitals) warning parents to stop visitor cuddling of <30-day newborns and wash hands or use alcohol-based hand rub before every touch or feed. ([source](https://www.youtube.com/watch?v=Woqwv2AWn-4))

### `PED-142` — newborn_cord_hygiene (`PRIMARY`)
- **DON'T:** NEVER apply ointments, turmeric, salt, or unprescribed medications to a newborn's umbilical cord stump.
- **WHEN:** During routine umbilical cord care in the first weeks of life before the stump detaches.
- **WHY:** The umbilical cord stump dries and falls off naturally on its own; applying salt, turmeric, ointments, or home remedies traps moisture and introduces bacteria onto open umbilical tissue, inviting neonatal infection.
- **PROOF:** Consultant neonatologist Dr. Satyaprakash (Yashoda Hospitals) explicitly warning parents not to apply ointments, turmeric/home remedies, salt, or medications to the umbilical cord stump. ([source](https://www.youtube.com/watch?v=Woqwv2AWn-4))

### `PED-143` — newborn_skin_and_eye_safety (`PRIMARY`)
- **DON'T:** NEVER apply talcum powder to a newborn's face or kajal (kohl) to a newborn's eyes.
- **WHEN:** During daily grooming or traditional newborn care in the first 30 days of life.
- **WHY:** Applying talcum powder near the face and kajal directly into the eyes introduces foreign particulates and contaminants onto delicate mucosa, inviting eye and respiratory infections.
- **PROOF:** Consultant neonatologist Dr. Satyaprakash (Yashoda Hospitals) banning facial talc powder and eye kajal in newborns under 30 days because both invite infections. ([source](https://www.youtube.com/watch?v=Woqwv2AWn-4))

### `PED-144` — neonatal_red_flag_recognition (`PRIMARY`)
- **DON'T:** DO NOT dismiss subtle newborn discharge danger signs—dull activity, poor feeding, excessive vomiting, high OR low temperature, or breathing difficulty—or skip pediatrician follow-ups.
- **WHEN:** At home after hospital discharge in the first 30 days when a newborn cannot verbalize distress.
- **WHY:** Because newborns cannot speak, systemic illness presents subtly—including hypothermia (decreased temperature) and lethargy rather than just high fever; ignoring these signs or missing weight, length, and head-circumference follow-ups delays urgent hospital intervention.
- **PROOF:** Consultant neonatologist Dr. Satyaprakash (Yashoda Hospitals) noting parents frequently ignore discharge red flags—including both elevated and decreased temperature—and miss pediatric growth/head-circumference checkups. ([source](https://www.youtube.com/watch?v=Woqwv2AWn-4))

### `PED-147` — infant_safe_sleep_surface (`PRIMARY`)
- **DON'T:** DO NOT share a bed or sleep surface with an infant during the first six months of life; use a separate flat sleep surface in the same room.
- **WHEN:** When arranging nighttime sleep and midnight feeding routines for a newborn or infant under six months old.
- **WHY:** Sharing an adult sleep surface with an infant significantly increases the risk of sudden infant death, whereas keeping the baby in the same room on their own flat surface (such as a bedside bassinet) eliminates surface-sharing hazards without harming breastfeeding or bonding.
- **PROOF:** The Doctors Bjorkman (pediatrician and OBGYN) cite AAP guidance and epidemiological data showing sudden infant death rates dropped precipitously when infants slept on separate flat surfaces, recommending room-sharing on separate surfaces for the first 6 months. ([source](https://www.youtube.com/watch?v=oa5y5ApoG2Q))

### `PED-148` — infant_bedsharing_substance_risk (`PRIMARY`)
- **DON'T:** NEVER share a sleep surface with an infant after consuming two or more alcoholic drinks, marijuana, illicit drugs, or sedating substances.
- **WHEN:** When a caregiver who has used alcohol, cannabis, recreational drugs, or sedating medications is tempted to bring an infant into bed.
- **WHY:** Alcohol and sedating substances impair arousal and cause abnormally heavy sleep so parents fail to notice airway obstruction or rollover; combined with parental smoking and two or more drinks, sudden infant death risk jumps 20x to over 100x.
- **PROOF:** The Doctors Bjorkman cite studies in 'Is Bedsharing with Baby Ever Okay' showing that when both caregivers in the bed smoke and have had 2+ drinks, sudden infant death risk increases 20, 50, or more than 100 times. ([source](https://www.youtube.com/watch?v=oa5y5ApoG2Q))

### `PED-149` — infant_bedsharing_tobacco_exposure (`PRIMARY`)
- **DON'T:** DO NOT bedshare with an infant if either parent or caregiver smokes postpartum or if the mother smoked during pregnancy.
- **WHEN:** When deciding sleep arrangements for a newborn in a household where one or both caregivers smoke or smoked during gestation.
- **WHY:** Prenatal and postnatal tobacco exposure compromises infant arousal and respiratory vulnerability, and combining parental smoking with parent-infant surface-sharing sharply multiplies sudden infant death rates.
- **PROOF:** The Doctors Bjorkman explain in their safe-sleep breakdown that maternal smoking during pregnancy or childbirth and postpartum smoking by one or both parents drive sudden infant death rates even higher during bedsharing. ([source](https://www.youtube.com/watch?v=oa5y5ApoG2Q))

### `PED-150` — infant_sleep_mattress_firmness (`PRIMARY`)
- **DON'T:** DO NOT place an infant to sleep on a soft mattress, cushioned topper, or yielding adult bedding surface.
- **WHEN:** When putting an infant down to sleep, including in any unavoidable temporary surface-sharing situation.
- **WHY:** If an infant rolls face-down on a soft mattress, the yielding material pockets around the nose and mouth, obstructing airflow and trapping exhaled air rather than keeping the airway unobstructed.
- **PROOF:** The Doctors Bjorkman warn that mattress firmness is critical because on soft mattresses an infant rolling over face-down creates a potentially fatal suffocation difference compared to a firm, flat surface. ([source](https://www.youtube.com/watch?v=oa5y5ApoG2Q))

### `PED-151` — infant_bedding_airway_obstruction (`PRIMARY`)
- **DON'T:** NEVER leave blankets, pillows, or loose bedding near an infant's head or body on a sleep surface; keep the baby above pillow level.
- **WHEN:** When an exhausted caregiver temporarily shares a bed with an infant and adults are using blankets or pillows on the same bed.
- **WHY:** Loose blankets and pillows can shift over the infant's nose and mouth while adults sleep, causing silent airway obstruction or trapping exhaled carbon dioxide directly in front of the baby's face.
- **PROOF:** The Doctors Bjorkman advise that if bedsharing occurs, blankets and pillows must stay far away from the infant—with parents scrunched down toward the bottom of the bed and the baby positioned above the pillows. ([source](https://www.youtube.com/watch?v=oa5y5ApoG2Q))

### `PED-152` — infant_sleep_entrapment_rebreathing (`PRIMARY`)
- **DON'T:** DO NOT position a sleeping infant next to a wall, headboard, or vertical bed edge where they can roll their face against it.
- **WHEN:** When laying an infant down on a bed or sleep surface that sits flush against a bedroom wall or solid headboard.
- **WHY:** An infant who shifts or rolls their face up against a wall or headboard traps their own exhaled breath in the pocket between face and barrier, causing dangerous carbon dioxide re-breathing.
- **PROOF:** The Doctors Bjorkman specifically warn against placing a baby near a wall or headboard where they could roll their face against it and experience heavy re-breathing of exhaled air. ([source](https://www.youtube.com/watch?v=oa5y5ApoG2Q))

### `PED-153` — infant_back_sleep_positioning (`PRIMARY`)
- **DON'T:** DO NOT place an infant to sleep on their stomach or side; always place them on their back on a flat, dedicated surface.
- **WHEN:** When settling a newborn or young infant for naps or nighttime sleep in a bassinet, crib, or temporary shared bed.
- **WHY:** Prone or side sleeping increases face-down smothering and re-breathing of exhaled gases, whereas supine back-sleeping on a flat surface drove the steep historical drop in sudden infant death rates.
- **PROOF:** The Doctors Bjorkman cite data from the 1990s and early 2000s showing sudden infant death rates dropped precipitously once infants were consistently placed on their backs on a flat surface of their own. ([source](https://www.youtube.com/watch?v=oa5y5ApoG2Q))

### `PED-001` — infant_safety_pediatrics (`ENCYC`)
- **DON'T:** NEVER violently shake an infant or child under five years old, even without blunt impact.
- **WHEN:** Handling, soothing, or caregiving for infants and children younger than five years old.
- **WHY:** Violent shaking—with or without blunt impact—is associated in medical literature with severe internal brain and ocular trauma (subdural hematoma, encephalopathy, retinal hemorrhage) causing long-term neurological harm.
- **PROOF:** Pediatric abusive head trauma (AHT) / shaken baby syndrome literature linking violent shaking to subdural hematoma, encephalopathy, and retinal hemorrhage. ([source](https://en.wikipedia.org/wiki/Shaken_baby_syndrome))

### `PED-002` — infant_sleep_safety (`ENCYC`)
- **DON'T:** NEVER place an infant under one year old on their stomach or side to sleep.
- **WHEN:** Putting any infant under 12 months of age down to sleep, especially during midnight–9:00 a.m. or for infants born before 37 weeks gestation.
- **WHY:** Prone and side sleep positions act as physiological environmental stressors that intersect with an infant's underlying developmental susceptibility window, causing silent fatal arrest with no noise or struggle.
- **PROOF:** Back-to-sleep positioning is documented as the single most effective SIDS prevention measure; SIDS accounts for ~80% of SUIDs, ~1/3 of post-neonatal deaths in Western countries, and ~19,200 global deaths in 2015. ([source](https://en.wikipedia.org/wiki/SIDS))

### `PED-003` — infant_sleep_safety (`ENCYC`)
- **DON'T:** NEVER bed-share (co-sleep) with an infant under one year old or leave loose bedding or soft objects in their crib.
- **WHEN:** Configuring the sleep surface and bedding for an infant under 12 months of age.
- **WHY:** Shared adult sleep surfaces, loose blankets, and soft objects create direct mechanical airway-obstruction and suffocation hazards alongside thermal trapping while the infant sleeps.
- **PROOF:** SIDS/SUID death-scene investigations identify accidental suffocation from bed-sharing and soft objects as primary mechanisms; prevention standards require a firm mattress separate from caregivers with no loose bedding. ([source](https://en.wikipedia.org/wiki/SIDS))

### `PED-004` — infant_sleep_safety (`ENCYC`)
- **DON'T:** NEVER overheat an infant's sleeping environment or expose an infant under one year old to tobacco smoke.
- **WHEN:** Managing room temperature, sleepwear, and household air quality for infants under 12 months old (especially preterm infants <37 weeks gestation).
- **WHY:** Thermal stress from overheating and respiratory/arousal impairment from tobacco smoke combine with the infant's fragile developmental window to trigger fatal sudden unexplained death during sleep.
- **PROOF:** SIDS epidemiological data identifies overheating and tobacco smoke exposure among the core modifiable stressors driving tenfold national rate differences (1 in 1,000 to 1 in 10,000) in developed countries. ([source](https://en.wikipedia.org/wiki/SIDS))

### `PED-005` — infant_sleep_safety (`ENCYC`)
- **DON'T:** DO NOT rely on infant positioning devices, baby monitors, or room fans as SIDS prevention measures.
- **WHEN:** Selecting sleep equipment and monitoring gear for infants under one year old.
- **WHY:** Positioners and monitors fail to reduce SIDS mortality while inducing caregiver complacency, leaving the actual lethal stressors (prone posture, soft bedding, overheating, smoke) unmitigated.
- **PROOF:** Clinical SIDS evidence reviews explicitly find positioning devices and baby monitors "not shown to be useful" and fan evidence insufficient, unlike supine sleep, firm separate mattresses, pacifiers, breastfeeding, and immunization. ([source](https://en.wikipedia.org/wiki/SIDS))

### `PED-006` — pediatric_diagnostics_aht (`ENCYC`)
- **DON'T:** DO NOT rule out severe intracranial or ocular trauma in a child under five solely because outward signs of physical trauma are absent.
- **WHEN:** Pediatric clinical evaluation of children under five presenting with suspected head injury or neurological symptoms.
- **WHY:** Severe internal brain and eye injuries frequently occur with no outwardly visible signs of trauma, so relying on surface inspection misses life-threatening pathology requiring head CT, eye exam, and skeletal survey.
- **PROOF:** Pediatric clinical diagnostic protocols ordering head CT, eye exam, and skeletal survey for suspected AHT/SBS without external trauma signs. ([source](https://en.wikipedia.org/wiki/Shaken_baby_syndrome))

### `PED-007` — pediatric_forensics_aht (`ENCYC`)
- **DON'T:** NEVER infer violent shaking or criminal child abuse solely from the classic SBS triad (retinal hemorrhage, encephalopathy, subdural hematoma).
- **WHEN:** Pediatric forensic diagnosis and courtroom attribution of abusive head trauma in children under five lacking independent eyewitnesses.
- **WHY:** The triad can arise from non-abusive mechanisms—including respiratory abnormalities causing hypoxia and brain swelling, naturally occurring retinal hemorrhage, or non-specific intracranial pathology—while independent-witness shaking cases show lower triad rates and retinal hemorrhage odds (78–85% AHT vs. 5% non-AHT) rely on contested methodology.
- **PROOF:** 2023 evidence-based medicine review of SBS/AHT finding the diagnostic triad insufficient to infer shaking or abuse. ([source](https://en.wikipedia.org/wiki/Shaken_baby_syndrome))

## Tier A — Empirical Failure Modes & Postmortems (51)

### `PED-052` — crisis_youth_stress_psychology (`PRIMARY`)
- **DON'T:** DO NOT model or triage learner stress in humanitarian crises as purely emotional symptoms without addressing structural barriers.
- **WHEN:** Assessing self-reported stress, hopelessness, and learned helplessness among populations facing active education closures and systemic instability.
- **WHY:** In the 737-response AFSTRESS Dari corpus (label cardinality 5.54, density 0.462), structural stressors like uncertain future (62.6%) and education closure (60.0%) outnumber emotional states, and hopelessness co-occurs most strongly with uncertain future (J = 0.388), meaning emotion-only interventions miss the primary structural driver of learned helplessness.
- **PROOF:** Structural Stress and Learned Helplessness in Afghanistan: A Multi-Layer Analysis of the AFSTRESS Dari Corpus (AFSTRESS 737-narrative dataset) ([source](http://arxiv.org/abs/2603.27233v1))

### `PED-053` — educational_wellbeing_nlp_triage (`PRIMARY`)
- **DON'T:** DO NOT deploy default-thresholded pretrained multilingual transformers over tuned linear lexical baselines on low-resource multi-label stress narratives.
- **WHEN:** Classifying high-density multi-label self-reported stress and emotion/stressor checklists (12 binary labels, cardinality 5.54) in low-resource languages like Dari.
- **WHY:** Character TF-IDF with Linear SVM (Micro-F1 = 0.663, Macro-F1 = 0.651) outperformed both ParsBERT and XLM-RoBERTa on AFSTRESS, while default decision thresholds cost 10.3 Micro-F1 points relative to tuned thresholds, causing missed multi-label co-occurrences in high-density crisis narratives.
- **PROOF:** Structural Stress and Learned Helplessness in Afghanistan: A Multi-Layer Analysis of the AFSTRESS Dari Corpus (ParsBERT and XLM-RoBERTa vs. Char-TF-IDF+SVM benchmark) ([source](http://arxiv.org/abs/2603.27233v1))

### `PED-054` — higher_ed_student_satisfaction (`PRIMARY`)
- **DON'T:** DO NOT assume adding student co-creation activities directly increases student satisfaction without delivering measurable experience value.
- **WHEN:** Designing campus engagement and student-involvement programs intended to raise overall student satisfaction and institutional attachment in higher education.
- **WHY:** Structural equation modeling of 357 students across 32 universities in South Sumatra showed co-creation has no direct statistical path to student satisfaction; it raises satisfaction strictly indirectly through higher perceived experience value, so co-creation activities that fail to generate experience value yield zero satisfaction gain.
- **PROOF:** Creating Experience value to build student satisfaction in higher education (SEM study across 32 South Sumatra universities, N = 357) ([source](http://arxiv.org/abs/2006.09846v1))

### `PED-058` — mathematics_classroom_equity (`PRIMARY`)
- **DON'T:** DO NOT adopt Inquiry-Based Mathematics Education as a classroom equity intervention without independent evidence of equitable outcomes.
- **WHEN:** Justifying large-scale tertiary mathematics curriculum reforms or consortia funding on claims that unguided inquiry closes equity gaps.
- **WHY:** Despite mobilization of regional consortia spanning over 800 practitioners and US government funding, scoping review of cognitive science and educational psychology literature shows the general claim that IBME solves mathematics classroom equity issues is empirically unsupported.
- **PROOF:** Inquiry-Based Mathematics Education: a call for reform in tertiary education seems unjustified (scoping review of 800+ practitioner IBME consortia claims) ([source](http://arxiv.org/abs/2206.12149v1))

### `PED-060` — edtech_evaluation_validity (`PRIMARY`)
- **DON'T:** NEVER cite formative usability scores or perceived usefulness of a collaborative virtual environment as proof of learning gains, sustained engagement, or adoption.
- **WHEN:** Evaluating prototype multiuser WebXR or collaborative virtual modeling platforms in software engineering or STEM education.
- **WHY:** Formative evaluation synthesis of MetaSEE established only bounded technical feasibility and participant-perceived usefulness while failing to demonstrate actual learning gains, sustained engagement, or real-world adoption, turning usability positivity into an invalid efficacy claim.
- **PROOF:** Designing Collaborative Virtual Environments for Software Engineering Education (MetaSEE documentary formative synthesis) ([source](http://arxiv.org/abs/2611.14578v1))

### `PED-063` — collaborative_virtual_classroom_ux (`PRIMARY`)
- **DON'T:** DO NOT deploy browser-based collaborative virtual modeling spaces to paired learners on standard keyboard-and-mouse setups without explicit onboarding and distraction controls.
- **WHEN:** Running synchronous paired modeling or shared simulation tasks on desktop or notebook computers in browser-based multiuser virtual environments.
- **WHY:** In MetaSEE's platform study of six teachers and eight paired students using desktop or notebook keyboards and mice, participants recognized shared-modeling value but encountered persistent navigation, interaction, visualization readability, and distraction breakdowns that degrade collaborative task execution.
- **PROOF:** Designing Collaborative Virtual Environments for Software Engineering Education (MetaSEE principal platform study, 6 teachers and 4 student pairs) ([source](http://arxiv.org/abs/2611.14578v1))

### `PED-079` — adolescent_honesty_discipline (`PRIMARY`)
- **DON'T:** NEVER punish a teenager for past deception immediately after they voluntarily confess it and invite you to meet the person involved.
- **WHEN:** When a dependent teen who hid a relationship voluntarily discloses the truth, invites guardian oversight, and shares contact details.
- **WHY:** In operant conditioning, punishment suppresses the behavior that immediately preceded it; penalizing a voluntary confession teaches the teen that openness triggers immediate pain while continued secrecy avoids consequences until an involuntary crisis forces exposure.
- **PROOF:** Parenting.SE #34191: 16-year-old lied about seeing a female friend to meet an 18-year-old boyfriend, then confessed to her 24-year-old guardian, invited them to dinner, and offered his parents' phone number. ([source](https://parenting.stackexchange.com/questions/34191/should-i-punish-my-teenage-sister-whom-i-have-full-custody-of-for-lying-to-me))

### `PED-085` — rule_loophole_lawyering (`PRIMARY`)
- **DON'T:** NEVER issue detailed step-by-step procedural commands or debate literal wording technicalities with a loophole-seeking child outside emergencies.
- **WHEN:** When an older child routinely exploits semantic edge cases ("well you said it THIS way") to dodge tasks despite clearly knowing the parent's intent.
- **WHY:** Over-specified rules function like brittle contracts whose corner cases invite adversarial exploitation; arguing literal phrasing rewards the child's game of proving the parent inarticulate, whereas stating the desired end-state intention removes loopholes entirely.
- **PROOF:** Parenting.SE #14003: An 8-year-old systematically ignored or argued every instruction by finding technical phrasing faults; shifting from specific steps to intent statements ("the kitchen needs to be clean") eliminated the quibbling surface. ([source](https://parenting.stackexchange.com/questions/14003/how-should-i-handle-an-8-year-old-lawyering-and-quibbling))

### `PED-086` — monetized_behavior_fines (`PRIMARY`)
- **DON'T:** NEVER levy arbitrary cash fines against children as a punishment for non-financial infractions like rudeness, swearing, hitting, or late schoolwork.
- **WHEN:** When disciplining children for interpersonal, moral, or academic misbehavior by confiscating $1 to $25 from their personal money.
- **WHY:** Pricing non-financial misbehavior turns moral rules into purchasable fees, teaching children that bad conduct is acceptable if they can pay the fine, that equally priced offenses are equally wrong, and that wealth or higher income entitles someone to bypass rules or police others.
- **PROOF:** Parenting.SE #28127: Parent systematically confiscated inconsistent sums ($1 for swearing/chore refusal up to $25 for rudeness) across homeschooled children, creating distorted monetary equivalences for moral and behavioral boundaries. ([source](https://parenting.stackexchange.com/questions/28127/what-are-the-legal-emotional-and-or-behavioral-repercussions-of-confiscating-m))

### `PED-089` — pediatric_behavioral_red_flags (`PRIMARY`)
- **DON'T:** NEVER treat a 5-year-old's persistent animal cruelty and poor eye contact as ordinary "strong-willed" defiance solvable with timeouts and lectures.
- **WHEN:** When a young child fears punishment yet repeatedly commits prohibited acts, flaunts them afterward, avoids eye contact, and continues hurting animals.
- **WHY:** Harming animals and avoiding eye contact at age five are distinct clinical red flags outside normal boundary-testing; escalating home punishments or verbal explanations delays early pediatric and specialist assessment while maladaptive patterns entrench.
- **PROOF:** Parenting.SE #1925: A 5-year-old boy feared punishment yet flagrantly repeated forbidden behaviors, struggled with eye contact, and continued hurting animals despite timeouts and redirection; a 32-year veteran elementary teacher flagged immediate pediatric referral. ([source](https://parenting.stackexchange.com/questions/1925/how-can-we-discipline-a-strong-willed-misbehaving-5-year-old))

### `PED-091` — toddler_timeout_enforcement (`PRIMARY`)
- **DON'T:** NEVER leave a 2.5-year-old unsupervised during a timeout or react verbally, playfully, or angrily when returning them after they walk away.
- **WHEN:** When a toddler intermittently gets up and leaves a timeout spot, laughing or watching to provoke a reaction from the parent.
- **WHY:** At 2.5 years old, toddlers lack self-regulation to remain seated unsupervised and test whether walking away turns timeout into an engaging chase or emotional interaction; only immediate, silent physical replacement paired with resetting the full timer extinguishes the game.
- **PROOF:** Parenting.SE #12224: A 2.5-year-old repeatedly walked away from timeouts to turn replacement into a game; silent, calm resetting of the child and timer under direct supervision removes the interactive payoff. ([source](https://parenting.stackexchange.com/questions/12224/my-child-is-ignoring-my-timeouts-and-walking-away-from-them-what-are-some-optio))

### `PED-092` — peer_bullying_intervention (`PRIMARY`)
- **DON'T:** NEVER try to stop peer bullying by coaching your child to be nicer or more confident, nor rely on the bully respecting institutional rules.
- **WHEN:** When your child is being actively targeted by peer bullies in school, clubs, or community settings and parents debate how to intervene.
- **WHY:** Bullies act for self-gratification and disregard facility rules and social niceties, so altering the victim's demeanor leaves the aggressor's behavior unchecked; meanwhile, confronting the bully's parents without preparing for adult conflict can escalate hostility and retaliation.
- **PROOF:** Parenting.SE #379: Practitioner dissection notes that victims are not the root cause of bullying—bullies target for self-gratification regardless of rules, and naive parent-to-parent appeals frequently trigger defensive adult conflict. ([source](https://parenting.stackexchange.com/questions/379/how-to-respond-if-my-child-is-picked-on-by-other-children))

### `PED-093` — adolescent_task_initiation (`PRIMARY`)
- **DON'T:** DO NOT demand an adolescent clean an accumulated multi-day quarantine mess completely alone without task-decomposition scaffolding.
- **WHEN:** When a teenager exits a 10-day solo basement quarantine leaving compounded waste such as rotting sink food and floor garbage.
- **WHY:** Without a map/reduce strategy to split a massive mess into smaller tasks, the teen perceives the cleanup as an impossible monolithic obstacle and gives up entirely instead of making incremental progress.
- **PROOF:** Parenting.SE Q40065 ("Should a teenager coming out of quarantine be held responsible to clean up after themself?"): almost-15-year-old isolated 10 days left rotting food floating in sink; +49 answer warns solo cleanup risks abandonment of an "impossible" task. ([source](https://parenting.stackexchange.com/questions/40065/should-a-teenager-coming-out-of-quarantine-be-held-responsible-to-clean-up-after))

### `PED-094` — parental_scaffolding_boundaries (`PRIMARY`)
- **DON'T:** DO NOT take over the majority of a teenager's cleanup when stepping in to help them tackle an overwhelming accumulated mess.
- **WHEN:** When supporting a teenager who is paralyzed by the scale of a multi-day mess they created during extended solo occupancy.
- **WHY:** Doing everything for the teenager prevents them from practicing how to shrink an obstacle measurably over time while retaining primary ownership, turning parental backup into an evasion of responsibility.
- **PROOF:** Parenting.SE Q40065 +49 answer: explicitly states parental help "doesn't imply doing everything" and the teenager "needs to take the lead, or at least do the majority of the work" to learn obstacle-breaking skills. ([source](https://parenting.stackexchange.com/questions/40065/should-a-teenager-coming-out-of-quarantine-be-held-responsible-to-clean-up-after))

### `PED-095` — timeout_environment_design (`PRIMARY`)
- **DON'T:** DO NOT keep using a designated punishment corner or timeout spot once the children demonstrate that they enjoy staying in it.
- **WHEN:** When enforcing timeout or exclusion boundaries on children who are actively testing limits to discover what behavior is allowed.
- **WHY:** Timeout relies on removing the child from the current activity to a setting where there is no fun; if the designated corner is enjoyable or stimulating, exclusion stops functioning as a deterrent and ceases to set boundaries.
- **PROOF:** Parenting.SE Q51 ("What are some suggestions for punishing a child?"): parent reports boundary-pushing daughters "seem to enjoy this corner"; +32 answer specifies timeout must be "where its' no fun." ([source](https://parenting.stackexchange.com/questions/51/what-are-some-suggestions-for-punishing-a-child))

### `PED-096` — timeout_timer_contingency (`PRIMARY`)
- **DON'T:** DO NOT allow a timeout clock to keep counting down when a child leaves the exclusion zone before the audible alarm sounds.
- **WHEN:** When applying a timed exclusion (one minute per year of age) to children who resist and fight against being excluded.
- **WHY:** Children actively fight exclusion once they realize they are being removed; letting elapsed time count after an escape teaches them that exiting the zone defeats or shortens the consequence instead of enforcing the boundary.
- **PROOF:** Parenting.SE Q51 +32 answer: notes children "fight against it when they realise they're being excluded" and instructs "If they leave the 'exclusion zone', put them back and start the timer again." ([source](https://parenting.stackexchange.com/questions/51/what-are-some-suggestions-for-punishing-a-child))

### `PED-097` — privilege_removal_limits (`PRIMARY`)
- **DON'T:** NEVER withhold food or water as a "removal of privileges" consequence for boundary-pushing or misbehavior.
- **WHEN:** When escalating consequences past verbal warnings and timeouts to temporary privilege withdrawal alongside TV or bedtime stories.
- **WHY:** Unlike discretionary privileges such as television or bedtime stories, food and water are essential physiological needs; making sustenance contingent on behavior crosses basic care boundaries.
- **PROOF:** Parenting.SE Q51 +32 answer on privilege removal explicitly draws the hard boundary: "No food at all is going too far - they still need food and water!" ([source](https://parenting.stackexchange.com/questions/51/what-are-some-suggestions-for-punishing-a-child))

### `PED-099` — prenatal_and_infant_stimulation (`PRIMARY`)
- **DON'T:** DO NOT pile on prenatal or infant enrichment—such as playing classical music in utero ("Mozart effect") or crowding a crib with toys—expecting linear gains in IQ or math brilliance.
- **WHEN:** When designing sensory and cognitive environments for a fetus or infant in a typical non-deprived household.
- **WHY:** Brain development follows a threshold model rather than a linear dose-response curve; roughly 98% of families already clear the minimum stimulation threshold over deprivation, so escalating enrichment ("if a little is good, a ton is better") yields zero extra trait or intelligence gains while fueling parental anxiety.
- **PROOF:** Dr. Russell Barkley (Maha channel, "Russell Barkley greatest 5 mins about #Parenting") explicitly debunking the Mozart effect and crib-toy over-stimulation by noting that 98% of families already exceed the brain's developmental stimulation threshold. ([source](https://www.youtube.com/watch?v=TknWODlAzvo))

### `PED-100` — pediatric_disability_attribution (`PRIMARY`)
- **DON'T:** NEVER blame your personal brand or style of parenting when a child presents with a developmental disability or difficult innate trait.
- **WHEN:** When a child is diagnosed with a developmental disability or exhibits persistent behavioral or neurodevelopmental challenges.
- **WHY:** Neuroimaging, behavioral genetics, and neuropsychology show that innate traits and disabilities do not stem from ordinary parenting variation; self-blame drives parents into clinics with severe guilt and diverts effort into futile self-punishment instead of appropriate environmental accommodation.
- **PROOF:** Dr. Russell Barkley (Maha channel, "Russell Barkley greatest 5 mins about #Parenting") reporting from clinical practice that modern parents arrive with severe guilt believing they caused a child's disability when behavioral genetics proves otherwise. ([source](https://www.youtube.com/watch?v=TknWODlAzvo))

### `PED-101` — family_neighborhood_and_peer_selection (`PRIMARY`)
- **DON'T:** NEVER prioritize micro-optimizing inside-the-home parenting tactics over selecting the neighborhood, school, peer group, and community resources available to your child.
- **WHEN:** When making major family decisions about where to live, which schools to choose, and which community or adult networks surround your child.
- **WHY:** Out-of-home influences—specifically peer groups, other adults, neighborhoods, schools, and broader community resources—shape a child's life course far more powerfully than inside-the-home parenting practices once basic care is met.
- **PROOF:** Dr. Russell Barkley (Maha channel, "Russell Barkley greatest 5 mins about #Parenting") citing Judith Rich Harris's 1996 book The Nurture Assumption on why where a family chooses to live outweighs anything done inside the home. ([source](https://www.youtube.com/watch?v=TknWODlAzvo))

### `PED-102` — adolescent_and_young_adult_parenting (`PRIMARY`)
- **DON'T:** DO NOT attempt to engineer or overhaul a teenager's (age 15+) or adult child's (age 21+) core psychological traits and personality through in-home parenting.
- **WHEN:** When parenting adolescents aged 15 and older or young adults past age 21 whose innate temperament or habits clash with parental expectations.
- **WHY:** Replicated twin studies show within-family parenting accounts for only 6% of behavioral variation after age 15 and 0% of any psychological trait after age 21; attempting trait-level control at these ages fails against genetic emergence and damages the parent-child relationship.
- **PROOF:** Dr. Russell Barkley (Maha channel, "Russell Barkley greatest 5 mins about #Parenting") citing replicated twin follow-up studies showing within-family parenting explains 6% of behavioral variance after age 15 and 0% of any psychological trait after age 21. ([source](https://www.youtube.com/watch?v=TknWODlAzvo))

### `PED-103` — developmental_influence_calibration (`PRIMARY`)
- **DON'T:** NEVER assume the parental behavioral leverage you had before age 7 persists at the same strength during ages 7–12 and adolescence.
- **WHEN:** When transitioning parenting strategies from early childhood (under age 7) into middle childhood (ages 7–12) and the teen years.
- **WHY:** Twin-study data shows parental influence peaks below age 7, drops dramatically between ages 7 and 12, and shrinks to 6% after 15; refusing to recalibrate expectations leads parents to mistake normal developmental autonomy for parenting failure.
- **PROOF:** Dr. Russell Barkley (Maha channel, "Russell Barkley greatest 5 mins about #Parenting") detailing twin-study variance trajectories: peak influence below age 7, sharp drop from 7 to 12, and 6% after age 15. ([source](https://www.youtube.com/watch?v=TknWODlAzvo))

### `PED-104` — cognitive_knowledge_vs_trait_training (`PRIMARY`)
- **DON'T:** DO NOT conflate teaching your child specific knowledge through environmental exposure with reshaping their innate traits, abilities, makeup, or personality.
- **WHEN:** When structuring academic tutoring, enrichment activities, or skill exposure for a developing child.
- **WHY:** Environmental exposure reliably determines what knowledge a child acquires, but it does not alter their underlying traits, abilities, or personality; conflating knowledge acquisition with trait engineering sets unrealistic expectations that instruction can rewrite innate temperament.
- **PROOF:** Dr. Russell Barkley (Maha channel, "Russell Barkley greatest 5 mins about #Parenting") concluding with the explicit boundary between environmental exposure (what a child knows) and non-malleable genetic makeup (traits, abilities, personality). ([source](https://www.youtube.com/watch?v=TknWODlAzvo))

### `PED-105` — child_welfare_baseline_threshold (`PRIMARY`)
- **DON'T:** DO NOT treat behavioral-genetics limits as an excuse to neglect basic shepherd duties of adequate nutrition, physical safety, and non-abusive, non-deprived "pastures."
- **WHEN:** When interpreting behavioral-genetics findings about the limits of parenting influence on child outcomes.
- **WHY:** While stylistic variation above baseline is trivial, abuse, neglect, malnutrition, and severe deprivation fall below the developmental threshold and genuinely harm children; failing to secure nourishment, safety, and healthy environments undermines normal brain development.
- **PROOF:** Dr. Russell Barkley (Maha channel, "Russell Barkley greatest 5 mins about #Parenting") framing the shepherd model and citing Judith Rich Harris's explicit caveat ("Short of abuse, neglect, or malnutrition"). ([source](https://www.youtube.com/watch?v=TknWODlAzvo))

### `PED-108` — adhd_performance_vs_information_framing (`PRIMARY`)
- **DON'T:** DO NOT lecture, explain, or pile on more knowledge when an ADHD child or teen fails to complete tasks or keep promises.
- **WHEN:** When a child or teen with ADHD knows what is expected of them yet repeatedly fails to execute tasks or follow through on commitments.
- **WHY:** ADHD is a performance disorder (a deficit in doing what you know) rather than an information deficit disorder, so throwing more knowledge or nagging at the child fails to trigger action and leaves tasks unfinished.
- **PROOF:** Russell Barkley, PhD ('Parenting the Child or Teen with ADHD - Talk Less, Touch More (part 1)') explains from family-interaction research that ADHD is a performance disorder, not an information deficit, so throwing more knowledge or lecturing does not get kids moving on commitments. ([source](https://www.youtube.com/watch?v=LolLVSFdm7g))

### `PED-109` — adhd_verbal_working_memory_directives (`PRIMARY`)
- **DON'T:** NEVER deliver lengthy, multi-clause verbal instructions expecting a child or teen with ADHD to hold them in mind and comply.
- **WHEN:** When giving behavioral commands or multi-step expectations to a child or teen with ADHD during everyday household routines.
- **WHY:** Executive function impairments in ADHD include a verbal working memory deficit that limits language's power to control behavior; flooding the child with long verbiage forces directives through their weakest cognitive channel and causes compliance breakdown.
- **PROOF:** Russell Barkley, PhD ('Parenting the Child or Teen with ADHD - Talk Less, Touch More (part 1)') highlights that ADHD carries a verbal working memory deficit, making extended verbiage ineffective for controlling behavior compared to brief, abbreviated statements. ([source](https://www.youtube.com/watch?v=LolLVSFdm7g))

### `PED-118` — infant_night_feeding_myths (`PRIMARY`)
- **DON'T:** DO NOT switch a baby from breastmilk to formula expecting the heavier milk to make them sleep longer through the night.
- **WHEN:** When an exhausted parent considers changing infant milk type specifically to eliminate 2:00 AM wake-ups.
- **WHY:** Although formula digests slightly slower, babies wake overnight primarily for comfort, habit, and caregiver reassurance rather than milk composition, so switching fails to stop wakings.
- **PROOF:** Little Health Matters doctor in 'Toddler Won't Stay in Bed? Here's What Actually Works' debunks the formula sleep-hack myth, noting breastfed and formula-fed babies both wake. ([source](https://www.youtube.com/watch?v=8QUqtJWuw74))

### `PED-119` — infant_night_weaning_associations (`PRIMARY`)
- **DON'T:** DO NOT automatically respond to every night waking after 6 months with a full milk feed when daytime intake and growth are strong.
- **WHEN:** When a baby aged 6 to 9 months who feeds well during the day and grows steadily wakes overnight.
- **WHY:** Delivering full feeds for non-hungry comfort wakings reinforces a feeding sleep association, locking the baby into habitual 2:00 AM wake-ups instead of settling with a pat or song.
- **PROOF:** Little Health Matters doctor in 'Toddler Won't Stay in Bed? Here's What Actually Works' distinguishes caloric hunger from comfort sleep associations after ~6 months. ([source](https://www.youtube.com/watch?v=8QUqtJWuw74))

### `PED-121` — infant_sleep_regressions (`PRIMARY`)
- **DON'T:** DO NOT scrap your predictable bedtime routine during the 4-month, 8-month, or 18-month developmental sleep regressions.
- **WHEN:** When a previously good sleeper suddenly wakes screaming, practices crawling/pulling up at 2:00 AM, or loudly protests bedtime at 4, 8, or 18 months.
- **WHY:** Regressions reflect normal brain-cycle upgrades, motor rehearsal, and emerging autonomy rather than broken habits; abandoning routine anchors removes the predictable cues that let sleep restabilize afterward.
- **PROOF:** Little Health Matters doctor in 'Toddler Won't Stay in Bed? Here's What Actually Works' explains 4m cycle maturation, 8m motor rehearsal, and 18m resistance require sticking to the routine. ([source](https://www.youtube.com/watch?v=8QUqtJWuw74))

### `PED-124` — newborn_sleep_conditioning (`PRIMARY`)
- **DON'T:** DO NOT wait until a baby is 4 months old to start a consistent naptime and bedtime routine; begin upon coming home from the hospital.
- **WHEN:** During the early newborn weeks when parents assume routines do not matter because the infant sleeps anywhere and anytime.
- **WHY:** Waiting until 4 months misses the window to program the infant's brain with consistent sequential sleep cues (bath, book, dim lights), making later schedule transitions abruptly disruptive.
- **PROOF:** Dr. Jacqueline Winkelmann (pediatric hospitalist, Fathercraft Reviews) advises starting bath-book-dim-lights routines immediately after birth rather than waiting for 4-month schedules. ([source](https://www.youtube.com/watch?v=Fn50djM7wI4))

### `PED-125` — infant_sleep_onset_associations (`PRIMARY`)
- **DON'T:** DO NOT habitually rock or feed a newborn or infant completely into deep sleep before placing them into their crib.
- **WHEN:** During infant bedtimes and naps when putting the baby down drowsy rather than fully unconscious.
- **WHY:** Babies conditioned exclusively to fall asleep while feeding or being rocked become startled and unable to self-settle once older and more alert when placed awake in a crib.
- **PROOF:** Dr. Jacqueline Winkelmann (Fathercraft Reviews) warns that babies always rocked or fed to sleep fail to learn self-soothing when later placed in the crib awake and alert. ([source](https://www.youtube.com/watch?v=Fn50djM7wI4))

### `PED-130` — infant_smart_monitor_interpretation (`PRIMARY`)
- **DON'T:** DO NOT react to a single isolated oxygen, heart rate, or respiratory reading on a smart baby monitor or compare it rigidly to textbook norms.
- **WHEN:** When interpreting home biometric baby monitor data (e.g., Miku) for an infant during routine sleep or mild illness.
- **WHY:** Isolated values fluctuate normally and carry little clinical meaning on their own; obsessing over single-point readings or generic book averages creates false alarms or false reassurance instead of tracking 6-to-12-hour trends and >=25 baseline deviations alongside symptoms.
- **PROOF:** Hospital pediatrician Dr. Jacqueline Winkelmann on Fathercraft Reviews ('Baby Sleep Myths, Misconceptions, and FAQs') explaining that inpatient hospital monitors are read for 6-to-12-hour trends and >=25 baseline deviations alongside symptoms rather than isolated numbers. ([source](https://www.youtube.com/watch?v=Fn50djM7wI4))

### `PED-139` — newborn_cue_based_feeding (`PRIMARY`)
- **DON'T:** DO NOT wait until a newborn under 30 days old is crying loudly before starting a feed; feed every 2 to 3 hours or on early hunger cues.
- **WHEN:** During the first 30 days of life when managing a newborn's feeding schedule.
- **WHY:** Loud crying is a late hunger indicator; delaying until crying stresses the newborn and overlooks subtle early feeding cues such as hand-sucking or waking from sleep, risking missed timely feeds in the critical neonatal window.
- **PROOF:** Consultant neonatologist Dr. Satyaprakash (Yashoda Hospitals, 'Newborn Baby Care') identifying waiting until crying as the top mistake in <30-day newborns and advising feeds every 2-3 hours or on subtle cues like hand-sucking or waking. ([source](https://www.youtube.com/watch?v=Woqwv2AWn-4))

### `PED-141` — lactation_supply_establishment (`PRIMARY`)
- **DON'T:** DO NOT unnecessarily substitute formula or bottle feeds for direct breastfeeding during a newborn's first 30 days.
- **WHEN:** During the first month of life when maternal lactation and newborn suckling are being established.
- **WHY:** Maternal milk production depends on suckling-driven stimulation—the more the baby sucks, the more milk output the mother produces; early formula and bottle feeds reduce direct suckling frequency and undermine breastmilk supply.
- **PROOF:** Consultant neonatologist Dr. Satyaprakash (Yashoda Hospitals) flagging early formula and bottle reliance as a neonatal feeding trap because maternal milk output scales directly with infant sucking. ([source](https://www.youtube.com/watch?v=Woqwv2AWn-4))

### `PED-146` — aap_room_sharing_vs_bed_sharing (`PRIMARY`)
- **DON'T:** DO NOT conflate room-sharing (separate-surface co-sleeping) with bed/surface-sharing, and DO NOT skip AAP-recommended room-sharing through 6 months assuming all co-sleeping increases SIDS.
- **WHEN:** When planning infant sleep arrangements during the peak SIDS window (2 weeks to 4 months) and through the first 6 months.
- **WHY:** Treating "co-sleeping" as synonymous with bed-sharing hides opposite risk profiles: sharing a bed/couch surface raises SIDS and suffocation risk, whereas sleeping on a separate firm surface in the parents' room through 6 months measurably lowers SIDS risk.
- **PROOF:** Board-certified pediatrician Kurt Bjorkman and OB/GYN Sarah Bjorkman (The Doctors Bjorkman) distinguishing separate-surface room-sharing from surface-sharing and citing AAP recommendations to room-share up to 6 months to reduce SIDS risk. ([source](https://www.youtube.com/watch?v=oa5y5ApoG2Q))

### `PED-156` — infant_temporary_bedsharing_containment (`PRIMARY`)
- **DON'T:** DO NOT let emergency exhaustion-driven bedsharing become an unmitigated, ongoing routine without strict harm-reduction limits.
- **WHEN:** When a parent cannot get an infant to sleep anywhere else and resorts to surface-sharing out of sheer sleep deprivation.
- **WHY:** Treating unplanned bedsharing as a casual permanent habit without firm-surface, back-only, no-blanket, and zero-substance precautions compounds cumulative exposure to fatal sleep-environment failures.
- **PROOF:** The Doctors Bjorkman stress that while separate surfaces are safest, parents who end up surface-sharing must actively limit it, keep it as temporary as possible, and strictly apply harm-reduction protocols. ([source](https://www.youtube.com/watch?v=oa5y5ApoG2Q))

### `PED-008` — assessment_cognitive_load (`ENCYC`)
- **DON'T:** NEVER make negative group stereotypes salient while framing difficult, high-stakes tasks as diagnostic of innate ability.
- **WHEN:** Difficult academic tasks where examinees value success, identify strongly with a negatively stereotyped group, or expect discrimination.
- **WHY:** Stereotype-driven performance anxiety depletes working memory—especially phonological working memory—impairing execution below potential and initiating a vicious cycle of lost confidence, poor scores, and domain disengagement.
- **PROOF:** Stereotype threat phonological working-memory depletion mechanism in social-psychological testing research. ([source](https://en.wikipedia.org/wiki/Stereotype_threat))

### `PED-009` — assessment_cognitive_load (`ENCYC`)
- **DON'T:** DO NOT assume an examinee is immune to stereotype threat simply because they personally reject or disbelieve the stereotype.
- **WHEN:** Evaluating members of negatively stereotyped groups on difficult, stereotype-relevant assessments.
- **WHY:** The situational risk of confirming a group stereotype induces working-memory-depleting anxiety even when the examinee does not subscribe to the stereotype.
- **PROOF:** Stereotype threat activation research demonstrating working-memory impairment independent of personal stereotype endorsement. ([source](https://en.wikipedia.org/wiki/Stereotype_threat))

### `PED-010` — assessment_cognitive_load (`ENCYC`)
- **DON'T:** DO NOT interpret laboratory stereotype-threat findings as an uncontested primary explanation for real-world racial or gender achievement gaps.
- **WHEN:** Extrapolating controlled psychology experiments to macro-level demographic achievement disparities.
- **WHY:** Critics highlight potential publication bias and methodological limits that prevent lab-induced stereotype threat from directly accounting for real-life performance gaps without independent real-world validation.
- **PROOF:** Methodological critiques of stereotype-threat literature citing publication bias and weak extrapolation to real-life performance gaps. ([source](https://en.wikipedia.org/wiki/Stereotype_threat))

### `PED-011` — assessment_grading_integrity (`ENCYC`)
- **DON'T:** DO NOT award progressively higher grades over time for unchanged quality of student work (grading leniency).
- **WHEN:** Longitudinal course grading and transcript evaluation across student cohorts.
- **WHY:** Awarding higher marks without a matching rise in work quality compresses grading scales and devalues grades as a reliable signal of academic performance.
- **PROOF:** Cross-national grade-inflation analyses across US, Canadian, Australian, European, and Asian education systems. ([source](https://en.wikipedia.org/wiki/Grade_inflation))

### `PED-012` — assessment_grading_integrity (`ENCYC`)
- **DON'T:** DO NOT declare grade inflation solely on the basis of rising average grades over time.
- **WHEN:** Auditing institutional GPA or standardized grading increases across cohorts.
- **WHY:** Higher average grades alone cannot separate grading leniency from genuine improvements in student work; diagnosing grade inflation requires demonstrating that the underlying work quality does not deserve the elevated grade.
- **PROOF:** Evidentiary definition of grade inflation requiring demonstration that work quality fails to merit the higher grades. ([source](https://en.wikipedia.org/wiki/Grade_inflation))

### `PED-013` — curriculum_pacing (`ENCYC`)
- **DON'T:** DO NOT advance students to new cumulative material on a fixed calendar pace before they reach high mastery (e.g., ~90% accuracy) on prerequisites.
- **WHEN:** Teaching sequential or prerequisite-dependent subjects within fixed-term schedules.
- **WHY:** Fixed-pace advancement pushes students forward with unresolved foundational deficits instead of providing targeted remediation and re-testing, causing cumulative failure despite their ability to learn given sufficient time and support.
- **PROOF:** Mastery learning instructional methodology contrasts fixed-timeframe material coverage against ~90% prerequisite mastery gating paired with individualized support and repeated assessments. ([source](https://en.wikipedia.org/wiki/Mastery_learning))

### `PED-014` — early_literacy_phonics (`ENCYC`)
- **DON'T:** DO NOT teach beginning English readers a strict 1-to-1 letter-to-sound rule across words containing multi-letter graphemes.
- **WHEN:** Beginning phonics and synthetic-phonics decoding instruction in General American or British English orthography.
- **WHY:** Letter counts frequently diverge from phoneme counts—e.g., "shape" contains five letters but only three spoken sounds—so assuming single-letter sound mapping breaks phoneme–grapheme blending.
- **PROOF:** Alphabetic-principle phonics breakdown contrasting "cat" (3 letters, 3 sounds c-a-t) with "shape" (5 letters, 3 sounds sh-a-p). ([source](https://en.wikipedia.org/wiki/Phonics))

### `PED-015` — early_literacy_phonics (`ENCYC`)
- **DON'T:** DO NOT apply alphabetic phonics directly to non-alphabetic logographic scripts without an alphabetic transcription bridge.
- **WHEN:** Teaching reading and writing of non-alphabetic writing systems such as Chinese characters.
- **WHY:** Phonics encodes the alphabetic principle—mapping spoken phonemes to letters or letter groups—so it cannot decode non-alphabetic glyphs directly unless routed through an alphabetic system like pinyin.
- **PROOF:** Cross-script phonics instructional practice using alphabetic pinyin to teach Chinese characters. ([source](https://en.wikipedia.org/wiki/Phonics))

### `PED-016` — educational_psychology (`ENCYC`)
- **DON'T:** NEVER subject learners or dependents to repeated aversive stimuli in regimes where their actions have zero effect on outcomes.
- **WHEN:** Educational, caregiving, or clinical environments imposing repeated aversive events outside the subject's control.
- **WHY:** Uncontrollable aversive stimuli erode self-efficacy—the belief in one's innate ability to achieve goals—producing passive learned helplessness and creating a real or perceived absence of outcome control that can precipitate clinical depression and related mental illnesses.
- **PROOF:** Learned helplessness theory linking repeated uncontrollable aversive stimuli, collapsed self-efficacy, and clinical depression. ([source](https://en.wikipedia.org/wiki/Learned_helplessness))

### `PED-017` — learning_science (`ENCYC`)
- **DON'T:** DO NOT optimize study or instructional tasks for effortless fluency and easy immediate performance when durable comprehension is the goal.
- **WHEN:** Structuring practice schedules, study conditions, and instructional difficulty for long-term knowledge retention and transfer.
- **WHY:** Easy tasks create smooth short-term fluency without demanding effortful cognitive processing, starving the encoding and retrieval mechanisms needed for long-term comprehension and future performance.
- **PROOF:** Cognitive psychology research on "desirable difficulties" demonstrates that learning conditions yielding slow, effortful initial practice outperform easy tasks on long-term performance and retention. ([source](https://en.wikipedia.org/wiki/Desirable_difficulty))

### `PED-018` — learning_science (`ENCYC`)
- **DON'T:** DO NOT assume any arbitrary increase in learning difficulty or friction qualifies as a desirable difficulty that improves retention.
- **WHEN:** Introducing friction, complexity, or struggle into a curriculum or practice regimen.
- **WHY:** Non-desirable difficulties impose extra cognitive load and slow progress without triggering productive retrieval or deeper comprehension, yielding worse effort-to-retention outcomes.
- **PROOF:** Desirable difficulty literature explicitly distinguishes productive effortful conditions from general obstacles, noting only a subset of difficulties enhance learning, comprehension, and future performance. ([source](https://en.wikipedia.org/wiki/Desirable_difficulty))

### `PED-019` — literacy_instruction (`ENCYC`)
- **DON'T:** DO NOT teach initial English reading via whole-language or balanced-literacy context-cue guessing instead of explicit phonics and phonemic awareness instruction.
- **WHEN:** Teaching young children to read English during early literacy acquisition.
- **WHY:** Unlike spoken language, reading English is not a biologically natural process; omitting direct instruction in alphabetic coding, phonemic awareness, phonics, and spelling forces students to guess printed words from context cues, causing persistent decoding failure.
- **PROOF:** Widespread adoption of whole language across the US, Canada, New Zealand, and the UK in the 1980s–1990s lacked scientific support; researchers including Reid Lyon established reading is not natural, and rejecting whole language/balanced literacy drove the 2010s–2020s "Mississippi Miracle" literacy gains. ([source](https://en.wikipedia.org/wiki/Whole_language))

### `PED-020` — memory_retention (`ENCYC`)
- **DON'T:** DO NOT review all flashcards or memory items at uniform frequency or omit active practice testing in favor of massed study.
- **WHEN:** Acquiring large item sets (such as second-language vocabulary) intended for indefinite long-term recall.
- **WHY:** Uniform repetition wastes practice cycles on well-learned easy items while under-exposing newly introduced or difficult items, failing to exploit the spacing effect and testing effect required to maximize long-term memory consolidation.
- **PROOF:** Major comparative reviews of learning techniques awarded high-utility ratings to both distributed practice (spaced repetition / Leitner system) and practice testing across ages, abilities, and criterion tasks, notably second-language vocabulary. ([source](https://en.wikipedia.org/wiki/Spaced_repetition))

### `PED-021` — pedagogical_expectations (`ENCYC`)
- **DON'T:** NEVER place or signal low performance expectations onto students or subordinates, or allow them to anchor on low self-expectations.
- **WHEN:** Teacher–student and supervisor–subordinate evaluation loops in educational or organizational settings.
- **WHY:** Low expectations act as a self-fulfilling prophecy (the golem effect), causing targets to internalize diminished expectations and produce measurably poorer performance.
- **PROOF:** Golem effect empirical studies in educational and organizational environments. ([source](https://en.wikipedia.org/wiki/Golem_effect))

### `PED-022` — pedagogical_expectations (`ENCYC`)
- **DON'T:** DO NOT assume that raising teacher expectations alone reliably yields large, statistically significant student performance gains.
- **WHEN:** Designing school or leadership interventions predicated on expectation-only performance boosts.
- **WHY:** Although targets may internalize positive labels, subsequent researchers have repeatedly failed to replicate Rosenthal and Jacobson's original finding of a strong, statistically significant Pygmalion effect, making expectation-only interventions unreliable.
- **PROOF:** Failed social-psychology replications of Robert Rosenthal and Lenore Jacobson's "Pygmalion in the Classroom". ([source](https://en.wikipedia.org/wiki/Pygmalion_effect))

## Tier B — Behavioral, Cognitive & Social Mechanics (53)

### `PED-023` — adolescent_discipline (`PRIMARY`)
- **DON'T:** DO NOT punish an adolescent for prior lying at the moment they voluntarily confess it to bring you into the situation honestly.
- **WHEN:** A teenager proactively admits past deception in order to transition to transparency and involve the guardian going forward.
- **WHY:** Operant punishment suppresses the immediately preceding behavior—voluntary confession and honesty—teaching the teen that coming clean brings negative consequences and driving future risky behavior underground until an involuntary crisis occurs.
- **PROOF:** Behavioral reinforcement analysis of a 16-year-old who voluntarily confessed lying about seeing her 18-year-old boyfriend so her 24-year-old guardian could meet him at dinner (256-upvoted Parenting SE consensus). ([source](https://parenting.stackexchange.com/a/34193))

### `PED-024` — adolescent_discipline (`PRIMARY`)
- **DON'T:** DO NOT hoard orphaned half-pairs from a teen's impulsive donation or absorb the full cost of replacing expensive wasted items with brand-new ones.
- **WHEN:** An adolescent impulsively gives away or ruins high-value parent-purchased possessions (such as donating only right shoes of $575 worth of footwear).
- **WHY:** Keeping single shoes wastes usable footwear and potentially leaves the charity with unusable half-pairs, while immediately buying expensive replacements insulates the teen from understanding the full-time parental labor hours required to fund their belongings.
- **PROOF:** Parenting SE guidance (207↑) for a 13-year-old who donated $575 of right shoes as a peer-pressured prank: donate the remaining left shoes, buy one inexpensive replacement pair from the charity/thrift store, and optionally require chore pay-off for future shoes. ([source](https://parenting.stackexchange.com/a/20284))

### `PED-025` — child_trauma_recovery (`PRIMARY`)
- **DON'T:** DO NOT handle severe post-traumatic adolescent acting-out alone or cancel counseling because the child threatens to sit in silence.
- **WHEN:** A pre-teen or teen exhibits sudden hostility, defiance, and grief-driven acting out after surviving a catastrophic family trauma while refusing therapy ("I won't say a word").
- **WHY:** Severe abandonment trauma and survivor's guilt exceed parental discipline capacity, while yielding to silence threats forfeits professional help—even though sitting silently for 50 minutes is intensely boring and trained therapists reliably get silent youths talking over time.
- **PROOF:** Parenting SE consensus (208↑) for a 12-year-old exhibiting extreme hostility after surviving a crash that killed her father and left her brother severely brain-damaged, recommending mandatory therapy attendance plus caregiver therapy. ([source](https://parenting.stackexchange.com/a/27478))

### `PED-026` — communication (`PRIMARY`)
- **DON'T:** DO NOT refer to a deceased birth mother as the child's "real" mom when a stepmother is raising her.
- **WHEN:** Raising a 3-year-old whose birth mother died in childbirth and whose father remarried two years later, with the child calling the stepmother "mom".
- **WHY:** Labeling the deceased birth mother as "real" implicitly demotes the active caregiving stepmother to "fake" or secondary; framing the situation as having two real mothers—the one she knows and the one who died when she was a baby—preserves attachment security with the living mother while honoring the birth mother.
- **PROOF:** Parenting StackExchange answer a/26975 (140↑) on explaining a deceased birth mother to a 3-year-old raised by a stepmother. ([source](https://parenting.stackexchange.com/a/26975))

### `PED-027` — communication (`PRIMARY`)
- **DON'T:** DO NOT delay telling a child about her birth mother's death past early childhood (ages 4–5).
- **WHEN:** Parenting a toddler (~3 years old) after the birth mother's death and a subsequent remarriage.
- **WHY:** Children retain almost no episodic memories from before ages 4–5, so early disclosure makes having two mothers (one deceased) an unremarkable baseline fact of having "always" known; waiting until later turns the revelation into an unusual, disturbing shock and invites suspicion over why such an important fact was withheld so long.
- **PROOF:** Parenting StackExchange answer a/26975 (140↑), citing pre-age-4–5 episodic memory limits and late-disclosure distrust. ([source](https://parenting.stackexchange.com/a/26975))

### `PED-028` — communication (`PRIMARY`)
- **DON'T:** DO NOT volunteer explicit childbirth-death causation when first answering a 3-year-old's questions about how her birth mother died.
- **WHEN:** A preschooler (~3 years old) asks follow-up questions after learning her birth mother died when she was a baby.
- **WHY:** Directly tying the mother's death to giving birth risks burdening a young child with misplaced responsibility for her mother's death; using a non-evasive, low-detail explanation ("she became ill when she was pregnant") answers truthfully without linking the child's birth to fatality.
- **PROOF:** Parenting StackExchange answer a/26975 (140↑), advising non-evasive vagueness ("became ill when she was pregnant") rather than detailing death during childbirth. ([source](https://parenting.stackexchange.com/a/26975))

### `PED-029` — communication (`PRIMARY`)
- **DON'T:** DO NOT lecture a non-obese 16-year-old daughter directly about her body weight when you lack medical authority or are overweight yourself.
- **WHEN:** A 16-year-old daughter is gaining weight without reaching obesity and rejects parental weight talk as "fat shaming".
- **WHY:** Parental weight critiques read as personal judgment and trigger immediate ideological resistance ("fat shaming" counter-arguments citing medical nuance and successful larger celebrities), especially when the parent is also overweight; delegating weight evaluation to her physician while inviting her into fun, non-punitive shared family exercise (walks/jogs) and better diet avoids exclusionary battles.
- **PROOF:** Parenting StackExchange answer a/34354 (77↑) on addressing weight gain with a 16-year-old teen. ([source](https://parenting.stackexchange.com/a/34354))

### `PED-030` — communication (`PRIMARY`)
- **DON'T:** DO NOT dismiss a 16-year-old's political or body-positivity arguments as "some crazy ideology" you cannot refute.
- **WHEN:** Debating lifestyle or health habits with an older teenager (~16 years old) who holds strong feminist or ideological views.
- **WHY:** Treating a 16-year-old's worldview as irrational nonsense—particularly without solid counterarguments—signals disrespect for her near-adult agency and guarantees defensive escalation instead of constructive dialogue.
- **PROOF:** Parenting StackExchange answer a/34354 (77↑), warning parents not to treat an "ultra liberal feminist" 16-year-old as irrational rather than taking her seriously. ([source](https://parenting.stackexchange.com/a/34354))

### `PED-031` — communication (`PRIMARY`)
- **DON'T:** DO NOT take a 16-year-old's withdrawal from shared childhood routines (or refusal of forced bonding like buying a video game) as personal rejection, nor cling to "mommy/daddy" dynamics.
- **WHEN:** A teenager (~16 years old) pulls away from childhood activities or rejects a parent's attempt to force bonding over new props like GTA5.
- **WHY:** Personalizing normal adolescent individuation causes unnecessary hurt and locks the parent into outdated child-parent scripts (having a 16-year-old want to hang out exclusively with a parent would be developmentally awkward); shifting to adult-style interactions such as dinner conversations or walks enables both parent and teen to transition into a young-adult relationship.
- **PROOF:** Parenting StackExchange answer a/24110 (69↑), citing a mother's shift from lost movie nights at 16 to adult dinners with her 20-year-old son and his girlfriend. ([source](https://parenting.stackexchange.com/a/24110))

### `PED-032` — communication (`PRIMARY`)
- **DON'T:** NEVER attempt to replace a teenager's biological parent or criticize that parent's character or parenting to build closeness as a stepparent—even when the biological parent is abusive and manipulative.
- **WHEN:** A stepparent seeks a closer bond with a ~16-year-old stepchild in shared custody after a divorce from a manipulative, unfaithful, or abusive biological parent.
- **WHY:** Children overwhelmingly retain deep attachment to their biological parents despite severe abuse or manipulation; positioning the stepparent as a replacement father/mother (e.g., around milestones like prom) or attacking the biological parent creates a loyalty trap that blocks intimacy, whereas explicitly stating "I don't want to replace your dad" removes the threat so the teen can accept non-competing care.
- **PROOF:** Parenting StackExchange answer a/32017 (56↑) on stepparent-teen bonding amid shared custody with an abusive biological father. ([source](https://parenting.stackexchange.com/a/32017))

### `PED-033` — communication (`PRIMARY`)
- **DON'T:** DO NOT immediately shut down or refuse to engage when a 9-to-12-year-old rambles excitedly about boring, hyper-detailed hobbies like Minecraft crafting recipes or yo-yos.
- **WHEN:** A preteen (ages 9–12) wants to talk at length about niche video-game mechanics or hobbies the parent finds tedious.
- **WHY:** Repeatedly shutting down a child's passions makes them feel unheard, unvalued, and unappreciated; only after putting in visible listening time and candidly noting your ignorance of the topic ("I don't really know about videogames") can you legitimately steer toward mutually enjoyable conversation without making the child feel dismissed.
- **PROOF:** Parenting StackExchange answer a/43176 (42↑) on listening first before pivoting conversation topics with 9- and 12-year-olds. ([source](https://parenting.stackexchange.com/a/43176))

### `PED-034` — discipline (`PRIMARY`)
- **DON'T:** DO NOT justify commands to a 5-year-old with "Because I'm an adult and you are a kid" or attempt a peer-level "friend" relationship.
- **WHEN:** Daily compliance conflicts (e.g., morning preschool prep) or physical safety interventions with a ~5-year-old who asks why she cannot command the parent back.
- **WHY:** Status-only assertions ("adult vs. kid") sound arbitrary and fail to persuade, while a peer "friend" dynamic strips away the asymmetric duty of care required for health, education, and physical safety (such as yanking her arm to prevent running under a speeding car); explaining that universal rules govern everyone ("I have to go to work; you have to go to school") and are simplified by the parent until she can judge them builds rule literacy without arbitrary power.
- **PROOF:** Parenting StackExchange answer a/39269 (138↑) addressing a 5-year-old's challenge during morning preschool routines. ([source](https://parenting.stackexchange.com/a/39269))

### `PED-035` — discipline (`PRIMARY`)
- **DON'T:** NEVER confiscate money (or levy inconsistent $1+ cash fines) as punishment for non-financial misbehavior such as swearing, refusing chores, rudeness, or sibling hitting.
- **WHEN:** Disciplining children for behavioral infractions by docking their money in varying amounts to "throw them off".
- **WHY:** Pricing non-monetary behavior converts moral and household norms into market transactions, teaching children that wrong behavior is acceptable if one pays the fine, equally fined offenses are equally bad, rich people need not follow rules, poor people are poor due to past bad behavior, and higher-earning romantic partners are entitled to regulate lower-earning partners.
- **PROOF:** Parenting StackExchange answer a/28131 (135↑) analyzing five behavioral and socioeconomic misconceptions caused by cash-confiscation discipline. ([source](https://parenting.stackexchange.com/a/28131))

### `PED-036` — discipline (`PRIMARY`)
- **DON'T:** DO NOT issue hyper-specific, literal step-by-step instructions (outside emergencies) or debate wording technicalities with an 8-year-old who "lawyers" rules.
- **WHEN:** Assigning routine tasks or boundaries to an ~8-year-old whose immediate impulse is to exploit literal phrasing loopholes while knowing the spirit of the request.
- **WHY:** Detailed instructions hand the child an adversarial contract where finding a loophole lets them "outsmart" the parent, and arguing over "getting the point" convinces the child the parent failed to communicate; stating only the desired outcome intention ("Your room needs to be clean") eliminates technical loopholes and removes the game's payoff.
- **PROOF:** Parenting StackExchange answer a/14013 (92↑), grounded in first-hand childhood rule-lawyering and intent-over-specification design. ([source](https://parenting.stackexchange.com/a/14013))

### `PED-037` — discipline (`PRIMARY`)
- **DON'T:** NEVER bribe a young child up-front with cash (such as $1 incentives or bed-sharing "rent"), snacks, or treats for baseline behaviors like sleeping in her own bed or tidying toys.
- **WHEN:** Managing everyday sleep and chore routines with a ~5.5-year-old child.
- **WHY:** Pre-arranged cash or treat bribes train the child to treat baseline expected behavior as paid labor; once the child grasps the pattern, she refuses cooperation unless rewarded, establishing an entrenched refusal habit that is very hard to break.
- **PROOF:** Parenting StackExchange answer a/52 (52↑) rejecting $1 bed/Lego bribes in favor of establishing good behavior as the baseline norm. ([source](https://parenting.stackexchange.com/a/52))

### `PED-038` — discipline (`PRIMARY`)
- **DON'T:** DO NOT promise big milestone rewards (such as theme park or toyshop trips) up-front as conditional bargains, nor use money, snacks, or toys as routine daily rewards.
- **WHEN:** Reinforcing full-day good behavior or multi-step milestones (such as 7 dry nights or potty training) in children ages ~5–9.
- **WHY:** Offering major rewards upfront turns effort into conditional bargaining rather than internalizing good behavior as the baseline norm; tracking steps on a sticker chart toward a modest activity (e.g., feeding ducks) and granting unannounced post-hoc upgrades or non-monetary daily choices (meals, DVDs, weekend outings) sustains cooperation without escalating material demands.
- **PROOF:** Parenting StackExchange answer a/52 (52↑), reporting sustained compliance through ages 6 and 9 using sticker charts and non-monetary choice rewards. ([source](https://parenting.stackexchange.com/a/52))

### `PED-039` — discipline (`PRIMARY`)
- **DON'T:** DO NOT step in to enforce time-outs or privilege removals for non-safety misbehaviors that bother your co-parent when your partner intentionally acts "less strict" and leaves all negative discipline to you.
- **WHEN:** Two parents of a young child (~5 years old) nominally agree on rules, but one parent consistently avoids enforcing consequences and forces the other to play sole enforcer.
- **WHY:** Absorbing the lenient spouse's enforcement burden cements an unfair "bad cop" role that damages the marriage and warps the child's long-term resentment toward the strict parent; withholding intervention except for safety and leaving the lenient parent solo during friction-prone routines (e.g., bath time) forces that parent to enforce their own boundaries.
- **PROOF:** Parenting StackExchange answer a/30359 (42↑) on asymmetrical parental discipline with a 5-year-old. ([source](https://parenting.stackexchange.com/a/30359))

### `PED-043` — moral_reasoning (`PRIMARY`)
- **DON'T:** DO NOT fabricate excuses or rationalize away public rule-breaking by admired figures (e.g., claiming pro cyclists aren't littering) to a young child.
- **WHEN:** A young child (e.g., age 4–5) spots admired athletes or public figures violating a rule you enforce (e.g., tossing wrappers and bottles onto the roadside during a televised race).
- **WHY:** Inventing false rationalizations ("organizers clean all of it up") contradicts physical reality across hundreds of miles of race course, erodes parental credibility, and misses teaching the child to separate admirable athletic skill from flawed conduct.
- **PROOF:** Former bike racer's Parenting SE response (171↑) confirming race cleanups over hundreds of miles are incomplete ("sanctioned littering") and advising parents to validate the 4.5-year-old's observation while challenging him to surpass athletes in character. ([source](https://parenting.stackexchange.com/a/34834))

### `PED-045` — sleep (`PRIMARY`)
- **DON'T:** DO NOT silently place a sleeping 9-month-old onto the crib mattress, immediately withdraw your hands, and exit the room.
- **WHEN:** Transferring a ~9-month-old infant back to his bed after soothing him to sleep in your arms during a 12 AM–3 AM wake-up.
- **WHY:** An abrupt shift from full physical holding to silence and isolation triggers an abandonment response at or milliseconds before touchdown, causing back-arching and immediate crying; stretching the transfer over a minute or more with continuous "ssshhhhh" cues and a soft flat hand on the chest/back that slides gradually off toward the feet transitions smoothly from held to touched to alone.
- **PROOF:** Parenting StackExchange answer a/1502 (30↑) analyzing instant mattress-touchdown crying in a 9-month-old. ([source](https://parenting.stackexchange.com/a/1502))

### `PED-046` — sleep (`PRIMARY`)
- **DON'T:** DO NOT touch a sleeping infant's hands while settling him onto the crib mattress or removing contact pressure.
- **WHEN:** Lowering a sleeping 9-month-old onto his mattress and sliding your hand away after soothing.
- **WHY:** Contacting the infant's hands cues a desire for social interaction and stimulates wakefulness, whereas resting a calm, flat hand on the chest or back and sliding it slowly toward the feet withdraws support without inviting engagement.
- **PROOF:** Parenting StackExchange answer a/1502 (30↑): "Avoid touching his hands; that might signal a desire for interaction." ([source](https://parenting.stackexchange.com/a/1502))

### `PED-047` — sleep (`PRIMARY`)
- **DON'T:** DO NOT rotate a sleeping infant quickly across his body axis (from upright at your shoulder to horizontal on the bed) during crib transfer.
- **WHEN:** Moving a sleeping ~9-month-old from a vertical shoulder-held position into a horizontal lying position on the mattress.
- **WHY:** Sleeping infants are highly sensitive to their vestibular "inner gyroscope": rotations along the lengthwise head-to-feet axis are tolerated, whereas cross-axis rotations from vertical to horizontal provoke startle and immediate back-arching cries unless executed very slowly.
- **PROOF:** Parenting StackExchange answer a/1502 (30↑) detailing vestibular cross-axis vs. lengthwise-axis sensitivity in sleeping infants. ([source](https://parenting.stackexchange.com/a/1502))

### `PED-049` — teen_driving_discipline (`PRIMARY`)
- **DON'T:** DO NOT pile unrelated blanket bans (confiscating phones outside school, banning TV) onto a teenager's driving violation instead of domain-matched consequences.
- **WHEN:** A teenage driver commits a serious traffic offense (e.g., speeding 46 mph in a 20 mph zone) unrelated to phone distraction or television.
- **WHY:** Disconnected punishments appear arbitrary and fail to model rational judgment for an immature adolescent frontal lobe, while distracting from natural driving consequences (fines, court, losing parental car access, earning own gas/insurance) and alienating the teen so she drives just to put distance between herself and her parents.
- **PROOF:** Parenting SE response (159↑) critiquing phone/TV bans after a 16-year-old was ticketed at 46 mph in a curved 20 mph residential zone, recommending car-access loss, bearing legal/financial penalties, and self-funding transport/insurance. ([source](https://parenting.stackexchange.com/a/31528))

### `PED-050` — toddler_behavior (`PRIMARY`)
- **DON'T:** DO NOT force-comply or issue binary yes/no demands to a 2-year-old over routine choices like food or drink.
- **WHEN:** A toddler around age 2 enters an oppositional "No" phase and escalates into louder crying when forced (e.g., forced to drink milk).
- **WHY:** Two-year-olds are developing independent agency and need an outlet to exert control; direct parental coercion triggers escalating power-struggle crying, whereas a constrained set of parent-approved choices satisfies autonomy without surrendering the boundary.
- **PROOF:** Parenting SE guidance (167↑) on toddler autonomy recommending bounded choices (e.g., milk vs. apple juice vs. water) to resolve mealtime refusal without spanking. ([source](https://parenting.stackexchange.com/a/1245))

### `PED-051` — toddler_behavior (`PRIMARY`)
- **DON'T:** DO NOT react to, engage with, or validate an active toddler tantrum.
- **WHEN:** A 2-year-old initiates crying or screaming tantrums to overturn a limit or force a parent's hand.
- **WHY:** Parental attention and emotional reaction during an outburst reinforce the tantrum cycle, increasing its frequency; ignoring the tantrum removes the behavioral payoff while rewarding calm behavior redirects reinforcement.
- **PROOF:** Behavioral extinction recommendation in Parenting SE toddler-tantrum guidance (167↑): "always ignore the behavior you don't want, and reward the behavior you do." ([source](https://parenting.stackexchange.com/a/1245))

### `PED-055` — neurodiversity_research_demographics (`PRIMARY`)
- **DON'T:** NEVER restrict neurodiversity demographic collection to official clinical diagnoses while barring participant self-identification in education studies.
- **WHEN:** Collecting demographic metadata from neurodivergent learners in STEM or physics education research across intersecting identity groups.
- **WHY:** Prescriptive diagnosis-only intake prevents participants from authentically expressing intersecting neurodivergent identities and systematically distorts who is counted, which undermines data trustworthiness, reliability, and interpretation while compounding cross-study reporting inconsistencies.
- **PROOF:** Power, Prescription, and Postpositivism: Considerations for collecting and representing neurodiversity demographic information in physics education research ([source](http://arxiv.org/abs/2605.12609v1))

### `PED-057` — mathematics_instructional_design (`PRIMARY`)
- **DON'T:** NEVER replace explicit instruction with unguided Inquiry-Based Mathematics Education on the premise that novices learn better without being taught.
- **WHEN:** Teaching new-to-them tertiary mathematics concepts where learners lack expert schemas and are asked to invent definitions, conjectures, and proofs.
- **WHY:** Conflating novice learning with practising mathematicians' research practices violates cognitive science and educational psychology evidence; a scoping review across research articles and books found zero empirical support that withholding direct teaching yields superior conceptual understanding.
- **PROOF:** Inquiry-Based Mathematics Education: a call for reform in tertiary education seems unjustified ([source](http://arxiv.org/abs/2206.12149v1))

### `PED-059` — k12_science_misconception_remediation (`PRIMARY`)
- **DON'T:** DO NOT rely on conventional lecture-and-textbook physics instruction to teach force and motion, conservation of energy, or geometrical optics in K-12.
- **WHEN:** Sequencing K-12 physical science curricula where downstream standards depend on mastery of foundational physics concepts.
- **WHY:** Cross-state analysis of US national and four state standards shows these three pivotal conceptual areas harbor deep student misconceptions that resist conventional instruction, leaving flawed conceptual building blocks that corrupt comprehension of later science topics built atop them.
- **PROOF:** Connecting Three Pivotal Concepts in K-12 Science State Standards and Maps of Conceptual Growth to Research in Physics Education ([source](http://arxiv.org/abs/1603.06024v1))

### `PED-080` — post_trauma_adolescent_therapy (`PRIMARY`)
- **DON'T:** DO NOT abandon mandatory professional counseling because a traumatized pre-teen threatens to sit silently and refuse to speak in sessions.
- **WHEN:** When a child exhibits sudden hostility, blame, and defiance after surviving a severe family trauma involving death or brain injury while maintaining external functioning.
- **WHY:** Unresolved survivor's guilt and abandonment grief get projected onto the surviving parent, making solo parental intervention ineffective; meanwhile, sitting silently in a therapy room for 50 minutes creates intense boredom that experienced clinicians use to break stonewalling.
- **PROOF:** Parenting.SE #27477: 12-year-old who escaped a fatal crash with only a broken foot (father killed, brother brain-damaged, mother comatose) turned hostile at home while keeping straight A's and threatened "don't expect me to say a word" in counseling. ([source](https://parenting.stackexchange.com/questions/27477/what-to-do-with-my-pre-teen-daughter-who-has-been-out-of-control-since-a-severe))

### `PED-081` — coparent_discipline_asymmetry (`PRIMARY`)
- **DON'T:** NEVER step in to enforce non-safety discipline on behalf of a co-parent who shares rewards equally while deliberately delegating all punishments to you.
- **WHEN:** When one parent refuses to enforce agreed rules around a young child because the other parent is present and will act as the "bad guy" anyway.
- **WHY:** Covering for an avoidant partner institutionalizes a good-cop/bad-cop split that erodes marital equity and concentrates the child's resentment onto one parent; only leaving the avoidant parent alone in friction-prone routines forces them to own boundary enforcement.
- **PROOF:** Parenting.SE #30348: Mother agreed on timeouts and toy removal for a 5-year-old boy and gave half the rewards, but explicitly withheld all discipline reasoning "since you'll do it anyway, I won't risk being disliked." ([source](https://parenting.stackexchange.com/questions/30348/wife-agrees-with-parenting-but-is-intentionally-less-strict))

### `PED-082` — proportional_teen_consequences (`PRIMARY`)
- **DON'T:** NEVER stack unrelated bans like confiscating phones or television onto consequences for a severe teen driving infraction.
- **WHEN:** When disciplining a teenager after a dangerous driving offense such as extreme speeding in a residential curve where the banned device was not involved.
- **WHY:** Unrelated punishments disconnect the consequence from safe driving judgment, modeling parental shock rather than reasonableness; piling on excessive blanket restrictions also incentivizes the teen to use future driving independence to put distance between herself and controlling parents.
- **PROOF:** Parenting.SE #31510: Parents whose 16-year-old drove 46 mph in a 20 mph curved residential zone restricted her permit, banned TV, and confiscated her phone outside school despite the phone playing no role in the violation. ([source](https://parenting.stackexchange.com/questions/31510/my-16-year-old-daughter-got-a-speeding-ticket))

### `PED-083` — extrinsic_monetary_bribery (`PRIMARY`)
- **DON'T:** NEVER offer upfront cash bribes or charge bed-rent fees to persuade young children to perform baseline daily routines or chores.
- **WHEN:** When establishing normal expectations with a preschool or early-elementary child, such as sleeping in their own bed or picking up household messes.
- **WHY:** Upfront cash incentives destroy the expectation that good behavior is the baseline norm; once the child grasps the transactional leverage, they refuse compliance unless paid, locking the household into an escalating extortion dynamic that is hard to reverse.
- **PROOF:** Parenting.SE #1: Parent paid a 5.5-year-old $1 per night to sleep in her own bed, charged $1 rent when she slept in the parents' bed, and paid $1 to pick up a sibling's Lego messes. ([source](https://parenting.stackexchange.com/questions/1/is-bribing-children-with-cash-incentives-a-good-idea))

### `PED-084` — parental_authority_framing (`PRIMARY`)
- **DON'T:** NEVER justify morning commands to a young child with "because I'm an adult and you are a kid" or try to operate as their peer friend.
- **WHEN:** When a preschooler directly challenges why a parent can issue binding daily routines like getting ready for school while the child cannot command the parent.
- **WHY:** An age-rank tautology reads to a 5-year-old as arbitrary personal whim with no real reason behind it, triggering immediate defiance and shutdown; framing rules as external societal constraints that govern adults too (work vs. school) preserves legitimate authority.
- **PROOF:** Parenting.SE #39267: When a 5-year-old asked why her parent could dictate her morning routine and received "Because I'm an adult and you are a kid," she rejected the answer as invalid and refused to cooperate or go to preschool. ([source](https://parenting.stackexchange.com/questions/39267/how-to-answer-my-5-year-old-why-i-can-tell-her-what-she-has-to-do-and-why-she-c))

### `PED-087` — toddler_peer_socialization (`PRIMARY`)
- **DON'T:** DO NOT sever friendships with older children's families or micromanage play after a toddler mimics impulsive pushing or kicking from peers.
- **WHEN:** When a 2.5-year-old returns from group play with older children exhibiting heightened pushing, hitting, or defiant facial mimicry.
- **WHY:** Over-policing peer play or isolating the child blocks natural reciprocal feedback (experiencing how pushing feels when returned) and stalls emotional learning, while fixating on where the habit was copied misses the developmental self-assertion behind it.
- **PROOF:** Parenting.SE #33964: After a 2-day trip with three 5-year-old girls, both a 2.5-year-old and a 3-year-old began pushing and kicking 5x more at home, prompting parents to consider cutting off the families. ([source](https://parenting.stackexchange.com/questions/33964/how-can-i-undo-the-bad-behavior-my-2-5-year-old-daughter-learned-from-5-year-old))

### `PED-088` — extended_family_authority_boundaries (`PRIMARY`)
- **DON'T:** NEVER withhold complaints from your spouse to avoid putting them "in the middle" when their parent repeatedly undermines your authority in front of your children.
- **WHEN:** When a grandparent shouts at one parent, overrides timeouts with cuddles, or lures kids away with sweets whenever the other spouse is absent.
- **WHY:** Concealing the sabotage leaves the targeted parent isolated for years while teaching the children to disregard that parent's authority; because the offending grandparent is the spouse's own parent, unified boundary enforcement is impossible without the spouse directly confronting them.
- **PROOF:** Parenting.SE #14064: For four years a maternal grandmother shouted at the father, interrupted him, and cuddled children out of timeouts when the mother was absent, while the father avoided telling his wife to spare her conflict. ([source](https://parenting.stackexchange.com/questions/14064/should-i-stop-my-mother-in-law-visiting-when-she-doesnt-respect-me-as-the-fathe))

### `PED-090` — toddler_independent_play_scaffolding (`PRIMARY`)
- **DON'T:** DO NOT abruptly withdraw attention from an overtired, high-need toddler or isolate them in their room without scaffolding gradual solo play and emotion words.
- **WHEN:** When a nearly 3-year-old escalates to hitting, throwing, or deliberately soiling pants whenever exhausted parents disengage or talk to each other.
- **WHY:** Deliberate provocation like pooping in pants signals attachment panic and an inability to self-regulate or name emotions; sudden withdrawal confirms fears of losing the parent, whereas micro-departures (stepping away while talking and returning within seconds to minutes) build confidence to play alone.
- **PROOF:** Parenting.SE #20490: Nearly 3-year-old boy played with parents for hours until they tired or spoke to each other, then hit, threw objects, and deliberately pooped in his underpants when disengaged or put in his room. ([source](https://parenting.stackexchange.com/questions/20490/3-year-old-boy-wants-constant-attention-hits-and-deliberately-poops-in-underpan))

### `PED-098` — parenting_mindset_clinical_guilt (`PRIMARY`)
- **DON'T:** DO NOT adopt an "engineering" or blank-slate model of parenting that assumes you can design your child's personality, IQ, or academic achievement traits.
- **WHEN:** When raising children or planning developmental goals from infancy through adolescence.
- **WHY:** Children are born with over 400 emerging psychological traits rather than as blank slates; treating yourself as an engineer makes you feel personally responsible for everything that goes right or wrong, generating intense, unwarranted clinical guilt.
- **PROOF:** Dr. Russell Barkley (Maha channel, "Russell Barkley greatest 5 mins about #Parenting") citing 20 years of behavioral genetics, neuroimaging, and Steven Pinker's The Blank Slate: parents who view themselves as engineers rather than shepherds carry unprecedented clinical guilt when outcomes diverge from their plans. ([source](https://www.youtube.com/watch?v=TknWODlAzvo))

### `PED-106` — extended_family_trait_expectations (`PRIMARY`)
- **DON'T:** DO NOT expect your child's emerging personality and traits to mirror only the two parents rather than recombining traits from across your extended family line.
- **WHEN:** When a child displays temperament, abilities, or quirks that neither parent personally exhibits.
- **WHY:** A child is a unique genetic mosaic of the extended family line rather than a direct copy of the parents or moldable clay; expecting parental replication causes bewilderment, misattribution, and friction when unfamiliar family-line traits emerge.
- **PROOF:** Dr. Russell Barkley (Maha channel, "Russell Barkley greatest 5 mins about #Parenting") describing a child as a "genetic mosaic of your extended family" with 400+ emerging traits rather than a blank slate written by parents. ([source](https://www.youtube.com/watch?v=TknWODlAzvo))

### `PED-107` — home_parenting_style_overoptimization (`PRIMARY`)
- **DON'T:** DO NOT agonize over minor stylistic differences in non-abusive, non-neglectful home parenting as if small in-home tweaks determine your child's life course.
- **WHEN:** When choosing between mainstream, non-deprived parenting philosophies or second-guessing everyday household routines.
- **WHY:** Short of abuse, neglect, or malnutrition, within-home parenting differences represent trivial variation compared to out-of-home peer/community ecosystems and genetics; obsessing over minor home techniques burns out parents without shifting long-term psychological traits.
- **PROOF:** Dr. Russell Barkley (Maha channel, "Russell Barkley greatest 5 mins about #Parenting") citing Judith Rich Harris's finding that beyond abuse, neglect, or malnutrition, within-home parenting differences are "just trivial variation." ([source](https://www.youtube.com/watch?v=TknWODlAzvo))

### `PED-110` — adhd_parent_proximity_enforcement (`PRIMARY`)
- **DON'T:** DO NOT stand stationary across the room and yell, scream, nag, remind, or cajole an ADHD child or teen to get them moving.
- **WHEN:** When a parent tries to initiate task compliance from across a room because getting up and walking over feels harder than calling out.
- **WHY:** Relying on remote yelling and nagging is a parental convenience trap that substitutes volume for physical presence; without getting up to go to the child and enforce action effectively, the executive-function-impaired child tunes out the noise and stays immobile.
- **PROOF:** Russell Barkley, PhD ('Parenting the Child or Teen with ADHD - Talk Less, Touch More (part 1)') identifies parental inertia—standing still to yell, scream, nag, remind, and cajole rather than getting up to go to the child—as a key reason parents over-talk ineffectively. ([source](https://www.youtube.com/watch?v=LolLVSFdm7g))

### `PED-111` — adhd_tactile_attention_anchoring (`PRIMARY`)
- **DON'T:** DO NOT rely on speech alone without pairing abbreviated statements with physical contact when redirecting a child or teen with ADHD.
- **WHEN:** When you need to break through inattention and get an important behavioral point across to a child or teen with ADHD.
- **WHY:** An ADHD child's attention system filters out pure verbal verbiage; skipping physical touch removes the immediate sensory connection needed to anchor attention, reducing the influence of your message and lowering compliance.
- **PROOF:** Russell Barkley, PhD ('Parenting the Child or Teen with ADHD - Talk Less, Touch More (part 1)') advises parents to 'talk less and touch more,' pairing shortened messages with physical contact to establish connection and make directives influential. ([source](https://www.youtube.com/watch?v=LolLVSFdm7g))

### `PED-112` — adhd_parental_excess_talking (`PRIMARY`)
- **DON'T:** NEVER allow your own unmonitored verbal output—especially if you also have ADHD—to turn behavioral redirection into a monologue.
- **WHEN:** When a parent who shares ADHD traits such as excessive talking attempts to correct, remind, or negotiate with an ADHD child or teen.
- **WHY:** Excessive talking is a common adult ADHD symptom presentation; when an over-verbalizing parent talks at length to an attention- and verbal-working-memory-impaired child, the parent's symptom collides with the child's deficit and guarantees tuned-out non-compliance.
- **PROOF:** Russell Barkley, PhD ('Parenting the Child or Teen with ADHD - Talk Less, Touch More (part 1)') notes that parents often talk excessively because they share the same ADHD disorder as their child, where excessive talking is part of the symptom presentation. ([source](https://www.youtube.com/watch?v=LolLVSFdm7g))

### `PED-123` — toddler_bedtime_boundaries (`PRIMARY`)
- **DON'T:** DO NOT negotiate, debate, or vary your response when a toddler in a big-kid bed stalls or sprints out of the room at bedtime.
- **WHEN:** When a newly mobile toddler repeatedly requests one more drink, hug, or story or leaves their open bed after lights-out.
- **WHY:** Engaging in negotiations or occasionally giving in to extra demands rewards stalling behavior and turns bedtime into an escalating power struggle rather than extinguishing boundary-testing.
- **PROOF:** Little Health Matters doctor in 'Toddler Won't Stay in Bed? Here's What Actually Works' calls toddlers 'bedtime lawyers' and instructs calm, boring walk-backs with identical words and tone. ([source](https://www.youtube.com/watch?v=8QUqtJWuw74))

### `PED-128` — pediatric_sleep_individual_variance (`PRIMARY`)
- **DON'T:** DO NOT label a baby or toddler a 'bad sleeper' simply because they miss textbook daily hour averages or take 45-minute naps.
- **WHEN:** When a child wakes refreshed, behaves well, and functions normally despite sleeping fewer hours or keeping later schedules than parenting books claim.
- **WHY:** Book figures represent population averages rather than individual biological sleep needs; projecting parental schedule desires onto a well-rested short-napper or night-owl child causes unnecessary anxiety and counterproductive sleep fights.
- **PROOF:** Dr. Jacqueline Winkelmann (Fathercraft Reviews) recounts her own daughter taking only 45-minute naps while sleeping 12 hours at night refreshed, and her son being a 9 PM night owl unlike her 6:30 PM daughter. ([source](https://www.youtube.com/watch?v=Fn50djM7wI4))

### `PED-129` — parental_nursery_gadget_overreliance (`PRIMARY`)
- **DON'T:** DO NOT assume expensive sleep gadgets, light shows, or high-tech monitors are required for an infant to sleep well or develop properly.
- **WHEN:** When anxious parents evaluate high-tech monitors, club-like light projectors, and nursery sleep gadgets to fix sleep.
- **WHY:** Gadget marketing exploits parental anxiety, diverting money and attention away from the actual non-commercial drivers of infant sleep safety and rest: routine, consistency, and an empty crib.
- **PROOF:** Dr. Jacqueline Winkelmann (Fathercraft Reviews) notes pediatricians see baby-tech companies preying on anxious new parents who think gadgets are necessary to sleep or hit milestones. ([source](https://www.youtube.com/watch?v=Fn50djM7wI4))

### `PED-131` — pediatric_triage_clinical_instinct (`PRIMARY`)
- **DON'T:** DO NOT let reassuring numbers on a consumer baby monitor override your parental gut feeling that your child is acting unwell.
- **WHEN:** When a parent notices behavioral changes or subtle distress in a baby while a home monitor displays normal readings.
- **WHY:** Monitors track narrow physiological metrics and miss holistic clinical signs; deferring to device numbers over caregiver observation delays timely pediatric evaluation even though experienced hospital pediatricians treat parental instinct as a critical early warning signal.
- **PROOF:** Hospital pediatrician Dr. Jacqueline Winkelmann on Fathercraft Reviews stating that her first-day pediatrics lesson was to listen to parental instincts because parents are rarely wrong, regardless of what a monitor displays. ([source](https://www.youtube.com/watch?v=Fn50djM7wI4))

### `PED-145` — pediatric_sleep_training_and_parental_health (`PRIMARY`)
- **DON'T:** DO NOT avoid evidence-based sleep training out of fear that controlled crying causes brain damage, learned helplessness, or insecure attachment when parental sleep deprivation is mounting.
- **WHEN:** When exhausted parents are considering structured sleep training (e.g., graduated extinction or camping out) and encounter claims that crying damages infant brains.
- **WHY:** Pediatrics follow-up studies and attachment meta-analyses show no elevated long-term stress, neurological harm, or attachment damage from sleep training, whereas chronic maternal sleep deprivation is a significant predictor of postpartum depression, which harms child emotional and developmental outcomes.
- **PROOF:** Pediatrician on PedsDocTalk ('Does Sleep Training Cause Brain Damage?') citing 2012 Pediatrics follow-up studies, attachment meta-analyses, and evidence that maternal sleep deprivation predicts postpartum depression. ([source](https://www.youtube.com/watch?v=msPnH4KmdhQ))

### `PED-154` — infant_sleep_vigilance_illusion (`PRIMARY`)
- **DON'T:** DO NOT rely on maintaining parental 'vigilance while asleep' to keep a bedsharing infant safe during periods of heavy exhaustion.
- **WHEN:** When sleep-deprived new parents or heavily worked caregivers assume they will wake up immediately if their baby moves into danger beside them.
- **WHY:** Accumulated newborn sleep deprivation or work exhaustion induces deep, heavy sleep that overrides conscious monitoring, breaking the caregiver's perceived ability to detect suffocation or positional hazards in real time.
- **PROOF:** The Doctors Bjorkman note that exhausted new parents sleep heavily and cite the 2022 AAP policy statement observing that many parents mistakenly believe they can maintain vigilance of the infant while asleep and bedsharing. ([source](https://www.youtube.com/watch?v=oa5y5ApoG2Q))

### `PED-155` — infant_bedside_bassinet_feeding (`PRIMARY`)
- **DON'T:** DO NOT default to bedsharing out of fear that a separate sleep surface will impair breastfeeding or parent-infant bonding.
- **WHEN:** When new parents are choosing between a bedside bassinet and bringing the newborn into the adult bed to ease midnight feedings.
- **WHY:** Assuming surface-sharing is required for closeness exposes the infant to avoidable sudden infant death risks, whereas a separate bassinet positioned right next to the bed preserves proximity for midnight cares and breastfeeding without shared-surface hazards.
- **PROOF:** The Doctors Bjorkman emphasize there is no significant detriment from not sharing a surface and recommend placing a bassinet right next to the bed to foster breastfeeding and ease midnight cares safely. ([source](https://www.youtube.com/watch?v=oa5y5ApoG2Q))

### `PED-040` — family_systems_parentification (`ENCYC`)
- **DON'T:** NEVER require a young child to provide and prepare family meals alone or shoulder adult household maintenance burdens.
- **WHEN:** Pre-adolescent or developmentally unready children assigned unilateral household provisioning duties.
- **WHY:** Imposing overly burdensome, developmentally inappropriate physical duties creates instrumental parentification, reversing parent–child roles so the child is obliged to sustain the family system without the requisite developmental capacity.
- **PROOF:** Instrumental parentification taxonomy contrasting a young child required to prepare food for the whole family alone against developmentally appropriate helping. ([source](https://en.wikipedia.org/wiki/Parentification))

### `PED-041` — family_systems_parentification (`ENCYC`)
- **DON'T:** NEVER cast a child or adolescent as an emotional confidante or interpersonal mediator for or between parents and family members.
- **WHEN:** Interparental conflict, parental emotional distress, or family system strain involving minor children or adolescents.
- **WHY:** Co-opting a minor into adult emotional regulation and conflict mediation induces emotional parentification, inverting the caregiving hierarchy so the child supports parental stability at the expense of age-appropriate development.
- **PROOF:** Emotional parentification clinical distinction defining confidante and interparental mediator role reversals. ([source](https://en.wikipedia.org/wiki/Parentification))

### `PED-042` — family_systems_parentification (`ENCYC`)
- **DON'T:** DO NOT classify developmentally appropriate chores as parentification merely because they help the family, relieve parental burden, or are disliked by the child.
- **WHEN:** Evaluating routine age-graded chores such as a young child fetching items, helping adults cook, or a teenager preparing a family meal.
- **WHY:** Treating any burdensome or non-preferred family chore as role reversal conflates healthy age-appropriate contribution with clinical parentification whenever a child's task happens to reduce parental workload.
- **PROOF:** Developmental boundary criteria distinguishing a young child fetching an item/assisting adults or a teenager cooking a meal from true parentification. ([source](https://en.wikipedia.org/wiki/Parentification))

### `PED-044` — pedagogical_decision_making (`ENCYC`)
- **DON'T:** DO NOT leave a prevailing, limiting mindset unchallenged during problem analysis, tool selection, or educational decision-making.
- **WHEN:** Analyzing novel problems or revising practices inside groups or individuals anchored on prior attitudes, values, and frames of reference.
- **WHY:** An entrenched mindset incentivizes defaulting to legacy behaviors, choices, and tools via cognitive inertia or groupthink, creating a grip on analysis and decision-making that resists correction when the frame is inappropriate.
- **PROOF:** Cognitive-psychology and social-science analysis of mindset-induced cognitive inertia and groupthink. ([source](https://en.wikipedia.org/wiki/Mindset))

### `PED-048` — student_motivation_attribution (`ENCYC`)
- **DON'T:** DO NOT withdraw preparation effort or fabricate/create pre-task obstacles in anticipation of evaluation (self-handicapping).
- **WHEN:** Classrooms or workplaces where individuals anticipate potential failure and seek to protect self-esteem or public competence images.
- **WHY:** Behavioral effort withdrawal and claimed excuses shift causal attributions for failure from low ability onto the self-created obstacle, conserving short-term self-image while guaranteeing degraded performance.
- **PROOF:** Edward E. Jones and Steven Berglas's attribution model of behavioral and claimed self-handicapping in classrooms and business settings. ([source](https://en.wikipedia.org/wiki/Self-handicapping))
