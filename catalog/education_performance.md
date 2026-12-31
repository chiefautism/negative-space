# Learning, Academia & Cognitive Performance — Negative-Space Constraints (`49` verified)

> Munger misjudgment biases, sleep debt, Dunning-Kruger, planning fallacy & advisor traps  
> **Compressed constraints:** `49` | **Back to:** [README.md](../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (1)

### `PERF-001` — biomechanics_training
- **DON'T:** DO NOT regress to knee push-ups when your knees collapse near the bottom of a full push-up.
- **WHEN (Context/Regime):** When knees buckle as the body approaches 0° (parallel to the floor) during standard floor push-ups.
- **WHY IT BREAKS:** At 0° horizontal alignment, upper and lower extremity weights act perpendicular to alignment, maximizing the gravitational moment at the knee and placing peak demand on the single-joint quadriceps (vastus lateralis, vastus medialis, vastus intermedius). Dropping to the knees removes this lever arm and bypasses knee-extensor recruitment entirely, whereas adjustable incline push-ups preserve posture and recruitment while scaling load.
- **PROOF:** Biomechanical torque analysis showing peak knee moment occurs at 0° parallel alignment and explaining why knee push-ups circumnavigate vasti weakness instead of progressively loading it. ([source](https://fitness.stackexchange.com/a/42518))

## Tier A — Repeated Empirical Failure Modes & Postmortems (10)

### `PERF-002` — academia:peer-review
- **DON'T:** DO NOT report suspected referee plagiarism to a different journal editor or without dated copies of all prior submission correspondence.
- **WHEN (Context/Regime):** When results from your previously rejected manuscript later appear nearly verbatim in another paper after blind peer review.
- **WHY IT BREAKS:** Under blind refereeing, only the original handling editor knows the referee's identity and will not disclose it; approaching without dated correspondence—or contacting an editor who is unconvinced or personally close to the referee—can cause the editor to dismiss the claim and brand you a 'bad, crazy person' across editorial networks.
- **PROOF:** Top answer [95↑]: 'write a formal letter to the journal editor who handled your submission. (Make sure it is the same editor.) Give all the relevant details, including dated copies of all correspondence... Perhaps the worst thing that could happen is the editor does not believe your story... and tells other editors and referees that you are a \"bad, crazy person.\" Or the editor does believe your story but is a close friend of the erring referee' ([source](https://academia.stackexchange.com/a/3125))

### `PERF-003` — academia:publishing
- **DON'T:** DO NOT treat peer-reviewed publication in an applied domain journal as proof that a mathematical formulation is novel outside that specialty.
- **WHEN (Context/Regime):** When submitting or citing quantitative derivations in applied fields (such as medical or metabolic research) whose reviewers may lack formal mathematical training.
- **WHY IT BREAKS:** Domain reviewers and editors may not recognize elementary textbook mathematics, and journals that screen only for internal correctness rather than cross-disciplinary originality allow known basics to be published as 'new' models, inviting public academic ridicule.
- **PROOF:** Tai (1994) published the elementary trapezoidal rule as 'A Mathematical Model for the Determination of Total Area Under Glucose Tolerance and Other Metabolic Curves' in Diabetes Care (17, 152–154), passing colleagues, editors, and reviewers because practitioners in the field lacked calculus familiarity and the journal did not enforce cross-field innovation standards. ([source](https://academia.stackexchange.com/a/9610))

### `PERF-004` — advisor
- **DON'T:** DO NOT avoid consulting a university ombudsperson about advisor power abuse out of fear that they will act without your consent or require fluency in the local host-country language.
- **WHEN (Context/Regime):** When a dependent PhD student (especially an international student) faces advisor power abuse or research scope bait-and-switch.
- **WHY IT BREAKS:** University ombudspersons are bound by confidentiality (similar to attorneys and doctors) and trained to de-escalate asymmetrical dependency conflicts without unilateral escalation; assuming otherwise traps the student in an abusive mismatch when neutral, confidential, English-accessible mediation is available.
- **PROOF:** An English-speaking bioinformatics PhD student in Germany hesitated to report an advisor who forced wet-lab mouse killing, fearing language barriers and PhD termination; university ombudspersons operate under confidentiality, use English or interpreters in European research hubs, and act only with student consent barring severe harm or legal mandates. ([source](https://academia.stackexchange.com/a/67928))

### `PERF-005` — citations
- **DON'T:** DO NOT cite only an unpinned GitHub repository URL in a thesis or paper when an associated publication exists (or without specifying a commit hash or DOI).
- **WHEN (Context/Regime):** When referencing self-developed research software in a thesis, paper, or BibTeX bibliography.
- **WHY IT BREAKS:** Academic evaluation metrics reward formal publications rather than standalone code links ("all that counts"), so omitting the related paper forfeits career credit, while citing a mutable repository URL without a pinned commit hash or DOI fails to freeze the exact code version referenced.
- **PROOF:** When citing a self-authored Fortran library on GitHub, the answer warns to also cite any related publication ("in the current academic system it is all that counts"), include a specific commit hash in the BibTeX entry, and assign a DOI to the target commit. ([source](https://academia.stackexchange.com/a/14015))

### `PERF-006` — grant-compliance
- **DON'T:** NEVER participate in or sign off on falsified grant compliance paperwork (such as fabricated inter-institutional relocations) under the assumption that subordinate PhD student status shields you from legal liability.
- **WHEN (Context/Regime):** When working on multi-institution government grants where an advisor asks subordinates to falsify residency, exchange, or compliance records.
- **WHY IT BREAKS:** Sustained participation in falsified grant execution makes the subordinate legally complicit in the fraud; statutory whistleblower or cooperating-defendant protections often fail to grant strict immunity when the reporter participated, leaving the court to decide whether to press charges.
- **PROOF:** A student who defended a thesis funded by a fraudulent grant involving fake exchange/relocation paperwork is warned that prolonged willing participation means they "may easily be considered a part of the fraud" with no automatic whistleblower immunity. ([source](https://academia.stackexchange.com/a/51312))

### `PERF-007` — grant-compliance
- **DON'T:** DO NOT self-report or blow the whistle on grant fraud in which you actively participated before consulting an independent real lawyer—and DO NOT stay silent hoping it remains hidden.
- **WHEN (Context/Regime):** After having knowingly participated over a prolonged period in academic grant fraud under a PI or advisor.
- **WHY IT BREAKS:** Reporting without legal counsel risks unshielded self-incrimination under jurisdictions without strict co-participant immunity, whereas staying silent forfeits cooperating-defendant leverage and leaves you maximally exposed if investigators uncover the fraud independently.
- **PROOF:** For a former student who participated in prolonged grant fraud under an advisor, the explicit warning is to get a real lawyer first because whistleblower laws rarely guarantee protection, while waiting for the scheme to be exposed independently puts the participant in a much worse legal position. ([source](https://academia.stackexchange.com/a/51312))

### `PERF-008` — peer-review
- **DON'T:** NEVER reject a weak manuscript as an editor or reviewer and then independently publish a superior solution to the problem you learned from that submission.
- **WHEN (Context/Regime):** When serving as an associate editor or peer reviewer handling a confidential submission with a weak or suboptimal algorithm.
- **WHY IT BREAKS:** Submitted manuscripts are privileged confidential information; rejecting the paper and racing to publish a better method exploits non-public editorial knowledge to pull the rug from under the original authors, permanently preempting them from fixing and publishing the research project they initiated.
- **PROOF:** An associate editor proposed rejecting a paper whose algorithm was slower than brute force and publishing an improved solution independently; doing so after vague rejection feedback ("solution is too simplistic") scoops the authors who originated the problem. ([source](https://academia.stackexchange.com/a/99491))

### `PERF-009` — peer-review
- **DON'T:** NEVER accept a peer-review assignment for a manuscript that independently duplicates your own unpublished work-in-progress, and DO NOT study the manuscript in detail before recusing yourself.
- **WHEN (Context/Regime):** When invited to peer-review a competing group's submission that overlaps with your own unpublished manuscript.
- **WHY IT BREAKS:** Reviewing a direct competitor creates an immediate conflict of interest (including reluctance to write an objective critique due to future relationship risk), and reading the confidential manuscript in detail risks cross-contaminating your own unpublished paper with ideas from the submission, compromising ethical independence and publishability.
- **PROOF:** A researcher writing "paper A" received "paper B" covering the same results to review and worried about future relations with the competing group; the guidance is to not study paper B in detail, immediately withdraw with full explanation to the editor, and avoid using anything from paper B to improve paper A. ([source](https://academia.stackexchange.com/a/80597))

### `PERF-010` — publishing
- **DON'T:** DO NOT submit a purported solution to a famous open problem using loose claims that it "breaks what people have already proven" without explicitly identifying and refuting the flaw in prior published proofs, nor with imprecise prose.
- **WHEN (Context/Regime):** When an unknown author submits an extraordinary claim (e.g., solving P vs. NP or overturning established theorems) to a high-profile journal.
- **WHY IT BREAKS:** Claiming a new proof contradicts already-proven theorems literally asserts that mathematics is inconsistent unless specific prior published work is wrong; failing to pinpoint the exact flaw in earlier proofs—compounded by sloppy writing—signals logical incoherence and causes reviewers to dismiss the paper without verifying the math.
- **PROOF:** An unknown researcher claiming to solve P vs. NP wrote vaguely that the result "breaks what most people believe or what they have already proven" alongside tense/grammar contradictions ("accept the work and they published it... and they get rejected"), prompting immediate skepticism of crankery and rejection. ([source](https://academia.stackexchange.com/a/18496))

### `PERF-011` — publishing
- **DON'T:** NEVER list a non-contributing entity (such as a baby or pet) as an undisclosed co-author on a scientific manuscript, even as a protest against gift authorship or a shortcut around pronoun rewrites.
- **WHEN (Context/Regime):** When finalizing the author list of a scientific paper under modern journal ethics and authorship regulations.
- **WHY IT BREAKS:** Pre-digital stunts from the 1970s predate modern authorship accountability rules; adding a fictitious, non-human, or non-contributing co-author without explicit editor approval and a public disclaimer deceives readers and indexing systems about research responsibility and violates publication ethics.
- **PROOF:** While Jack Hetherington added his cat ("F.D.C. Willard") in 1975 and Polly Matzinger added her Afghan hound in 1978, modern publishing regulations make adding a baby unethical without explicit editorial notification and a title-page disclaimer so readers are not misled. ([source](https://academia.stackexchange.com/a/57131))

## Tier B — Behavioral, Cognitive & Social Failure Mechanics (38)

### `PERF-012` — advisor
- **DON'T:** DO NOT anchor a PhD thesis on achieving "disruptive fame" (e.g., wholesale refutation of foundational theories) rather than incremental research deliverables.
- **WHEN (Context/Regime):** During graduate research and thesis execution where degree completion depends on advisor oversight and standard peer evaluation.
- **WHY IT BREAKS:** Optimizing for grandiose disruption instead of advancing concrete research causes the student to bypass foundational checks and imminent milestones, producing unvetted work that fails standard academic filtering and leads to failure or dismissal from the program.
- **PROOF:** A graduate student obsessed with becoming "the next Einstein"—simultaneously trying to deconstruct relativity, build quantum gravity, and refute string theory—cannot produce viable thesis work and is judged unlikely to survive academic filters to earn the degree. ([source](https://academia.stackexchange.com/a/56225))

### `PERF-013` — advisor
- **DON'T:** DO NOT engage in open-ended theoretical debates or rely on verbal persuasion to steer a fame-obsessed advisee away from grandiose claims during advising meetings.
- **WHEN (Context/Regime):** When advising a graduate student who persistently replaces thesis deliverables with megalomanic plans to overturn established science.
- **WHY IT BREAKS:** Persuasion cannot force a student to abandon a fame-seeking motive and only feeds unproductive rants; failing to constrain them to concrete short-term deadlines (or terminate the advising relationship) wastes advising time and tarnishes the advisor's own professional reputation through association.
- **PROOF:** An advisor whose student declared "Einstein's physics will soon come to an end" is advised not to debate the delusion, but to enforce strict meeting agendas tied to imminent deadlines or conference abstracts—and to fire the advisee if needed because students reflect on the advisor's reputation. ([source](https://academia.stackexchange.com/a/56225))

### `PERF-014` — advisor
- **DON'T:** DO NOT mention a struggling labmate's failed attempts or frame your breakthrough around outperforming them when discussing next steps for an unexpected proof with your advisor.
- **WHEN (Context/Regime):** When a junior researcher rapidly solves a problem using an alternative approach after a senior group member stalled on it.
- **WHY IT BREAKS:** Raising the PhD student's failure amplifies status embarrassment unnecessarily, while misreading advisor coolness as personal hostility ignores a common mathematical reality: an unexpectedly easy proof via another method often signals to advisors that the problem itself was less novel or publishable than previously assumed.
- **PROOF:** A bachelor's student who quickly proved a theorem a PhD student had failed on noticed coolness from supervisors; the advice is to focus strictly on verification and publishability and not mention the PhD student, noting that apparent coolness often reflects realizing the problem is less novel than hoped once an easier method works. ([source](https://academia.stackexchange.com/a/66829))

### `PERF-015` — advisor
- **DON'T:** DO NOT rely on moral or ethical lectures to deter copy-paste plagiarism among graduate students who view paper writing purely as a pragmatic graduation hurdle.
- **WHEN (Context/Regime):** When supervising graduate students in pragmatic academic environments where publications are treated strictly as graduation prerequisites.
- **WHY IT BREAKS:** Students operating purely on pragmatic incentives dismiss abstract moralizing as irrelevant; only tying plagiarism directly to concrete personal and relational consequences—blocked graduation from rejection/retraction and causing the advisor to lose face—aligns deterrence with their actual incentive structure.
- **PROOF:** An associate professor in China seeing 30-50% of grad students copy-paste from the internet is advised that moral arguments fail when students only care about pragmatic outcomes; framing deterrence around failed publication, future retraction blocking graduation, and advisor loss of face works instead (though at lower-tier institutions targeting lax domestic venues, strict enforcement can hurt recruitment). ([source](https://academia.stackexchange.com/a/114556))

### `PERF-016` — anti_doping_policy
- **DON'T:** DO NOT set short competitive exclusion periods after anabolic steroid doping on the assumption that subsequent inactivity and mass loss erase the unfair advantage.
- **WHEN (Context/Regime):** Designing or evaluating competitive suspension durations following anabolic-steroid-assisted training.
- **WHY IT BREAKS:** Anabolic steroids facilitate the addition of extra myonuclei to muscle fibers; because those myonuclei resist apoptosis and remain intact through prolonged disuse atrophy, the doped athlete retains an elevated cellular substrate for rapid hypertrophy upon returning to training.
- **PROOF:** In vivo muscle-fiber imaging study demonstrating long-term nuclear permanency through severe disuse atrophy, explicitly cited as invalidating short exclusion periods after steroid doping offenses. ([source](https://fitness.stackexchange.com/a/22310))

### `PERF-017` — athletics:medical-exertion
- **DON'T:** DO NOT push through intense or prolonged exercise in hot conditions or ignore severe muscle pain, weakness, vomiting, confusion, or abnormally dark urine afterward.
- **WHEN (Context/Regime):** During high-intensity or prolonged physical exertion, especially in hot environments or with statin use, substance use, or inherited muscle disorders.
- **WHY IT BREAKS:** Rapid skeletal muscle lysis dumps intracellular myoglobin and electrolytes into the bloodstream, poisoning renal tubules (acute kidney injury), disrupting cardiac conduction via hyperkalemia/hypocalcemia, and triggering disseminated intravascular coagulation or compartment syndrome.
- **PROOF:** Intense or prolonged exercise—especially in hot conditions—can trigger rhabdomyolysis (~26,000 US cases/year), releasing myoglobin and muscle breakdown products that cause acute kidney injury, high potassium, low calcium, arrhythmias, DIC, compartment syndrome, and death. ([source](https://en.wikipedia.org/wiki/Rhabdomyolysis))

### `PERF-018` — athletics:programming-variety
- **DON'T:** DO NOT repeat the exact same movement pattern without stimulus variation across training sessions.
- **WHEN (Context/Regime):** During repetitive technical or strength training blocks (e.g., identical weightlifting lifts or batting drills) lacking stimulus variation.
- **WHY IT BREAKS:** Lack of varied neuromuscular stimulation causes central nervous system adaptation to the fixed movement pattern, stalling athletic progress at a performance plateau.
- **PROOF:** Monotonous program overtraining occurs in repetitive activities such as certain weightlifting or baseball batting routines, causing a performance plateau from central nervous system adaptation due to lack of varied stimulation. ([source](https://en.wikipedia.org/wiki/Overtraining))

### `PERF-019` — athletics:training-load
- **DON'T:** DO NOT sustain high training volume or intensity that exceeds your body's recovery capacity.
- **WHEN (Context/Regime):** During sustained high-volume or high-intensity athletic blocks without commensurate recovery intervals.
- **WHY IT BREAKS:** Exceeding physiological recovery capacity prevents tissue and performance adaptation, shifting the athlete from positive progression into fitness loss and multi-week unexplained underperformance (overtraining syndrome).
- **PROOF:** Chronic overwork-type overtraining halts progress, causes loss of strength and fitness, and produces overtraining syndrome (unexplained underperformance lasting ~2 weeks even after adequate rest), affecting up to 10% of elite endurance athletes and 10% of American college swimmers. ([source](https://en.wikipedia.org/wiki/Overtraining))

### `PERF-020` — athletics_longevity
- **DON'T:** DO NOT defer building a foundational base of strength training until elderly age under the assumption that hypertrophy capacity can be created just as easily later.
- **WHEN (Context/Regime):** Lifespan strength programming prior to elderly age.
- **WHY IT BREAKS:** The capacity to generate new myonuclei during overload is impaired in the elderly; by contrast, myonuclei added during earlier strength training are protected from the high apoptotic activity of inactive tissue, persist through prolonged disuse atrophy, retard atrophy, and act as a cellular substrate for rapid retraining.
- **PROOF:** 2010 in vivo muscle-fiber imaging study showing overload adds persistent, apoptosis-resistant myonuclei prior to major hypertrophy and noting that the ability to create myonuclei is impaired in elderly subjects. ([source](https://fitness.stackexchange.com/a/22310))

### `PERF-021` — athletics_longevity
- **DON'T:** DO NOT perform knuckle push-ups daily over many years as a chronic training staple.
- **WHEN (Context/Regime):** Long-term, high-frequency (multi-year daily) bodyweight conditioning.
- **WHY IT BREAKS:** Chronic compressive stress on the hand bones stimulates progressive calcium deposits along the knuckles and phalanges alongside persistent joint overload; over years, excessive calcification and joint stress can prevent full hand opening and induce knuckle arthritis.
- **PROOF:** Bone-remodeling hazard noted for excessive multi-year knuckle push-ups: pronounced calcium accumulation at knuckles and phalanges, restricted hand opening, and arthritis. ([source](https://fitness.stackexchange.com/a/4486))

### `PERF-022` — athletics_recovery
- **DON'T:** DO NOT assume strength is preserved during a 2-week training layoff just because muscle size appears unchanged.
- **WHEN (Context/Regime):** During short-term muscle unloading or complete training inactivity lasting ~14 days.
- **WHY IT BREAKS:** Even before measurable muscle fiber atrophy or fiber-type shifts occur, neural degeneration degrades muscle function and reduces strength while resting plasma cortisol rises significantly—creating an endocrine environment favorable to impending muscle atrophy.
- **PROOF:** NASA-followup unloading study measuring muscle fibers and blood work after 14 days of inactivity found unchanged fiber size and fiber-type distribution alongside significantly elevated resting plasma cortisol and reduced muscle function attributed to neural degeneration. ([source](https://fitness.stackexchange.com/a/4121))

### `PERF-023` — athletics_recovery
- **DON'T:** DO NOT rely on stretching or warming up to prevent Delayed Onset Muscle Soreness (DOMS), nor target lactic acid clearance as the remedy.
- **WHEN (Context/Regime):** Programming intense resistance or anaerobic workouts to prevent multi-day post-exercise soreness (DOMS).
- **WHY IT BREAKS:** Post-exercise lactate levels show little correlation with soreness felt days later and muscle-spasm hypotheses are refuted; DOMS stems from actual muscle cell damage and metabolite release into surrounding tissue, which stretching and warm-ups do not prevent (only gradual intensity progression mitigates soreness).
- **PROOF:** Cited DOMS literature (including Nosaka) refuting lactic-acid and muscle-spasm hypotheses, attributing soreness to actual muscle cell damage and metabolite release, and showing stretching and warm-ups fail to prevent it. ([source](https://fitness.stackexchange.com/a/11687))

### `PERF-024` — biomechanics_diagnostics
- **DON'T:** DO NOT rely solely on a side-profile camera angle when filming your running gait to diagnose form errors.
- **WHEN (Context/Regime):** Video-analyzing running form and foot strike on a treadmill or track.
- **WHY IT BREAKS:** A sagittal (side-only) camera projection hides mediolateral alignment, making it impossible to judge whether feet land straight ahead or deviate left and right.
- **PROOF:** Treadmill slow-motion gait review noting that side-view-only footage could not reveal left/right foot deviation or whether feet struck straight on. ([source](https://fitness.stackexchange.com/a/410))

### `PERF-025` — biomechanics_injury
- **DON'T:** DO NOT attempt knuckle push-ups if you have weak wrists or cannot yet perform open-palm push-ups.
- **WHEN (Context/Regime):** Push-up progression in trainees with underdeveloped wrist strength or forearm balance.
- **WHY IT BREAKS:** Supporting weight on the knuckles shifts greater balance and stabilization demand onto the forearms and wrists; weak wrists lose balance under load and collapse into acute wrist sprains.
- **PROOF:** Comparison of open-palm vs. knuckle push-up mechanics noting elevated forearm balance demand on knuckles and wrist-sprain risk upon losing balance. ([source](https://fitness.stackexchange.com/a/4486))

### `PERF-026` — biomechanics_injury
- **DON'T:** DO NOT perform shallow half-squats under the belief that limiting squat depth spares your knees.
- **WHEN (Context/Regime):** Loaded barbell squatting for lower-body strength or knee-injury prevention.
- **WHY IT BREAKS:** Stopping at a half-squat fails to distribute exercise force into the glutes and hamstrings (the body's largest posterior-chain muscles), concentrating load directly on the knee joint itself rather than absorbing force muscularly.
- **PROOF:** Biomechanical contrast between full squats (loading glutes and hamstrings) and half-squats (isolating force onto the knee joint and causing injury). ([source](https://fitness.stackexchange.com/a/3471))

### `PERF-027` — biomechanics_injury
- **DON'T:** DO NOT substitute Smith-machine squats for free-weight barbell squats assuming a guided bar path is safer for the knees.
- **WHEN (Context/Regime):** Programming loaded squats for knee stability, lower-body strength, or rehabilitation.
- **WHY IT BREAKS:** Locking the barbell onto a fixed track constrains natural anatomical bar travel and forces the knees and hips into unnatural movement patterns under load, causing joint injury.
- **PROOF:** Answer explicitly identifies Smith-machine squats as forcing unnatural movement patterns that lead to knee injury compared with properly performed free-weight squats. ([source](https://fitness.stackexchange.com/a/3471))

### `PERF-028` — biomechanics_mobility
- **DON'T:** DO NOT program overhead squat loads based on front-squat leg strength when latissimus, upper trapezius, or pectoral tightness restricts overhead mechanics.
- **WHEN (Context/Regime):** Progressing from strong front squats (e.g., 175×15) to loaded overhead squats.
- **WHY IT BREAKS:** Because the latissimus spans from the iliac crest/lower back to the anterior humerus, tight lats restrict shoulder, spine, and pelvic motion; tight upper traps block scapular downward/rotational movement overhead; and tight pectorals pull the shoulders forward out of neutral—creating shoulder impingement and positional failure at weights far below leg strength.
- **PROOF:** Anatomical diagnosis explaining why a lifter easily front-squatting 175×15 fails 175×1 overhead: lat, upper-trap, and pectoral restrictions mechanically block overhead alignment and cause impingement. ([source](https://fitness.stackexchange.com/a/11388))

### `PERF-029` — biomechanics_running
- **DON'T:** DO NOT run with a heel strike on a fully extended leg, even when wearing cushioned running shoes.
- **WHEN (Context/Regime):** Training or pace running where cushioned footwear masks impact feel.
- **WHY IT BREAKS:** Landing on the heel with a fully extended knee prevents the leg musculature from flexing to absorb ground-reaction forces, leaving nothing but the heel to take impact and transmitting shock straight up into the knee joint.
- **PROOF:** Slow-motion treadmill video comparison revealing that straight-leg heel striking in shoes eliminated muscular shock absorption and explained persistent knee pain, which a bent-knee forefoot strike alleviated. ([source](https://fitness.stackexchange.com/a/410))

### `PERF-030` — biomechanics_running
- **DON'T:** DO NOT switch abruptly to full-volume forefoot running without allowing a multi-week calf-conditioning transition.
- **WHEN (Context/Regime):** Changing running mechanics from a heel strike to a ball-of-foot (forefoot) strike.
- **WHY IT BREAKS:** Shifting initial ground contact to the forefoot transfers impact absorption from the skeletal heel into the calf musculature, causing calf overload and pain over the 4+ weeks required to build adequate calf capacity.
- **PROOF:** Four-week forefoot running transition log documenting calf pain and incomplete calf muscular adaptation even after four weeks of deliberate forefoot landing. ([source](https://fitness.stackexchange.com/a/410))

### `PERF-031` — cognitive-bias:self-assessment
- **DON'T:** DO NOT rely on self-assessments or post-task performance estimates to gauge competence in a specific skill domain.
- **WHEN (Context/Regime):** When evaluating low-ability performers or comparing self-rated capability against objective skill in domains such as reasoning, medicine, aviation, or coursework.
- **WHY IT BREAKS:** Due to the Dunning–Kruger effect, people with low domain ability systematically inflate assessments of their own skill while high performers tend to underestimate theirs, severing the link between self-perceived and objective performance.
- **PROOF:** Dunning and Kruger (1999) and subsequent studies across logic, grammar, medicine, aviation, driving, and school exams showed that comparing self-estimated quiz performance against objective scores reveals systematic overestimation by low performers and underestimation by high performers. ([source](https://en.wikipedia.org/wiki/Dunning%E2%80%93Kruger_effect))

### `PERF-032` — cognitive-performance:decision-making
- **DON'T:** DO NOT spend daily decision capacity on trivial routine choices (such as varying everyday outfits) ahead of consequential judgments.
- **WHEN (Context/Regime):** During long uninterrupted sessions of sequential choices or when scheduling high-stakes trade-offs late in a decision-heavy day.
- **WHY IT BREAKS:** Taking multiple consecutive decisions induces decision fatigue, progressively impairing executive judgment and triggering irrational trade-offs even though individuals psychologically want and fight for more options.
- **PROOF:** Decision fatigue degrades choice quality after prolonged decision-making sessions, causing irrational trade-offs and poor purchases; figures such as Barack Obama, Steve Jobs, and Mark Zuckerberg reduced everyday clothing to one or two outfits to restrict daily decision volume. ([source](https://en.wikipedia.org/wiki/Decision_fatigue))

### `PERF-033` — injury_rehabilitation
- **DON'T:** DO NOT take NSAIDs (such as ibuprofen) immediately after an acute muscle pull or when pain occurs only in specific positions with pain-free rest.
- **WHEN (Context/Regime):** Early-stage management of a minor acute muscle strain or non-inflammatory positional pain.
- **WHY IT BREAKS:** Initial inflammation is biologically required to heal an acute injury, so suppressing it immediately interferes with repair; when pain is strictly positional rather than constant soreness and does not disrupt sleep or rest, persistent inflammation is absent and NSAIDs provide zero recovery benefit while masking pain.
- **PROOF:** Injury-recovery analysis distinguishing beneficial early acute inflammation from detrimental persistent inflammation and explaining why positional-only pain without resting soreness gains no healing benefit from painkillers. ([source](https://fitness.stackexchange.com/a/7135))

### `PERF-034` — injury_rehabilitation
- **DON'T:** DO NOT run for cardiovascular exercise while recovering from an acute shoulder or scapular injury.
- **WHEN (Context/Regime):** Maintaining aerobic conditioning or burning fat while resting an upper-body (posterior shoulder/scapular) injury.
- **WHY IT BREAKS:** Running transmits repetitive ground-impact shock vertically through the torso and shoulder girdle, aggravating painful scapular and shoulder structures (unlike walking, which elevates heart rate without impact shock).
- **PROOF:** Shoulder-injury recovery guidance explicitly warning against running due to impact shock to the injured rear shoulder blade and recommending low-impact walking instead. ([source](https://fitness.stackexchange.com/a/1825))

### `PERF-035` — instructional-design:scaffolding
- **DON'T:** DO NOT continue heavy, novice-oriented instructional guidance once learners have acquired substantial prior domain knowledge.
- **WHEN (Context/Regime):** When teaching or training learners who have progressed from novice status to holding developed domain schemas and prior task knowledge.
- **WHY IT BREAKS:** Under the expertise reversal effect, detailed instructional scaffolding conflicts with or impedes the fluent schemas experts already possess, causing well-guided instruction to reduce performance below that of minimally guided practice.
- **PROOF:** Slava Kalyuga's research on the expertise reversal effect (an aptitude-by-treatment interaction) demonstrates that instructional guidance essential for novices to form long-term memory schemas yields neutral or negative performance consequences compared to reduced guidance in experienced learners. ([source](https://en.wikipedia.org/wiki/Expertise_reversal_effect))

### `PERF-036` — interdisciplinary_reasoning
- **DON'T:** Do not force every multi-causal problem through a single specialist framework ("man with a hammer syndrome") while scorning or ignoring insights from other disciplines.
- **WHEN (Context/Regime):** Analyzing complex real-world systems that span psychology, economics, law, or physical sciences rather than sitting inside one narrow academic silo.
- **WHY IT BREAKS:** Treating every problem as a nail for one disciplinary hammer blinds practitioners to decisive cross-domain causal mechanisms and destroys long-term credibility when other disciplines' effects dominate outcomes.
- **PROOF:** Charlie Munger speech "The Psychology of Human Misjudgement": Munger cites B.F. Skinner reducing all academia/human behavior to operant conditioning while scorning competing thinkers, and Yale law professor Blanchard ("he thinks declaratory judgments will cure cancer"), noting that all reality must respect all other reality. ([source](https://www.youtube.com/watch?v=pqzcCfUglws))

### `PERF-037` — judgment:retrospective-analysis
- **DON'T:** DO NOT evaluate ex-ante decision quality, clinical judgment, or accident responsibility using post-outcome intuition about what was predictable.
- **WHEN (Context/Regime):** During post-mortems, clinical trial evaluations, historical reviews, or legal liability assessments after an outcome has already occurred.
- **WHY IT BREAKS:** Knowing the outcome retroactively distorts memory of what was actually known or believed beforehand, creating a false sense of ex-ante predictability that produces unfair blame assignment and misplaced confidence in future forecasting.
- **PROOF:** Hindsight bias ('creeping determinism' / 'knew-it-all-along') distorts memories of pre-event beliefs in historians analyzing battles, physicians recalling clinical trials, and jurors/courts assigning responsibility for accidents, inflating overconfidence in future predictions. ([source](https://en.wikipedia.org/wiki/Hindsight_bias))

### `PERF-038` — learning:retention
- **DON'T:** DO NOT rely on single-pass learning without scheduled conscious review when long-term recall is required.
- **WHEN (Context/Regime):** Across days to weeks following initial exposure to new factual or procedural material.
- **WHY IT BREAKS:** Time-dependent memory transience erodes unreinforced memory traces, halving retention within days or weeks unless conscious review strengthens memory trace durability.
- **PROOF:** The Ebbinghaus forgetting curve shows that memory retention declines through transience over time, with humans tending to halve their memory of newly learned knowledge within days or weeks unless they consciously review the material. ([source](https://en.wikipedia.org/wiki/Forgetting_curve))

### `PERF-039` — learning:study-strategy
- **DON'T:** DO NOT spend study periods solely on passive reading or passive review instead of challenging active memory retrieval practice.
- **WHEN (Context/Regime):** When structuring study sessions aimed at durable long-term recall rather than brief short-term familiarity.
- **WHY IT BREAKS:** Long-term memory consolidation depends on effortful retrieval from memory rather than passive exposure; relying solely on reading eliminates retrieval-driven strengthening and leaves retention weak.
- **PROOF:** Research on the testing effect demonstrates that devoting learning time to retrieving prior knowledge from memory—especially with memory-challenging tests—produces superior long-term retention compared to passive reading or studying alone. ([source](https://en.wikipedia.org/wiki/Testing_effect))

### `PERF-040` — medicine:acute-treatment
- **DON'T:** DO NOT administer sodium bicarbonate or mannitol early in rhabdomyolysis before urine output is established or in place of large-volume intravenous fluids.
- **WHEN (Context/Regime):** During initial emergency resuscitation of acute rhabdomyolysis prior to establishing urine output.
- **WHY IT BREAKS:** Early sodium bicarbonate and mannitol lack clinical evidence of benefit and are discouraged prior to restoring urine flow; delaying or substituting them for aggressive IV fluids worsens myoglobin-induced acute kidney injury.
- **PROOF:** Large quantities of IV fluids (and dialysis/hemofiltration in severe cases) are the mainstay of rhabdomyolysis treatment, whereas sodium bicarbonate and mannitol are poorly supported by evidence and discouraged early by some guidelines before urine output is established. ([source](https://en.wikipedia.org/wiki/Rhabdomyolysis))

### `PERF-041` — medicine:diagnostics
- **DON'T:** DO NOT dismiss a urine dipstick positive for 'blood' that shows zero red blood cells on microscopy without measuring serum creatine kinase (CK).
- **WHEN (Context/Regime):** When evaluating dark urine or suspected muscle injury after crush trauma, heat stroke, seizure, or prolonged exertion.
- **WHY IT BREAKS:** Free myoglobin from lysed skeletal muscle triggers the dipstick blood reaction without intact erythrocytes; misinterpreting the negative microscopy delays large-volume IV fluid resuscitation needed to prevent acute kidney injury and death.
- **PROOF:** Rhabdomyolysis diagnosis is supported by a urine test strip positive for 'blood' despite zero red blood cells under microscopy, alongside blood CK > 1000 U/L (severe disease > 5000–15000 U/L). ([source](https://en.wikipedia.org/wiki/Rhabdomyolysis))

### `PERF-042` — peer-review
- **DON'T:** DO NOT embed complaints about authors' default pronoun assumptions (e.g., calling a female reviewer "he") into your official peer-review assessment of a manuscript without explicitly separating it from your reviewer role.
- **WHEN (Context/Regime):** When responding as an anonymous peer reviewer to an author rebuttal that uses incorrect gendered pronouns.
- **WHY IT BREAKS:** A peer reviewer's institutional mandate is strictly limited to evaluating academic value and scientific correctness; mixing personal grievances about author phrasing into the scientific review blurs role boundaries and undermines the perceived objectivity of the technical critique.
- **PROOF:** When authors wrote "the reviewer and his concerns" in a rebuttal, a female reviewer is advised that objecting to communicative behavior is acting as an activist rather than a reviewer evaluating scientific correctness, and must be explicitly separated if raised to the editor. ([source](https://academia.stackexchange.com/a/119401))

### `PERF-043` — performance:arousal-regulation
- **DON'T:** DO NOT escalate physiological or mental arousal continuously under the assumption that higher pressure always improves performance.
- **WHEN (Context/Regime):** When managing stress, pressure, or stimulation levels before or during demanding cognitive or physical execution.
- **WHY IT BREAKS:** Because the arousal-performance curve is bell-shaped rather than monotonic, pushing arousal past the optimal peak impairs execution and drops performance.
- **PROOF:** The Yerkes–Dodson law (1908) establishes an empirical inverted bell-shaped relationship between arousal and performance: performance increases with physiological or mental arousal only up to a point, after which higher arousal degrades performance. ([source](https://en.wikipedia.org/wiki/Yerkes%E2%80%93Dodson_law))

### `PERF-044` — performance:sleep
- **DON'T:** DO NOT routinely restrict sleep below 7 hours per night for adults (or 8–16 hours for children/teenagers, 9–11 hours for school-aged children).
- **WHEN (Context/Regime):** Across acute 1–2 day deficits or chronic multi-week schedules where sustained alertness, learning, or metabolic health is required.
- **WHY IT BREAKS:** Sleep is required for neural recovery, emotional regulation, and metabolic balance; sustained sleep debt degrades attention and mood while driving biological wear resembling accelerated aging and long-term neurodegeneration.
- **PROOF:** The US National Sleep Foundation recommends >=7h/night for adults, 8–16h for children/teens, and 9–11h for school-aged children; chronic sleep insufficiency (affecting ~1/3 of the population) causes attentional lapses, cognitive decline, mood disturbances, and biological wear akin to accelerated aging and neurodegenerative changes. ([source](https://en.wikipedia.org/wiki/Sleep_deprivation))

### `PERF-045` — planning:estimation
- **DON'T:** DO NOT forecast completion times, costs, risks, or benefits of your own future tasks using internal optimistic estimates rather than past similar-task durations or outside observers' estimates.
- **WHEN (Context/Regime):** When estimating timelines, budgets, risks, and payoffs for a task or project you are personally executing.
- **WHY IT BREAKS:** The planning fallacy induces asymmetric inside-view optimism that ignores known base rates from similar past tasks, systematically producing time overruns, cost overruns, and benefit shortfalls.
- **PROOF:** Kahneman and Tversky (1979) and Lovallo and Kahneman (2003) showed that individuals underestimate time, costs, and risks while overestimating benefits for their own tasks even when knowing similar past tasks took longer—whereas outside observers exhibit the opposite, pessimistic bias. ([source](https://en.wikipedia.org/wiki/Planning_fallacy))

### `PERF-046` — problem-solving:cognitive-rigidity
- **DON'T:** DO NOT automatically apply a previously successful multi-step solution template to new problems without checking whether a simpler direct method exists.
- **WHEN (Context/Regime):** Immediately after solving a streak of similar problems using one habitual technique (the Einstellung / problem-solving set regime).
- **WHY IT BREAKS:** Repeated use of one method induces a mechanized mental set (the Einstellung effect) in which prior experience actively blocks perception of simpler, more appropriate problem-solving paths.
- **PROOF:** In Luchins' (1942) water jar experiments, subjects who solved a series of problems using the same multi-jar procedure continued applying that complex procedure to later problems where a much simpler solution existed. ([source](https://en.wikipedia.org/wiki/Einstellung_effect))

### `PERF-047` — publishing
- **DON'T:** DO NOT use unattributed collective phrasing (e.g., "the authors thank God") in a co-authored paper's acknowledgments when only a subset of authors endorses a personal or religious thanks.
- **WHEN (Context/Regime):** When co-authoring a scientific paper in a discipline with active ideological or religious controversies (such as intelligent design).
- **WHY IT BREAKS:** Blanket collective acknowledgments misrepresent non-participating co-authors as endorsing the religious statement in a politically sensitive field, whereas scoping the acknowledgment explicitly to the individual author preserves accuracy and prevents misattribution without risking co-author credibility.
- **PROOF:** In a field with an ongoing intelligent design controversy, a non-religious PhD student feared career harm from a religious supervisor's wish to thank God; attributing the thanks only to the specific author ("X is grateful...") isolates the personal statement without harming co-authors. ([source](https://academia.stackexchange.com/a/77448))

### `PERF-048` — reading-comprehension
- **DON'T:** DO NOT read dense academic papers on an internet-connected device or chase citations and unfamiliar terms mid-read as soon as you encounter them.
- **WHEN (Context/Regime):** When reading unfamiliar or citation-dense scientific literature to achieve deep comprehension rather than surface skimming.
- **WHY IT BREAKS:** Immediate lookup triggers recursive context-switching across multiple nested introductions and definitions, fragmenting attention and preventing mental synthesis—especially wastefully because the answers to early questions frequently appear later in the very same paper.
- **PROOF:** Switching mid-paper to cited references and Wikipedia leaves a researcher having skimmed only 2-4 introductions/conclusions in an hour with no retention; printing a hard copy, leaving computer/phone behind, logging questions in margins, and reading Abstract -> Conclusion -> body prevents the rabbit hole because later sections usually answer those questions. ([source](https://academia.stackexchange.com/a/68608))

### `PERF-049` — sports_nutrition
- **DON'T:** DO NOT calculate daily protein targets from total scale bodyweight instead of lean body mass.
- **WHEN (Context/Regime):** Setting daily maintenance (0.5 g/lb) or hypertrophy (1 g/lb) protein targets, especially when carrying significant body fat or recovering from injury.
- **WHY IT BREAKS:** Body fat does not drive skeletal-muscle protein requirements; scaling protein intake to total scale weight overprescribes protein relative to actual lean tissue demand (a 250 lb and 215 lb person with identical 165 lb lean mass require the same 83 g to maintain or 165 g to grow).
- **PROOF:** Worked example comparing a 250 lb and a 215 lb individual with identical 165 lb lean body mass, showing identical 83 g maintenance and 165 g muscle-gain protein targets. ([source](https://fitness.stackexchange.com/a/1825))
