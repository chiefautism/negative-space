# B2B Sales, Pricing & Revenue Architecture — Experience Tree (`258` walls · `42` Diamond S3)

> **Regime A — Metric Exists (Winning by Design Bowtie + David Skok SaaS Unit Economics)**  
> **Backbone:** `Awareness / ICP → Outbound → Discovery → Demo / POC → Pricing & Packaging → Negotiation & Close → Commit→Onboard Handoff → Retention & Expansion`  
> [← All Trees](README.md) · [Thesis](../THESIS.md) · [Epistemic Audit](../EPISTEMIC_AUDIT.md) · [Root](../README.md)

## Coverage & Bottleneck Map (Spot Thin Nodes Immediately)

| Stage / Node | Metric or Minimal Criterion | Walls | Diamond S3 | Code-Provable | Informal-Only |
| :--- | :--- | ---: | ---: | ---: | ---: |
| **1. ICP, Positioning & Category Messaging** | ICP Fit %, Inbound Conversion %, Message-Market Fit | **16** | 1 | 0 | 16 |
| **2. Outbound, Cold Calling & Pipeline Generation** | Qualified Pipeline $, Reply Rate %, Outbound CAC | **30** | 0 | 0 | 30 |
| **3. Discovery, Multi-Threading & Qualification** | SQL→Opp %, Economic-Buyer Access %, Forecast Accuracy | **15** | 3 | 0 | 15 |
| **4. Demo, POC, Free Trial & Enterprise Product Fit** | POC Win Rate %, Sales Cycle Days, Technical Sign-Off | **21** | 3 | 0 | 21 |
| **5. Pricing Architecture, Packaging & Unit Economics** | ACV, Gross Margin %, LTV/CAC, Bracket Economics | **81** | 22 | 3 | 78 |
| **6. Negotiation, Discounting, Procurement & Comp** | Close Rate %, Realized Discount %, Cash Upfront % | **50** | 8 | 3 | 47 |
| **7. Sales→CS Handoff (Leaky Knot) & Time-to-Impact** | TTFV Days, First-Value Attainment %, 90-Day Churn | **10** | 1 | 0 | 10 |
| **8. Retention, Churn, Expansion & Cash-Flow Scaling** | NRR %, Logo Retention %, CAC Payback Months | **35** | 4 | 7 | 28 |

**STPA Failure Distribution:** `OMITTED`=63 · `WRONG-REGIME`=145 · `BAD-TIMING`=21 · `OVERDONE`=29

---

## 1. ICP, Positioning & Category Messaging (`16` walls · `1` Diamond S3)
> **Target / Criterion:** ICP Fit %, Inbound Conversion %, Message-Market Fit

