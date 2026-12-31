# Parenting & Child Development (`63` constraints)

> Whole-language failures, learned helplessness, fixed-mindset praise & SIDS  
> Pillar: [Biology, Medicine & Human Dynamics](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (10)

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

## Tier A — Empirical Failure Modes & Postmortems (21)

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

## Tier B — Behavioral, Cognitive & Social Mechanics (32)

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
