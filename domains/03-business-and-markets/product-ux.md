# Product Design, UX & Human Factors (`134` walls · `3` code-provable [2.2%] · `131` informal-only · `32` Diamond S3)

> Dark patterns, feature creep, mode errors, alarm fatigue & onboarding traps  
> Pillar: [Business, Finance, Sales & Law](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (55)

### `UX-112` — medical_device_ui_concurrency (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER rely on shared cursor-position state flags to infer that prescription or form editing is finished during asynchronous hardware transitions
- **WHEN:** Coupling interactive operator text/form editors with multi-second concurrent hardware actuation loops in medical or industrial equipment
- **WHY:** Expert operators type faster than electro-mechanical settling windows (8s); an edge-triggered 'visited command line' boolean races with concurrent edits, silently leaving hardware actuators configured for the stale pre-edit state.
- **PROOF:** Leveson & Turner, 'An Investigation of the Therac-25 Accidents -- Part III' (IEEE Computer 1993 / MIT 6.033): when an operator edited mode/energy and returned to the command line within the 8-second magnet-setting window, the shared data-entry completion variable only indicated the cursor had visited the command line—not that it remained unedited—causing Datent to skip re-reading edits and deliver lethal unattenuated radiation overdoses. ([source](https://web.mit.edu/6.033/2004/wwwdocs/papers/Therac_3.html))

### `UX-134` — medical_device_ui (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER allow cursor-backtracking UI edits to mutate shared mode/energy variables asynchronously during a multi-second hardware setup loop without re-indexing all calibration tables.
- **WHEN:** When fast typists can use terminal cursor-up or field-backtrack keys to correct parameters while slow physical actuators (magnets, valves, motors) are still initializing.
- **WHY:** If the setup routine clears its edit-detection flag after an initial delay pass, rapid cursor edits completed within the multi-second actuator window update the screen and turntable byte while leaving beam-current calibration tables stuck at un-attenuated 25 MeV X-ray power with the flattening filter rotated out.
- **PROOF:** Leveson & Turner, Safeware Appendix A (March 21, 1986, East Texas Cancer Center, Tyler, TX): an experienced Therac-25 operator typed "x", hit up-arrow to edit to "e", and returned to the command line within the 8-second bending-magnet setup window; `Ptime` cleared `bending magnet flag` on pass one and missed the edit, delivering 16,500-25,000 rads instead of 180 rads and killing the patient on May 1, 1986. ([source](https://www.se.rit.edu/~swen-342/resources/Leveson%20-%20The%20Therac%2025%20-%20Safeware%20System%20Safety%20and%20Computers.pdf))

### `UX-108` — mode_confusion_controls (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER decouple linked ('ganged') multi-actuator controls as an implicit side effect of transferring station ownership one channel at a time on a touchscreen
- **WHEN:** Implementing touchscreen control surfaces for coupled physical actuators (dual engines, twin shafts, synchronized valves, or paired motors) across distributed stations
- **WHY:** Splitting a coupled control across sequential per-channel UI transfers breaks invariant symmetry without physical lever mismatch cues, producing severe uncommanded torque/yaw even though rudder or steering indicators show neutral.
- **PROOF:** NTSB MAR-19-01 (DCA17PM024) and ProPublica investigation (Dec 20, 2019): transferring propulsion control from helm to lee helm required transferring port and starboard shafts separately via dropdowns, silently unganging the two throttles; when ordered to slow to 10 knots, the lee helmsman slowed only the port shaft while starboard stayed near 20 knots, turning the USS John S. McCain >45 degrees into tanker Alnic MC while rudders read 0 degrees. ([source](https://features.propublica.org/navy-uss-mccain-crash/navy-installed-touch-screen-steering-ten-sailors-paid-with-their-lives/))

### `UX-119` — choice_architecture (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat higher browsing stop-rates or dwell time after expanding catalog options as proof of higher purchase conversion
- **WHEN:** A/B testing an expanded SKU, pricing tier, or menu array where top-of-funnel engagement and clicks rise simultaneously
- **WHY:** Extensive option arrays attract exploratory curiosity (raising top-of-funnel stop rates) while inducing comparison overload and anticipated regret at commitment time, driving shoppers to defer or abandon checkout rather than choose among near-substitutes.
- **PROOF:** Iyengar & Lepper (2000) Draeger's Market field experiment (N = 502 passersby, 249 tasters): 60% (145/242) stopped at the 24-jam display vs. 40% (104/260) at the 6-jam display (p < .001), yet only 3% (4) purchased vs. nearly 30% (31) in the 6-jam condition (X2 = 32.34, p < .0001). ([source](https://faculty.washington.edu/jdb/345/345%20Articles/Iyengar%20%26%20Lepper%20(2000).pdf))

### `UX-120` — onboarding_and_workflows (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT maximize option breadth in self-serve workflows assuming users who convert are equally satisfied with their selection
- **WHEN:** Designing template pickers, configuration wizards, or optional task selectors presenting 20+ comparable alternatives
- **WHY:** Extensive arrays push choosers into hurried satisficing while inflating perceived personal responsibility for missing the hypothetical best option, degrading output quality and elevating post-decision regret even among users who complete the flow.
- **PROOF:** Iyengar & Lepper (2000) Study 2 (N = 193 Stanford students) and Study 3: 74% (of 70) completed the optional essay with 6 topic choices vs. 60% (of 123) with 30 choices (p < .05), limited-choice students wrote higher-quality essays (F(1,124) = 4.18, p < .05), and Study 3 participants chose from 6 vs. 30 chocolates with higher subsequent satisfaction. ([source](https://faculty.washington.edu/jdb/345/345%20Articles/Iyengar%20%26%20Lepper%20(2000).pdf))

### `UX-126` — maritime_helm_ui (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow a secondary operator station to unilaterally seize safety-critical steering or control authority without explicit two-way confirmation at the currently active station, even in backup manual mode.
- **WHEN:** When designing multi-station helm, crane, or industrial control consoles that support both coordinated handoffs and a single-press backup manual override.
- **WHY:** Under high-stress crew reconfiguration, a secondary operator attempting a transfer or hitting a backup override silently strips steering authority from the primary operator without tactile warning; the primary operator perceives mechanical steering failure, stops applying corrective helm, and triggers erratic control ping-ponging across stations.
- **PROOF:** NTSB Marine Accident Report NTSB/MAR-19/01 (August 21, 2017 collision between USS John S. McCain and tanker Alnic MC, 10 sailors killed, 48 injured, >$100M damage): operating IBNS steering in backup manual mode permitted an unintentional unilateral transfer of steering from helm to lee helm around 0521, and subsequent emergency-override button presses shifted steering three times in 16 seconds before the 05:23:58 collision. ([source](https://www.ntsb.gov/investigations/accidentreports/reports/mar1901.pdf))

### `UX-130` — emergency_alert_ux (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on a generic single-operator yes/no confirmation modal as the final safety gate for irreversible or mass-panic dispatch actions.
- **WHEN:** When operators confirm both simulated drills and live emergency transmissions using an identical single-user confirmation dialog.
- **WHY:** Because operators routinely click "Yes" on identical prompts during drills, confirmation degrades into a muscle-memory reflex; worse, an operator experiencing confirmation bias during a perceived real emergency clicks "Yes" deliberately unless gated by an independent two-person authorization or distinct hardware/code challenge.
- **PROOF:** FCC Preliminary Report DOC-348923A1 (January 13, 2018, Hawaii False Ballistic Missile Alert): after selecting the live missile template at 08:07 AM, the lone HI-EMA officer clicked "yes" to the prompt "Are you sure that you want to send this Alert?" with no two-person verification rule, triggering statewide panic across Hawaii. ([source](https://docs.fcc.gov/public/attachments/DOC-348923A1.pdf))

### `UX-135` — medical_device_ui (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT surface cryptic internal numeric fault codes alongside a low-priority pause state that allows one-key resumption of hazardous output.
- **WHEN:** When safety-critical clinical or industrial consoles experience frequent nuisance pauses and expose a single-key "Proceed" override after developer error codes.
- **WHY:** Habitual harmless halts condition operators to treat pauses as routine throughput friction and reflexively hit "Proceed"; when an opaque fault code masks a catastrophic overdose paired with a misleading underdose readout, single-key resumption repeats the lethal exposure.
- **PROOF:** Leveson & Turner, Safeware Appendix A (March 21, 1986, ETCC Tyler, TX): Therac-25 halted with undocumented "malfunction 54" ("dose input 2" meaning too high or too low) and showed 6 monitor units delivered of 202 requested; accustomed to frequent benign pauses, the operator pressed "P" (Proceed), delivering a second massive overdose before the patient pounded on the shielded room door. ([source](https://www.se.rit.edu/~swen-342/resources/Leveson%20-%20The%20Therac%2025%20-%20Safeware%20System%20Safety%20and%20Computers.pdf))

### `UX-138` — paywall_sequencing (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER drop new consumer mobile app users into an open explore-first free browse mode before showing the paywall after personalized onboarding.
- **WHEN:** When configuring onboarding and Superwall or RevenueCat paywall triggers for consumer AI and beauty/utility mobile apps.
- **WHY:** Unrestricted free exploration dissipates the peak intent created during personalized onboarding and lets curiosity-driven TikTok traffic bounce without ever confronting a purchase decision.
- **PROOF:** Nicole Cheung (Glam Up & Sprout, $150K+/mo MRR each, 1M users in 6 months) ran Superwall A/B tests showing that placing a hard paywall immediately after personalized onboarding beat an explore-first layout by 50% in conversion rate. ([source](https://www.youtube.com/watch?v=32vqaJa90kw))

### `UX-140` — mobile_onboarding_paywalls (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER let users freely explore a habit or utility mobile app before presenting the paywall
- **WHEN:** Designing onboarding and paywall placement for an iOS consumer habit or utility app
- **WHY:** Once users sample the free core utility, urgency evaporates and upgrade rates collapse; placing a hard paywall immediately after an onboarding flow that frames and agitates the user's pain multiplies conversion.
- **PROOF:** Steven Cravotta (Puff Count) saw poor conversion letting users try the quit-vaping app for free before the paywall, and jumped free-to-paid conversion to 20-25% ($40K+ MRR) by switching to a hard paywall right after problem-agitating onboarding. ([source](https://www.youtube.com/watch?v=hKqLceTPLWM))

### `UX-141` — ai_workflow_ux (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT ship a ComfyUI-style node-graph editor as the primary interface for domain professionals like architects and designers
- **WHEN:** Building an AI image or rendering SaaS for non-engineer vertical practitioners who want fast client deliverables
- **WHY:** Exposing node wiring and raw prompt engineering forces domain users to learn ML plumbing instead of getting client-ready output, stalling revenue near zero for years even when the underlying generation model is strong—until replaced by a guided conversational assistant.
- **PROOF:** Piotr Obidowski spent 5 months building a flexible node-based editor for Visualizee and stayed stuck at $100–$150/month for 2 years; ripping out the node editor for a ChatGPT-style assistant ("Vizzy") that asks follow-up questions scaled revenue to ~$10K/month ($8K+ MRR). ([source](https://www.youtube.com/watch?v=TUN8Y8__QGU))

### `UX-148` — mobile_monetization_paywalls (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER gate a consumer habit-tracker or gamified mobile app behind an immediate hard paywall before users can experience or share the core loop.
- **WHEN:** Monetizing consumer habit, wellness, or gamified mobile apps that rely on organic peer sharing.
- **WHY:** Forcing a hard paywall upfront prevents casual users from testing or sharing the product, strangling organic word-of-mouth loops before conversion can compound.
- **PROOF:** Edwin (Levla, $20K/month habit tracker) rejected the conventional X/Twitter hard-paywall playbook in favor of a soft paywall with free trials, noting immediate hard paywalls kill organic word-of-mouth sharing loops. ([source](https://www.youtube.com/watch?v=_QlLLz8TbzQ))

### `UX-150` — paywall_onboarding (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER show a cold subscription paywall on first app open before walking the user through a multi-step diagnostic onboarding flow.
- **WHEN:** When converting cold TikTok or Instagram ad traffic on consumer AI self-improvement or utility apps.
- **WHY:** Ad-click visitors have zero sunk investment or proof of tailored relevance; hitting them with a paywall before generating a personalized insight craters trial-to-paid conversion and breaks CAC payback.
- **PROOF:** Will Baker (Glowly) routes users through a 12-to-15-step onboarding funnel that computes a personalized insight right before the paywall, lifting conversion to sustain ~$16 CAC vs $30-$35 LTV. ([source](https://www.youtube.com/watch?v=zrsGDDLP7WM))

### `UX-155` — mobile_paywall_timing_and_churn (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER expose the core AI output for free before a hard paywall on single-session curiosity mobile apps
- **WHEN:** Monetizing consumer mobile AI apps (face rating, texting help, quick diagnostics) acquired via viral short-form video trends
- **WHY:** Once a user satisfies their immediate curiosity with one free scan or reply, motivation collapses and they churn permanently without ever converting to a paid trial.
- **PROOF:** Blake Anderson (RizzGPT / PlugAI, Umax, Cal AI) relied on interactive onboarding quizzes and Superwall-tested hard paywalls placed immediately after a user uploads a selfie or chat screenshot—before showing results—specifically because curiosity-driven viral apps suffer rapid 1-to-2-session churn if users get their answer upfront. ([source](https://www.youtube.com/watch?v=5u9u8yzPEpA))

### `UX-158` — mobile_paywall_architecture (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER launch a paid-TikTok-acquired consumer mobile AI app with a soft paywall or multi-day free trial.
- **WHEN:** When acquiring cold mobile app users via paid TikTok ads rather than free organic search.
- **WHY:** Paid ad networks require immediate cash payback; hiding monetization behind 3-to-7-day trials delays revenue collection, cuts Day-1 ARPU, and starves ad budgets before trial conversions arrive.
- **PROOF:** Timo Köhler scaled ChartDetector AI to $50K-$56K/month working ~20 hours/month by enforcing an aggressive hard paywall on first open with zero free trials after outcome-based onboarding, maintaining ~2.2x 7-day ROAS. ([source](https://www.youtube.com/watch?v=DPb-M0Vt4uI))

### `UX-159` — mobile_paywall_sequencing (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT place a mandatory account-registration or login screen ahead of the hard paywall after an interactive mobile-app onboarding quiz.
- **WHEN:** When designing the first-run onboarding and monetization funnel for a subscription consumer mobile app.
- **WHY:** Forcing account creation before showing the paywall introduces unnecessary authentication friction that breaks conversion momentum right after personalized-plan generation, leaking high-intent buyers before checkout.
- **PROOF:** Julian Gargicevich placed Gravl's hard paywall immediately after the onboarding quiz and personalized workout plan summary—before the user ever reaches the login screen—capturing his first paid subscriber within 10 minutes of launching ads and scaling to $400K/month across 70K+ subscribers. ([source](https://www.youtube.com/watch?v=2dfMUtHlQik))

### `UX-169` — paywall_onboarding_flows (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT drop users directly into a restricted free tier when they close your initial mobile onboarding paywall without triggering a reverse trial.
- **WHEN:** When designing the first-session paywall dismissal path and trial mechanics for a freemium subscription mobile app.
- **WHY:** Users who dismiss an upfront paywall before experiencing Pro utility never feel loss aversion for premium features, stranding paywall conversion below 1%—whereas granting a 7-day free Pro reverse trial hooks usage first and lifts paid conversion by an order of magnitude.
- **PROOF:** John McEvoy (Momego) initially converted just 0.5% of users after switching to subscriptions; across ~10 onboarding/paywall A/B tests—including a reverse trial offering 1 free week of Pro upon closing the paywall—conversion jumped 16x from 0.5% to 8%, scaling Momego to $30K+ MRR. ([source](https://www.youtube.com/watch?v=T5zMsTw8GWQ))

### `UX-171` — pricing_and_retention (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT price a two-player or couples consumer app on an individual per-seat subscription without a synchronized daily two-way habit loop.
- **WHEN:** When designing monetization and retention mechanics for a paired-user consumer app such as couples, roommate, or co-parenting tools.
- **WHY:** Individual billing creates friction because if one partner declines to pay or cancels, the remaining partner loses shared utility and churns—collapsing Day-30 retention into single digits unless billing covers the couple unit and a daily mutual loop anchors both users.
- **PROOF:** An Nayal (Flamme, -VlJIgj6gM4) saw Day-30 retention stall at 4.2% despite PR spikes before lifting D30 retention above 50% with a daily two-partner question habit loop and pricing per couple/household rather than per person. ([source](https://www.botsi.com/blog/price-power-an-nayal-flamme-retention-tiktok))

### `UX-173` — usage_based_pricing (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT lock intermittent utility or B2B calling tools behind mandatory recurring monthly per-seat subscriptions
- **WHEN:** When monetizing sporadic-use utilities like browser-based international calling or pay-per-use telecom tools
- **WHY:** Occasional callers and business teams reject paying monthly subscription fees for idle seats, causing pre-checkout abandonment and immediate post-call cancellation churn.
- **PROOF:** Denis Yurchak avoided rigid recurring subscriptions on Yadaphone, using pay-as-you-go minute credits plus $100 shared enterprise credit pools with zero per-seat fees—losing only 1 enterprise customer across dozens of tracked accounts. ([source](https://www.youtube.com/watch?v=88BbTpbWVpY))

### `UX-181` — launch_churn_filtering (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT pivot your B2B SaaS positioning or slash $100/month pricing in panic when 50% of Product Hunt or Hacker News signups churn in month one
- **WHEN:** When a tech-community launch spike generates ~$10K MRR in month one followed immediately by a ~50% wave of cancellations
- **WHY:** Launch aggregators flood products with non-ICP curiosity seekers who never retain; slashing prices or altering the product for them destroys $1,700+ B2B LTV from real business buyers.
- **PROOF:** Bhanu Teja (SiteGPT) saw nearly 50% of his ~$10K month-1 Hacker News/Product Hunt users churn immediately; holding his ~$100/mo B2B tier retained ~130 real businesses at $1,700–$1,800 LTV (~$13K MRR). ([source](https://www.youtube.com/watch?v=Adl5_lJfkEE))

### `UX-001` — dark-patterns (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely solely on self-reported UI selection prompts without systemic penalties, constraints, or counter-incentives when users choose between free and paid tiers on an unmonitored resource.
- **WHEN:** Self-service touchscreens or interfaces gating asymmetric pricing (e.g., free 'garden waste' vs. per-kilo paid waste disposal) where inspecting every transaction is prevented by cost, staffing, or legal constraints.
- **WHY:** The interaction forms a tragedy-of-the-commons incentive game where rational users misclassify paid cargo as free to avoid per-kilo fees; UI wording alone cannot prevent defection without external mechanisms such as payment-card tracking for repeat free-tier inspections or paid-tier lottery incentives.
- **PROOF:** 169-upvoted UX StackExchange behavioral design analysis modeling municipal waste-facility entry kiosks as a constrained commons problem. ([source](https://ux.stackexchange.com/a/82433))

### `UX-002` — packaging_allergen_clarity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not treat the front-of-pack product title ("Flour Tortillas") as a substitute for explicit "wheat" allergen disclosure in the back-of-pack ingredient declaration.
- **WHEN:** Designing retail packaging for everyday staple foods packaged in flexible bags where colloquial product names seem self-evident.
- **WHY:** Allergic shoppers rely on standardized ingredient and "Contains" panels to verify safety—especially given widespread gluten-free and alternative-flour tortillas—so omitting "wheat" from the ingredient block breaks the consumer safety lookup path regardless of the front title.
- **PROOF:** FDA Food Recall H-0231-2027 (Class II): Even though the retail package was named "Tortilleria Salazar Flour Tortillas" (24 oz flexible plastic bag, UPC 7 503007 867025), Salazar Tortilleria, LLC had to recall it because the ingredient statement omitted "wheat." ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=H-0231-2027))

### `UX-105` — alerting_and_emergency_ux (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER ship a high-consequence broadcast or publishing workflow with a 'Cancel' control that only halts downstream propagation without a pre-built public retraction or 'All Clear' template
- **WHEN:** Designing push-notification, emergency-alert, or mass-broadcast origination systems where false positives require active user retraction
- **WHY:** Operators assume 'Cancel' recalls already-delivered messages, when in distributed push/EAS networks it only stops future retransmissions; forcing teams to invent an ad-hoc correction code and compose copy mid-crisis delays retraction for tens of minutes.
- **PROOF:** FCC Report DOC-350119A1 (April 2018, pp. 12-16, n.58-59, n.66): HI-EMA sent a cancellation at 8:12 a.m. HST (5 minutes after the false alert) that only stopped EAS/WEA retransmission without notifying already-alerted phones; lacking a pre-scripted false-alert correction protocol, staff took 38 minutes (until 8:45 a.m. HST) to issue a Civil Emergency Message (CEM) and even omitted TTS audio in the rush. ([source](https://docs.fcc.gov/public/attachments/DOC-350119A1.pdf))

### `UX-106` — alerting_and_emergency_ux (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER embed live-trigger phrases such as 'This is not a drill' or 'Real world' inside exercise scripts wrapped only by a brief header/footer marker
- **WHEN:** Authoring audio prompts, training simulations, or system-test messages that share communication channels with live incident responses
- **WHY:** Attention is asynchronous and partial under multitasking or shift change; if an operator tunes in mid-stream or misses the framing prefix, high-salience emergency tokens inside the payload hijack their mental model and trigger real-world escalation.
- **PROOF:** FCC Report DOC-350119A1 (April 2018, pp. 11, 14-15, n.76): the midnight-shift supervisor blended 'Exercise, Exercise, Exercise' at the beginning/end with 'This is not a drill' inside the recorded phone drill script; the day-shift warning officer missed the wrapper, heard 'This is not a drill,' and triggered a live ballistic missile alert. ([source](https://docs.fcc.gov/public/attachments/DOC-350119A1.pdf))

### `UX-107` — safety_critical_hmi (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER silently drop two-party acknowledgment handshakes during control-station transfers when switching a multi-console system into an emergency or backup mode
- **WHEN:** Designing distributed multi-operator control consoles that include degraded, manual, or emergency fallback modes
- **WHY:** Operators transfer habits learned in normal mode into backup mode; when backup mode silently converts a two-key handshake into a unilateral takeover while rendering ownership only in small (~12pt) green corner text, the primary operator diagnoses a hardware failure instead of a silent handoff.
- **PROOF:** NTSB Marine Accident Report MAR-19-01 (DCA17PM024) and ProPublica reconstruction (Dec 20, 2019): normal computer-assisted mode on the USS John S. McCain IBNS required both stations to press buttons to acknowledge a steering transfer, whereas Backup Manual mode made unilateral automatic offers to all consoles; an unintended tap shifted steering to lee helm, causing a perceived loss of steering and a collision killing 10 sailors and injuring 48 (>$100M damage). ([source](https://www.ntsb.gov/investigations/Pages/DCA17PM024.aspx))

### `UX-109` — safety_critical_hmi (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER label a console-local takeover switch with generic 'emergency override' wording that hides whether pressing it seizes or cedes control
- **WHEN:** Designing physical or digital emergency-override controls on multi-station equipment where multiple backup locations exist
- **WHY:** Under acute stress, operators will not actuate an irreversible-sounding emergency button if its label omits the target authority ('Take Steering Here' vs 'Override to Manual'), turning the intended failsafe into an unused ornament.
- **PROOF:** NTSB MAR-19-01 (DCA17PM024, Section 2.6 & Finding 10): 5 of 6 bridge watchstanders on USS John S. McCain (JOOD, JOOW, conning officer, BMOW, helmsman) falsely believed the SCC 'emergency-override-to-manual' big red button ceded steering to aft steering rather than seizing control at the SCC helm—so nobody pressed it during the perceived loss of steering, missing the action NTSB found would likely have avoided the collision. ([source](https://www.ntsb.gov/investigations/Pages/DCA17PM024.aspx))

### `UX-110` — financial_wire_interfaces (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER default high-value financial disbursement forms to full-balance payoff while burying interest-only vs. principal-withholding flags in cryptic cross-field overrides
- **WHEN:** Building enterprise treasury, loan-servicing, or payment-origination UIs that support both routine interest/fee disbursements and full principal payoffs
- **WHY:** Defaulting to the maximum destructive outflow (full principal payoff) and requiring multi-field negative overrides invites catastrophic fat-finger errors whenever an operator misunderstands a checkbox-plus-wash-account interaction.
- **PROOF:** PRMIA Citibank-Revlon Case Study (Feb 2022, citing In re Citibank Aug. 11, 2020 Wire Transfers, SDNY Case 1:20-cv-06539-JMF) and Loeb & Loeb summary (Oct 2022): Oracle Flexcube defaulted to wiring full principal unless cryptic fields ('front'/'fund'/'principal' wash-account routing) were set, causing Citibank to wire ~$900M (including ~$500M of its own funds) instead of a $7.8M Revlon interest payment. ([source](https://prmia.org/common/Uploaded%20files/ORM%20Designation/PRMIA_Citibank-Revlon_021122.pdf))

### `UX-111` — financial_wire_interfaces (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on multi-person ('six-eyes') approval workflows over legacy forms that omit a plain-language summary of computed dollar outflow and destination accounts on the final sign-off screen
- **WHEN:** Designing maker-checker-approver sign-off pipelines for high-value financial transfers or destructive administrative mutations
- **WHY:** Human reviewers share the same UI-induced mental model when reviewing raw input flags rather than computed consequences; adding more approvers without changing the representation creates an illusion of safety while failing to catch $500M+ errors.
- **PROOF:** PRMIA Citibank-Revlon Case Study (Feb 2022, pp. 3-5): Citibank's 'six eyes protocol' (Wipro maker, Wipro checker, Citibank approver) failed to catch the $900M Revlon miswire because all three reviewers inspected the same confusing Flexcube UI without a confirmation box explicitly displaying the resolved $900M principal transfer amount. ([source](https://prmia.org/common/Uploaded%20files/ORM%20Designation/PRMIA_Citibank-Revlon_021122.pdf))

### `UX-114` — local_first_architecture (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER route latency-sensitive LAN hardware control and local media libraries exclusively through cloud relays during an app rewrite.
- **WHEN:** When migrating a connected-hardware ecosystem (speakers, appliances, smart-home devices) from LAN control to a cloud backend for mobile hardware.
- **WHY:** Moving local discovery, music queues, and daily alarms behind cloud round-trips turns reliable LAN appliances into latency-prone, outage-vulnerable hardware and breaks offline local library playback.
- **PROOF:** Sonos May 7, 2024 app rewrite shifted speaker control toward cloud infrastructure for Sonos Ace headphones, breaking local speaker discovery, queue editing, local libraries, and morning alarms—contributing to an 8.3% FY2024 revenue drop where Sonos's SEC filing explicitly cited "challenges resulting from our recent app rollout." ([source](https://www.sec.gov/Archives/edgar/data/1314727/000131472724000026/sono-20240928.htm))

### `UX-121` — navigation_redesign (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER reorganize core navigation layouts and chronological social feeds simultaneously in a single global rollout
- **WHEN:** Separating personal friend interactions from algorithmic publisher or ad surfaces in a high-frequency daily consumer app
- **WHY:** Habitual users navigate daily messaging apps via spatial and temporal muscle memory rather than reading UI labels; relocating friend tabs while replacing reverse-chronological sorting breaks automatic motor loops at once and cuts open frequency before re-learning occurs.
- **PROOF:** Snapchat's 2018 global redesign triggered 1.2M+ Change.org petition signatures, slowed Q1 2018 user additions to 4M (just over half of forecast), missed 194.15M DAU (191M actual) and $244.5M revenue ($230.7M actual) estimates, and sent shares down 22% to $10.96. ([source](https://www.theguardian.com/technology/2018/may/02/shares-snapchat-owner-plummet-redesign-hits-results))

### `UX-123` — community_governance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER resolve power-user vote manipulation by replacing community submissions with automated mainstream publisher feeds
- **WHEN:** A concentrated cohort of power curators dominates front-page rankings through coordinated voting or follower cliques
- **WHY:** Power curators sustain the platform's anti-institutional identity even while gaming it; shifting default visibility to automated publisher feeds alienates both curators and lurkers simultaneously, triggering a zero-switching-cost exodus to the closest pure-community competitor.
- **PROOF:** After Digg's top 70 power users dominated front-page links, August 2010's Digg v4 deemphasized user submissions for publisher feeds; traffic fell 25% the next month while Reddit grew 230% in 2010, and Digg's monthly uniques fell 90% from peak before a $0.5M sale to Betaworks in July 2012 (down from ~$200M Google talks in 2008). ([source](https://aiinstitute.hbs.edu/platform-digit/submission/the-demise-of-digg-how-an-online-giant-lost-control-of-the-digital-crowd/))

### `UX-124` — trust_and_billing_ux (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT automatically lock user accounts out of previously purchased libraries when customers file payment disputes over dark-pattern charges
- **WHEN:** Applying automated fraud-prevention account freezes whenever a player or subscriber initiates an issuer chargeback
- **WHY:** Weaponizing account confiscation against users contesting accidental in-app purchases converts ordinary billing friction into documented retaliatory harm, accelerating collective complaints and explicit injunctive prohibitions from consumer-protection regulators.
- **PROOF:** The FTC's March 2023 $245M Fortnite order explicitly prohibited Epic Games from blocking consumers from accessing their accounts for disputing unauthorized charges with credit card companies, alongside a separate $275M COPPA penalty. ([source](https://cdn.lawreportgroup.com/acuris/files/Cybersecurity-New/NGL%20Labs%20Epic%20Games.pdf))

### `UX-128` — maritime_helm_ui (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER map continuous high-stakes rate or thrust controls onto flat touchscreen sliders that provide zero proprioceptive position, force, or eyes-free feedback.
- **WHEN:** When replacing physical levers, wheels, or detented throttles with multi-function glass displays in dark, vibrating, or high-workload bridge and control-room environments.
- **WHY:** Under acute cognitive load and watchstander fatigue, operators cannot glance down to parse crowded virtual dials and tiny status icons; without lever-angle proprioception or mechanical detents, crews fail to detect mismatched twin actuators or lost station authority until vessel trajectory diverges beyond recovery.
- **PROOF:** NTSB/MAR-19/01 (adopted June 19, 2019, citing ASTM International Standard F1166): the NTSB found the USS John S. McCain IBNS touchscreen throttles failed human-engineering criteria for continuous controls by eliminating mechanical direction and force feedback, contributing to the 3-minute loss-of-control sequence that killed 10 sailors. ([source](https://www.ntsb.gov/investigations/accidentreports/reports/mar1901.pdf))

### `UX-129` — emergency_alert_ux (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER place live catastrophic broadcast templates and routine drill templates as visually identical adjacent entries inside the same dropdown menu.
- **WHEN:** When building emergency alerting, production deployment, or mass-notification consoles where operators execute frequent shift-change drills alongside rare live triggers.
- **WHY:** Repetitive drill execution builds rapid visual-motor selection habits; when live and drill entries share identical typography, layout, and neighboring dropdown rows under ambiguous audio cues, a single misread or cursor slip routes a routine test workflow directly into a live statewide broadcast.
- **PROOF:** FCC Public Safety and Homeland Security Bureau Preliminary Report DOC-348923A1 (January 13, 2018, 08:05-08:07 AM HST): a HI-EMA day-shift warning officer selected the live incoming ballistic missile alert template from a drop-down menu after an unscripted shift-change drill recording mixed "EXERCISE, EXERCISE, EXERCISE" with "THIS IS NOT A DRILL," transmitting a statewide false missile alert via EAS and WEA. ([source](https://docs.fcc.gov/public/attachments/DOC-348923A1.pdf))

### `UX-131` — emergency_alert_ux (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER ship a rapid emergency-broadcast workflow without an equally fast, pre-scripted false-alarm cancellation and public-retraction template inside the same UI.
- **WHEN:** When designing high-impact alerting, mass-messaging, or automated dispatch systems where false positives trigger immediate public panic or physical evacuation hazards.
- **WHY:** Engineering teams optimize for fast initial send while leaving false-alarm retraction un-templated; when an accidental alert fires, operators must improvise ad-hoc wording, inter-agency clearance, and broadcast channel selection under crisis load, stretching a seconds-scale recovery into tens of minutes of unmitigated panic.
- **PROOF:** FCC Preliminary Report DOC-348923A1 (January 13, 2018, Hawaii False Ballistic Missile Alert): although HI-EMA discovered the error by 08:08 AM and stopped retransmission at 08:12 AM, lacking a pre-scripted false-alarm correction template delayed deciding on a Civil Emergency Message until 08:27 AM and issuing the EAS/WEA retraction until 08:45 AM—a 38-minute delay. ([source](https://docs.fcc.gov/public/attachments/DOC-348923A1.pdf))

### `UX-136` — medical_device_ui (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER remove independent electromechanical safety interlocks and delegate hazard gating exclusively to UI/software state verification.
- **WHEN:** When modernizing legacy electro-mechanical equipment into software-controlled terminals where software handles both prescription entry and safety verification.
- **WHY:** Independent hardware interlocks fail-safe against UI race conditions, asynchronous keyboard interrupts, and variable desynchronization; once removed, a single subtle software timing bug or display-state mismatch fires full unshielded energy directly into human tissue.
- **PROOF:** Leveson & Turner, Safeware Appendix A (1985-1987 Therac-25 accidents, including Marietta, GA 1985 and Tyler, TX 1986): unlike the Therac-20's independent hardware protective circuits, AECL removed hardware interlocks on the Therac-25 and relied on software checks, enabling 15,000-25,000 rad overdoses (versus 200 rad therapeutic doses) with fatal and permanently disabling injuries. ([source](https://www.se.rit.edu/~swen-342/resources/Leveson%20-%20The%20Therac%2025%20-%20Safeware%20System%20Safety%20and%20Computers.pdf))

### `UX-137` — medical_device_ui (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT accept numeric keypad input on medical or hazardous dosing interfaces without key-bounce debouncing and order-of-magnitude dose-jump confirmation.
- **WHEN:** When clinicians enter infusion rates, bolus volumes, or setpoints on membrane keypads or touch keyboards under rapid clinical workflow pressure.
- **WHY:** Mechanical switch chatter or un-debounced key polling duplicates a single "0" press into "00", silently multiplying the programmed infusion rate by 10x; without visible per-digit echo verification and hard drug-library rate bounds, the pump delivers a lethal overdose.
- **PROOF:** FDA Examples of Reported Infusion Pump Problems (2005-2009: ~56,000 adverse event reports including injuries and deaths, 87 pump recalls): FDA explicitly documented infusion pump "key bounce" software failures interpreting a single keystroke as multiple keystrokes—turning a programmed 10 mL/hour infusion rate into 100 mL/hour. ([source](https://www.fda.gov/medical-devices/infusion-pumps/examples-reported-infusion-pump-problems))

### `UX-142` — mobile_paywall_onboarding (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER bury a consumer mobile app paywall deep inside the experience where fewer than 20% of installers ever reach it
- **WHEN:** Designing onboarding and monetization placement for a consumer AI utility iOS or Android mobile app
- **WHY:** If 80% of downloads drop off before seeing the paywall, paid or viral top-of-funnel acquisition leaks 4 out of 5 monetization opportunities; surfacing a simplified paywall early in onboarding can triple daily revenue without extra traffic.
- **PROOF:** Louis-David Paul-Hus discovered only ~20% of GlowUp users were seeing the paywall alongside an overly complex multi-option pricing layout; repositioning the paywall and simplifying tiers via Adapty A/B tests tripled daily revenue and scaled MRR from $30K to ~$100K ($1.2M ARR). ([source](https://www.youtube.com/watch?v=LYdJ3dfNCVs))

### `UX-144` — b2b2c_guest_friction (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER gate a B2B2C restaurant waitlist SMS link behind a mandatory consumer app download and account signup
- **WHEN:** Designing customer-facing queue/waitlist status notifications for hospitality or local service venues
- **WHY:** Walk-in guests abandon or miss table-ready alerts while wrestling with App Store downloads and login forms, creating host-stand bottlenecks that incumbents inflict and opening an instant wedge for zero-app mobile web links.
- **PROOF:** Joe Rozek built Waitly ($41K MRR) directly after a Yelp waitlist SMS link forced him to download the Yelp app and sign up just to view his brunch queue spot—by the time he logged in, his table was ready. ([source](https://www.youtube.com/watch?v=a1EXyJlSx9g))

### `UX-146` — onboarding_and_activation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER gate an AI utility tool behind mandatory account signup before strangers can run one free test output
- **WHEN:** When launching or growing a self-serve AI web tool reliant on cold search or social traffic
- **WHY:** Cold visitors abandon registration forms before experiencing output quality, choking both top-of-funnel signups and paid conversion. Offering an ungated single-task free tool removes friction, captures high-intent SEO traffic, and proves value before requesting an account or upgrade.
- **PROOF:** Berkan Cesur (SoundBoost.ai, Starter Story) made only $80,000 total over his first ~21 months while locking AI audio mastering and stem-splitting behind a rigid signup wall; launching a free, no-signup SEO vocal remover 10x'd monthly signups (3,000 to 30,000), lifted mastering conversion from 4% to 17%, and drove $165,000 in 4 months ($45K+/month). ([source](https://www.youtube.com/watch?v=orF-zpB9eTI))

### `UX-147` — mobile_paywall_monetization (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER ship a mobile utility app with an overly crippled freemium tier instead of a hard paywall with a 7-day free trial
- **WHEN:** When monetizing a consumer iOS utility or AI tracker app distributed via short-form social traffic
- **WHY:** A heavily restricted free tier frustrates new installers immediately after download, generating negative App Store reviews while converting poorly. An upfront hard paywall with a 7-day free trial sets clear expectations, lets committed users evaluate the full product, and protects store ratings.
- **PROOF:** Florian Vates (MonAI, Starter Story) stalled around ~$300/month MRR for ~1.5 years while offering a severely limited freemium version that drew user complaints; replacing it with an upfront hard paywall paired with a 7-day free trial upon download significantly increased both conversion rates and App Store ratings. ([source](https://www.youtube.com/watch?v=rGLXc1GmsaI))

### `UX-153` — workflow_automation_vs_chore_dashboards (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER ship a self-serve detection dashboard for tedious compliance or enforcement work where users still execute the takedowns themselves
- **WHEN:** Designing B2B SaaS for menial, multi-step operational chores like DMCA takedowns, marketplace complaints, or compliance filings
- **WHY:** Detection is rarely the customer bottleneck; handing time-strapped operators a dashboard of instructions just creates another unworked to-do list, causing zero activation even at a $0 price point.
- **PROOF:** Oliver Brocato (Bustem / Pasta) initially built a self-serve brand-protection SaaS that flagged counterfeiters and gave brands step-by-step takedown instructions; he gave it free to ~30 beta brands and 0 used it, before pivoting to AI detection + human enforcement specialists at $1,500-$5,000/mo (~$3K avg) and reaching $600K MRR. ([source](https://www.youtube.com/watch?v=PoEJ9t9rUb4))

### `UX-154` — retention_and_agentic_workflows (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER compete as a manual-only scheduling dashboard in a red-ocean social media category without automated execution loops
- **WHEN:** Building productivity or social-publishing SaaS where user motivation drops off after the initial setup week
- **WHY:** Manual schedulers rely on daily user willpower; once users fall behind on content creation, the dashboard becomes dead weight and triggers massive double-digit monthly churn unless automated agents keep workflows running.
- **PROOF:** Nevo David (Postiz) faced 15%-28% monthly churn when Postiz operated as a manual social scheduler in a red ocean against Buffer and Hootsuite; refactoring architecture so scheduled posts never fail, adding publishing streaks, and pivoting to agentic AI workflows (MCP servers and API autopilot) cut churn to 13%-14% and scaled MRR from $17K to $143K in 4 months. ([source](https://www.youtube.com/watch?v=n7Obxh9-Rc8))

### `UX-160` — paywall_value_gating (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT reveal the core personalized quiz output for free and rely on secondary features to convert anxious consumer-app users on a downstream paywall.
- **WHEN:** When monetizing a consumer utility or self-improvement mobile app built around an interactive diagnostic quiz.
- **WHY:** Once users see their primary answer (such as a score or prediction) for free, their emotional urgency evaporates immediately, collapsing conversion rates on downstream annual or weekly subscription prompts.
- **PROOF:** Michael Que's Go Tall has teen users input age, parents' heights, and habits in an onboarding quiz, then locks the ultimate payoff—the final height prediction and custom growth plan—behind a strict Superwall paywall ($35-$60+/year), scaling to $100K+/month. ([source](https://www.youtube.com/watch?v=EQfZCe3MkTU))

### `UX-161` — b2b2c_onboarding (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER force event participants or tournament players to download a native mobile app to view live scores
- **WHEN:** Designing venue or event SaaS where end-users only interact on-site during a single-day event
- **WHY:** App-store login and download friction causes roughly half of on-site participants to abandon the app, breaking live leaderboards and forcing venue staff back onto manual paper workflows.
- **PROOF:** Matt Robinson (Live Tourney, Starter Story) displaced incumbent Golf Genius across 150-200+ courses ($30K-$40K/mo, $350K+ ARR) after noting "ask a field to download an app and half of them won't," using a browser QR code on paper scorecards instead. ([source](https://www.youtube.com/watch?v=2_lpZ503ZGg))

### `UX-163` — developer_tool_onboarding (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER require developers to supply live production database credentials or install an unproven binary to see first-run value in a dev tool.
- **WHEN:** Launching an early-stage database, observability, or AI developer tool to security-conscious engineers with zero prior brand trust.
- **WHY:** Engineers treat handing over production credentials or installing unverified binaries as unacceptable security and supply-chain risks, killing top-of-funnel activation before trust can form.
- **PROOF:** Jonathan Fishner (ChartDB, $9K MRR) initially built an AI database client that stalled because developers refused to hand over DB credentials or install unknown software; pivoting to a zero-signup browser app accepting one pasted schema query hit 1,500+ GitHub stars in 72 hours. ([source](https://www.youtube.com/watch?v=7vz6b_Ohdl0))

### `UX-166` — subscription_credit_pricing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER reset unused monthly AI generation credits to zero at billing renewal for cyclical-demand SaaS users.
- **WHEN:** When structuring recurring credit subscriptions for AI rendering tools like real estate staging where client volume fluctuates monthly.
- **WHY:** Expiring paid credits each month triggers acute loss-aversion panic cancellations during slow listing months, whereas rolling over unused credits and offering a 10-for-12 annual tier removes the penalty for staying subscribed.
- **PROOF:** Pauline Clavelloux (IACrea, €10k–€13k MRR / $100K+ ARR) found that resetting monthly AI home-staging credits drove churn during quiet months; enabling credit rollover and adding a 10-for-12 annual plan sharply reduced monthly churn. ([source](https://www.youtube.com/watch?v=mjCa8IFjM2E))

### `UX-167` — retention_and_pmf (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER leave a viral LLM wrapper positioned as a single-use 'chat with your PDF' novelty instead of embedding it into recurring business workflows.
- **WHEN:** When an AI tool goes viral on social media during a new model/API wave and pulls in thousands of curiosity signups.
- **WHY:** Novelty signups upload one document out of curiosity and cancel within 30 days—producing ~27% month-one churn—forcing endless top-of-funnel acquisition until replaced by persistent website customer-support widgets and live tool integrations.
- **PROOF:** Yasser Elsaid (Chatbase, $1M ARR in 117 days) suffered ~27% first-month churn early on because users treated 'chat with a PDF' as a fleeting novelty, forcing daily iterations into business website support agents and integrations (Stripe, Shopify, Cal.com). ([source](https://www.youtube.com/watch?v=E_sPvPHwpuk))

### `UX-168` — plugin_defensibility (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT build standalone paid plugins around simple single-feature utilities that users or host platforms can easily replicate.
- **WHEN:** When selecting new micro-SaaS or ecosystem plugin ideas on platforms like WordPress, WooCommerce, or Shopify.
- **WHY:** Customers increasingly generate lightweight custom code snippets via AI vibecoding while core platform updates absorb simple add-on features, wiping out new-buyer demand for shallow utilities.
- **PROOF:** Katie Keith (Barn2 Plugins, $11M+ lifetime revenue) analyzed her 20-plugin portfolio's 48%-58% new-sales drop and found easily replaceable utilities plunged while deeply integrated sticky infrastructure plugins kept growing (renewals held ~74% of revenue). ([source](https://www.youtube.com/watch?v=9sJ2R0rM3CA))

### `UX-170` — paywall_monetization (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER launch a consumer app with all core features free and then retroactively lock those existing features behind a paywall when cash runs low.
- **WHEN:** When introducing subscription paywalls to an existing free consumer mobile app after prioritizing user growth over day-one revenue.
- **WHY:** Existing users treat previously free workflows as a baseline entitlement and reject retroactive paywalls with backlash and churn, forcing founders to keep legacy features free forever and restrict paywalls strictly to newly built, user-requested capabilities.
- **PROOF:** An Nayal (Flamme, -VlJIgj6gM4) launched with zero monetization, nearly ran out of cash, and hit user backlash trying to paywall existing features ("if you give something for free and you ask them to pay later, people are not happy"), forcing a pivot to paywall only newly requested features. ([source](https://www.botsi.com/blog/price-power-an-nayal-flamme-retention-tiktok))

### `UX-172` — retention_and_activation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER ship a workflow SaaS that only organizes manual dashboard clicks when AI agents can execute the end-to-end work
- **WHEN:** When building productivity or scheduling SaaS tools competing against legacy click-heavy dashboards like Hootsuite or Buffer.
- **WHY:** Forcing users to manually draft, configure, and click through another dashboard leaves the core labor burden on the customer, causing rapid workflow fatigue and heavy early-month subscription cancellations once initial novelty fades.
- **PROOF:** Nevo David (Postiz) bled 26%–28% monthly churn while operating as a manual social-scheduling dashboard; rebuilding Postiz into an agentic platform connected to Claude, ChatGPT, and MCP workflows to automate execution dropped monthly churn into the teens. ([source](https://www.youtube.com/watch?v=RPM4ImzcIFc))

### `UX-178` — throughput_queue_constraints (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER let 'unlimited' flat-rate subscription clients submit multiple concurrent active requests at the same time
- **WHEN:** Structuring fulfillment SLAs for an unlimited-queue productized design or dev subscription
- **WHY:** Unbounded parallel requests allow clients to swamp a solo operator's capacity overnight, breaking 24-48 hour turnaround promises, triggering founder burnout, and spiking cancellations when delivery lags.
- **PROOF:** Brett Williams prevented client overload and burnout at DesignJoy ($1.3M+/yr, $4,995/mo tier) by enforcing a strict 'one active request at a time' rule on Trello, keeping 24-48 hour turnarounds predictable and minimizing churn. ([source](https://www.youtube.com/watch?v=dXKzST0FE-A))

### `UX-103` — unversioned_platform_surface_breakage (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume platform UI bridges, pixel APIs, or OAuth endpoints carry the same deprecation overlap guarantees as core REST/GraphQL APIs
- **WHEN:** Architecting embedded storefront widgets, checkout pixels, or auth flows on host marketplace surfaces
- **WHY:** Breaking mutations to unversioned host surfaces ship without release-candidate staging windows or 9-month deprecation clocks, causing silent frontend or tracking outages across all merchant storefronts simultaneously.
- **PROOF:** Shopify's API Versioning specification guarantees 12-month support and 9-month overlap only for versioned GraphQL/Function/Polaris APIs, explicitly classifying Ajax API, App Home, App Bridge APIs, Catalog API, Customer Privacy API, Liquid, OAuth endpoints (including AccessScope), Shop Minis, Shop Pay Wallet, Storefront Web Components, and Web Pixels API as unversioned surfaces that "might change at any time." ([source](https://shopify.dev/docs/api/usage/versioning))

### `UX-152` — mobile_paywall_infrastructure (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER hardcode mobile subscription paywalls, trial lengths, or pricing layouts directly inside compiled App Store release binaries.
- **WHEN:** When iterating on monetization, trial durations, and plan structures for an AI consumer mobile app
- **WHY:** Tying paywall copy, pricing, and trial logic to mobile binary releases slows monetization experiments to multi-week review cycles and traps revenue in suboptimal default offers.
- **PROOF:** Anton Lebedev (Letterly) replaced hardcoded release-gated paywalls with remote paywall A/B testing via Adapty so his team could ship variants in minutes instead of waiting on developer and store review cycles; individual winning paywalls generated $127K and lifted MRR by 345%+ toward $215K-$250K+/month. ([source](https://www.youtube.com/watch?v=wvYej-2KWDg))

### `UX-179` — onboarding_funnel_drop_off (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT place rigid age-based onboarding screens inside a consumer app's pre-paywall activation funnel without measuring screen-level drop-off
- **WHEN:** When designing a multi-screen mobile onboarding sequence meant to educate users and transition them to a subscription paywall
- **WHY:** Unnecessary demographic or age-gate questions break user momentum before value is demonstrated, silently killing account completion and starving the downstream paywall of qualified traffic.
- **PROOF:** Cedric Roberge found that age-based onboarding screens in Pep AI dragged down conversion and killed signups; reworking and streamlining those screens inside his 16-screen Superwall-backed flow helped lift download-to-paid conversion to 15-17%. ([source](https://www.youtube.com/watch?v=vbEKEWtnndU))

## Tier A — Empirical Failure Modes & Postmortems (69)

### `UX-113` — deployment_and_feature_flags (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER repurpose dormant legacy feature flags across fleet deployments without atomic version verification, and NEVER roll back only the updated nodes during a flag-mismatch incident
- **WHEN:** Shipping new routing behavior behind recycled boolean flags across multi-server clusters and writing incident rollback runbooks
- **WHY:** Any straggler node still running legacy code interprets the newly emitted flag under its defunct meaning; worse, rolling back healthy nodes during triage amplifies traffic through the legacy flag-interpretation path instead of draining or killing the flagged flow.
- **PROOF:** Quantt case analysis citing SEC Order paragraphs 13-16 (Aug 1, 2012 Knight Capital incident): Knight repurposed a dormant 2003 'Power Peg' flag (whose share-count stop check was moved in 2005) for NYSE RLP across 8 servers, missed patching 1 server, ignored 97 pre-open warning emails, and then rolled back the 7 updated servers—routing even more orders into the unpatched Power Peg loop for >$460M loss on 4M+ orders in 45 minutes. ([source](https://www.quantt.co.uk/resources/how-a-software-bug-destroyed-a-400m-firm-in-45-minutes))

### `UX-070` — disabled_submit_button_validation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER disable a multi-field form's Continue/Submit button until validation passes unless the form is tiny and shows live per-rule visual checkmarks as the user types.
- **WHEN:** Multi-field forms using inline validation where untouched required fields do not yet display error messages.
- **WHY:** Because un-interacted fields display no error indicators, disabling the Continue button strands users on an unresponsive control with no hint as to what is missing or invalid; disabled submit gates only succeed on minimal single-purpose screens (like password creation) with live checklist feedback.
- **PROOF:** Usability testing observation and Nielsen's "Visibility of System Status" heuristic cited in ux.stackexchange.com/questions/73728 (+75/+111 votes). ([source](https://ux.stackexchange.com/questions/73728/should-form-continue-button-be-disabled-if-validation-is-incomplete))

### `UX-127` — maritime_helm_ui (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT decouple coupled multi-actuator thrust or drive controls across a flat touchscreen without persistent asymmetric-delta indicators and tactile unison locks.
- **WHEN:** When migrating twin-propeller, dual-engine, or multi-axis mechanical throttles onto a graphical touchscreen interface with per-channel station transfer.
- **WHY:** Unlike physical dual-lever throttles that communicate alignment and unison by touch, transferring one shaft at a time on a flat GUI silently drops the ganged link; an operator sliding a single virtual throttle decelerates only one propeller while the opposing shaft stays at high power, generating violent asymmetric yaw into adjacent traffic.
- **PROOF:** ProPublica & NTSB/MAR-19/01 (August 21, 2017, USS John S. McCain, 10 sailors killed): port propeller thrust was transferred to the lee helm before starboard thrust, leaving the IBNS GUI throttles un-ganged; when the lee helmsman slowed only the port slider toward Ahead 2/3, mismatched port and starboard thrust accelerated the destroyer's uncommanded turn to port into Alnic MC's path. ([source](https://features.propublica.org/navy-uss-mccain-crash/navy-installed-touch-screen-steering-ten-sailors-paid-with-their-lives/))

### `UX-132` — control_room_telemetry (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER wire a safety-critical valve or actuator status indicator to the electrical command sent to its solenoid instead of direct physical position or flow feedback.
- **WHEN:** When designing control-room annunciators or SCADA/PLC HMIs for relief valves, breakers, latches, or safety interlocks whose mechanical jamming could go undetected.
- **WHY:** De-energizing a solenoid extinguishes the command indicator even if debris, spring failure, or mechanical binding jams the valve open; operators trust the "closed" light as physical ground truth, discount conflicting secondary temperatures and pressures, and fail to isolate the leaking path before catastrophic inventory loss.
- **PROOF:** Three Mile Island Unit 2 partial core meltdown (March 28, 1979, NRC / ThinkReliability RCA): the pressurizer relief valve (PORV) indicator light displayed only whether the actuating solenoid was powered—showing "closed" once de-energized even though the relief valve failed to reseat and remained mechanically stuck open, delaying manual block-valve isolation until core uncovering and partial meltdown occurred. ([source](https://blog.thinkreliability.com/root-cause-analysis-case-study-three-mile-island))

### `UX-145` — portfolio_power_law_allocation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER keep investing months of engineering into a single-feature iOS utility that shows no organic traction in its first 1-2 weeks.
- **WHEN:** Operating a high-velocity portfolio of single-feature App Store subscription utilities
- **WHY:** App portfolio returns obey a steep power law where roughly 15% of apps drive the bulk of MRR; over-iterating on dead launches starves the next rapid ASO bet that actually captures underserved search volume.
- **PROOF:** Across Max Artemov's (@maks6361) 28+ iOS apps (~1,000+ paid subscribers), returns followed a steep power law where ~4 apps drove ~$1,500/month each (plus niche winners like a tree identifier at ~$483/month) while most apps earned negligible amounts; apps flat after 1-2 weeks were left low-maintenance. ([source](https://www.youtube.com/watch?v=vw2Yc4Y1PsU))

### `UX-149` — platform_distribution (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT automatically skip Android to build iOS-only based on generic indie-hacker mobile dogma.
- **WHEN:** Selecting target mobile operating systems for a gamified consumer habit or productivity app.
- **WHY:** Following iOS-only orthodoxy blindly forfeits massive non-iOS demand in gaming-adjacent and global demographics, leaving the majority of addressable early revenue uncaptured.
- **PROOF:** Defying standard indie-hacker advice to skip Android, Edwin shipped Levla ($20K/month) on Android, where over 70% of Levla's early traction and revenue actually originated. ([source](https://www.youtube.com/watch?v=_QlLLz8TbzQ))

### `UX-151` — retention_metrics (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER mistake shorter daily session duration for poor engagement or add friction to inflate screen time in a utility-tracking app.
- **WHEN:** When analyzing platform engagement metrics (such as Google Play session duration) for daily logging or productivity tools.
- **WHY:** Forcing users through 20-minute daily logging workflows induces habit fatigue and spikes subscription churn, whereas instant task completion strengthens daily retention despite lower screen time.
- **PROOF:** A Google Play representative noted Journable (Steve Hoyek, $100K/mo) users spent a fraction of the in-app time of legacy calorie apps, which actually drove its retention by making macro logging lightning-fast. ([source](https://www.youtube.com/watch?v=0pp4X58q_0s))

### `UX-165` — onboarding_paywall_moat (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT route cold short-form social traffic straight onto a minimal 1-screen paywall when your core app mechanic can be cloned in a weekend.
- **WHEN:** When monetizing a simple, visually viral consumer mobile app driven by TikTok and Reels traffic.
- **WHY:** Easy-to-clone mechanics immediately attract competitors who bid up creator CPMs; without multi-step habit diagnostics and psychological commitment during onboarding, cold social users bounce at the paywall without perceiving value.
- **PROOF:** Jake Glacer (Erly) defended against fast copycats (Awake, Wayk, Pushy) by pairing his push-up alarm with a ~40-screen onboarding flow and digital commitment signature before presenting a Superwall paywall ($9.99/mo or $29.99/yr), turning 5,000+ monthly downloads into $50K/month. ([source](https://www.youtube.com/watch?v=uvIcGuN2iO8))

### `UX-174` — mobile_paywall_gating (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER give away personalized AI scan scores, tailored routines, and ongoing AI coaching outside a paywall on a single-pain-point utility app.
- **WHEN:** When monetizing a hyper-niche AI diagnostic and coaching iOS app via RevenueCat.
- **WHY:** If users obtain their primary diagnostic score and personalized action plan for free, they extract the core one-shot utility and churn immediately without ever converting to a recurring subscription.
- **PROOF:** Starter Story founder Lino Leighton scaled AbMaxx from zero to $50K-$55K MRR within months of launching v2 by locking core ab-scan scores, personalized workout routines, and the AI coach behind RevenueCat monthly and yearly subscription tiers. ([source](https://www.youtube.com/watch?v=RypUD_Fuaqw))

### `UX-175` — community_onboarding_monetization (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER offer free trials on a paid peer community instead of upfront payment backed by a time-boxed money-back guarantee.
- **WHEN:** When onboarding new members into a trust-dependent professional community where member quality drives retention.
- **WHY:** Free trials attract uncommitted, transient drop-ins who extract value or lurk without investing in peer relationships, degrading cultural cohesion for paying members; an upfront paywall with a refund guarantee filters out tourists while keeping buyer risk low.
- **PROOF:** Milly Tamati (Generalist World) explicitly banned free trials on her $250-$950 community memberships and replaced them with a 30-day money-back guarantee specifically to prevent transient drop-ins and protect community culture. ([source](https://www.youtube.com/watch?v=ICTRNFIdZvc))

### `UX-024` — navigation (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT immediately collapse a hover-triggered dropdown or mega-menu the instant the cursor leaves the parent trigger area without a directional aiming corridor.
- **WHEN:** Hover-activated top-bar navigation menus and cascading mega-menus where submenu links extend diagonally or laterally from the parent trigger.
- **WHY:** A straight-line cursor path from the parent trigger button toward deeper submenu links crosses outside the trigger box or over adjacent regions, instantaneously hiding the open submenu before the pointer reaches the target item.
- **PROOF:** 298-upvoted UX StackExchange analysis documenting Bloomberg's collapsing 'Opinion' hover menu versus Amazon's triangular directional menu aiming geometry. ([source](https://ux.stackexchange.com/a/110935))

### `UX-102` — renewal_receipt_churn_trigger (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT send automated "payment successful" receipts on every low-ticket consumer subscription renewal cycle unless legally mandated
- **WHEN:** Auto-renewing B2C media, utility, or app subscriptions operating on habitual passive retention rather than high-touch B2B invoicing
- **WHY:** Every monthly renewal receipt acts as an unprompted price-salience nudge that forces subscribers to re-evaluate usage against recurring cost, converting passive continuation into active voluntary churn.
- **PROOF:** Redux Payments audit notes that Netflix, Amazon Prime, and Disney+ disabled per-renewal "payment successful" emails after observing they spiked voluntary cancellations (e.g., turning off Stripe's "Successful payments" customer email setting). ([source](https://www.reduxpayments.com/blog/involuntary-churn-guide))

### `UX-010` — exploratory_reporting_design (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not hardcode single-metric time-series charts (such as fixed Conversion Rate over time) when designing reports intended for knowledge discovery.
- **WHEN:** Building user-facing analytical views meant to support exploratory root-cause or knowledge discovery rather than a single static status readout.
- **WHY:** Hardcoding one metric against time locks users into passive observation of 'what' happened; unless the chart is parameterized to plot a user-selectable Primary Metric against a user-selectable Primary Dimension, users cannot flexibly slice drivers for discovery.
- **PROOF:** Comment by [ruimedon] in HN thread 'Ask HN: Lessons learned from implementing user-facing analytics / dashboards?'. ([source](https://news.ycombinator.com/item?id=37687798))

### `UX-019` — founder_problem_extrapolation_bias (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not build an automated developer-screening product extrapolated from FAANG-scale hiring volume (thousands of resumes per posting) expecting broad market adoption.
- **WHEN:** Founding a recruiting SaaS product (HackerRank/LeetCode style) based on Big Tech engineering management experience filtering thousands of inbound applicants per role.
- **WHY:** Roughly 99% of companies suffer from a candidate sourcing shortage (too few applicants) rather than a resume-screening surplus, making pure screening-automation tools practically useless to almost the entire market outside hyper-volume employers.
- **PROOF:** Comment by [itslennysfault] in HN thread 'Ask HN: Was any Starfighter postmortem ever published?' describing a failed recruiting-tech startup modeled on an ex-Amazon manager's resume-screening pain. ([source](https://news.ycombinator.com/item?id=37985450))

### `UX-021` — multiplayer product loops (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT design a consumer product strictly as a single-player workflow when group coordination or peer-to-peer utility can be built into the core experience.
- **WHEN:** Architecting core user journeys for consumer fintech, social, or utility products seeking durable organic acquisition.
- **WHY:** Single-player journeys generate zero structural pull on non-users, whereas multiplayer features create social adoption loops and network effects that compound every day for the life of the company instead of expiring like daily ad spend.
- **PROOF:** Former Monzo & Grouper operator, YC Startup School 'Consumer Startup Metrics (Part 2)'—shows how Monzo's intra-bank transfers, joint accounts, and holiday expense pots converted 6–7 person friend groups from 3 initial users. ([source](https://www.youtube.com/watch?v=fdD4y4Civp4))

### `UX-025` — navigation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely solely on the browser's Back button as the only navigation path back to a parent list or previous view.
- **WHEN:** Web applications and e-commerce detail pages that users can open in a new tab or directly from a bookmark.
- **WHY:** A page spawned in a new tab or from a bookmark has no prior browser Back history stack at all, leaving users unable to reach the parent list unless an explicit contextual return link (e.g., 'Go back to Your Results') exists on the page.
- **PROOF:** 89-upvoted UX StackExchange answer explaining how new-tab and bookmark entry points lack browser Back history. ([source](https://ux.stackexchange.com/a/74336))

### `UX-026` — navigation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT allow AJAX or client-side state updates to break deterministic browser Back-button behavior.
- **WHEN:** AJAX-heavy web applications where users navigate between list views, filters, and detail screens.
- **WHY:** When client-side state desynchronizes from browser history, pressing Back fails to produce the anticipated effect, conditioning users to distrust and fear using the browser Back button.
- **PROOF:** 89-upvoted UX StackExchange answer observing that inconsistent AJAX Back-button state makes users afraid to press browser Back. ([source](https://ux.stackexchange.com/a/74336))

### `UX-027` — os_navigation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT remove established software shutdown UI cues (such as the desktop Start button) in favor of relying on a physical power button without clear on-screen guidance.
- **WHEN:** When redesigning a desktop operating system for cross-device minimalism where users hold an entrenched convention that power-on is physical and power-off is a software action.
- **WHY:** Entrenched platform mental models lead users to treat the physical power switch as an unsafe hard cutoff; removing software shutdown clues eliminates discoverability and strands users on first use despite hardware simplicity.
- **PROOF:** Windows 8 removed the desktop Start button to mirror tablet/phone physical power buttons, leaving desktop users with no visible clues to shut down because users mistakenly feared tapping the physical button would trigger a destructive hard power-off (which only occurs on hold). ([source](https://ux.stackexchange.com/a/25690))

### `UX-028` — platform_distribution_risk (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not launch an event-bound mobile app whose commercial window lasts only days or weeks on a gated platform without a large review-delay buffer or post-event utility.
- **WHEN:** Building a time-boxed consumer app tied to a fixed calendar deadline (e.g., an election polling iPhone app targeting a 15-day pre-election launch window) under third-party app store review.
- **WHY:** App store gatekeepers can delay approval until the eve of the event, compressing a 15-day acquisition window into hours (e.g., 500 users in 5 hours) before the event concludes and user interest drops to zero.
- **PROOF:** Ask HN thread "Tell me about your failed startup." (id=2088330), comment by [navdeep] on the "Obama McCain Polls" iPhone app delayed by Apple review until election eve. ([source](https://news.ycombinator.com/item?id=2088330))

### `UX-034` — self_serve_analytics_ux (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not ship self-serve analytics reports without embedding metric definitions, caveats, annotations, and explanatory narrative directly inside the report view.
- **WHEN:** Operating self-serve reporting infrastructure for hundreds of non-analyst stakeholders who must make operational decisions from the displayed numbers.
- **WHY:** Without inline context, definitions, and caveats directly inside the report, users lose trust in what the data shows, hesitate nervously when making decisions, flood the data team with clarification questions, and stop engaging with the reports.
- **PROOF:** Comment by [hughess] in HN thread 'Ask HN: Lessons learned from implementing user-facing analytics / dashboards?' drawing on 5 years leading a data team serving hundreds of users. ([source](https://news.ycombinator.com/item?id=37687798))

### `UX-037` — two_sided_marketplace_cold_start (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not open a two-sided labor marketplace to cross-venue shift picking on day one before acquiring dense single-player employer supply.
- **WHEN:** Launching a hospitality shift marketplace (liveworks.app) trying to attract gig workers to pick up shifts across arbitrary restaurants with zero initial liquidity.
- **WHY:** The demand side (workers) will not join or engage without substantial supply (restaurants posting shifts), forcing a cold-start failure unless supply is staged first (e.g., onboarding restaurants for free, processing their internal staff payroll, and only then opening cross-venue shifts).
- **PROOF:** Postmortem by [munib_ca] on liveworks.app in HN thread 'Ask HN: Show your failed projects and share a lesson you learned'. ([source](https://news.ycombinator.com/item?id=29673707))

### `UX-064` — payment_form_card_type_selector (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER require users to manually pick their credit card brand (Visa, MasterCard) via buttons or dropdowns on a payment form when BIN prefixes already identify it.
- **WHEN:** Online credit card checkout forms unless locked into a legacy Payment Service Provider (PSP) or Internet Merchant Account (IMA) template that mandates it.
- **WHY:** Leading digits (4 for Visa, 5 for MasterCard) deterministically identify the card network; forcing an extra manual selection adds redundant clicks and friction at checkout, increasing payment abandonment instead of confirming the detected brand inline as the user types.
- **PROOF:** ux.stackexchange.com/questions/51346 (+508 votes), citing Designmodo's "The Ultimate UX Design of: the Credit Card Payment Form" and Amazon's 3-field payment form pattern. ([source](https://ux.stackexchange.com/questions/51346/why-do-credit-card-forms-ask-for-visa-mastercard-etc))

### `UX-073` — international_personal_name_parsing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER split personal names into rigid First Name / Last Name inputs or parse a single name box back into first/last components for international users.
- **WHEN:** Scheduling, registration, or contact-management web forms serving diverse names with titles, particles, or multi-word family names.
- **WHY:** Assumptions behind Western first/last splits fail on names like "Joe De Maggio", "Dr. Chopra", or "Ms Sally Ann Mc Dumont", breaking heuristic string-splitting into contact databases and corrupting greetings; W3C recommends storing Full Name plus an explicit "What should we call you?" field instead.
- **PROOF:** W3C Internationalization guide "Personal names around the world" cited in ux.stackexchange.com/questions/15770 (+120 votes). ([source](https://ux.stackexchange.com/questions/15770/merging-firstname-last-name-into-one-field))

### `UX-075` — multi_column_complex_form_scanning (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER arrange independent form fields into multi-column (2- or 4-column) layouts merely to eliminate vertical scrolling and pack fields above the fold.
- **WHEN:** Large enterprise or CRM data-entry forms where stakeholders request multi-column grids to fill horizontal whitespace.
- **WHY:** Multi-column grids of unrelated fields break top-to-bottom eye scanning and tab flow, causing users to skip fields or misinterpret reading order; horizontal grouping improves usability only when fields belong to one atomic logical unit (such as street/city/postal components) or use expandable optional sections.
- **PROOF:** ux.stackexchange.com/questions/46019 (+77 votes) analysis of single-column vs. 2/4-column layouts in complex CRM forms. ([source](https://ux.stackexchange.com/questions/46019/what-is-the-best-way-to-deal-with-very-complex-forms))

### `UX-076` — continuous_autosave_commit_boundary (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER replace explicit Save/Cancel buttons with continuous unfocus (blur) auto-save on entity-creation or high-stakes record-editing forms.
- **WHEN:** Web application CRUD forms where users either create new database entities (e.g., contacts) or edit existing multi-field records.
- **WHY:** In Create mode, typing a single field and navigating away persists an unwanted partial orphan record in the system; in Edit mode, typing into the wrong field immediately overwrites the existing record, destroying the user's ability to discard edits and reload before explicit Save commitment.
- **PROOF:** ux.stackexchange.com/questions/109147 (+118 votes) failure analysis of Create and Edit modes under field-blur auto-save. ([source](https://ux.stackexchange.com/questions/109147/does-a-form-with-continuous-save-need-a-save-button))

### `UX-077` — ipv4_segmented_octet_auto_advance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER split an IPv4 input into four 3-digit-capped octet fields for expert data entry.
- **WHEN:** When building forms where IT administrators or frequent operators rapidly type dotted-quad IPv4 addresses.
- **WHY:** Fast typists rely on immediate muscle-memory backspacing to fix fat-fingered digits; typing "1912" instead of "192" hits the 3-digit field limit or auto-advances focus, so pressing Backspace twice and typing "2" leaves "12" or "191" with an empty second box instead of "192".
- **PROOF:** ux.stackexchange.com/questions/33564 top answer (+70 votes): expert IPv4 form entry breakdown showing typing "1912" instead of "192" followed by double Backspace and "2" produces "12" or strands "191" in box 1 with an empty box 2. ([source](https://ux.stackexchange.com/questions/33564/best-ui-to-allow-expert-users-to-enter-an-ip-address-ipv4))

### `UX-078` — ipv4_segmented_clipboard_tab_breakage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT split a dotted-quad IPv4 address across four separate HTML input elements.
- **WHEN:** When users copy-paste full IP addresses from configs/terminals or navigate high-volume forms via Tab.
- **WHY:** Separate fields break native single-string clipboard paste across the four octets and create inconsistent Tab key traversal, forcing operators out of fast keyboard workflows into manual octet-by-octet selection and entry.
- **PROOF:** ux.stackexchange.com/questions/33564 top answer (+70 votes): multi-field Option 1 and Option 2 IPv4 inputs fail for IT administrators because copy-and-paste and Tab traversal behave unpredictably across separated octet inputs. ([source](https://ux.stackexchange.com/questions/33564/best-ui-to-allow-expert-users-to-enter-an-ip-address-ipv4))

### `UX-079` — ipv4_static_delimiter_delete_collision (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER place visual period or space separators outside segmented IPv4 inputs that swallow or ignore typed dots.
- **WHEN:** When expert users accustomed to dotted-quad notation type IPv4 addresses at full speed into segmented fields.
- **WHY:** Operators reflexively type "." between octets; when the segmented field ignores or swallows the period, their muscle memory immediately presses Delete/Backspace to undo the perceived mistake, accidentally erasing the last valid digit of the octet instead.
- **PROOF:** ux.stackexchange.com/questions/33564 top answer (+70 votes): Option 2 (visual period- or space-separated segmented boxes) causes users who reflexively type a period and then hit DEL to erase an octet digit instead. ([source](https://ux.stackexchange.com/questions/33564/best-ui-to-allow-expert-users-to-enter-an-ip-address-ipv4))

### `UX-081` — ipv4_strict_dot_delimiter_rejection (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT reject IPv4 inputs solely because octets are separated by spaces or hyphens instead of periods.
- **WHEN:** When parsing single-field IPv4 address inputs entered manually by IT administrators or pasted from varied sources.
- **WHY:** Forcing strict "." delimiters in a single text box rejects unambiguous four-octet inputs like "1-2-3-4" or "1 2 3 4" during fast entry, creating avoidable validation failures where simple separator normalization would succeed.
- **PROOF:** ux.stackexchange.com/questions/33564 top answer (+70 votes): single-field IPv4 entry (Option 3) should accept "1-2-3-4" or "1 2 3 4" rather than strictly rejecting non-period separators. ([source](https://ux.stackexchange.com/questions/33564/best-ui-to-allow-expert-users-to-enter-an-ip-address-ipv4))

### `UX-083` — newsroom_product_monetization_ethics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat revenue generation and product profitability as inherently unethical or avoid evaluating how editorial products sustain newsroom jobs.
- **WHEN:** When product managers and journalists in a newsroom evaluate subscriptions, newsletters, or memberships alongside strict editorial independence norms.
- **WHY:** Equating all business thinking with unethical interference prevents teams from designing viable products or funding mechanisms, leaving the newsroom unable to pay staff, sustain operations, or keep pace with technology.
- **PROOF:** Knight Center talk 'What is product thinking?' notes that preserving the editorial-business line does not make it unethical to build profitable products that fund newsroom jobs and organizational survival. ([source](https://www.youtube.com/watch?v=489qQpADIRw))

### `UX-084` — local_news_coverage_resource_allocation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT spend 8 hours of staff reporter time writing a local meeting story that only 200 people read without redesigning distribution or coverage economics.
- **WHEN:** When allocating scarce newsroom reporting hours to public-accountability 'stories of record' such as local school board meetings.
- **WHY:** Pouring heavy staff hours into coverage that reaches only ~200 readers fails to empower a broad public, gives advertisers no reason to buy against the story, and fails to prove enough common good to keep donors funding the newsroom.
- **PROOF:** Knight Center talk 'What is product thinking?' highlights the local reporter spending 8 hours at a school board meeting for 200 readers—failing advertisers and donors—contrasted with Chicago City Bureau's citizen-powered Documenters program. ([source](https://www.youtube.com/watch?v=489qQpADIRw))

### `UX-085` — desktop_navigation_architecture (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER scale a mobile-only layout or hide primary navigation behind a hamburger icon on desktop viewports.
- **WHEN:** When building responsive web layouts served to large desktop monitors alongside mobile viewports.
- **WHY:** A small hamburger icon in a remote corner of a large screen loses visual salience compared to a phone viewport, adding an extra click and causing out-of-sight, out-of-mind neglect that drops menu usage.
- **PROOF:** Jakob Nielsen (NNgroup, "Top 10 Web-Design Mistakes" 2021 keynote) citing NNgroup usability studies showing desktop users interact with menus much less when hidden under a hamburger icon. ([source](https://www.youtube.com/watch?v=VGxze7xMYJs))

### `UX-094` — homepage_carousel_discoverability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER place critical business or product content inside a homepage horizontal carousel.
- **WHEN:** When deciding where to place primary value propositions, key offerings, or essential announcements on a homepage.
- **WHY:** Horizontal carousels create a horizontal false floor and systematically suffer low engagement past the first slide, burying critical content where most visitors never click or swipe to discover it.
- **PROOF:** NNgroup ("Homepage Design: 4 Common Mistakes") warning that carousels inherently undermine content discoverability and struggle to engage users beyond the initial screen. ([source](https://www.youtube.com/watch?v=lSwwFqWqZqQ))

### `UX-098` — uncapped_free_tier_ddos_bill_shock (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER leave bandwidth or compute overage billing uncapped by default on self-serve or free-tier accounts to preserve uptime.
- **WHEN:** Usage-based hosting, edge, and API SaaS platforms exposing public customer endpoints without mandatory hard spend caps or traffic throttling.
- **WHY:** Uncapped high-availability billing turns unauthenticated third-party attacks (DDoS, scraping bots, or viral spikes) into unbounded financial liability for unsuspecting users; even when forgiven as PR triage, viral backlash destroys developer trust and triggers migrations.
- **PROOF:** In February 2024, a Netlify Starter-tier static site averaging ~200 daily visitors racked up 60.7 TB over four days and received a $104,500 bandwidth bill (initially reduced 95% to ~$5,225 before CEO Matt Biilmann waived 100% after Reddit and Hacker News backlash). ([source](https://cybernews.com/news/ddos-attack-104k-bill-from-hosting-provider/))

### `UX-099` — multi_axis_execution_multiplier_shock (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER bill simultaneously across coupled execution primitives (builds, ISR, edge fan-out, image transforms) without composite spend caps.
- **WHEN:** Serverless and frontend cloud platforms pairing a low $20/month entry tier with multi-axis micro-metered execution billing.
- **WHY:** Buyers anchor budgets on the flat $20 tier while routine engineering choices—such as monorepo commits triggering concurrent builds or cascading ISR revalidations—silently multiply hidden billing axes by 100x, triggering bill-shock churn and cloud exit.
- **PROOF:** Public Vercel postmortems document monorepo commit build storms and 50,000-page cascading ISR/edge fan-out patterns generating unexpected $5,000 to $46,000+ invoices on standard apps, prompting developer migrations to Cloudflare and self-hosted VPS stacks. ([source](https://adioof.medium.com/the-vercel-bill-conversation-every-startup-avoids-until-its-too-late-1c223085f0d4))

### `UX-101` — wallet_reauth_dunning_gap (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume failed digital-wallet renewals (Apple Pay, Shop Pay, PayPal) recover at the same rate as stored cards or survive subscription-app migrations intact
- **WHEN:** Recurring B2C subscriptions where a material share of subscribers enroll via one-tap digital wallets rather than direct card-on-file credentials
- **WHY:** Raw cards can be silently retried and refreshed via Card Account Updater or network tokens without user involvement, whereas failed wallet renewals typically require active subscriber re-authentication and one-tap re-payment links—and platform migrations can silently invalidate stored PayPal billing agreements.
- **PROOF:** YOCTO 2026 benchmark (Nov 2025–Sep 2026 across Loop, Recharge, Skio): typical stores recover 62% of failed raw card renewals vs. 37% for Shop Pay, 32% for PayPal, and 31% for Apple Pay (~2x worse), and migrating subscription apps severed PayPal billing permissions so most PayPal renewals failed. ([source](https://yocto.agency/involuntary-churn-benchmarks/))

### `UX-104` — community_retention_dynamics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT apply B2B SaaS churn benchmarks or launch sprawling multi-channel forums in paid communities where retention depends on peer reply velocity.
- **WHEN:** Operating a $40-$200/month paid community or alumni network on Circle, Discord, or Skool
- **WHY:** Typical 7% monthly churn leaves ~43% annual retention and >12%/mo turns over the member base every 8-9 months; when top 5%-10% contributors leave or posts sit 24 hours unanswered in empty channels, reverse Metcalfe's Law collapses perceived value and accelerates mass exodus.
- **PROOF:** Paid-community benchmarks report 7%-10% typical monthly churn (~43% annual retention at 7%/mo) and >12%/mo death-spiral turnover triggered when 24-hour unanswered posts signal an empty room. ([source](https://focus-digital.co/average-churn-rate-subscription-services/))

### `UX-115` — usage_metric_pricing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER bill software creators per end-user install when end-users, subscription bundles, or malicious actors can trigger installs without marginal revenue.
- **WHEN:** When designing metered usage-based pricing for developer tools, SDKs, or game runtimes distributed across third-party storefronts.
- **WHY:** Decoupling the billing trigger (installs) from the developer's revenue event (net sales) creates uncapped liability on free, bundled, or pirated copies and hands hostile users an install-bombing vector to bankrupt small studios.
- **PROOF:** Unity's September 12, 2023 Runtime Fee proposed $0.20 per install past 200,000 lifetime installs and $200,000 revenue on Personal/Plus tiers; developers immediately exposed install-bombing, charity-bundle, and Xbox Game Pass liability risks, forcing a rollback and full cancellation in September 2024. ([source](https://www.shacknews.com/article/137028/unity-engine-runtime-fees))

### `UX-116` — telemetry_misinterpretation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat declining telemetry click-counts on a core navigation anchor as proof that the anchor can be safely removed without breaking orientation.
- **WHEN:** When usage analytics show power users bypassing a legacy launcher via pins or shortcuts and product teams propose replacing it with a full-screen paradigm.
- **WHY:** Telemetry records interaction frequency, not spatial orientation or fallback recovery paths; removing the desktop Start anchor and hiding OS controls in invisible hot corners broke enterprise muscle memory and spiked retraining costs.
- **PROOF:** Microsoft removed the Start button in Windows 8 (2012) citing declining Windows 7 Start-menu click telemetry in favor of full-screen Metro UI; enterprise IT skipped deployment (using Classic Shell/Start8 workarounds), forcing a Start button return in Windows 8.1 (2013) and hybrid Start menu in Windows 10 (2015). ([source](https://venturebeat.com/mobile/microsoft-explains-start-button-windows-8?utm_source=dlvr.it&utm_medium=tumblr&amp))

### `UX-117` — habit_loop_disruption (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT merge high-frequency intimate peer messaging with algorithmic creator/publisher feeds inside a single navigation surface to chase ad impressions.
- **WHEN:** When redesigning a social app whose daily open-rate is anchored by deterministic, chronological peer communication.
- **WHY:** Interleaving friend Stories with algorithmic publisher content breaks spatial muscle memory and degrades the deterministic social loop, lowering session frequency even among retained users.
- **PROOF:** Snapchat's early-2018 redesign mingled friend communication and media feeds, triggering >1M petition signatures and Kylie Jenner's tweet; in Q2 2018 Snap reported its first-ever DAU decline from 191M (Q1 2018) to 188M (~3M lost), which CEO Evan Spiegel blamed on lower usage frequency from redesign disruption. ([source](https://techcrunch.com/2018/08/07/snapchat-earnings-q2-2018/))

### `UX-118` — viral_loop_self_sabotage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER block native screenshots, clipping, and social sharing on a consumer media launch in the name of intellectual-property protection.
- **WHEN:** When launching a paid short-form or mobile-native media platform competing for attention in social-feed ecosystems.
- **WHY:** Modern audience acquisition depends on zero-friction user-generated memes, screenshots, and shared clips as free distribution; DRM blackouts sever the word-of-mouth loop while failing to stop determined piracy.
- **PROOF:** Quibi launched in April 2020 ($1.75B raised) with screenshots and screen recordings disabled and no native social sharing to protect ~$100,000/minute Hollywood IP; unable to generate organic social virality or hit subscriber targets, Quibi announced its shutdown in October 2020 after 6 months. ([source](https://www.latimes.com/entertainment-arts/business/story/2020-10-22/quibi-closing-reaction))

### `UX-122` — product_launch_coupling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER tie a mandatory backward-incompatible software rewrite to the fixed retail launch deadline of an unrelated hardware SKU
- **WHEN:** Gating support for a debut peripheral behind a rewritten control app that lacks feature parity for existing multi-device owners
- **WHY:** Immovable hardware manufacturing dates force an unready software cutover onto the entire installed base who do not own the new SKU, contaminating the debut hardware launch with a core-ecosystem reliability crisis and delaying subsequent hardware releases.
- **PROOF:** Sonos shipped its incomplete May 7, 2024 app overhaul two weeks before announcing Ace headphones despite missing sleep timers, local music library access, playlist/queue editing, and alarms; by August 2024 Sonos cut annual guidance, delayed two product launches, and estimated $20M-$30M in direct fix costs. ([source](https://jotopr.com/anti-pr-blog/sonos-app-disaster-when-an-upgrade-takes-away-what-customers-own))

### `UX-125` — notification_systems (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume high-engagement or mindful power users are more resilient to high-frequency push notification overload
- **WHEN:** Increasing push alert cadence for highly attentive or deeply engaged daily users assuming they value every update
- **WHY:** High-mindfulness users notice each intrusive alert more acutely rather than tuning pings out, causing notification overload to amplify attentional fatigue and emotional exhaustion steepest in the exact attentive cohort most valuable to retain.
- **PROOF:** Two-wave, two-week time-lagged study (N = 350 smartphone users >=3h/day): notification overload strongly predicted attentional fatigue (beta = .689, R2 = .475) and emotional exhaustion (beta = .690, R2 = .476) with partial attentional mediation (B = .352, 95% CI [.269, .436]), and conditional exhaustion effects were significantly larger at high trait mindfulness. ([source](https://jssrp.org.pk/index.php/jssrp/article/view/278))

### `UX-133` — control_room_telemetry (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT present dozens of simultaneous unprioritized audible and flashing alarms in a flat control-room matrix without causal grouping or dark-cockpit exception filtering.
- **WHEN:** When designing plant SCADA, SOC dashboards, or multi-subsystem supervisory consoles where a primary trip cascades across secondary loops.
- **WHY:** Consequential secondary alarms swamp human working memory within seconds, drowning out the root-cause anomaly; operators burn diagnostic bandwidth silencing alarms and scanning hundreds of lit indicators instead of isolating the primary casualty.
- **PROOF:** Three Mile Island Unit 2 (March 28, 1979 partial core meltdown, ThinkReliability RCA): following the secondary feedwater loss, operators were inundated with dozens of simultaneous audible and flashing alarms lacking obvious priority across hundreds of control-room indications, masking the stuck-open PORV primary coolant leak. ([source](https://blog.thinkreliability.com/root-cause-analysis-case-study-three-mile-island))

### `UX-156` — seo_and_free_tools (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER gate standalone micro-utilities (like screenshot editors or format converters) behind mandatory account creation when targeting organic search traffic
- **WHEN:** Building top-of-funnel web tools to capture high-intent search visitors for a SaaS product
- **WHY:** Forcing strangers from Google Search to verify an email and create an account before testing a quick utility causes immediate bounce and destroys link-sharing velocity, whereas ungated instant utility builds trust and converts users organically.
- **PROOF:** Starter Story founder Joseph Lee unbundled Supademo's internal editing features into completely ungated free SEO web tools, which scaled to generate over 50% of Supademo's traffic and feed signups for the $250K/month core SaaS. ([source](https://www.youtube.com/watch?v=l4WEqPX52Cg))

### `UX-157` — product_discovery (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER keep pushing features on a stalled SaaS without auditing whether users are hacking your tool into an unintended simpler workflow
- **WHEN:** An existing SaaS plateaus at a few hundred users while support tickets or custom builds show off-label use cases
- **WHY:** Continuing to add core-domain complexity ignores the actual job-to-be-done users are willing to hack around, trapping the team in a small niche while an obvious, narrower competitor gap goes unbuilt.
- **PROOF:** Starter Story founder Abhishek Chakravarty's no-code chatbot builder BotFlow stagnated around ~200 users until usage analysis showed users were hacking chatbots into conversational forms (to escape Typeform's pricing and response caps), leading him to build Youform's MVP in 2 weeks and reach $10K-$11K/month. ([source](https://www.youtube.com/watch?v=_KaFS4Dxs5k))

### `UX-164` — ios_paywall_experimentation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT hardcode iOS subscription paywalls and onboarding screens into App Store binary releases when iterating on conversion.
- **WHEN:** Optimizing trial-to-paid conversion and annual plan upsells on a consumer iOS app fueled by social or paid user acquisition.
- **WHY:** Waiting on App Store binary reviews for every layout, copy, or price test bottlenecks experiment velocity when ~90% of paywall tests yield zero lift.
- **PROOF:** Yoni Smolyar (Brainrot, $400K/mo, 150K+ paying users) used Superwall for rapid dynamic paywall/onboarding experiments, noting 9 out of 10 tweaks fail while the 10th drives trajectory-changing conversion lifts. ([source](https://www.youtube.com/watch?v=hnxn16HtLIk))

### `UX-176` — mobile_paywall_monetization (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER hardcode a single static paywall tier in an iOS subscription app binary instead of using remote paywall A/B testing.
- **WHEN:** When monetizing impulse-install consumer mobile apps driven by viral short-form video hooks where subscription conversion happens immediately after download.
- **WHY:** Hardcoding paywalls forces every pricing or cadence experiment through multi-day App Store review cycles, locking in suboptimal conversion rates and leaking ARPU while paid or viral install traffic hits an unoptimized funnel.
- **PROOF:** Benjamin Chen (Snag, $30K MRR in <4 months) paired 4-to-5 hour Cursor/Claude Code/Supabase builds with Superwall remote paywall optimization to continuously test weekly, monthly, yearly, and one-time pricing tiers for traffic arriving from 3-second UGC hooks. ([source](https://www.youtube.com/watch?v=P4QodeA_lQ0))

### `UX-177` — creator_saas_churn (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER launch a standalone habit-forming writing SaaS for beginners without embedding cohort accountability and cross-platform publishing.
- **WHEN:** When selling a creator writing tool or habit-change cohort targeting beginners who lack an established daily publishing routine.
- **WHY:** Beginners churn en masse once initial cohort motivation fades or multi-platform formatting friction triggers blank-page paralysis; without financial skin-in-the-game or integrated publishing templates, recurring SaaS retention collapses after the first 30 days.
- **PROOF:** Dickie Bush (Ship 30 for 30 and Typeshare) saw beginners quit writing habits from blank-page fear and X/LinkedIn formatting friction—requiring a $50 refundable-on-completion Cohort 1 deposit in Ship 30 and embedding Typeshare templates and one-click cross-posting to curb SaaS drop-off churn. ([source](https://www.youtube.com/watch?v=OoFqTMPW_3E))

### `UX-180` — data_curation_moat (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT build a niche creator or lead database using raw automated API scraping or price it at $250-$2,000/month recurring out of the gate
- **WHEN:** When launching a specialized discovery directory or marketplace tool aimed at bootstrapped software and AI founders
- **WHY:** Low-quality API scraping fills directories with dead profiles and irrelevant lifestyle accounts that burn customer trust, while $250-$2,000/month enterprise subscriptions price out indie founders and stall early cash validation.
- **PROOF:** After wasting thousands on $250-$2,000/month scraped legacy influencer databases bloated with inactive and CPG-only accounts, Paulius Masalskas spent 50 days manually curating tech/AI creators for Creator Hunter and launched with lifetime early-access pricing, reaching $7K in 24 days and $30K-$40K+ total revenue across 350+ paid users. ([source](https://www.youtube.com/watch?v=jpSY4MlWX50))

### `UX-003` — accessibility_forms (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT place inline form error markup after an input element without positioning it before (north of) the input in the DOM or binding it via ARIA attributes.
- **WHEN:** When implementing live client-side form validation on web interfaces used by screen-reader users.
- **WHY:** Visual proximity to the right of or below an input does not register in sequential screen-reader traversal; without preceding DOM order and explicit ARIA linkage, assistive-tech users miss corrective validation feedback.
- **PROOF:** Screen-reader compatibility analysis for inline validation notes that placing encapsulated error flags just north of inputs in HTML markup and wiring ARIA is required so assistive technologies announce errors as reliably as visual flags. ([source](https://ux.stackexchange.com/a/26176))

### `UX-011` — form_validation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT anchor inline form validation error flags solely to the input control or rely exclusively on red field borders instead of attaching the indicator to the field label.
- **WHEN:** When designing live or inline validation for forms containing radio button groups, checkbox groups, sliders, or sorters alongside standard text fields.
- **WHY:** Non-box and multi-element controls lack a single uniform input boundary to outline in red or attach a side flag to, breaking visual error-to-field association across control types.
- **PROOF:** UX evaluation of live form validation across heterogeneous widgets showed that pointing encapsulated error flags at the label is the only pattern covering radio groups, checkbox groups, sliders, and sorters where red field highlighting is impossible or ambiguous. ([source](https://ux.stackexchange.com/a/26176))

### `UX-013` — forms (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT label confirmation or alert dialog buttons with generic 'Yes', 'No', or 'OK' instead of explicit action verbs (or multi-word verb phrases).
- **WHEN:** Modal alerts and confirmation dialogs where users trigger or acknowledge state-changing or destructive operations (e.g., formatting a disk or logging out).
- **WHY:** Users routinely skip reading dialog titles and explanatory body text ('nobody reads your dialog boxes'); generic labels like 'OK' are ambiguous out of context—users cannot tell whether 'OK' executes the action or merely acknowledges a warning—causing unintended destructive actions.
- **PROOF:** 492-upvoted UX StackExchange answer citing Lukas Mathis, Microsoft UI Guidelines, and Apple Human Interface Guidelines recommending self-explanatory verbs ('Erase', 'Convert', 'Clear', 'Delete', 'Log Out'). ([source](https://ux.stackexchange.com/a/9960))

### `UX-015` — forms (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT use separate auto-jumping input boxes for segmented numbers in mobile touch forms.
- **WHEN:** Mobile web and touch-screen forms where focus transitions between distinct input elements trigger OS virtual keyboard lifecycle events.
- **WHY:** Advancing focus from field 1 to field 2 can cause the mobile OS keyboard to autoclose and autoopen, producing a jarring screen flash; because mobile users also tend to tap manually into each box, tapping for the 5th digit right as the keyboard collapses moves the cursor to another area of the screen or drops the digit.
- **PROOF:** 247-upvoted UX StackExchange answer citing Baymard Institute findings on mobile virtual keyboard auto-close/reopen flashing and manual field-tapping behavior. ([source](https://ux.stackexchange.com/a/98915))

### `UX-017` — forms (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT use HTML radio buttons for an optional (non-required) field without providing an explicit 'Not Applicable' or neutral option.
- **WHEN:** Web or OS forms where users are not required to answer a question or must be able to undo an accidental click.
- **WHY:** Browser radio inputs emulate physical interlocked push-buttons: once any option is clicked, clicking it again cannot deselect it, trapping users who clicked by mistake with no way to restore an unselected state.
- **PROOF:** 155-upvoted UX StackExchange answer explaining physical interlocked radio-button semantics and the failure caused by removing 'Not Applicable' from an optional field. ([source](https://ux.stackexchange.com/a/13513))

### `UX-020` — mobile_navigation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT paper over a deeply nested information architecture on mobile websites by adding multi-level hierarchical breadcrumb trails.
- **WHEN:** When porting a deeply nested desktop taxonomy (e.g., Site > Category > Subcategory > Group > Item) to mobile web users on small touchscreens.
- **WHY:** Mobile users operate with half attention ("one eye and one thumb") and need large touch targets rather than dense text links; multi-level breadcrumbs fail mobile ergonomics while masking an over-complex hierarchy where users landed in the wrong place.
- **PROOF:** Mobile UX analysis citing Jared Spool ("Design Copout #2: Breadcrumbs") and Luke Wroblewski's "one eye and one thumb" model shows mobile breadcrumbs only treat the symptom of deep nesting rather than guiding users locally. ([source](https://ux.stackexchange.com/a/16211))

### `UX-039` — web_navigation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave a website's primary header brand logo unlinked or route it to a non-home page when the navigation bar omits an explicit Home button.
- **WHEN:** When designing multi-page corporate or content websites that keep a persistent brand logo in the header.
- **WHY:** Self-perpetuating web convention plus the logo's semantic role as site identity conditions visitors from any deep page context to click the logo to return to the starting point; unlinked logos feel broken and strand users lacking a Home link.
- **PROOF:** Archived Yahoo! snapshots show clickable home-linked logos dating back to October 1996, and JonW's survey found roughly 63% of top websites omit an explicit Home button and rely on the logo instead. ([source](https://ux.stackexchange.com/a/81736))

### `UX-067` — optional_radio_button_escape_hatch (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER omit an explicit "Not Applicable" or blank-equivalent option from an HTML radio button group when the underlying form field is optional.
- **WHEN:** Web forms using native HTML `<input type="radio">` groups for non-required fields where a user may click an option by mistake.
- **WHY:** Browsers model HTML radio buttons after mechanical preset buttons that cannot be unchecked by clicking them again; once a user misclicks any option in an optional radio group without a blank/N/A choice, they are permanently trapped with a non-empty value they never intended to submit.
- **PROOF:** Client production incident reported in ux.stackexchange.com/questions/13511 (+155 votes) on removing "Not Applicable" from a non-required HTML radio group. ([source](https://ux.stackexchange.com/questions/13511/why-is-it-impossible-to-deselect-html-radio-inputs))

### `UX-068` — form_label_alignment_eyetracking (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER left-align label text when placing labels in a column to the left of form input fields.
- **WHEN:** Desktop or wide-screen web forms using horizontal side-by-side layouts with labels positioned to the left of input controls.
- **WHY:** Varying label word lengths create wide, irregular whitespace gaps between left-aligned labels and the input field border, increasing eye saccade travel distance and imposing substantially higher cognitive workload than top-aligned or right-aligned labels.
- **PROOF:** Matteo Penzo's July 2006 eyetracking study "Label Placement in Forms" (via Luke Wroblewski, April 2007), cited in ux.stackexchange.com/questions/8873 (+121 votes). ([source](https://ux.stackexchange.com/questions/8873/why-might-right-aligned-field-labels-be-better))

### `UX-069` — credit_card_field_splitting (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER split a 16- or 17-digit credit card number into four separate 4-digit input fields with automatic focus jumping between boxes.
- **WHEN:** Credit card entry forms used across desktop browsers and mobile touch keyboards.
- **WHY:** On desktop, auto-advance collides with users reflexively pressing Tab after 4 digits, skipping focus into the 3rd field; on mobile, jumping focus across inputs closes and reopens the virtual keyboard with a jarring layout flash, causing taps for the 5th digit to miss or drop keystrokes compared to a single spaced input.
- **PROOF:** Baymard Institute mobile usability research and ux.stackexchange.com/questions/98914 (+247 votes). ([source](https://ux.stackexchange.com/questions/98914/splitting-credit-card-number-fields-into-four-different-inputs))

### `UX-071` — mandatory_binary_checkbox_ambiguity (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER use a single standalone checkbox to capture a mandatory binary Yes/No question in a form.
- **WHEN:** Large or compliance-critical forms where every binary question must be explicitly answered before progression.
- **WHY:** An unchecked single checkbox collapses two distinct states—an intentional "No" and an unanswered/forgotten question—into the same false value, preventing validation from detecting whether the user actually read and answered the mandatory prompt.
- **PROOF:** ux.stackexchange.com/questions/124127 (+238 votes) comparison of two-state checkboxes vs. three-state (null/true/false) Yes/No radio groups. ([source](https://ux.stackexchange.com/questions/124127/what-is-better-yes-no-radio-or-simple-checkbox))

### `UX-072` — placeholder_hint_focus_clearing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER clear an input's placeholder hint text immediately on focus before the user types their first character.
- **WHEN:** Form inputs that rely on placeholder text to communicate formatting expectations or entry examples to users.
- **WHY:** Keyboard users tab into an input before reading its placeholder, and mouse users often click before finishing reading; erasing the placeholder on focus strips away the format hint at the exact moment the user pauses inside the focused field to decide what to type.
- **PROOF:** ux.stackexchange.com/questions/21299 (+97 votes) comparison of focus-clear vs. first-keypress-clear browsers and W3C placeholder specification. ([source](https://ux.stackexchange.com/questions/21299/removing-placeholder-text-on-focus))

### `UX-074` — readonly_field_affordance_mismatch (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER render permanently uneditable data inside a read-only input textbox instead of displaying it as plain text.
- **WHEN:** Settings, profile, or detail forms displaying fields that are never editable by any user regardless of role or permissions.
- **WHY:** Textbox borders and form-field chrome create a strong visual affordance signaling editability; placing immutable data inside a read-only input misleads users into clicking and attempting to edit the value, causing unnecessary confusion when the field refuses input.
- **PROOF:** ux.stackexchange.com/questions/84715 (+73 votes) analysis of immutable system values in forms. ([source](https://ux.stackexchange.com/questions/84715/should-read-only-text-appear-as-plain-text-or-in-a-read-only-textbox))

### `UX-090` — form_input_validation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER reject spaces, hyphens, or parentheses in form fields for 16-digit credit cards, phone numbers, SSNs, PINs, or postal codes.
- **WHEN:** When building checkout, identity verification, or address forms where users type or paste formatted numeric identifiers.
- **WHY:** Forcing unspaced 16-digit entry breaks psychological chunking (groups of four digits) and blocks pasting formatted values from notes, spiking user entry errors and corrupting backend fulfillment data at high operational cost.
- **PROOF:** Jakob Nielsen (NNgroup, "Top 10 Web-Design Mistakes" 2021 keynote) detailing how strict no-space validation breaks 4-digit credit card chunking and causes expensive backend fulfillment errors. ([source](https://www.youtube.com/watch?v=VGxze7xMYJs))

### `UX-095` — carousel_scroll_signifiers (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely solely on tiny, low-contrast pagination dots to signify horizontal scrolling in a carousel.
- **WHEN:** When implementing a horizontal carousel on a homepage or landing view where additional slides must be discovered.
- **WHY:** Small, low-contrast dots lack visual salience against the background and fail as scroll signifiers, leaving users unaware more slides exist unless adjacent content bleeds off-screen or salient controls are present.
- **PROOF:** NNgroup ("Homepage Design: 4 Common Mistakes") demonstrating a homepage carousel whose small low-contrast bottom dots caused users to miss additional slides. ([source](https://www.youtube.com/watch?v=lSwwFqWqZqQ))

### `UX-100` — reverse_proxy_waf_metering_blindspot (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely solely on host-native WAF and DDoS protections to prevent overage bill shock when users front endpoints with external CDNs.
- **WHEN:** Usage-based cloud hosts whose price-sensitive users insert third-party reverse proxies in front of metered origin endpoints.
- **WHY:** External proxies mask origin request signals or bypass the host's native DDoS challenge layers, allowing automated bot loops to strike metered serverless functions and origin egress unchecked until massive overage invoices accrue.
- **PROOF:** Postmortems of Vercel and Netlify bill-shock incidents revealed developers placing Cloudflare proxies in front of hosted apps to save bandwidth inadvertently broke native WAF/DDoS protection layers, leaving origin meters exposed to bot traffic. ([source](https://www.reddit.com/r/nextjs/comments/1knfwt5/vercels_pricing_makes_no_sense_if_you_get_hit_by/))

### `UX-139` — paywall_conversion_ux (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER present a mobile subscription paywall as a plain bulleted list of paid features locked into app binaries
- **WHEN:** When designing paywall screens and monetization flows for a consumer lifestyle or fitness app.
- **WHY:** A plain feature list hides the concrete value gap between free and paid tiers, suppressing paid activation, while hardcoding paywall layouts into app binaries creates release bottlenecks that block rapid exit-offer and tier-comparison testing.
- **PROOF:** Mauro Botanes' Symmetry team ($160K/mo) replaced a static feature-list paywall with a Free-vs-Pro comparison table via Superwall—increasing conversion by +1% and paid user activation by +5%—and paired a 41-screen soft-paywall flow with sequential exit-intent offers (timed discount, then trial) instead of dark-pattern hard traps. ([source](https://www.youtube.com/watch?v=OV09yPLf8BI))

### `UX-143` — mobile_onboarding (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER send short-form mobile TikTok UGC traffic to a SaaS product without an immediate mobile-first visual wow factor
- **WHEN:** Converting mobile phone viewers who saw a fast 15–30 second software demo in their TikTok feed
- **WHY:** Mobile viewers bounce within seconds if onboarding requires desktop-style setup or delayed gratification, wasting hundreds of thousands of short-form views at near-zero signup conversion.
- **PROOF:** Loïc Berthelot (Dropmagic) had to redesign Dropmagic's onboarding and UI with clean mobile animations and an instant early 'wow effect' because fast mobile demos failed to convert until users saw immediate value on phone screens. ([source](https://www.youtube.com/watch?v=E79gCAIYC0E))

### `UX-162` — apple_mdm_enforcement (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT ship an iOS or macOS self-control blocker using only local app toggles without DNS and Apple Supervised MDM locks
- **WHEN:** Building consumer accountability or parental content-filtering software on Apple iOS and macOS devices
- **WHY:** Motivated users easily bypass browser extensions or uninstall standalone blocker apps in seconds, destroying product efficacy and triggering rapid refunds and churn.
- **PROOF:** Ben Bozzay (Tech Lockdown, Starter Story) scaled to $15K+/mo by pairing cloud DNS traffic rules with an Apple Device Config Generator that enforces Supervised Mode MDM profiles so users cannot disable or delete restrictions. ([source](https://www.youtube.com/watch?v=ZGwQoRw7mh8))

## Tier B — Behavioral, Cognitive & Social Mechanics (10)

### `UX-056` — subscription_phone_only_cancellation_obstruction (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER force subscribers of an online-enrolled membership to call a customer service phone line as the sole cancellation path.
- **WHEN:** When implementing subscription termination flows for self-serve digital memberships or recurring e-commerce clubs.
- **WHY:** Asymmetric exit friction (Roach Motel obstruction) weaponizes hold-queue latency, operating-hour constraints, and live retention scripts to suppress voluntary churn; frustrated members escalate to payment card chargebacks and regulatory complaints rather than completing retention.
- **PROOF:** yamanalab/ec-darkpattern dataset.tsv page_id 885 ("To cancel your membership, please contact our customer service department by contacting us at 1-800-375-3006.", Obstruction) ([source](https://github.com/yamanalab/ec-darkpattern/blob/master/dataset/dataset.tsv))

### `UX-058` — ecommerce_aggregate_purchase_social_proof (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT surface bare, unanchored aggregate purchase counts without disclosing the measurement window or verification source.
- **WHEN:** When rendering social-proof counters next to add-to-cart actions on e-commerce product pages.
- **WHY:** Presenting raw unit counts without time bounds (e.g., lifetime vs. 24-hour volume) or verified-order grounding hijacks bandwagon conformity bias to exaggerate current product popularity, skewing perceived quality and driving post-purchase dissatisfaction.
- **PROOF:** yamanalab/ec-darkpattern dataset.tsv page_id 94 ("4 people have purchased this item", Social Proof) ([source](https://github.com/yamanalab/ec-darkpattern/blob/master/dataset/dataset.tsv))

### `UX-060` — ecommerce_gamified_mystery_offer_misdirection (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT gate standard promotional discounts behind a "spin-to-win" mystery wheel that conceals offer terms until user engagement or PII capture.
- **WHEN:** When presenting introductory discounts or promotional overlays on storefront landing pages and checkout entry points.
- **WHY:** Gamified mystery-offer wheels exploit variable-reward anticipation and sunk-effort commitment to misdirect attention from real pricing and harvest email or SMS consent before revealing predetermined, generic coupon tiers, increasing bounce and spam unsubscribes.
- **PROOF:** yamanalab/ec-darkpattern dataset.tsv page_id 1799 ("Spin to unlock your mystery offer", Misdirection) ([source](https://github.com/yamanalab/ec-darkpattern/blob/master/dataset/dataset.tsv))

### `UX-062` — ecommerce_low_stock_threshold_scarcity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT pair alarmist low-stock copy with fixed small unit counts unless tied to real-time, per-variant inventory reservation.
- **WHEN:** When displaying remaining-inventory badges near product variant selectors or add-to-cart buttons.
- **WHY:** Alarmist stock warnings combined with low integers trigger acute stockout anxiety and impair rational sizing or feature checks; when the same static count persists across variants or restocks, users recognize the fake scarcity and experience elevated return rates.
- **PROOF:** yamanalab/ec-darkpattern dataset.tsv page_id 1615 ("Almost gone! Only 3 left In Stock", Scarcity) ([source](https://github.com/yamanalab/ec-darkpattern/blob/master/dataset/dataset.tsv))

### `UX-086` — above_the_fold_layout (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER fill the entire initial viewport above the fold with a single full-screen hero image and a lone generic CTA button.
- **WHEN:** When designing a website landing page or homepage meant to communicate capabilities and invite scrolling.
- **WHY:** Filling 100% of the initial screen creates an illusion of completeness—functioning like a legacy splash screen—so visitors fail to realize the page scrolls and miss multiple site choices and offerings.
- **PROOF:** Jakob Nielsen (NNgroup, "Top 10 Web-Design Mistakes" 2021 keynote) comparing full-viewport hero images with a single "start here" button to dot-com-era splash screens. ([source](https://www.youtube.com/watch?v=VGxze7xMYJs))

### `UX-096` — navigation_pattern_conventions (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER relocate standard homepage navigation to unconventional edges like the bottom of the screen just to optimize reach or novelty.
- **WHEN:** When designing mobile-first or cross-device homepages where teams consider experimental navigation layouts.
- **WHY:** Under Jakob's Law, users spend most of their time on other websites and transfer those expectations; unconventional layouts force extra explanation, add unnecessary cognitive load, and slow comprehension.
- **PROOF:** NNgroup ("Homepage Design: 4 Common Mistakes") analyzing Uniqlo's mobile-first bottom navigation buttons on its homepage, which caused user confusion despite easier reach. ([source](https://www.youtube.com/watch?v=lSwwFqWqZqQ))

### `UX-097` — homepage_visual_hierarchy (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER give multiple competing homepage blocks equal visual emphasis without a single dominant focal point.
- **WHEN:** When composing a homepage that surfaces numerous links, content blocks, and calls to action at once.
- **WHY:** When everything on the page is emphasized equally, nothing stands out—overwhelming visitors without a clear visual hierarchy or entry focal point and failing the screen test.
- **PROOF:** NNgroup ("Homepage Design: 4 Common Mistakes") recommending a visual hierarchy screen test because equal emphasis across competing homepage elements overwhelms users. ([source](https://www.youtube.com/watch?v=lSwwFqWqZqQ))

### `UX-045` — forms (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT split a single continuous number (such as a 16-digit credit card number) into multiple auto-advancing input boxes on desktop forms.
- **WHEN:** Desktop web forms where users type segmented numeric identifiers and rely on Tab navigation between fields.
- **WHY:** Auto-jumping focus creates cognitive uncertainty over whether the system or the user controls focus; if a user hits Tab out of habit right after the script auto-jumps from field 1 to field 2, focus double-skips into field 3, causing misentered digits and correction overhead.
- **PROOF:** 247-upvoted UX StackExchange answer contrasting 4-box auto-jump tab-collision and cognitive load against a single field with inline space formatting. ([source](https://ux.stackexchange.com/a/98915))

### `UX-088` — iconography_and_action_labeling (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER ship standalone command or feature icons without an accompanying single-word text label.
- **WHEN:** When designing toolbar controls, commands, or ambiguous symbols across web application interfaces.
- **WHY:** Different sites reuse identical icons for different meanings and abstract commands are hard to depict pictorially; fearing severe consequences like messaging 10,000 people or placing an expensive order, users refuse to click unlabeled icons.
- **PROOF:** Jakob Nielsen (NNgroup, "Top 10 Web-Design Mistakes" 2021 keynote) highlighting cross-site icon ambiguity (such as heart icons) and user hesitation around unlabeled actions. ([source](https://www.youtube.com/watch?v=VGxze7xMYJs))

### `UX-093` — homepage_scroll_affordance (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER let a background image or animation cleanly terminate at the bottom viewport edge without peeking content below the fold.
- **WHEN:** When designing responsive homepages tested across the most commonly used screen sizes and devices.
- **WHY:** A visually complete initial frame creates a false floor where a bright CTA button captures user attention, causing visitors to overlook the subtle browser scrollbar and miss all content below the fold.
- **PROOF:** NNgroup ("Homepage Design: 4 Common Mistakes") citing Lemonade's homepage animation video and pink CTA button creating a false floor that hides below-the-fold content. ([source](https://www.youtube.com/watch?v=lSwwFqWqZqQ))
