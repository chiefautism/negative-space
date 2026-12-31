# Game Dev, Film & Virtual Economies (`98` constraints)

> Netcode cheats, virtual hyperinflation, development hell & box-office flops  
> Pillar: [Media, Communication & Craft](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (38)

### `MEDIA-001` — anti_cheat_architecture (`PRIMARY`)
- **DON'T:** NEVER trust the client as authoritative on player movement or pathing outcomes to mask network latency.
- **WHEN:** Multiplayer games accepting client actions over untrusted networks while using client prediction/smoothing for responsiveness.
- **WHY:** Granting clients authority over movement or collision lets cheaters forge impossible paths or states directly; clients may run local prediction and smoothing, but the server must remain authoritative and override client state on any disagreement.
- **PROOF:** World of Warcraft Warsong Gulch flag-carrier pathing exploit (tunnel vs hill spoofing) vs Marauroa / Stendhal's "the server is always right" architecture. ([source](https://gamedev.stackexchange.com/a/1624))

### `MEDIA-002` — deterministic_lockstep (`PRIMARY`)
- **DON'T:** NEVER assume IEEE-754 compliance alone enables cross-platform deterministic lockstep networking or input-only replay sharing across differing CPUs, compilers, or optimization flags.
- **WHEN:** Lockstep RTS multiplayer simulations or input-log replay systems targeting heterogeneous hardware, compilers, or build settings.
- **WHY:** Floating-point determinism holds only across identically compiled binaries executing on matching instruction sets and IEEE-754-compliant architectures; differing CPUs, compilers, or optimization settings cause floating-point divergence that desynchronizes lockstep state and breaks cross-platform input replays.
- **PROOF:** Gas Powered Games (Demigod, Supreme Commander 1 & 2 homogeneous PC/360 lockstep) vs MotoGP failing to share input-only replays between Xbox and PC. ([source](https://gamedev.stackexchange.com/a/14779))

### `MEDIA-012` — multiplayer_netcode (`PRIMARY`)
- **DON'T:** NEVER transmit superseding real-time game state snapshots over TCP.
- **WHEN:** Real-time multiplayer games sending periodic state updates where newer snapshots obsolete earlier ones, especially over WiFi or congested links.
- **WHY:** TCP enforces reliable, strictly ordered delivery; when packet #1 drops, TCP withholds newer packet #2 from the application until loss detection, retransmission request, and retransmission arrival complete, whereas UDP lets the receiver discard lost #1 and apply fresher #2 immediately.
- **PROOF:** TCP vs UDP transport protocol latency analysis under packet loss (0.01%+ baseline, escalating under WiFi and concurrent uploads/downloads). ([source](https://gamedev.stackexchange.com/a/120057))

### `MEDIA-013` — multiplayer_netcode (`PRIMARY`)
- **DON'T:** DO NOT switch to raw UDP for data streams where every packet must arrive and be processed in exact send order.
- **WHEN:** Multiplayer message streams that cannot tolerate dropped or out-of-order packets.
- **WHY:** Because UDP provides neither delivery guarantees nor ordering, enforcing zero-loss sequential processing forces you to reimplement TCP's retransmission, timeout, and ordering state machine on top of UDP, matching or underperforming native TCP.
- **PROOF:** Transport protocol analysis showing user-space reliable-ordered protocols over UDP reconstruct TCP at equal or worse latency. ([source](https://gamedev.stackexchange.com/a/120057))

### `MEDIA-014` — multiplayer_netcode (`PRIMARY`)
- **DON'T:** DO NOT run real-time spatial entity synchronization (such as FPS object positions) over TCP on the assumption that modern broadband speeds eliminate latency stalls.
- **WHEN:** Real-time action/FPS games on modern broadband transmitting both spatial entity positions and reliable session metadata.
- **WHY:** Even on fast connections, any dropped packet triggers TCP resync stalls and significant protocol overhead across spatial updates; real-time spatial state requires UDP with interpolation, while TCP should carry only non-realtime messages (lobby negotiation, chat, score updates).
- **PROOF:** FPS transport channel split pattern (UDP with client interpolation for spatial positions vs parallel TCP for negotiation, chat, and score updates). ([source](https://gamedev.stackexchange.com/a/434))

### `MEDIA-015` — qa_tooling (`PRIMARY`)
- **DON'T:** DO NOT leave developer cheat consoles, secret key-combo cheats, or debug toggles enabled in multiplayer games.
- **WHEN:** Shipping or deploying any game build supporting shared or competitive multiplayer sessions.
- **WHY:** Client-accessible state manipulation (invulnerability, noclip, item/currency spawning) breaks shared simulation invariants and lets any player who triggers the shortcut ruin other participants' gameplay and economies.
- **PROOF:** Leaving debug cheats accessible post-development carries near-zero risk only in single-player titles; in multiplayer environments, those same bypasses let players interfere with other players' sessions. ([source](https://gamedev.stackexchange.com/a/150564))

### `MEDIA-016` — rpg_math_systems (`PRIMARY`)
- **DON'T:** DO NOT evaluate multiplicative intermediate expressions such as MDef * MDef / 110 in 32-bit unsigned int before division or widening.
- **WHEN:** C/C++ RPG stat and damage formulas (e.g., 32-bit Visual Studio unsigned int) where intermediate products exceed 2^32 - 1 prior to scaling division.
- **WHY:** Fixed-width integer arithmetic evaluates the multiplication first, causing MDef * MDef to overflow 32-bit bounds and silently wrap around before the divisor scales the result down; widening to 64-bit (unsigned __int64 or double) or reordering operations to divide first prevents pre-division wraparound.
- **PROOF:** C++ 32-bit Visual Studio unsigned int RPG damage formula overflow remediation (MDef * MDef / 110 vs (int)((float)MDef / 110 * MDef), unsigned __int64, or double). ([source](https://gamedev.stackexchange.com/a/14314))

### `MEDIA-017` — rpg_math_systems (`PRIMARY`)
- **DON'T:** DO NOT use linear or unbounded polynomial/exponential curves for RPG stats or damage when diminishing returns or hard upper bounds are required.
- **WHEN:** Designing progression curves for character attributes (HP, Strength, Magic, Evasion, Speed) that must taper late-game or stay bounded.
- **WHY:** Linear curves scale at a constant slope and polynomial/exponential curves explode at high inputs; only nth-root or logarithmic functions deliver fast early gains with diminishing late returns, while sigmoid curves (atan or logistic) mathematically enforce an upper bound.
- **PROOF:** Algebraic/pre-calculus scaling curve mapping for classical 2D RPG damage formulas (linear vs polynomial/exponential vs nth-root/log vs atan/logistic sigmoid). ([source](https://gamedev.stackexchange.com/a/14314))

### `MEDIA-018` — ui_color_theory (`PRIMARY`)
- **DON'T:** DO NOT generate dynamic multiplayer player-identification colors using fixed uniform HSV hue increments (e.g., 0.1 * i for max 10 players) when actual match player counts vary below N.
- **WHEN:** Multiplayer lobbies supporting variable player counts (k < N, e.g., 3, 4, or 7 players out of 10 max) where colors are assigned sequentially from index 0.
- **WHY:** Fixed 1/N stepping places the first k players on adjacent points along a single contiguous arc of the hue wheel (e.g., 0.0, 0.1, 0.2), collapsing visual contrast unless the palette is recomputed per k or generated via an irrational low-discrepancy sequence like the golden ratio.
- **PROOF:** As demonstrated in the Windwardopolis 10-player color-palette design, replacing fixed 1/N increments with a golden-ratio sequence (fmod(i * 0.618033988749895, 1.0)) preserves spread across any prefix via the equidistribution theorem. ([source](https://gamedev.stackexchange.com/a/46469))

### `MEDIA-019` — ui_color_theory (`PRIMARY`)
- **DON'T:** NEVER assume mathematically uniform steps in HSV hue space produce perceptually distinguishable player colors.
- **WHEN:** Procedural generation of 10+ player or team identification colors directly in cylindrical HSV coordinates.
- **WHY:** The human visual system is non-uniform across HSV hue bands (spanning broad indistinguishable zones such as greens), so equal numeric deltas in H yield unequal perceptual separation unless calibrated against a perceptual metric like CIEDE2000 and varied in saturation/value.
- **PROOF:** CIEDE2000 perceptual evaluation of HSV player palettes shows raw hue equidistribution still clusters visually similar shades without a perceptual hue-correction curve and S/V modulation (such as sqrt(1.0 - fmod(i * 0.618033988749895, 0.5))). ([source](https://gamedev.stackexchange.com/a/46469))

### `MEDIA-063` — economy_hyperinflation_modeling (`PRIMARY`)
- **DON'T:** DO NOT attempt to extract a finite-time crash date t_c from a nonlinear-feedback inflation model when fitted exponent beta approaches zero.
- **WHEN:** Applying a 1/(t_c - t)^((1-beta)/beta) power-law singularity model to weaker or moderated hyperinflation episodes.
- **WHY:** As demonstrated in Israel's weaker hyperinflation episode, driving beta toward zero reduces the nonlinear feedback model to a linear feedback formulation, which mathematically cannot predict any finite critical crash time t_c.
- **PROOF:** Hyperinflation in Brazil, Israel, and Nicaragua revisited (Israel beta -> 0 linear feedback limit) ([source](http://arxiv.org/abs/1601.00092v3))

### `MEDIA-064` — economy_hyperinflation_modeling (`PRIMARY`)
- **DON'T:** NEVER combine primitive model parameters into lumped composite variables when fitting power-law hyperinflation trajectories.
- **WHEN:** Quantifying how price-index measurement errors propagate into uncertainty bounds on the critical singularity crash time t_c.
- **WHY:** Combining primitive parameters (as in the original Sornette-Takayasu-Zhou formulation) prevents unambiguous error propagation from price-index measurement errors into parameter uncertainties and blocks reliable Monte Carlo bounds on critical crash time t_c.
- **PROOF:** Finite-time singularity in the evolution of hyperinflation episodes (Sornette-Takayasu-Zhou parameter formulation reexamination) ([source](http://arxiv.org/abs/0802.3553v1))

### `MEDIA-065` — economy_hyperinflation_modeling (`PRIMARY`)
- **DON'T:** NEVER model expectation-driven hyperinflation as smooth exponential growth once realized price growth positively feeds back into expected growth.
- **WHEN:** Simulating or monitoring economies under adaptive inflationary expectations where rising realized inflation accelerates expected inflation.
- **WHY:** Positive feedback between realized and expected growth rates converts generalized Cagan dynamics into a nonlinear ODE exhibiting a power-law finite-time singularity at critical time t_c, terminating in an abrupt unsustainable crash rather than smooth exponential growth.
- **PROOF:** Finite-Time Singularity Signature of Hyperinflation (Germany 1920-1923, Hungary 1945-1946, Peru, Bolivia) ([source](http://arxiv.org/abs/physics/0301007v1))

### `MEDIA-067` — right_of_publicity_avatars (`PRIMARY`)
- **DON'T:** NEVER assume video game gameplay mechanics or creative framing immunize literal, fungible CGI avatars of real performers from right-of-publicity claims.
- **WHEN:** When a game studio licenses real-person likenesses (such as musicians or celebrities) and deploys them in modes outside the license agreement.
- **WHY:** Under California's transformative use test (Comedy III), surrounding creative video game elements do not transform literal, fungible digital reproductions of performers' likenesses; First Amendment immunity fails, exposing the studio to Civil Code § 3344 and common-law publicity liability.
- **PROOF:** No Doubt v. Activision Publishing, Inc. (Cal. Ct. App. Feb. 15, 2011) — denial of anti-SLAPP motion affirmed over Band Hero avatars ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MEDIA-068` — unfair_competition_likeness (`PRIMARY`)
- **DON'T:** DO NOT assume a plaintiff must prove "explicitly misleading" use of a likeness to prevail on a California Unfair Competition Law (§ 17200) claim.
- **WHEN:** When defending unauthorized or out-of-scope uses of licensed celebrity or musician avatars in commercial video games sold in California.
- **WHY:** The California Court of Appeal rejected Activision's contention that right-of-publicity plaintiffs must show an "explicitly misleading" use of likenesses under Business & Professions Code § 17200, allowing the unfair competition claim to proceed.
- **PROOF:** No Doubt v. Activision Publishing, Inc. (Cal. Ct. App. Feb. 15, 2011) — Bus. & Prof. Code § 17200 claim upheld against First Amendment challenge ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MEDIA-069` — eula_arbitration_notice (`PRIMARY`)
- **DON'T:** NEVER roll out an online game EULA arbitration policy via inconspicuous links without presenting the full operative agreement in an online pop-up window.
- **WHEN:** When presenting or updating an online game license agreement containing a dispute-resolution or arbitration clause at sign-up or launch.
- **WHY:** Courts deny motions to compel arbitration whenever a reasonably prudent user lacks inquiry notice of the arbitration term; Blizzard only reversed its trial-court loss because its 2018 operative agreement appeared in an online pop-up window containing the entire agreement.
- **PROOF:** B.D. v. Blizzard Entertainment, Inc., No. D078506 (Cal. Ct. App. Mar. 29, 2022) — Overwatch EULA arbitration denial reversed on appeal ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MEDIA-070` — loot_box_gambling_exposure (`PRIMARY`)
- **DON'T:** DO NOT sell randomized real-money "Loot Boxes" in online games without enforceable arbitration notice covering minors and statutory UCL challenges.
- **WHEN:** When monetizing online games accessible to minor players with real-money purchases offering randomized item chances.
- **WHY:** Selling real-money loot boxes with randomized values triggers California Unfair Competition Law (§ 17200) unlawful-gambling suits—even by minor players seeking prospective injunctive relief and attorney fees—forcing court litigation unless valid EULA arbitration applies.
- **PROOF:** B.D. v. Blizzard Entertainment, Inc., No. D078506 (Cal. Ct. App. Mar. 29, 2022) — minor's Overwatch Loot Box UCL § 17200 suit ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MEDIA-071` — live_event_data_exclusivity (`PRIMARY`)
- **DON'T:** NEVER build a live broadcast or esports media business model assuming copyright or "hot-news" misappropriation bars third parties from transmitting live scores.
- **WHEN:** When broadcasting live games or matches and attempting to block external services from relaying scores tabulated from those broadcasts.
- **WHY:** Although a narrow INS "hot-news" exception survives federal Copyright Act preemption, independently tabulating real-time scores and game-state facts from TV and radio broadcasts of games in progress does not misappropriate the organizer's property, defeating permanent injunctions.
- **PROOF:** National Basketball Ass'n v. Motorola, Inc. (2d Cir. Jan. 30, 1997) — permanent injunction against SportsTrax pagers and AOL data feed reversed ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MEDIA-072` — companion_app_ad_claims (`PRIMARY`)
- **DON'T:** DO NOT pursue Lanham Act false-advertising claims against a real-time companion scoreboard or data product over non-material marketing misstatements.
- **WHEN:** When challenging a third-party live-data device or online companion service under federal false-advertising law.
- **WHY:** Under Second Circuit precedent, promotional misstatements that are not material to consumer behavior fail to establish a Lanham Act violation, resulting in affirmance of claim dismissal.
- **PROOF:** National Basketball Ass'n v. Motorola, Inc. (2d Cir. Jan. 30, 1997) — NBA's Lanham Act cross-appeal dismissal affirmed ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MEDIA-073` — eula_forum_selection (`PRIMARY`)
- **DON'T:** NEVER rely on an unvetted EULA forum-selection clause alone to establish personal jurisdiction over a foreign corporate licensee in U.S. court.
- **WHEN:** When suing an out-of-country enterprise licensee for copyright infringement in the software licensor's home U.S. federal district.
- **WHY:** If the court finds the license agreement's forum-selection clause unenforceable against the foreign defendant and no independent constitutional basis for personal jurisdiction exists, the entire copyright action is dismissed at the pleading stage for lack of personal jurisdiction.
- **PROOF:** Micro Focus (US), Inc. v. Bell Canada, 686 F. Supp. 2d 564 (D. Md. 2010) — dismissed for lack of personal jurisdiction ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MEDIA-074` — asset_scraping_client_auth (`PRIMARY`)
- **DON'T:** NEVER run automated retrieval programs against a competing vendor's servers to copy linked databases and images merely because the mutual client asserts data ownership.
- **WHEN:** When migrating a client's catalogs, images, or structured media off a prior vendor's hosted database during a contract dispute.
- **WHY:** Where a vendor transforms raw client files into a searchable database with linked data and images and ownership is contested, client authorization to extract the data does not automatically defeat computer-trespass and copyright-infringement claims on summary judgment.
- **PROOF:** Snap-On Business Solutions Inc. v. O'Neil & Associates, Inc., 708 F. Supp. 2d 669 (N.D. Ohio 2010) — summary judgment denied in part ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MEDIA-075` — cross_studio_code_licensing (`PRIMARY`)
- **DON'T:** NEVER build and publish a commercial mobile game from legacy studio code across separate corporate and publishing entities without unified, clean IP chain of title.
- **WHEN:** When adapting code, art, and game mechanics from earlier studio projects across co-owned domestic/foreign entities and external distributors.
- **WHY:** Blurring code derivation (e.g., adapting Fairy Farm code into Pussy-Ville/Cat Story across Russian and U.S. entities) while a third party licenses distribution rights leads to fragmented ownership disputes and dismissal of plaintiffs' claims in federal court.
- **PROOF:** Epikhin v. Game Insight North America (N.D. Cal. Nov. 11, 2015) — Cat Story / Pussy-Ville ownership claims dismissed ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MEDIA-076` — archival_documentary_publicity (`PRIMARY`)
- **DON'T:** NEVER bring right-of-publicity, consumer-confusion, or unjust-enrichment claims expecting to block theme-based archival films shot with dedicated storytelling cameras.
- **WHEN:** When event participants challenge historical highlight or documentary compilations built from dedicated production camera footage.
- **WHY:** Theme-based compilations using dedicated camera operators who choose what and whom to feature to tell the story of the game—distinct from broadcast feeds—defeated former players' publicity, confusion, and unjust-enrichment claims completely on summary judgment.
- **PROOF:** Dryer v. National Football League (D. Minn. Oct. 10, 2014) — summary judgment granted to NFL on all claims across 47–91 NFL Films productions ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MEDIA-077` — virtual_economy_securities (`PRIMARY`)
- **DON'T:** NEVER issue or sell purchasable "virtual shares" in a cyberspace-only enterprise assuming a "fantasy investment game" entertainment label exempts the system from federal securities laws.
- **WHEN:** When operating an online game or web platform that sells virtual shares or investment-like digital assets in a cyberspace-only enterprise to Internet users for entertainment.
- **WHY:** Courts apply a substance-over-form test rather than accepting the operator's game framing; merely labeling a website as a "fantasy investment game" does not negate federal securities law applicability, allowing the SEC's allegations to state a triable securities claim and survive dismissal.
- **PROOF:** Securities and Exchange Commission v. SG Ltd., 265 F.3d 42 (1st Cir. 2001) (reversing 142 F. Supp. 2d 126 dismissal of SEC complaint against Dominican corporation SG Ltd. and SG Trading Ltd.) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MEDIA-078` — copyright_bankruptcy_liability (`PRIMARY`)
- **DON'T:** NEVER assume personal bankruptcy will discharge a monetary judgment entered against you for copyright infringement.
- **WHEN:** When an individual creator or developer incurs a civil judgment for copyright infringement and subsequently seeks debt discharge in bankruptcy proceedings.
- **WHY:** Under 11 U.S.C. § 523(a)(6), the Bankruptcy Code bars discharge of debts resulting from "willful and malicious" injury by the debtor; courts can affirm summary judgment holding a copyright infringement judgment nondischargeable even when the debtor contends the infringing conduct was not willful and malicious.
- **PROOF:** In re John William Hibbs (Demetrios James Sophos v. John William Hibbs), 122 F.3d 1071 (9th Cir. 1997) (affirming BAP and Bankruptcy Court summary judgment of nondischargeability under 11 U.S.C. § 523(a)(6)) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MEDIA-079` — copyright_preemption (`PRIMARY`)
- **DON'T:** NEVER rely on state common-law tort theories as parallel claims to recover for alleged copying of creative works in films, books, or adaptations.
- **WHEN:** When asserting or defending creative-work infringement claims alleging unauthorized reproduction or adaptation across media such as books, films, and novelizations.
- **WHY:** The federal Copyright Act (17 U.S.C. § 101 et seq.) preempts overlapping common-law tort theories, causing those tort claims to be dismissed either as statutorily preempted or for failure to state a claim.
- **PROOF:** Whitehead v. Paramount Pictures Corp., 53 F. Supp. 2d 38 (D.D.C. 1999) (granting summary judgment to Paramount Pictures, Disney, Time Warner, and co-defendants on Copyright Act and common-law claims) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MEDIA-080` — copyright_litigation_risk (`PRIMARY`)
- **DON'T:** NEVER file a creative-work copyright infringement suit expecting a Fed. R. Civ. P. 56(f) discovery motion to block early summary judgment when works lack substantial similarity.
- **WHEN:** When suing media studios, publishers, or distributors for copyright infringement over derivative films or novelizations without clear substantial similarity between the works.
- **WHY:** A court can evaluate the works directly and grant summary judgment to defendants for lack of substantial similarity notwithstanding a pending Rule 56(f) discovery motion, exposing the losing plaintiff to prevailing-party attorneys' fees and costs motions under 17 U.S.C. § 505.
- **PROOF:** Whitehead v. Paramount Pictures Corp., 53 F. Supp. 2d 38 (D.D.C. 1999) (granting summary judgment for lack of substantial similarity over BAD COMPANY and MISSION: IMPOSSIBLE; Time Warner, Warner Bros., and HBO moved for fees and costs under 17 U.S.C. § 505) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MEDIA-081` — gaming_hardware_forfeiture (`PRIMARY`)
- **DON'T:** NEVER treat a trial-court dismissal returning seized video gaming machines as final if the court bypassed the statutory rule-to-show-cause and responsive-pleading sequence.
- **WHEN:** When contesting civil forfeiture of video draw poker machines, coin-operated gaming cabinets, or co-located currency on leased premises under the Florida Contraband Forfeiture Act (Fla. Stat. §§ 932.701-.704).
- **WHY:** Departures from the mandatory statutory forfeiture sequence—verified petition for rule to show cause, ex parte issuance, service on all ownership and security-interest claimants, responsive pleading with affirmative defenses, and a forfeiture hearing—render a dismissal premature and require appellate reversal of the order returning the confiscated property.
- **PROOF:** In re Forfeiture of the Following Described Property Six Video Draw Poker Machines (Fla. 1st DCA June 9, 1989) (reversing dismissal returning six video draw poker machines, twelve slot machines, five coin-operated slot machines, jewelry, and $602.11) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MEDIA-003` — entertainment_finance (`ENCYC`)
- **DON'T:** NEVER sign film, television, music, or video profit-sharing or royalty agreements defined against "net profit" rather than gross revenue.
- **WHEN:** Profit-participation, royalty, or co-financing contracts between entertainment studios/distributors and talent, producers, or external investors.
- **WHY:** Studios can legally and structurally allocate inflated project expenditures against a production's ledger to reduce or eliminate reported net profit on paper, zeroing out net-profit-pegged payouts regardless of commercial performance unless contested in court.
- **PROOF:** Hollywood accounting practices across major entertainment studios routinely wipe out reported net profits on profitable releases, triggering lawsuits by writers, actors, producers, and investors. ([source](https://en.wikipedia.org/wiki/Hollywood_accounting))

### `MEDIA-004` — entertainment_finance (`ENCYC`)
- **DON'T:** DO NOT inflate project expenditures ("Hollywood accounting") to eliminate net-profit royalty payouts and tax obligations on commercial media releases.
- **WHEN:** Corporate studio accounting on film, TV, music, or video projects subject to third-party net-profit royalties or profit-sharing agreements.
- **WHY:** Opaque cost inflation creates actionable breach-of-contract and accounting-fraud exposure when talent, producers, or investors audit the books, resulting in adverse court judgments and massive damage awards.
- **PROOF:** Multiple Hollywood accounting lawsuits brought against entertainment corporations have succeeded in court, resulting in hundreds of millions of dollars in awarded damages. ([source](https://en.wikipedia.org/wiki/Hollywood_accounting))

### `MEDIA-005` — live_service_architecture (`ENCYC`)
- **DON'T:** NEVER ship a game whose core playability depends exclusively on publisher-hosted remote servers without an offline mode or self-hosted server path.
- **WHEN:** Online-only multiplayer or live-service titles requiring continuous remote server connectivity to launch or play.
- **WHY:** Centralized server authentication and world-state execution create a hard single point of failure; once the publisher sunsets servers for financial or lifecycle reasons, every client copy loses its required runtime authority and is permanently bricked.
- **PROOF:** BioWare / Electronic Arts' Anthem (2019–2026): when EA shut down Anthem's servers on January 12, 2026, the game became permanently unplayable despite over 5 million lifetime copies sold. ([source](https://en.wikipedia.org/wiki/Anthem_%28video_game%29))

### `MEDIA-006` — mmorpg_live_ops (`ENCYC`)
- **DON'T:** DO NOT rely on partial live hotfixes or voluntary player quarantine to halt a self-replicating state bug once adversarial griefers actively spread it.
- **WHEN:** Active multiplayer world contagion where malicious players intentionally contract and transport a debuff into population centers.
- **WHY:** Griefers deliberately exploit remaining transmission edges faster than incremental hotfixes can patch individual vectors, keeping the infection alive in persistent entity state until a hard server reset purges all active instances simultaneously.
- **PROOF:** World of Warcraft's Corrupted Blood incident (2005): after multiple failed hotfixes, Blizzard ended the pandemic only via a full server hard reset plus a patch blocking companion infection. ([source](https://en.wikipedia.org/wiki/Corrupted_Blood_incident))

### `MEDIA-007` — mmorpg_state_machines (`ENCYC`)
- **DON'T:** DO NOT allow player-summoned companions to retain combat or raid debuffs in suspended state across deactivation and reactivation.
- **WHEN:** MMORPGs with zone-scoped proximity debuffs and dismissible player pets or temporary entities.
- **WHY:** Deactivating an infected pet inside a raid freezes its debuff state and bypasses boss-death or zone-exit cleansing; reactivating that pet inside densely populated non-combat hubs reintroduces live proximity contagion outside the quarantined encounter.
- **PROOF:** World of Warcraft's Corrupted Blood incident (Blizzard Entertainment, Zul'Gurub patch, September 13 – October 8, 2005). ([source](https://en.wikipedia.org/wiki/Corrupted_Blood_incident))

### `MEDIA-008` — mmorpg_state_machines (`ENCYC`)
- **DON'T:** DO NOT permit proximity-transmitted infectious debuffs to attach to unkillable or non-combat NPCs without automatic clearance or immunity.
- **WHEN:** Persistent multiplayer worlds where stationary or non-combat NPCs share proximity-trigger radiuses with players in safe hubs.
- **WHY:** Unlike players whose death or logout removes them as transmission nodes, unkillable NPCs survive the debuff indefinitely in high-traffic hubs, converting into permanent asymptomatic reservoirs that continuously reinfect passing players.
- **PROOF:** World of Warcraft's Corrupted Blood incident (Blizzard Entertainment, September–October 2005): city NPCs functioned as persistent asymptomatic carriers. ([source](https://en.wikipedia.org/wiki/Corrupted_Blood_incident))

### `MEDIA-009` — multiplayer_netcode (`ENCYC`)
- **DON'T:** DO NOT instantaneously snap a predicted object's position to the server update for minor desyncs, and DO NOT interpolate gradually when desync exceeds error threshold epsilon.
- **WHEN:** Real-time networked games running local client-side prediction against authoritative remote server updates.
- **WHY:** Instantaneous correction on every small divergence produces jarring visual snapping/teleportation, whereas smooth step-delta interpolation across errors larger than epsilon leaves the client visibly diverged from authoritative server truth for too long.
- **PROOF:** Standard multiplayer client-side prediction smoothing algorithms balancing error threshold epsilon against maximum interpolation step delta. ([source](https://en.wikipedia.org/wiki/Client-side_prediction))

### `MEDIA-010` — multiplayer_netcode (`ENCYC`)
- **DON'T:** DO NOT omit monotonically ordered input sequence numbers and local input copies when pairing client-side prediction with server reconciliation.
- **WHEN:** High-latency client-server games where the client predicts movement locally before server acknowledgment.
- **WHY:** When an authoritative server snapshot arrives, the client cannot tell which local inputs were already integrated by the server unless the update echoes the last processed sequence number, causing the client either to snap backward into stale positions or double-apply already-processed inputs.
- **PROOF:** Authoritative server reconciliation architectures in networked action games using sequence-numbered input streams. ([source](https://en.wikipedia.org/wiki/Client-side_prediction))

### `MEDIA-011` — multiplayer_netcode (`ENCYC`)
- **DON'T:** NEVER place players on opposite sides of the Earth on a single authoritative server for real-time twitch gameplay such as first-person shooters or fighting games.
- **WHEN:** Real-time twitch multiplayer genres requiring <100 ms total round-trip latency (and ideally <20 ms / 50 Hz) across intercontinental or antipodal player pairs.
- **WHY:** Signal propagation across half the globe imposes a hard 133 ms physical speed-of-light latency floor before adding router header processing, queuing, serial transmission, or congestion jitter—guaranteeing degraded responsiveness and unplayable twitch combat.
- **PROOF:** Telecommunications propagation physics dictate a 133 ms theoretical minimum ping between antipodal endpoints, exceeding the 100 ms (10 Hz) general playability ceiling and far above the <20 ms (50 Hz) target for twitch genres. ([source](https://en.wikipedia.org/wiki/Lag_%28computing%29))

### `MEDIA-020` — virtual_economies (`ENCYC`)
- **DON'T:** DO NOT deploy chance-based paid loot boxes in games accessible to minors or connected to gray-market skin-gambling item liquidity.
- **WHEN:** Games offering randomized real-money virtual item drops where minors participate or items can be traded on external skin-gambling markets.
- **WHY:** External cash-out markets convert randomized paid drops into de facto wagering instruments, crossing statutory definitions of gambling and triggering national gambling-law regulation and legal liability.
- **PROOF:** Global regulatory crackdowns classifying loot boxes linked to youth exposure and gray-market skin gambling under national gambling laws. ([source](https://en.wikipedia.org/wiki/Loot_box))

## Tier A — Empirical Failure Modes & Postmortems (49)

### `MEDIA-021` — anti_cheat_architecture (`PRIMARY`)
- **DON'T:** DO NOT expose an atomic REST API backend for a browser strategy/simulation game and expect client-side anti-bot defenses to stop automation.
- **WHEN:** Online multiplayer games built as browser front-ends issuing discrete HTTP actions (e.g., "build thing A on location X") over open REST APIs.
- **WHY:** With zero control over the user's machine and an open HTTP API, botters outnumber developers and work full-time against safeguards; even invasive memory/filesystem scanners (like Steam's) fail to stop all bots, while escalating ad-hoc checks turns the codebase into fragile, error-prone friction for legitimate users.
- **PROOF:** Browser-based REST API strategy game anti-botting analysis citing Steam's memory/filesystem scanning limits and developer-vs-botter asymmetry. ([source](https://gamedev.stackexchange.com/a/99115))

### `MEDIA-022` — anti_cheat_architecture (`PRIMARY`)
- **DON'T:** DO NOT escalate technical anti-bot obfuscation and challenge difficulty when a commercial black market exists for bots.
- **WHEN:** Multiplayer games where third parties or players monetize working automation scripts.
- **WHY:** Raising the engineering cost of building a bot increases the scarcity value and commercial profit margin of working bots—and simultaneously attracts hobbyists motivated by breaking difficult protections—creating a losing arms race.
- **PROOF:** Online multiplayer API anti-botting incentive analysis (commercial bot black-market pricing under escalating safeguard complexity). ([source](https://gamedev.stackexchange.com/a/99115))

### `MEDIA-023` — competitive_meta_balance (`PRIMARY`)
- **DON'T:** DO NOT assume multi-strategy parity observed across ~12 internal QA testers and ~100 beta testers will survive public launch.
- **WHEN:** Shipping competitive multiplayer games to thousands or millions of players (LoL/Dota 2 scale) with diverse strategic options.
- **WHY:** Public playerbases scrutinize mechanics at vastly greater scale, cross-pollinate tricks encountered in matches, and publish cumulative analyses via forums and wikis, rapidly isolating and converging on any strategy with even a marginal optimization edge.
- **PROOF:** League of Legends and Dota 2 post-patch meta convergence despite Riot's Runes system and pre-release QA/beta testing. ([source](https://gamedev.stackexchange.com/a/162761))

### `MEDIA-024` — competitive_meta_balance (`PRIMARY`)
- **DON'T:** DO NOT attempt to sustain multiple viable strategies in competitive multiplayer solely through independent numerical balancing without asymmetric counter-play.
- **WHEN:** Designing competitive multiplayer mechanics, loadouts, or build trees exposed to crowd-sourced optimization.
- **WHY:** Any transitive numerical system can be solved to a single optimal strategy; only intransitive rock-paper-scissors loops (Strategy A beats B, B beats C, C beats A) create mind games rooted in human psychology, which cannot be statically optimized into one dominant build.
- **PROOF:** Competitive multiplayer meta-collapse analysis contrasting Riot Games' LoL Rune tuning with intransitive rock-paper-scissors strategy loops. ([source](https://gamedev.stackexchange.com/a/162761))

### `MEDIA-026` — economy_item_design (`PRIMARY`)
- **DON'T:** NEVER balance late-game encounters to be impassable unless the player hoarded earlier rare one-shot items.
- **WHEN:** Tuning late-game boss or dungeon difficulty in games where earlier rare one-shot consumables could be freely spent.
- **WHY:** Without explicit designer rules forbidding early consumption, players who actually used their one-shots as intended earlier hit an unwinnable progression wall late in the run through no fault of their own.
- **PROOF:** As analyzed in RPG consumable design, gating late-game difficulty behind previously granted rare one-shots softlocks ("bones") players who spent them earlier without being warned to save them. ([source](https://gamedev.stackexchange.com/a/55567))

### `MEDIA-029` — game_ai_design (`PRIMARY`)
- **DON'T:** DO NOT let FPS or action enemy AI aim and fire immediately on unobstructed line-of-sight checks without deliberate human-limitation modeling.
- **WHEN:** Real-time action or first-person shooter AI operating on exact engine world-state coordinates and frame-rate polling.
- **WHY:** Computer agents lack human sensory latency, fatigue, and motor error, so unconstrained optimal logic snaps and hits with 100% accuracy on the first frame a single pixel of the player becomes visible—replicating an unbeatable multiplayer aimbot and destroying player agency.
- **PROOF:** The minimal FPS targeting loop (if lineIsUnobstructed -> rotateTowards -> shoot) exhibits exact aimbot behavior unless artificially degraded with delayed reaction, limited perception, inattentiveness, and aim inaccuracy. ([source](https://gamedev.stackexchange.com/a/149710))

### `MEDIA-038` — multiplayer_netcode (`PRIMARY`)
- **DON'T:** DO NOT broadcast full world-state snapshots to every client on each simulation turn.
- **WHEN:** Server-authoritative multiplayer games syncing nearby world state every turn (e.g., 30ms to 300ms intervals).
- **WHY:** Transmitting static or unchanged entity state every tick saturates bandwidth; send full perceptions only on login and zone entry, then send differential perceptions containing only modified attributes of changed objects plus object spawns and removals.
- **PROOF:** Arianne Project / Marauroa framework and Stendhal 2D RPG (300ms turn interval full-perception vs differential-perception sync). ([source](https://gamedev.stackexchange.com/a/1624))

### `MEDIA-039` — qa_tooling (`PRIMARY`)
- **DON'T:** NEVER omit debug cheat tools (noclip/fly, invulnerability, insta-kill, resource/item spawning) during development out of fear they will trivialize gameplay.
- **WHEN:** Active development and testing of multi-stage games or large-team pipelines before progression, combat, and economy logic are bug-free.
- **WHY:** Without rule-breaking shortcuts to bypass a glitched trigger or overtuned bottleneck, a single localized progression bug halts all testing of every downstream level, purchaseable, and quest until a fix lands.
- **PROOF:** Production QA practice identifies missing bypass cheats as a direct multiplier of "walkthrough breaks"—deadlocking other developers and testers when a single broken puzzle door, encounter, or economy gate blocks downstream content. ([source](https://gamedev.stackexchange.com/a/150564))

### `MEDIA-040` — qa_tooling (`PRIMARY`)
- **DON'T:** NEVER sign off on game progression or economy balance using only cheat-enabled playtests.
- **WHEN:** QA verification and release readiness checks on builds where developers routinely use debug toggles or resource cheats.
- **WHY:** Debug shortcuts bypass exact collision boundaries, combat lethality, and currency-earning curves, hiding progression softlocks and broken dependency states that only surface during unassisted play.
- **PROOF:** Development cheat workflows require follow-up cheat-free playthroughs specifically to verify that uncheated progression works and isn't masked by noclip, invulnerability, or spawned currency. ([source](https://gamedev.stackexchange.com/a/150564))

### `MEDIA-043` — virtual_economy (`PRIMARY`)
- **DON'T:** DO NOT operate a fixed-supply virtual currency economy without continuous, offline-ticking holding costs or depreciation sinks.
- **WHEN:** Fixed-cap MMO economies (e.g., 100 players sharing 1,000,000 gold) once early earners reach steady-state gear or abandon characters.
- **WHY:** In a zero-minting economy, every unit of currency held by non-spending steady-state hoarders ("Scrooge McDucks") or dormant accounts is permanently locked out of circulation; without periodic gear wear/repairs, property/mount upkeep, or wealth taxes that trickle even while offline, active liquidity starves.
- **PROOF:** Fixed-currency small-scale MMO economy model (1M gold / 100-player server cap and 9k gold / 9-player playtest; gear wear/repair, luxury/property taxes, and offline banking/wealth fees). ([source](https://gamedev.stackexchange.com/a/162403))

### `MEDIA-044` — virtual_economy (`PRIMARY`)
- **DON'T:** DO NOT implement uncapped PvP wealth theft as an anti-hoarding redistribution mechanic in a virtual economy.
- **WHEN:** Allowing players to steal currency from active or sleeping/offline characters to force hoarded wealth back into circulation.
- **WHY:** Without a strict cap fixed as a percentage of current wealth per timeframe, coordinated groups can gang up on a target and wipe out 100% of their wealth, causing total player ruin instead of creating proportional incentives to target misers and spend cash on security.
- **PROOF:** Fixed-currency MMO anti-hoarding design model (percentage-capped wealth theft per timeframe plus spendable security defenses for sleeping/offline camps). ([source](https://gamedev.stackexchange.com/a/162403))

### `MEDIA-045` — virtual_economy (`PRIMARY`)
- **DON'T:** DO NOT rely solely on monster or mineral respawn timers to prevent currency inflation in an MMORPG with farmable spawns.
- **WHEN:** Persistent online worlds where players can continuously farm respawning monsters and resource nodes indefinitely.
- **WHY:** Respawn timers only throttle the injection rate of raw currency and materials, not cumulative money supply, so total currency expands without bound unless permanently removed via non-recoverable money sinks (PvP asset destruction, consumables like ammo/potions/food, and recurring upkeep/rent).
- **PROOF:** EVE Online virtual economy currency sinks (full PvP ship/item destruction only partially offset by insurance, plus office rent, station fuels, and ammunition). ([source](https://gamedev.stackexchange.com/a/1099))

### `MEDIA-046` — virtual_economy (`PRIMARY`)
- **DON'T:** DO NOT allow upgraded, enchanted, and gem-socketed gear to remain indefinitely tradable after players outlevel it.
- **WHEN:** Loot- and crafting-driven RPGs where players apply enchantments or gems to gear and later replace it with superior items.
- **WHY:** If superseded upgraded gear stays tradable, both the base item and all attached crafting value remain in circulation and compound market inflation; Bind-on-Pickup/Bind-on-Equip and destructive upgrades/sub-par recycling permanently retire items and their sunk value at the moment players celebrate new loot.
- **PROOF:** World of Warcraft Bind-on-Pickup / Bind-on-Equip item binding and upgrade/sub-par recycling value destruction mechanics. ([source](https://gamedev.stackexchange.com/a/1099))

### `MEDIA-056` — virtual_economy_taxation (`PRIMARY`)
- **DON'T:** NEVER assume an in-game marketplace transaction tax will reduce trading volume for items priced at tax boundaries.
- **WHEN:** Implementing or adjusting a transaction tax in a large-scale MMO player marketplace (e.g., Grand Exchange).
- **WHY:** Causal inference on Old School RuneScape's market intervention found that introducing a transaction tax did not meaningfully affect the trading volume of items situated at the tax boundaries.
- **PROOF:** Market Interventions in a Large-Scale Virtual Economy (Old School RuneScape transaction tax study) ([source](http://arxiv.org/abs/2210.07970v1))

### `MEDIA-057` — virtual_economy_item_sinks (`PRIMARY`)
- **DON'T:** DO NOT deploy an automated developer-run item sink expecting it to curb luxury prices or suppress trade volume.
- **WHEN:** Operating a large-scale virtual economy where developer interventions systematically remove existing items from player circulation.
- **WHY:** Causal inference analysis of Old School RuneScape demonstrates that the item sink actively contributed to price inflation of luxury goods without reducing overall trade volume.
- **PROOF:** Market Interventions in a Large-Scale Virtual Economy (Old School RuneScape item sink study) ([source](http://arxiv.org/abs/2210.07970v1))

### `MEDIA-058` — virtual_economy_rmt_mitigation (`PRIMARY`)
- **DON'T:** NEVER rely on legitimate in-game transaction taxes or item sinks as an effective lever to disrupt illicit gold trading.
- **WHEN:** Designing virtual economy market interventions in an MMO experiencing active third-party real-money / illicit gold trading.
- **WHY:** Empirical evidence from Old School RuneScape shows that the illicit gold trading market remained relatively unaffected by the implemented in-game transaction tax and item sink interventions.
- **PROOF:** Market Interventions in a Large-Scale Virtual Economy (Old School RuneScape illicit gold market analysis) ([source](http://arxiv.org/abs/2210.07970v1))

### `MEDIA-059` — game_progression_balancing (`PRIMARY`)
- **DON'T:** NEVER bind both human and AI players to a single monolithic asset dependency graph when AI assets can vastly outnumber human assets.
- **WHEN:** Balancing strategy or progression games where skillful AI opponents accumulate overwhelmingly more assets than human players.
- **WHY:** A monolithic shared dependency graph makes the asset acquisition sequence completely foreseeable and renders game balancing impossible once AI asset counts overwhelmingly outnumber human players; balancing requires a parallel AI dependency graph coupled via adjustable support dependencies.
- **PROOF:** Developing Parallel Dependency Graph In Improving Game Balancing ([source](http://arxiv.org/abs/1301.6262v1))

### `MEDIA-060` — automated_game_balancing (`PRIMARY`)
- **DON'T:** NEVER use a single-objective optimization target when automatically balancing game decks or asymmetric rulesets.
- **WHEN:** Building automated simulation-based game balancing pipelines for card or strategy games (e.g., Top Trumps or RTS decks).
- **WHY:** Gameplay fairness (e.g., win rate) and excitement (e.g., average number of tricks) are distinct objectives that cannot be captured by a single-objective method; a multi-objective evolutionary algorithm is required to match or outperform published decks.
- **PROOF:** Demonstrating the Feasibility of Automatic Game Balancing (Top Trumps single-objective vs. multi-objective comparison) ([source](http://arxiv.org/abs/1603.03795v1))

### `MEDIA-061` — automated_game_balancing (`PRIMARY`)
- **DON'T:** DO NOT optimize parameterized game rules from uniform small-sample LLM self-play rollouts without adaptive sampling and multi-hundred-game validation.
- **WHEN:** Tuning multi-parameter asymmetric game rulebooks (e.g., 12 parameters in CivMini) using LLM agents reading textual rules.
- **WHY:** LLM self-play yields noisy estimates of faction win rates; reliably converging to near-even empirical win rates requires surrogate Bayesian optimization with Expected-Improvement adaptive sampling to focus rollouts on promising candidates plus 200- to 300-game independent evaluations.
- **PROOF:** RuleSmith: Multi-Agent LLMs for Automated Game Balancing (CivMini 200- and 300-game evaluations) ([source](http://arxiv.org/abs/2602.06232v2))

### `MEDIA-062` — economy_hyperinflation_modeling (`PRIMARY`)
- **DON'T:** NEVER fit a single static set of nonlinear-feedback inflation parameters across a time series that includes an economic policy change.
- **WHEN:** Modeling or forecasting hyperinflation spirals across episodes where monetary rules or market policies shift mid-series.
- **WHY:** Consistent with the Lucas critique observed in Brazil's hyperinflation data, policy changes alter the underlying model parameters mid-episode, invalidating any single-parameter-set fit across the full trajectory.
- **PROOF:** Hyperinflation in Brazil, Israel, and Nicaragua revisited (Brazil episode and Lucas critique) ([source](http://arxiv.org/abs/1601.00092v3))

### `MEDIA-066` — economy_hyperinflation_modeling (`PRIMARY`)
- **DON'T:** DO NOT fit an unsegmented power-law finite-time singularity curve to price series contaminated by a crossover into a stationary regime.
- **WHEN:** Testing multi-decade or stabilized hyperinflation trajectories for pure super-exponential singularity signatures.
- **WHY:** Unlike pure singularity episodes in Germany, Hungary, Peru, and Bolivia, data from Brazil, Israel, and Nicaragua show that crossovers toward a stationary regime significantly contaminate super-exponential growth and break pure power-law singularity fits.
- **PROOF:** Finite-Time Singularity Signature of Hyperinflation (Brazil, Israel, and Nicaragua crossover contamination) ([source](http://arxiv.org/abs/physics/0301007v1))

### `MEDIA-082` — transport_protocol_selection (`PRIMARY`)
- **DON'T:** DO NOT use TCP for real-time multiplayer state updates where newer packets supersede older ones.
- **WHEN:** Sending high-frequency game updates (e.g., player aim or position) over WiFi or congested links with packet loss.
- **WHY:** TCP guarantees strict reliable in-order delivery; if packet 1 drops, TCP blocks delivery of packet 2 until loss detection, retransmission request, and retransmission arrival complete, whereas UDP discards the stale update and processes packet 2 immediately.
- **PROOF:** TCP head-of-line retransmission stall breakdown vs UDP superseding state updates under WiFi/concurrent-transfer packet loss (0.01%+ one-way loss) ([source](https://gamedev.stackexchange.com/questions/120054/is-udp-still-better-than-tcp-for-data-heavy-realtime-games))

### `MEDIA-083` — custom_udp_reliability (`PRIMARY`)
- **DON'T:** NEVER reimplement strict reliable, strictly ordered delivery for all packets on top of UDP.
- **WHEN:** Designing network messaging where every single packet must arrive and be processed in exact send order.
- **WHY:** Reconstructing TCP's full acknowledgment, timeout, and strict ordering guarantees in application-level UDP code incurs identical retransmission stalls without kernel TCP optimizations, making the custom layer slower than native TCP.
- **PROOF:** Transport protocol analysis showing user-space reliable-ordered UDP reconstructing TCP timeouts/retransmissions performs slower than native TCP ([source](https://gamedev.stackexchange.com/questions/120054/is-udp-still-better-than-tcp-for-data-heavy-realtime-games))

### `MEDIA-084` — server_authority_validation (`PRIMARY`)
- **DON'T:** NEVER trust client-reported movement or route state as authoritative to minimize perceived network lag.
- **WHEN:** Implementing client-side movement prediction and collision checks in competitive multiplayer or MMO arenas.
- **WHY:** When the server defers to client state to mask latency, modified clients can spoof illegal positions or pathing shortcuts that bypass map geometry constraints; the server must remain authoritative and override conflicting client predictions.
- **PROOF:** World of Warcraft Warsong Gulch flag-carrier route exploit & Arianne/Marauroa 'the server is always right' architecture ([source](https://gamedev.stackexchange.com/questions/249/how-to-write-a-network-game))

### `MEDIA-085` — p2p_session_architecture (`PRIMARY`)
- **DON'T:** DO NOT ship a peer-to-peer multiplayer engine for drop-in/drop-out sessions or MMO/FPS worlds without host-migration and full-state peer sync.
- **WHEN:** Building serverless or host-mediated P2P multiplayer where players join/leave mid-match or worlds exceed small lobby bounds.
- **WHY:** Unlike client-server where only one server holds world state and clients act as predicting renderers, P2P requires every peer to hold and synchronize the full world state continuously, and host departure kills the match unless full host-migration is implemented.
- **PROOF:** Architectural constraint of P2P lobby vs drop-in/drop-out host-migration and full-world peer synchronization across console/strategy engines ([source](https://gamedev.stackexchange.com/questions/3887/how-can-i-make-a-peer-to-peer-multiplayer-game))

### `MEDIA-086` — multiplayer_physics_latency (`PRIMARY`)
- **DON'T:** DO NOT design core real-time multiplayer gameplay around exact, discrepancy-free coupled physics across networked clients.
- **WHEN:** Synchronizing fast physics-driven sandboxes or shooters where server updates arrive at ~100ms intervals over non-zero latency.
- **WHY:** Accurate physics depends instantaneously on the combined actions of all players, yet 100ms+ client-to-server-to-client transit lets players change direction twice before other clients receive their state, making discrepancy-free real-time multiplayer physics impossible.
- **PROOF:** 100ms server-broadcast physics divergence analysis for 2D physics-driven multiplayer sandboxes and shooters ([source](https://gamedev.stackexchange.com/questions/6645/lag-compensation-with-networked-2d-games))

### `MEDIA-087` — delta_compression_quantization (`PRIMARY`)
- **DON'T:** DO NOT serialize position deltas as 32-bit floats, broadcast stationary entities, or truncate kilometer-scale absolute coordinates directly to 8-bit bytes.
- **WHEN:** Compressing entity transforms across multi-kilometer multiplayer worlds where per-tick movement is bounded to a few meters.
- **WHY:** Sending a Vector3 delta as three 32-bit floats consumes the same 96 bits as full state, while quantizing kilometer-wide absolute floats to 8 bits creates visible precision jitter; savings require omitting stationary entities and packing bounded per-tick deltas (e.g., <=200cm/tick) into 8-bit fixed-point.
- **PROOF:** 96-bit float Vector3 delta non-compression trap vs 8-bit fixed-point per-tick velocity-bounded delta encoding (2^8=256 for 200cm max) ([source](https://gamedev.stackexchange.com/questions/141099/how-does-delta-compression-reduce-the-amount-of-data-sent-over-the-network))

### `MEDIA-088` — mmo_spatial_partitioning (`PRIMARY`)
- **DON'T:** DO NOT keep distant world pickups resident in active memory, tick their animations, or run linear per-frame distance checks across all world drops.
- **WHEN:** Running persistent open-world or voxel MMOs where terrain digging or combat continuously spawns thousands of small pickup entities across kilometers.
- **WHY:** Ticking rotations, GPU submissions, and O(N) proximity checks for objects kilometers outside player interaction range wastes massive CPU/GPU frame budget; distant chunks and entities must be suspended to disk and queried via spatial hashing or multi-dimensional trees.
- **PROOF:** Minecraft-style terrain-digging pickup explosion analysis requiring disk suspension and spatial hash or multi-dimensional tree lookups ([source](https://gamedev.stackexchange.com/questions/150463/how-to-handle-a-large-number-of-pickups-in-a-mmo-game))

### `MEDIA-089` — input_packet_cadence (`PRIMARY`)
- **DON'T:** NEVER transmit continuous "key is still pressed" packets on every rendered client frame while a player holds a movement key.
- **WHEN:** Streaming player locomotion input from client to authoritative server in a real-time FPS.
- **WHY:** Sending redundant held-state packets every frame needlessly saturates bandwidth; transmitting discrete press and release transition events—or fixed-interval velocity/position deltas verified by the server—maintains responsiveness without per-frame packet flooding.
- **PROOF:** Real-time FPS input protocol breakdown comparing per-frame held-key flooding against press/release edge events and velocity deltas ([source](https://gamedev.stackexchange.com/questions/74655/what-to-send-to-server-in-real-time-fps-game))

### `MEDIA-090` — mmo_state_persistence (`PRIMARY`)
- **DON'T:** NEVER rely solely on saving MMO character state on player disconnection instead of executing periodic world-saves.
- **WHEN:** Operating persistent multi-hour MMO sessions with player-to-player item trading and inventory mutations.
- **WHY:** If the server crashes, save-on-disconnect wipes entire multi-hour play sessions and enables item duplication/deletion: if two players trade and only one logs out before a crash, the un-saved player rolls back to login state while the other keeps the post-trade state.
- **PROOF:** MMO trade-before-crash item duplication/deletion rollback bug when character persistence occurs only on disconnect ([source](https://gamedev.stackexchange.com/questions/147003/whats-the-performance-benefit-of-saving-all-logged-in-characters-in-mmos-in-reg))

### `MEDIA-091` — client_side_save_security (`PRIMARY`)
- **DON'T:** NEVER store authoritative MMO character or inventory data on client machines to reduce server persistence overhead.
- **WHEN:** Designing character save architectures for online multiplayer RPGs or persistent progression games.
- **WHY:** Client-resident character state is trivially exposed to local memory and file tampering; once a single user discovers how to forge stats or items and shares the exploit publicly, cheating proliferates across the entire player population.
- **PROOF:** MMO client-side character persistence exploit vector leading to universal shared save-hacking ([source](https://gamedev.stackexchange.com/questions/147003/whats-the-performance-benefit-of-saving-all-logged-in-characters-in-mmos-in-reg))

### `MEDIA-092` — clock_synchronization (`PRIMARY`)
- **DON'T:** DO NOT depend on UDP-only NTP over WebSockets or interpolate server entity snapshots against uncalibrated local client clocks.
- **WHEN:** Implementing Quake 3-style past-snapshot entity interpolation in TCP/WebSocket browser games.
- **WHY:** NTP uses UDP which WebSockets do not support, and even zero-latency clock skew (e.g., server clock 60s ahead) puts snapshot timestamps 60,000ms in the client's future, breaking interpolation until an initial SNTP-style (server_time - client_time) + RTT/2 offset is applied.
- **PROOF:** 60,000ms snapshot-timestamp skew failure in WebSocket top-down shooter entity interpolation without SNTP half-RTT calibration ([source](https://gamedev.stackexchange.com/questions/93477/how-to-keep-server-client-clocks-in-sync-for-precision-networked-games-like-quak))

### `MEDIA-093` — anti_cheat_client_attestation (`PRIMARY`)
- **DON'T:** NEVER rely on hardcoded message encryption, client certificates, self-computed client CRCs, or hardware dongles to guarantee untampered gameplay.
- **WHEN:** Hardening client-server or web-based multiplayer games against hacked clients and automated bots.
- **WHY:** Anything executed on user hardware—including CRC-checking dongles—can be decompiled and cracked over time, and bots can still drive an official unmodified client via synthetic mouse/click inputs; servers must instead run behavioral pattern recognition (click timing, exact coordinate repeatability, depleted-resource idling).
- **PROOF:** Reverse-engineering failure of CRC-verifying hardware dongles and official-client input-simulation bots in networked games ([source](https://gamedev.stackexchange.com/questions/43430/techniques-to-prevent-non-official-clients-in-network-gaming))

### `MEDIA-094` — state_interpolation_boundaries (`PRIMARY`)
- **DON'T:** DO NOT apply continuous interpolation to discrete critical state events such as player death, chat messages, or turn-based board moves.
- **WHEN:** Synchronizing heterogeneous game state across networked clients over variable-latency links.
- **WHY:** Discrete critical events have no valid intermediate blended values; interpolating them corrupts gameplay semantics or delays fatal state transitions, so they must be dispatched as immediate 'very hard' discrete updates.
- **PROOF:** AAA smartphone/handheld console netcode spectrum separating immediate 'very hard' discrete events from continuous interpolated streams ([source](https://gamedev.stackexchange.com/questions/98025/why-do-some-networked-games-use-interpolation-and-some-use-pathfinding-for-remot))

### `MEDIA-095` — dead_reckoning_reconciliation (`PRIMARY`)
- **DON'T:** NEVER extrapolate remote entity movement from position and velocity vectors without an explicit mismatch contingency handler.
- **WHEN:** Projecting remote player positions ahead of the latest received snapshot over unreliable or sparse links.
- **WHY:** Entities frequently accelerate or change direction between network updates, causing dead-reckoning predictions to diverge from authoritative state; without a defined reconciliation plan when incoming packets contradict extrapolation, remote entities desync or snap erratically.
- **PROOF:** AAA networking production rule for hard-with-inter/extrapolation updates requiring explicit divergence contingency ([source](https://gamedev.stackexchange.com/questions/98025/why-do-some-networked-games-use-interpolation-and-some-use-pathfinding-for-remot))

### `MEDIA-096` — pvp_network_isolation (`PRIMARY`)
- **DON'T:** NEVER connect PvP opponents directly peer-to-peer or include an opponent's IP address in any server stream sent to clients.
- **WHEN:** Operating competitive 1v1 or MMO PvP matches where disconnection determines match victory.
- **WHY:** Exposing an opponent's IP address allows malicious players to launch direct denial-of-service (DoS) attacks against their opponent's connection, knocking them offline to force a disconnect forfeit.
- **PROOF:** Online CCG PvP production postmortem where leaked peer IP addresses enabled targeted DoS disconnect wins ([source](https://gamedev.stackexchange.com/questions/809/how-do-should-mmos-handle-disconnection-during-pvp))

### `MEDIA-025` — console_release_qa (`ENCYC`)
- **DON'T:** DO NOT launch a multi-platform AAA game with severe bugs and glitches on baseline legacy consoles expecting post-launch patches to contain the fallout.
- **WHEN:** Simultaneous cross-generation console launches where last-gen hardware builds (e.g., PS4, Xbox One) ship in an unverified, defect-heavy state.
- **WHY:** Severe platform-level instability violates storefront quality bars and buyer expectations, provoking platform-holder delisting that cuts off digital revenue for months alongside regulatory investigations and investor/consumer class-action litigation.
- **PROOF:** CD Projekt Red's Cyberpunk 2077 (December 2020): severe launch bugs on PS4 and Xbox One led Sony to remove the game from the PlayStation Store (December 2020 – June 2021) and triggered investigations and class-action lawsuits. ([source](https://en.wikipedia.org/wiki/Cyberpunk_2077))

### `MEDIA-027` — film_distribution_editing (`ENCYC`)
- **DON'T:** DO NOT pull a theatrical feature immediately after opening backlash and rush a truncated re-cut back into cinemas expecting to rescue box-office performance.
- **WHEN:** High-cost studio films suffering severe premiere critical backlash.
- **WHY:** Hasty truncation mangles narrative and pacing—destroying artistic coherence that later full edits recover—while failing to erase negative critical consensus or recoup sunk production capital.
- **PROOF:** United Artists' handling of Heaven's Gate (pulled Nov 1980; truncated re-edit released April 1981 grossing only $3.5M on a $44M budget while being condemned by critics, despite later restored cuts winning acclaim). ([source](https://en.wikipedia.org/wiki/Heaven%27s_Gate_%28film%29))

### `MEDIA-028` — film_production_finance (`ENCYC`)
- **DON'T:** DO NOT grant a film director unchecked creative, retake, and schedule authority without enforceable studio budget caps.
- **WHEN:** Big-budget studio feature productions operating under auteur/director-driven autonomy without hard cost gates.
- **WHY:** Unchecked retakes and escalating on-set scope multiply production costs several-fold beyond recoverable theatrical ceilings; even minor critical backlash turns a 4x budget overrun into an existential balance-sheet loss that destroys studio independence.
- **PROOF:** Michael Cimino's Heaven's Gate (United Artists, 1980): cost overruns pushed budget nearly 4x to $44 million against $3.5 million gross, forcing Transamerica to sell United Artists to MGM. ([source](https://en.wikipedia.org/wiki/Heaven%27s_Gate_%28film%29))

### `MEDIA-030` — game_and_media_production (`ENCYC`)
- **DON'T:** DO NOT commit a project to full production around ambitious goals without validating the technical and artistic difficulty of achieving them first.
- **WHEN:** Early planning and pre-production of large-scale games or films with unvetted technical/creative scope.
- **WHY:** Underestimating implementation difficulty causes repeated prototype failures against fixed expectations, stalling schedules and triggering serial turnover of directors, crews, scripts, and engines until backers abandon the unproduced project.
- **PROOF:** Media and software "development hell" pattern across stalled films and games languishing in early design/planning limbo. ([source](https://en.wikipedia.org/wiki/Development_hell))

### `MEDIA-031` — game_marketing (`ENCYC`)
- **DON'T:** DO NOT build pre-release marketing around a star creator's past pedigree rather than the game itself while development is visibly stalling.
- **WHEN:** High-profile studio debuts leveraging founder reputation during long, delayed development cycles.
- **WHY:** Over-indexing on founder hype without verifiable product progress turns press and player expectations hostile once delays accumulate, locking in negative sentiment before reviews or launch even occur.
- **PROOF:** Daikatana's promotion centered on John Romero's Wolfenstein 3D/Doom/Quake fame over the game itself during protracted delays, generating negative pre-release publicity and contributing to a 40,351-copy flop (and cancellation of the North American Game Boy Color release). ([source](https://en.wikipedia.org/wiki/Daikatana))

### `MEDIA-032` — game_production (`ENCYC`)
- **DON'T:** DO NOT impose extended compulsory 65–80 hour/week overtime ("crunch") as a labor cost-cutting mechanism in game development.
- **WHEN:** Labor-intensive software/game production schedules using uncompensated compulsory overtime to compress budgets or deadlines.
- **WHY:** Sustained 65–80 hour workweeks cause severe health deterioration and cognitive fatigue, degrading code and asset quality while driving experienced developers temporarily or permanently out of the industry.
- **PROOF:** Video game industry crunch culture documented across non-unionized studios (65–80 hour uncompensated weeks triggering Game Workers Unite labor advocacy). ([source](https://en.wikipedia.org/wiki/Crunch_%28video_games%29))

### `MEDIA-033` — game_production (`ENCYC`)
- **DON'T:** DO NOT repeatedly switch game engines mid-production while understaffed and operating without a locked development plan.
- **WHEN:** Multi-year sequel development lacking milestone discipline, adequate headcount, and engine freeze.
- **WHY:** Engine migrations discard accumulated engineering and asset pipelines while understaffing and absent roadmaps prevent convergence; over multi-year delays, mechanics, graphics, and humor age into obsolescence before release.
- **PROOF:** 3D Realms' Duke Nukem Forever (1997–2011): 14-year production cycle ended in 3D Realms downsizing in 2009 and multi-studio salvage (Triptych, Gearbox, Piranha) shipping an unpolished, dated release. ([source](https://en.wikipedia.org/wiki/Duke_Nukem_Forever))

### `MEDIA-034` — game_production (`ENCYC`)
- **DON'T:** DO NOT compress full console game design, engineering, and QA into a ~5-week window to meet a fixed seasonal retail manufacturing cutoff.
- **WHEN:** Licensed media tie-ins where IP deals close weeks before hard physical manufacturing deadlines for holiday retail.
- **WHY:** Compressing development below minimum iteration and playtesting thresholds forces defective, frustrating gameplay onto retail shelves, triggering mass consumer returns and catastrophic brand destruction.
- **PROOF:** Atari 2600 E.T. the Extra-Terrestrial (1982): rights closed in late July 1982 leaving Howard Scott Warshaw just over five weeks before Christmas manufacturing, contributing to the 1983 video game crash. ([source](https://en.wikipedia.org/wiki/E.T._the_Extra-Terrestrial_%28video_game%29))

### `MEDIA-035` — game_production (`ENCYC`)
- **DON'T:** NEVER execute a mid-development game engine switch while a project is already absorbing schedule slips and team turnover.
- **WHEN:** Multi-year game productions (such as Daikatana's 1997–2000 cycle) facing schedule pressure and key developer attrition.
- **WHY:** Migrating engines mid-production compounds schedule delays and accelerates staff departures, pushing release past the current hardware/graphics generation so the shipped build lands with dated visuals, weak AI, and repetitive audio.
- **PROOF:** Ion Storm's Daikatana (directed by John Romero, published by Eidos Interactive in May 2000) underwent an engine change, protracted delays, and staff departures, launching to negative reviews for outdated graphics and AI and selling only 40,351 copies. ([source](https://en.wikipedia.org/wiki/Daikatana))

### `MEDIA-036` — launch_communications (`ENCYC`)
- **DON'T:** DO NOT market or allow pre-launch coverage to promise major networked features like multiplayer when a small team has not verified them for the launch build.
- **WHEN:** Small-studio ambitious releases backed by major publisher marketing amplification ahead of launch.
- **WHY:** High-visibility pre-release claims anchor buyer expectations to unbuilt features; shipping without advertised multiplayer lets early adopters instantly verify the discrepancy on day one, collapsing trust.
- **PROOF:** Hello Games' No Man's Sky (August 2016 launch): Sony-amplified hype for a 3-year small-team build collided with missing reported features, notably multiplayer, sparking severe launch backlash. ([source](https://en.wikipedia.org/wiki/No_Man%27s_Sky))

### `MEDIA-037` — live_service_architecture (`ENCYC`)
- **DON'T:** NEVER require a persistent internet connection for single-player gameplay execution and save-state persistence.
- **WHEN:** Primarily single-player games (such as city builders) exposed to launch-day concurrency spikes on authentication, gameplay, or save servers.
- **WHY:** Server overload, network outages, and connection bottlenecks block solo play and corrupt or halt save-state persistence, turning a playable local simulation into an unreviewable launch failure and destroying studio reputation.
- **PROOF:** Electronic Arts and Maxis Emeryville's SimCity (March 2013) mandated a persistent connection for playing and cloud-saving; launch server outages and connection failures made it "unplayably broken" for players and reviewers, preceding Maxis Emeryville's 2015 closure. ([source](https://en.wikipedia.org/wiki/SimCity_%282013_video_game%29))

### `MEDIA-041` — retail_inventory_planning (`ENCYC`)
- **DON'T:** DO NOT size physical cartridge or boxed-media manufacturing runs directly off a licensed film's box-office gross regardless of game quality.
- **WHEN:** Physical-media tie-in launches where large cartridge inventories must be manufactured ahead of post-launch quality validation.
- **WHY:** Assuming film IP popularity guarantees sell-through ignores software quality risk; when a rushed adaptation triggers retail returns, pre-printed inventory becomes stranded dead stock requiring massive write-offs and physical disposal.
- **PROOF:** Atari, Inc.'s E.T. the Extra-Terrestrial (1982–1983): overproduction and retail returns contributed to Atari burying 728,000 unsold cartridges in an Alamogordo, New Mexico landfill. ([source](https://en.wikipedia.org/wiki/E.T._the_Extra-Terrestrial_%28video_game%29))

### `MEDIA-042` — virtual_economies (`ENCYC`)
- **DON'T:** DO NOT lock competitive gameplay progression or combat power (weapons, armor) behind randomized paid loot boxes, especially in full-priced games.
- **WHEN:** Full-priced retail or competitive multiplayer games monetizing gameplay-affecting items via randomized microtransaction crates.
- **WHY:** Twisting progression loops to pressure box purchases creates pay-to-win competitive imbalances and degrades core game design, provoking intense backlash from players who already paid full retail price.
- **PROOF:** Star Wars Battlefront II and mid-to-late-2010s full-priced titles whose pay-to-win loot box systems drew severe anti-consumer backlash. ([source](https://en.wikipedia.org/wiki/Loot_box))

## Tier B — Behavioral, Cognitive & Social Mechanics (11)

### `MEDIA-047` — economy_item_design (`PRIMARY`)
- **DON'T:** NEVER include rare, irreplaceable one-shot powerups in an RPG or action game expecting players to save them for and use them at a satisfying climax.
- **WHEN:** Granting scarce, non-replenishable single-use items that are not strictly required for immediate progression.
- **WHY:** Because rare one-shots cannot be used habitually, human habit formation locks players into saving rather than using them—deferring consumption at every tough encounter in case an even harder fight appears later, resulting in zero tactical usage.
- **PROOF:** The "Too awesome to use" syndrome causes players to hoard scarce single-use items past the point where they are outclassed or straight through the final credits. ([source](https://gamedev.stackexchange.com/a/55567))

### `MEDIA-048` — economy_item_design (`PRIMARY`)
- **DON'T:** DO NOT attach arbitrary level caps or expiration timers to rare one-shot items to cure player hoarding.
- **WHEN:** Attempting to force consumption of scarce single-use items by adding artificial decay or level-ceiling rules.
- **WHY:** Artificial expiration does not build a usage habit or improve resource management; players simply hold the item until the deadline and throw it away or burn it meaninglessly when the cap hits.
- **PROOF:** Game-design analysis of "Too awesome to use" items shows level and time limits fail to encourage genuine tactical consumption, instead causing arbitrary waste at the expiration boundary. ([source](https://gamedev.stackexchange.com/a/55567))

### `MEDIA-049` — economy_item_design (`PRIMARY`)
- **DON'T:** DO NOT rely on scripted character dialogue nudges ("remember that item I gave you? Use it now!") to prompt players to spend rare one-shot items.
- **WHEN:** Using character or UI dialogue hints during specific encounters to tell players when to burn scarce consumables.
- **WHY:** Overt nudges break player autonomy and immersion by spotlighting designer intent, and introduce continuity bugs whenever dialog triggers fail to verify whether the item is still in inventory.
- **PROOF:** Design critiques of "Too awesome to use" workarounds show explicit usage reminders feel inelegant and fail when narrative state tracking overlooks that the player already consumed the item. ([source](https://gamedev.stackexchange.com/a/55567))

### `MEDIA-050` — game_ai_behavior (`PRIMARY`)
- **DON'T:** DO NOT program combat or strategy AI opponents to execute optimal decisions with zero error (e.g., instant 15-mile headshots).
- **WHEN:** Single-player or PvE FPS, strategy, and racing games where AI opponents are meant to feel alive and human.
- **WHY:** Flawless execution and optimal threat calculation expose the underlying deterministic routine and destroy immersion; believable AI requires intentional errors such as forcing FPS enemies to miss their first warning shots or ignoring a fraction of threats.
- **PROOF:** FPS initial-shot warning misses and strategy threat-ignoring patterns documented in "Intelligent Mistakes: How to Incorporate Chaos into Tactical AI" (Gamasutra feature 3947). ([source](https://gamedev.stackexchange.com/a/16574))

### `MEDIA-051` — game_ai_behavior (`PRIMARY`)
- **DON'T:** DO NOT simulate AI imperfection by injecting sudden, arbitrary blunders into otherwise flawless play.
- **WHEN:** Tuning mistake rates and failure modes for physics-driven or tactical AI opponents operating near the player.
- **WHY:** Performing perfect action after perfect action followed by an absurd blunder feels worse and less believable than a purely optimal bot; mistakes must be generated by domain-authentic control inputs (e.g., modeling the exact steering inputs that induce realistic corner understeer) at a playtested rate.
- **PROOF:** Racing game AI proximity-triggered corner understeer and blown-tyre physics input modeling rather than random errors. ([source](https://gamedev.stackexchange.com/a/16574))

### `MEDIA-053` — narrative_quest_design (`PRIMARY`)
- **DON'T:** DO NOT assume RPG players will choose "No" to a reckless or harmful companion quest prompt if you have not explicitly broken prior RPG quest conditioning.
- **WHEN:** Designing RPG dialogue choices or companion prompts where declining ("No") is intended to be the prudent decision.
- **WHY:** Players transfer a deeply ingrained cross-game heuristic—that quest dialogue warnings are non-binding flavor text and refusing forfeits rewards—causing them to reflexively accept bad proposals unless explicitly taught that not all quests should be taken.
- **PROOF:** In RPG playtesting where an overconfident companion asks permission to do something harmful, testers overwhelmingly choose "Yes" because standard RPGs train players that "Yes = content/XP" and "No = missed content." ([source](https://gamedev.stackexchange.com/a/149032))

### `MEDIA-054` — narrative_quest_design (`PRIMARY`)
- **DON'T:** DO NOT delay the first real gameplay penalty for ignoring urgent warnings or accepting bad quests until late in the game.
- **WHEN:** Games introducing consequential quest refusals, time-sensitive objectives, or harmful optional prompts that contradict standard RPG habits.
- **WHY:** If early prompts carry no teeth, players conclude urgent framing is purely cosmetic; springing a real penalty only hours later feels unfair and untelegraphed, whereas an immediate low-cost early failure lets players re-calibrate via a minimal rollback.
- **PROOF:** Deus Ex: Human Revolution breaks "flavor-text warning" conditioning within the first two minutes by killing hostages if the player lingers to explore, allowing a trivial two-minute rollback while resetting player expectations for all later choices. ([source](https://gamedev.stackexchange.com/a/149032))

### `MEDIA-055` — ux_affordances (`PRIMARY`)
- **DON'T:** DO NOT ship interactive game objects or progression menus relying solely on technical capability without explicit perceptual affordance cues.
- **WHEN:** Designing mandatory progression UI (e.g., skill-point level-up menus), progression triggers, powerups, or pushable world objects.
- **WHY:** Players act on perceived affordances rather than hidden technical capability; omitting visual contrast, cursor/hover cues, physical handles, or auto-opening prompts when skill points accrue (analogous to CSS-styling a link identical to body text without pointer feedback) causes players to overlook and never trigger the mechanic.
- **PROOF:** StackExchange GameDev affordance analysis (citing Indie Game: Life After, CSS hyperlink color/cursor suppression, desk drawer handles, and mandatory level-up UI cues). ([source](https://gamedev.stackexchange.com/a/128484))

### `MEDIA-097` — pvp_disconnect_policy (`PRIMARY`)
- **DON'T:** NEVER pardon PvP disconnects as penalty-free draws, and DO NOT forfeit them at zero seconds without a 45–60s reconnect window and player reporting.
- **WHEN:** Adjudicating mid-match player disconnections in competitive online PvP or CCG matches.
- **WHY:** Penalty-free disconnects let losing players pull their cable to avoid defeat, zero-second forfeits punish transient hiccups, and lacking an in-game reporting loop leaves opponents defenseless against verbal abuse aimed at forcing quits or repeated disconnect-reconnect stalling.
- **PROOF:** Online CCG PvP production policy establishing 45-60s reconnect timeout plus CS reporting to curb plug-pulling, stalling, and abuse quits ([source](https://gamedev.stackexchange.com/questions/809/how-do-should-mmos-handle-disconnection-during-pvp))

### `MEDIA-098` — lag_masking_mechanics (`PRIMARY`)
- **DON'T:** DO NOT rely on immediate client-side sound or animation cues alone to skip lag compensation in continuous steering or twitch aiming games.
- **WHEN:** Trying to avoid implementing lag compensation in real-time multiplayer via local acknowledgment feedback.
- **WHY:** Playing an immediate click, voice line, or windup animation only hides server round-trip latency when player inputs are infrequent relative to wait time; in high-frequency continuous steering or aiming, server confirmation delay remains acutely perceptible unless mechanics are abstracted to pathing, target selection, or discrete turns.
- **PROOF:** Perceptual latency-masking failure boundary between low-frequency command abstraction (pathing/target selection) and continuous steering/aiming ([source](https://gamedev.stackexchange.com/questions/48881/tricks-in-game-mechanics-to-avoid-dealing-with-network-lag-compensation))

### `MEDIA-052` — launch_communications (`ENCYC`)
- **DON'T:** DO NOT go radio silent on public player communication in the months immediately following a feature-deficient or controversial launch.
- **WHEN:** Post-launch crisis period after players discover missing advertised features or shallow core gameplay.
- **WHY:** Developer silence during an active trust breach removes any counter-signal to frustration, signaling abandonment and escalating community backlash rather than containing reputational damage.
- **PROOF:** Hello Games following the August 2016 release of No Man's Sky: lack of communication in the months after launch compounded player backlash over missing features and repetitive loops. ([source](https://en.wikipedia.org/wiki/No_Man%27s_Sky))