### `SALES-317` — b2b_vs_d2c_distribution (`DIAMOND-S3` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT sell a niche sports or self-improvement app through coaches or club gatekeepers when the end athlete bears the immediate penalty.
- **WHEN:** Launching a niche training or performance utility where an institutional intermediary sits above a motivated end user
- **WHY:** Coaches and clubs resist changing team workflows or adopting new admin tools, blocking distribution entirely, while the individual athlete facing an acute personal loss (missing competition weight) happily pays directly.
- **PROOF:** Ethan Cajigas initially built CutCoach as a coach-led platform where wrestling coaches distributed plans to athletes, and even his own wrestling club refused to adopt it; pivoting to a direct-to-athlete ~$30 model drove 39,000+ downloads, $60,000+ revenue, and $20,000/month within 6 months. ([source](https://www.youtube.com/watch?v=PIXXEAfo6MY))

### `SALES-289` — dark_funnel_positioning (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER assume an inbound enterprise RFP or first sales discovery call represents a blank-slate competitive evaluation.
- **WHEN:** Entering late-funnel competitive bake-offs initiated by buyer procurement or RFP portals where the buyer already defined technical requirements.
- **WHY:** Buying committees complete nearly two-thirds of their research anonymously before contacting sales, often locking their requirements matrix around a favored incumbent; reps treating the first call as neutral discovery unknowingly serve as "column fodder" to validate a pre-selected rival's price.
- **PROOF:** 6sense's 2024–2025 B2B Buyer Experience Reports found buyers are 61% to 69% through their purchase journey before speaking to a seller, 81% already have a preferred vendor before first contact, and 80% to 82% of deals are ultimately won by that pre-contact favorite (with 92%–95% of winners already on the Day-One shortlist). ([source](https://6sense.com/science-of-b2b/buyer-experience-report-2025))

### `SALES-325` — icp_churn_economics (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER build your pricing and onboarding around solo freelancers when high-volume agencies operate on the same platform.
- **WHEN:** When selling a $300/month AI proposal and bidding automation SaaS on marketplaces like Upwork.
- **WHY:** Solo freelancers take longer to onboard, send too few proposals to prove immediate ROI on a $300/month fixed subscription, and churn rapidly—destroying LTV compared to volume-driven agencies.
- **PROOF:** Ivan Nedelkovski priced Lancer (lancer.app) at ~$300/month and discovered solo freelancers onboarded slowly and churned much faster, whereas dev shops sending 500+ Upwork proposals/month justified $300 against $5K-$35K contracts and barely churned. ([source](https://www.youtube.com/watch?v=LKARRA0MvY4))

### `SALES-341` — b2b_distribution_channel (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER sell e-commerce analytics SaaS 1-to-1 to individual brands when agencies manage multi-brand portfolios
- **WHEN:** When building B2B reporting or analytics integrations on top of e-commerce marketing stacks like Klaviyo or Shopify
- **WHY:** Selling 1-to-1 to individual e-commerce brands caps expansion at one store and suffers high SMB churn, whereas each agency sale instantly onboards 10-30+ underlying brands and embeds into client reporting workflows.
- **PROOF:** Zach Cherin (Hiro Analytics, formerly Hero Analytics) avoided crowded direct-to-brand sales after running Sidekick agency for 6 years; selling reporting across Klaviyo, Shopify, Postscript, Attentive, and Omnisend to agencies scaled Hiro Analytics from $0 to $1M+ ARR in 19 months with ~3.8% churn. ([source](https://www.youtube.com/watch?v=NPpky92ZfjA))

### `SALES-011` — ai_saas_differentiation (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT launch a horizontal, industry-agnostic AI document-extraction tool without vertical specialization or workflow ownership.
- **WHEN:** Entering B2B data-extraction markets where multiple funded peers already exist and foundation Vision-Language Models rapidly commoditize raw parsing accuracy.
- **WHY:** General-purpose extraction converges toward commodity foundation-model performance, stripping away differentiation and pricing power unless the product is anchored in vertical-specific schemas, compliance guarantees, and end-to-end workflow lock-in.
- **PROOF:** Launch HN: Midship (YC S24) thread, where hubraumhugo identified 5–10 nearly identical YC competitors (Tableflow, Reducto, Mindee, OmniAI, Trellis) amid VLM commoditization, and ivanvanderbyl questioned pivoting from a broader workflow builder into crowded PDF parsing. ([source](https://news.ycombinator.com/item?id=42066500))

### `SALES-013` — B2B Positioning & Top-of-Funnel Messaging (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** DO NOT lead B2B outbound posts or landing-page headlines with ambiguous industry jargon (e.g., "Robotic Process Automation") without immediately disambiguating software from physical hardware above the fold.
- **WHEN:** Launching or marketing B2B automation tools to broad prospect audiences alongside long-form copy that time-poor readers skim.
- **WHY:** Skimming prospects anchor on the literal physical meaning of ambiguous terminology ("robotic" -> factory hardware) and ignore dense explanatory text, misqualifying the product and bouncing before ever seeing the actual software value proposition.
- **PROOF:** Launch HN: ElectroNeek (YC W20) thread (`35post`), where a hardware designer read "Robotic Process Automation", assumed physical assembly-line robots, skipped the overly long explanatory post, and only discovered it was browser/GUI software automation in the comments. ([source](https://news.ycombinator.com/item?id=23770214))

### `SALES-074` — Technical Enterprise Positioning (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT sell a "simplified" self-hosted B2B developer platform built atop an equally complex orchestrator (e.g., Kubernetes) if failures or customizations still force the buyer to debug or extend the underlying layer.
- **WHEN:** Pitching self-hosted PaaS or developer infrastructure ("open-source Heroku") to experienced cloud-infrastructure buyers evaluating operational overhead.
- **WHY:** Stacking a complex abstraction on top of an already complex substrate compounds failure surface without proportional runtime upside; once a bug or customization forces the buyer's engineers into Kubernetes internals anyway, the "stripped-down simplicity" value proposition collapses.
- **PROOF:** Launch HN: Porter (YC S20) thread (`0xbadcafebee`), contrasting Kubernetes-backed PaaS offerings against stripped-down tools like Drone.io because enterprise infra buyers do not want to dive into Kubernetes to debug bugs or add functionality. ([source](https://news.ycombinator.com/item?id=26993421))

### `SALES-077` — traditional_buyer_collateral (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER lead above the fold with investor logos as your primary social proof ahead of product mechanics and peer customer testimonials when selling to traditional industrial buyers.
- **WHEN:** Marketing or pitching B2B software to conservative, non-Silicon-Valley verticals such as construction engineers, general contractors, and facilities owners.
- **WHY:** Traditional domain buyers are indifferent or actively distrustful of venture-capital signaling; prioritizing investor pedigree over concrete domain workflows and peer testimonials triggers skepticism of tech hype rather than credibility.
- **PROOF:** Launch HN: InspectMind (YC W24) thread, where BoorishBears flagged that leading with investor names above the fold alienates construction-industry buyers while pushing product explanations and actual testimonials below the fold. ([source](https://news.ycombinator.com/item?id=46219386))

### `SALES-140` — enterprise_product_marketing (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** DO NOT staff enterprise B2B software product marketing without frontline account executive or sales management context.
- **WHEN:** When product marketing is responsible for equipping an enterprise software sales team with deal collateral and rep training.
- **WHY:** Marketers who have never sold struggle to grasp what an enterprise sales team actually needs in live deals, causing them to ship irrelevant materials and trainings that fail to enable reps.
- **PROOF:** Chris Orlob (Gong Senior Director of Product Marketing, ex-InsideSales.com Regional Sales Manager) in Revenue Summit Interview Series: stating non-selling product marketers fail in enterprise software when equipping sales teams with irrelevant materials or trainings. ([source](https://www.youtube.com/watch?v=Obq8fmnHxeM))

### `SALES-141` — product_data_content_marketing (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT market a B2B SaaS product by pitching the product itself when proprietary product data can drive the narrative.
- **WHEN:** When building top-of-funnel LinkedIn content and sales enablement ammunition for a data-generating B2B software platform.
- **WHY:** Talking directly about the product restricts content to self-promotion, whereas extracting insights from the product's own data enables viral LinkedIn distribution and markets the product without explicitly talking about it.
- **PROOF:** Gong's LinkedIn content strategy discussed by Gaetano (Sales Hacker) and Chris Orlob in Revenue Summit Interview Series: driving viral top-of-funnel reach by publishing data generated by the product without talking about the product. ([source](https://www.youtube.com/watch?v=Obq8fmnHxeM))

### `SALES-173` — profit_vs_cost_center_positioning (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER remain in an isolated Cost Center role if you can attach your work directly to a company's Profit Center.
- **WHEN:** When choosing an employer, selecting an internal team, or engineering a transfer inside a technology or corporate organization.
- **WHY:** Cost-center engineers are viewed as expensive overhead ripe for outsourcing and headcount optimization, whereas Profit-Center contributors directly generate or capture revenue and command superior pay, status, and job security.
- **PROOF:** Patrick McKenzie (patio11) in "Don't Call Yourself A Programmer" highlights how MBAs constantly look to outsource expensive Cost Centers to lower-wage countries while never outsourcing Profit Centers—citing Google engineers tied to 1% AdWords CTR gains or the engineer behind the billing code handling 97% of revenue. ([source](https://www.kalzumeus.com/2011/10/28/dont-call-yourself-a-programmer/))

### `SALES-174` — technical_identity_branding (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER introduce or brand yourself as a "programmer" instead of framing your accomplishments around increasing revenue or reducing costs.
- **WHEN:** When writing resumes, professional bios, or pitching your background to hiring managers and business stakeholders.
- **WHY:** Positioning yourself as a pure code-slinger invites executives to view your labor as replaceable technical overhead rather than a financial multiplier, depressing your compensation and making your role a prime target for software replacement or cuts.
- **PROOF:** Patrick McKenzie (patio11) in "Don't Call Yourself A Programmer" warns that calling yourself a "programmer" signals an "anomalously high-cost peon" that vendors like Salesforce ("No Software") explicitly pitch executives on firing to earn bonuses, unlike Wall Street quants who frame code as a revenue lever. ([source](https://www.kalzumeus.com/2011/10/28/dont-call-yourself-a-programmer/))

### `SALES-175` — line_of_business_roi_focus (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT dismiss unglamorous Line-of-Business software or pitch technical complexity over measurable cost savings and revenue ROI.
- **WHEN:** When scoping internal business projects, selecting deliverables, or justifying your engineering work to management.
- **WHY:** Businesses fund engineering solely to raise revenue or cut operational costs, not to admire algorithmic elegance; prioritizing technical novelty over simple CRUD or workflow automation that saves six figures annually destroys your perceived business value.
- **PROOF:** Patrick McKenzie (patio11) in "Don't Call Yourself A Programmer" observes that 90% of programming jobs build internal Line-of-Business apps—such as a dead-simple CRUD travel expense form across 2,000 employees saving 5,000 man-hours ($250,000/yr at $50/hr loaded cost). ([source](https://www.kalzumeus.com/2011/10/28/dont-call-yourself-a-programmer/))

### `SALES-230` — enterprise_gtm_buyer_user_split (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT rely on consumer/SMB growth tactics like stripped-down MVPs and feeder landing pages when your end users cannot approve the purchase.
- **WHEN:** Designing customer acquisition funnels for enterprise startups where daily software users are separate from budget and security approvers.
- **WHY:** Feeder landing pages and bare MVPs only convert self-serve buyers; in enterprise deals, user interest dies at non-user approval gates unless the sales motion directly satisfies approver requirements.
- **PROOF:** HN veteran taude in "Enterprise Sales Tips for Hackers", reporting that MVPs and feeder landing pages fail for enterprise customer acquisition because users need approval from other stakeholders. ([source](https://news.ycombinator.com/item?id=6180173))

### `SALES-233` — public_sector_university_sales_unit_economics (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT sell standard low-ACV SaaS deals to bureaucratic institutions like EU universities without pricing in procurement and compliance hoops that wipe out margin.
- **WHEN:** Early-stage or bootstrapped SaaS founders considering sales to public universities or heavily bureaucratic institutional buyers.
- **WHY:** The administrative, legal, and compliance hoops required to onboard and support two or three EU university accounts consume more engineering and founder time than the contract revenue covers, resulting in a net financial loss.
- **PROOF:** HN veteran jwr in "Tell HN: 19yo, bootstrapped SaaS, 250k ARR after 10 months", reporting effectively losing money selling to two or three EU universities because of all the hoops required. ([source](https://news.ycombinator.com/item?id=25883858))

### `SALES-234` — b2b_saas_ai_discovery_documentation (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT hide B2B SaaS product documentation, API specs, or capabilities behind login walls and PDFs where AI discovery agents cannot parse them.
- **WHEN:** Positioning enterprise or B2B SaaS products for buyer discovery as prospects increasingly shortlist tools through ChatGPT, Claude, Perplexity, and Gemini.
- **WHY:** Audits of ~150 B2B SaaS tools show LLMs heavily favor clean, publicly parseable structured documentation; hiding specs behind auth walls or PDFs makes superior backends invisible to recommending agents, losing deals to easier-to-read alternatives.
- **PROOF:** HN veteran 13pixels in "Tell HN: I'm a PM at a big system of record SaaS", citing an audit of ~150 B2B SaaS tools across ChatGPT, Claude, Perplexity, and Gemini showing login-walled or PDF docs lose agent recommendations. ([source](https://news.ycombinator.com/item?id=46917886))

## 2. Outbound, Cold Calling & Pipeline Generation (`30` walls · `0` Diamond S3)
> **Target / Criterion:** Qualified Pipeline $, Reply Rate %, Outbound CAC

### `SALES-012` — B2B Outbound Channel Selection (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT rely on cold LinkedIn spam or broad mega-conferences (e.g., BlackHat) for niche B2B software product outbound instead of targeted in-person relationship building at high-signal domain conferences (e.g., HOPE).
- **WHEN:** Targeted outbound sales for a specialized technical B2B software product (not generic consulting) where buyers ignore automated social outreach.
- **WHY:** Cold LinkedIn messages trigger immediate buyer hostility and massive industry trade shows scatter attention across noise, whereas smaller practitioner-focused conferences concentrate legitimate buyers where in-person dinners and warm, targeted follow-up pitches convert far better.
- **PROOF:** Ask HN: Resources to get better at outbound sales? (`firefax`), contrasting cold LinkedIn pitching and BlackHat-scale events against meeting high-intent buyers in person, hosting dinners, and sending targeted pitches at focused conferences like HOPE (while noting this works better for products than consulting). ([source](https://news.ycombinator.com/item?id=46346648))

### `SALES-016` — b2b_cold_calling (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** Do not replace human cold calls with AI cold-calling bots or rely exclusively on automated email and LinkedIn sequences to book B2B meetings.
- **WHEN:** When building outbound B2B and software sales pipeline where prospects routinely ignore asynchronous messages.
- **WHY:** Asynchronous outreach leaves prospects days, weeks, or months to ignore you, while AI cold callers lack the genuine human voice and emotional connection needed to earn engagement and close a live meeting.
- **PROOF:** In "29 Minutes of Expert Cold Calling Secrets (B2B & Software Sales) (Part 1)", the speaker states email/LinkedIn outreach stalls for days, weeks, or months and warns against AI cold calling because closing a meeting requires your own voice and emotional connection. ([source](https://www.youtube.com/watch?v=5BeZ_bUcsmQ))

### `SALES-017` — b2b_cold_calling (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** Do not treat a good script and strong vocal tonality as sufficient on their own for complex, high-ticket B2B cold calling.
- **WHEN:** When designing outbound cold-calling playbooks for high-ticket, complex B2B software deals rather than simple transactional pitches.
- **WHY:** Over-indexing on script copy and tonality overlooks structural outbound variables—territory language, segment hierarchy, gatekeepers, contact enrichment quality, and call timing—that cause calls to fail regardless of delivery.
- **PROOF:** In "29 Minutes of Expert Cold Calling Secrets (B2B & Software Sales) (Part 1)", the speaker rejects sales-guru claims that a script and tonality are all you need, citing external variables in high-ticket complex B2B deals. ([source](https://www.youtube.com/watch?v=5BeZ_bUcsmQ))

### `SALES-019` — b2b_cold_calling (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:BAD-TIMING`)
- **DON'T:** Do not cold-call B2B prospects or C-level executives during the 8:00 a.m. commute or morning focus hours.
- **WHEN:** When scheduling outbound B2B cold-calling blocks instead of targeting the post-lunch window (roughly 1:30–4:00 p.m., adjusted for local lunch hours).
- **WHY:** Prospects guard their morning commute for quiet time and spend mornings in deep focus and priority meetings, so morning calls trigger immediate annoyance and rejection; after lunch, prospects are out of their focus zone, answer more easily, and stay on the phone longer.
- **PROOF:** "29 Minutes of Expert Cold Calling Secrets (B2B & Software Sales) (Part 3)" advises against 8:00 a.m. commute and morning focus calls because prospects get annoyed, recommending 1:30–4:00 p.m. post-lunch slump calling instead. ([source](https://www.youtube.com/watch?v=5BeZ_bUcsmQ))

### `SALES-027` — contingency_recruiting_gtm (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** Do not build a contingency recruiting business assuming that strong inbound technical brand prestige eliminates traditional recruiter matchmaking grind.
- **WHEN:** Operating a placement-fee contingency recruiting startup (Starfighter) that uses CTF challenges and Hacker News visibility to enter big-tech recruiting funnels without cold calling.
- **WHY:** Inbound prestige only bypasses top-of-funnel vendor cold calling; it does not change how client companies qualify candidates internally, forcing the business into the exact same high-rejection 'dialing-for-dollars' matchmaking labor as conventional recruiters.
- **PROOF:** Postmortem by [tptacek] on Starfighter in HN thread 'Ask HN: Was any Starfighter postmortem ever published?'. ([source](https://news.ycombinator.com/item?id=37985450))

### `SALES-042` — enterprise_outbound (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** Do not attempt or expect to reach the CEO or ultimate department decision maker directly on your first cold call in multi-million-dollar enterprise deals.
- **WHEN:** When cold-calling large enterprise accounts for multi-million-dollar software deals rather than small tech startups.
- **WHY:** Large enterprises insulate final department buyers behind layers of gatekeepers, and you often cannot even identify the exact decision maker until you first navigate and persuade several gatekeepers.
- **PROOF:** "29 Minutes of Expert Cold Calling Secrets (B2B & Software Sales) (Part 2)" explains that unlike small tech firms where a co-founder is reachable, enterprise deals shield the ultimate buyer behind multiple gatekeepers you must persuade first. ([source](https://www.youtube.com/watch?v=5BeZ_bUcsmQ))

### `SALES-045` — Founder-Led Outbound Sales (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT copy mainstream professional sales book playbooks verbatim into early-stage founder-led B2B outbound without adapting for technical buyers and the absence of a marketing org.
- **WHEN:** Technical founders running outbound sales for an early-stage B2B product prior to hiring non-technical AEs/SDRs or building an inbound marketing team.
- **WHY:** Standard sales playbooks assume non-technical reps supported by marketing-sourced lead pipelines and org-specific enablement; executing those tactics without that org infrastructure produces low-credibility, misaligned outreach.
- **PROOF:** Ask HN: Resources to get better at outbound sales? (`jppope`), noting from experience in both sales and software engineering that mainstream sales literature targets non-technical career reps backed by marketing orgs and is largely non-applicable to founders. ([source](https://news.ycombinator.com/item?id=46346648))

### `SALES-055` — outbound_data_ops (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** Do not standardize on a single contact-enrichment vendor across all geographic regions without benchmarking phone-number coverage per territory.
- **WHEN:** When sourcing B2B cold-calling phone numbers across distinct geographies such as EU countries (e.g., Germany, Italy) and the US.
- **WHY:** Enrichment coverage varies sharply by country; relying on a single vendor with weak coverage in your target region feeds wrong or missing contacts into the dialer, causing reps to waste dials on the wrong people.
- **PROOF:** "29 Minutes of Expert Cold Calling Secrets (B2B & Software Sales) (Part 3)" cautions that a tool strong for German and Italian company numbers can perform poorly for the US, recommending testing multiple tools until one clicks for your exact territory. ([source](https://www.youtube.com/watch?v=5BeZ_bUcsmQ))

### `SALES-142` — vertical_content_marketing_hiring (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT transfer a content marketing manager between totally different industries expecting cross-domain effectiveness.
- **WHEN:** When hiring or reassigning B2B content producers for top-of-funnel and mid-funnel demand generation in a specialized market.
- **WHY:** Effective B2B content requires deep, slowly accumulated understanding of how a specific market works, exact buyer pain points, and the exact language buyers use—domain fluency that generalist writing skill cannot replace across unrelated industries.
- **PROOF:** Chris Orlob in Revenue Summit Interview Series (part 2): rejecting the generic 'content marketing manager' title because moving across totally different industries fails without long-built market, pain-point, and buyer-language fluency. ([source](https://www.youtube.com/watch?v=Obq8fmnHxeM))

### `SALES-235` — enterprise_displacement_renewal_timing (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:BAD-TIMING`)
- **DON'T:** DO NOT expect enterprises to rip-and-replace an incumbent system of record mid-contract on technical merit alone; target SMBs for fast adoption and pitch enterprises around renewals.
- **WHEN:** Selling disruptive replacement software against entrenched enterprise systems of record with existing CIO relationships and data lock-in.
- **WHY:** Enterprises bake change-risk management into complex multi-step processes and use competing quotes primarily as leverage to extract price reductions from incumbents at renewal time rather than switching immediately.
- **PROOF:** HN veteran bgnhackchecker in "Tell HN: I'm a PM at a big system of record SaaS", explaining that enterprises leverage new tools for price reductions at renewal while change-management risk and CIO relationships protect incumbents. ([source](https://news.ycombinator.com/item?id=46917886))

### `SALES-243` — cold_call_multichannel_sequencing (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** DO NOT hang up without leaving a voicemail on unanswered cold calls when running multi-channel outbound.
- **WHEN:** Prospecting accounts across both phone and email when a cold dial goes to voicemail.
- **WHY:** Skipping voicemails forfeits cross-channel familiarity; Gong's 300-million-call dataset demonstrates that making a cold call and leaving a voicemail more than doubles cold email reply rates from 1.81% to 3.44%.
- **PROOF:** 30 Minutes to President's Club ('Cold Calling Masterclass'), Armand Farouk and Nick Cegelski citing Gong data across 300 million calls showing voicemails lift cold email reply rates from 1.81% to 3.44%. ([source](https://www.youtube.com/watch?v=gtKZ7fP1HZM))

### `SALES-252` — cold_call_trigger_research (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** DO NOT improvise prospect research ad-hoc before every dial without locking in your top 5 repeatable trigger events.
- **WHEN:** Preparing call lists and research workflows for tailored permission cold calling at scale.
- **WHY:** Ad-hoc hunting for random facts before each dial kills call velocity and produces disconnected hooks; pre-defining five domain triggers ensures fast lookup and a direct bridge into your problem proposition.
- **PROOF:** 30 Minutes to President's Club ('Cold Calling Masterclass'), Nick Cegelski advising reps to write down their top 5 go-to triggers (e.g., case win, new office, new practice) for repeatable permission openers. ([source](https://www.youtube.com/watch?v=gtKZ7fP1HZM))

### `SALES-254` — cold_call_script_ramping (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:BAD-TIMING`)
- **DON'T:** DO NOT freestyle, improvise, or rewrite a proven cold-calling script to 'find your voice' before completing 10,000 reps or beating the top rep's conversion numbers.
- **WHEN:** Onboarding as a new outbound sales representative onto a team with an established, converting cold-call script.
- **WHY:** Beginners lack the vocal calibration to improvise effectively ('not good enough to be yourself'), so altering proven wording early corrupts the call structure and prevents diagnosing whether failures stem from script or delivery.
- **PROOF:** Glencoco breakdown of Alex Hormozi's cold calling advice: Hormozi warns new reps 'you're not good enough to be yourself' and advises copying the top rep exactly until beating their numbers or hitting 10,000 reps before changing anything. ([source](https://www.youtube.com/watch?v=jvFLW5EClgk))

### `SALES-257` — cold_call_slump_recovery (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** DO NOT grind blindly through a cold-calling slump or review only failed calls without re-listening to favorited 'hot-streak' call recordings.
- **WHEN:** Experiencing a multi-day or multi-week sales slump on an outbound dialing platform with call recording.
- **WHY:** During hot streaks reps unconsciously execute micro-pauses, pacing, and vocal conviction that vanish under slump stress; without 'game tape' of peak calls to mirror, reps cannot diagnose or replicate the delivery nuances that closed deals.
- **PROOF:** Glencoco breakdown of Alex Hormozi's cold calling advice: the practitioner favorites hot-streak calls in their dialer platform and replays that 'game tape' during slow weeks or months to recover the subtle pauses and tonality changes that drove closes. ([source](https://www.youtube.com/watch?v=jvFLW5EClgk))

### `SALES-280` — b2b_outbound_domain_burn (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OVERDONE`)
- **DON'T:** DO NOT scale high-volume B2B cold-email lead generation above strict per-mailbox daily caps or allow vendors to spin up unaligned brand-lookalike domains
- **WHEN:** When outsourcing outbound B2B lead generation on performance-based retainers where vendors scale daily send volume to hit meeting quotas
- **WHY:** Low-personalization volume blasts trigger spam-trap hits and recipient complaints within 3-6 weeks, blacklisting adjacent sending domains across Google/Microsoft postmaster filters and permanently poisoning the buyer's core brand reputation across its Tier-1 TAM
- **PROOF:** B2B outbound postmortems document secondary lookalike domains hitting ISP blacklists within 3-6 weeks when exceeding safe caps (~30 emails/day/mailbox) or lacking aligned SPF/DKIM/DMARC records ([source](https://smirnovartem.com/blog/pay-per-lead))

### `SALES-291` — champion_mobility_pipeline (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** NEVER treat a champion's job departure solely as an account loss risk without systematically tracking their landing account within their first 90 days.
- **WHEN:** A validated product champion or power-user leaves a current customer or late-stage prospect account for a leadership role elsewhere.
- **WHY:** Outbound cold prospecting faces sub-20% win rates because buyers strongly bias toward familiar tools; failing to follow departing champions misses their acute 90-day new-role purchasing window when they hold mandate and budget to replicate their prior stack.
- **PROOF:** Champify benchmark studies show former champions and past users convert at an average win rate of 39% (versus <19% broader SaaS new-logo average in Ebsta/Pavilion benchmarks) and are 5x more likely to convert, while SyncGTM/TrustRadius data shows 70% of major new-executive software decisions occur in their first 90 days and 72%–81% shortlist prior tools. ([source](https://www.champify.io/resources/the-impact-of-tracking-job-changes-value-report))

### `SALES-349` — b2b_field_sales (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT rely exclusively on passive online ads, cold emails, or self-serve websites when selling software to blue-collar field tradespeople
- **WHEN:** When acquiring plumbers, electricians, mechanics, and local service operators who spend their workday away from desks on job sites
- **WHY:** Field tradespeople rarely sit at computers evaluating SaaS landing pages or cold emails, and broad multi-vertical copy hides the urgent after-hours missed-call pain point that closes immediately in a live iPad demo.
- **PROOF:** After generic pitching across music studios and varied local shops created weak conversion, Tom Holliday focused Avenue on tradespeople and walked into local businesses door-to-door with an iPad showing live missed-call booking demos, scaling Avenue to $50K-$55K/month. ([source](https://www.youtube.com/watch?v=mr4YV-9MY0Q))

### `SALES-081` — cold-outbound-video (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT send unsolicited AI-personalized videos where a stranger addresses cold prospects by name as if they already have a warm relationship.
- **WHEN:** Cold outbound outreach to prospects who have no prior relationship or opt-in context with the sender.
- **WHY:** Simulated familiarity puts a human face on data-scraping and hypertargeting, triggering visceral privacy discomfort and perceived manipulation that makes prospects reject the sender more harshly than they would plain text.
- **PROOF:** HN user spywaregorilla on Launch HN: Tavus (YC S21), noting that automated strangers speaking a recipient's name puts a human face on hypertargeting and feels manipulative even if paid actors recorded it. ([source](https://news.ycombinator.com/item?id=28037322))

### `SALES-088` — outbound-personalization (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OVERDONE`)
- **DON'T:** DO NOT mistake early conversion lift from AI-generated placeholder-variable videos for durable personalization.
- **WHEN:** Running scaled outbound sales campaigns that rely on automated template substitution (name, company) rather than genuine prospect-specific content.
- **WHY:** Early lift comes from novelty arbitrage while recipients still assume manual effort; once buyers recognize the synthetic placeholder pattern, perceived effort drops to zero and response rates collapse just like templated mail-merge spam.
- **PROOF:** HN user colinmorelli on Launch HN: Tavus (YC S21), comparing templated variable-substitution videos to transparent mail-merge spam ("I'm really interested in what you're doing at Stealth Startup"). ([source](https://news.ycombinator.com/item?id=28037322))

### `SALES-180` — networking_venue_selection (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT treat local technical user groups and industry conferences as interchangeable networking venues with the same crowd.
- **WHEN:** When allocating networking travel and time to reach hiring decision-makers or business partners in your industry.
- **WHY:** Showing up at user groups expecting the same budget-holding decision-maker audience found at industry conferences misallocates effort toward peers who lack hiring authority or commercial deal flow.
- **PROOF:** Patrick McKenzie (patio11) in "Don't Call Yourself A Programmer" specifically cautions that user groups draw a very different crowd than industry conferences (where broader business contacts and decision-makers gather) and requires optimizing accordingly. ([source](https://www.kalzumeus.com/2011/10/28/dont-call-yourself-a-programmer/))

### `SALES-236` — cold_call_gatekeeper_navigation (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT try to befriend, flatter, or act overly sweet with a gatekeeper to get transferred to a prospect.
- **WHEN:** Calling an executive or decision-maker's office line and reaching an assistant or receptionist screening calls.
- **WHY:** A gatekeeper's primary job is to detect and reject pitches; acting buddy-buddy signals you are trying to finagle access, and they will not risk their job putting a friendly salesperson through to their boss.
- **PROOF:** 30 Minutes to President's Club ('How to Get Past The Gatekeeper') citing Armand Farouk's USC ticket office experience filtering out 42 begging moms and 17 schmoozing callers during a Drake concert. ([source](https://www.youtube.com/watch?v=ThE3yXiNX4o))

### `SALES-239` — cold_call_gatekeeper_navigation (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:BAD-TIMING`)
- **DON'T:** DO NOT volunteer your full name, company, and reason for calling upfront on the first line with a gatekeeper.
- **WHEN:** Opening a cold call when an executive assistant or front-desk gatekeeper answers the phone.
- **WHY:** Over-explaining upfront mimics sheepishly checking in at the front desk and signals low-status solicitor behavior; you must dose context only when pressed across three escalating bypass tries using first names first.
- **PROOF:** 30 Minutes to President's Club ('How to Get Past The Gatekeeper'), Nick Cegelski's Triple Bypass 'slide by' ('Hey, could you get me over to Aubrey? It's Nick') modeled on Drake's aunt bypassing USC ticket screening. ([source](https://www.youtube.com/watch?v=ThE3yXiNX4o))

### `SALES-240` — cold_call_gatekeeper_navigation (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** DO NOT end your reply to a gatekeeper's screening question with a passive statement instead of a transfer question.
- **WHEN:** Answering a gatekeeper's follow-up prompt ('What's this regarding?' or 'What company are you with?') during call screening.
- **WHY:** Ending with a statement surrenders conversational control and invites the gatekeeper to pepper you with more screening questions; ending with a direct transfer request keeps the interaction focused on routing the call.
- **PROOF:** 30 Minutes to President's Club ('How to Get Past The Gatekeeper'), Nick Cegelski's Triple Bypass Skadden LA partner roleplay always ending with 'Would you mind letting him know it's Nick?' ([source](https://www.youtube.com/watch?v=ThE3yXiNX4o))

### `SALES-241` — cold_call_gatekeeper_navigation (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:BAD-TIMING`)
- **DON'T:** DO NOT skip your cold call opener and jump straight into pitching once a gatekeeper transfers you to the prospect.
- **WHEN:** Successfully getting put through by a gatekeeper or assistant to the target decision-maker.
- **WHY:** The prospect has zero context from your terse exchange with their assistant and still perceives an unfamiliar voice as an unvetted interruption, causing an immediate hang-up if you omit the opener.
- **PROOF:** 30 Minutes to President's Club ('How to Get Past The Gatekeeper'), warning at the end of the Aubrey Graham assistant roleplay that you must still run a full cold call opener upon transfer. ([source](https://www.youtube.com/watch?v=ThE3yXiNX4o))

### `SALES-245` — cold_call_opening_hooks (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER open a cold call with 'Did I catch you at a bad time?' when interrupting a prospect's workday.
- **WHEN:** Opening an unscheduled outbound cold call to a busy B2B buyer.
- **WHY:** An unscheduled cold call is inherently a bad time; asking forces low-EQ friction where prospects either brush you off with 'No, how can I help you?' or say 'Yes, it is a bad time' and never answer your future calls.
- **PROOF:** 30 Minutes to President's Club ('Cold Calling Masterclass'), Armand Farouk and Nick Cegelski banning 'Did I catch you at a bad time?' as a low-EQ canned opener. ([source](https://www.youtube.com/watch?v=gtKZ7fP1HZM))

### `SALES-247` — cold_call_tonality_delivery (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OVERDONE`)
- **DON'T:** NEVER deliver the 'heard the name tossed around' opener in an overly chipper, bubbly, or high-energy sales tone.
- **WHEN:** Using peer or mutual-investor familiarity ('We work with other partners in your office... have you heard our name tossed around?') to open a call.
- **WHY:** Overly chipper tonality screams telemarketer and shatters the social proof of familiarity; the opener only disarms skepticism when delivered casually as if calling a warm referral who should already recognize you.
- **PROOF:** 30 Minutes to President's Club ('Cold Calling Masterclass'), Armand Farouk demonstrating how chipper delivery ruins the Skadden LA office opener compared to a calm 'feet up on the desk' referral tone. ([source](https://www.youtube.com/watch?v=gtKZ7fP1HZM))

### `SALES-248` — cold_call_opening_hooks (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT use disconnected personal trivia (such as college alma mater) as the research hook in a tailored permission opener.
- **WHEN:** Opening a researched cold call using the Tailored Permission Opener before asking for 30 seconds.
- **WHY:** Citing irrelevant trivia like where someone went to college and abruptly pivoting to software exposes fake rapport; the opening context must causally tie into the operational problem your pitch addresses.
- **PROOF:** 30 Minutes to President's Club ('Cold Calling Masterclass'), Nick Cegelski contrasting an irrelevant LSU alumni hook against relevant law-firm billing hooks like a big case win, new office, or new litigation practice. ([source](https://www.youtube.com/watch?v=gtKZ7fP1HZM))

### `SALES-249` — cold_call_permission_objections (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OVERDONE`)
- **DON'T:** DO NOT hang up passively when a prospect says 'no' to your tailored permission request for 30 seconds.
- **WHEN:** A prospect refuses your permission-based cold call opener before hearing what your company does.
- **WHY:** Prospects denying permission are objecting to the cold-call interruption, not your product; failing to ask whether it is just terrible timing or total lack of interest forfeits real pipeline and leaves your team re-dialing misclassified accounts.
- **PROOF:** 30 Minutes to President's Club ('Cold Calling Masterclass'), Nick Cegelski's rebuttal diagnosing whether a refusal is bad timing vs. genuine disinterest so teammates do not keep calling dead leads. ([source](https://www.youtube.com/watch?v=gtKZ7fP1HZM))

### `SALES-253` — cold_call_opening_hook (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:BAD-TIMING`)
- **DON'T:** NEVER try to slowly warm up or 'tickle the interest' of a cold prospect during the first 7 to 30 seconds of a call; deliver maximum personalized value ('give away the farm') immediately.
- **WHEN:** Opening an outbound cold call with a complete stranger who has zero prior familiarity or brand trust.
- **WHY:** Strangers trigger a 'stranger danger' reflex and grant only seconds—not minutes like family or warm contacts—to prove relevance, so holding back value to tease curiosity causes immediate hang-ups before you earn permission to pitch.
- **PROOF:** Glencoco breakdown of Alex Hormozi's cold calling advice: Hormozi notes that strangers give only seconds to prove worth due to 'stranger danger,' so reps must 'give away the farm' and blow their minds in under 30 seconds after the first 7-second opener rather than trying to 'tickle their interest.' ([source](https://www.youtube.com/watch?v=jvFLW5EClgk))

### `SALES-256` — cold_call_vocal_delivery (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT rewrite the words of a proven cold-call script when a rep struggles while reciting it verbatim; fix pauses, intonation, emphasis, tonality, and volume first.
- **WHEN:** Coaching a rep who says the exact words on a top performer's cold-call script yet gets rejected or fails to book meetings.
- **WHY:** Spoken word choice accounts for only ~15% of cold-call effectiveness while vocal delivery accounts for ~85%; changing the text discards a working script while leaving flat tonality and mistimed pauses unfixed.
- **PROOF:** Glencoco breakdown of Alex Hormozi's cold calling advice: using Jerry Seinfeld's comedy script analogy, the practitioner notes 85% of cold-call effectiveness is delivery (pauses, intonation, emphasis, tonality, volume) and only 15% is the spoken words. ([source](https://www.youtube.com/watch?v=jvFLW5EClgk))

## 3. Discovery, Multi-Threading & Qualification (`15` walls · `3` Diamond S3)
> **Target / Criterion:** SQL→Opp %, Economic-Buyer Access %, Forecast Accuracy

### `SALES-288` — value_quantification_timing (`DIAMOND-S3` · `INFORMAL-ONLY` · `STPA:BAD-TIMING`)
- **DON'T:** DO NOT drop a vendor-built ROI calculator or formal financial model late in the cycle to rescue a stalled deal.
- **WHEN:** Attempting to re-engage an unresponsive enterprise prospect or defend list pricing after discovery failed to quantify pain.
- **WHY:** Introducing generic ROI math unprompted shifts the burden of proof onto an unconvinced buyer and sparks adversarial skepticism over spreadsheet assumptions; instead of creating urgency, it flags seller desperation and distracts from strategic executive priorities.
- **PROOF:** Gong Labs' conversation intelligence analysis of B2B sales cycles found that presenting formal ROI calculations correlates with a 27% drop in close rates because reps typically deploy ROI models as a late-stage "Hail Mary" when genuine strategic value was never established in discovery. ([source](https://www.gong.io/blog/sales-roi))

### `SALES-290` — buying_committee_alignment (`DIAMOND-S3` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER assume buyer-led self-service research produces internal alignment across the customer's buying committee.
- **WHEN:** Selling complex B2B software to organizations where 5 to 16 stakeholders across IT, finance, and operations conduct independent online and AI-assisted research.
- **WHY:** While buyers spend most of their journey away from reps, independent research across fragmented sources breeds contradictory assumptions—Forrester terms this "confident misunderstanding"—causing internal committee warfare that stalls 86% of deals unless the seller actively reconciles divergent stakeholder narratives.
- **PROOF:** Gartner B2B buying research documents buying groups of 5 to 16 people across up to 4 functions where 74% of teams suffer unhealthy internal conflict from misaligned independent research (spending ~17% of time with reps); Forrester surveys show 13 internal + 9 external stakeholders, 94% using AI, and 86% of deals stalling from consensus breakdown. ([source](https://enaibld.com/resources/buyer-behavior-and-the-modern-sales-cycle/gartner-forrester-research-confident-misunderstanding-b2b-buying/))

### `SALES-225` — enterprise_champion_altitude_matching (`DIAMOND-S3` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER try to sell an enterprise transformation that obsoletes existing internal functions through bottom-up ground champions instead of securing C-level clout.
- **WHEN:** Proposing enterprise software that automates away or replaces established departments, job functions, or organizational workflows.
- **WHY:** On-the-ground technical champions only suffice for opaque technical changes; proposals that threaten existing internal functions trigger organizational resistance unless backed by C-level authority.
- **PROOF:** HN veteran KuhlMensch in "My Losing Battle with Enterprise Sales", distinguishing opaque technical changes needing ground champions from function-obsoleting transformations requiring C-level clout. ([source](https://news.ycombinator.com/item?id=19007221))

### `SALES-034` — Enterprise Deal Execution (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:BAD-TIMING`)
- **DON'T:** DO NOT push a rigid, vendor-authored step-by-step buying plan onto an enterprise prospect early in the sales cycle before co-discovering their organization-specific procurement path.
- **WHEN:** Mid-market and enterprise B2B deals where internal champions lack procurement experience and approval workflows differ across every buyer organization.
- **WHY:** Imposing an external vendor checklist prematurely signals self-serving control ("would annoy me") and mismatches the buyer's idiosyncratic internal approval chain; buyers only engage with a close plan when it is collaboratively agreed around aligning vendor resources to their org's real path.
- **PROOF:** Launch HN: Accord (YC W20) feedback (`benjaminwootton`), observing that enterprise buyers often do not know how to buy internally, each large organization's process is unique, and being handed a vendor's step-by-step process too early annoys buyers unless benefits and vendor resource alignment are clear. ([source](https://news.ycombinator.com/item?id=29265591))

### `SALES-046` — founder-led-sales (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** DO NOT treat "solving your own problem" as proof of B2B willingness to pay when your target buyers share your engineering skills or belong to a wholly different profession.
- **WHEN:** Technical founders skipping external customer discovery because they built the product for themselves first.
- **WHY:** If you had the in-house skills to build the fix yourself, peer prospects can build it in-house too rather than buying; if prospects belong to a different domain, using yourself as a proxy deceives you about their actual workflows and perceived needs.
- **PROOF:** HN user gumby in "Tips for Founders Doing Sales", warning against programmers assuming peer devs will buy what they built or assuming doctors think like programmers. ([source](https://news.ycombinator.com/item?id=25210644))

### `SALES-049` — initial_customer_discovery (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** Do not build a startup product for a problem if you neither suffer from it yourself nor can name your first 1 to 5 users from people you already know or have identified.
- **WHEN:** Committing to a startup problem and preparing initial outbound outreach prior to seeking scale channels for users 100 or 1,000.
- **WHY:** Having zero accessible prospects for your first 1–5 users indicates you lack real domain grounding and direct feedback access, stalling early customer discovery before scalable acquisition even becomes relevant.
- **PROOF:** Michael Seibel (YC) talk "The Biggest Mistakes First-Time Founders Make": Seibel notes founders frequently email asking where to find their first users, exposing that they chose a problem where they know zero people who actually have it—even though users 1–5 should come directly from personal contacts or pre-identified prospects. ([source](https://www.youtube.com/watch?v=D56QeyyQMLI))

### `SALES-196` — saas_discovery_call_pacing (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OVERDONE`)
- **DON'T:** DO NOT cram all five discovery stages (pain, current state, root cause, negative impact, future state) into your first 30-minute discovery call.
- **WHEN:** Running an initial 30-minute SaaS discovery call using a multi-step deal-closing discovery framework.
- **WHY:** Forcing all five steps into Call 1 turns the meeting into a seller-oriented interrogation where the buyer gets no value in return; capping Call 1 at ~1.5–2 steps (pain/need-behind-the-need and perceived root causes) prevents buyer overload and preserves momentum.
- **PROOF:** Caliber (Formerly pclub.io) in "Deadly Sales Mistake: Stop 'Cramming' Discovery Into Your First Call [part 1]" detailing how their PClub.io sales motion splits the 5-step SaaS Discovery Masterclass framework across Call 1 and Call 2. ([source](https://www.youtube.com/watch?v=0bDkhkkXC_4))

### `SALES-207` — saas_discovery_next_step_validation (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** DO NOT default to pushing for "next steps" in the final 5 minutes of a 30-minute discovery call without running a qualification drill to verify a next step is warranted.
- **WHEN:** Entering the last 5 minutes (the third chapter) of a 30-minute SaaS discovery call.
- **WHY:** Treating the final 5 minutes as an automatic scheduling step advances unqualified deals without real problem urgency; 30MPC uses a dedicated "five-minute drill" specifically to validate whether setting a next step is actually worth it.
- **PROOF:** Armand Farrokh and Nick Cegelski (30 Minutes to President's Club) in "Discovery Masterclass: Everything You Need to Run a Perfect Discovery Call [part 1]", contrasting blind next-step booking against their "five-minute drill" validation check. ([source](https://www.youtube.com/watch?v=y0H6G7toc9s))

### `SALES-222` — enterprise_nda_legal_velocity (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT initiate enterprise discovery with a one-sided NDA or wait on the buyer to draft one when a symmetric bi-directional NDA can be signed immediately.
- **WHEN:** Starting enterprise discovery or technical evaluation calls that require mutual confidentiality before sharing sensitive details.
- **WHY:** Asymmetric or buyer-originated NDAs routinely trigger two weeks or more of legal redlines and back-and-forth, whereas identical mutual terms let buyers skim and sign without involving lawyers at all.
- **PROOF:** HN veteran joshyeager in "Ask HN: Describe your first enterprise sale", reporting that offering a standard bi-directional NDA with identical terms skips two weeks of legal negotiation. ([source](https://news.ycombinator.com/item?id=11515307))

### `SALES-085` — founder-discovery-calls (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:BAD-TIMING`)
- **DON'T:** DO NOT pitch logical product arguments in outbound or early discovery calls before disarming the prospect's interruption defense and getting them to articulate a real problem.
- **WHEN:** Cold outreach or unrequested sales conversations where the prospect did not initiate the search for a solution.
- **WHY:** When the prospect's brain frames the salesperson as an unwanted interruption, the most urgent problem they want to solve is ending the call; logical product arguments are routed straight to /dev/null and produce zero conversion.
- **PROOF:** HN user btilly citing Oren Klaff's Pitch Anything and his wife's sales shift—moving from unsolicited logical problem-solving (zero sales) to playfully eliciting a prospect-owned problem first. ([source](https://news.ycombinator.com/item?id=18241160))

### `SALES-202` — saas_discovery_first_five_minutes (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:BAD-TIMING`)
- **DON'T:** DO NOT start asking discovery questions without spending the first 5 minutes setting rules of engagement on call objective, agenda, and end-of-call decision.
- **WHEN:** Opening the first 5 minutes of a 30-minute or 45-minute SaaS discovery or sales call.
- **WHY:** What you do in the first 5 minutes governs the next 25–40 minutes; skipping upfront expectation management drastically raises the odds that the call derails with the buyer getting agitated by questions or interrupting with "Just show me the product."
- **PROOF:** Caliber (Formerly pclub.io) in "The Perfect 'Script' For the First 5 Minutes of Your SaaS Sales Call [part 1]", showing how rules-of-engagement alignment prevents buyer agitation and premature product-demo demands. ([source](https://www.youtube.com/watch?v=1QGiYd1dFS8))

### `SALES-203` — saas_discovery_agenda_alignment (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** DO NOT conflate agreeing on the call's objective with aligning on the agenda; explicitly align on the specific discussion line items that serve that objective.
- **WHEN:** Establishing rules of engagement during the first 5 minutes of a SaaS discovery call.
- **WHY:** Even if a buyer agrees to a high-level outcome, failing to align on the concrete line items you will cover leaves them unprepared for diagnostic probing and recreates friction when you start digging into their problems.
- **PROOF:** Caliber (Formerly pclub.io) in "The Perfect 'Script' For the First 5 Minutes of Your SaaS Sales Call [part 1]", separating Key #1 (align on the objective/outcome) from Key #2 (align on the agenda line items in service of that objective). ([source](https://www.youtube.com/watch?v=1QGiYd1dFS8))

### `SALES-204` — saas_discovery_end_decision_alignment (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** DO NOT finish your first-5-minutes alignment without getting mutual agreement on the decision you will make at the end of the call (unless already baked into the objective).
- **WHEN:** Completing upfront expectation setting at the start of a SaaS discovery call when the objective does not already specify the exit decision.
- **WHY:** If you omit aligning on the end-of-call decision upfront, you have no mutually agreed anchor to call back to when the clock runs down, turning the close of the call into an awkward, unproductive scramble.
- **PROOF:** Caliber (Formerly pclub.io) in "The Perfect 'Script' For the First 5 Minutes of Your SaaS Sales Call [part 1]", detailing Key #3 (aligning on the end-of-call decision so you can call back to it at the end of the call). ([source](https://www.youtube.com/watch?v=1QGiYd1dFS8))

### `SALES-206` — saas_discovery_interrogation_trap (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OVERDONE`)
- **DON'T:** DO NOT overcorrect from pitching into interrogating the prospect with question after question without giving product context and credibility in return.
- **WHEN:** Conducting the ~20-minute diagnostic core of a 30-minute discovery call after holding back a premature pitch.
- **WHY:** Extracting information relentlessly without trading value or demonstrating how your product solves the pain destroys buyer trust, leaving prospects ending the call asking "what the hell do you actually do?" and refusing another meeting.
- **PROOF:** Armand Farrokh and Nick Cegelski (30 Minutes to President's Club) in "Discovery Masterclass: Everything You Need to Run a Perfect Discovery Call [part 1]", explaining why interrogation-only discovery kills trust and next-call conversion. ([source](https://www.youtube.com/watch?v=y0H6G7toc9s))

### `SALES-262` — sales_consequence_discovery (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OVERDONE`)
- **DON'T:** DO NOT stop discovery at surface-level symptoms (such as low energy or poor focus); probe up to six consequence layers deep down to business failure and family impact.
- **WHEN:** Qualifying an inbound or booked prospect who already raised their hand for help yet hesitates to commit.
- **WHY:** Buyers do not act to gain minor surface improvements; unless questioning walks them through cascading consequences (lost productivity -> lost revenue -> business closure -> inability to provide for family), they feel no pain or fear of future pain and default to stalling.
- **PROOF:** Jeremy Miner ('9 Minute Training To Destroy Any Sales Objection'): in a live roleplay for health coaching, Miner drills six layers past 'low energy/brain fog' to lost productivity -> lost revenue -> business closure -> unemployment -> inability to provide for family, stating 'that's where the sale's made.' ([source](https://www.youtube.com/watch?v=mDWUpuumAuo))

## 4. Demo, POC, Free Trial & Enterprise Product Fit (`21` walls · `3` Diamond S3)
> **Target / Criterion:** POC Win Rate %, Sales Cycle Days, Technical Sign-Off

### `SALES-314` — lead_magnet_cannibalization (`DIAMOND-S3` · `INFORMAL-ONLY` · `STPA:OVERDONE`)
- **DON'T:** NEVER give away substantive course or community modules for free expecting users to upgrade into paid upsells
- **WHEN:** Designing an info-product or digital framework funnel across newsletters, courses, and paid communities
- **WHY:** Giving away core curriculum for free anchors perceived product value at $0 and satisfies the user's immediate curiosity, collapsing paid conversion nearly to zero because buyers see no reason to pay for the rest.
- **PROOF:** Tim Stoddart tested launching "The Machine Method" with a free course/community lead magnet and watched sales drop virtually to zero—calling it a "huge failure" because people don't value free products—forcing him to kill the free community and re-bundle everything behind a paywall. ([source](https://www.youtube.com/watch?v=zTKYJWAEl78))

### `SALES-033` — Enterprise API Product-Market Fit (`DIAMOND-S3` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** DO NOT ship a strict binary pass/fail B2B identity or compliance API without an authorized human-override ("escape hatch") mechanism for senior-approved exceptions.
- **WHEN:** Selling drop-in KYC, fraud, or identity-verification APIs into high-touch enterprise or VIP service verticals (e.g., luxury travel).
- **WHY:** Unoverridable automated gating prevents the customer's senior leadership from fulfilling legitimate high-trust edge cases when a VIP refuses standard verification, causing deal-blocking operational stalls or abandonment of the API integration.
- **PROOF:** Launch HN: Didit (YC W26) thread (`btown`), detailing travel-industry cases with luxury/celebrity clients where senior parties agreed on a high-trust one-off exception, yet simple API integrations blocked fulfillment due to no override escape hatch. ([source](https://news.ycombinator.com/item?id=47324296))

### `SALES-329` — pricing_and_early_monetization (`DIAMOND-S3` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT offer permanent free accounts or zero-commitment free trials as your primary validation mechanism in a bootstrapped micro-SaaS.
- **WHEN:** Testing product-market fit and gathering roadmap feedback in the first 6-12 months of a bootstrapped B2B SaaS.
- **WHY:** Non-paying users flood roadmaps with low-intent feature noise while masking true willingness to pay, delaying revenue and stranding founders in the early cash-flow survival valley.
- **PROOF:** Mike Hill (Curator.io, Frill.co, $200K combined MRR) bans free accounts at launch and instead sells $59-$100 private Lifetime Deals in niche Facebook groups/communities so early feedback comes exclusively from paying customers. ([source](https://www.youtube.com/watch?v=67zh8_yiPh4))

### `SALES-344` — b2b_saas_free_trials (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT offer free trials on a B2B lead-list or verified contact-data SaaS product instead of requiring upfront payment.
- **WHEN:** When pricing a B2B lead-generation or verified contact-database platform where users want immediate list exports.
- **WHY:** Free trials attract low-intent opportunists who abuse trial limits to extract verified leads and churn without paying, corrupting demand validation while burning list-verification costs.
- **PROOF:** Starter Story founder Andre Haykal Jr. explicitly avoided free trials for ListKit—starting as a Yep.so productized service where B2B buyers paid upfront for 24-hour manually verified lists—filtering out low-intent freebie seekers and scaling to $1M+ ARR in 87 days. ([source](https://www.youtube.com/watch?v=WctFUP4w0sc))

### `SALES-348` — digital_product_funnels (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OVERDONE`)
- **DON'T:** NEVER force prospects through a 45-minute automated webinar funnel to sell a sub-$100 digital product or tactical course
- **WHEN:** When designing the sales and checkout flow for an entry-level info-product, template pack, or low-ticket course
- **WHY:** High-ticket sales choreography introduces severe time-to-price friction for a $50 purchase, causing warm prospects to abandon mid-presentation instead of completing a direct checkout.
- **PROOF:** Justin Welsh spent roughly 3 months writing scripts, building slides, and assembling a 45-minute webinar funnel to sell his $50 LinkedIn Playbook, getting mediocre conversions from viewer drop-off until he deleted the webinar for direct landing pages and newsletter links. ([source](https://www.youtube.com/watch?v=v6IF-lVuvbs))

### `SALES-014` — B2B Self-Serve & Product-Led Funnel (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT bury the actual product interface behind marketing "features" copy and documentation subpages on a B2B SaaS landing page instead of putting real screenshots or a dummy-data sandbox front and center.
- **WHEN:** B2B/developer SaaS landing pages and launch announcements evaluated by skeptical technical buyers who skim before committing to demos or trials.
- **WHY:** Forcing prospects to hunt through prose feature lists and documentation to visualize the tool induces immediate comprehension friction and evaluation drop-off; concrete UI proof or an interactive sandbox lets buyers verify workflow fit within seconds.
- **PROOF:** Launch HN: Porter (YC S20) (`brap`), noting evaluators typically must dig through docs and feature pages just to glimpse an offering, whereas front-and-center screenshots (or an embedded simplified dummy-data sandbox) immediately convey the product. ([source](https://news.ycombinator.com/item?id=26993421))

### `SALES-030` — developer_plg_evaluation (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT eliminate self-serve evaluation access for developer-facing APIs, nor offer uncapped production capacity when a strictly capped evaluation tier suffices.
- **WHEN:** Selling API-driven B2B infrastructure where technical buyers must test integration compatibility before committing budget.
- **WHY:** Blocking evaluation behind sales friction eliminates you from the buyer's shortlist immediately, whereas capping output duration or volume lets engineers validate integration fit as a sandbox without cannibalizing paid production revenue.
- **PROOF:** HN 'SaaS Pricing: Our Big Free Plan Mistake' thread: RangerScience skipped competitors that could not be easily evaluated and selected Zencoder because its ~5-second capped free encoding tier let them verify API ergonomics without enabling free production use. ([source](https://news.ycombinator.com/item?id=9798726))

### `SALES-037` — Enterprise Technical Qualification (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** DO NOT pitch GUI/browser automation to enterprise ops buyers without solving target-site anti-bot hostility, UI layout drift, single-execution idempotency, and failure observability.
- **WHEN:** Selling RPA or automated UI-workflow software to enterprise teams automating across third-party web apps or frequently updated GUIs.
- **WHY:** Sites hostile to Selenium/bot traffic block runs and minor UI updates break brittle visual/selector scripts, forcing costly script rewrites; without idempotency ("make sure it only happens once") and automated failure alerts, buyers risk silent data loss or duplicated transactions.
- **PROOF:** Launch HN: ElectroNeek (YC W20) thread (`charlesdaniels`), citing SikuliX GUI script breakage whenever UI layouts/colors/icons changed and flagging bot-hostile sites, once-only execution guarantees, and error notification gaps. ([source](https://news.ycombinator.com/item?id=23770214))

### `SALES-039` — enterprise_adoption_and_trust (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT force enterprise buyers onto a vendor-hosted cloud control plane for core operational infrastructure without offering a self-hosted option first.
- **WHEN:** B2B infrastructure startups selling tools that underpin all company operations (such as intercepting production AWS CLI commands) to enterprise buyers.
- **WHY:** Enterprises are wary of handing over operational control to an external vendor up front, blocking initial sales; offering self-hosted gets the product in the door, after which enterprises willingly pay more for a hosted cloud version once they experience running it themselves.
- **PROOF:** HN Launch critique of Runops (YC W21) by 0xbadcafebee advising a self-hosted Enterprise release before expecting hosted-cloud adoption. ([source](https://news.ycombinator.com/item?id=26385434))

### `SALES-044` — enterprise_security_gtm (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** DO NOT sell enterprise Kubernetes or infrastructure governance tools exclusively as client-side or CI/CD CLIs that lack in-cluster admission enforcement.
- **WHEN:** Selling policy-as-code or security compliance products to enterprise platform teams whose developers have direct cluster access or run operators that dynamically spawn resources.
- **WHY:** Platform teams cannot rely on voluntary developer compliance or CI/CD-only gates when direct cluster access and Kubernetes operators create resources outside the pipeline, leaving an unclosed enforcement gap that invalidates the governance promise.
- **PROOF:** Show HN: Datree (YC W20) thread, where infrastructure practitioner mr_moose contrasted Datree's dev-side CLI/CI model against in-cluster admission controllers OPA Gatekeeper and Kyverno. ([source](https://news.ycombinator.com/item?id=28918850))

### `SALES-065` — regulated_vertical_sales (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT pitch automated AI data extraction to finance-sector buyers if outputs require manual number-by-number auditing or table reformatting.
- **WHEN:** Selling AI document-to-table automation into financial workflows with low error tolerance and strict data-security standards.
- **WHY:** In high-accuracy finance workflows, if analysts must manually verify every cell and fix table formatting to trust the output, the audit overhead wipes out the promised time savings and blocks procurement alongside security concerns.
- **PROOF:** Launch HN: Midship (YC S24) thread, where misstercool highlighted finance-sector barriers around strict privacy/security requirements and buyers' unwillingness to manually audit extracted tables for accuracy and exact formatting. ([source](https://news.ycombinator.com/item?id=42066500))

### `SALES-070` — sales-tooling-adoption (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** DO NOT deploy real-time mid-call AI prompting without proving low cognitive distraction on messy/accented outbound calls and integrating CRM deal context.
- **WHEN:** Selling AI call copilots into enterprise outbound or account-executive teams running live prospect conversations.
- **WHY:** Live mid-call whispers compete for the rep's working memory during unpredictable, accented conversations, causing reps to ignore them; meanwhile, enterprise managers reject isolated call tools that lack Salesforce account, email, and pipeline integration.
- **PROOF:** HN users lzy and kjellsbells on Launch HN: Nomi (YC X25), noting reps tune out distracting live suggestions on unstructured/accented calls and enterprise buyers expect Salesforce/deal-aware context like Gong and Clari. ([source](https://news.ycombinator.com/item?id=44098706))

### `SALES-197` — saas_discovery_to_demo_continuity (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OVERDONE`)
- **DON'T:** DO NOT stop running discovery after the initial 30-minute call and treat the follow-up 45-minute demo call as purely a product walkthrough.
- **WHEN:** Transitioning from an initial 30-minute discovery call into the second call (typically a 45-minute SaaS demo).
- **WHY:** If you only covered business pain and perceived root causes on Call 1, dropping discovery afterward leaves negative impact and compelling future state unexplored, weakening deal urgency across the first half of the sales cycle.
- **PROOF:** Caliber (Formerly pclub.io) in "Deadly Sales Mistake: Stop 'Cramming' Discovery Into Your First Call [part 1]" explaining how PClub.io carries unfinished discovery (negative impact and compelling future state) directly into the 45-minute demo call. ([source](https://www.youtube.com/watch?v=0bDkhkkXC_4))

### `SALES-201` — saas_demo_macro_vs_micro_structure (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT treat a single-capability demo framework like FAVORITE as your macro 45-minute demo call outline instead of repeating it per capability.
- **WHEN:** Planning and running a 45-minute SaaS sales demo that covers three or more product capabilities.
- **WHY:** Applying a per-capability loop once across the entire call breaks the tight coupling between pain framing, current-state reflection, and UI walkthroughs, leaving subsequent features unanchored and turning the middle of the demo into a generic feature tour.
- **PROOF:** Caliber (Formerly pclub.io) in "8 Sales Demo Tips That Closed $100,000,000 Worth of SaaS [part 1]", explicitly warning that FAVORITE must be repeated several times inside one 45-minute demo (e.g., 3 times for 3 features) rather than used as the macro call structure. ([source](https://www.youtube.com/watch?v=GCvGtkgqK0Q))

### `SALES-227` — enterprise_poc_engineering_bakeoff (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT expect enterprise buyers evaluating $250k+ ARR contracts to commit from slide decks without letting their engineers implement, break, and run the tech against Gartner MQ rivals.
- **WHEN:** Selling quarter-million-dollar annual recurring revenue infrastructure or developer tools into mature engineering organizations.
- **WHY:** Enterprise buyers cannot verify product quality or fit until their own engineers deploy, stress-test, and troubleshoot it for up to 6 months alongside competing Gartner Magic Quadrant vendors.
- **PROOF:** HN veteran violentvinyl in "Enterprise Sales Guide: The Process of Selling Enterprise Software Demystified", noting buyers must implement, break, and troubleshoot tech for up to 6 months against competitors before committing $250k ARR. ([source](https://news.ycombinator.com/item?id=9611668))

### `SALES-321` — enterprise_trust_compliance (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** DO NOT pitch regulated or enterprise deal-room software as closed-source without early SOC 2 compliance or a self-hosted option.
- **WHEN:** When displacing entrenched B2B incumbents like DocSend in security-sensitive workflows such as fundraising, M&A, and due diligence.
- **WHY:** Enterprise and EU compliance teams block uncertified closed-source startups from hosting confidential documents, stalling deals in security review unless self-hosting or SOC 2 removes trust friction.
- **PROOF:** Marc Seitz and Iuliia Shnai (Papermark, $900K ARR) used an AGPL v3 self-hostable open-source wedge plus automated SOC 2 compliance to win regulated EU and enterprise buyers who initially sought self-hosting for GDPR/HIPAA and later converted to paid managed cloud plans. ([source](https://www.youtube.com/watch?v=F8i0kkrQ8_o))

### `SALES-198` — saas_demo_pain_framing (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** NEVER demonstrate a SaaS capability without first spending at most 10 seconds framing the exact buyer pain it solves via a peer challenge or discovery callback.
- **WHEN:** Introducing any individual feature or capability during a 45-minute SaaS sales demo.
- **WHY:** When you show software without an upfront 10-second pain frame, the buyer's primary thought becomes "what problem does this solve for me?"—a failure mode that bores buyers, destroys perceived value, and drives them toward competitors.
- **PROOF:** Caliber (Formerly pclub.io) in "8 Sales Demo Tips That Closed $100,000,000 Worth of SaaS [part 1]", teaching the "F" (Frame the pain in 10 seconds max) step of the FAVORITE framework used to close Gong's first $100M in SaaS ARR. ([source](https://www.youtube.com/watch?v=GCvGtkgqK0Q))

### `SALES-199` — saas_demo_pain_amplification (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** DO NOT transition straight from framing a pain into clicking through your product UI without first asking "how are you handling that issue today?"
- **WHEN:** Immediately after delivering the 10-second pain frame for a capability in a live SaaS demo.
- **WHY:** Skipping the follow-up question prevents the buyer from expanding and ruminating on their current workflow pain, leaving the problem unsolidified in their own words before you attempt to pitch the fix.
- **PROOF:** Caliber (Formerly pclub.io) in "8 Sales Demo Tips That Closed $100,000,000 Worth of SaaS [part 1]", detailing the "A" (Ask a question) step of the FAVORITE demo framework created while scaling Gong. ([source](https://www.youtube.com/watch?v=GCvGtkgqK0Q))

### `SALES-200` — saas_demo_outcome_visualization (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:BAD-TIMING`)
- **DON'T:** NEVER start clicking around in a "whiz-bang" feature before prompting the buyer with an "Imagine..." value statement to visualize the desired outcome.
- **WHEN:** Right after the buyer explains how they currently handle the framed pain and immediately before showing the UI for that capability.
- **WHY:** Jumping directly into software clicks before building a "mental movie" of the target outcome strips the feature of context and leaves buyers indifferent instead of eager to consume how the capability works.
- **PROOF:** Caliber (Formerly pclub.io) in "8 Sales Demo Tips That Closed $100,000,000 Worth of SaaS [part 1]", presenting the "V" (Visualize the outcome) step of the FAVORITE framework used at Gong. ([source](https://www.youtube.com/watch?v=GCvGtkgqK0Q))

### `SALES-220` — enterprise_executive_pitch_positioning (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER fill senior enterprise pitch decks with UI walkthroughs, workflow automation demos, or time-saving features instead of one-page revenue-impact data and case studies.
- **WHEN:** Pitching senior enterprise decision makers who do not personally use the software and hold P&L responsibility for their business unit.
- **WHY:** Senior buyers rarely use the tool and are far less sensitive to technology costs or staff time savings than to top-line revenue growth; feature walkthroughs bore them and fail to justify budget allocation.
- **PROOF:** HN veteran lefstathiou in "Ask HN: Describe your first enterprise sale", who ripped out UI walkthrough and time-saving slides in favor of a one-page data summary and two revenue-generating case studies. ([source](https://news.ycombinator.com/item?id=11515307))

### `SALES-223` — technical_buyer_self_serve_evaluation (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER lock technical product specifics or hands-on evaluation behind mandatory salesperson-guided demos without offering an optional self-serve inspection path.
- **WHEN:** Selling enterprise software to busy technical evaluators or engineers who want to inspect product specifics independently before engaging sales.
- **WHY:** Forcing a live sales gate over deep-dive documentation or trial access adds friction that causes busy technical buyers to disqualify the product entirely without ever evaluating it.
- **PROOF:** HN veteran thirdsun in "My Losing Battle with Enterprise Sales", stating that mandatory sales guidance without an optional self-serve deep dive usually results in dropping the product from consideration. ([source](https://news.ycombinator.com/item?id=19007221))

## 5. Pricing Architecture, Packaging & Unit Economics (`81` walls · `22` Diamond S3)
> **Target / Criterion:** ACV, Gross Margin %, LTV/CAC, Bracket Economics

### `SALES-109` — institutional_discount_resale (`DIAMOND-S3` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER grant discounted institutional pricing on like-grade goods to a hospital that resells them into local retail competition.
- **WHEN:** When a manufacturer and wholesale distributor sell pharmaceuticals of like grade and quality to a hospital on more favorable price and credit terms than to nearby retail pharmacies.
- **WHY:** When the favored hospital resells those discounted products through a retail-facing professional pharmacy in competition with independent pharmacies, the manufacturer, wholesaler, and hospital all face joint treble-damage and injunctive litigation under Robinson-Patman § 2 and Sherman §§ 1 and 2.
- **PROOF:** Rudner, dba Allan Drugs v. Abbott Laboratories, McKesson Corp., and Timken Mercy Medical Center, 664 F. Supp. 1100 (N.D. Ohio 1987) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-310` — subscription_fatigue_pricing (`DIAMOND-S3` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER force single-purpose micro-SaaS utilities onto low $5/month subscriptions when one-time fees fit the value
- **WHEN:** Pricing lightweight creator or productivity micro-tools with narrow single workflows
- **WHY:** Consumer subscription fatigue crushes checkout conversion at $5/month and compounds ~10% monthly micro-SaaS churn, whereas higher one-time lifetime payments capture far more cash upfront.
- **PROOF:** Marc Lou observed ~10% monthly churn across micro-SaaS tools and found that switching products like IndiePage, MakeLanding, and HabitsGarden from low $5/month subscriptions to $47-$100+ one-time lifetime deals dramatically increased conversion rates. ([source](https://www.youtube.com/watch?v=D4fkiQfzw_I))

### `SALES-320` — saas_unit_economics (`DIAMOND-S3` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER try to scale a $50/month standalone SaaS plan purely on cold paid ads without a high-ticket ($300–$400/mo) creator webinar bridge.
- **WHEN:** When scaling prosumer or SMB SaaS products on paid traffic where rising CPAs compress first-month payback.
- **WHY:** Low monthly ARPU leaves insufficient gross margin against paid-ad CAC to recoup spend before early churn, trapping growth campaigns in negative cash payback.
- **PROOF:** Loïc Berthelot (Infuspy, Minea, Drop Magic; $35K–$750K+ MRR) found scaling $50/mo SaaS on paid ads unviable on unit economics, fixing margins by partnering with niche creators (driving 60%+ of sales via YouTube) and selling $300–$400/mo bundled offers via creator-led webinars. ([source](https://www.youtube.com/watch?v=-OPKa8DIzKU))

### `SALES-326` — subscription_vs_one_time (`DIAMOND-S3` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER stay trapped on pure one-time purchases for an episodic utility product out of fear of natural user churn.
- **WHEN:** When monetizing a high-traffic episodic utility like a resume builder where users leave after achieving their goal.
- **WHY:** One-time pricing resets monthly revenue to zero every 30 days and locks you into feast-or-famine acquisition, whereas recurring subscriptions build a more predictable revenue baseline even with high category churn.
- **PROOF:** Fernando Pessagno initially ran ResumeMaker.Online on one-time purchases before warning that "you go back to zero" every month; pivoting to a SaaS subscription—despite acknowledging high job-seeker churn—helped scale his two apps past $15,000/month MRR. ([source](https://www.youtube.com/watch?v=G4nsGvL4Fo0))

### `SALES-333` — consumer_subscription_pricing (`DIAMOND-S3` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER apply standard $60-$100/year adult SaaS pricing benchmarks to mobile apps targeting teenage or student athletes.
- **WHEN:** When setting annual and monthly subscription prices for a niche youth-sports or teen-focused consumer mobile app.
- **WHY:** Teens and college athletes lack adult productivity budgets and mentally anchor digital purchases against $10-$20 gaming currencies like V-Bucks or Robux; exceeding that threshold triggers steep paywall abandonment.
- **PROOF:** Christian Rac and Braylin Byrd (3AK Track & Field, $20K/mo MRR, ~40,000 users) ignored $60-$70+ SaaS pricing norms and priced at ~$30/year ($10/month) to match teen V-Bucks/Robux spending habits, hitting $10K in month one. ([source](https://www.youtube.com/watch?v=DiRxTfnHTaY))

### `SALES-334` — subscription_vs_event_licensing (`DIAMOND-S3` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER lock episodic or live-event B2B customers into recurring monthly SaaS subscriptions as your only payment model.
- **WHEN:** When monetizing live-event, broadcast, or project tools that buyers actively need for intermittent single engagements.
- **WHY:** Customers needing a tool for one show resent recurring charges, driving immediate post-event cancellations, double-digit monthly churn, refund support load, and resistance to recommending the product.
- **PROOF:** Lukas Hermann (Stagetimer, $25K+ MRR, ~85% margin) initially offered only monthly SaaS subscriptions and suffered ~12% monthly churn from one-off event users canceling immediately; adding one-time event licenses cut churn under 3%. ([source](https://www.youtube.com/watch?v=HBCwzfFbopE))

### `SALES-338` — pricing_model_fit (`DIAMOND-S3` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT rely on monthly recurring subscriptions as the primary monetization model for skill-building or daily-challenge platforms that users graduate from.
- **WHEN:** When pricing developer education, coding-practice, or interview-prep platforms with large free user bases.
- **WHY:** Because learners naturally outgrow practice challenges once they build competence or land a job, recurring MRR hits a low ceiling regardless of total signups, whereas upfront one-time passes capture willingness to pay before natural graduation.
- **PROOF:** Florin Pop (47QXbPGyzBI) grew iCodeThis to tens of thousands of members and ~$67K lifetime revenue, yet recurring subscriptions stalled around ~$300 MRR—with most revenue coming from one-time payments—before founder burnout led to a $50K sale to Boot.dev. ([source](https://indiemakerlist.com/exits/icodethis-acquired-by-boot-dev/))

### `SALES-340` — api_pricing_and_monetization (`DIAMOND-S3` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER force spiky B2B scraping-API customers into rigid expiring monthly subscriptions instead of non-expiring pay-as-you-go credit packs
- **WHEN:** When pricing a developer data-extraction API characterized by bursty batch jobs and extreme power-law usage across customers.
- **WHY:** Occasional batch buyers cancel recurring subscriptions immediately after finishing one job, while flat monthly tiers severely under-monetize the tiny cohort of high-volume power users responsible for the majority of compute and revenue.
- **PROOF:** Adrian Horning (Scrape Creators, $20K/mo) avoided rigid monthly subscriptions in favor of non-expiring credit packs ($47 for 25K credits to $497 for 500K credits, plus zero-credit cache hits via cache_max_age), where ~12 power users out of ~600 paying customers drive most revenue while servers cost ~$400/mo. ([source](https://www.youtube.com/watch?v=4BsxnGRbF4k))

### `SALES-345` — community_pricing_retention (`DIAMOND-S3` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER default to recurring annual or monthly subscriptions for a niche professional community run by a 1-to-2 person team.
- **WHEN:** When pricing a peer-network community where ongoing operational capacity is tightly capped and member value is episodic or front-loaded.
- **WHY:** Chasing annual renewals locks a tiny team into an endless churn-prevention and re-selling treadmill that consumes operational bandwidth and drives founder burnout; switching to lifetime pricing removes renewal churn management altogether.
- **PROOF:** Milly Tamati (Generalist World, $30K/month from a remote Scottish island with ~1 full-time employee) tested pricing from $150 up to $8,500 over 3 years before eliminating recurring revenue entirely in favor of a sliding-scale lifetime membership ($250, $500, or $950) to stop chasing annual renewals. ([source](https://www.youtube.com/watch?v=ICTRNFIdZvc))

### `SALES-346` — pricing_and_packaging (`DIAMOND-S3` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER launch an unproven solo-founder AI utility app behind a recurring monthly subscription instead of one-time BYOK pricing
- **WHEN:** Launching a first-version AI productivity or canvas wrapper from an unknown solo brand with zero existing trust
- **WHY:** Strangers balk at committing to yet another recurring monthly subscription for an untested solo-built AI UI, stalling sales near zero; shifting LLM token costs to users via Bring-Your-Own-Key (BYOK) removes variable API liability so one-time lifetime access converts buyers immediately.
- **PROOF:** Praneeth Pike quit his $250K/yr job and spent 3 months building RabbitHoles AI (now Slashspace) on a monthly subscription model, seeing virtually no traction; pivoting to one-time/lifetime pricing ($189-$249 lifetime, $89/yr option) with BYOK generated $80K in the next 6 months and $130K+ total. ([source](https://www.youtube.com/watch?v=hYW9YDwHE20))

### `SALES-015` — b2b_agency_pricing (`DIAMOND-S3` · `INFORMAL-ONLY` · `STPA:OVERDONE`)
- **DON'T:** Do not keep SMB-tier agency retainer pricing when your customer base has moved up-market to mid-size companies, and do not assume raising prices will hurt conversion.
- **WHEN:** When a B2B agency transitions from serving SMBs to mid-size clients while experiencing high close rates (60–70%) and low annual churn (10–20%).
- **WHY:** Mid-market buyers use price as a credibility signal; being too cheap makes legitimate mid-market companies doubt the agency is legit, causing you to lose high-caliber prospects while undercharging the clients who sign without resistance.
- **PROOF:** Alex Hormozi ('What Agencies Get Wrong About Pricing'): A $2M/yr performance-marketing agency with 40 mostly mid-size clients on $3,500–$10,000/mo retainers had a 60–70% close rate and 10–20% annual churn, and closed a $15K/mo deal without the client batting an eye—demonstrating undercharging and lost legitimacy among mid-market buyers. ([source](https://www.youtube.com/watch?v=KyKUym0Ezhw))

### `SALES-020` — b2b_pricing_freemium (`DIAMOND-S3` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT offer a free plan for operational B2B software targeting traditional, non-technical businesses expecting zero-price to accelerate adoption.
- **WHEN:** Selling workflow or operational software to non-tech enterprises where adopting a tool requires internal staff training, workflow changes, and handing over business data.
- **WHY:** Decision-makers perceive free B2B software as an unsupported toy from a fragile '2-person ramen' shop that may vanish with their data while still burning real payroll time to implement; charging substantial license fees buys perceived vendor longevity and support accountability.
- **PROOF:** HN 'SaaS Pricing: Our Big Free Plan Mistake' thread: arihant reported that management at a <50-person film-industry company rejected free tools as risky toys and paid heavily for Ooyala licenses just to upload videos to YouTube because high price implied guaranteed support. ([source](https://news.ycombinator.com/item?id=9798726))

### `SALES-031` — early-adopter pricing psychology (`DIAMOND-S3` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** Do NOT underprice a superior new product when selling to early adopters.
- **WHEN:** Selling an innovative product to early-stage customers whose primary goal is beating their competition and gaining a performance edge.
- **WHY:** Early adopters are not price-sensitive; an unexpectedly low price signals hidden defects or reputation risk ('why is it too good to be true? what is the catch?'), which lengthens sales cycles and delays traction rather than accelerating it.
- **PROOF:** Kevin Hale, 'Startup Pricing 101 (Part 3)'—warns that early adopters seek competitive edge rather than discounts, so undercharging triggers 'what is the catch?' skepticism and slows sales velocity. ([source](https://www.youtube.com/watch?v=jwXlo9gy_k4))

### `SALES-076` — tiered_pricing_architecture (`DIAMOND-S3` · `INFORMAL-ONLY` · `STPA:OVERDONE`)
- **DON'T:** Do not apply decreasing percentage-of-ad-spend fee tiers retroactively across earlier spend brackets.
- **WHEN:** When designing volume-discounted percentage-of-ad-spend agency pricing tiers across spend watermarks (e.g., $20K, $100K, $200K/month).
- **WHY:** Making a lower top-tier percentage retroactive cannibalizes revenue earned on lower brackets whenever a client crosses a watermark; keeping each lower percentage strictly marginal preserves high-margin incremental revenue ("just clicking buttons") while exploiting survivorship bias so prospects focus on the tiny top-tier rate.
- **PROOF:** Alex Hormozi ('What Agencies Get Wrong About Pricing'): Hormozi structures ad-spend scaling with marginal brackets (e.g., $6,000 base up to $20K spend, +5% on $20K–$100K, +2.5% on $100K–$200K) where the 2.5% rate only applies to incremental spend above $100K and adds on top rather than reducing fees on prior tiers. ([source](https://www.youtube.com/watch?v=KyKUym0Ezhw))

### `SALES-182` — saas_value_based_pricing (`DIAMOND-S3` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER price mission-critical B2B SaaS strictly linearly per unit (e.g., $11/server stepping down to $7) when customer value scales exponentially.
- **WHEN:** Pricing infrastructure or operations SaaS where core commercial accounts run ~7+ units protecting high-revenue systems.
- **WHY:** Linear per-unit pricing severely undercharges serious buyers (charging Server Density's 7-server sweet spot just $79/month to page a $10,000/month on-call sysadmin preventing thousands of dollars/minute in losses) while leaving 50x+ value uncaptured.
- **PROOF:** Patrick McKenzie (patio11) in "Doubling SaaS Revenue By Changing The Pricing Model" analyzing Server Density's shift away from $11/$8/$7-per-server + $2/website pricing. ([source](https://www.kalzumeus.com/2012/08/13/doubling-saas-revenue/))

### `SALES-183` — saas_floor_pricing_segmentation (`DIAMOND-S3` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER offer an ultra-cheap $9-$13/month B2B SaaS entry plan out of fear of competing with free alternatives.
- **WHEN:** Setting the minimum price floor for a B2B SaaS product accessible to hobbyists or single-unit low-cost VPS users.
- **WHY:** Sub-$15/month tiers disproportionately attract pathological customers whose tool fee rivals their cheap VPS; they contribute negligible revenue while flooding support with hostile demands, refusing discovery calls, and complaining about price.
- **PROOF:** Patrick McKenzie (patio11) citing Server Density's $13/month accounts ("worst possible pathological customers") and his own Appointment Reminder $9 plan mistake that hurt him for a year. ([source](https://www.kalzumeus.com/2012/08/13/doubling-saas-revenue/))

### `SALES-193` — saas_experiment_statistics (`DIAMOND-S3` · `CODE-PROVABLE:python_math_sim` · `STPA:OMITTED`)
- **DON'T:** DO NOT blindly trust an A/B testing tool's dashboard confidence percentage on aggregate revenue-per-visitor without verifying its statistical assumptions.
- **WHEN:** Reading split-test revenue dashboards (e.g., VWO) computed over small counts of discrete, skewed plan prices ($99, $299, $499).
- **WHY:** Off-the-shelf A/B dashboards compute confidence intervals for aggregate averages using distributional assumptions that break on sparse, discrete SaaS plan conversions (18-23 cards), giving unwarranted certainty unless backed by domain knowledge of account behavior.
- **PROOF:** Patrick McKenzie (patio11) questioning VWO's reported 93% confidence interval ($0.19 +/- $0.08 vs $0.41 +/- $0.16) on Server Density's discrete plan conversion data. ([source](https://www.kalzumeus.com/2012/08/13/doubling-saas-revenue/))

### `SALES-208` — saas_startup_price_anchoring (`DIAMOND-S3` · `INFORMAL-ONLY` · `STPA:OVERDONE`)
- **DON'T:** NEVER underprice an early-stage SaaS product drastically below incumbents to buy market share; stay within 70-80% of competitor pricing.
- **WHEN:** When launching or pricing an early-stage SaaS product against established, higher-priced competitors to win initial customers.
- **WHY:** Struggling buyers equate low price with low value and ignore steeply discounted products as budget toys, while depressed MRR/ARR starves sales-funded growth and forces outside investor dependency.
- **PROOF:** Matt Wolach citing Patrick Campbell (ProfitWell) in "SaaS Pricing Mistakes", explaining startups must price at 70-80% of competitor cost to avoid budget-tier perception and ARR cash starvation. ([source](https://www.youtube.com/watch?v=NR0A2Fg9S9Y))

### `SALES-267` — zero_ingest_scan_amplification_trap (`DIAMOND-S3` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER market '$0 ingest' while metering on data scanned per query when customer monitoring dashboards auto-refresh continuously.
- **WHEN:** Observability and analytics platforms pivoting from storage/ingest metering to compute or data-scanned credit models.
- **WHY:** Users ingest verbose logs assuming collection is free, only for scheduled dashboard refreshes and ad-hoc queries to re-scan raw datasets continuously—multiplying credit burn exponentially and forcing customers onto fixed-cost open-source alternatives.
- **PROOF:** Sumo Logic's 'Flex Pricing' ($0 ingest, charging on data scanned by queries and dashboards) produced widespread bill shock when auto-refreshing dashboards multiplied scan credit burn, driving migrations to OpenSearch and Grafana Loki. ([source](https://betterstack.com/community/comparisons/new-relic-vs-sumo-logic/))

### `SALES-268` — hybrid_ai_seat_cannibalization (`DIAMOND-S3` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT keep per-seat licensing as the sole primary revenue meter when shipping AI agents that automate away customer headcount.
- **WHEN:** Workflow B2B SaaS (helpdesk, CRM, back-office) embedding autonomous AI agents that perform tasks previously done by licensed human employees.
- **WHY:** Pure per-seat pricing creates direct negative alignment: the better the AI performs, the fewer human seats the customer needs at renewal, shrinking vendor ARR even as the software handles vastly higher operational volume.
- **PROOF:** Enterprise case studies cited by The SaaS CFO show buyers cutting human seats by 70%–80% post-AI adoption, leading Intercom to price Fin at $0.99/resolution and Salesforce to roll out $2/conversation and Flex Credits for Agentforce. ([source](https://www.thesaascfo.com/saas-per-seat-pricing/))

### `SALES-276` — ai_tm_hourly_cannibalization (`DIAMOND-S3` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER deploy AI coding or creative acceleration tools while retaining pure Time-and-Materials hourly billing as your primary pricing model.
- **WHEN:** When a dev shop or agency integrates AI coding or asset-generation workflows into engagements billed strictly per labor hour.
- **WHY:** Hourly T&M contracts monetize vendor time inputs rather than business outcomes; compressing delivery time with AI directly cannibalizes billable hours and top-line revenue while fixed engineer salaries and tool costs stay flat or rise.
- **PROOF:** Dev shop postmortems document 30% AI velocity gains directly cutting T&M invoice volume by 30% under fixed payroll; S4 Capital simultaneously cut headcount from ~7,000 to ~6,200 as clients shifted tech budgets and AI compressed staffing demand. ([source](https://runwaybench.com/briefs/dev-shop-utilization-margin-2026))

### `SALES-324` — pricing_packaging (`DIAMOND-S3` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** NEVER underprice a productized service subscription or omit a pause-subscription valve for clients with lumpy monthly workloads
- **WHEN:** Structuring pricing and billing terms for a flat-rate monthly agency or productized service
- **WHY:** Low monthly pricing attracts demanding clients who exhaust solo capacity with endless revisions, and rigid "use-it-or-lose-it" billing forces clients with slow months to cancel permanently rather than pausing and resuming when work returns.
- **PROOF:** Starter Story founder Brett Williams raised DesignJoy to $4,995/mo specifically as an operational filter to repel high-maintenance, revision-heavy clients, while adding a "Pause Anytime" day-banking option (plus a 75% week-1 refund, no refunds after) to curb churn and scale past $1.5M-$1.8M ARR with ~$95/mo software costs. ([source](https://www.youtube.com/watch?v=vedkm3ZmHIE))

### `SALES-108` — two_tier_franchise_pricing (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT rely on winning an express franchise-contract claim to run two-tiered wholesale pricing across competing franchisees.
- **WHEN:** When a franchisor supplies branded fuel or commodities at higher prices to one franchisee than to competing retail stations in the same local market.
- **WHY:** Granting summary judgment to the franchisor on express breach of the franchise agreement does not prevent a multi-day jury trial from returning combined verdicts under Robinson-Patman § 13(a) (with treble damages under 15 U.S.C. § 15(a)) and UCC open-price-term provisions, as in a $2,486,138 jury award ($2,353,283 trebled RPA plus $132,855 UCC).
- **PROOF:** Schwartz v. Sun Co. (R & M), 276 F.3d 900 (6th Cir. 2002) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-112` — cross_channel_competitive_injury (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER assume discounting to a food-service management firm defeats competitive injury against a traditional distributor.
- **WHEN:** When a supplier meets the first three prima facie Robinson-Patman § 2(a) elements by offering lower prices on commodities to a management company than to a broad-line distributor.
- **WHY:** Even if a district court grants summary judgment to defendants for lack of competitive injury across differing distribution models, an appellate court can reverse and remand upon finding sufficient evidence of competitive injury between the favored management firm and disfavored distributor.
- **PROOF:** Feesers, Inc. v. Michael Foods, Inc. and Sodexho, Inc., 632 F.Supp.2d 414 (M.D. Pa. 2009) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-114` — low_resale_price_maintenance (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER coordinate low retail prices through branded-dealer price allowances and resale price maintenance to undercut independent marketers.
- **WHEN:** When an integrated wholesale producer-refiner supplies branded dealers and distributors competing against independent retail marketers.
- **WHY:** Using dealer price allowances to control retail prices, fixing retail prices at artificially low levels via resale price maintenance, and selling below cost as a loss leader triggers federal and state antitrust claims alleging concerted elimination of independent competitors.
- **PROOF:** USA Petroleum Co. v. Atlantic Richfield Co., 577 F. Supp. 1296 (C.D. Cal. 1983) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-115` — transfer_price_input_squeeze (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT manipulate upstream transfer prices or bid up spot-market inputs to subsidize artificially low downstream retail pricing.
- **WHEN:** When a vertically integrated producer and refiner competes downstream against independent refiners and marketers dependent on spot-market supply.
- **WHY:** Manipulating internal crude oil transfer prices and underpaying upstream taxes to sustain low downstream prices while purchasing spot crude at high prices to deprive independent refiners of supply invites multi-count federal antitrust and state trade-statute litigation.
- **PROOF:** USA Petroleum Co. v. Atlantic Richfield Co., 577 F. Supp. 1296 (C.D. Cal. 1983) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-272` — small_ticket_interchange_drag (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT apply uniform fixed cents-per-transaction card pricing across both micro-ticket counter verticals and full-service merchants without modeling effective percentage take rates.
- **WHEN:** When a vertical SaaS vendor sells embedded payments to high-frequency, low-AOV businesses such as cafes, bakeries, or quick-service counters.
- **WHY:** Fixed per-authorization network and Regulation II fees ($0.21 + $0.01 fraud + 0.05%) represent an outsized floor on sub-$10 tickets, inflating merchant effective rates past 5% or compressing platform net spread near zero unless ticket minimums or tiered pricing apply.
- **PROOF:** Square Free's 2.6% + $0.15 pricing takes $0.28 (5.6% effective rate) on a $5 coffee—where capped big-bank Reg II debit interchange alone consumes $0.22 (79% of the fee)—compared to 2.75% effective cost on a $100 dinner. ([source](https://elriztechnology.com/blog/how-pos-companies-make-money/))

### `SALES-273` — payment_subsidized_software_pricing (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** DO NOT monetize paid software tiers solely by discounting flat card-processing basis points without enforcing minimum monthly payment volume commitments.
- **WHEN:** When a vertical SaaS platform bundles a zero-subscription entry tier alongside paid software tiers whose main financial offset is a lower card rate.
- **WHY:** Trading 10-20 bps of payment spread for fixed monthly SaaS fees creates severe adverse self-selection: low-GPV merchants stay indefinitely on the free plan (paying zero SaaS and tiny card profit), while high-GPV merchants hit break-even and either arbitrage the discount or demand custom interchange-plus pricing.
- **PROOF:** Elriz Technology's audit of Square's Oct 2025 pricing shows Square Plus ($49/mo at 2.5%+$0.15 vs. Free 2.6%+$0.15) only breaks even on card fees above $49,000/month GPV, while Square Premium ($149/mo at 2.4%+$0.15) requires $74,500/month GPV. ([source](https://elriztechnology.com/blog/how-pos-companies-make-money/))

### `SALES-274` — enterprise_byop_take_rate_erosion (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT extrapolate SMB bundled payment take rates onto enterprise multi-location chains without contractual payment exclusivity or unbundled-gateway surcharges.
- **WHEN:** When a vertical SaaS + PayFac platform moves upmarket from independent SMBs to regional or national multi-unit enterprise accounts.
- **WHY:** Large multi-location operators negotiate direct bank acquiring rates and refuse bundled PayFac markups, forcing the SaaS vendor to grant bring-your-own-processor (BYOP) exemptions that slash per-location monetization down to software-only fees while enterprise support costs rise.
- **PROOF:** Toast's 2025 10-K carves out third-party payment processing exclusively for 'select enterprise customers' (whereas SMBs pay $5.38 in financial services per $1 of software), and Shopify's external-gateway surcharge drops 10x from 2.0% on entry plans to 0.2% on enterprise tiers. ([source](https://elriztechnology.com/blog/how-pos-companies-make-money/))

### `SALES-281` — platform_consolidation_pricing (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** NEVER subsidize competitor contract buyouts with free transition months or deferred billings without modeling an 18-month billings air pocket.
- **WHEN:** When executing a multi-product platformization land-grab to displace incumbent single-feature point tools.
- **WHY:** Point-tool vendors already lock enterprises into staggered multi-year contracts; bridging those remaining terms with free service periods and deferred billings depresses reported billings immediately while delaying cash collection and ARR inflection by 12–18 months, triggering violent repricing if investors read it as demand collapse.
- **PROOF:** On Feb 20, 2024, Palo Alto Networks cut FY24 billings guidance by ~$600M (from $10.7B–$10.8B down to $10.1B–$10.2B) to fund free/deferred platformization transition periods over 12–18 months, causing PANW stock to plunge 26%–28% in one day. ([source](https://www.constellationr.com/insights/news/palo-alto-networks-launches-platform-deals-it-aims-cybersecurity-share))

### `SALES-285` — high_ticket_checkout_economics (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** NEVER route $900+ coaching checkouts or multi-pay plans through default platform processors without modeling high-ticket fee jumps and Ethoca/RDR pre-dispute refunds.
- **WHEN:** Configuring 3-pay/6-pay coaching checkout plans or selling $900+ offers on creator platforms like Skool
- **WHY:** Skool Pro's fee jumps from 2.9% to 3.9% + $0.30 at $900+ while split-pay stacks fixed $0.30/installment, ~0.5% billing, and 1.5% international fees; omitting automated Ethoca/Verifi RDR interception turns preventable buyer's-remorse complaints into permanent VAMP strikes.
- **PROOF:** Skool Pro jumps transaction fees from 2.9%+$0.30 to 3.9%+$0.30 at $900+ (Skool Hobby takes 10%+$0.30), Stripe adds ~0.5% billing and 1.5% international fees, and Verifi RDR/Ethoca Alerts auto-refund before TC15 dispute posting. ([source](https://www.pocketsflow.com/blog/skool-fees-explained))

### `SALES-295` — pricing_and_deal_desk (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** DO NOT govern discounting solely through CRM headline quote-discount fields or VP percentage approval thresholds
- **WHEN:** Realized margins and list-price increases erode even though nominal CRM quote discounts sit below approval-matrix limits
- **WHY:** Reps bypass headline discount caps via off-invoice giveaways—free implementation hours, extended net terms, renewal price caps, and complimentary modules—collapsing true pocket price while escaping CRM tracking, and every 1% price leak destroys over 3x the profit of 1% volume growth
- **PROOF:** Marn & Rosiello (1992, HBR, 2,463 companies) showed a 1% price cut destroys 11.1% of operating profit vs +3.3% per 1% volume and documented 16.3pp off-invoice leaks halving pocket price; AlixPartners (2024) notes software discounts swallow 20%-30% of gross revenue, and Simon-Kucher (2025, 2,200+ leaders) found <50% price-increase realization ([source](https://resources.rework.com/insights/sales-leadership/discounting-sales-or-pricing-problem))

### `SALES-307` — pricing_psychology (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER default to rock-bottom subscription pricing on a consumer AI utility app assuming lower prices automatically lift trial or paid conversion.
- **WHEN:** When setting initial subscription tiers for consumer AI mobile apps marketed through short-form organic video funnels.
- **WHY:** Bargain-basement pricing anchors prospective buyers to perceive the app as a disposable gimmick rather than a serious high-value utility, depressing both conversion rate and unit LTV.
- **PROOF:** Nicole Cheung (Glam Up, $150K+/mo MRR) tested raising subscription prices by 20% via Superwall and observed that conversion rates actually went up rather than down, realizing low initial pricing signaled cheap novelty. ([source](https://www.youtube.com/watch?v=32vqaJa90kw))

### `SALES-309` — paywall_and_churn_design (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER offer a free plan on a finite-use job-search tool where users leave as soon as they get hired
- **WHEN:** Monetizing a job board or short-duration outcome utility with natural high churn
- **WHY:** A free tier lets users finish their immediate job hunt without ever upgrading, while structural success guarantees ~30%+ monthly churn—meaning you must capture revenue upfront via weekly/monthly hard paywalls.
- **PROOF:** Roman Lakhnyuk (Career Hound) enforces a hard paywall with zero free plan ($7/week, $20/month, or $50/year) and scales to ~$25K-$28K/month despite ~31% monthly churn, recognizing users naturally cancel once they land a job. ([source](https://www.youtube.com/watch?v=xEoLsAQFnOY))

### `SALES-312` — pricing_and_packaging (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT price a lifetime tier at only 1.67x your annual subscription price alongside an annual plan
- **WHEN:** Structuring pricing tiers for a developer tool, UI kit, or micro-SaaS launching with both annual and lifetime options
- **WHY:** Buyers perform immediate payback math and overwhelmingly select the lifetime tier (80%–90% of buyers), front-loading one-time gross cash while starving recurring ARR and trapping the business on a permanent new-customer acquisition treadmill once launch waitlists exhaust.
- **PROOF:** Elia Kuratli priced UI Arc at $150/year vs. $250 lifetime; despite $95K gross revenue in 45 days, 80%–90% of buyers picked the $250 lifetime deal, leaving ARR at only ~$14,000 across ~73 annual subscribers. ([source](https://www.youtube.com/watch?v=b1PpbnrdTIA))

### `SALES-315` — b2b_sms_unit_economics (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER underprice an SMS-heavy B2B utility app on cheap consumer-tier plans or mimic incumbent per-cover commission fees
- **WHEN:** Pricing a solo-built SaaS that dispatches thousands of automated transactional text messages per month for physical venues
- **WHY:** Transactional SMS gateway costs scale linearly with customer volume (~$2,500/mo at scale), crushing low-ARPU plans, whereas copying OpenTable/Yelp per-cover commissions alienates cost-sensitive independent restaurants.
- **PROOF:** Joe Rozek (Waitly) pays ~$2,500/mo in SMS messaging costs plus ~$700/mo in Firebase hosting and ~$500/mo in Apple Search Ads, so after spending its first year free and getting 10 downloads in launch week, charging a flat ~$100/mo with zero per-cover fees scaled Waitly past $40K MRR. ([source](https://www.youtube.com/watch?v=a1EXyJlSx9g))

### `SALES-318` — lifetime_deals_and_ai_margins (`SCAR-S2` · `CODE-PROVABLE:python_math_sim` · `STPA:OVERDONE`)
- **DON'T:** NEVER sell uncapped or unlimited AI generation credits inside a one-time Lifetime Deal (LTD) on an LLM-backed SaaS.
- **WHEN:** Running a Lifetime Deal campaign on RocketHub or AppSumo for an AI wrapper or LLM-powered SaaS tool
- **WHY:** Every AI post or workflow incurs recurring per-token API costs; uncapped one-time LTD buyers invert unit economics negative over time while generating disproportionate support tickets and refund friction.
- **PROOF:** Deven Bhooshan generated $65,000 in 3 days launching Supergrow on RocketHub (which took ~40% for ads and emails), then had to strictly cap LTD AI usage credits, absorb heavy LTD support and refund overhead, and transition to $39/month+ subscriptions to hit $19,000+/month MRR ($230K+ ARR). ([source](https://www.youtube.com/watch?v=BNr1JOQdSN0))

### `SALES-323` — pricing_psychology_for_frugal_buyers (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT force recurring monthly subscriptions onto hyper-frugal deal-hunting consumers when your unit marginal compute cost is near zero
- **WHEN:** Monetizing browser extensions, deal aggregators, or low-compute consumer utilities sold to price-sensitive savings optimizers
- **WHY:** Users whose entire mindset is avoiding recurring fees and maximizing net savings resist another monthly bill, stalling conversion despite clear ROI; one-time lifetime access matches their mental accounting when server costs are minimal.
- **PROOF:** Avneesh Kohli (Savewise) met strong user pushback when pricing Savewise Pro as a recurring subscription to cash-back and travel-hacking shoppers; pivoting to a lifetime Pro membership alongside affiliate portal revenue removed buyer resistance and generated ~97% of Pro revenue on the way to $25K/mo. ([source](https://www.youtube.com/watch?v=3X4VneEHvig))

### `SALES-327` — saas_monetization (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER sell static setup guides on a recurring subscription without an ongoing automated server or DNS control plane
- **WHEN:** Monetizing technical configuration, security, or digital-wellness workflows via monthly memberships
- **WHY:** Subscribers immediately cancel their recurring billing the moment they finish applying the static checklist to their devices, creating terminal post-onboarding churn.
- **PROOF:** Ben Bozzay (Tech Lockdown, Starter Story) saw immediate post-setup membership drop-off selling static content-blocking guides and had to pivot to automated cloud DNS filtering (~$15/mo) to scale past $15K-$20K+ MRR across 1,000+ customers. ([source](https://www.youtube.com/watch?v=ZGwQoRw7mh8))

### `SALES-328` — freemium_viral_loops (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OVERDONE`)
- **DON'T:** NEVER meter free embeddable SaaS widgets by submission or response volume when public embeds drive viral acquisition
- **WHEN:** Pricing embeddable web tools (forms, calculators, widgets) competing against usage-metered incumbents like Typeform
- **WHY:** Response-based billing punishes customers when a form goes viral with unpredictable overage bills and throttles free public embeds that otherwise compound organic signups and SEO backlinks.
- **PROOF:** Julien Nahum (NoteForms, Starter Story, $37K/mo) avoided Typeform-style response caps, offering unlimited free forms/submissions stamped with a "Powered by NoteForms" backlink badge while monetizing flat-rate Pro ($15/mo) and Team ($39/mo) tiers via >5MB uploads and team collaboration. ([source](https://www.youtube.com/watch?v=WuzxmeUP6ro))

### `SALES-331` — subscription_pricing (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** DO NOT price monthly and annual subscription tiers using blended LTV averages without segmenting cohort profitability.
- **WHEN:** When scaling a self-serve SaaS or educational web app that offers both monthly and annual billing plans.
- **WHY:** Blended LTV hides near-zero or negative unit economics on short-lived monthly subscribers whose acquisition and support costs eat the first-month fee, starving paid acquisition payback while annual subscribers subsidize the business.
- **PROOF:** Jake Shimota (Excel Exercises) exported payment data into a spreadsheet, discovered monthly subscribers were barely breaking even compared to annual plans, and doubled his monthly price while keeping the annual plan flat—accelerating growth to $30K-$35K/month. ([source](https://www.youtube.com/watch?v=pwvnH9S4j60))

### `SALES-332` — saas_vs_lifetime_pricing (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER sell an active desktop plugin on a $47 one-time lifetime license when commercial users rely on continuous host-app updates and support.
- **WHEN:** When monetizing a workflow automation plugin (like an Adobe Photoshop extension) used daily by print-on-demand and Etsy sellers.
- **WHY:** One-time $47 fees permanently cap customer lifetime value while saddling a solo developer with perpetual support tickets and Creative Cloud compatibility breakages, choking recurring revenue until converted to monthly/yearly subscriptions.
- **PROOF:** Vikash Prajapati (BulkMockup) initially sold his Photoshop mockup automation script for a $47 one-time lifetime fee for roughly two years before migrating to recurring monthly/annual subscriptions to scale to $12K–$13K MRR. ([source](https://www.youtube.com/watch?v=W48emwbUlUE))

### `SALES-335` — mobile_app_monetization (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER rely on in-app display ads or soft skippable paywalls to monetize short-session mobile utility or habit-tracking apps.
- **WHEN:** When monetizing iOS health, habit, or utility apps where users spend under a minute per session logging actions.
- **WHY:** Brief utility sessions generate negligible ad impressions per active user, and optional paywalls let users extract value for free—crushing ARPU and making scalable acquisition impossible.
- **PROOF:** Steven Cravotta (Puff Count, $40K+/mo MRR before acquisition) rejected in-app ads for short-session utility apps and enforced a non-skippable hard paywall requiring a free trial right after onboarding, lifting trial conversion to 20%-25%. ([source](https://www.youtube.com/watch?v=loXc0Tyi4R4))

### `SALES-336` — monetization_pricing (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** NEVER launch a consumer utility iOS app completely free without an upfront paywall and lifetime purchase option expecting organic user volume to monetize later.
- **WHEN:** When shipping a niche iOS utility app (such as an encrypted vault or file manager) as a solo founder with limited support capacity.
- **WHY:** Free-tier users flood solo founders with support tickets and feature requests while generating zero revenue; adding a paywall filters out low-intent noise, and omitting a one-time lifetime tier ($39.99) forfeits 60% of buyers and over 80% of total revenue.
- **PROOF:** Rasty Turek initially planned to release Vaultaire completely free, added a paywall last-minute just to stop free-user support requests, and scaled from $66 in month 1 to $41,000+/month—with roughly 60% of buyers picking the $39.99 lifetime tier for 80%+ of revenue. ([source](https://www.youtube.com/watch?v=NuYO7DWzlaM))

### `SALES-339` — lifetime_deals_unit_economics (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER launch a B2C or AI-inference micro-SaaS on AppSumo or Lifetime Deal (LTD) marketplaces to chase upfront cash.
- **WHEN:** When choosing launch pricing and distribution channels for a bootstrapped AI SaaS with ongoing LLM API costs and solo support bandwidth.
- **WHY:** LTD buyers generate disproportionate support overhead while contributing zero recurring revenue to cover ongoing LLM inference and maintenance, eroding solo-founder motivation and creating a permanent liability overhang that depresses exit valuation.
- **PROOF:** Ramsri Goutham Golla (Questgen.ai / Supermeme.ai, CoqAxV6b6j4) explicitly warns against Lifetime Deals on B2C micro-SaaS because LTD buyers generate high support overhead, zero recurring incentive for maintenance, and a heavy liability when selling, keeping Questgen at 70-80% margins via low-cost recurring plans. ([source](https://blog.startupstash.com/top-3-essential-tips-for-a-successful-b2c-saas-launch-b9b71608b1ec))

### `SALES-010` — agency_unit_economics_pricing (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** Do not accept performance-marketing clients on percentage-of-ad-spend pricing without a hard "greater-of" minimum retainer floor and a minimum monthly ad-spend threshold.
- **WHEN:** When onboarding new agency clients whose monthly ad spend falls below the agency's minimum economic threshold (e.g., <$20,000/month).
- **WHY:** Account onboarding and campaign setup carry heavy fixed labor costs; without a "greater-of" flat fee floor covering setup costs, small ad-spend accounts generate negative or negligible margin on percentage fees alone.
- **PROOF:** Alex Hormozi ('What Agencies Get Wrong About Pricing'): Hormozi requires a hard $6,000 minimum retainer "no matter what" paired with a $20,000/month minimum ad-spend prerequisite before percentage tiers kick in, explicitly citing high upfront client setup costs. ([source](https://www.youtube.com/watch?v=KyKUym0Ezhw))

### `SALES-056` — price experimentation & tiering (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** Do NOT guess a single static price from theoretical demand curves without running an empirical price-point test table (Price, Conversion Rate, Sales Volume, Revenue), and do NOT leave margin-positive lower-price segments uncaptured once optimal pricing is found.
- **WHEN:** Optimizing monetization once a startup has enough traffic or sales attempts to test discrete price points.
- **WHY:** Without testing concrete price points against conversion, volume, and revenue, teams miss the true revenue-maximizing price; keeping only one price point then forfeits margin-positive lower-willingness-to-pay demand that tiered or discount structures could monetize.
- **PROOF:** Kevin Hale, 'Startup Pricing 101 (Part 3)'—shows the 4-column price-optimization table used with YC companies and notes that profitable lower-price zones are lost opportunities unless captured via tiered or discount pricing. ([source](https://www.youtube.com/watch?v=jwXlo9gy_k4))

### `SALES-057` — Pricing Anchoring & ROI Framing (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER anchor a B2B service's pricing-page comparison against retail consumer unit prices when your target commercial buyers actually use discounted bulk/wholesale rates.
- **WHEN:** Constructing pricing pages and ROI calculators for B2B marketing, logistics, or volume-workflow tools competing against established commercial bulk channels.
- **WHY:** Commercial buyers benchmark against actual wholesale alternatives rather than retail consumer rates; anchoring on inflated retail figures exposes the unfavorable unit-cost spread, triggers "misleading advertising" pushback, and destroys buyer trust.
- **PROOF:** Show HN: PostalAgent thread (`rafram`), calling out misleading pricing that anchored against a 56-cent retail USPS postcard stamp when mass-mailing businesses pay 22 cents via USPS Every Door Direct Mail (EDDM), leaving an unfavorable 53-cent spread. ([source](https://news.ycombinator.com/item?id=41767690))

### `SALES-058` — Pricing Models & Incentive Alignment (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER monetize a B2B cost-reduction or SaaS-procurement service solely via a flat recurring monthly SaaS subscription without offering a low/zero-upfront savings-contingent fee option.
- **WHEN:** Selling B2B spend-management, procurement-as-a-service, or SaaS cost-optimization offerings to buyers experiencing SaaS bloat.
- **WHY:** Demanding a fixed recurring SaaS fee to reduce recurring SaaS spend creates an immediate framing contradiction and misaligned incentives; buyers doubt net ROI when the vendor guarantees its own recurring revenue regardless of negotiated savings.
- **PROOF:** Launch HN: Vendr (YC S19) thread (`ghego1`), highlighting the irony of requiring a monthly SaaS subscription to cure SaaS purchasing pain and recommending a small/zero upfront fee paired with a cut of realized client savings. ([source](https://news.ycombinator.com/item?id=20707194))

### `SALES-059` — pricing_psychology (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** Do not anchor B2B service pricing or paid ad-spend limits to your own personal income intuition or internal cost of performing the work ("selling out of your own wallet").
- **WHEN:** When founders from modest backgrounds set B2B service prices or manage client ad budgets above personal psychological thresholds (e.g., >$1,000/day).
- **WHY:** Personal willingness to pay is distorted by both your background and the fact that you already possess the technical skill; businesses lacking that skill value the outcome (leads and cash flow) far higher than your internal sense of "a lot of money," capping agency revenue and cash flow.
- **PROOF:** Alex Hormozi ('What Agencies Get Wrong About Pricing'): Hormozi diagnoses the $2M/yr agency founder's reluctance to raise retainers or scale ad spend past $1,000/day as "selling out of your own wallet" from a modest suburban background—analogous to a mechanic refusing to pay anyone to change their own oil while non-mechanics with broken cars gladly pay far more. ([source](https://www.youtube.com/watch?v=KyKUym0Ezhw))

### `SALES-068` — SaaS Packaging & Competitive Positioning (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** NEVER position and price a vertical B2B sales-enablement SaaS purely on workflow/checklist tracking without bundling proprietary domain playbooks and expert guidance.
- **WHEN:** Selling specialized sales-onboarding or deal-collaboration software to B2B companies that already possess in-house sales expertise and horizontal work-management tools (e.g., Asana).
- **WHY:** Buyers compare per-seat TCO and integration breadth against existing horizontal suites; generic task/collaboration workflows are trivially replicated inside tools the buyer already pays for, eliminating willingness to pay for another siloed seat license.
- **PROOF:** Launch HN: Accord (YC W20) feedback (`ablekh`), noting that pure workflow/task-tracking functionality is easily re-implemented in Asana at lower long-term per-seat cost and fewer integration limits unless anchored by bundled B2B sales playbooks and on-demand expert help. ([source](https://news.ycombinator.com/item?id=29265591))

### `SALES-069` — saas_pricing_commitments (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OVERDONE`)
- **DON'T:** NEVER promise 'free forever' in SaaS pricing tiers or marketing copy.
- **WHEN:** Designing pricing pages and tier guarantees for an early-stage SaaS product before long-run marginal support and infrastructure costs are known.
- **WHY:** Founders cannot predict multi-year cost structures or business viability; an unconditional 'free forever' pledge either locks you into negative-margin support obligations or forces a trust-destroying pricing reversal when the tier becomes unsustainable.
- **PROOF:** HN 'SaaS Pricing: Our Big Free Plan Mistake' thread, where m_fayer warned against 'free forever' hubris and simonswords82 noted 37signals publicly regretted ever introducing a free plan for their apps. ([source](https://news.ycombinator.com/item?id=9798726))

### `SALES-079` — variable_scope_pricing (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER offer open-ended 'Price Protection' guarantees that absorb direct liability for unquoted add-ons on variable-scope, multi-provider services.
- **WHEN:** Guaranteeing fixed upfront prices for complex services (such as outpatient procedures or surgeries) whose diagnostic and treatment steps unfold probabilistically during execution.
- **WHY:** Providers often cannot determine all required interventions or billing codes until a procedure is underway; when an intermediary guarantees a capped price and assumes direct out-of-pocket liability for unlisted codes, normal clinical variance converts directly into uncapped financial losses at scale.
- **PROOF:** Launch HN: Certainly Health (YC S23) thread: physician haldujai noted surgical/procedural uncertainty creates direct liability for unlisted services under Price Protection, while arnonejoe's YC S2014 interviewee openhospital.com folded after 18 months because surgical care spans 12+ CPT codes and multiple providers. ([source](https://news.ycombinator.com/item?id=36970135))

### `SALES-095` — competitive_discount_pricing (`SCAR-S2` · `CODE-PROVABLE:python_math_sim` · `STPA:OMITTED`)
- **DON'T:** DO NOT escalate personalized price cuts or discount coupons in a competitive price war without inferring latent rival strategies and buyer willingness-to-pay.
- **WHEN:** When competing as an online market maker or seller deploying personalized discounts and coupons under incomplete visibility into rivals and buyers.
- **WHY:** Because an internet price war is a stochastic game with imperfect and incomplete information, heavy coupon spending without inferring latent competitor policies and customer willingness-to-pay burns margin without improving market share.
- **PROOF:** Latent Dirichlet Allocation for Internet Price War (stochastic game formalization and real-business dataset validation demonstrating blind coupon spend fails to expand market share). ([source](http://arxiv.org/abs/1808.07621v1))

### `SALES-130` — upsell_and_tier_economics (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** DO NOT accept a nominal tier upgrade or expanded responsibility package whose net cash economics decrease due to lost variable pay.
- **WHEN:** When a counterparty pitches a higher title or broader scope ("opens new doors") while removing overtime or variable compensation.
- **WHY:** Separating title prestige from total take-home economics masks an effective price cut while codifying expanded duties you may have absorbed informally; additionally, accepting verbal approval from a mid-level manager without HR or upper-management sign-off leaves agreed economics unenforceable.
- **PROOF:** Workplace.SE "I'm being promoted and my salary is going to decrease" (+149 answer / +108 question): eliminating ~10% overtime for a smaller base raise reduced total monthly pay for expanded management duties; answer dismisses "opens new doors" as "hogwash" and stresses getting executive/HR written sign-off. ([source](https://workplace.stackexchange.com/questions/75288/im-being-promoted-and-my-salary-is-going-to-decrease))

### `SALES-185` — saas_usage_tier_abstraction (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT expose raw metered infrastructure calculators to 90% of new SaaS signups when named default tiers can wrap the exact same backend billing.
- **WHEN:** Selling developer or cloud infrastructure platforms (such as dynos, workers, and databases) to both mainstream teams and power users.
- **WHY:** Forcing every prospect through a "Spreadsheet Samurai" calculator slows down 90% of buyers with decision fatigue, whereas presenting four sensible-default plan tiers lets mainstream customers convert immediately while keeping granular calculators for sales and power users.
- **PROOF:** Patrick McKenzie (patio11) critiquing Heroku's raw dyno/worker/database pricing calculator in "Doubling SaaS Revenue By Changing The Pricing Model". ([source](https://www.kalzumeus.com/2012/08/13/doubling-saas-revenue/))

### `SALES-186` — saas_enterprise_buyer_alignment (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT tie B2B SaaS pricing exclusively to technical counts (like number of servers) instead of named buyer-segment tiers (e.g., Enterprise).
- **WHEN:** Selling technical SaaS into companies where non-technical executives or finance stakeholders control budget sign-off.
- **WHY:** A single-server company can generate eight figures of revenue while paying pennies under server-count billing, and non-technical stakeholders cannot map server counts to the right package—whereas an "Enterprise" tier label makes them self-select effortlessly.
- **PROOF:** Patrick McKenzie (patio11) on Server Density's plan naming and single-server eight-figure companies in "Doubling SaaS Revenue By Changing The Pricing Model". ([source](https://www.kalzumeus.com/2012/08/13/doubling-saas-revenue/))

### `SALES-188` — saas_feature_tier_gating (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER include mandatory corporate service requirements like phone support in low-priced starter SaaS plans.
- **WHEN:** Structuring feature differentiation across self-serve ($99/month) and upper-tier ($499-$500/month) B2B SaaS packages.
- **WHY:** Phone support is a non-negotiable requirement at many established companies; bundling it into cheap tiers gives up an effortless segmentation lever that naturally pushes serious business buyers into $500/month plans.
- **PROOF:** Patrick McKenzie (patio11) reviewing Server Density's $99/$299/$499+ pricing grid where phone support moved serious corporate buyers into the $500/month bucket. ([source](https://www.kalzumeus.com/2012/08/13/doubling-saas-revenue/))

### `SALES-190` — saas_pricing_ab_testing (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:BAD-TIMING`)
- **DON'T:** NEVER declare a winner in a SaaS pricing A/B test based on free-trial signups or credit-card add rates before measuring cohort revenue.
- **WHEN:** Running a split pricing experiment (e.g., via VWO) where a higher price floor reduces top-of-funnel trial volume.
- **WHY:** Variable pricing beat fixed plans by 25% more trials (150 vs 113, >99% confidence) and slightly more cards (23 vs 18), yet generated half the monthly revenue added ($420 vs $876, or $0.19 vs $0.41/visitor)—making trial-based calls fatal to revenue.
- **PROOF:** Patrick McKenzie (patio11) presenting Server Density's live VWO pricing split test in "Doubling SaaS Revenue By Changing The Pricing Model". ([source](https://www.kalzumeus.com/2012/08/13/doubling-saas-revenue/))

### `SALES-192` — saas_packaging_iteration (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OVERDONE`)
- **DON'T:** DO NOT limit SaaS pricing experiments to +/- $10 tweaks on the same plan structure instead of testing radical packaging restructures.
- **WHEN:** Iterating on an initial SaaS pricing grid where founders hesitate to change billing units, tier boundaries, or feature bundles.
- **WHY:** Small +/- $10 adjustments preserve broken segmentation and yield marginal gains, whereas radical packaging changes (using differentiated features or consolidated offerings to move specific buyers into higher tiers) create step-function revenue lifts.
- **PROOF:** Patrick McKenzie (patio11) contrasting +/- $10 price nudges against Server Density's +100% revenue packaging overhaul and Appointment Reminder's shift to a $199 plan. ([source](https://www.kalzumeus.com/2012/08/13/doubling-saas-revenue/))

### `SALES-194` — saas_cohort_ltv_evaluation (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:BAD-TIMING`)
- **DON'T:** NEVER evaluate a SaaS pricing cohort lift using only single-month revenue without accounting for recurring retention and account expansion.
- **WHEN:** Deciding whether to roll out a winning pricing experiment to all new accounts before multi-year cohort data finishes maturing.
- **WHY:** Evaluating only first-month cash understates the compounding ~10x annual value of recurring revenue (+$450 MRR exceeding $4,000 over 12 months even with conservative churn) and ignores infrastructure expansion trends, delaying high-ROI rollouts.
- **PROOF:** Patrick McKenzie (patio11) converting Server Density's +$450 monthly cohort revenue increase into >$4,000 predicted annual revenue while reasoning from incomplete data. ([source](https://www.kalzumeus.com/2012/08/13/doubling-saas-revenue/))

### `SALES-209` — saas_value_metric_selection (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT choose a SaaS billing unit (per-seat, per-company, or usage) unless buyers directly equate that unit with product value.
- **WHEN:** When defining or restructuring the pricing unit (value metric) for a B2B SaaS subscription product.
- **WHY:** If the billing unit does not align with how target buyers perceive value, prospects fail to understand what they are paying for, reject the purchase, and stall revenue growth.
- **PROOF:** Matt Wolach recounting Patrick Campbell's ProfitWell guidance in "SaaS Pricing Mistakes" on why misaligned per-person vs. per-company value metrics stall buyer conversion. ([source](https://www.youtube.com/watch?v=NR0A2Fg9S9Y))

### `SALES-210` — saas_pricing_currency_localization (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** DO NOT display a single home-country currency symbol to international pricing-page visitors instead of auto-detecting and rendering their local symbol.
- **WHEN:** When selling SaaS across borders to web visitors in distinct currency regions such as the US, UK, or EU.
- **WHY:** Showing a foreign currency symbol makes prospects immediately assume the product is not built for their country, forfeiting an empirical 8% sales lift achievable simply by matching the local symbol.
- **PROOF:** Matt Wolach sharing ProfitWell international pricing findings in "SaaS Pricing Mistakes" (part 2), noting an 8% sales lift purely from matching the visitor's local currency symbol. ([source](https://www.youtube.com/watch?v=NR0A2Fg9S9Y))

### `SALES-211` — saas_regional_willingness_to_pay (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER charge uniform US-level prices globally across regions with sharply different price sensitivity and willingness to pay.
- **WHEN:** When expanding SaaS sales into international markets with distinct price elasticity, such as Southeast Asia versus the US or the Nordics.
- **WHY:** Flat global pricing either prices you out of sensitive markets—where Southeast Asia buyers show ~37% lower willingness to pay than US buyers—or leaves substantial revenue uncaptured in low-sensitivity Nordic/Scandinavian markets.
- **PROOF:** Matt Wolach citing ProfitWell regional elasticity benchmarks in "SaaS Pricing Mistakes" (part 2): Southeast Asia buyers pay ~37% less than US buyers while Nordic/Scandinavian buyers pay substantially more. ([source](https://www.youtube.com/watch?v=NR0A2Fg9S9Y))

### `SALES-212` — saas_annual_price_increases (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OVERDONE`)
- **DON'T:** DO NOT leave SaaS prices frozen across multiple years; increase prices at least once every year as product value grows.
- **WHEN:** When managing pricing for an evolving SaaS product that continuously ships new capabilities and customer value.
- **WHY:** Stagnant multi-year pricing starves the company of the revenue needed to fund deeper product robustness, causing recurring revenue and company valuation to lag far behind top-performing SaaS peers.
- **PROOF:** Matt Wolach detailing Patrick Campbell's ProfitWell benchmark in "SaaS Pricing Mistakes" (part 3) that the top-performing minority of SaaS companies raise prices at least yearly. ([source](https://www.youtube.com/watch?v=NR0A2Fg9S9Y))

### `SALES-226` — enterprise_pricing_cac_amortization (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER price enterprise deals using engineer-intuitive marginal cost when a single sales cycle can burn 300+ uncompensated hours with zero payout if lost.
- **WHEN:** Setting enterprise SaaS or custom deployment pricing as technical founders transitioning from engineering or billable consulting.
- **WHY:** Unlike billable consulting, failed enterprise cycles yield zero revenue after 300+ hours of effort; underpricing to "reasonable" engineering rates makes customer acquisition unit economics unsustainable.
- **PROOF:** HN veteran parasubvert in "My Losing Battle with Enterprise Sales", explaining that enterprise prices must exceed engineering intuition because reps can invest 300+ hours and receive no pay. ([source](https://news.ycombinator.com/item?id=19007221))

### `SALES-232` — enterprise_value_based_pricing_roi (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER sell million-dollar enterprise contracts on bleeding-edge tech novelty or cost-plus pricing instead of value-based ROI multiples over $100k-bracket alternatives.
- **WHEN:** Justifying seven-figure enterprise software pricing against cheaper $100k-bracket competitors or open-source builds.
- **WHY:** Enterprise customers do not care about bleeding-edge frameworks unless they reduce bugs; they only pay enterprise prices when convinced your product yields a far larger multiple of $1M in revenue or savings than cheaper alternatives.
- **PROOF:** HN veteran notahacker in "Enterprise Sales for Hackers", explaining that enterprise buyers ignore shiny tech stacks and require value-based pricing anchored to quantifiable gains over $100k-bracket alternatives. ([source](https://news.ycombinator.com/item?id=11680392))

### `SALES-271` — dual_axis_scaling_penalty_churn (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OVERDONE`)
- **DON'T:** DO NOT compound usage meters on both stored data volume (records) and traffic throughput (queries) past low starter tiers.
- **WHEN:** API and search SaaS platforms onboarding startups via free/Build tiers into dual-metric enterprise consumption pricing.
- **WHY:** As catalogs and traffic grow together, dual meters compound geometrically rather than linearly; once vendor spend rises faster than the customer's gross margin per transaction, buyers aggressively rip and replace with open-source alternatives.
- **PROOF:** Algolia's dual-metric pricing (billing on both search requests and record counts plus gated tiers) generates forecasting friction and compounding scaling penalties, driving mid-market e-commerce teams to self-hosted Meilisearch when search costs outpace revenue. ([source](https://www.meilisearch.com/blog/algolia-pricing))

### `SALES-275` — low_frequency_workflow_fintech_mismatch (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT bolt embedded payments or credit onto low-frequency, pure-workflow vertical SaaS expecting Toast- or Shopify-level 70-80% fintech revenue share.
- **WHEN:** When a vertical SaaS vendor whose software sits upstream or downstream of actual checkout/invoicing tries to escape seat-growth saturation via embedded finance.
- **WHY:** When transactions do not naturally originate inside the software's core daily loop, customers leave payments on incumbent ERPs or bank portals while the SaaS vendor bears compliance, credit, and reconciliation overhead—diluting pure-software margins without capturing captive GPV.
- **PROOF:** Baringa's Sept 2026 SMB SaaS analysis contrasts payments-native Toast (~80-82% fintech revenue) and Shopify (73%+ merchant solutions) against low-transaction pure-workflow SaaS, noting credit, balance-sheet, and regulatory overhead erodes margin resilience without natural payment flows. ([source](https://www.baringa.com/en/insights/balancing-human-tech-ai/beyond-the-subscription/))

### `SALES-308` — saas_pricing (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER launch a specialized B2B workflow SaaS that replaces 20-30 hours of manual operator work per cycle with a perpetual free tier.
- **WHEN:** When pricing a vertical AI or data-aggregation SaaS tool sold to active sellers or commercial operators.
- **WHY:** A free tier floods manual early-stage backend workflows with non-serious tire-kickers and destroys cashflow needed to automate operations, whereas paid-only tiers filter immediately for commercial urgency.
- **PROOF:** Hassam Bhatti (Launch Fast, $25K MRR in 90 days) launched with zero free tier—pricing at $49/$89/$199 per month publicly and $50/month for Legacy X members—to replace 20-30 hours of manual Amazon FBA spreadsheet research per product launch. ([source](https://www.youtube.com/watch?v=FCGpgPZqmkY))

### `SALES-311` — mobile_monetization_models (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT monetize short-session mobile utility apps with banner or interstitial ad waterfalls
- **WHEN:** Choosing between in-app display ads and subscriptions for a mobile utility app
- **WHY:** Utility apps where users only spend a few seconds per session lack the daily active dwell time and impression volume required for ad waterfalls to work, starving revenue compared to subscriptions.
- **PROOF:** Steven Cravotta (creator of Wordle! and Puff Count) noted display/interstitial ad waterfalls only work for high-DAU games with long sessions like Wordle, whereas seconds-per-session utilities like Puff Count require Superwall/RevenueCat subscriptions to scale to $40K+ MRR. ([source](https://www.youtube.com/watch?v=hKqLceTPLWM))

### `SALES-313` — monetization_models (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER monetize a repeat-use vertical AI rendering tool with sporadic one-time payments instead of tiered recurring subscriptions
- **WHEN:** Setting up billing and trial architecture for a B2B/prosumer AI generation app used across ongoing client projects
- **WHY:** One-time payments prevent compounding MRR and force constant customer replacement, keeping monthly revenue flatlined even when repeat users extract ongoing value; switching to tiered recurring plans ($35/mo and $80/mo) with targeted free trials unlocks compounding growth.
- **PROOF:** Piotr Obidowski kept Visualizee trapped at $100–$150/month for 2 years while relying on sporadic one-time payments; transitioning to tiered monthly subscriptions ($35/mo and $80/mo) alongside the UX pivot drove growth to ~$10K/month. ([source](https://www.youtube.com/watch?v=TUN8Y8__QGU))

### `SALES-316` — desktop_software_pricing (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT price single-purpose desktop macOS utility apps as recurring monthly subscriptions when a permanent license fits the workflow.
- **WHEN:** Monetizing narrow, single-function macOS desktop productivity utilities for power users
- **WHY:** Desktop utility buyers strongly resist recurring fees for small OS enhancements, creating steep conversion friction and relentless monthly churn compared to one-time permanent licenses with optional paid update extensions.
- **PROOF:** Asaf Mazuz (Appit Studio) rejected recurring subscriptions across his 5 macOS micro-apps (DockFlow, ExtraDock, ExtraBar, CoolDock, Shiori) in favor of one-time pay-and-forget lifetime licenses, scaling to $8,000-$12,000+/month while eliminating subscription churn. ([source](https://www.youtube.com/watch?v=GLy02ZFyDKU))

### `SALES-322` — saas_pricing_packaging (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** DO NOT cap SaaS pricing tiers at $9 to $27 per month when power users manage dozens of accounts on your infrastructure.
- **WHEN:** When pricing a prosumer or SMB scheduling SaaS against bloated legacy incumbents
- **WHY:** Ultra-low flat tiers attract price-sensitive churners while leaving massive expansion revenue on the table from agencies and high-volume business operators with higher willingness to pay.
- **PROOF:** Jack Friks (Post Bridge) initially used low-friction $9, $18, and $27 tiers as a wedge against $75-$200+/month incumbents like Hootsuite and Buffer, underpricing power users managing dozens of social accounts until revenue plateaued before unlocking higher-value API and B2B segments. ([source](https://www.youtube.com/watch?v=k-aEdS28AH0))

### `SALES-342` — b2b_pricing_model (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT gate B2B agency SaaS behind per-seat fees or opaque "Contact Sales" walls below enterprise scale
- **WHEN:** When pricing multi-client B2B SaaS tools for marketing agencies managing 10 to 200+ client accounts
- **WHY:** Per-seat pricing penalizes agencies for adding account managers and "Contact Sales" walls stall evaluation, whereas client-count tiers align software cost directly with agency client revenue.
- **PROOF:** Zach Cherin eschewed per-seat overhead and sales gates on Hiro Analytics, pricing transparently strictly by managed client count (~$500/month for 10 clients, ~$600/month for 20 clients, bespoke only above 200+ clients) on the path to $1M ARR. ([source](https://www.youtube.com/watch?v=NPpky92ZfjA))

### `SALES-343` — marketplace_monetization (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OVERDONE`)
- **DON'T:** DO NOT offer an unlimited free tier on a Google Workspace Marketplace sync add-on to chase install counts
- **WHEN:** When monetizing a B2B productivity add-on distributed through an app marketplace like Google Workspace
- **WHY:** Unrestricted free tiers attract non-converting hobbyists who generate sync load and support requests while distorting feedback away from paying business workflows.
- **PROOF:** Leandro Zubrezki found while scaling Sync2Sheets to $9K MRR that charging early filtered out users who only wanted a free toy and isolated businesses willing to pay to fix real spreadsheet-sync bottlenecks. ([source](https://www.youtube.com/watch?v=npcL7oRZQlI))

### `SALES-091` — price_framing_and_anchoring (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** Do not present a price or fee in isolation from the buyer's ongoing per-day or per-week cost of delay or inaction.
- **WHEN:** When presenting a fee, service price, or salary figure that initially triggers buyer sticker shock.
- **WHY:** An unanchored upfront dollar figure looks large in isolation ("sounds like a lot of money"), keeping the buyer resistant unless compared directly against the recurring weekly loss or delay cost that the expenditure eliminates.
- **PROOF:** Career coach Andy in "How to Negotiate Salary After Job Offer | Show Your Value in a Counteroffer" illustrates overcoming sticker shock on a $797 program by comparing it to losing $1,000/week while unemployed ("you make that in four days... are you telling me I can't help you find your job four days faster"), calling it a "micro dot" of the same value-framing principle. ([source](https://www.youtube.com/watch?v=SjvS20YqUJ4))

### `SALES-184` — saas_pricing_page_ux (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT force prospective B2B buyers into multi-variable pricing calculators (e.g., server count plus website count) before they can choose a plan.
- **WHEN:** Designing self-serve SaaS pricing pages for buyers who may lack exact internal asset counts or need fast purchasing approval.
- **WHY:** Multi-variable calculators force prospects to gather unknown internal metrics and run capacity planning before buying, stalling conversion compared to a simple grid that lets them pick a plan with one decision in 30 seconds.
- **PROOF:** Patrick McKenzie (patio11) in "Doubling SaaS Revenue By Changing The Pricing Model", contrasting Server Density's old two-input calculator against their 30-second plan grid. ([source](https://www.kalzumeus.com/2012/08/13/doubling-saas-revenue/))

### `SALES-187` — saas_billing_predictability (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER make a B2B customer's monthly SaaS bill fluctuate unpredictably with routine day-to-day technical team activity.
- **WHEN:** Selling recurring operations or monitoring software where sysadmins modify infrastructure independently of finance or procurement.
- **WHY:** Variable per-resource billing creates budget uncertainty every time engineers spin resources up or down, adding ongoing purchasing friction that disappears under predictable fixed-tier monthly pricing.
- **PROOF:** Patrick McKenzie (patio11) explaining why predictable fixed plans beat variable per-server billing for corporate buyers at Server Density. ([source](https://www.kalzumeus.com/2012/08/13/doubling-saas-revenue/))

### `SALES-191` — saas_pricing_experimentation_risk (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** DO NOT skip A/B testing SaaS pricing changes out of unfounded fear that price testing is illegal or will cause permanent customer backlash.
- **WHEN:** Deciding whether to split-test new SaaS packaging or higher price floors on live website traffic.
- **WHY:** Avoidance leaves 2x revenue gains untested because virtually no one prices right on the first try, whereas the rare customer who discovers a live split test can simply be offered whichever pricing model is more advantageous to them with no lasting fallout.
- **PROOF:** Patrick McKenzie (patio11) noting Server Density resolved three customer inquiries about their live VWO price test by offering the advantageous model with zero lasting complaints. ([source](https://www.kalzumeus.com/2012/08/13/doubling-saas-revenue/))

### `SALES-195` — saas_customer_discovery_support (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT optimize a B2B SaaS funnel for low-ARPU volume if you depend on customer conversations to guide your product and marketing roadmap.
- **WHEN:** Weighing support workload and customer-discovery access between low-floor variable plans ($13/month) and tiered plans ($99-$499/month).
- **WHY:** Low-price variable buyers refuse discovery conversations and clog support demanding immediate password resets, whereas paid experts on higher plans readily hop on phone calls to discuss requirements that directly inform your product and marketing roadmap.
- **PROOF:** Patrick McKenzie (patio11) reporting Dave at Server Density's contrast between cooperative $99-$499 plan experts and hostile variable-pricing password-reset tickets. ([source](https://www.kalzumeus.com/2012/08/13/doubling-saas-revenue/))

## 6. Negotiation, Discounting, Procurement & Comp (`50` walls · `8` Diamond S3)
> **Target / Criterion:** Close Rate %, Realized Discount %, Cash Upfront %

### `SALES-106` — brokerage_fee_pass_through (`DIAMOND-S3` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER pay, accept, or pass through seller-paid brokerage fees or allowances in lieu of brokerage for a buyer's benefit.
- **WHEN:** When acting as a seller, purchasing intermediary, or broker in interstate commodity transactions governed by Section 2(c) of the Robinson-Patman Act (15 U.S.C. § 13(c)).
- **WHY:** Section 2(c) of the Robinson-Patman Act bars sellers from paying and intermediaries from receiving or passing over brokerage fees—or any allowance in lieu thereof—intended for the use and benefit of purchasers, triggering FTC cease-and-desist orders.
- **PROOF:** Biddle Purchasing Co. v. Federal Trade Commission, 96 F.2d 687 (2d Cir. 1938) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-111` — buyer_price_inducement (`DIAMOND-S3` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT assume Robinson-Patman Act exposure falls only on the discounting seller when negotiating preferential institutional prices.
- **WHEN:** When a large buyer or food-service management company induces a supplier to grant lower product prices than those charged to competing broad-line distributors.
- **WHY:** Section 2(f) of the Robinson-Patman Act exposes the favored buyer directly to price-discrimination liability for inducing lower prices alongside the supplier's Section 2(a) claim, keeping both buyer and supplier joined as defendants through summary-judgment reversal and remand.
- **PROOF:** Feesers, Inc. v. Michael Foods, Inc. and Sodexho, Inc., 632 F.Supp.2d 414 (M.D. Pa. 2009) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-145` — automotive_warranty_liability_caps (`DIAMOND-S3` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER rely on a tire warranty clause capping liability at refund or replacement of the failed tire to shield against vehicle total-loss property claims.
- **WHEN:** When selling tires or tire-equipped automobiles in jurisdictions following New Jersey's Collins v. Uniroyal precedent and a tire failure causes total vehicle loss.
- **WHY:** Under Collins v. Uniroyal, Inc., 64 N.J. 260 (1974), New Jersey trial and appellate courts ruled a tire manufacturer's refund-or-replacement limitation of liability ineffective when a right rear tire failure caused a 1974 Cadillac to leave the roadway and suffer total property loss.
- **PROOF:** Gladden v. Cadillac Motor Car Division, 83 N.J. 320, 416 A.2d 394 (1980) (trial court and Appellate Division rulings applying Collins v. Uniroyal, Inc., 64 N.J. 260 (1974)) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-283` — telemarketing_upsell_compliance (`DIAMOND-S3` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT rely on the Telemarketing Sales Rule inbound-call exemption when closers upsell a higher-tier mastermind or coaching package on the same phone call.
- **WHEN:** Closing front-end course buyers into $5,000-$50,000 backend coaching or transferring calls to a closer
- **WHY:** Under 16 CFR § 310.2(jj) and § 310.6(b)(4)-(5), an upsell during a customer-initiated call is a separate telemarketing transaction that strips the inbound exemption, triggering mandatory upfront oral disclosures and 5-year call/script recordkeeping under § 310.5.
- **PROOF:** 16 CFR § 310.6(b)(4)-(5), § 310.2(jj), and § 310.5 (5-year recordkeeping); FTC judgments against Lurn/Anik Singal ($14.08M) and Online Trading Academy ($362M) combined TSR counts with FTC Act claims. ([source](https://www.rosenberger.law/blog/tsr-upselling-inbound-calls/))

### `SALES-296` — pricing_and_discounting (`DIAMOND-S3` · `INFORMAL-ONLY` · `STPA:OVERDONE`)
- **DON'T:** NEVER authorize discretionary late-stage price discounts believing they accelerate deal velocity or rescue quota attainment
- **WHEN:** AEs request 15%-20% price cuts on stalled late-quarter deals claiming price is the final barrier to signature
- **WHY:** Predictable discounting trains buyers to delay signing to wait for steeper concessions, lengthening sales cycles and CAC payback while forcing reps to close more deals for the same ARR and attracting bargain-hunting cohorts who demand repeat cuts at renewal
- **PROOF:** Capchase (2025) analyzed 40,000+ B2B SaaS deals across ~400 companies and found a 0.04 correlation between discounting and quota attainment, while an average 17% annual discount elongated sales cycles and CAC payback rather than pulling closes forward ([source](https://www.capchase.com/blog/why-discounting-doesnt-help-your-sales-team-achieve-quota))

### `SALES-347` — launch_scarcity_pricing (`DIAMOND-S3` · `INFORMAL-ONLY` · `STPA:BAD-TIMING`)
- **DON'T:** DO NOT open unrestricted public self-serve checkout on day one when launching a creator-led SaaS with an active waitlist
- **WHEN:** When converting a pre-launch audience warmed via founder content and live webinars into initial paying SaaS subscribers
- **WHY:** Always-open checkout removes buying urgency and diffuses launch momentum, whereas turning off direct checkout and gating finite seat batches compresses waitlist demand into immediate conversion spikes and supports rapid price step-ups.
- **PROOF:** Lara Acosta and Jake Ward turned off direct landing-page checkout for Kleo 2.0, warmed an email waitlist with webinars, and capped Batch 1 at 500 seats ($59/mo, selling out in 4 days for $30K) and Batch 2 at 500 seats ($79/mo) before $99/mo, scaling from $0 to $60K MRR in under 2 months. ([source](https://www.youtube.com/watch?v=XifgHi9R5Rc))

### `SALES-104` — llm_negotiation_scratchpad (`DIAMOND-S3` · `CODE-PROVABLE:ml_eval_repro` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT substitute pre-written summary notes for agent-authored running notes when trying to stabilize multi-turn LLM negotiation state.
- **WHEN:** When attempting to cure multi-party LLM bargaining deadlock by injecting external state summaries into agent prompts instead of agent-generated notes.
- **WHY:** Under identical bargaining rules, forcing agents to write their own short running notes turns agreement into the norm, whereas supplying the exact same notes ready-made in context produces zero improvement over memoryless deadlock.
- **PROOF:** Diversity Without Fidelity: A Solver-Sampler Mismatch in Multi-Agent LLM Negotiation Simulation (self-written running notes make agreement the norm, whereas supplying identical notes ready-made changes nothing). ([source](http://arxiv.org/abs/2604.11840v3))

### `SALES-080` — closing_commitments (`DIAMOND-S3` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** Do not phrase an urgent, deadline-bound commitment or payment request as a "yes" question when you can flip it into a no-oriented question ("Are you against...").
- **WHEN:** Requesting an immediate, time-sensitive commitment or payment across time zones before inventory expires or a deadline closes.
- **WHY:** A "yes"-framed ask triggers commitment hesitation and slow deliberation, risking missed deadlines, whereas flipping to "Are you against..." lowers psychological friction and prompts fast, decisive action.
- **PROOF:** Chris Voss in "The 6 Deadly Negotiation Mistakes You’re Probably Making (Former FBI Expert Explains) Ft. Chris Voss (Part 2)": recounts emailing Robert Herjavec "Are you against committing for three tickets now? Are you against paying for those tickets before the start of business tomorrow" ahead of a 3-hour time-zone deadline, receiving an affirmative commitment in under 30 minutes and payment within the hour after 5:00 PM in Los Angeles. ([source](https://www.youtube.com/watch?v=zDyTHye3Y0c))

### `SALES-117` — antitrust_commercial_bribery (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT plead federal Sherman Act or Robinson-Patman Act claims to challenge a sales manager's commercial bribery of a commissioned sales agent when no sale occurs between them.
- **WHEN:** When a displaced or competing wholesale distributor sues a manufacturer and its sales agent over kickbacks paid to secure product allocation.
- **WHY:** Where a legitimate agency relationship exists between the briber and the manufacturer and no sales occur between the two, federal antitrust laws do not reach the commercial bribery scheme even if it violates state civil and criminal law, resulting in summary judgment for defendants.
- **PROOF:** Seaboard Supply Co. v. Congoleum Corp. (3d Cir. 1985-08-16): Affirming summary judgment against Seaboard's Sherman Act and Robinson-Patman Act claims over $110,637.30 in kickbacks from commissioned-sales agent MRC to Congoleum sales manager Jack Berk because MRC had a legitimate agency relationship and no sales occurred between MRC and Congoleum. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-147` — channel_sales_suitability_representations (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER confirm a product's suitability for a buyer's specific application through an intermediary distributor unless prepared to defend direct warranty claims.
- **WHEN:** When a retail distributor asks the manufacturer to verify application-specific suitability requested by a buyer prior to placing an order.
- **WHY:** Once the manufacturer confirmed to the distributor that its ET herbicide was suitable as a pre-planting cotton burn-down agent and the buyer ordered in reliance on that advice, the manufacturer could not escape suit at the motion-to-dismiss stage despite selling through a distributor.
- **PROOF:** Lindsay v. Nichino America, Inc., M.D.N.C. (plaintiffs asked distributor CPS to confirm cotton burn-down suitability with manufacturer Nichino; Nichino confirmed; both defendants' Motions to Dismiss denied) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-149` — express_warranty_statute_of_limitations (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT assume a standard four-year UCC statute of limitations from shipment date bars claims when marketing a multi-decade express product warranty.
- **WHEN:** When selling goods under a long-duration express warranty (such as a 30-year shingle warranty) and product defects surface more than four years after delivery.
- **WHY:** Because the 30-year express warranty covered future performance, the four-year statute of limitations under 13 Pa.C.S.A. § 2725 did not expire four years after the August 1989 shipment; filing suit within four years after discovering defects at roughly 48 months was held timely.
- **PROOF:** Antz v. GAF Materials Corp., 719 A.2d 758, 759 (Pa. Super. Ct. 1998) (holding express-warranty claims timely under 13 Pa.C.S.A. § 2725 when filed within four years of defect discovery) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-150` — consequential_damages_exclusions (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT assume a sole-discretion repair-or-replace warranty paired with a consequential-damages exclusion guarantees summary judgment against Magnuson-Moss claims.
- **WHEN:** When defending consumer vehicle warranty litigation under the Magnuson-Moss Warranty Act and state UCC §§ 2-715 and 2-719 remedies provisions.
- **WHY:** The Utah Supreme Court vacated partial summary judgment that had disallowed a buyer's incidental and consequential damages and reduced his attorney-fee award under a 3-year/38,000-mile sole-discretion repair-or-replace warranty, remanding both issues for further proceedings.
- **PROOF:** Schurtz v. BMW of North America, Inc., 814 P.2d 1108 (Utah 1991) (vacating partial summary judgment disallowing incidental/consequential damages and vacating reduced attorney-fee award under 15 U.S.C. §§ 2310(d)(1), 2301(6) and Utah Code Ann. §§ 70A-2-715, -719) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-152` — equipment_financing_parol_bar (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** NEVER rely on an equipment dealer's oral performance guarantees when signing a written Equipment Lease Purchase Agreement with the dealer's financing subsidiary.
- **WHEN:** When a B2B buyer selects industrial machinery based on a dealer's oral assurances of meeting buyer specifications and finances the $94,663 purchase through a captive leasing affiliate.
- **WHY:** Executing the written Equipment Lease Purchase Agreement with the dealer's wholly owned financing subsidiary without incorporating the dealer's oral specification guarantees led to dismissal with prejudice of all counts for breach of oral contract, express warranty, and implied warranty, affirmed on appeal.
- **PROOF:** Bowers Manufacturing Co. v. Chicago Machine Tool Co., 117 Ill. App. 3d 226, 453 N.E.2d 61 (Ill. App. Ct. 1983) (affirming dismissal with prejudice of three-count amended complaint) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-153` — software_shrinkwrap_contract_formation (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER assume a commercial purchase order issued to an authorized software dealer is an integrated contract that overrides form license terms shipped with the software.
- **WHEN:** When procuring specialized B2B software through an authorized reseller using a purchase order and the vendor ships a form license agreement with the installation diskettes.
- **WHY:** The Washington Court of Appeals held the purchase order was not an integrated contract, ruled the form license terms shipped with the diskettes formed part of the contract, and enforced the license's limitation-of-remedies clause on summary judgment.
- **PROOF:** M.A. Mortenson Co. v. Timberline Software Corp., 93 Wash. App. 819, 970 P.2d 803 (Wash. Ct. App. 1999) (affirming summary judgment for Timberline Software Corp. and Softworks Data Systems, Inc.) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-155` — manufacturer_sales_literature_liability (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT expect a manufacturer to share its retail dealer's summary-judgment shield when the dealer hands buyers the manufacturer's vehicle weight-rating brochures.
- **WHEN:** When an OEM supplies model-specific specification literature (such as RV engine/chassis GVWR tables) distributed by an independent dealer under state consumer protection laws.
- **WHY:** Under the Kansas Consumer Protection Act, the federal district court granted summary judgment to the RV dealer whose president handed the buyers Newmar's spec literature, yet denied summary judgment to manufacturer Newmar on the claims arising from that sales literature.
- **PROOF:** Tufts v. Newmar Corp., 53 F. Supp. 2d 1171 (D. Kan. 1999) (sustaining dealer Wilcox Homes and RV Center, Inc.'s summary judgment motion while denying manufacturer Newmar Corp.'s summary judgment motion under K.S.A. § 50-623 et seq.) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-157` — short_express_warranty_exposure (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** DO NOT assume a handwritten 30-day or 1,000-mile component express warranty insulates a used-car dealer from implied-warranty liability once day 31 arrives.
- **WHEN:** Handwriting a limited express warranty ('30 Day or 1000 mile Warranty 100% on Drive Line & Air Conditioner') on the face of a retail used-car sales contract without eliminating implied merchantability obligations.
- **WHY:** Paying a $468 transmission claim at day 22 under the 30-day express warranty does not shield the dealer when the engine fails ~30 days later ($1,213.28 block replacement) with no buyer misuse; the Sedgwick County district court still entered judgment against the dealer for breach of implied warranty of merchantability.
- **PROOF:** Dale v. King Lincoln-Mercury, Inc., 234 Kan. 840, 676 P.2d 744 (Kan. 1984) (district court entered implied-warranty judgment after $1,213.28 engine-block failure ~30 days past a $468 day-22 transmission repair under a 30-day/1,000-mile express warranty). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-158` — non_resale_builder_warranty_limits (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER rely on an implied warranty of habitability when buying multi-family buildings that the builder constructed for its own rental inventory rather than for resale.
- **WHEN:** Purchasing an existing multi-building apartment complex from a developer that built over 100 units exclusively for its own ownership and management and had not listed the property on the market.
- **WHY:** Because the builder intended to hold the apartments within its own inventory and only agreed to sell after being approached off-market by the buyers' realtor, the foundational condition for an implied warranty of habitability fails, causing the Washington Supreme Court en banc to reverse a buyer's trial victory.
- **PROOF:** Frickel v. Sunnyside Enterprises, Inc., 106 Wash. 2d 714, 725 P.2d 422 (Wash. 1986) (en banc reversal of trial judgment for buyers of a 5-building apartment complex built for sellers' own ownership and management). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-163` — disguised_lease_title_transfer (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER label a B2B hardware transaction an 'Equipment Lease' to evade UCC Article 2 revocation remedies when title passes to the buyer at contract completion.
- **WHEN:** Drafting commercial equipment financing contracts where ownership transfers to the customer upon contract compliance and the customer pays ad valorem taxes and receives all tax credits.
- **WHY:** Under OCGA § 11-2-106(1), a contract of sale is defined by passing title for a price regardless of the 'Equipment Lease' title; allocating ad valorem taxes, tax credits, and end-of-term title to the customer authorizes a jury to reclassify the deal as a UCC sale subject to revocation and a $5,752.44 verdict.
- **PROOF:** Advanced Computer Sales, Inc. v. Sizemore, 186 Ga. App. 10, 366 S.E.2d 303 (Ga. Ct. App. 1988) (rejecting lease defense under OCGA § 11-2-106(1) and upholding $5,752.44 revocation verdict). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-164` — bundled_software_hardware_liability (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT invoke passive third-party finance-lessor immunity when your firm recommends the hardware to mesh with software it coordinates or designs for the buyer.
- **WHEN:** Selling an integrated computer hardware-and-software package where the vendor selects equipment to conform with a software service or program tailored to the customer's stated business requirements.
- **WHY:** Unlike a pure third-party equipment procurer (as in Petroziello v. U.S. Leasing Corp.), actively recommending hardware to pair with vendor-designed or coordinated software establishes a direct sale of equipment and software, stripping finance-lessor protection and enabling buyer revocation.
- **PROOF:** Advanced Computer Sales, Inc. v. Sizemore, 186 Ga. App. 10, 366 S.E.2d 303 (Ga. Ct. App. 1988) (distinguishing Petroziello v. U.S. Leasing Corp., 176 Ga. App. 858, 338 S.E.2d 63). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-165` — lease_disclaimer_directed_verdict (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER assume an express disclaimer of all express and implied warranties inside an 'Equipment Lease' guarantees a directed verdict against buyer revocation.
- **WHEN:** Moving for a directed verdict in a B2B technology dispute by relying on an all-warranties disclaimer in a contract that transfers title, taxes, and tax credits alongside vendor-coordinated software.
- **WHY:** Once the evidence authorizes a jury to treat the 'Equipment Lease' as a UCC contract of sale of hardware and custom-coordinated software, the seller's directed-verdict defense grounded in the lease's warranty disclaimer is rejected on appeal and the $5,752.44 revocation judgment stands.
- **PROOF:** Advanced Computer Sales, Inc. v. Sizemore, 186 Ga. App. 10, 366 S.E.2d 303 (Ga. Ct. App. 1988) (affirming denial of directed verdict despite express disclaimer of all express and implied warranties in 'Equipment Lease'). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-284` — live_event_cancellation_rights (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER enforce 'All Sales Final / No Refunds' contracts on coaching or mastermind packages of $130 or more closed at hotel seminars or rented event venues.
- **WHEN:** Selling high-ticket masterminds, workshops, or training courses in person at hotels, convention centers, or restaurants
- **WHY:** 16 CFR Part 429 extends beyond door-to-door sales to rented hotel rooms and explicitly covers training courses >=$130 regardless of business-building intent; omitting dual cancellation forms and oral notice voids 'no-refund' clauses and prevents the 3-business-day cancellation clock from expiring.
- **PROOF:** 16 CFR Part 429 (FTC Cooling-Off Rule) covers temporary-location sales >=$130 explicitly including 'courses of instruction or training', requiring 2 cancellation forms, oral notice, and full refunds within 10 days. ([source](https://consumer.ftc.gov/articles/buyers-remorse-ftcs-cooling-rule-may-help))

### `SALES-304` — sales_comp_and_revenue_recognition (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER tie sales and pre-sales variable compensation to up-front recognized license revenue and current-period cash collected on deals requiring post-sale engineering.
- **WHEN:** When closing enterprise software contracts that require substantial post-signature modification, bundled workarounds, or informal side promises to become usable.
- **WHY:** Up-front commission incentives push reps to exaggerate product capabilities, bundle mismatched modules, and hide customization commitments in side letters; under GAAP, licenses needing intense modification preclude up-front recognition and trigger SEC fraud restatements.
- **PROOF:** SEC v. i2 Technologies, Inc. (Litigation Release No. 18741, 2004): comp tied to up-front recognized revenue drove undocumented side agreements and customization over 1998–Q3 2002, misstating ~$1B of license revenue ($44M via barter) and yielding a $10M SEC civil penalty. ([source](https://www.sec.gov/enforcement-litigation/litigation-releases/lr-18741))

### `SALES-035` — Enterprise Procurement & Contract Compliance (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** DO NOT pool client-specific custom vendor quotes and negotiated offer terms across customers as collective negotiation leverage without auditing client NDA restrictions first.
- **WHEN:** B2B buying intermediaries, procurement networks, or benchmarking platforms aggregating historical enterprise SaaS quotes across multiple clients.
- **WHY:** Enterprise software proposals and custom discount sheets are routinely protected by strict confidentiality/NDA provisions; feeding one client's negotiated terms into a multi-client leverage pool risks putting customers in breach of supplier NDAs and triggering legal/commercial backlash.
- **PROOF:** Launch HN: Vendr (YC S19) thread (`koolba`), questioning whether combining custom offer data across customers to pressure suppliers violates most enterprise customer-vendor NDAs. ([source](https://news.ycombinator.com/item?id=20707194))

### `SALES-036` — Enterprise Security & InfoSec Procurement (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT treat generic compliance certifications (SOC2, ISO27K, HIPAA) as sufficient trust proof when selling infrastructure that ingests sensitive PII or biometric documents to privacy-sensitive enterprise buyers.
- **WHEN:** Enterprise security reviews for KYC/AML, biometric, or identity-data platforms in verticals scarred by historical vendor breaches.
- **WHY:** Standard compliance badges only attest to baseline process controls, not cryptographic isolation or immediate post-check data deletion; sophisticated InfoSec buyers reject paperwork assurances unless backed by storage/code audits verifying ephemeral PII retention and zero internal plaintext access.
- **PROOF:** Launch HN: Didit (YC W26) thread (`rswail`), warning that given prior industry breaches, buyers demand actual code/storage audits beyond ISO27K/HIPAA/SOC2 proving PII is held only ephemerally or encrypted away from internal and law-enforcement access. ([source](https://news.ycombinator.com/item?id=47324296))

### `SALES-038` — enterprise-custom-scoping (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OVERDONE`)
- **DON'T:** DO NOT build bespoke one-off features solely to win a single customer unless the capability generalizes to other buyers and commands higher pricing.
- **WHEN:** Early-stage B2B founder-led sales when a prospect demands custom functionality as a condition to sign.
- **WHY:** Single-tenant custom work drains scarce engineering capacity without creating repeatable market leverage; only features with multi-account applicability priced above standard tiers convert deal concessions into a durable product differentiator.
- **PROOF:** HN user katzgrau (scaling an indie B2B company from 0 to 15 employees), distinguishing unscalable one-off custom builds from generalizable roadmap requests sold at a price premium. ([source](https://news.ycombinator.com/item?id=25210644))

### `SALES-064` — Public-Sector & Non-Technical Procurement (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT expect superior engineering or product quality alone to win public-sector or government B2B contracts when selling directly to non-technical procurement buyers without a technically knowledgeable intermediary.
- **WHEN:** Engineering-led software vendors competing against entrenched legacy incumbents in government or non-technical enterprise procurement cycles.
- **WHY:** Non-technical buyers cannot verify underlying architecture or support quality and disproportionately award deals to incumbents with heavy marketing spend and polished sales tactics; without a technical middleman to translate product superiority, better engineering loses to louder marketing.
- **PROOF:** Launch HN: Vendr (YC S19) thread (`Benjammer`), recounting years selling government/law-enforcement software where non-technical clients fell for marketing/sales tactics from legacy vendors with large marketing budgets and weak engineering support. ([source](https://news.ycombinator.com/item?id=20707194))

### `SALES-102` — multi_agent_negotiation (`SCAR-S2` · `CODE-PROVABLE:ml_eval_repro` · `STPA:OMITTED`)
- **DON'T:** NEVER run multi-turn, multi-party LLM negotiation simulations without equipping agents with a structured running memory of the bargaining state.
- **WHEN:** When simulating multi-party, multi-turn deal negotiations where unresolved issues escalate to an authority or walk-away fallback.
- **WHY:** Without structured memory, LLM negotiators fail to converge regardless of whether reasoning mode is enabled or disabled, causing 314 of 315 simulated bargaining sessions to stall until external authority intervention.
- **PROOF:** Diversity Without Fidelity: A Solver-Sampler Mismatch in Multi-Agent LLM Negotiation Simulation (314 of 315 five-agent, 15-turn negotiation runs without structured memory failed to reach agreement). ([source](http://arxiv.org/abs/2604.11840v3))

### `SALES-123` — bad_faith_counter_offers (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT accept a last-minute price match from an incumbent buyer who previously claimed you were capped out or unqualified for more.
- **WHEN:** When you present a significantly higher competing offer and the incumbent buyer suddenly reverses prior "top of band" denials.
- **WHY:** An instant reversal after repeatedly claiming zero budget or insufficient qualifications proves the earlier cap was bad-faith anchoring rather than a true constraint, locking you into a relationship where fair pricing requires constant threats of defection.
- **PROOF:** Workplace.SE "Ways to respond when HR says your market salary range research isn't correct?" (+371 answer): manager repeatedly claimed the employee lacked credentials and was at the top of the pay band, then texted back in one minute to match a 50% higher outside offer. ([source](https://workplace.stackexchange.com/questions/123968/ways-to-respond-when-hr-says-your-market-salary-range-research-isnt-correct))

### `SALES-124` — buyer_formula_objections (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER argue against or try to audit a buyer's opaque internal "pricing formula" or standardized compensation rubric during a deal.
- **WHEN:** When procurement or HR cites a proprietary formula, level grid, or survey benchmark to defend a below-target offer.
- **WHY:** Debating their internal methodology surrenders frame control and traps you into arguing for an exception inside black-box rules; if the formula is truly rigid it will not change for your logic, and if they want the deal they will quietly adjust their subjective input scores to reach your walk-away price.
- **PROOF:** Workplace.SE "The mysterious salary formula" (+267 answer): advises "Don't try to argue with their reasoning," noting that if they genuinely want the deal they can make you fit their "formula" simply by tweaking their subjective assessments of the inputs. ([source](https://workplace.stackexchange.com/questions/90229/the-mysterious-salary-formula))

### `SALES-132` — enterprise_precedent_objections (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT try to talk an enterprise buyer out of a "we cannot set a precedent" objection using persuasion or fairness arguments.
- **WHEN:** When a large organization invokes rigid grade spreadsheets or precedent policies to justify an offer below your walk-away price.
- **WHY:** Persuasion cannot overcome a structural willingness-to-pay mismatch; debating policy signals flexibility on your floor and wastes cycles, whereas calmly restating your target number, offering confidentiality, and walking with an open callback preserves price integrity.
- **PROOF:** Workplace.SE "How to answer to the 'We do not want to create any precedent' argument in salary negotiation?" (+127 answer): instructs responding to "That would set precedent" strictly with "I won't tell anyone, I want X" and walking with "call me if you change your mind." ([source](https://workplace.stackexchange.com/questions/146529/how-to-answer-to-the-we-do-not-want-to-create-any-precedent-argument-in-salary))

### `SALES-134` — intermediary_price_gating (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT obey an external agency recruiter's instruction to avoid discussing compensation directly with the hiring company during interviews.
- **WHEN:** When interviewing for a role sourced through an external staffing agency (e.g., Vitamin T, Creative Circle, Aquent) that claims it handles all salary talks.
- **WHY:** External agency recruiters optimize for closing a placement quickly rather than maximizing your compensation; ceding direct price discovery strips you of anchoring power with the hiring decision-maker and lets the intermediary return an offer below both your explicit target and the published job description.
- **PROOF:** Workplace.SE Q#93146 (+81 question / +140 top answer): candidate told not to discuss salary during interviews later received an offer lower than both their stated target and the published job description. ([source](https://workplace.stackexchange.com/questions/93146/appropriate-to-ask-a-recruiter-to-go-back-and-negotiate-salary-again))

### `SALES-135` — intermediary_renegotiation_bypass (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER insist that a reluctant external recruiter renegotiate on your behalf after she delivers a below-floor offer and claims the salary is already decided.
- **WHEN:** When a third-party agency recruiter returns an offer below your stated salary floor and job description range and refuses to go back to the client.
- **WHY:** Pressuring a gatekeeper who refuses to re-open terms traps your negotiation inside an intermediary incentivized to close the existing offer; politely telling her to step aside and negotiating directly with the hiring company removes the bottleneck without burning bridges and lets you verify whether the cap is real before declining.
- **PROOF:** Workplace.SE Q#93146 (+140 top answer): practitioner consensus to politely instruct the external recruiter to stay out of the discussion and negotiate directly with the hiring company (or decline if truly fixed) rather than forcing the recruiter to re-pitch. ([source](https://workplace.stackexchange.com/questions/93146/appropriate-to-ask-a-recruiter-to-go-back-and-negotiate-salary-again))

### `SALES-166` — salary_history_disclosure (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER disclose your prior salary history to prospective employers during hiring screens or compensation discussions.
- **WHEN:** When transitioning between jobs or responding to recruiter intake forms and early screening questions about past pay.
- **WHY:** Employers use your historical pay to anchor future offers and raises slightly above your old baseline rather than market value, creating a compounding multi-year earnings drag worth $100k+ over a decade.
- **PROOF:** Patrick McKenzie (patio11) in "Salary Negotiation: Make More Money, Be More Valued" notes that allowing subsequent employers access to prior salary history compounds initial underpayment into roughly $100k gross lost over ten years for a $5,000/yr gap (or over $100k net of taxes for a $15,000/yr gap). ([source](https://www.kalzumeus.com/2012/01/23/salary-negotiation/))

### `SALES-171` — hr_policy_and_contract_pushback (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OVERDONE`)
- **DON'T:** DO NOT accept claims of "maximum HR salary bands" or "ironclad non-compete and IP assignment clauses" as immovable company policy.
- **WHEN:** When HR or recruiters assert that a salary band ceiling or restrictive employment contract term cannot be altered.
- **WHY:** Public hiring policies and HR scripts do not reflect actual decision-making authority; treating stated caps or boilerplate legal restrictions as immutable leaves massive pay (up to 2x) and intellectual property rights on the table when hiring managers want you.
- **PROOF:** Patrick McKenzie (patio11) in "Salary Negotiation: Make More Money, Be More Valued" cites real cases where a major multinational's "ironclad" non-compete/IP clause was struck in four sentences of discussion and a candidate capped at HR's "$X max" was hired that same week at $2X. ([source](https://www.kalzumeus.com/2012/01/23/salary-negotiation/))

### `SALES-178` — early_startup_equity_title (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT join a nascent two-person startup as "first employee" when you can negotiate joining as the last co-founder instead.
- **WHEN:** When negotiating an early-stage offer at a tiny pre-HR startup where your skills are foundational to getting off the ground.
- **WHY:** Accepting "first employee" status locks you into employee-grade equity and subordinate authority while still bearing early-stage startup risk, permanently forfeiting co-founder ownership and upside.
- **PROOF:** Patrick McKenzie (patio11) in "Don't Call Yourself A Programmer" explicitly advises against taking the "first employee" slot at an early two-man startup, recommending becoming the last co-founder instead. ([source](https://www.kalzumeus.com/2011/10/28/dont-call-yourself-a-programmer/))

### `SALES-219` — enterprise_cashflow_accounts_receivable (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT budget startup operating runway assuming enterprise invoices clear on Net-30 terms; keep cash reserves or consulting revenue for up to 9-month payment delays.
- **WHEN:** Early-stage or bootstrapped startups closing their first corporate enterprise deals without dedicated accounts-receivable financing.
- **WHY:** Large corporate finance and procurement processes routinely take up to 9 months longer than expected to issue a check, starving a startup of payroll cash even when the customer has signed and intends to pay.
- **PROOF:** HN veteran beachy in "Ask HN: Describe your first enterprise sale", noting corporate checks can arrive 9 months later than expected due to process and they survived by bootstrapping off consulting revenue. ([source](https://news.ycombinator.com/item?id=11515307))

### `SALES-221` — enterprise_milestone_payment_structuring (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT structure large enterprise contracts expecting full payment upfront or at delivery; expect final collection only after live usage and out-of-scope feature demands.
- **WHEN:** Negotiating payment milestones and acceptance criteria for large enterprise software deployments.
- **WHY:** Enterprise buyers hold post-signing leverage and have a vanishingly small chance of releasing full payment until the product is deployed, actively in use, and uncontracted feature demands have been satisfied.
- **PROOF:** HN veteran statictype in "Ask HN: Describe your first enterprise sale", warning that full payment rarely clears until well after deployment, live usage, and unagreed feature demands are met. ([source](https://news.ycombinator.com/item?id=11515307))

### `SALES-279` — pay_per_sql_dispute_loop (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** NEVER price or contract B2B outbound lead-gen on pure Pay-Per-SQL or Pay-Per-Appointment without a hard recorded-discovery BANT/MEDDPICC acceptance gate
- **WHEN:** When B2B lead-gen agencies or outbound vendors sell booked calendar meetings ($300-$600/SQL) with post-booking clawback clauses
- **WHY:** Uncompensated for pipeline quality, the agency optimizes for frictionless calendar compliance ("warm body" or trick bookings); the client rejects ~50% as unqualified and triggers clawbacks, starving agency cash flow and forcing even lower-quality volume spam until contract collapse
- **PROOF:** Empirical B2B outbound agency postmortems show $300-$600 pay-per-SQL contracts trigger 50% meeting rejection disputes, negative agency cash flow under 14-day clawbacks, and deceptive survey/networking calendar lures ([source](https://leadhaste.com/blog/pay-per-meeting))

### `SALES-303` — enterprise_procurement_and_contracts (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** NEVER sign a multi-year SaaS discount without contractual annual true-down seat rights and explicit AI-tier uplift caps
- **WHEN:** Finance approves a 2-to-3-year SaaS lock-in for a 10%-20% per-seat discount and standard 3%-5% renewal cap without mid-term reduction clauses
- **WHY:** Standard enterprise terms allow mid-term seat additions while barring seat reductions, turning a headline discount into net overpayment when teams shrink—while vendors bypass legacy price caps by folding AI features into restructured standard tiers or pricing mid-term add-ons at steep premiums
- **PROOF:** Optystack (Oct 2026, citing FinOps Foundation SaaS guidance) models a 12.5% 3-yr discount ($105 vs $120/seat on 100 seats) costing $31,500 vs $30,000 on annual contracts if headcount drops 25% in Years 2-3 without reduction rights; Najar (2026, €6B spend / 1,500+ deals) documents 8%-25% AI-driven annual hikes bypassing legacy 3%-5% caps and 15%-20% mid-term add-on markups ([source](https://optystack.ai/blogs/multi-year-saas-contracts-when-they-make-sense))

### `SALES-103` — negotiation_simulator_validation (`SCAR-S2` · `CODE-PROVABLE:ml_eval_repro` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER rely on solver reasoning benchmarks or move-level trajectory diversity to validate an LLM acting as a human negotiation simulator.
- **WHEN:** When deploying or testing LLMs with reasoning modes enabled as stakeholder or negotiator samplers in deal-making simulations.
- **WHY:** Reasoning mode induces plausible-looking varied moves, frequent concessions, and distinct paths every run while failing to close deals in 15 of 15 runs; trajectory diversity checks pass models whose outcome distribution never changes because solver strength does not predict sampler fidelity.
- **PROOF:** Diversity Without Fidelity: A Solver-Sampler Mismatch in Multi-Agent LLM Negotiation Simulation (with reasoning on, one model family varied moves and conceded in most runs yet ended without agreement in 15 of 15 runs). ([source](http://arxiv.org/abs/2604.11840v3))

### `SALES-121` — lowball_counter_handling (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:BAD-TIMING`)
- **DON'T:** NEVER immediately justify your price or offer a concession the moment a buyer presents an unacceptably low offer.
- **WHEN:** Immediately after a counterparty puts a below-target price or rate on the table during active negotiation.
- **WHY:** Jumping straight into defensive arguments or counter-proposals relieves the buyer's discomfort and signals willingness to meet halfway, whereas deliberate silence and visible disappointment force the buyer to fill the vacuum with budget-squeeze concessions before you expend any leverage.
- **PROOF:** Workplace.SE "Does the first person to mention a number in a salary negotiation lose?" (+258 answer): responding to a low offer solely with silence, "Hmmm", and a downcast expression yielded "instant improvements" from the counterparty. ([source](https://workplace.stackexchange.com/questions/183/does-the-first-person-to-mention-a-number-in-a-salary-negotiation-lose))

### `SALES-122` — boundary_and_ultimatum_framing (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OVERDONE`)
- **DON'T:** DO NOT issue explicit ultimatums or threaten legal/regulatory action to force a counterparty to fix a breach or bad condition.
- **WHEN:** When a counterparty creates an unacceptable or unlawful operating condition that you want corrected without triggering immediate rupture.
- **WHY:** Explicit demands and legal threats trigger defensive ego lock-in and adversarial escalation, lowering the chance of voluntary compliance; framing the boundary calmly in writing as a personal "deal-breaker" signals willingness to walk without making hostile demands, while external enforcement should be executed rather than threatened.
- **PROOF:** Workplace.SE "How do I professionally let my manager know I'll quit over cigarette smoke in the office?" (+216 answer): warns "Be careful of ultimatums" and "Don't threaten lawsuits or regulatory committees," prescribing written "deal-breaker" framing instead. ([source](https://workplace.stackexchange.com/questions/138634/how-do-i-professionally-let-my-manager-know-ill-quit-over-cigarette-smoke-in-th))

### `SALES-167` — early_salary_anchoring (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:BAD-TIMING`)
- **DON'T:** NEVER provide a numeric salary requirement early in an interview process before receiving a formal offer from the hiring team.
- **WHEN:** When a recruiter or hiring screen asks for your target salary expectations before the team has committed to hiring you.
- **WHY:** Naming a number prematurely caps your compensation at roughly your stated requirement plus 5%, preventing you from discovering what the hiring manager's budget can actually pay once they decide they want you.
- **PROOF:** Patrick McKenzie (patio11) in "Salary Negotiation: Make More Money, Be More Valued" documents the broken standard funnel ("Get asked for salary requirements -> Get offered your salary requirement plus 5%") versus letting the hiring manager first propose a mutually fulfilling offer. ([source](https://www.kalzumeus.com/2012/01/23/salary-negotiation/))

### `SALES-168` — employer_cost_modeling (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** DO NOT evaluate your negotiation ask against base salary alone or treat $5,000–$15,000 bumps as a painful strain on the employer.
- **WHEN:** When deciding how aggressively to counter an initial job offer at an established firm or funded startup with multi-engineer payrolls.
- **WHY:** Because employers calculate hires in fully-loaded costs (salary plus taxes, benefits, retirement, healthcare, and overhead) and funded startups run $100,000+/month payrolls, small personal raises are rounding errors that do not threaten runway or offend HR; self-censoring forfeits risk-free pay.
- **PROOF:** Patrick McKenzie (patio11) in "Salary Negotiation: Make More Money, Be More Valued" explains that even a modest non-profit worker costs ~$4,000/month and engineers cost $10,000–$20,000/month fully loaded, making a $5,000 raise only ~3% of annual cost or 0.07% of team hiring budget. ([source](https://www.kalzumeus.com/2012/01/23/salary-negotiation/))

### `SALES-218` — enterprise_procurement_closing_process (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT bluntly ask an enterprise buyer "now what" or force your default proposal/invoice sequence without deferring to their internal buying process.
- **WHEN:** Advancing a late-stage enterprise negotiation toward paperwork or invoicing with status-conscious buyers or rigid corporate procurement teams.
- **WHY:** Corporate buyers often expect deference in negotiations and must follow strict internal purchasing workflows; pushing your default cadence bluntly alienates them or stalls against undocumented approval gates.
- **PROOF:** HN veteran mapster in "Ask HN: Describe your first enterprise sale", advising to ask "To move forward, I typically would send you a proposal/invoice, but I would defer to you on how your company handles this. What works for you?" ([source](https://news.ycombinator.com/item?id=11515307))

### `SALES-231` — enterprise_saas_security_trust_objection (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT assume technical encryption guarantees alone will overcome enterprise buyers' psychological resistance to hosting full system configurations in SaaS.
- **WHEN:** Selling cloud SaaS products that ingest detailed internal infrastructure or entire system configuration maps from security-sensitive enterprises.
- **WHY:** Even when all data is encrypted at all times, enterprise buyers experience a deep psychological barrier against storing sensitive system topology outside their perimeter, stalling SaaS deals regardless of crypto specs.
- **PROOF:** HN veteran beat in "Enterprise Sales Tips for Hackers", noting that even with data encrypted at all times, storing full system configuration in SaaS triggers a psychological adoption barrier beyond PII compliance. ([source](https://news.ycombinator.com/item?id=6180173))

### `SALES-263` — objection_tonality_calibration (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER deliver an objection-defusing question in a fast, upbeat, or defensive sales tone; use a genuinely concerned, hesitant tone to seed doubt.
- **WHEN:** Asking a deframing permission question such as 'How can I communicate that you might be making a mistake without you getting upset with me?'
- **WHY:** An upbeat or combative delivery telegraphs a scripted rebuttal and keeps the prospect's guard raised, whereas a concerned tone signals you see a blind spot they missed, triggering doubt that lowers their guard and opens dialogue.
- **PROOF:** Jeremy Miner ('9 Minute Training To Destroy Any Sales Objection'): Miner demonstrates asking 'How can I communicate to you that you might be making a mistake without you getting upset with me?' in a concerned tone, explaining it seeds doubt that you know something they do not and drops their guard. ([source](https://www.youtube.com/watch?v=mDWUpuumAuo))

### `SALES-264` — time_brushoff_disarming (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OVERDONE`)
- **DON'T:** DO NOT stop after a prospect brushes off a follow-up with 'I don't really have time'; explicitly disclaim wanting to upset them and ask permission to share one concern.
- **WHEN:** Recovering a call where a prospect delivers a polite 'not the right time' rejection and immediately claims they lack time to talk.
- **WHY:** Immediately conceding the 'no time' exit locks in a dead lead, whereas softening resistance ('I don't want to get you angry at me') followed by a concerned permission question disrupts the autopilot brush-off and buys time to reframe.
- **PROOF:** Jeremy Miner ('9 Minute Training To Destroy Any Sales Objection'): when the roleplay prospect says 'Oh, no. I don't really have time, mate. Sorry,' Miner replies 'I don't want to get you angry at me...' and bridges straight into his concerned-tone deframing question. ([source](https://www.youtube.com/watch?v=mDWUpuumAuo))

### `SALES-265` — partner_objection_preemption (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** DO NOT skip probing how a prospect's spouse or key partner feels about the unsolved problem before the call ends.
- **WHEN:** Navigating closing or follow-up resistance on high-stakes personal, coaching, or B2B owner purchases.
- **WHY:** Leaving the partner's stance unexamined leaves open the classic 'I need to talk to my spouse' stall; getting the prospect to state aloud that their partner is frustrated and wants the issue fixed neutralizes that exit frame in advance.
- **PROOF:** Jeremy Miner ('9 Minute Training To Destroy Any Sales Objection'): Miner asks 'How does your spouse feel about it though? ... Does she want you to keep having these issues?' and explains he is explicitly preventing the prospect from stalling to 'talk to his partner.' ([source](https://www.youtube.com/watch?v=mDWUpuumAuo))

### `SALES-266` — sales_identity_reframing (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** NEVER ask a generic 'why now?' urgency question without anchoring delay to a negative peer identity frame that the prospect wants to run away from.
- **WHEN:** Challenging a prospect who agrees they have a problem but wants to push the decision down the road.
- **WHY:** A plain 'why now?' prompts rationalized excuses to wait, whereas contrasting them with peers who procrastinate and fail (e.g., executives who keep delaying and never get promoted) triggers identity distancing that drives immediate action.
- **PROOF:** Jeremy Miner ('9 Minute Training To Destroy Any Sales Objection'): Miner asks 'Why not push it down the road like a lot of executives do who end up never fixing their health and never get promoted?' calling it an 'identity frame' that forces the prospect to distance themselves from failing peers. ([source](https://www.youtube.com/watch?v=mDWUpuumAuo))

## 7. Sales→CS Handoff (Leaky Knot) & Time-to-Impact (`10` walls · `1` Diamond S3)
> **Target / Criterion:** TTFV Days, First-Value Attainment %, 90-Day Churn

### `SALES-214` — saas_pricing_software_gtm (`DIAMOND-S3` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT launch a pure self-serve algorithmic pricing software product without attaching human advisory support to close the buyer trust gap.
- **WHEN:** When building and selling B2B SaaS tools that output willingness-to-pay data or monetization recommendations to founders and operators.
- **WHY:** Pricing decisions carry an intense confidence and trust gap where buyers refuse to rely on software algorithms alone and demand experienced humans, stalling pure self-serve adoption until packaged as a tech-enabled service.
- **PROOF:** Patrick Campbell (Wynter interview) explaining why ProfitWell/Price Intelligently had to evolve from pure algorithmic SaaS launched in 2013 into a tech-enabled service where customers cannot buy the software without human support. ([source](https://www.youtube.com/watch?v=iiN2cMHYxo4))

### `SALES-146` — post_sale_warranty_disclaimers (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:BAD-TIMING`)
- **DON'T:** DO NOT rely on warranty disclaimers or damage limitations packaged inside an instruction booklet to defeat suit when the signed delivery receipt omits all warranty terms.
- **WHEN:** When a dealer recommends a product for a buyer's specific crop or application pre-sale and obtains only a bare signed delivery receipt upon drop-off.
- **WHY:** Because the signed delivery receipt discussed neither express/implied warranties nor damage limitations, packaging disclaimers inside a 32-page instruction booklet delivered with the herbicide failed to establish a pleading-stage bar, causing the court to deny both the dealer's and manufacturer's motions to dismiss.
- **PROOF:** Lindsay v. Nichino America, Inc., M.D.N.C., Memorandum Opinion and Order by Judge Osteen, Jr. denying Defendants Nichino America, Inc. (Doc. 2) and Crop Production Services, Inc. (Doc. 19) Motions to Dismiss ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-148` — unconscionable_warranty_limitations (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** NEVER ship goods with packaging that only references an external warranty available on request while omitting implied-warranty disclaimers and labor-cost caps.
- **WHEN:** When selling building materials or consumer goods whose package label states a limited warranty is available from the distributor or manufacturer without enclosing the terms.
- **WHY:** Under Pennsylvania Superior Court precedent, delivering shingles whose label only references a 30-year limited warranty available elsewhere—while hiding an implied-warranty disclaimer and a 1-year replacement-labor-cost cap—renders the limitation-of-damages provisions unconscionable and unenforceable.
- **PROOF:** Antz v. GAF Materials Corp., 719 A.2d 758 (Pa. Super. Ct. 1998) (affirming judgment on 48 squares of Timberline shingles; holding damages limitations unconscionable and unenforceable) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-269` — commit_shelfware_sales_clawback (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** DO NOT pay uncapped upfront TCV sales commissions on annual consumption commits without drawdown milestones or clawback provisions.
- **WHEN:** Enterprise consumption SaaS compensating quota-carrying sales reps on signed prepaid annual or multi-year capacity commitments.
- **WHY:** Upfront TCV payouts incentivize reps to push oversized commits without driving actual onboarding; unused capacity becomes expired shelfware at renewal, forcing sharp customer downsells while the vendor already burned cash on upfront commissions.
- **PROOF:** ScaleXP and RevOps breakdowns show a customer signing a $100,000 commit who only draws down $40,000 faces shelfware renewal shock—triggering downsell/churn, commission clawbacks, and ASC 340-40 capitalized-commission impairment reviews. ([source](https://www.scalexp.com/blog/revenue-recognition-usage-based-billing/))

### `SALES-292` — enterprise_implementation_scope (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OVERDONE`)
- **DON'T:** NEVER sign an enterprise transformation contract premised on rewriting core ERP/platform data-valuation logic to mirror the buyer's idiosyncratic legacy workflow.
- **WHEN:** Scoping multi-million-dollar enterprise SaaS or ERP deployments where the buyer refuses to adapt foundational accounting or inventory policies.
- **WHY:** Forcing bespoke architecture onto a standardized platform creates compounding technical debt, upgrade breakage, and unmaintainable complexity across every downstream module; after years of sunk cost, the buyer abandons the rollout entirely and blames vendor delivery.
- **PROOF:** In the Lidl & SAP "eLWIS" postmortem (2011–2018), Lidl abandoned its SAP for Retail HANA rollout after 7 years and ~€500 million ($580M+) in sunk costs because SAP valued inventory at retail price while Lidl insisted on purchase-price accounting—triggering fatal over-customization before reverting to legacy systems. ([source](https://www.panorama-consulting.com/lidl-erp-failure/))

### `SALES-305` — field_sales_adoption (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** NEVER greenlight a global field-sales software rollout solely because back-end IT tests pass while front-end daily workflows penalize part-time or distributed sellers.
- **WHEN:** When deploying new order-management or tablet/mobile sales interfaces to distributed, part-time, or commission-only selling networks.
- **WHY:** Part-time sellers face near-zero switching costs to quit; burdensome daily order-entry workflows trigger immediate active-rep attrition that collapses top-of-funnel distribution capacity even while back-end SAP servers operate without errors.
- **PROOF:** Avon Canada SAP Order Management pilot (Dec 2013 SEC 8-K): CEO Sheri McCoy confirmed the technology platform "worked well," yet daily process friction drove a "steep drop in the active representative count," forcing Avon to halt global rollout and take a $100M–$125M writedown. ([source](https://www.informationweek.com/it-leadership/avon-pulls-plug-on-125-million-sap-project))

### `SALES-306` — phantom_impact_detection (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** NEVER rely on green telemetry health scores (high logins, many active users, low support tickets) as proof of renewal safety without neutral buyer interviews.
- **WHEN:** When forecasting enterprise renewals from product usage dashboards, NPS pulse surveys, and post-churn CRM dropdowns entered by account owners.
- **WHY:** Accounts that decide to churn often maintain automated or shallow usage while stopping support tickets altogether; CRM dropdowns misclassify stalled implementations and broken integrations as "budget," blinding retention teams until T-30 days.
- **PROOF:** Clozd / Reputation case study (2026): Reputation's highest-scoring "green" accounts (low tickets, high usage, many active users) canceled 30–60 days before renewal; 50+ neutral Clozd interviews revealed top-scoring accounts were already planning to leave. ([source](https://www.clozd.com/blog/understanding-customer-churn-and-retention-strategies))

### `SALES-127` — invoicing_and_scope_discipline (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** DO NOT omit delivered hours or extra labor from a client invoice as an unmentioned goodwill discount.
- **WHEN:** When invoicing time-and-materials or milestone delivery where actual hours worked exceed the initial estimate.
- **WHY:** Silently eating unbilled hours gives away margin without creating recorded reciprocity, anchors the buyer to an artificially low effort-to-cost baseline, and provides zero protection against aggressive rate-cut demands on the next invoice cycle.
- **PROOF:** Workplace.SE "Client wants to reduce hourly rate at the start of a new project" (+303 answer / +115 question): freelancer worked 53 hours, billed 43 without a contract, and the client immediately sought to cut the $20/hr rate in half. ([source](https://workplace.stackexchange.com/questions/95022/client-wants-to-reduce-hourly-rate-at-the-start-of-a-new-project))

### `SALES-131` — bait_and_switch_renegotiation (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT honor original pricing when a counterparty injects previously excluded senior deliverables into scope between signature and start.
- **WHEN:** During the interim after signing an agreement—especially before forfeiting existing revenue—when the buyer adds back excluded scope.
- **WHY:** By expanding the deliverable list after signature, the counterparty has already unilaterally reopened the contract; feeling obligated to honor your original price while they rewrite their side enables a deliberate bait-and-switch, particularly once your outside fallback has been terminated.
- **PROOF:** Workplace.SE "Accepted offer letter, position changed" (+168 answer / +94 question): weekly post-acceptance emails added back senior duties initially confirmed out-of-scope; answer flags this as counterparty-initiated renegotiation and "deliberate bait and switch tactics." ([source](https://workplace.stackexchange.com/questions/131279/accepted-offer-letter-position-changed))

### `SALES-228` — enterprise_sales_delivery_incentive_alignment (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** NEVER allow commissioned sales reps or account consultants to close deals or give away free scope without binding approval from the delivery team accountable for budget.
- **WHEN:** Scoping custom enterprise implementations across separate sales, delivery, and long-term consulting teams with divergent compensation structures.
- **WHY:** Sales reps are incentivized to close at any cost and account consultants give away free work to build relationships, leaving fixed-budget delivery teams trapped executing unprofitable or impossible commitments.
- **PROOF:** HN veteran johnward in "Enterprise Sales Guide: The Process of Selling Enterprise Software Demystified", detailing how commission-driven sales and relationship-driven consulting push unbudgeted free work onto delivery teams. ([source](https://news.ycombinator.com/item?id=9611668))

## 8. Retention, Churn, Expansion & Cash-Flow Scaling (`35` walls · `4` Diamond S3)
> **Target / Criterion:** NRR %, Logo Retention %, CAC Payback Months

### `SALES-094` — counterfactual_policy_evaluation (`DIAMOND-S3` · `CODE-PROVABLE:python_math_sim` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER rely on model-based counterfactual policy evaluation to certify learned assignment or targeting policies, even under randomized data and sample splitting.
- **WHEN:** When using a model estimated from historical data to evaluate counterfactual lift of a learned targeting, matching, or pricing policy against a baseline.
- **WHY:** Optimizing over an estimated outcome model triggers the winner's curse regardless of model calibration, well-specification, random historical treatment assignment, or sample splitting—producing ~60% spurious gains even when no policy can beat random assignment.
- **PROOF:** Winner's Curse Drives False Promises in Data-Driven Decisions (53 of 55 Management Science papers relied on this flawed method; a zero-effect calibrated matching simulation reported ~60% phantom gains). ([source](http://arxiv.org/abs/2602.08892v2))

### `SALES-301` — retention_benchmarks_and_valuation (`DIAMOND-S3` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT assume moving upmarket below $250k ACV cuts churn—or ignore low-logo-churn cohorts suffering high dollar contraction
- **WHEN:** A VC-backed vendor scales ACV from $15k toward $200k while celebrating low logo churn alongside shrinking seat counts or downgrades
- **WHY:** Growth-at-all-costs capital pulls marginal buyers into the base (depressing retention below bootstrapped peers), gross churn stays stubbornly at 9%-10% across every tier under $250k ACV, and low logo churn with high revenue contraction signals pervasive value decay that halves exit multiples
- **PROOF:** SaaS Capital's 2025 Retention Benchmarks (>1,000 B2B SaaS firms >$1M ARR, via Livmo 2026) found median GRR flat at 90%-91% from <$12k to $250k ACV before jumping to 95% >$250k, and equity-backed firms trailing bootstrapped peers (90%/101% vs 92%/104% GRR/NRR); Livmo documents 9x vs 4.5x ARR exits on 2% vs 8% churn at 25% growth ([source](https://livmo.com/blog/saas-churn-benchmarks-valuation/))

### `SALES-101` — llm_upgrade_budgeting (`DIAMOND-S3` · `CODE-PROVABLE:ml_eval_repro` · `STPA:OMITTED`)
- **DON'T:** DO NOT discard cached selection-panel scores to run a fresh half-budget audit when certifying whether a child update improves on a selected parent model.
- **WHEN:** When operating under a fixed decoding or verification budget to audit a follow-up prompt or checkpoint against a parent chosen on that validation panel.
- **WHY:** Because parent optimism from the winner's curse enters the child-minus-parent difference negatively, reusing cached parent scores naturally suppresses false upgrades; discarding them forfeits up to half the paired sample, degrading power on borderline updates and wasting budget on regressions.
- **PROOF:** When the Winner's Curse Protects: Exact Update Audits After LLM Model Selection (panel reuse supplies up to 2x paired samples, beats calibrated fresh audits on power-limited updates, and skips >70% budget on degrading updates). ([source](http://arxiv.org/abs/2611.41071v1))

### `SALES-299` — saas_unit_economics (`DIAMOND-S3` · `INFORMAL-ONLY` · `STPA:BAD-TIMING`)
- **DON'T:** DO NOT scale upfront CAC spend before proving <12-month payback expecting lower churn to rescue near-term cash—nor panic-cut S&M when growth widens burn
- **WHEN:** A sales-led SaaS firm accelerates rep hiring and sees monthly operating losses widen sharply right as bookings accelerate
- **WHY:** Because CAC is paid upfront while revenue trickles in monthly, faster bookings deepen the J-curve trough even under perfect execution; conversely, halving churn cannot rescue near-term liquidity because retention savings accrue late in customer life unless annual prepay is collected upfront
- **PROOF:** David Skok's SaaS Economics Part 2 (and SaaS Metrics 2.0 with NetSuite CFO Ron Gill) shows hiring 2 reps/month ($6k CAC vs $500/mo revenue) creates a $2.6M cash trough peaking at month 21 (32-mo payback), where halving churn doubles cumulative profit yet barely shrinks the early trough unlike 1-year advance payments ([source](https://www.forentrepreneurs.com/saas-economics-2/))

### `SALES-097` — post_selection_ab_inference (`SCAR-S2` · `CODE-PROVABLE:python_math_sim` · `STPA:OVERDONE`)
- **DON'T:** DO NOT apply blanket full-dimensional Bonferroni simultaneous confidence intervals across all tested variants when only a few contenders can realistically win.
- **WHEN:** When performing post-selection inference on the top-ranked offer or treatment among d tested variants where only a small subset has appreciable probability of winning.
- **WHY:** Blanket simultaneous corrections penalize for all d coordinates regardless of competition structure, inflating interval widths far beyond what effective multiplicity requires and obscuring genuine winning treatments.
- **PROOF:** Adapting to effective multiplicity in the winner's curse problem (multivariate Gaussian analysis proving Bonferroni over-widens CIs relative to Cumulative-Gap intervals at low effective multiplicity). ([source](http://arxiv.org/abs/2612.38403v1))

### `SALES-099` — low_power_experiment_launch (`SCAR-S2` · `CODE-PROVABLE:python_math_sim` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER use classical difference-in-means estimators or conventional confidence intervals to project lift for low-power A/B tests gated by a launch threshold.
- **WHEN:** When an experimentation pipeline uses the same A/B test data both to select winning treatments above a threshold and to estimate their launch effect.
- **WHY:** Post-selection bias scales with sampling variability and the selection threshold and inversely with true effect size, severely inflating difference-in-means estimates and invalidating standard confidence intervals in low-power regimes.
- **PROOF:** Breaking the Winner's Curse with Bayesian Hybrid Shrinkage (2025 analysis deriving winner's curse bias scaling with sampling variability, threshold, and inverse true effect size). ([source](http://arxiv.org/abs/2511.06318v1))

### `SALES-100` — ai_sales_agent_eval (`SCAR-S2` · `CODE-PROVABLE:python_math_sim` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT use normal-approximation significance tests to certify follow-up LLM prompt or model updates on paired validation items with within-item correlation.
- **WHEN:** When auditing whether a fine-tuned LLM, updated prompt, or sales-agent adaptation improves over an incumbent selected from a single finite validation pass.
- **WHY:** Within-item candidate correlation and selection dependence violate normal-approximation assumptions, causing Type-I error inflation that lets forgetting and overfitting regressions pass upgrade certification unless checked by an exact conditional one-sided McNemar gate.
- **PROOF:** When the Winner's Curse Protects: Exact Update Audits After LLM Model Selection (across 224 Qwen3-8B and Mistral-7B cohorts, normal tests exhibit Type-I inflation eliminated by exact conditional McNemar gating). ([source](http://arxiv.org/abs/2611.41071v1))

### `SALES-105` — personalized_offer_targeting (`SCAR-S2` · `CODE-PROVABLE:python_math_sim` · `STPA:OMITTED`)
- **DON'T:** NEVER optimize personalized customer targeting policies solely for maximum estimated objective value without accounting for downstream significance testing.
- **WHEN:** When learning covariate-based treatment or offer-assignment policies expected to beat an incumbent policy in downstream statistical policy evaluation.
- **WHY:** Standard policy optimization overfits to positive prediction errors in individual uplift estimates rather than genuine treatment improvements, causing predicted gains to collapse and fail significance tests against the incumbent during downstream test-set evaluation.
- **PROOF:** Beating the Winner's Curse via Inference-Aware Policy Optimization (demonstrates naive policy learning exploits prediction errors that fail downstream evaluation, deriving a Pareto frontier for inference-aware optimization). ([source](http://arxiv.org/abs/2510.18161v3))

### `SALES-107` — distributor_implied_good_faith (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER assume defeating antitrust and express contract-breach claims shields supplier conduct under a jobber franchise agreement.
- **WHEN:** When a supplier competes for or interferes around a customer relationship of a distributor operating under a Jobber Franchise Agreement.
- **WHY:** Even where a supplier prevails on Robinson-Patman Act, Sherman Act § 2 attempted monopolization, tortious interference, and express breach-of-contract claims, an appellate court can still find a breach of the implied obligation of good faith and fair dealing and remand for damages.
- **PROOF:** Conoco Inc. v. Inman Oil Company, Inc. and Ronald C. Inman, 774 F.2d 895 (8th Cir. 1985) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-110` — buying_coop_member_expulsion (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** NEVER expel a member from a wholesale buying cooperative without procedural challenge rights when rebates lower members' net prices.
- **WHEN:** When a retail purchasing cooperative charges identical invoice prices to members and nonmembers but distributes annual profits as percentage purchase rebates and warehousing access.
- **WHY:** Because year-end profit rebates give cooperative members an effectively much lower net wholesale price than nonmembers, summarily expelling a member without procedural safeguards invites Sherman Act § 1 concerted-refusal-to-deal and per se antitrust challenges.
- **PROOF:** Northwest Wholesale Stationers, Inc. v. Pacific Stationery & Printing Co., 472 U.S. 284 (1985) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-113` — dealer_program_class_certification (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER assume dispersed dealers challenging a manufacturer-wide incentive program can sustain a nationwide Rule 23 class action.
- **WHEN:** When franchise dealers challenge an OEM certification or incentive program (such as Ford's Blue Oval Program) under Robinson-Patman, ADDCA, state franchise, and contract law.
- **WHY:** Even after curing an initial dismissal for lack of standing with a revised complaint, multi-state dealer challenges to OEM incentive programs fail Rule 23 class-certification prerequisites, forcing appellate vacatur and class decertification.
- **PROOF:** Danvers Motor Co., Inc. v. Ford Motor Co., 543 F.3d 141 (3d Cir. 2008) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-116` — dual_distribution_tying_jnov (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT rely on a jury tying verdict obtained after the judge expressed doubt on directed verdict and submitted the case solely to record damages.
- **WHEN:** When a terminated distributor sues a dual-distributing manufacturer (such as an industrial gas maker selling direct to large accounts and through distributors) for tying other products to a core good.
- **WHY:** A trial judge who doubts plaintiff sustained its antitrust burden can deny a directed verdict solely so the jury affixes a damage figure ($1,139,799 trebled) and then erase the entire verdict on judgment N.O.V. for insufficient evidence.
- **PROOF:** Airweld, Inc. v. Airco, Inc., 576 F.Supp. 676 (D. Or. 1983) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SALES-270` — onprem_to_cloud_acv_cannibalization (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT expect cloud consumption migrations of existing on-premise accounts to preserve near-term ACV, cRPO, and NRR growth rates.
- **WHEN:** Hybrid infrastructure vendors migrating legacy upfront-licensed enterprise customers onto pay-as-you-go cloud consumption tiers.
- **WHY:** On-premise term licenses capture large multi-year upfront bookings and immediate license revenue, whereas cloud tiers start with small pay-as-you-go pilots; migrating existing accounts creates an immediate headline ACV and cRPO contraction air pocket.
- **PROOF:** Confluent's 2023–2024 SEC filings disclosed that shifting customers from upfront Confluent Platform licenses to consumption-based Confluent Cloud lowered initial contract sizes, pressured cRPO growth, tempered NRR, and required sales comp redesigns. ([source](https://www.sec.gov/Archives/edgar/data/1699838/000095017025022369/cflt-20241231.htm))

### `SALES-277` — ach_membership_billing_rails (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT default low-ticket ($10-$30/month) recurring gym or club memberships onto credit/debit card rails instead of direct ACH bank drafts.
- **WHEN:** Collecting high-volume, low-ARPU recurring monthly fitness dues where card-expiration churn and 2%-3.2% interchange erode contribution margin.
- **WHY:** Credit cards expire every 3-5 years or get reissued for fraud, triggering involuntary churn on passive non-attending members, whereas checking routing/account numbers rarely change—making ACH direct debit essential to preserve passive retention and margin.
- **PROOF:** Planet Fitness's Form 10-K SEC filing discloses that ~87% of membership fee payments across corporate and franchise locations are collected via ACH direct debit to reduce expiration churn, chargebacks, and processing fees. ([source](https://www.sec.gov/Archives/edgar/data/1637207/000163720726000011/plnt-20251231.htm))

### `SALES-287` — win_loss_forensics (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** DO NOT base pricing, roadmap, or sales coaching changes on rep-entered CRM closed-lost dropdown reasons without buyer-verified interviews.
- **WHEN:** Conducting quarterly revenue postmortems or diagnosing why enterprise win rates dropped across a GTM organization.
- **WHY:** Account executives use "Price" or "Missing Feature" as face-saving, frictionless CRM defaults that hide political losses, missing executive sponsorship, or unaddressed procurement friction; acting on corrupted CRM telemetry triggers margin-destroying price cuts instead of fixing qualification.
- **PROOF:** Clozd's State of Win-Loss Analysis benchmark reports (in partnership with Pragmatic Institute and The Alliance) found CRM closed-lost reasons entered by sales reps are inaccurate or misleading up to 85% of the time when audited against post-decision buyer interviews, routinely masking weak ROI alignment or unengaged economic buyers as "price". ([source](https://cdn.prod.website-files.com/602c29edc35660e6c913f956/684b2895de62b3c3967066e9_2025%20State%20of%20Win-Loss%20Analysis%20Report.pdf))

### `SALES-293` — compensation_and_quotas (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** DO NOT attach step-function commission accelerators or lump-sum bonuses to fixed 90-day calendar resets without trailing demand baselines
- **WHEN:** Close volume and average discount depth surge in the final 10 days of a quarter while Week 1-3 opening pipeline collapses
- **WHY:** Non-linear quota jumps make closing on day 89 worth far more to the rep than closing the identical deal on day 91, turning sellers into calendar arbitrageurs who slash prices to pull future demand backward, starve the next quarter, and create undisclosed channel-stuffing exposure
- **PROOF:** Paul Oyer (1998, Quarterly Journal of Economics) established fiscal-year-end sales spikes tied to price movements; HP Inc. paid a $6M SEC civil penalty in September 2020 (File No. 3-20112) under Item 303 of Reg S-K after undisclosed quarter-end discounting pulled supplies forward and unwinding channel inventory cut Q3-Q4 2016 net revenue by ~$450M ([source](https://manishkumarsingh.com/insights/why-quotas-push-discounts-to-quarter-end/))

### `SALES-294` — compensation_and_spiffs (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** NEVER launch per-deal or tier-crossing sales SPIFFs without explicit gross-margin floors and zero-discount eligibility gates
- **WHEN:** Sales leadership deploys an end-of-month cash bounty to push reps over an attainment tier without price-integrity locks
- **WHY:** A rep one deal shy of an incentive cliff rationally concedes a price discount larger than the incremental profit or shifts a Tuesday close to Thursday at 15% off, pocketing the bonus while destroying net gross profit on revenue that did not grow
- **PROOF:** Ian Larkin (2014, Journal of Labor Economics) studied an enterprise software vendor with accelerating quotas and found timing-and-discount gaming cost 6%-8% of total revenue; Dialboard (2026) models how a $100 SPIFF plus $500 tier bonus induces a 15% ($360) concession on a $2,400 60%-margin deal ([source](https://getdialboard.com/blog/spiff-program-ideas-sales-floor))

### `SALES-302` — enterprise_procurement_and_renewals (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:BAD-TIMING`)
- **DON'T:** DO NOT rely on 30-day renewal calendar alerts to manage enterprise SaaS cancellations or seat-reduction notices
- **WHEN:** Procurement or IT ops initiates vendor utilization and renewal negotiations 30 days prior to contract anniversary date
- **WHY:** Over half of enterprise B2B SaaS vendors enforce 45-to-90+ day written cancellation windows, silently triggering automatic full-term lock-ins and losing all buyer leverage before internal renewal reviews even begin
- **PROOF:** TrackDealSignal's 2026/2027 empirical audit of 225 B2B SaaS contracts (Zenodo DOI 10.5281/zenodo.25711518) found a 47.5-day mean advance notice cutoff, with 55.6% (125/225) locking buyers in >30 days early and 53.3% (120/225) requiring 60-90+ days written notice (Finance & Ops 51.6d avg; enterprise suites like Workday, ServiceNow, Coupa, NetSuite at 90d) ([source](https://www.trackdealsignal.com/reports/2027-saas-auto-renewal-benchmark))

### `SALES-330` — b2b_agency_retention (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** DO NOT sell standalone executive social ghostwriting on short-term retainers without 12-month contracts and broader pipeline attribution.
- **WHEN:** Scaling a B2B content or ghostwriting agency where organic brand equity takes 6+ months to translate into revenue pipeline.
- **WHY:** Clients view standalone social ghostwriting as a disposable personal luxury when direct attribution is unclear within 60-90 days, spiking early churn and breaking agency unit economics.
- **PROOF:** Alex Lieberman (Storyarb, mid-7-figure agency) found pure executive ghostwriting suffered unsustainable churn ("no way to hit our long-term vision with the amount of churn we had"), forcing a pivot to connected B2B content pipelines with 12-month commitments. ([source](https://www.youtube.com/watch?v=nzVcbrLl9VU))

### `SALES-337` — saas_retention_economics (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** NEVER project flat-line compounding MRR for a self-serve blogger or creator automation tool without modeling a ~10% monthly churn replacement treadmill.
- **WHEN:** When forecasting revenue, CAC payback, and subscriber targets for a $39-$49/month self-serve content-automation SaaS.
- **WHY:** At ~10% monthly churn, a 400-subscriber base loses roughly 40 paying customers every single month; without acquiring at least one new paying user daily just to tread water, MRR stalls or shrinks rapidly.
- **PROOF:** Nic (Blog to Pin, Starter Story) showed his live Stripe dashboard at $16K+ MRR and 400+ subscribers after 2 years, revealing a persistent ~10% monthly churn rate at $39-$49/month that required roughly 1 new customer/day to maintain steady compounding. ([source](https://www.youtube.com/watch?v=hYF4fQYlrso))

### `SALES-041` — enterprise_channel_sales (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** Do not prioritize end-user feature requests over the operational and selling needs of your distribution channel partner when selling through a channel.
- **WHEN:** Operating an enterprise B2B go-to-market where sales depend on an intermediary channel or reseller rather than purely direct end-user adoption.
- **WHY:** In a channel-led architecture, the channel partner—not the end user—is your actual customer and gatekeeper; if the channel's structural needs go unmet, the channel will not sell the product regardless of how many end-user features you build.
- **PROOF:** Comment by [gumby] in HN thread 'Ask HN: Important nonobvious startup/business lessons you've learned?'. ([source](https://news.ycombinator.com/item?id=31312820))

### `SALES-067` — SaaS growth levers & monetization (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OVERDONE`)
- **DON'T:** Do NOT allocate almost all growth effort to customer acquisition ('more logos') while avoiding pricing optimization out of fear of losing existing customers.
- **WHEN:** Scaling a SaaS startup and choosing where to invest marginal engineering, product, and go-to-market resources among acquisition, retention, and monetization.
- **WHY:** Pricing has roughly double the leverage of retention and far higher leverage than acquisition per unit of effort; starving pricing leaves the highest-return growth multiplier untouched and forces overspending on acquisition with unoptimized unit economics.
- **PROOF:** Kevin Hale, 'Startup Pricing 101 (Part 1)'—cites a survey of 500+ SaaS companies showing 1% extra effort yields ~3.32% return on acquisition and ~6.7% on retention, while pricing optimization produces the largest return. ([source](https://www.youtube.com/watch?v=jwXlo9gy_k4))

### `SALES-073` — strategic-licensing-ma (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT rely on an internal "firewall" promise to retain competing enterprise licensees when a major downstream customer acquires a neutral upstream platform or IP licensor.
- **WHEN:** An upstream horizontal IP or infrastructure vendor serving competing downstream ecosystems is sold to one of its major customers.
- **WHY:** Internal firewalls lack credible third-party enforcement, leaving the acquirer structurally incentivized to steer the roadmap toward its own wider business; rival licensees immediately hedge by funding competing open/alternative ecosystems while regulators scrutinize the vertical foreclosure risk.
- **PROOF:** HN analysis (klelatti, awalton) on Arm's proposed sale to Nvidia, warning that rival core builders immediately view RISC-V/SiFive hedging as prudent and UK government intervention becomes likely. ([source](https://news.ycombinator.com/item?id=24173539))

### `SALES-098` — ab_test_shrinkage (`SCAR-S2` · `CODE-PROVABLE:python_math_sim` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT apply uniform empirical Bayes shrinkage across all experiments when debiasing launch-selected A/B test lifts in heterogeneous test portfolios.
- **WHEN:** When correcting selection bias across high-throughput A/B experimentation platforms whose tests vary in variance, sample characteristics, and underlying priors.
- **WHY:** Uniform shrinkage ignores experiment-specific features and breaks down under prior misspecification, yielding worse bias reduction and miscalibrated interval coverage than local experiment-specific shrinkage factors.
- **PROOF:** Breaking the Winner's Curse with Bayesian Hybrid Shrinkage (simulations and real-world evaluations at Meta Platforms showing uniform EB fails under prior misspecification vs local shrinkage). ([source](http://arxiv.org/abs/2603.12867v1))

### `SALES-213` — saas_customer_grandfathering (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OVERDONE`)
- **DON'T:** DO NOT permanently exempt existing SaaS customers from annual price increases when you are actively expanding the product's value.
- **WHEN:** When executing annual SaaS price increases on a subscription base that includes legacy or long-tenured accounts.
- **WHY:** Freezing rates for current customers denies you the compounding expansion revenue needed to invest in making the product more robust for them, capping long-term ARR growth and valuation.
- **PROOF:** Matt Wolach citing Patrick Campbell (ProfitWell) in "SaaS Pricing Mistakes" (part 3) that annual price increases should include current customers already on the platform. ([source](https://www.youtube.com/watch?v=NR0A2Fg9S9Y))

### `SALES-215` — saas_brand_architecture (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER change your company name or split your product suite across two separate brand names mid-flight.
- **WHEN:** When expanding a B2B SaaS business from an initial wedge product into a broader multi-product revenue platform.
- **WHY:** Launching a second brand alongside the original name (such as running ProfitWell alongside Price Intelligently) creates persistent market confusion over what the company is and forces constant re-explanation.
- **PROOF:** Patrick Campbell in Wynter ("How Patrick Campbell plans to take Profitwell to $100 million+"): "never change your name that's my most prescient advice I can give you" after running both Price Intelligently and ProfitWell. ([source](https://www.youtube.com/watch?v=iiN2cMHYxo4))

### `SALES-217` — saas_growth_lever_allocation (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT rely on customer acquisition as your primary SaaS growth lever at the expense of monetization optimization and unit economics.
- **WHEN:** When scaling a revenue-stage SaaS company (>$500k ARR), especially when VC funding tightens and capital efficiency matters.
- **WHY:** Over-indexing on acquisition drives severe growth inefficiency across the organization and leaves substantial convertible customers and revenue uncaptured on the table compared to balanced monetization.
- **PROOF:** Patrick Campbell (Traction keynote, drawing on ProfitWell/Price Intelligently data across ~1,000 SaaS companies, ~20% of >$500k ARR SaaS firms) warning against acquisition-first growth over monetization. ([source](https://www.youtube.com/watch?v=ysQSYBJgx78))

### `SALES-278` — eft_dunning_retry_logic (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:BAD-TIMING`)
- **DON'T:** NEVER auto-cancel or immediately lock out gym members on a first ACH insufficient-funds (NSF) bounce without payday-aligned dunning retries.
- **WHEN:** Managing recurring EFT/ACH gym billing where 7%-15% of monthly subscription drafts experience initial friction or temporary NSF declines.
- **WHY:** ACH NSF failures cluster around pre-payday liquidity troughs at the start of the month; treating an initial NSF bounce as permanent termination forfeits high-LTV recurring dues that clear automatically on payday-timed retries.
- **PROOF:** Fitness payment-processing benchmarks report 7%-15% initial recurring billing friction across monthly drafts, requiring strategic post-payday dunning retries rather than immediate cancellation to retain recurring revenue. ([source](https://www.unisonpayment.com/blog/gym-recurring-membership-payments))

### `SALES-282` — platform_eol_expansion_evaporation (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** NEVER project linear renewal decay after a host announces an on-prem End-of-Life without modeling immediate seat-expansion evaporation
- **WHEN:** Forecasting net revenue retention (NRR) or SaaS multiples during a host platform's multi-year on-prem sunset
- **WHY:** Existing enterprises keep renewing legacy instances while planning migrations, masking the fact that net-new seat expansions freeze to zero immediately, starving NRR long before the final EOL date arrives.
- **PROOF:** Empirical Marketplace transaction data from Redmoon Software (pulled Oct 16, 2026) following Atlassian's Sept 2025 Data Center EOL announcement and March 30, 2026 new-customer cutoff shows Data Center renewals fell 21% ($96,015 to $75,751 in Apr–Sep 2026 vs 2025), whereas Data Center seat-tier upgrades collapsed 98.9% ($19,169 to $206) almost immediately. ([source](https://paulclark10x.com/numbers/))

### `SALES-286` — auto_renewal_evergreen (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT assume state automatic-renewal statutes protect B2B buyers outside NY/WI or treat an informal email to an account rep as valid non-renewal notice
- **WHEN:** Managing enterprise SaaS renewal calendars and termination notices under multi-state B2B agreements (e.g., Florida, California)
- **WHY:** Consumer ARLs such as Fla. Stat. § 501.165 exclude business entities; missing a Day -90 opt-out window or emailing a sales rep when the notice clause mandates certified mail to a named officer triggers a binding rollover on Day 0—and potentially uncapped "then-current rate" renewal pricing without a fresh signature.
- **PROOF:** MB Law Group analysis documents how Fla. Stat. § 501.165 expressly excludes business entities entering contracts for business activities, while NGE notes only narrow B2B statutes (such as NY GOL § 5-903 and Wis. Stat. § 134.49 for business equipment) override strict contractual evergreen notice clocks. ([source](https://www.mblaw.group/blog/the-midnight-renewal-anatomy-of-a-contract-that-rolled-over-without-anyone-noticing))

### `SALES-297` — compensation_and_metrics (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** NEVER compensate SaaS sales reps or rank deal value on Total Contract Bookings (TCV) instead of Committed Monthly Recurring Revenue (CMRR)
- **WHEN:** AEs offer deep monthly rate cuts in exchange for 2-to-3-year commitments to inflate total Bookings against quota
- **WHY:** Bookings-based comp values total contract sum over recurring run-rate, actively paying reps to trade down monthly recurring revenue for multi-year duration even though high-MRR annual accounts compound to 2x the revenue over the same horizon
- **PROOF:** Bessemer Venture Partners' Top 10 Laws for Being "SaaS-y" (Law #1, Fall 2008) shows Bookings ranks a 3-year $5,000/mo deal ($180k) above a 1-year $10,000/mo deal ($120k), even though at >90% renewal rates the $10k/mo account generates $360k over three years, and notes failed SaaS deployments cancel unlike legacy "shelf-ware" ([source](https://www.ueinvestors.com/wp-content/uploads/2012/05/Bessemers_Top_10_Laws_for_Being_SaaS-y.pdf))

### `SALES-298` — quota_timing_and_revenue_recognition (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:BAD-TIMING`)
- **DON'T:** DO NOT treat missed Q1 or Month-1 recurring bookings as recoverable via Q4 closing heroics under flat annual quotas
- **WHEN:** Sales leadership tolerates slow early-year ramp assuming veteran reps will close enough late-year deals to hit the annual plan
- **WHY:** Unlike perpetual software where a late-December license deal recovers full-year revenue, a missed SaaS subscription month is permanently unrecoverable—making a dollar of new CMRR closed in Month 1 worth 12x as much in current-year GAAP revenue as a dollar closed in Month 12
- **PROOF:** Bessemer Venture Partners (Law #3, Fall 2008) models the "Rule of 78s": closing $10k new CMRR per month yields 78 cumulative revenue months ($780k Year-1, $1.44M Year-2 "Rule of 144"), so missing just January's $10k deal permanently erases $120k (15.4%) of Year-1 recognized revenue ([source](https://www.ueinvestors.com/wp-content/uploads/2012/05/Bessemers_Top_10_Laws_for_Being_SaaS-y.pdf))

### `SALES-300` — cohort_economics_and_segmentation (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT trust blended company-wide LTV:CAC ratios from early cohorts or deploy one uniform retention playbook across mixed ACV segments
- **WHEN:** Founders extrapolate high LTV:CAC from ~100 early logos or pour Customer Success headcount into high-churn micro-SMB accounts
- **WHY:** At 100 customers, 3% monthly churn hides inside 3 easily replaced logos, but at 10,000 customers it becomes a 300-logo monthly treadmill; meanwhile blended LTV:CAC obscures low-ACV segments whose natural churn caps lifetime value, making CAC reduction—not CS spend—the only viable lever
- **PROOF:** David Skok's SaaS Metrics 2.0 documents HubSpot's 2011-2012 cohort split (VP Brad Coffey): cutting MRR churn from 3.5% to 1.5% worked in SMB via product/price changes, whereas VSB (Very Small Business) had structurally high churn and required lowering CAC via frictionless channel sales; at 100 logos, 3% monthly churn loses just 3 customers ([source](https://www.forentrepreneurs.com/saas-metrics-2/))

### `SALES-319` — portfolio_and_seasonality (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:OMITTED`)
- **DON'T:** DO NOT anchor an entire consumer app business to a single seasonal sport or calendar-bound niche without counter-seasonal expansion.
- **WHEN:** When building a consumer utility app whose audience demand concentrates inside a narrow annual competition or activity window.
- **WHY:** Acquisition efficiency and active retention drop sharply during the offseason, causing MRR and ad scalability to stall for months despite strong in-season product-market fit.
- **PROOF:** George Lampropoulos saw Wrestle.ai peak sharply during the Nov–Feb wrestling season and cap around $40K/mo via influencer DMs, forcing him to replicate the app architecture into boxing and fitness on offset calendars to reach ~$120K/mo. ([source](https://www.youtube.com/watch?v=E_z1t_Iw9jM))

### `SALES-139` — manager_authority_misread (`SCAR-S2` · `INFORMAL-ONLY` · `STPA:WRONG-REGIME`)
- **DON'T:** DO NOT rely on a likable, newly certified manager's goodwill to save your role once she initiates her first formal PIP without understanding your technical workflow.
- **WHEN:** When reporting to a friendly, newly certified first-time manager (e.g., a new PM lacking domain depth) who places you on a PIP.
- **WHY:** Personal warmth from an inexperienced manager creates false security; because she lacks the technical fluency to recalibrate role fit informally and is managing her first PIP inside standard HR guardrails, her helpfulness cannot override the formal termination trajectory already in motion.
- **PROOF:** Workplace.SE Q#81228 (+81): employee trusted a 'very reasonable' newly certified PM who had 'no idea how programmers work' and had never managed a team or PIP before, yet still faced an HR-driven pre-termination PIP. ([source](https://workplace.stackexchange.com/questions/81228/im-on-a-pip-but-really-need-this-job-should-i-ask-for-a-lower-salary))
