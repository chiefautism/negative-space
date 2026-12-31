# Product Design, UX & Human Factors (`74` distilled walls · `6` Diamond S3)

> Dark patterns, feature creep, mode errors, alarm fatigue & onboarding traps  
> Pillar: [Business, Finance, Sales & Law](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (3)

### `UX-001` — dark-patterns (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely solely on self-reported UI selection prompts without systemic penalties, constraints, or counter-incentives when users choose between free and paid tiers on an unmonitored resource.
- **WHEN:** Self-service touchscreens or interfaces gating asymmetric pricing (e.g., free 'garden waste' vs. per-kilo paid waste disposal) where inspecting every transaction is prevented by cost, staffing, or legal constraints.
- **WHY:** The interaction forms a tragedy-of-the-commons incentive game where rational users misclassify paid cargo as free to avoid per-kilo fees; UI wording alone cannot prevent defection without external mechanisms such as payment-card tracking for repeat free-tier inspections or paid-tier lottery incentives.
- **PROOF:** 169-upvoted UX StackExchange behavioral design analysis modeling municipal waste-facility entry kiosks as a constrained commons problem. ([source](https://ux.stackexchange.com/a/82433))

### `UX-002` — packaging_allergen_clarity (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do not treat the front-of-pack product title ("Flour Tortillas") as a substitute for explicit "wheat" allergen disclosure in the back-of-pack ingredient declaration.
- **WHEN:** Designing retail packaging for everyday staple foods packaged in flexible bags where colloquial product names seem self-evident.
- **WHY:** Allergic shoppers rely on standardized ingredient and "Contains" panels to verify safety—especially given widespread gluten-free and alternative-flour tortillas—so omitting "wheat" from the ingredient block breaks the consumer safety lookup path regardless of the front title.
- **PROOF:** FDA Food Recall H-0231-2027 (Class II): Even though the retail package was named "Tortilleria Salazar Flour Tortillas" (24 oz flexible plastic bag, UPC 7 503007 867025), Salazar Tortilleria, LLC had to recall it because the ingredient statement omitted "wheat." ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=H-0231-2027))

### `UX-103` — unversioned_platform_surface_breakage (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT assume platform UI bridges, pixel APIs, or OAuth endpoints carry the same deprecation overlap guarantees as core REST/GraphQL APIs
- **WHEN:** Architecting embedded storefront widgets, checkout pixels, or auth flows on host marketplace surfaces
- **WHY:** Breaking mutations to unversioned host surfaces ship without release-candidate staging windows or 9-month deprecation clocks, causing silent frontend or tracking outages across all merchant storefronts simultaneously.
- **PROOF:** Shopify's API Versioning specification guarantees 12-month support and 9-month overlap only for versioned GraphQL/Function/Polaris APIs, explicitly classifying Ajax API, App Home, App Bridge APIs, Catalog API, Customer Privacy API, Liquid, OAuth endpoints (including AccessScope), Shop Minis, Shop Pay Wallet, Storefront Web Components, and Web Pixels API as unversioned surfaces that "might change at any time." ([source](https://shopify.dev/docs/api/usage/versioning))

## Tier A — Empirical Failure Modes & Postmortems (49)

### `UX-070` — disabled_submit_button_validation (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER disable a multi-field form's Continue/Submit button until validation passes unless the form is tiny and shows live per-rule visual checkmarks as the user types.
- **WHEN:** Multi-field forms using inline validation where untouched required fields do not yet display error messages.
- **WHY:** Because un-interacted fields display no error indicators, disabling the Continue button strands users on an unresponsive control with no hint as to what is missing or invalid; disabled submit gates only succeed on minimal single-purpose screens (like password creation) with live checklist feedback.
- **PROOF:** Usability testing observation and Nielsen's "Visibility of System Status" heuristic cited in ux.stackexchange.com/questions/73728 (+75/+111 votes). ([source](https://ux.stackexchange.com/questions/73728/should-form-continue-button-be-disabled-if-validation-is-incomplete))

### `UX-024` — navigation (`DIAMOND-S3` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT immediately collapse a hover-triggered dropdown or mega-menu the instant the cursor leaves the parent trigger area without a directional aiming corridor.
- **WHEN:** Hover-activated top-bar navigation menus and cascading mega-menus where submenu links extend diagonally or laterally from the parent trigger.
- **WHY:** A straight-line cursor path from the parent trigger button toward deeper submenu links crosses outside the trigger box or over adjacent regions, instantaneously hiding the open submenu before the pointer reaches the target item.
- **PROOF:** 298-upvoted UX StackExchange analysis documenting Bloomberg's collapsing 'Opinion' hover menu versus Amazon's triangular directional menu aiming geometry. ([source](https://ux.stackexchange.com/a/110935))

### `UX-102` — renewal_receipt_churn_trigger (`DIAMOND-S3` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT send automated "payment successful" receipts on every low-ticket consumer subscription renewal cycle unless legally mandated
- **WHEN:** Auto-renewing B2C media, utility, or app subscriptions operating on habitual passive retention rather than high-touch B2B invoicing
- **WHY:** Every monthly renewal receipt acts as an unprompted price-salience nudge that forces subscribers to re-evaluate usage against recurring cost, converting passive continuation into active voluntary churn.
- **PROOF:** Redux Payments audit notes that Netflix, Amazon Prime, and Disney+ disabled per-renewal "payment successful" emails after observing they spiked voluntary cancellations (e.g., turning off Stripe's "Successful payments" customer email setting). ([source](https://www.reduxpayments.com/blog/involuntary-churn-guide))

### `UX-010` — exploratory_reporting_design (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do not hardcode single-metric time-series charts (such as fixed Conversion Rate over time) when designing reports intended for knowledge discovery.
- **WHEN:** Building user-facing analytical views meant to support exploratory root-cause or knowledge discovery rather than a single static status readout.
- **WHY:** Hardcoding one metric against time locks users into passive observation of 'what' happened; unless the chart is parameterized to plot a user-selectable Primary Metric against a user-selectable Primary Dimension, users cannot flexibly slice drivers for discovery.
- **PROOF:** Comment by [ruimedon] in HN thread 'Ask HN: Lessons learned from implementing user-facing analytics / dashboards?'. ([source](https://news.ycombinator.com/item?id=37687798))

### `UX-019` — founder_problem_extrapolation_bias (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do not build an automated developer-screening product extrapolated from FAANG-scale hiring volume (thousands of resumes per posting) expecting broad market adoption.
- **WHEN:** Founding a recruiting SaaS product (HackerRank/LeetCode style) based on Big Tech engineering management experience filtering thousands of inbound applicants per role.
- **WHY:** Roughly 99% of companies suffer from a candidate sourcing shortage (too few applicants) rather than a resume-screening surplus, making pure screening-automation tools practically useless to almost the entire market outside hyper-volume employers.
- **PROOF:** Comment by [itslennysfault] in HN thread 'Ask HN: Was any Starfighter postmortem ever published?' describing a failed recruiting-tech startup modeled on an ex-Amazon manager's resume-screening pain. ([source](https://news.ycombinator.com/item?id=37985450))

### `UX-021` — multiplayer product loops (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT design a consumer product strictly as a single-player workflow when group coordination or peer-to-peer utility can be built into the core experience.
- **WHEN:** Architecting core user journeys for consumer fintech, social, or utility products seeking durable organic acquisition.
- **WHY:** Single-player journeys generate zero structural pull on non-users, whereas multiplayer features create social adoption loops and network effects that compound every day for the life of the company instead of expiring like daily ad spend.
- **PROOF:** Former Monzo & Grouper operator, YC Startup School 'Consumer Startup Metrics (Part 2)'—shows how Monzo's intra-bank transfers, joint accounts, and holiday expense pots converted 6–7 person friend groups from 3 initial users. ([source](https://www.youtube.com/watch?v=fdD4y4Civp4))

### `UX-025` — navigation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely solely on the browser's Back button as the only navigation path back to a parent list or previous view.
- **WHEN:** Web applications and e-commerce detail pages that users can open in a new tab or directly from a bookmark.
- **WHY:** A page spawned in a new tab or from a bookmark has no prior browser Back history stack at all, leaving users unable to reach the parent list unless an explicit contextual return link (e.g., 'Go back to Your Results') exists on the page.
- **PROOF:** 89-upvoted UX StackExchange answer explaining how new-tab and bookmark entry points lack browser Back history. ([source](https://ux.stackexchange.com/a/74336))

### `UX-026` — navigation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT allow AJAX or client-side state updates to break deterministic browser Back-button behavior.
- **WHEN:** AJAX-heavy web applications where users navigate between list views, filters, and detail screens.
- **WHY:** When client-side state desynchronizes from browser history, pressing Back fails to produce the anticipated effect, conditioning users to distrust and fear using the browser Back button.
- **PROOF:** 89-upvoted UX StackExchange answer observing that inconsistent AJAX Back-button state makes users afraid to press browser Back. ([source](https://ux.stackexchange.com/a/74336))

### `UX-027` — os_navigation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT remove established software shutdown UI cues (such as the desktop Start button) in favor of relying on a physical power button without clear on-screen guidance.
- **WHEN:** When redesigning a desktop operating system for cross-device minimalism where users hold an entrenched convention that power-on is physical and power-off is a software action.
- **WHY:** Entrenched platform mental models lead users to treat the physical power switch as an unsafe hard cutoff; removing software shutdown clues eliminates discoverability and strands users on first use despite hardware simplicity.
- **PROOF:** Windows 8 removed the desktop Start button to mirror tablet/phone physical power buttons, leaving desktop users with no visible clues to shut down because users mistakenly feared tapping the physical button would trigger a destructive hard power-off (which only occurs on hold). ([source](https://ux.stackexchange.com/a/25690))

### `UX-028` — platform_distribution_risk (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do not launch an event-bound mobile app whose commercial window lasts only days or weeks on a gated platform without a large review-delay buffer or post-event utility.
- **WHEN:** Building a time-boxed consumer app tied to a fixed calendar deadline (e.g., an election polling iPhone app targeting a 15-day pre-election launch window) under third-party app store review.
- **WHY:** App store gatekeepers can delay approval until the eve of the event, compressing a 15-day acquisition window into hours (e.g., 500 users in 5 hours) before the event concludes and user interest drops to zero.
- **PROOF:** Ask HN thread "Tell me about your failed startup." (id=2088330), comment by [navdeep] on the "Obama McCain Polls" iPhone app delayed by Apple review until election eve. ([source](https://news.ycombinator.com/item?id=2088330))

### `UX-034` — self_serve_analytics_ux (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do not ship self-serve analytics reports without embedding metric definitions, caveats, annotations, and explanatory narrative directly inside the report view.
- **WHEN:** Operating self-serve reporting infrastructure for hundreds of non-analyst stakeholders who must make operational decisions from the displayed numbers.
- **WHY:** Without inline context, definitions, and caveats directly inside the report, users lose trust in what the data shows, hesitate nervously when making decisions, flood the data team with clarification questions, and stop engaging with the reports.
- **PROOF:** Comment by [hughess] in HN thread 'Ask HN: Lessons learned from implementing user-facing analytics / dashboards?' drawing on 5 years leading a data team serving hundreds of users. ([source](https://news.ycombinator.com/item?id=37687798))

### `UX-037` — two_sided_marketplace_cold_start (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do not open a two-sided labor marketplace to cross-venue shift picking on day one before acquiring dense single-player employer supply.
- **WHEN:** Launching a hospitality shift marketplace (liveworks.app) trying to attract gig workers to pick up shifts across arbitrary restaurants with zero initial liquidity.
- **WHY:** The demand side (workers) will not join or engage without substantial supply (restaurants posting shifts), forcing a cold-start failure unless supply is staged first (e.g., onboarding restaurants for free, processing their internal staff payroll, and only then opening cross-venue shifts).
- **PROOF:** Postmortem by [munib_ca] on liveworks.app in HN thread 'Ask HN: Show your failed projects and share a lesson you learned'. ([source](https://news.ycombinator.com/item?id=29673707))

### `UX-064` — payment_form_card_type_selector (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER require users to manually pick their credit card brand (Visa, MasterCard) via buttons or dropdowns on a payment form when BIN prefixes already identify it.
- **WHEN:** Online credit card checkout forms unless locked into a legacy Payment Service Provider (PSP) or Internet Merchant Account (IMA) template that mandates it.
- **WHY:** Leading digits (4 for Visa, 5 for MasterCard) deterministically identify the card network; forcing an extra manual selection adds redundant clicks and friction at checkout, increasing payment abandonment instead of confirming the detected brand inline as the user types.
- **PROOF:** ux.stackexchange.com/questions/51346 (+508 votes), citing Designmodo's "The Ultimate UX Design of: the Credit Card Payment Form" and Amazon's 3-field payment form pattern. ([source](https://ux.stackexchange.com/questions/51346/why-do-credit-card-forms-ask-for-visa-mastercard-etc))

### `UX-073` — international_personal_name_parsing (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER split personal names into rigid First Name / Last Name inputs or parse a single name box back into first/last components for international users.
- **WHEN:** Scheduling, registration, or contact-management web forms serving diverse names with titles, particles, or multi-word family names.
- **WHY:** Assumptions behind Western first/last splits fail on names like "Joe De Maggio", "Dr. Chopra", or "Ms Sally Ann Mc Dumont", breaking heuristic string-splitting into contact databases and corrupting greetings; W3C recommends storing Full Name plus an explicit "What should we call you?" field instead.
- **PROOF:** W3C Internationalization guide "Personal names around the world" cited in ux.stackexchange.com/questions/15770 (+120 votes). ([source](https://ux.stackexchange.com/questions/15770/merging-firstname-last-name-into-one-field))

### `UX-075` — multi_column_complex_form_scanning (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER arrange independent form fields into multi-column (2- or 4-column) layouts merely to eliminate vertical scrolling and pack fields above the fold.
- **WHEN:** Large enterprise or CRM data-entry forms where stakeholders request multi-column grids to fill horizontal whitespace.
- **WHY:** Multi-column grids of unrelated fields break top-to-bottom eye scanning and tab flow, causing users to skip fields or misinterpret reading order; horizontal grouping improves usability only when fields belong to one atomic logical unit (such as street/city/postal components) or use expandable optional sections.
- **PROOF:** ux.stackexchange.com/questions/46019 (+77 votes) analysis of single-column vs. 2/4-column layouts in complex CRM forms. ([source](https://ux.stackexchange.com/questions/46019/what-is-the-best-way-to-deal-with-very-complex-forms))

### `UX-076` — continuous_autosave_commit_boundary (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER replace explicit Save/Cancel buttons with continuous unfocus (blur) auto-save on entity-creation or high-stakes record-editing forms.
- **WHEN:** Web application CRUD forms where users either create new database entities (e.g., contacts) or edit existing multi-field records.
- **WHY:** In Create mode, typing a single field and navigating away persists an unwanted partial orphan record in the system; in Edit mode, typing into the wrong field immediately overwrites the existing record, destroying the user's ability to discard edits and reload before explicit Save commitment.
- **PROOF:** ux.stackexchange.com/questions/109147 (+118 votes) failure analysis of Create and Edit modes under field-blur auto-save. ([source](https://ux.stackexchange.com/questions/109147/does-a-form-with-continuous-save-need-a-save-button))

### `UX-077` — ipv4_segmented_octet_auto_advance (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER split an IPv4 input into four 3-digit-capped octet fields for expert data entry.
- **WHEN:** When building forms where IT administrators or frequent operators rapidly type dotted-quad IPv4 addresses.
- **WHY:** Fast typists rely on immediate muscle-memory backspacing to fix fat-fingered digits; typing "1912" instead of "192" hits the 3-digit field limit or auto-advances focus, so pressing Backspace twice and typing "2" leaves "12" or "191" with an empty second box instead of "192".
- **PROOF:** ux.stackexchange.com/questions/33564 top answer (+70 votes): expert IPv4 form entry breakdown showing typing "1912" instead of "192" followed by double Backspace and "2" produces "12" or strands "191" in box 1 with an empty box 2. ([source](https://ux.stackexchange.com/questions/33564/best-ui-to-allow-expert-users-to-enter-an-ip-address-ipv4))

### `UX-078` — ipv4_segmented_clipboard_tab_breakage (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT split a dotted-quad IPv4 address across four separate HTML input elements.
- **WHEN:** When users copy-paste full IP addresses from configs/terminals or navigate high-volume forms via Tab.
- **WHY:** Separate fields break native single-string clipboard paste across the four octets and create inconsistent Tab key traversal, forcing operators out of fast keyboard workflows into manual octet-by-octet selection and entry.
- **PROOF:** ux.stackexchange.com/questions/33564 top answer (+70 votes): multi-field Option 1 and Option 2 IPv4 inputs fail for IT administrators because copy-and-paste and Tab traversal behave unpredictably across separated octet inputs. ([source](https://ux.stackexchange.com/questions/33564/best-ui-to-allow-expert-users-to-enter-an-ip-address-ipv4))

### `UX-079` — ipv4_static_delimiter_delete_collision (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER place visual period or space separators outside segmented IPv4 inputs that swallow or ignore typed dots.
- **WHEN:** When expert users accustomed to dotted-quad notation type IPv4 addresses at full speed into segmented fields.
- **WHY:** Operators reflexively type "." between octets; when the segmented field ignores or swallows the period, their muscle memory immediately presses Delete/Backspace to undo the perceived mistake, accidentally erasing the last valid digit of the octet instead.
- **PROOF:** ux.stackexchange.com/questions/33564 top answer (+70 votes): Option 2 (visual period- or space-separated segmented boxes) causes users who reflexively type a period and then hit DEL to erase an octet digit instead. ([source](https://ux.stackexchange.com/questions/33564/best-ui-to-allow-expert-users-to-enter-an-ip-address-ipv4))

### `UX-081` — ipv4_strict_dot_delimiter_rejection (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT reject IPv4 inputs solely because octets are separated by spaces or hyphens instead of periods.
- **WHEN:** When parsing single-field IPv4 address inputs entered manually by IT administrators or pasted from varied sources.
- **WHY:** Forcing strict "." delimiters in a single text box rejects unambiguous four-octet inputs like "1-2-3-4" or "1 2 3 4" during fast entry, creating avoidable validation failures where simple separator normalization would succeed.
- **PROOF:** ux.stackexchange.com/questions/33564 top answer (+70 votes): single-field IPv4 entry (Option 3) should accept "1-2-3-4" or "1 2 3 4" rather than strictly rejecting non-period separators. ([source](https://ux.stackexchange.com/questions/33564/best-ui-to-allow-expert-users-to-enter-an-ip-address-ipv4))

### `UX-083` — newsroom_product_monetization_ethics (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT treat revenue generation and product profitability as inherently unethical or avoid evaluating how editorial products sustain newsroom jobs.
- **WHEN:** When product managers and journalists in a newsroom evaluate subscriptions, newsletters, or memberships alongside strict editorial independence norms.
- **WHY:** Equating all business thinking with unethical interference prevents teams from designing viable products or funding mechanisms, leaving the newsroom unable to pay staff, sustain operations, or keep pace with technology.
- **PROOF:** Knight Center talk 'What is product thinking?' notes that preserving the editorial-business line does not make it unethical to build profitable products that fund newsroom jobs and organizational survival. ([source](https://www.youtube.com/watch?v=489qQpADIRw))

### `UX-084` — local_news_coverage_resource_allocation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT spend 8 hours of staff reporter time writing a local meeting story that only 200 people read without redesigning distribution or coverage economics.
- **WHEN:** When allocating scarce newsroom reporting hours to public-accountability 'stories of record' such as local school board meetings.
- **WHY:** Pouring heavy staff hours into coverage that reaches only ~200 readers fails to empower a broad public, gives advertisers no reason to buy against the story, and fails to prove enough common good to keep donors funding the newsroom.
- **PROOF:** Knight Center talk 'What is product thinking?' highlights the local reporter spending 8 hours at a school board meeting for 200 readers—failing advertisers and donors—contrasted with Chicago City Bureau's citizen-powered Documenters program. ([source](https://www.youtube.com/watch?v=489qQpADIRw))

### `UX-085` — desktop_navigation_architecture (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER scale a mobile-only layout or hide primary navigation behind a hamburger icon on desktop viewports.
- **WHEN:** When building responsive web layouts served to large desktop monitors alongside mobile viewports.
- **WHY:** A small hamburger icon in a remote corner of a large screen loses visual salience compared to a phone viewport, adding an extra click and causing out-of-sight, out-of-mind neglect that drops menu usage.
- **PROOF:** Jakob Nielsen (NNgroup, "Top 10 Web-Design Mistakes" 2021 keynote) citing NNgroup usability studies showing desktop users interact with menus much less when hidden under a hamburger icon. ([source](https://www.youtube.com/watch?v=VGxze7xMYJs))

### `UX-094` — homepage_carousel_discoverability (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER place critical business or product content inside a homepage horizontal carousel.
- **WHEN:** When deciding where to place primary value propositions, key offerings, or essential announcements on a homepage.
- **WHY:** Horizontal carousels create a horizontal false floor and systematically suffer low engagement past the first slide, burying critical content where most visitors never click or swipe to discover it.
- **PROOF:** NNgroup ("Homepage Design: 4 Common Mistakes") warning that carousels inherently undermine content discoverability and struggle to engage users beyond the initial screen. ([source](https://www.youtube.com/watch?v=lSwwFqWqZqQ))

### `UX-098` — uncapped_free_tier_ddos_bill_shock (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER leave bandwidth or compute overage billing uncapped by default on self-serve or free-tier accounts to preserve uptime.
- **WHEN:** Usage-based hosting, edge, and API SaaS platforms exposing public customer endpoints without mandatory hard spend caps or traffic throttling.
- **WHY:** Uncapped high-availability billing turns unauthenticated third-party attacks (DDoS, scraping bots, or viral spikes) into unbounded financial liability for unsuspecting users; even when forgiven as PR triage, viral backlash destroys developer trust and triggers migrations.
- **PROOF:** In February 2024, a Netlify Starter-tier static site averaging ~200 daily visitors racked up 60.7 TB over four days and received a $104,500 bandwidth bill (initially reduced 95% to ~$5,225 before CEO Matt Biilmann waived 100% after Reddit and Hacker News backlash). ([source](https://cybernews.com/news/ddos-attack-104k-bill-from-hosting-provider/))

### `UX-099` — multi_axis_execution_multiplier_shock (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER bill simultaneously across coupled execution primitives (builds, ISR, edge fan-out, image transforms) without composite spend caps.
- **WHEN:** Serverless and frontend cloud platforms pairing a low $20/month entry tier with multi-axis micro-metered execution billing.
- **WHY:** Buyers anchor budgets on the flat $20 tier while routine engineering choices—such as monorepo commits triggering concurrent builds or cascading ISR revalidations—silently multiply hidden billing axes by 100x, triggering bill-shock churn and cloud exit.
- **PROOF:** Public Vercel postmortems document monorepo commit build storms and 50,000-page cascading ISR/edge fan-out patterns generating unexpected $5,000 to $46,000+ invoices on standard apps, prompting developer migrations to Cloudflare and self-hosted VPS stacks. ([source](https://adioof.medium.com/the-vercel-bill-conversation-every-startup-avoids-until-its-too-late-1c223085f0d4))

### `UX-101` — wallet_reauth_dunning_gap (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume failed digital-wallet renewals (Apple Pay, Shop Pay, PayPal) recover at the same rate as stored cards or survive subscription-app migrations intact
- **WHEN:** Recurring B2C subscriptions where a material share of subscribers enroll via one-tap digital wallets rather than direct card-on-file credentials
- **WHY:** Raw cards can be silently retried and refreshed via Card Account Updater or network tokens without user involvement, whereas failed wallet renewals typically require active subscriber re-authentication and one-tap re-payment links—and platform migrations can silently invalidate stored PayPal billing agreements.
- **PROOF:** YOCTO 2026 benchmark (Nov 2025–Sep 2026 across Loop, Recharge, Skio): typical stores recover 62% of failed raw card renewals vs. 37% for Shop Pay, 32% for PayPal, and 31% for Apple Pay (~2x worse), and migrating subscription apps severed PayPal billing permissions so most PayPal renewals failed. ([source](https://yocto.agency/involuntary-churn-benchmarks/))

### `UX-104` — community_retention_dynamics (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT apply B2B SaaS churn benchmarks or launch sprawling multi-channel forums in paid communities where retention depends on peer reply velocity.
- **WHEN:** Operating a $40-$200/month paid community or alumni network on Circle, Discord, or Skool
- **WHY:** Typical 7% monthly churn leaves ~43% annual retention and >12%/mo turns over the member base every 8-9 months; when top 5%-10% contributors leave or posts sit 24 hours unanswered in empty channels, reverse Metcalfe's Law collapses perceived value and accelerates mass exodus.
- **PROOF:** Paid-community benchmarks report 7%-10% typical monthly churn (~43% annual retention at 7%/mo) and >12%/mo death-spiral turnover triggered when 24-hour unanswered posts signal an empty room. ([source](https://focus-digital.co/average-churn-rate-subscription-services/))

### `UX-003` — accessibility_forms (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT place inline form error markup after an input element without positioning it before (north of) the input in the DOM or binding it via ARIA attributes.
- **WHEN:** When implementing live client-side form validation on web interfaces used by screen-reader users.
- **WHY:** Visual proximity to the right of or below an input does not register in sequential screen-reader traversal; without preceding DOM order and explicit ARIA linkage, assistive-tech users miss corrective validation feedback.
- **PROOF:** Screen-reader compatibility analysis for inline validation notes that placing encapsulated error flags just north of inputs in HTML markup and wiring ARIA is required so assistive technologies announce errors as reliably as visual flags. ([source](https://ux.stackexchange.com/a/26176))

### `UX-011` — form_validation (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT anchor inline form validation error flags solely to the input control or rely exclusively on red field borders instead of attaching the indicator to the field label.
- **WHEN:** When designing live or inline validation for forms containing radio button groups, checkbox groups, sliders, or sorters alongside standard text fields.
- **WHY:** Non-box and multi-element controls lack a single uniform input boundary to outline in red or attach a side flag to, breaking visual error-to-field association across control types.
- **PROOF:** UX evaluation of live form validation across heterogeneous widgets showed that pointing encapsulated error flags at the label is the only pattern covering radio groups, checkbox groups, sliders, and sorters where red field highlighting is impossible or ambiguous. ([source](https://ux.stackexchange.com/a/26176))

### `UX-013` — forms (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT label confirmation or alert dialog buttons with generic 'Yes', 'No', or 'OK' instead of explicit action verbs (or multi-word verb phrases).
- **WHEN:** Modal alerts and confirmation dialogs where users trigger or acknowledge state-changing or destructive operations (e.g., formatting a disk or logging out).
- **WHY:** Users routinely skip reading dialog titles and explanatory body text ('nobody reads your dialog boxes'); generic labels like 'OK' are ambiguous out of context—users cannot tell whether 'OK' executes the action or merely acknowledges a warning—causing unintended destructive actions.
- **PROOF:** 492-upvoted UX StackExchange answer citing Lukas Mathis, Microsoft UI Guidelines, and Apple Human Interface Guidelines recommending self-explanatory verbs ('Erase', 'Convert', 'Clear', 'Delete', 'Log Out'). ([source](https://ux.stackexchange.com/a/9960))

### `UX-015` — forms (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT use separate auto-jumping input boxes for segmented numbers in mobile touch forms.
- **WHEN:** Mobile web and touch-screen forms where focus transitions between distinct input elements trigger OS virtual keyboard lifecycle events.
- **WHY:** Advancing focus from field 1 to field 2 can cause the mobile OS keyboard to autoclose and autoopen, producing a jarring screen flash; because mobile users also tend to tap manually into each box, tapping for the 5th digit right as the keyboard collapses moves the cursor to another area of the screen or drops the digit.
- **PROOF:** 247-upvoted UX StackExchange answer citing Baymard Institute findings on mobile virtual keyboard auto-close/reopen flashing and manual field-tapping behavior. ([source](https://ux.stackexchange.com/a/98915))

### `UX-017` — forms (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT use HTML radio buttons for an optional (non-required) field without providing an explicit 'Not Applicable' or neutral option.
- **WHEN:** Web or OS forms where users are not required to answer a question or must be able to undo an accidental click.
- **WHY:** Browser radio inputs emulate physical interlocked push-buttons: once any option is clicked, clicking it again cannot deselect it, trapping users who clicked by mistake with no way to restore an unselected state.
- **PROOF:** 155-upvoted UX StackExchange answer explaining physical interlocked radio-button semantics and the failure caused by removing 'Not Applicable' from an optional field. ([source](https://ux.stackexchange.com/a/13513))

### `UX-020` — mobile_navigation (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT paper over a deeply nested information architecture on mobile websites by adding multi-level hierarchical breadcrumb trails.
- **WHEN:** When porting a deeply nested desktop taxonomy (e.g., Site > Category > Subcategory > Group > Item) to mobile web users on small touchscreens.
- **WHY:** Mobile users operate with half attention ("one eye and one thumb") and need large touch targets rather than dense text links; multi-level breadcrumbs fail mobile ergonomics while masking an over-complex hierarchy where users landed in the wrong place.
- **PROOF:** Mobile UX analysis citing Jared Spool ("Design Copout #2: Breadcrumbs") and Luke Wroblewski's "one eye and one thumb" model shows mobile breadcrumbs only treat the symptom of deep nesting rather than guiding users locally. ([source](https://ux.stackexchange.com/a/16211))

### `UX-039` — web_navigation (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT leave a website's primary header brand logo unlinked or route it to a non-home page when the navigation bar omits an explicit Home button.
- **WHEN:** When designing multi-page corporate or content websites that keep a persistent brand logo in the header.
- **WHY:** Self-perpetuating web convention plus the logo's semantic role as site identity conditions visitors from any deep page context to click the logo to return to the starting point; unlinked logos feel broken and strand users lacking a Home link.
- **PROOF:** Archived Yahoo! snapshots show clickable home-linked logos dating back to October 1996, and JonW's survey found roughly 63% of top websites omit an explicit Home button and rely on the logo instead. ([source](https://ux.stackexchange.com/a/81736))

### `UX-067` — optional_radio_button_escape_hatch (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER omit an explicit "Not Applicable" or blank-equivalent option from an HTML radio button group when the underlying form field is optional.
- **WHEN:** Web forms using native HTML `<input type="radio">` groups for non-required fields where a user may click an option by mistake.
- **WHY:** Browsers model HTML radio buttons after mechanical preset buttons that cannot be unchecked by clicking them again; once a user misclicks any option in an optional radio group without a blank/N/A choice, they are permanently trapped with a non-empty value they never intended to submit.
- **PROOF:** Client production incident reported in ux.stackexchange.com/questions/13511 (+155 votes) on removing "Not Applicable" from a non-required HTML radio group. ([source](https://ux.stackexchange.com/questions/13511/why-is-it-impossible-to-deselect-html-radio-inputs))

### `UX-068` — form_label_alignment_eyetracking (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER left-align label text when placing labels in a column to the left of form input fields.
- **WHEN:** Desktop or wide-screen web forms using horizontal side-by-side layouts with labels positioned to the left of input controls.
- **WHY:** Varying label word lengths create wide, irregular whitespace gaps between left-aligned labels and the input field border, increasing eye saccade travel distance and imposing substantially higher cognitive workload than top-aligned or right-aligned labels.
- **PROOF:** Matteo Penzo's July 2006 eyetracking study "Label Placement in Forms" (via Luke Wroblewski, April 2007), cited in ux.stackexchange.com/questions/8873 (+121 votes). ([source](https://ux.stackexchange.com/questions/8873/why-might-right-aligned-field-labels-be-better))

### `UX-069` — credit_card_field_splitting (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER split a 16- or 17-digit credit card number into four separate 4-digit input fields with automatic focus jumping between boxes.
- **WHEN:** Credit card entry forms used across desktop browsers and mobile touch keyboards.
- **WHY:** On desktop, auto-advance collides with users reflexively pressing Tab after 4 digits, skipping focus into the 3rd field; on mobile, jumping focus across inputs closes and reopens the virtual keyboard with a jarring layout flash, causing taps for the 5th digit to miss or drop keystrokes compared to a single spaced input.
- **PROOF:** Baymard Institute mobile usability research and ux.stackexchange.com/questions/98914 (+247 votes). ([source](https://ux.stackexchange.com/questions/98914/splitting-credit-card-number-fields-into-four-different-inputs))

### `UX-071` — mandatory_binary_checkbox_ambiguity (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER use a single standalone checkbox to capture a mandatory binary Yes/No question in a form.
- **WHEN:** Large or compliance-critical forms where every binary question must be explicitly answered before progression.
- **WHY:** An unchecked single checkbox collapses two distinct states—an intentional "No" and an unanswered/forgotten question—into the same false value, preventing validation from detecting whether the user actually read and answered the mandatory prompt.
- **PROOF:** ux.stackexchange.com/questions/124127 (+238 votes) comparison of two-state checkboxes vs. three-state (null/true/false) Yes/No radio groups. ([source](https://ux.stackexchange.com/questions/124127/what-is-better-yes-no-radio-or-simple-checkbox))

### `UX-072` — placeholder_hint_focus_clearing (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER clear an input's placeholder hint text immediately on focus before the user types their first character.
- **WHEN:** Form inputs that rely on placeholder text to communicate formatting expectations or entry examples to users.
- **WHY:** Keyboard users tab into an input before reading its placeholder, and mouse users often click before finishing reading; erasing the placeholder on focus strips away the format hint at the exact moment the user pauses inside the focused field to decide what to type.
- **PROOF:** ux.stackexchange.com/questions/21299 (+97 votes) comparison of focus-clear vs. first-keypress-clear browsers and W3C placeholder specification. ([source](https://ux.stackexchange.com/questions/21299/removing-placeholder-text-on-focus))

### `UX-074` — readonly_field_affordance_mismatch (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER render permanently uneditable data inside a read-only input textbox instead of displaying it as plain text.
- **WHEN:** Settings, profile, or detail forms displaying fields that are never editable by any user regardless of role or permissions.
- **WHY:** Textbox borders and form-field chrome create a strong visual affordance signaling editability; placing immutable data inside a read-only input misleads users into clicking and attempting to edit the value, causing unnecessary confusion when the field refuses input.
- **PROOF:** ux.stackexchange.com/questions/84715 (+73 votes) analysis of immutable system values in forms. ([source](https://ux.stackexchange.com/questions/84715/should-read-only-text-appear-as-plain-text-or-in-a-read-only-textbox))

### `UX-090` — form_input_validation (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER reject spaces, hyphens, or parentheses in form fields for 16-digit credit cards, phone numbers, SSNs, PINs, or postal codes.
- **WHEN:** When building checkout, identity verification, or address forms where users type or paste formatted numeric identifiers.
- **WHY:** Forcing unspaced 16-digit entry breaks psychological chunking (groups of four digits) and blocks pasting formatted values from notes, spiking user entry errors and corrupting backend fulfillment data at high operational cost.
- **PROOF:** Jakob Nielsen (NNgroup, "Top 10 Web-Design Mistakes" 2021 keynote) detailing how strict no-space validation breaks 4-digit credit card chunking and causes expensive backend fulfillment errors. ([source](https://www.youtube.com/watch?v=VGxze7xMYJs))

### `UX-095` — carousel_scroll_signifiers (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER rely solely on tiny, low-contrast pagination dots to signify horizontal scrolling in a carousel.
- **WHEN:** When implementing a horizontal carousel on a homepage or landing view where additional slides must be discovered.
- **WHY:** Small, low-contrast dots lack visual salience against the background and fail as scroll signifiers, leaving users unaware more slides exist unless adjacent content bleeds off-screen or salient controls are present.
- **PROOF:** NNgroup ("Homepage Design: 4 Common Mistakes") demonstrating a homepage carousel whose small low-contrast bottom dots caused users to miss additional slides. ([source](https://www.youtube.com/watch?v=lSwwFqWqZqQ))

### `UX-100` — reverse_proxy_waf_metering_blindspot (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT rely solely on host-native WAF and DDoS protections to prevent overage bill shock when users front endpoints with external CDNs.
- **WHEN:** Usage-based cloud hosts whose price-sensitive users insert third-party reverse proxies in front of metered origin endpoints.
- **WHY:** External proxies mask origin request signals or bypass the host's native DDoS challenge layers, allowing automated bot loops to strike metered serverless functions and origin egress unchecked until massive overage invoices accrue.
- **PROOF:** Postmortems of Vercel and Netlify bill-shock incidents revealed developers placing Cloudflare proxies in front of hosted apps to save bandwidth inadvertently broke native WAF/DDoS protection layers, leaving origin meters exposed to bot traffic. ([source](https://www.reddit.com/r/nextjs/comments/1knfwt5/vercels_pricing_makes_no_sense_if_you_get_hit_by/))

### `UX-008` — error_proofing_engineering (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT rely on operator memory or vigilance to prevent hazardous action sequences when a forcing function (poka-yoke) can interlock the step.
- **WHEN:** Equipment operation and sequential processes where omitting a prerequisite action causes manufacturing defects or unintended physical actuation.
- **WHY:** Human operators inevitably make slips and omissions; without a behavior-shaping constraint or mechanical/logical interlock blocking invalid sequences before execution, errors propagate directly into physical hazards or defects.
- **PROOF:** Shigeo Shingo's poka-yoke framework in the Toyota Production System—exemplified by manual-transmission clutch interlocks that prevent engine ignition until the clutch pedal is depressed—prevents unintended car movement and defects. ([source](https://en.wikipedia.org/wiki/Poka-yoke))

### `UX-031` — product_governance (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT resolve internal product disagreements through committee compromises that ship every stakeholder's requested feature together.
- **WHEN:** During roadmap and specification reviews involving multiple competing stakeholder groups or committees.
- **WHY:** Additive political compromise eliminates scope filtering, accumulating uncoordinated features that over-complicate the interface for end users and drive schedule and cost overruns across engineering.
- **PROOF:** Empirical analysis of feature creep shows committee compromises implementing multiple competing requests routinely produce over-complicated, bloated software and fatal schedule/budget overruns. ([source](https://en.wikipedia.org/wiki/Feature_creep))

### `UX-032` — product_scope (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT continuously bolt secondary features onto a product that already fulfills its core purpose solely to chase broader sales appeal.
- **WHEN:** When a product already performs its primary designed function reliably and stakeholders push for extra features to boost marketing differentiation.
- **WHY:** Adding functions extraneous to the core workflow compounds UI and codebase complexity, degrading core task efficiency while inflating engineering cost and schedule risk until the project collapses under its own weight.
- **PROOF:** Historical software and consumer electronics post-mortems identify feature creep—adding unneeded functions beyond core utility—as causing software bloat, reduced efficiency, and one of the most common drivers of cost and schedule overruns that kill products. ([source](https://en.wikipedia.org/wiki/Feature_creep))

### `UX-035` — software_architecture (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT pack every deferred V1 improvement, optional feature, and speculative generalization en masse into the second major version after a lean first system succeeds.
- **WHEN:** When designing a successor (V2) system immediately following the success of a small, spare, and clean first system.
- **WHY:** Post-V1 confidence erodes the caution that kept the first system lean, tempting architects to dump every previously deferred idea and over-generalization at once—yielding an over-engineered successor far harder to build, comprehend, and evolve.
- **PROOF:** Fred Brooks documented the Second-System Effect in The Mythical Man-Month (1975) via IBM's leap from simple IBM 700/7000 OS software to the bloated, over-engineered OS/360 (1964). ([source](https://en.wikipedia.org/wiki/Second-system_effect))

### `UX-038` — wearable_hardware_ux (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT ship consumer head-mounted displays with an integrated outward-facing camera at luxury prototype pricing without resolving bystander privacy-law conflicts.
- **WHEN:** Always-worn consumer smart glasses and head-up display wearables equipped with integrated cameras entering public consumer markets.
- **WHY:** Combining high prototype pricing ($1,500) with a face-mounted camera provokes intense public backlash and criticism over potential violations of existing privacy laws, collapsing consumer acceptance and forcing product withdrawal.
- **PROOF:** Google Glass ($1,500 Explorer prototype with a 5-megapixel still/720p video camera) launched in 2013 and was pulled in January 2015—seven months after its UK release—following backlash over price and privacy-law concerns. ([source](https://en.wikipedia.org/wiki/Google_Glass))

## Tier B — Behavioral, Cognitive & Social Mechanics (22)

### `UX-044` — decision_psychology (`DIAMOND-S3` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT restructure or fragment menus under the false assumption that user decision time scales linearly with the number of choices (e.g., assuming 2x options takes 2x as long).
- **WHEN:** When trading off flat multi-item menus against deeper multi-step hierarchies based on predicted user choice latency.
- **WHY:** Because decision time increases logarithmically with N, assuming linear cost overstates the penalty of larger flat option sets and can push designers into unnecessary depth whose cumulative step-costs exceed marginal flat-choice delay.
- **PROOF:** The Hick–Hyman law proves decision time grows logarithmically rather than linearly with choice count—doubling choices does not double decision time, and marginal delay per added choice shrinks as choice count rises. ([source](https://en.wikipedia.org/wiki/Hick%27s_law))

### `UX-047` — human_automation_interaction (`DIAMOND-S3` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT place human operators in a passive observatory role over computerized decision aids while relying on them to catch automation errors.
- **WHEN:** Automated monitoring architectures built to factor out human error where the human retains nominal decision authority in a supervisory loop.
- **WHY:** Placing the human in an observatory role dependent on automated aids induces automation bias, eroding independent judgment and causing operators to rubber-stamp erroneous machine recommendations.
- **PROOF:** Empirical research on automation bias establishes that errors occur when decision-making depends on computers or automated aids and the human acts in an observatory role. ([source](https://en.wikipedia.org/wiki/Automation_bias))

### `UX-054` — visual_hierarchy (`DIAMOND-S3` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT place internal navigational "quick links" or critical site information inside banner-styled containers on task-oriented web pages.
- **WHEN:** When users visit a website searching for specific information rather than passively browsing.
- **WHY:** Goal-directed users concentrate visual attention exclusively on small text and standard hyperlinks where they expect target data to reside, filtering out banner-shaped elements as "banner noise" regardless of whether they contain ads or internal navigation.
- **PROOF:** Usability testing since 1998 (and 2011 eye-tracking research on banner blindness) demonstrated that a majority of test subjects subconsciously or consciously overlooked not only external ad banners but also internal navigational banners ("quick links"). ([source](https://en.wikipedia.org/wiki/Banner_blindness))

### `UX-056` — subscription_phone_only_cancellation_obstruction (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER force subscribers of an online-enrolled membership to call a customer service phone line as the sole cancellation path.
- **WHEN:** When implementing subscription termination flows for self-serve digital memberships or recurring e-commerce clubs.
- **WHY:** Asymmetric exit friction (Roach Motel obstruction) weaponizes hold-queue latency, operating-hour constraints, and live retention scripts to suppress voluntary churn; frustrated members escalate to payment card chargebacks and regulatory complaints rather than completing retention.
- **PROOF:** yamanalab/ec-darkpattern dataset.tsv page_id 885 ("To cancel your membership, please contact our customer service department by contacting us at 1-800-375-3006.", Obstruction) ([source](https://github.com/yamanalab/ec-darkpattern/blob/master/dataset/dataset.tsv))

### `UX-058` — ecommerce_aggregate_purchase_social_proof (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT surface bare, unanchored aggregate purchase counts without disclosing the measurement window or verification source.
- **WHEN:** When rendering social-proof counters next to add-to-cart actions on e-commerce product pages.
- **WHY:** Presenting raw unit counts without time bounds (e.g., lifetime vs. 24-hour volume) or verified-order grounding hijacks bandwagon conformity bias to exaggerate current product popularity, skewing perceived quality and driving post-purchase dissatisfaction.
- **PROOF:** yamanalab/ec-darkpattern dataset.tsv page_id 94 ("4 people have purchased this item", Social Proof) ([source](https://github.com/yamanalab/ec-darkpattern/blob/master/dataset/dataset.tsv))

### `UX-060` — ecommerce_gamified_mystery_offer_misdirection (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT gate standard promotional discounts behind a "spin-to-win" mystery wheel that conceals offer terms until user engagement or PII capture.
- **WHEN:** When presenting introductory discounts or promotional overlays on storefront landing pages and checkout entry points.
- **WHY:** Gamified mystery-offer wheels exploit variable-reward anticipation and sunk-effort commitment to misdirect attention from real pricing and harvest email or SMS consent before revealing predetermined, generic coupon tiers, increasing bounce and spam unsubscribes.
- **PROOF:** yamanalab/ec-darkpattern dataset.tsv page_id 1799 ("Spin to unlock your mystery offer", Misdirection) ([source](https://github.com/yamanalab/ec-darkpattern/blob/master/dataset/dataset.tsv))

### `UX-062` — ecommerce_low_stock_threshold_scarcity (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT pair alarmist low-stock copy with fixed small unit counts unless tied to real-time, per-variant inventory reservation.
- **WHEN:** When displaying remaining-inventory badges near product variant selectors or add-to-cart buttons.
- **WHY:** Alarmist stock warnings combined with low integers trigger acute stockout anxiety and impair rational sizing or feature checks; when the same static count persists across variants or restocks, users recognize the fake scarcity and experience elevated return rates.
- **PROOF:** yamanalab/ec-darkpattern dataset.tsv page_id 1615 ("Almost gone! Only 3 left In Stock", Scarcity) ([source](https://github.com/yamanalab/ec-darkpattern/blob/master/dataset/dataset.tsv))

### `UX-086` — above_the_fold_layout (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER fill the entire initial viewport above the fold with a single full-screen hero image and a lone generic CTA button.
- **WHEN:** When designing a website landing page or homepage meant to communicate capabilities and invite scrolling.
- **WHY:** Filling 100% of the initial screen creates an illusion of completeness—functioning like a legacy splash screen—so visitors fail to realize the page scrolls and miss multiple site choices and offerings.
- **PROOF:** Jakob Nielsen (NNgroup, "Top 10 Web-Design Mistakes" 2021 keynote) comparing full-viewport hero images with a single "start here" button to dot-com-era splash screens. ([source](https://www.youtube.com/watch?v=VGxze7xMYJs))

### `UX-096` — navigation_pattern_conventions (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER relocate standard homepage navigation to unconventional edges like the bottom of the screen just to optimize reach or novelty.
- **WHEN:** When designing mobile-first or cross-device homepages where teams consider experimental navigation layouts.
- **WHY:** Under Jakob's Law, users spend most of their time on other websites and transfer those expectations; unconventional layouts force extra explanation, add unnecessary cognitive load, and slow comprehension.
- **PROOF:** NNgroup ("Homepage Design: 4 Common Mistakes") analyzing Uniqlo's mobile-first bottom navigation buttons on its homepage, which caused user confusion despite easier reach. ([source](https://www.youtube.com/watch?v=lSwwFqWqZqQ))

### `UX-097` — homepage_visual_hierarchy (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER give multiple competing homepage blocks equal visual emphasis without a single dominant focal point.
- **WHEN:** When composing a homepage that surfaces numerous links, content blocks, and calls to action at once.
- **WHY:** When everything on the page is emphasized equally, nothing stands out—overwhelming visitors without a clear visual hierarchy or entry focal point and failing the screen test.
- **PROOF:** NNgroup ("Homepage Design: 4 Common Mistakes") recommending a visual hierarchy screen test because equal emphasis across competing homepage elements overwhelms users. ([source](https://www.youtube.com/watch?v=lSwwFqWqZqQ))

### `UX-045` — forms (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT split a single continuous number (such as a 16-digit credit card number) into multiple auto-advancing input boxes on desktop forms.
- **WHEN:** Desktop web forms where users type segmented numeric identifiers and rely on Tab navigation between fields.
- **WHY:** Auto-jumping focus creates cognitive uncertainty over whether the system or the user controls focus; if a user hits Tab out of habit right after the script auto-jumps from field 1 to field 2, focus double-skips into field 3, causing misentered digits and correction overhead.
- **PROOF:** 247-upvoted UX StackExchange answer contrasting 4-box auto-jump tab-collision and cognitive load against a single field with inline space formatting. ([source](https://ux.stackexchange.com/a/98915))

### `UX-088` — iconography_and_action_labeling (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER ship standalone command or feature icons without an accompanying single-word text label.
- **WHEN:** When designing toolbar controls, commands, or ambiguous symbols across web application interfaces.
- **WHY:** Different sites reuse identical icons for different meanings and abstract commands are hard to depict pictorially; fearing severe consequences like messaging 10,000 people or placing an expensive order, users refuse to click unlabeled icons.
- **PROOF:** Jakob Nielsen (NNgroup, "Top 10 Web-Design Mistakes" 2021 keynote) highlighting cross-site icon ambiguity (such as heart icons) and user hesitation around unlabeled actions. ([source](https://www.youtube.com/watch?v=VGxze7xMYJs))

### `UX-093` — homepage_scroll_affordance (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER let a background image or animation cleanly terminate at the bottom viewport edge without peeking content below the fold.
- **WHEN:** When designing responsive homepages tested across the most commonly used screen sizes and devices.
- **WHY:** A visually complete initial frame creates a false floor where a bright CTA button captures user attention, causing visitors to overlook the subtle browser scrollbar and miss all content below the fold.
- **PROOF:** NNgroup ("Homepage Design: 4 Common Mistakes") citing Lemonade's homepage animation video and pink CTA button creating a false floor that hides below-the-fold content. ([source](https://www.youtube.com/watch?v=lSwwFqWqZqQ))

### `UX-041` — anthropomorphic_design (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT design robots, animatronics, 3D animations, or AI visuals to fall into the "almost human" resemblance range.
- **WHEN:** Human-facing physical robots, animatronics, lifelike dolls, VR/AR avatars, 3D computer animation, or AI-generated human depictions.
- **WHY:** Emotional affinity does not increase monotonically with human verisimilitude; entities that appear almost—but not fully—human fall into the uncanny valley and elicit eerie, aversive feelings in viewers.
- **PROOF:** Masahiro Mori's 1970 uncanny valley hypothesis (Bukimi No Tani) and observations across robotics, animatronics, lifelike dolls, 3D animation, and AI visuals show almost-human entities evoke eerie feelings in viewers. ([source](https://en.wikipedia.org/wiki/Uncanny_valley))

### `UX-042` — decision_architecture (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT present users with large assortments of approximately equally good options instead of curated smaller choice sets.
- **WHEN:** Product catalogs, configurators, or decision workflows where users must select one option from many roughly equivalent alternatives and bear the risk of choosing poorly.
- **WHY:** Choice satisfaction follows an inverted-U curve: beyond the peak, weighing outcomes and risks across many approximately equally good alternatives becomes mentally draining, distorting time perception and producing pressure, confusion, dissatisfaction, and regret despite initial appeal.
- **PROOF:** Overchoice research (coined by Alvin Toffler in 1970) models choice satisfaction as an inverted U where larger equivalent choice sets increase confusion and regret compared to smaller choice sets. ([source](https://en.wikipedia.org/wiki/Overchoice))

### `UX-043` — decision_psychology (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT expand the number of simultaneous choices in rapid-selection or reaction-time-sensitive interfaces without accounting for cognitive processing delay.
- **WHEN:** When designing menus, control panels, or action palettes where users must quickly identify and select one stimulus from multiple concurrent options.
- **WHY:** Human choice reaction time is bounded by the rate of gain of information; adding simultaneous options increases the bits of uncertainty a user must resolve, directly lengthening selection latency.
- **PROOF:** Founded on Donders (1868), Merkel (1885), and the Hick–Hyman law, controlled choice-reaction experiments establish that decision time increases logarithmically with stimulus-set size via human information-processing rate limits. ([source](https://en.wikipedia.org/wiki/Hick%27s_law))

### `UX-046` — human_automation_interaction (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT present automated decision-aid outputs in ways that encourage operators to ignore contradictory non-automated evidence.
- **WHEN:** Computerized monitoring and decision-support systems in high-stakes environments (ICUs, nuclear plants, cockpits) or everyday tools where independent human cross-checking is required.
- **WHY:** Humans exhibit a positivity bias toward automated aids analogous to human-human positivity bias, rating automated suggestions more favorably than neutral baselines and disregarding contradictory non-automated information even when it is correct.
- **PROOF:** Human-automation studies in intensive care units, nuclear power plants, aircraft cockpits, and spell-checkers document automation bias where operators favor automated recommendations over correct contradictory non-automated data. ([source](https://en.wikipedia.org/wiki/Automation_bias))

### `UX-048` — modal_interface_design (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT map the same user gesture to different system behaviors across states that the user did not purposefully initiate.
- **WHEN:** Interactive software or hardware systems where a persistent state alters the rule set used to interpret operator input.
- **WHY:** When a state is not purposefully initiated by the user, it falls outside the user's locus of attention; executing a familiar gesture then triggers a different, unexpected system response under the hidden mode.
- **PROOF:** Larry Tesler's mode definition and Jef Raskin's The Humane Interface (p. 42) establish that interfaces become modal error traps when the active state is outside the user's locus of attention and alters gesture interpretation. ([source](https://en.wikipedia.org/wiki/Mode_%28user_interface%29))

### `UX-050` — motor_ergonomics (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT place rapidly or frequently clicked targets at large distances (D) from the user's current pointer/hand position while shrinking target width/tolerance (W).
- **WHEN:** When positioning and sizing interactive buttons, links, or physical controls intended for rapid pointing or touch acquisition.
- **WHY:** Under Fitts's law, raising travel distance D or narrowing target tolerance W increases the index of difficulty (D/W ratio), forcing slower corrective motor movement and higher miss rates.
- **PROOF:** Paul Fitts's 1954 information-analogy pointing model and decades of HCI validation prove rapid target-acquisition time scales directly with the ratio of distance (D, signal) to target width (W, noise/tolerance). ([source](https://en.wikipedia.org/wiki/Fitts%27s_law))

### `UX-051` — motor_ergonomics (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT calibrate clickable or touch target tolerances (W) solely around young, unimpaired desktop mouse users in stable conditions.
- **WHEN:** When sizing hit targets for interfaces used via touch, alternative manipulanda, moving/unfamiliar environments, or diverse populations (older or motor-impaired users).
- **WHY:** Tight target widths (W) that remain barely tolerable for calm mouse pointing sharply penalize acquisition speed and error rates when applied to less precise limbs, physical environments, or populations with reduced motor control.
- **PROOF:** Empirical replications of Fitts's law across hands, feet, head-mounted sights, underwater environments, and young, older, special-educational-needs, and drugged populations show D/W scaling holds universally while baseline motor precision varies across limbs and user groups. ([source](https://en.wikipedia.org/wiki/Fitts%27s_law))

### `UX-052` — visual_attention (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT change critical visual UI elements during a flicker, frame blanking, or brief view obstruction without emitting a localizable transient signal.
- **WHEN:** Visual interfaces, dashboards, or displays undergoing transitions, reloads, or brief occlusions where the user's attention is not fixed on the changed element.
- **WHY:** Human visual attention cannot maintain a complete scene representation across interruptions; observers fail to detect even major image differences unless the change produces a localizable transient signal at a specific position on the retina.
- **PROOF:** Change-blindness experiments consistently demonstrate that observers fail to notice major differences introduced into a visual stimulus while it flickers off and on or undergoes brief obstructed swaps. ([source](https://en.wikipedia.org/wiki/Change_blindness))

### `UX-049` — modal_interface_design (`SCAR-S2` · `CRAFT` · `ENCYC`)
- **DON'T:** DO NOT place mode-state indicators away from the user's immediate locus of attention where interaction occurs.
- **WHEN:** Modal interfaces in which a state persists across shifts in user focus and changes how subsequent gestures are interpreted.
- **WHY:** Once the user's locus of attention moves away from a distant or peripheral indicator, the user loses awareness of the active mode and mispredicts how the interface will respond to their input.
- **PROOF:** Jef Raskin's locus-of-attention principle specifies that a user remains aware of system state only if purposefully initiated or signaled strongly in the exact place where interaction occurs. ([source](https://en.wikipedia.org/wiki/Mode_%28user_interface%29))
