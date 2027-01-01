# Game Dev, Film & Virtual Economies (`129` walls · `29` code-provable [22.5%] · `100` informal-only · `26` Diamond S3)

> Netcode cheats, virtual hyperinflation, development hell & box-office flops  
> Pillar: [Media, Communication & Craft](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (52)

### `MEDIA-002` — deterministic_lockstep (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER assume IEEE-754 compliance alone enables cross-platform deterministic lockstep networking or input-only replay sharing across differing CPUs, compilers, or optimization flags.
- **WHEN:** Lockstep RTS multiplayer simulations or input-log replay systems targeting heterogeneous hardware, compilers, or build settings.
- **WHY:** Floating-point determinism holds only across identically compiled binaries executing on matching instruction sets and IEEE-754-compliant architectures; differing CPUs, compilers, or optimization settings cause floating-point divergence that desynchronizes lockstep state and breaks cross-platform input replays.
- **PROOF:** Gas Powered Games (Demigod, Supreme Commander 1 & 2 homogeneous PC/360 lockstep) vs MotoGP failing to share input-only replays between Xbox and PC. ([source](https://gamedev.stackexchange.com/a/14779))

### `MEDIA-065` — economy_hyperinflation_modeling (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER model expectation-driven hyperinflation as smooth exponential growth once realized price growth positively feeds back into expected growth.
- **WHEN:** Simulating or monitoring economies under adaptive inflationary expectations where rising realized inflation accelerates expected inflation.
- **WHY:** Positive feedback between realized and expected growth rates converts generalized Cagan dynamics into a nonlinear ODE exhibiting a power-law finite-time singularity at critical time t_c, terminating in an abrupt unsustainable crash rather than smooth exponential growth.
- **PROOF:** Finite-Time Singularity Signature of Hyperinflation (Germany 1920-1923, Hungary 1945-1946, Peru, Bolivia) ([source](http://arxiv.org/abs/physics/0301007v1))

### `MEDIA-145` — creator_fund_fixed_pool_dilution (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** DO NOT underwrite creator studio overhead or content production budgets on platform Creator Funds that distribute a fixed monetary pool across all views.
- **WHEN:** Monetizing short-form video or creator content through a platform revenue program capped by a static dollar pool rather than ad-auction share.
- **WHY:** Fixed-pool payouts create negative economies of scale: because the dollar numerator is capped while total creator supply and views compound, aggregate platform growth mathematically dilutes every individual creator's RPM regardless of viewership gains.
- **PROOF:** TikTok's original fixed-pool Creator Fund suffered plunging per-1,000-view RPMs down to pennies as total platform views scaled exponentially against a static payout pot, forcing TikTok to phase out the fund for the dynamic Creator Rewards Program (Brandeal). ([source](https://brandeal.ai/en/blog/tiktok-creator-rewards-program-explained))

### `MEDIA-163` — client_authoritative_netcode (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT let client render-loop stalls, OS window-drag modal loops, or client-gated heartbeat timeouts suspend server-side damage resolution.
- **WHEN:** When running the client in windowed mode and dragging the title bar pauses client frame processing and state packets without server-side hit validation.
- **WHY:** Dragging a windowed OS title bar enters a synchronous modal UI loop that freezes the client main thread; if the server waits on client state acknowledgments or trusts client-side collision updates, players freeze their window to gain on-demand PvP/PvE invulnerability.
- **PROOF:** Amazon Game Studios New World (Oct-Nov 2021 post-launch): players discovered that playing in windowed mode and dragging or holding the game window frame rendered their characters invulnerable during PvP and PvE encounters, requiring emergency patching alongside chat HTML crash exploits. ([source](https://www.ibtimes.com/new-worlds-auction-house-disabled-over-gold-duplication-exploit-3329264))

### `MEDIA-164` — live_ops_incident_response (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT deploy an emergency kill-switch on currency transfers without auditing rollback and refund handlers on every adjacent gold-spending state machine.
- **WHEN:** When a global transfer-disable flag rejects debit calls in company/town-upgrade or escrow flows without aborting the associated reconnect-reimbursement path.
- **WHY:** Blocking currency transfers mid-transaction causes the initial gold debit to fail silently while still leaving the state machine eligible for a cancellation or reconnect refund, instantly turning the anti-dupe kill-switch into a zero-cost gold-printing exploit.
- **PROOF:** Amazon Game Studios New World (Nov 2, 2021): immediately after Community Manager "Luxendra" disabled all wealth transfers ("Coin transferal disabled"), players discovered initiating a company town upgrade (e.g., kitchen) took no gold and failed to start, yet reconnecting credited the upgrade cost straight into the company wallet. ([source](https://www.dexerto.com/new-world/new-world-disables-trading-post-gold-duplication-exploit-1689147/))

### `MEDIA-172` — broadcast_grandmaster_clock_failover (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT allow a PTP Grandmaster's phase-locked loop (PLL) to snap immediately to GNSS phase upon re-acquiring GPS lock after free-running holdover drift.
- **WHEN:** A primary GPS-locked PTP Grandmaster loses satellite lock, drifts on its local oscillator during holdover, and subsequently regains GNSS lock during a live show.
- **WHY:** Immediately stepping the drifted local oscillator back to GPS phase creates a sudden frequency jump ("Sync Shock") across all downstream Followers, breaking frame-accurate live switching and genlock throughout the broadcast plant.
- **PROOF:** Telestream's live IP broadcast PTP whitepaper (Nov 2020) warns that sudden oscillator frequency steps on GPS re-acquisition induce facility-wide "Sync Shock" in synchronous video switchers unless damped by slow PLL slewing ("Stay Genlock") and dual-constellation GPS/GLONASS Grandmasters with Priority 2 BMCA failover (e.g., Main P2=10, Backup P2=11) (Telestream, 2020). ([source](https://www.telestream.com/wp-content/uploads/wp-introduction-to-live-ip-video-precision-time-protocol.pdf))

### `MEDIA-173` — hybrid_sdi_ip_facility_timing (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT bridge legacy baseband SDI Sync Pulse Generators with SMPTE ST 2110 PTP Grandmasters without locking both to a common GPS clock aligned for the 1970 TAI vs 1958 Epoch offset.
- **WHEN:** A broadcast facility or OB truck operates hybrid SDI-to-IP gateways mixing analog black-burst/tri-level sync with SMPTE ST 2059 PTP timing.
- **WHY:** Separate free-running references or unaligned 1970-vs-1958 Epoch phase offsets between SDI SPGs and PTP Grandmasters desynchronize SDI-to-IP gateway cards, causing dropped frames and non-aligned audio/video timecodes across the hybrid chain.
- **PROOF:** Telestream's ST 2059/ST 2110 guide (Nov 2020) specifies that PTP Grandmasters always reference the 1970-01-01 TAI Epoch whereas legacy SDI gear may reference the 1958 Epoch, requiring dual-epoch-capable hybrid SPGs locked to the same GPS clock to prevent hybrid SDI/IP network inoperability (Telestream, 2020). ([source](https://www.telestream.com/wp-content/uploads/wp-introduction-to-live-ip-video-precision-time-protocol.pdf))

### `MEDIA-128` — retro_video_protocol_blanking (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT strip horizontal or vertical blanking intervals when implementing or bridging uncompressed video pipelines for retro hardware.
- **WHEN:** Writing video capture, display drivers, or uncompressed signal processors targeting CRT-era or legacy broadcast video protocols.
- **WHY:** Over decades of protocol evolution, engineers packed essential non-pixel payloads—audio, subtitles, timecode, remote-control signals, and metadata—into the blanking intervals; dropping blanking breaks downstream audio, sync, and metadata decoding.
- **PROOF:** HN veteran simias in "Making a Game Boy game in 2017" thread warns that uncompressed video protocols still depend on CRT horizontal and vertical blanking periods to carry embedded audio, subtitles, timecode, and metadata. ([source](https://news.ycombinator.com/item?id=15884051))

### `MEDIA-130` — gameboy_cartridge_boot_trademark (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT ship a Game Boy ROM for real hardware without the Nintendo boot-logo bytes, and NEVER sell physical carts without clearing that trademark risk.
- **WHEN:** Building and commercially manufacturing physical homebrew cartridges intended to boot on unmodified original Game Boy consoles.
- **WHY:** The Game Boy's internal boot ROM reads the cartridge header's Nintendo logo and compares it byte-for-byte against its stored logo, halting execution completely on mismatch—forcing physical releases to embed and distribute Nintendo's trademarked logo.
- **PROOF:** HN veteran Lyrkan in "Making a Game Boy Game in 2017" thread details how real Game Boy hardware halts boot unless the cartridge provides an exact matching Nintendo logo, creating trademark/legal risk for commercial cart sales. ([source](https://news.ycombinator.com/item?id=20001151))

### `MEDIA-138` — platform_indemnity_gambling_liability (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat Apple App Store or Google Play distribution approval as legal clearance shielding chance-based virtual-currency games from gambling liability.
- **WHEN:** When monetizing social casino, sweepstakes, or chance-based virtual currency loops distributed through Apple, Google, or Meta storefronts.
- **WHY:** Platform terms include broad developer indemnity clauses; when plaintiffs sue app stores under state illegal-gambling statutes, gatekeepers can both geoblock titles overnight and seek to pass litigation defense costs and damages back onto the game studio.
- **PROOF:** Playtika's FY2024 Form 10-K cites ongoing state gambling suits against Apple, Google, and Meta with platform indemnity pass-through risk, a $24.9M Sept 2024 Washington judgment against High Five Games, and Google blocking Slotomania in 13 countries in Dec 2023. ([source](https://www.sec.gov/Archives/edgar/data/1828016/000182801625000011/playtika-20241231.htm))

### `MEDIA-139` — d2c_webstore_genre_margin_compression (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER project social-casino Direct-to-Consumer webstore margin uplift onto casual F2P acquisitions without proving casual payer web-checkout migration.
- **WHEN:** When acquiring growth-stage casual F2P studios to offset declining high-ARPU legacy titles while underwriting 3-4% D2C payment fees.
- **WHY:** While D2C webstores slash payment fees from 30% to 3-4%, casual players rarely adopt off-app web checkout at the same rate as habitual social-casino VIPs; shifting revenue mix toward casual titles structurally degrades consolidated EBITDA and net margins.
- **PROOF:** Playtika's FY2024 Form 10-K reports 3-4% D2C payment fees vs. 30% third-party store fees ($694.2M D2C of $2,549.3M revenue), yet casual mix shift and SuperPlay Ltd. compressed Credit Adjusted EBITDA margin from 32.4% (2023) to 29.7% (2024) and net margin from 9.2% to 6.4%. ([source](https://www.sec.gov/Archives/edgar/data/1828016/000182801625000011/playtika-20241231.htm))

### `MEDIA-160` — virtual_economy_loot_loops (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER attach a frictionless global gold or real-money auction house to a gear-progression ARPG without binding best-in-slot drops to the player.
- **WHEN:** When over 50% of daily/monthly active players rely on an in-game marketplace and drop rates are tuned downward to prevent global market saturation.
- **WHY:** Global marketplace liquidity aggregates millions of players' drops simultaneously, forcing designers to nerf personal drop probabilities; buying upgrades with currency becomes strictly faster than slaying monsters, converting the core gameplay loop into spreadsheet arbitrage.
- **PROOF:** Blizzard Diablo III (launched May 2012; GDC March 2013 panel by Jay Wilson and Travis Day): out of ~1M daily and ~3M monthly players, over 50% used the Gold/Real-Money Auction Houses regularly; Wilson admitted it "really hurt the game" and Day worked to "refocus players away from farming the auction house and onto farming monsters." ([source](https://www.pcgamer.com/diablo-3-auction-house-jay-wilson/))

### `MEDIA-176` — channel_audience_segmentation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER force narrow, high-intent software tutorials onto a massive, broad lifestyle YouTube channel just to leverage existing subscriber count
- **WHEN:** Pivoting from ad/sponsorship-driven general content to selling high-ticket digital products like $129–$149 Notion systems
- **WHY:** Chasing broad browse-algorithm views causes severe creator burnout while diluting click-through rates and commercial intent, whereas a fresh search-intent channel attracts buyers actively hunting for a paid system.
- **PROOF:** Thomas Frank burned out chasing views and sponsorships on his ~3M-subscriber main channel and launched a separate niche channel (Thomas Frank Explains) focused solely on Notion tutorials, doubling his income past $100K/mo ($2.5M+ total) via evergreen email funnels. ([source](https://www.youtube.com/watch?v=OKl0C3zg0LU))

### `MEDIA-001` — anti_cheat_architecture (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER trust the client as authoritative on player movement or pathing outcomes to mask network latency.
- **WHEN:** Multiplayer games accepting client actions over untrusted networks while using client prediction/smoothing for responsiveness.
- **WHY:** Granting clients authority over movement or collision lets cheaters forge impossible paths or states directly; clients may run local prediction and smoothing, but the server must remain authoritative and override client state on any disagreement.
- **PROOF:** World of Warcraft Warsong Gulch flag-carrier pathing exploit (tunnel vs hill spoofing) vs Marauroa / Stendhal's "the server is always right" architecture. ([source](https://gamedev.stackexchange.com/a/1624))

### `MEDIA-012` — multiplayer_netcode (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER transmit superseding real-time game state snapshots over TCP.
- **WHEN:** Real-time multiplayer games sending periodic state updates where newer snapshots obsolete earlier ones, especially over WiFi or congested links.
- **WHY:** TCP enforces reliable, strictly ordered delivery; when packet #1 drops, TCP withholds newer packet #2 from the application until loss detection, retransmission request, and retransmission arrival complete, whereas UDP lets the receiver discard lost #1 and apply fresher #2 immediately.
- **PROOF:** TCP vs UDP transport protocol latency analysis under packet loss (0.01%+ baseline, escalating under WiFi and concurrent uploads/downloads). ([source](https://gamedev.stackexchange.com/a/120057))

### `MEDIA-013` — multiplayer_netcode (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT switch to raw UDP for data streams where every packet must arrive and be processed in exact send order.
- **WHEN:** Multiplayer message streams that cannot tolerate dropped or out-of-order packets.
- **WHY:** Because UDP provides neither delivery guarantees nor ordering, enforcing zero-loss sequential processing forces you to reimplement TCP's retransmission, timeout, and ordering state machine on top of UDP, matching or underperforming native TCP.
- **PROOF:** Transport protocol analysis showing user-space reliable-ordered protocols over UDP reconstruct TCP at equal or worse latency. ([source](https://gamedev.stackexchange.com/a/120057))

### `MEDIA-014` — multiplayer_netcode (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT run real-time spatial entity synchronization (such as FPS object positions) over TCP on the assumption that modern broadband speeds eliminate latency stalls.
- **WHEN:** Real-time action/FPS games on modern broadband transmitting both spatial entity positions and reliable session metadata.
- **WHY:** Even on fast connections, any dropped packet triggers TCP resync stalls and significant protocol overhead across spatial updates; real-time spatial state requires UDP with interpolation, while TCP should carry only non-realtime messages (lobby negotiation, chat, score updates).
- **PROOF:** FPS transport channel split pattern (UDP with client interpolation for spatial positions vs parallel TCP for negotiation, chat, and score updates). ([source](https://gamedev.stackexchange.com/a/434))

### `MEDIA-016` — rpg_math_systems (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** DO NOT evaluate multiplicative intermediate expressions such as MDef * MDef / 110 in 32-bit unsigned int before division or widening.
- **WHEN:** C/C++ RPG stat and damage formulas (e.g., 32-bit Visual Studio unsigned int) where intermediate products exceed 2^32 - 1 prior to scaling division.
- **WHY:** Fixed-width integer arithmetic evaluates the multiplication first, causing MDef * MDef to overflow 32-bit bounds and silently wrap around before the divisor scales the result down; widening to 64-bit (unsigned __int64 or double) or reordering operations to divide first prevents pre-division wraparound.
- **PROOF:** C++ 32-bit Visual Studio unsigned int RPG damage formula overflow remediation (MDef * MDef / 110 vs (int)((float)MDef / 110 * MDef), unsigned __int64, or double). ([source](https://gamedev.stackexchange.com/a/14314))

### `MEDIA-017` — rpg_math_systems (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT use linear or unbounded polynomial/exponential curves for RPG stats or damage when diminishing returns or hard upper bounds are required.
- **WHEN:** Designing progression curves for character attributes (HP, Strength, Magic, Evasion, Speed) that must taper late-game or stay bounded.
- **WHY:** Linear curves scale at a constant slope and polynomial/exponential curves explode at high inputs; only nth-root or logarithmic functions deliver fast early gains with diminishing late returns, while sigmoid curves (atan or logistic) mathematically enforce an upper bound.
- **PROOF:** Algebraic/pre-calculus scaling curve mapping for classical 2D RPG damage formulas (linear vs polynomial/exponential vs nth-root/log vs atan/logistic sigmoid). ([source](https://gamedev.stackexchange.com/a/14314))

### `MEDIA-018` — ui_color_theory (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT generate dynamic multiplayer player-identification colors using fixed uniform HSV hue increments (e.g., 0.1 * i for max 10 players) when actual match player counts vary below N.
- **WHEN:** Multiplayer lobbies supporting variable player counts (k < N, e.g., 3, 4, or 7 players out of 10 max) where colors are assigned sequentially from index 0.
- **WHY:** Fixed 1/N stepping places the first k players on adjacent points along a single contiguous arc of the hue wheel (e.g., 0.0, 0.1, 0.2), collapsing visual contrast unless the palette is recomputed per k or generated via an irrational low-discrepancy sequence like the golden ratio.
- **PROOF:** As demonstrated in the Windwardopolis 10-player color-palette design, replacing fixed 1/N increments with a golden-ratio sequence (fmod(i * 0.618033988749895, 1.0)) preserves spread across any prefix via the equidistribution theorem. ([source](https://gamedev.stackexchange.com/a/46469))

### `MEDIA-019` — ui_color_theory (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER assume mathematically uniform steps in HSV hue space produce perceptually distinguishable player colors.
- **WHEN:** Procedural generation of 10+ player or team identification colors directly in cylindrical HSV coordinates.
- **WHY:** The human visual system is non-uniform across HSV hue bands (spanning broad indistinguishable zones such as greens), so equal numeric deltas in H yield unequal perceptual separation unless calibrated against a perceptual metric like CIEDE2000 and varied in saturation/value.
- **PROOF:** CIEDE2000 perceptual evaluation of HSV player palettes shows raw hue equidistribution still clusters visually similar shades without a perceptual hue-correction curve and S/V modulation (such as sqrt(1.0 - fmod(i * 0.618033988749895, 0.5))). ([source](https://gamedev.stackexchange.com/a/46469))

### `MEDIA-063` — economy_hyperinflation_modeling (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT attempt to extract a finite-time crash date t_c from a nonlinear-feedback inflation model when fitted exponent beta approaches zero.
- **WHEN:** Applying a 1/(t_c - t)^((1-beta)/beta) power-law singularity model to weaker or moderated hyperinflation episodes.
- **WHY:** As demonstrated in Israel's weaker hyperinflation episode, driving beta toward zero reduces the nonlinear feedback model to a linear feedback formulation, which mathematically cannot predict any finite critical crash time t_c.
- **PROOF:** Hyperinflation in Brazil, Israel, and Nicaragua revisited (Israel beta -> 0 linear feedback limit) ([source](http://arxiv.org/abs/1601.00092v3))

### `MEDIA-064` — economy_hyperinflation_modeling (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER combine primitive model parameters into lumped composite variables when fitting power-law hyperinflation trajectories.
- **WHEN:** Quantifying how price-index measurement errors propagate into uncertainty bounds on the critical singularity crash time t_c.
- **WHY:** Combining primitive parameters (as in the original Sornette-Takayasu-Zhou formulation) prevents unambiguous error propagation from price-index measurement errors into parameter uncertainties and blocks reliable Monte Carlo bounds on critical crash time t_c.
- **PROOF:** Finite-time singularity in the evolution of hyperinflation episodes (Sornette-Takayasu-Zhou parameter formulation reexamination) ([source](http://arxiv.org/abs/0802.3553v1))

### `MEDIA-136` — circular_incentive_ltv_illusion (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER exclude non-withdrawable end-user bonus incentives or recycled player winnings when calculating UA payback or LTV-to-CAC multiples.
- **WHEN:** When operating a real-money or prize-entry F2P gaming platform that uses non-withdrawable promotional credits to subsidize tournament entry fees.
- **WHY:** Counting gross entry fees funded by S&M-expensed Bonus Cash and recycled player balances inflates reported LTV-to-UA ratios; if players withdraw prior winnings instead of re-entering contests, revenue drops immediately while acquisition burn stays above 100% of revenue.
- **PROOF:** Skillz's FY2020 Form 10-K discloses headline 3.8x Three-Year LTV/UA drops to 2.5x after end-user incentives, >80% of paid entry fees came from unwithdrawn prior cash winnings, and Sales & Marketing hit $251.9M (109.5% of $230.1M revenue) with a $122.5M net loss. ([source](https://www.sec.gov/Archives/edgar/data/1801661/000162828021004659/sklz-20201231.htm))

### `MEDIA-162` — mmorpg_transaction_netcode (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER process Trading Post or peer-to-peer currency settlements using non-idempotent client-timed RPCs vulnerable to packet delay or server desync.
- **WHEN:** When players can induce artificial latency or desync during trade/auction state transitions reported in beta, causing debit and credit steps to decouple.
- **WHY:** Without atomic server-side compare-and-swap ledger commits and idempotency keys, lag spikes or desync let a sender skip or roll back the debit while the Trading Post or recipient commits the credit, enabling infinite gold multiplication that crashes server markets.
- **PROOF:** Amazon Game Studios New World (Nov 2, 2021): players abused laggy netcode in town Trading Posts—a bug reportedly present since Open Beta—to duplicate gold, forcing Amazon to disable Trading Posts, P2P trading, currency mailing, and guild treasuries amid >500,000 player departures. ([source](https://www.ibtimes.com/new-worlds-auction-house-disabled-over-gold-duplication-exploit-3329264))

### `MEDIA-170` — ip_broadcast_transport_and_smpte_st2110 (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT provision 10GbE network links for uncompressed 4K59/60p, 12-bit HDR, or ST 2022-7 redundant SMPTE ST 2110-20 live video streams without light intra-coded compression.
- **WHEN:** A live production IP fabric scales from HD/3G or 4Kp50 to 4K59/60p, 12-bit HDR, High Frame Rate (100/120 fps), or dual-path ST 2022-7 hitless failover.
- **WHY:** Because 4Kp59/60 (~12 Gbps), 12-bit HDR (+20%), and ST 2022-7 dual-stream replication exceed single-link 10GbE line rates, unthrottled flows suffer silent RTP packet loss and frame corruption unless moved to 25G/100G fabrics or 4:1 wavelet codecs (JPEG-XS, VC-2, TICO, LLVC).
- **PROOF:** Telestream's SMPTE ST 2110 engineering whitepaper (Nov 2020) specifies that 3840×2160p50 saturates 10G infrastructure while 3840×2160p59/60 overflows 10G (requiring 25G+), 12-bit HDR increases bandwidth by ~20%, and ST 2022-7 seamless IP protection doubles required network bandwidth (Telestream, 2020). ([source](https://www.telestream.com/wp-content/uploads/wp-introduction-to-live-ip-video-precision-time-protocol.pdf))

### `MEDIA-171` — ieee1588_ptp_synchronization_engineering (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER route IEEE 1588 PTP Sync and Delay_Request traffic across asymmetric switched or routed IP paths without Boundary Clock or Transparent Clock compensation.
- **WHEN:** Separated ST 2110-20 video, ST 2110-30 AES67 audio, and ST 2110-40 metadata streams exhibit sub-frame timing drift or lip-sync skew across multi-hop COTS Ethernet switches.
- **WHY:** PTP's two-way offset equation assumes equal Leader-to-Follower and Follower-to-Leader propagation delays; uncompensated routing asymmetry or switch queuing jitter tricks the Follower PLL into shifting its clock by half the asymmetry error.
- **PROOF:** Telestream's IP Video & PTP specification whitepaper (Nov 2020) shows that asymmetric forward/reverse network delays bias the Follower clock control loop (Offset = [(T2−T1) − (T4−T3)] / 2) by half the path asymmetry, requiring PTP-aware Boundary or Transparent Clocks to stay within ~1 µs broadcast accuracy (Telestream, 2020). ([source](https://www.telestream.com/wp-content/uploads/wp-introduction-to-live-ip-video-precision-time-protocol.pdf))

### `MEDIA-067` — right_of_publicity_avatars (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume video game gameplay mechanics or creative framing immunize literal, fungible CGI avatars of real performers from right-of-publicity claims.
- **WHEN:** When a game studio licenses real-person likenesses (such as musicians or celebrities) and deploys them in modes outside the license agreement.
- **WHY:** Under California's transformative use test (Comedy III), surrounding creative video game elements do not transform literal, fungible digital reproductions of performers' likenesses; First Amendment immunity fails, exposing the studio to Civil Code § 3344 and common-law publicity liability.
- **PROOF:** No Doubt v. Activision Publishing, Inc. (Cal. Ct. App. Feb. 15, 2011) — denial of anti-SLAPP motion affirmed over Band Hero avatars ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MEDIA-068` — unfair_competition_likeness (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume a plaintiff must prove "explicitly misleading" use of a likeness to prevail on a California Unfair Competition Law (§ 17200) claim.
- **WHEN:** When defending unauthorized or out-of-scope uses of licensed celebrity or musician avatars in commercial video games sold in California.
- **WHY:** The California Court of Appeal rejected Activision's contention that right-of-publicity plaintiffs must show an "explicitly misleading" use of likenesses under Business & Professions Code § 17200, allowing the unfair competition claim to proceed.
- **PROOF:** No Doubt v. Activision Publishing, Inc. (Cal. Ct. App. Feb. 15, 2011) — Bus. & Prof. Code § 17200 claim upheld against First Amendment challenge ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MEDIA-070` — loot_box_gambling_exposure (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT sell randomized real-money "Loot Boxes" in online games without enforceable arbitration notice covering minors and statutory UCL challenges.
- **WHEN:** When monetizing online games accessible to minor players with real-money purchases offering randomized item chances.
- **WHY:** Selling real-money loot boxes with randomized values triggers California Unfair Competition Law (§ 17200) unlawful-gambling suits—even by minor players seeking prospective injunctive relief and attorney fees—forcing court litigation unless valid EULA arbitration applies.
- **PROOF:** B.D. v. Blizzard Entertainment, Inc., No. D078506 (Cal. Ct. App. Mar. 29, 2022) — minor's Overwatch Loot Box UCL § 17200 suit ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MEDIA-071` — live_event_data_exclusivity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER build a live broadcast or esports media business model assuming copyright or "hot-news" misappropriation bars third parties from transmitting live scores.
- **WHEN:** When broadcasting live games or matches and attempting to block external services from relaying scores tabulated from those broadcasts.
- **WHY:** Although a narrow INS "hot-news" exception survives federal Copyright Act preemption, independently tabulating real-time scores and game-state facts from TV and radio broadcasts of games in progress does not misappropriate the organizer's property, defeating permanent injunctions.
- **PROOF:** National Basketball Ass'n v. Motorola, Inc. (2d Cir. Jan. 30, 1997) — permanent injunction against SportsTrax pagers and AOL data feed reversed ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MEDIA-073` — eula_forum_selection (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on an unvetted EULA forum-selection clause alone to establish personal jurisdiction over a foreign corporate licensee in U.S. court.
- **WHEN:** When suing an out-of-country enterprise licensee for copyright infringement in the software licensor's home U.S. federal district.
- **WHY:** If the court finds the license agreement's forum-selection clause unenforceable against the foreign defendant and no independent constitutional basis for personal jurisdiction exists, the entire copyright action is dismissed at the pleading stage for lack of personal jurisdiction.
- **PROOF:** Micro Focus (US), Inc. v. Bell Canada, 686 F. Supp. 2d 564 (D. Md. 2010) — dismissed for lack of personal jurisdiction ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MEDIA-074` — asset_scraping_client_auth (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER run automated retrieval programs against a competing vendor's servers to copy linked databases and images merely because the mutual client asserts data ownership.
- **WHEN:** When migrating a client's catalogs, images, or structured media off a prior vendor's hosted database during a contract dispute.
- **WHY:** Where a vendor transforms raw client files into a searchable database with linked data and images and ownership is contested, client authorization to extract the data does not automatically defeat computer-trespass and copyright-infringement claims on summary judgment.
- **PROOF:** Snap-On Business Solutions Inc. v. O'Neil & Associates, Inc., 708 F. Supp. 2d 669 (N.D. Ohio 2010) — summary judgment denied in part ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MEDIA-076` — archival_documentary_publicity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER bring right-of-publicity, consumer-confusion, or unjust-enrichment claims expecting to block theme-based archival films shot with dedicated storytelling cameras.
- **WHEN:** When event participants challenge historical highlight or documentary compilations built from dedicated production camera footage.
- **WHY:** Theme-based compilations using dedicated camera operators who choose what and whom to feature to tell the story of the game—distinct from broadcast feeds—defeated former players' publicity, confusion, and unjust-enrichment claims completely on summary judgment.
- **PROOF:** Dryer v. National Football League (D. Minn. Oct. 10, 2014) — summary judgment granted to NFL on all claims across 47–91 NFL Films productions ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MEDIA-078` — copyright_bankruptcy_liability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume personal bankruptcy will discharge a monetary judgment entered against you for copyright infringement.
- **WHEN:** When an individual creator or developer incurs a civil judgment for copyright infringement and subsequently seeks debt discharge in bankruptcy proceedings.
- **WHY:** Under 11 U.S.C. § 523(a)(6), the Bankruptcy Code bars discharge of debts resulting from "willful and malicious" injury by the debtor; courts can affirm summary judgment holding a copyright infringement judgment nondischargeable even when the debtor contends the infringing conduct was not willful and malicious.
- **PROOF:** In re John William Hibbs (Demetrios James Sophos v. John William Hibbs), 122 F.3d 1071 (9th Cir. 1997) (affirming BAP and Bankruptcy Court summary judgment of nondischargeability under 11 U.S.C. § 523(a)(6)) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MEDIA-079` — copyright_preemption (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on state common-law tort theories as parallel claims to recover for alleged copying of creative works in films, books, or adaptations.
- **WHEN:** When asserting or defending creative-work infringement claims alleging unauthorized reproduction or adaptation across media such as books, films, and novelizations.
- **WHY:** The federal Copyright Act (17 U.S.C. § 101 et seq.) preempts overlapping common-law tort theories, causing those tort claims to be dismissed either as statutorily preempted or for failure to state a claim.
- **PROOF:** Whitehead v. Paramount Pictures Corp., 53 F. Supp. 2d 38 (D.D.C. 1999) (granting summary judgment to Paramount Pictures, Disney, Time Warner, and co-defendants on Copyright Act and common-law claims) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MEDIA-080` — copyright_litigation_risk (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER file a creative-work copyright infringement suit expecting a Fed. R. Civ. P. 56(f) discovery motion to block early summary judgment when works lack substantial similarity.
- **WHEN:** When suing media studios, publishers, or distributors for copyright infringement over derivative films or novelizations without clear substantial similarity between the works.
- **WHY:** A court can evaluate the works directly and grant summary judgment to defendants for lack of substantial similarity notwithstanding a pending Rule 56(f) discovery motion, exposing the losing plaintiff to prevailing-party attorneys' fees and costs motions under 17 U.S.C. § 505.
- **PROOF:** Whitehead v. Paramount Pictures Corp., 53 F. Supp. 2d 38 (D.D.C. 1999) (granting summary judgment for lack of substantial similarity over BAD COMPANY and MISSION: IMPOSSIBLE; Time Warner, Warner Bros., and HBO moved for fees and costs under 17 U.S.C. § 505) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MEDIA-081` — gaming_hardware_forfeiture (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat a trial-court dismissal returning seized video gaming machines as final if the court bypassed the statutory rule-to-show-cause and responsive-pleading sequence.
- **WHEN:** When contesting civil forfeiture of video draw poker machines, coin-operated gaming cabinets, or co-located currency on leased premises under the Florida Contraband Forfeiture Act (Fla. Stat. §§ 932.701-.704).
- **WHY:** Departures from the mandatory statutory forfeiture sequence—verified petition for rule to show cause, ex parte issuance, service on all ownership and security-interest claimants, responsive pleading with affirmative defenses, and a forfeiture hearing—render a dismissal premature and require appellate reversal of the order returning the confiscated property.
- **PROOF:** In re Forfeiture of the Following Described Property Six Video Draw Poker Machines (Fla. 1st DCA June 9, 1989) (reversing dismissal returning six video draw poker machines, twelve slot machines, five coin-operated slot machines, jewelry, and $602.11) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `MEDIA-137` — incentivized_ua_regulatory_cliff (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on third-party incentivized offerwall marketing for over half of user acquisition in a F2P mobile game portfolio.
- **WHEN:** When shifting post-ATT UA budgets into reward-app networks that pay players gift cards or real money to install and hit in-game milestones.
- **WHY:** Cash-for-milestone installs manufacture artificial early-funnel retention without organic product-market fit and create an existential regulatory cliff if federal/state authorities or app stores deem cash-incentivized installs illegal gambling inducement.
- **PROOF:** Playtika's FY2024 Form 10-K discloses that incentivized marketing accounted for over 50% of UA activity in certain games (and heavily at SuperPlay Ltd., which incurred a $114M net loss in 2024), exposing revenues to regulatory and platform crackdowns. ([source](https://www.sec.gov/Archives/edgar/data/1828016/000182801625000011/playtika-20241231.htm))

### `MEDIA-140` — multi_currency_obfuscation_ftc (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER layer opaque multi-tier virtual currencies over randomized gacha pulls or market anime-styled loot boxes without verifiable under-16 parental gates.
- **WHEN:** When operating gacha monetization using multi-step fiat-to-currency conversions and bright anime aesthetics that attract underage players.
- **WHY:** Multi-layered virtual currencies that obscure real-dollar pull costs plus misrepresented five-star drop framing violate FTC Act Section 5, while youth-appealing art and influencer marketing trigger COPPA child-directed liability and age-gated purchase bans.
- **PROOF:** In January 2025, Cognosphere (HoYoverse / Genshin Impact) agreed to a $20 million FTC/DOJ settlement and was barred from selling loot boxes to users under age 16 without explicit parental consent over deceptive odds and obfuscated currency layers. ([source](https://fkks.com/passle-post/the-cost-of-non-compliance-federal-trade-commission-fines-hoyoverse-20-million-over-genshin-impact-loot-boxes/))

### `MEDIA-149` — platform_targeting_release (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT mandate simultaneous launch parity on an outgoing console generation solely to double-dip before next-gen install bases mature.
- **WHEN:** When a flagship open-world title nears the end of a console lifecycle and target asset complexity exceeds legacy HDD I/O and memory ceilings.
- **WHY:** Streaming assets engineered for next-gen memory and storage onto aging base consoles produces catastrophic crash loops and texture pop-in, converting the larger legacy install base into a mass-refund liability that forces platform holders to delist the SKU.
- **PROOF:** Cyberpunk 2077 rollout investigation (Jason Schreier / Bloomberg via Engadget, Jan 2021): CD Projekt Red insisted on simultaneous old- and new-gen release to "double dip," severely underestimating base console slow hard drives and limited memory, culminating in unplayable console builds, blanket refunds, and Sony Interactive Entertainment pulling the game from the PlayStation Store from Dec 2020 until mid-2021. ([source](https://www.engadget.com/cyberpunk-2077-103735436.html))

### `MEDIA-150` — engine_content_coupling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER execute a core perspective or design reset simultaneously while building or overhauling the underlying game engine concurrently.
- **WHEN:** When studio leadership pivots core camera or gameplay pillars at the start of full production without an already-frozen engine baseline.
- **WHY:** Content teams author levels and mechanics against shifting engine APIs that break mid-flight, creating a compounding rework loop where neither tools nor gameplay stabilize before commercial release windows lock.
- **PROOF:** Cyberpunk 2077 rollout investigation (Kotaku summarizing Bloomberg, Jan 2021): Full production did not begin until 2016 after The Witcher 3, when management hit a reset shifting from third-person to first-person while building the engine concurrently, contributing to severe instability and Sony delisting in Dec 2020. ([source](https://kotaku.com/report-cyberpunk-development-didnt-really-start-until-1846072894))

### `MEDIA-152` — engine_genre_mismatch (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER mandate a publisher-owned first-person-shooter engine for an open-world third-person RPG without budgeting ground-up tooling rewrites.
- **WHEN:** When corporate engine standardization pushes an RPG or open-world team onto proprietary tech architected around corridor shooters.
- **WHY:** Essential genre primitives do not exist in the engine pipeline, forcing gameplay programmers to build low-level infrastructure inside an inflexible architecture instead of iterating on player-facing mechanics.
- **PROOF:** Anthem development postmortem (Business Insider citing Kotaku, Apr 2019): EA required BioWare to use DICE's Battlefield-oriented Frostbite engine, forcing developers to build basic third-person RPG features like inventory systems, save states, and camera controls from scratch while fighting constant bugs. ([source](https://www.businessinsider.com/anthem-bioware-crunch-working-conditions-report-2019-4))

### `MEDIA-154` — live_service_market_timing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT greenlight a trend-chasing live-service shooter on an 8-year production horizon without a mid-cycle market-saturation kill gate.
- **WHEN:** When a publisher commits to a multiplayer genre during a boom cycle and production stretches past five years.
- **WHY:** Incumbents spend those intervening years compounding network effects and player fatigue; a late entrant without sharp differentiation fails to reach critical matchmaking mass and faces total shutdown within days of launch.
- **PROOF:** Concord shutdown postmortem (IGN, Oct 2024): After ~8 years in development under Firewalk Studios, Concord launched Aug 23, 2024 into a saturated market dominated by free-to-play titles (Overwatch 2, Apex Legends, Valorant, Fortnite), selling ~25,000 units before Sony shut down servers on Sept 6, 2024—just 14 days post-launch. ([source](https://nordic.ign.com/firewalk-studios-probablymonsters-project/87297/news/concord-game-director-steps-down-as-staff-at-sony-owned-firewalk-await-their-fate-report))

### `MEDIA-155` — monetization_network_effects (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT charge an upfront box-price paywall on an unproven multiplayer-only IP competing directly against entrenched free-to-play rivals.
- **WHEN:** When a team-based online title depends on high day-one concurrent populations while competing genres offer zero-cost entry.
- **WHY:** An upfront price creates severe friend-group adoption friction, starving matchmaking queues at launch and triggering a negative feedback loop of empty lobbies, refund waves, and unrecoverable word-of-mouth collapse.
- **PROOF:** Concord commercial failure report (IGN, Oct 2024): Demanding a $40 upfront price tag against free-to-play hero shooters, Concord peaked at just 697 concurrent Steam players and ~25,000 total estimated units across PS5 and PC, triggering full refunds and permanent server shutdown in two weeks. ([source](https://nordic.ign.com/firewalk-studios-probablymonsters-project/87297/news/concord-game-director-steps-down-as-staff-at-sony-owned-firewalk-await-their-fate-report))

### `MEDIA-156` — funding_governance_deadlines (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT run a commercial game studio on self-funded royalty cash reserves without hard external delivery deadlines or kill-switches.
- **WHEN:** When hit royalties make a founder independently wealthy and able to self-finance open-ended production delays without publisher oversight.
- **WHY:** Removing external financial forcing functions eliminates the boundary between iteration and perpetual perfectionism, allowing unshipped scope creep to burn tens of millions until reserves exhaust and the studio folds.
- **PROOF:** Duke Nukem Forever postmortem (Wired summary via Rock Paper Shotgun, Dec 2009): Funded by Duke Nukem 3D royalties and personal reserves, 3D Realms co-founder George Broussard answered to no corporate publisher—famously telling staff "We could go another five years without shipping a game"—enabling 12+ years of delays until the studio collapsed in 2009. ([source](https://www.rockpapershotgun.com/wireds-duke-nukem-analysis))

### `MEDIA-157` — engine_migration_churn (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER scrap a working engine pipeline mid-production to chase a newly unveiled competitor engine without freezing content rewrites.
- **WHEN:** When a rival engine debuts during mid-production and leadership fears existing visuals will look dated by launch.
- **WHY:** Each engine migration discards years of level geometry, tooling, and scripted sequences while resetting the engineering learning curve—guaranteeing the project trails the moving technology frontier indefinitely.
- **PROOF:** Duke Nukem Forever engine timeline (Event-driven.io, 2024): 3D Realms started on the Build engine in 1996, paid $500,000 to license id's Quake II engine in 1997 (producing an E3 1998 trailer), then scrapped that Quake II work in 1998 to switch to the original Unreal engine, fueling over a decade of development hell. ([source](https://event-driven.io/en/avoid-duke-nukem-forever-mode/))

### `MEDIA-167` — broadcast_content_rating_and_vchip_compliance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume household V-chip parental controls mitigate FCC indecency liability during live daytime or prime-time sports entertainment telecasts.
- **WHEN:** Broadcasters stage adult musical or variety acts inside live sporting events airing during the 6 a.m.–10 p.m. regulated indecency window (47 C.F.R. § 73.3999).
- **WHY:** Sports broadcasts, news, and commercials carry no TV parental-guideline ratings under FCC rules, and fewer than 10% of parents actively enable V-chips, leaving zero client-side rating enforcement for family-marketed live telecasts.
- **PROOF:** Rejecting CBS's technological-landscape defense in the $550,000 Super Bowl XXXVIII Forfeiture Order (8:30 p.m. EST broadcast), the FCC noted sports programming is exempt from V-chip ratings (13 FCC Rcd 8232) and cited Ad Council data that <10% of parents use V-chips while 80% of owners are unaware of them (FCC 06-19, ¶ 34 & fn 117, 2006). ([source](https://docs.fcc.gov/public/attachments/FCC-06-19A1.pdf))

### `MEDIA-168` — broadcast_administrative_law_and_litigation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on historical FCC "fleeting material" safe harbors or independent-contractor talent defenses to omit live video-delay protection on live broadcasts.
- **WHEN:** A network airs live unscripted performances relying on past agency staff dismissal letters or non-employee talent status rather than technical delay safeguards.
- **WHY:** Even when appellate courts reject respondeat superior over independent contractors or vacate retroactive fines for unannounced APA policy shifts (following the 2004 Golden Globe Awards and Young Broadcasting orders), omitting available live video delay exposes broadcasters to future recklessness liability.
- **PROOF:** In CBS Corp. v. FCC (535 F.3d 167, 3d Cir. July 21, 2008), the Third Circuit vacated the $550,000 Super Bowl XXXVIII fine under the APA for departing from prior fleeting-material policy and held talent were independent contractors, yet warned that failing to deploy available video delay on live broadcasts can satisfy statutory "recklessness" (DOJ OSG Cert Petition, 2008). ([source](https://www.justice.gov/osg/brief/fcc-v-cbs-corp-petition-0))

### `MEDIA-175` — game_monetization (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER gate core progression in an indie text-based or idle RPG behind restrictive energy mechanics, banner ads, and pay-to-progress automation locks.
- **WHEN:** When designing monetization mechanics for niche idle, incremental, or text-based RPGs targeting organic Reddit gaming communities.
- **WHY:** Incremental RPG players treat stamina gates and forced ad banners as hostile pay-to-win friction incompatible with continuous background progression, triggering community review-bombing and stalling organic Reddit word-of-mouth.
- **PROOF:** Kenneth Law (Harpagia, $155K/year solo mobile game) stalled early due to severe r/incremental_games and r/iosgaming backlash over energy systems and ad banners, only surging to $13K-$15K/mo after removing both in favor of a one-time premium unlock plus optional buff ads. ([source](https://www.youtube.com/watch?v=axH1e2cZSrw))

### `MEDIA-177` — newsletter_monetization (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER bolt a paid subscription tier onto a sponsorship-funded B2B newsletter without proving non-cannibalizing demand
- **WHEN:** When monetizing a creator-led marketing newsletter whose primary revenue engine is B2B sponsorships
- **WHY:** Paywalled tiers split editorial bandwidth and cap free subscriber growth, directly shrinking the total reach and sponsorship inventory that power high-six-figure newsletter economics.
- **PROOF:** While scaling Marketing Examined to $845,601/year primarily via sponsorships and organic X/SEO distribution, Alex Garcia launched and subsequently had to shut down a paid newsletter tier ("Growth Marketing Examined"). ([source](https://www.youtube.com/watch?v=5MaPEK-yVVY))

### `MEDIA-159` — marketing_ip_positioning (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT strip the defining genre or setting noun from a flagship adaptation's title out of knee-jerk panic over an unrelated box-office bomb.
- **WHEN:** When studio marketing executives delete a recognizable planetary or genre anchor from an unfamiliar literary IP's title late in campaign rollout.
- **WHY:** Removing the setting cue leaves general audiences unable to decode what a $300M+ spectacle is about from an obscure protagonist name alone, gutting opening-weekend awareness and forcing massive corporate write-downs.
- **PROOF:** John Carter box-office postmortem (CBC News, Apr 2012): On a production and marketing budget exceeding $300M, Disney shortened "John Carter of Mars" to "John Carter," grossing ~$284M worldwide and forcing a $200M write-down that triggered Walt Disney Studios chairman Rich Ross's resignation. ([source](https://www.cbc.ca/news/entertainment/disney-film-boss-quits-after-200m-john-carter-flop-1.1284276))

## Tier A — Empirical Failure Modes & Postmortems (62)

### `MEDIA-166` — virtual_ecology_faucet_drain (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER create an automated or background earning mode that pulls OS sensor counters to mint inflationary utility tokens while bypassing the asset durability repair sink.
- **WHEN:** When a passive background mode awards uncapped utility tokens from mobile health-data step counts without deducting sneaker endurance/HP.
- **WHY:** Wear-and-tear repair is the primary mandatory recurring sink binding active earners; exempting passive health-data steps from durability loss creates a pure zero-burn token faucet that leaks unbacked inflationary supply onto secondary markets.
- **PROOF:** STEPN M2E economy (Gemini Cryptopedia Feb 26, 2025): while Solo Mode GST rewards require burning unlimited-supply GST for sneaker repairs and HP restoration, Background Mode pulls step counts from mobile device health data when the app is off and explicitly states "Steps achieved in background mode will not reduce sneaker endurance." ([source](https://www.gemini.com/es/cryptopedia/stepn-nft-sneakers-gmt-token-gst-crypto-move-to-earn-m2e))

### `MEDIA-022` — anti_cheat_architecture (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT escalate technical anti-bot obfuscation and challenge difficulty when a commercial black market exists for bots.
- **WHEN:** Multiplayer games where third parties or players monetize working automation scripts.
- **WHY:** Raising the engineering cost of building a bot increases the scarcity value and commercial profit margin of working bots—and simultaneously attracts hobbyists motivated by breaking difficult protections—creating a losing arms race.
- **PROOF:** Online multiplayer API anti-botting incentive analysis (commercial bot black-market pricing under escalating safeguard complexity). ([source](https://gamedev.stackexchange.com/a/99115))

### `MEDIA-024` — competitive_meta_balance (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT attempt to sustain multiple viable strategies in competitive multiplayer solely through independent numerical balancing without asymmetric counter-play.
- **WHEN:** Designing competitive multiplayer mechanics, loadouts, or build trees exposed to crowd-sourced optimization.
- **WHY:** Any transitive numerical system can be solved to a single optimal strategy; only intransitive rock-paper-scissors loops (Strategy A beats B, B beats C, C beats A) create mind games rooted in human psychology, which cannot be statically optimized into one dominant build.
- **PROOF:** Competitive multiplayer meta-collapse analysis contrasting Riot Games' LoL Rune tuning with intransitive rock-paper-scissors strategy loops. ([source](https://gamedev.stackexchange.com/a/162761))

### `MEDIA-043` — virtual_economy (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT operate a fixed-supply virtual currency economy without continuous, offline-ticking holding costs or depreciation sinks.
- **WHEN:** Fixed-cap MMO economies (e.g., 100 players sharing 1,000,000 gold) once early earners reach steady-state gear or abandon characters.
- **WHY:** In a zero-minting economy, every unit of currency held by non-spending steady-state hoarders ("Scrooge McDucks") or dormant accounts is permanently locked out of circulation; without periodic gear wear/repairs, property/mount upkeep, or wealth taxes that trickle even while offline, active liquidity starves.
- **PROOF:** Fixed-currency small-scale MMO economy model (1M gold / 100-player server cap and 9k gold / 9-player playtest; gear wear/repair, luxury/property taxes, and offline banking/wealth fees). ([source](https://gamedev.stackexchange.com/a/162403))

### `MEDIA-056` — virtual_economy_taxation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume an in-game marketplace transaction tax will reduce trading volume for items priced at tax boundaries.
- **WHEN:** Implementing or adjusting a transaction tax in a large-scale MMO player marketplace (e.g., Grand Exchange).
- **WHY:** Causal inference on Old School RuneScape's market intervention found that introducing a transaction tax did not meaningfully affect the trading volume of items situated at the tax boundaries.
- **PROOF:** Market Interventions in a Large-Scale Virtual Economy (Old School RuneScape transaction tax study) ([source](http://arxiv.org/abs/2210.07970v1))

### `MEDIA-101` — multiplayer_brawler_combat_design (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT combine fighting-game mechanical execution and competitive 'play-to-win' integrity inside a multiplayer free-for-all brawler.
- **WHEN:** When designing a 3+ player free-for-all brawler where players are promised both deep combat mastery and a competitive winner-take-all outcome.
- **WHY:** In a free-for-all, politics—identifying the best fighter, ganging up via temporary alliances, playing down your strength, and betraying allies late—is the game-theoretically optimal strategy, causing social manipulation rather than combat skill to decide the winner.
- **PROOF:** Alex Jaffe (Riot Games R&D), GDC talk 'Cursed Problems in Game Design' (citing Elias, Garfield & Gutschera's 'Characteristics of Games'), analyzing why a competitive free-for-all martial arts brawler breaks combat mastery. ([source](https://www.youtube.com/watch?v=8uE6-vIi1rQ))

### `MEDIA-102` — party_brawler_randomness_tuning (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT enforce strict deterministic 'best-skill-always-wins' rules in a 4-player brawler when you need to defuse free-for-all politics.
- **WHEN:** When adapting a chaotic multiplayer brawler (like 4-player Super Smash Bros. party mode rather than 1v1 no-items Final Destination) to keep play fun.
- **WHY:** Guaranteeing that pure combat skill decides a 4-player brawl invites anti-leader ganging up and unfulfillable promises; weakening both combat-control and win-guarantee promises by injecting random items, stage hazards, and Smash Balls creates a fulfillable box of constraints.
- **PROOF:** Alex Jaffe (Riot Games R&D), GDC talk 'Cursed Problems in Game Design', contrasting 4-player Super Smash Bros. party mode with random items, stage hazards, and Smash Balls against 1v1 no-items Final Destination. ([source](https://www.youtube.com/watch?v=8uE6-vIi1rQ))

### `MEDIA-135` — post_att_ua_cross_platform_contamination (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume Apple ATT and IDFA deprecation only breaks iOS user acquisition while leaving Android ROAS models intact.
- **WHEN:** When scaling a whale-monetized mobile F2P game using lookalike and ROAS optimization on shared ad networks such as Meta.
- **WHY:** Ad networks train bidder models across pooled cross-platform conversion signals; stripping iOS IDFA telemetry degrades predictive targeting accuracy on Android too, lowering revenue efficiency per acquired user across both OS ecosystems.
- **PROOF:** Naavik's 2023 Strategy & Card F2P report shows mobile F2P IAP revenue declining across both iOS and Android immediately after April 2021 IDFA deprecation even as downloads stayed flat or rose. ([source](https://naavik.co/deep-dives/mobile-f2p-strategy-card-genre-report-2023/))

### `MEDIA-169` — emergency_alert_system_compliance_and_audio_qc (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER distribute or broadcast syndicated documentaries or weather features containing unstripped real or simulated Emergency Alert System (EAS) attention tones.
- **WHEN:** Acquired third-party documentary, news-magazine, or storm-chasing audio feeds retain embedded NOAA or EAS alert tones outside an actual emergency, authorized test, or qualifying PSA.
- **WHY:** Live EAS encoders/decoders monitor program audio for attention tones; airing unstripped tones triggers false automated alert relays, desensitizes audiences, and multiplies strict-liability violations of 47 C.F.R. §§ 11.31 and 11.45 across every downstream affiliate.
- **PROOF:** On May 24, 2023, a U.S. public media distributor aired a BBC tornado-chasing program containing NOAA EAS tones across 46 owned radio stations and ~500 affiliated stations, drawing three FCC LOIs and an $86,400 Consent Decree penalty plus a 2-year compliance plan in late 2025 (Pillsbury FCC Enforcement Monitor, Dec 2025). ([source](https://www.pillsburylaw.com/en/news-and-insights/fcc-enforcement-monitor-dec-2025.html))

### `MEDIA-174` — live_event_power_distribution_and_switchgear (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT deploy newly installed protective switchgear relays on live stadium broadcast feeds without peak-load fault-curve validation across split incoming substation cables.
- **WHEN:** Venue utilities install new protective relay equipment inside incoming switchgear vaults specifically to guard against prior stadium outage vulnerabilities ahead of a flagship live broadcast.
- **WHY:** A defective or miscalibrated protective relay installed to prevent cable faults can nuisance-trip under mega-event broadcast and stadium load profiles despite passing earlier events, instantaneously severing venue power and live feeds.
- **PROOF:** During Super Bowl XLVII on Feb 3, 2013, a newly installed Entergy New Orleans protective relay in the Superdome switchgear "vault"—added after the 2011 Candlestick Park MNF outage and trouble-free during Jan 2013's Sugar Bowl—failed and tripped the split incoming substation feed, cutting half the stadium lights and halting the live CBS telecast for 34 minutes (The Guardian / NBC Sports, Feb 8, 2013). ([source](https://www.theguardian.com/sport/2013/feb/08/super-bowl-blackout-power-device))

### `MEDIA-178` — web_game_monetization (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT lock the core daily loop of a viral casual web game behind a hard subscription paywall before capturing ad-monetized scale
- **WHEN:** Monetizing a high-volume, short-session browser game built for daily social sharing
- **WHY:** Gating the core daily challenge behind a paywall kills the group-chat FOMO and social sharing loop (53% share rate) required to hit hundreds of thousands of MAU, forfeiting high-margin programmatic display ad revenue for negligible subscription volume.
- **PROOF:** Frank Michael Smith kept GeoSports' core daily trivia game free—scaling to 700K MAU and $40K+/month with $30K-$35K/month coming from programmatic web ads and the remainder from optional GeoGames Pro subscriptions. ([source](https://www.youtube.com/watch?v=s9aLA4IOSZE))

### `MEDIA-179` — short_form_algorithm_decay (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT stop filming short-form videos yourself or keep UGC creators repeating formats that worked several months ago
- **WHEN:** When managing an active TikTok/Instagram creator network after your initial viral app-install templates start fatiguing
- **WHY:** Short-form platform algorithms expire winning formats within months, and creators disregard direction from founders who no longer test hooks in the feed themselves.
- **PROOF:** Jay Raavi (NomadTable) remained one of his app's top-performing creators alongside ~60 contracted creators specifically to detect dying formats early and retain credibility when directing creative pivots. ([source](https://www.youtube.com/watch?v=0sO2OSN3jZw))

### `MEDIA-021` — anti_cheat_architecture (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT expose an atomic REST API backend for a browser strategy/simulation game and expect client-side anti-bot defenses to stop automation.
- **WHEN:** Online multiplayer games built as browser front-ends issuing discrete HTTP actions (e.g., "build thing A on location X") over open REST APIs.
- **WHY:** With zero control over the user's machine and an open HTTP API, botters outnumber developers and work full-time against safeguards; even invasive memory/filesystem scanners (like Steam's) fail to stop all bots, while escalating ad-hoc checks turns the codebase into fragile, error-prone friction for legitimate users.
- **PROOF:** Browser-based REST API strategy game anti-botting analysis citing Steam's memory/filesystem scanning limits and developer-vs-botter asymmetry. ([source](https://gamedev.stackexchange.com/a/99115))

### `MEDIA-038` — multiplayer_netcode (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT broadcast full world-state snapshots to every client on each simulation turn.
- **WHEN:** Server-authoritative multiplayer games syncing nearby world state every turn (e.g., 30ms to 300ms intervals).
- **WHY:** Transmitting static or unchanged entity state every tick saturates bandwidth; send full perceptions only on login and zone entry, then send differential perceptions containing only modified attributes of changed objects plus object spawns and removals.
- **PROOF:** Arianne Project / Marauroa framework and Stendhal 2D RPG (300ms turn interval full-perception vs differential-perception sync). ([source](https://gamedev.stackexchange.com/a/1624))

### `MEDIA-060` — automated_game_balancing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER use a single-objective optimization target when automatically balancing game decks or asymmetric rulesets.
- **WHEN:** Building automated simulation-based game balancing pipelines for card or strategy games (e.g., Top Trumps or RTS decks).
- **WHY:** Gameplay fairness (e.g., win rate) and excitement (e.g., average number of tricks) are distinct objectives that cannot be captured by a single-objective method; a multi-objective evolutionary algorithm is required to match or outperform published decks.
- **PROOF:** Demonstrating the Feasibility of Automatic Game Balancing (Top Trumps single-objective vs. multi-objective comparison) ([source](http://arxiv.org/abs/1603.03795v1))

### `MEDIA-061` — automated_game_balancing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** DO NOT optimize parameterized game rules from uniform small-sample LLM self-play rollouts without adaptive sampling and multi-hundred-game validation.
- **WHEN:** Tuning multi-parameter asymmetric game rulebooks (e.g., 12 parameters in CivMini) using LLM agents reading textual rules.
- **WHY:** LLM self-play yields noisy estimates of faction win rates; reliably converging to near-even empirical win rates requires surrogate Bayesian optimization with Expected-Improvement adaptive sampling to focus rollouts on promising candidates plus 200- to 300-game independent evaluations.
- **PROOF:** RuleSmith: Multi-Agent LLMs for Automated Game Balancing (CivMini 200- and 300-game evaluations) ([source](http://arxiv.org/abs/2602.06232v2))

### `MEDIA-066` — economy_hyperinflation_modeling (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT fit an unsegmented power-law finite-time singularity curve to price series contaminated by a crossover into a stationary regime.
- **WHEN:** Testing multi-decade or stabilized hyperinflation trajectories for pure super-exponential singularity signatures.
- **WHY:** Unlike pure singularity episodes in Germany, Hungary, Peru, and Bolivia, data from Brazil, Israel, and Nicaragua show that crossovers toward a stationary regime significantly contaminate super-exponential growth and break pure power-law singularity fits.
- **PROOF:** Finite-Time Singularity Signature of Hyperinflation (Brazil, Israel, and Nicaragua crossover contamination) ([source](http://arxiv.org/abs/physics/0301007v1))

### `MEDIA-131` — llm_game_state_grounding (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** DO NOT prompt an LLM to generate postmortem commentary on a game position without injecting raw Monte Carlo or engine simulation data.
- **WHEN:** Building AI game-analysis tools, post-game explainers, or automated coaching skills for board or strategy games.
- **WHY:** Without concrete simulation metrics and search evaluations inside the prompt, the LLM guesses board dynamics from surface patterns and fabricates plausible-sounding but factually false tactical evaluations.
- **PROOF:** HN veteran cdelsolar (author of Scrabble AI Macondo) in "Show HN: A Claude Code skill to analyze your chess games" thread notes his explainer avoids hallucinating only because prompts include raw Monte Carlo simulation data. ([source](https://news.ycombinator.com/item?id=49857528))

### `MEDIA-133` — llm_tactical_search_delegation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** DO NOT force an LLM to compute or step through detailed tactical move lines itself instead of extracting themes from an external search tree.
- **WHEN:** Engineering LLM-powered game postmortem workflows that explain why one move works in one variation and fails in another.
- **WHY:** Directly forcing LLMs to inspect tactical lines in-context breaks down on concrete move nuances; reliable explanation requires comparing pre-computed branches from an external search tree, which also demands heavy token budgets.
- **PROOF:** HN veteran Bootvis in "Show HN: A Claude Code skill to analyze your chess games" thread reports that forcing the model to look at lines in detail failed, requiring search-tree extraction and compare-and-contrast across variants. ([source](https://news.ycombinator.com/item?id=49857528))

### `MEDIA-023` — competitive_meta_balance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume multi-strategy parity observed across ~12 internal QA testers and ~100 beta testers will survive public launch.
- **WHEN:** Shipping competitive multiplayer games to thousands or millions of players (LoL/Dota 2 scale) with diverse strategic options.
- **WHY:** Public playerbases scrutinize mechanics at vastly greater scale, cross-pollinate tricks encountered in matches, and publish cumulative analyses via forums and wikis, rapidly isolating and converging on any strategy with even a marginal optimization edge.
- **PROOF:** League of Legends and Dota 2 post-patch meta convergence despite Riot's Runes system and pre-release QA/beta testing. ([source](https://gamedev.stackexchange.com/a/162761))

### `MEDIA-026` — economy_item_design (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER balance late-game encounters to be impassable unless the player hoarded earlier rare one-shot items.
- **WHEN:** Tuning late-game boss or dungeon difficulty in games where earlier rare one-shot consumables could be freely spent.
- **WHY:** Without explicit designer rules forbidding early consumption, players who actually used their one-shots as intended earlier hit an unwinnable progression wall late in the run through no fault of their own.
- **PROOF:** As analyzed in RPG consumable design, gating late-game difficulty behind previously granted rare one-shots softlocks ("bones") players who spent them earlier without being warned to save them. ([source](https://gamedev.stackexchange.com/a/55567))

### `MEDIA-029` — game_ai_design (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT let FPS or action enemy AI aim and fire immediately on unobstructed line-of-sight checks without deliberate human-limitation modeling.
- **WHEN:** Real-time action or first-person shooter AI operating on exact engine world-state coordinates and frame-rate polling.
- **WHY:** Computer agents lack human sensory latency, fatigue, and motor error, so unconstrained optimal logic snaps and hits with 100% accuracy on the first frame a single pixel of the player becomes visible—replicating an unbeatable multiplayer aimbot and destroying player agency.
- **PROOF:** The minimal FPS targeting loop (if lineIsUnobstructed -> rotateTowards -> shoot) exhibits exact aimbot behavior unless artificially degraded with delayed reaction, limited perception, inattentiveness, and aim inaccuracy. ([source](https://gamedev.stackexchange.com/a/149710))

### `MEDIA-039` — qa_tooling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER omit debug cheat tools (noclip/fly, invulnerability, insta-kill, resource/item spawning) during development out of fear they will trivialize gameplay.
- **WHEN:** Active development and testing of multi-stage games or large-team pipelines before progression, combat, and economy logic are bug-free.
- **WHY:** Without rule-breaking shortcuts to bypass a glitched trigger or overtuned bottleneck, a single localized progression bug halts all testing of every downstream level, purchaseable, and quest until a fix lands.
- **PROOF:** Production QA practice identifies missing bypass cheats as a direct multiplier of "walkthrough breaks"—deadlocking other developers and testers when a single broken puzzle door, encounter, or economy gate blocks downstream content. ([source](https://gamedev.stackexchange.com/a/150564))

### `MEDIA-044` — virtual_economy (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT implement uncapped PvP wealth theft as an anti-hoarding redistribution mechanic in a virtual economy.
- **WHEN:** Allowing players to steal currency from active or sleeping/offline characters to force hoarded wealth back into circulation.
- **WHY:** Without a strict cap fixed as a percentage of current wealth per timeframe, coordinated groups can gang up on a target and wipe out 100% of their wealth, causing total player ruin instead of creating proportional incentives to target misers and spend cash on security.
- **PROOF:** Fixed-currency MMO anti-hoarding design model (percentage-capped wealth theft per timeframe plus spendable security defenses for sleeping/offline camps). ([source](https://gamedev.stackexchange.com/a/162403))

### `MEDIA-045` — virtual_economy (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely solely on monster or mineral respawn timers to prevent currency inflation in an MMORPG with farmable spawns.
- **WHEN:** Persistent online worlds where players can continuously farm respawning monsters and resource nodes indefinitely.
- **WHY:** Respawn timers only throttle the injection rate of raw currency and materials, not cumulative money supply, so total currency expands without bound unless permanently removed via non-recoverable money sinks (PvP asset destruction, consumables like ammo/potions/food, and recurring upkeep/rent).
- **PROOF:** EVE Online virtual economy currency sinks (full PvP ship/item destruction only partially offset by insurance, plus office rent, station fuels, and ammunition). ([source](https://gamedev.stackexchange.com/a/1099))

### `MEDIA-046` — virtual_economy (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT allow upgraded, enchanted, and gem-socketed gear to remain indefinitely tradable after players outlevel it.
- **WHEN:** Loot- and crafting-driven RPGs where players apply enchantments or gems to gear and later replace it with superior items.
- **WHY:** If superseded upgraded gear stays tradable, both the base item and all attached crafting value remain in circulation and compound market inflation; Bind-on-Pickup/Bind-on-Equip and destructive upgrades/sub-par recycling permanently retire items and their sunk value at the moment players celebrate new loot.
- **PROOF:** World of Warcraft Bind-on-Pickup / Bind-on-Equip item binding and upgrade/sub-par recycling value destruction mechanics. ([source](https://gamedev.stackexchange.com/a/1099))

### `MEDIA-057` — virtual_economy_item_sinks (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT deploy an automated developer-run item sink expecting it to curb luxury prices or suppress trade volume.
- **WHEN:** Operating a large-scale virtual economy where developer interventions systematically remove existing items from player circulation.
- **WHY:** Causal inference analysis of Old School RuneScape demonstrates that the item sink actively contributed to price inflation of luxury goods without reducing overall trade volume.
- **PROOF:** Market Interventions in a Large-Scale Virtual Economy (Old School RuneScape item sink study) ([source](http://arxiv.org/abs/2210.07970v1))

### `MEDIA-058` — virtual_economy_rmt_mitigation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on legitimate in-game transaction taxes or item sinks as an effective lever to disrupt illicit gold trading.
- **WHEN:** Designing virtual economy market interventions in an MMO experiencing active third-party real-money / illicit gold trading.
- **WHY:** Empirical evidence from Old School RuneScape shows that the illicit gold trading market remained relatively unaffected by the implemented in-game transaction tax and item sink interventions.
- **PROOF:** Market Interventions in a Large-Scale Virtual Economy (Old School RuneScape illicit gold market analysis) ([source](http://arxiv.org/abs/2210.07970v1))

### `MEDIA-059` — game_progression_balancing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER bind both human and AI players to a single monolithic asset dependency graph when AI assets can vastly outnumber human assets.
- **WHEN:** Balancing strategy or progression games where skillful AI opponents accumulate overwhelmingly more assets than human players.
- **WHY:** A monolithic shared dependency graph makes the asset acquisition sequence completely foreseeable and renders game balancing impossible once AI asset counts overwhelmingly outnumber human players; balancing requires a parallel AI dependency graph coupled via adjustable support dependencies.
- **PROOF:** Developing Parallel Dependency Graph In Improving Game Balancing ([source](http://arxiv.org/abs/1301.6262v1))

### `MEDIA-086` — multiplayer_physics_latency (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT design core real-time multiplayer gameplay around exact, discrepancy-free coupled physics across networked clients.
- **WHEN:** Synchronizing fast physics-driven sandboxes or shooters where server updates arrive at ~100ms intervals over non-zero latency.
- **WHY:** Accurate physics depends instantaneously on the combined actions of all players, yet 100ms+ client-to-server-to-client transit lets players change direction twice before other clients receive their state, making discrepancy-free real-time multiplayer physics impossible.
- **PROOF:** 100ms server-broadcast physics divergence analysis for 2D physics-driven multiplayer sandboxes and shooters ([source](https://gamedev.stackexchange.com/questions/6645/lag-compensation-with-networked-2d-games))

### `MEDIA-089` — input_packet_cadence (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER transmit continuous "key is still pressed" packets on every rendered client frame while a player holds a movement key.
- **WHEN:** Streaming player locomotion input from client to authoritative server in a real-time FPS.
- **WHY:** Sending redundant held-state packets every frame needlessly saturates bandwidth; transmitting discrete press and release transition events—or fixed-interval velocity/position deltas verified by the server—maintains responsiveness without per-frame packet flooding.
- **PROOF:** Real-time FPS input protocol breakdown comparing per-frame held-key flooding against press/release edge events and velocity deltas ([source](https://gamedev.stackexchange.com/questions/74655/what-to-send-to-server-in-real-time-fps-game))

### `MEDIA-092` — clock_synchronization (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT depend on UDP-only NTP over WebSockets or interpolate server entity snapshots against uncalibrated local client clocks.
- **WHEN:** Implementing Quake 3-style past-snapshot entity interpolation in TCP/WebSocket browser games.
- **WHY:** NTP uses UDP which WebSockets do not support, and even zero-latency clock skew (e.g., server clock 60s ahead) puts snapshot timestamps 60,000ms in the client's future, breaking interpolation until an initial SNTP-style (server_time - client_time) + RTT/2 offset is applied.
- **PROOF:** 60,000ms snapshot-timestamp skew failure in WebSocket top-down shooter entity interpolation without SNTP half-RTT calibration ([source](https://gamedev.stackexchange.com/questions/93477/how-to-keep-server-client-clocks-in-sync-for-precision-networked-games-like-quak))

### `MEDIA-095` — dead_reckoning_reconciliation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER extrapolate remote entity movement from position and velocity vectors without an explicit mismatch contingency handler.
- **WHEN:** Projecting remote player positions ahead of the latest received snapshot over unreliable or sparse links.
- **WHY:** Entities frequently accelerate or change direction between network updates, causing dead-reckoning predictions to diverge from authoritative state; without a defined reconciliation plan when incoming packets contradict extrapolation, remote entities desync or snap erratically.
- **PROOF:** AAA networking production rule for hard-with-inter/extrapolation updates requiring explicit divergence contingency ([source](https://gamedev.stackexchange.com/questions/98025/why-do-some-networked-games-use-interpolation-and-some-use-pathfinding-for-remot))

### `MEDIA-096` — pvp_network_isolation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER connect PvP opponents directly peer-to-peer or include an opponent's IP address in any server stream sent to clients.
- **WHEN:** Operating competitive 1v1 or MMO PvP matches where disconnection determines match victory.
- **WHY:** Exposing an opponent's IP address allows malicious players to launch direct denial-of-service (DoS) attacks against their opponent's connection, knocking them offline to force a disconnect forfeit.
- **PROOF:** Online CCG PvP production postmortem where leaked peer IP addresses enabled targeted DoS disconnect wins ([source](https://gamedev.stackexchange.com/questions/809/how-do-should-mmos-handle-disconnection-during-pvp))

### `MEDIA-100` — cursed_problem_design_triage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER keep attempting a direct, compromise-free solution when two core player promises cannot coexist in the same design.
- **WHEN:** When confronting a recurring design conflict where two essential player experiences are mutually incompatible ('cursed problem').
- **WHY:** Cursed problems have no direct solution as posed; trying to satisfy both incompatible promises leaves you chasing an impossible fix instead of cutting the Gordian knot by tilting the design and giving up part of one promise.
- **PROOF:** Alex Jaffe (Riot Games R&D / UW computational game balancing PhD), GDC talk 'Cursed Problems in Game Design', defining cursed problems as unsolvable conflicts between core player promises requiring a Gordian-knot workaround. ([source](https://www.youtube.com/watch?v=8uE6-vIi1rQ))

### `MEDIA-103` — game_production_scope_leadership (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT keep a development team iterating for months or years on a 'perfect' fix once a conflict between core player promises is identified.
- **WHEN:** When a game designer or lead is repeatedly failing to reconcile two core experiential goals during active team production.
- **WHY:** Unlike solvable 'pearl diving' problems, chasing a nonexistent direct solution to a cursed problem keeps the designer wandering the desert for years and drags an entire team of teammates through wasted production cycles.
- **PROOF:** Alex Jaffe (Riot Games R&D), GDC talk 'Cursed Problems in Game Design', warning against designers wandering the desert for years looking for a perfect fix while dragging a whole team of teammates along. ([source](https://www.youtube.com/watch?v=8uE6-vIi1rQ))

### `MEDIA-104` — game_design_reference_analysis (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat a hit game's commercial success as proof that its underlying promise conflict was solved or safe to transplant.
- **WHEN:** When using acclaimed, commercially successful games as design references to justify combining conflicting mechanics.
- **WHY:** Even great, successful games can suffer heavily from a failed player promise or succeed only because of specific sacrifices they made; assuming the contradiction was solved causes you to import an unworkable conflict into a different game.
- **PROOF:** Alex Jaffe (Riot Games R&D), GDC talk 'Cursed Problems in Game Design', noting that even great, successful games can suffer in a large way from a failed promise. ([source](https://www.youtube.com/watch?v=8uE6-vIi1rQ))

### `MEDIA-105` — game_art_curriculum_scoping (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT scope an introductory 10-week 3D modeling or game-art course around maximizing finished portfolio output like photographic interiors plus two high-detail characters.
- **WHEN:** When setting project deliverables for novice students in a 10-week introductory 3D modeling or game-art course.
- **WHY:** Forcing production-level portfolio volume (full photographic room interiors and two high-detail characters) onto beginners inside a 10-week intro timeline causes severe scope overload that leaves students unable to sleep.
- **PROOF:** Jason Wiser (Tufts University / Yaya Play Games, 25-year educator), GDC talk 'How to Teach 5 Semesters of Game Design in 1 Class', reflecting on how his early Art Institutes 10-week intro 3D modeling courses over-scoped portfolio deliverables and left students sleepless. ([source](https://www.youtube.com/watch?v=uoc0U-WsPa0))

### `MEDIA-107` — indie_sensitive_history_launch (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT debut a tiny unproven studio's heavy, sensitive historical IP as a full-scale commercial flagship without first testing reception with a free short teaser.
- **WHEN:** When a micro-studio or solo developer is preparing a large multi-system narrative game centered on difficult history such as colonial slavery.
- **WHY:** Launching straight into a massive paid puzzle game (like Cassius) risks overwhelming or alienating players unprepared for the subject; shipping a compact free narrative teaser (like Blackhaven, modeled on Marie's Room) gently introduces the topic and validates reception.
- **PROOF:** James Coltrane (Founder & Lead Developer at Historiated Games, History PhD) in GDC postmortem 'Blackhaven: Designing Two Centuries of Difficult History in One Free Game', explaining why Blackhaven preceded Cassius. ([source](https://www.youtube.com/watch?v=PZo5XzF-3xQ))

### `MEDIA-109` — indie_environment_art_scoping (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT default to monumental, grand-scale museum architecture when building contemporary institutional interiors on a tight solo-dev material budget.
- **WHEN:** When modeling present-day public buildings, regional museums, or historic sites with limited 3D art and material production capacity.
- **WHY:** Video-game museum tropes favor monumental halls that inflate bespoke material costs and break realism for real regional sites; researching cost-effective early-1970s architecture and mundane, dated details cuts material overhead while grounding the environment.
- **PROOF:** James Coltrane in GDC 'Blackhaven Postmortem', describing how researching cost-effective 1970s dull museum architecture avoided expensive monumental game-museum materials. ([source](https://www.youtube.com/watch?v=PZo5XzF-3xQ))

### `MEDIA-112` — rpg_system_scope_containment (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT build deep crafting or complex gear-loot progression systems in a small-team RPG that already relies on innovative core mechanics.
- **WHEN:** When a small studio must deliver baseline 'cost of entry' RPG pillars (combat, leveling, quests, monsters) alongside novel hooks like Afflictions and torchlight.
- **WHY:** Baseline RPG expectations already create unexpected scope; layering complex crafting and loot trees starves the signature hook of tuning time and risks 'over-seasoning the stew' until a single broken system ruins the mix, whereas linear level 1-to-5 upgrades suffice.
- **PROOF:** Tyler Sigman (Red Hook Studios) in GDC 'Darkest Dungeon: A Design Postmortem', explaining why Red Hook cut crafting and deep loot in favor of linear level 1-to-5 weapon/armor upgrades to protect the Affliction system. ([source](https://www.youtube.com/watch?v=0IUaGQhlPwo))

### `MEDIA-113` — emergent_narrative_rpg_design (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT add extensive NPC dialogue trees, heavy exposition lore, or intricate scripted questlines to a game designed for emergent player stories.
- **WHEN:** When building a roguelike-inspired RPG where players are meant to construct personal survival stories around their party across runs.
- **WHY:** Force-feeding authored dialogue (such as talking to an Abbot before every town treatment) and dense lore bloats production scope and crowds out the player's own imagination, actively undermining emergent narrative around archetypal heroes.
- **PROOF:** Tyler Sigman (Red Hook Studios) in GDC 'Darkest Dungeon: A Design Postmortem', citing Chris Bourassa's strict cuts to dialogue trees (no chatting with the Abbot), heavy lore, and quest depth ('10 wolf pelts' equivalents). ([source](https://www.youtube.com/watch?v=0IUaGQhlPwo))

### `MEDIA-119` — game_task_effort_estimation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT estimate game-programming task duration from expected code size before you have figured out the exact algorithm and instructions.
- **WHEN:** Scoping engineering tickets or milestones for novel gameplay systems, engine features, or unsolved technical tasks.
- **WHY:** Typing the final instructions scales linearly with code size, but discovering what the correct instructions need to be is effectively unknowable in advance like the halting problem, turning naive size-based schedules into guaranteed misses.
- **PROOF:** HN veteran knucklesandwich in "An Analysis of 155 Postmortems from Game Development" thread explains that implementation time splits into linear typing cost plus unknowable instruction-discovery cost. ([source](https://news.ycombinator.com/item?id=11843992))

### `MEDIA-122` — multiplayer_competitive_balance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT balance or redesign a multiplayer game primarily around casual player feedback while ignoring your most competitive tournament players.
- **WHEN:** Prioritizing balance patches, skill-ceiling changes, and post-launch tuning for any competitive or multiplayer game.
- **WHY:** Casual players rarely feel or care deeply about granular mechanical changes, whereas high-skill competitive players forming tournaments are the lifeblood whose scene sustains the game long after its initial commercial shelf-life expires.
- **PROOF:** HN veteran sillysaurus3 in "An Analysis of 155 Postmortems from Game Development" thread warns multiplayer devs to take feedback from tournament-forming competitive players because the competitive scene carries a game past its shelf-life. ([source](https://news.ycombinator.com/item?id=11843992))

### `MEDIA-126` — multiplayer_network_engineering_scope (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT budget networked multiplayer game development as comparable to single-player games or standard business software.
- **WHEN:** Estimating engineering complexity, staffing, or timelines before adding online multiplayer to an indie or commercial game.
- **WHY:** Single-player games are already roughly 10x harder to build than normal applications, and networked applications add another ~10x multiplier in state synchronization, edge cases, and failure modes, sinking naive schedules.
- **PROOF:** HN veteran zackmorris (25 years building indie games since Mac Plus) in "Post mortem of my one game a month" thread observes games are >=10x harder than normal apps and networked apps are >=10x harder than games. ([source](https://news.ycombinator.com/item?id=8756157))

### `MEDIA-127` — platform_os_api_longevity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT couple core game architecture directly to native Mac or iOS OS APIs without an isolating abstraction layer.
- **WHEN:** Building long-lived indie games or engine foundations targeting Apple desktop or mobile operating systems.
- **WHY:** Unlike core 3D rendering concepts that remain stable for decades, OS interfaces are a moving target; native Mac and iOS game code written directly against platform APIs before ~2010 became almost completely unusable within a few OS generations.
- **PROOF:** HN veteran zackmorris in "Post mortem of my one game a month" thread notes that while 3D math stayed easy and stable, virtually all Mac/iOS code he wrote before ~2010 became unusable due to shifting OS APIs. ([source](https://news.ycombinator.com/item?id=8756157))

### `MEDIA-134` — llm_quiet_position_product_viability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT build a commercial game-coaching product assuming off-the-shelf LLMs plus engine lines can accurately explain quiet positional choices.
- **WHEN:** Validating product feasibility for AI strategy coaches where users need guidance in non-tactical, slow-burn positions.
- **WHY:** Even when supplied with deep, accurate Stockfish evaluations, general-purpose LLMs fail to accurately articulate subtle strategic trade-offs in quiet positions, and solving it likely requires $100k to millions in custom post-training.
- **PROOF:** HN veteran jeremyjh in "Show HN: A Claude Code skill to analyze your chess games" thread recounts trying to build a product around this idea and failing on quiet positions despite deep engine analysis, estimating $100k-$1M+ in post-training to even test viability. ([source](https://news.ycombinator.com/item?id=49857528))

### `MEDIA-141` — gacha_arpg_creative_burnout_cliff (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER underwrite a combat gacha ARPG business plan on launch-level update revenue peaks repeating against relentless power creep.
- **WHEN:** When operating high-burn combat gacha live services dependent on vertical stat checks, daily grind loops, and continuous paid UA.
- **WHY:** High-pressure stat checks and power creep exhaust core cohorts so successive major patches peak far below launch, while severe ad creative fatigue forces studios into tens of thousands of ad permutations that wipe out operating margins.
- **PROOF:** Naavik's May 2026 analysis reports Zenless Zone Zero's China iOS revenue plummeted ~88% from its July 2024 peak and Kuro Games' Wuthering Waves ran >4,000 active ads regularly while adding 14,237 new UA creative permutations in Dec 2025 alone. ([source](https://naavik.co/digest/beyond-gacha-why-chinas-gaming-giants-are-pivoting-to-lifestyle-sims/))

### `MEDIA-142` — virtual_land_speculation_lockout (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER deploy scarce, untaxed digital land-like assets that gate core gameplay or user-generated content in a persistent virtual economy.
- **WHEN:** When designing multiplayer or UGC virtual worlds where finite plots, spatial hubs, or resource chokepoints appreciate as DAU grows.
- **WHY:** Without a carrying cost such as a Land Value Tax, buying becomes prohibitively expensive while squatting is free; early movers corner supply, extract rent, and push second-mover newcomers out of core features, collapsing UGC and organic growth.
- **PROOF:** Naavik's virtual-world economy study documents multi-decade housing lockouts in Ultima Online, Star Wars Galaxies players building cities atop dungeon entrances to extract tolls, and Final Fantasy XIV players using bots to camp 24-hour plot timers. ([source](https://naavik.co/deep-dives/digital-land-tax/))

### `MEDIA-144` — edutainment_upfront_capex_churn (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER fund $100k+ upfront celebrity production advances for asynchronous edutainment courses against an annual consumer subscription lacking ongoing habit loops.
- **WHEN:** Operating a high-production D2C asynchronous video library where subscribers join for a single marquee instructor.
- **WHY:** Learners binge the specific celebrity class they bought for and churn before year-two renewal. Heavy upfront talent guarantees and studio CapEx require multi-year subscriber retention to amortize, forcing continuous high-CAC replacement spending until cash burn forces layoffs and an enterprise pivot.
- **PROOF:** MasterClass paid instructors $100,000+ upfront plus revenue share against ~$180 annual subscriptions, suffered single-class binge-and-churn alongside rising CAC, cut ~20% of staff in mid-2022 with further cuts in 2023, and pivoted toward MasterClass at Work. ([source](https://techcrunch.com/2022/06/22/masterclass-cuts-20-of-600-person-staff-to-get-to-self-sustainability-faster/))

### `MEDIA-146` — svod_serial_churner_economics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER underwrite tentpole live-sports or blockbuster SVOD acquisition economics using blended core-subscriber LTV and retention curves.
- **WHEN:** Bidding on exclusive live-sports windows or greenlighting marquee tentpoles to drive SVOD subscriber growth
- **WHY:** Marquee event drops disproportionately attract serial churners who subscribe solely for the broadcast and cancel within the billing cycle, producing illusory gross-add velocity with negative CAC payback once rights fees and post-event churn spikes hit.
- **PROOF:** Antenna Q3 2024 data shows 29.5M U.S. 'serial churners' (3+ SVOD cancels in 2 years; 23% of subs) drive 41% of gross adds and 42% of cancels; Peacock's exclusive NFL Wild Card game drove 2.8M sign-ups in days while sports-tier monthly churn averages 5%–7.2% and spikes past 8%–12% post-season. ([source](https://www.antenna.live/insights/antennas-2024-top-subscription-insights-serial-churn))

### `MEDIA-147` — completion_bond_strike_price (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER greenlight an independently financed film with cash/collateral covering only direct production costs rather than the completion guarantor's full Strike Price.
- **WHEN:** Closing production financing stacks with commercial banks and completion bond guarantors
- **WHY:** Any gap between raised direct budget and the guarantor's Strike Price blocks bond issuance outright, which freezes senior bank disbursements against pre-sales and tax credits because those receivables are strictly delivery-dependent.
- **PROOF:** Completion bond underwriting requires 100% funding of the guarantor's calculated Strike Price (direct costs + fringes + insurance + 2%–4% bond fee + mandatory ~10% contingency) before issuance; e.g., a $3M direct budget requires ~$3.39M in locked Strike Price funding before bank closing. ([source](https://filmdrafts.com/blog/film-completion-bond-cost-requirements-20261229-191000))

### `MEDIA-148` — presale_haircut_essential_elements (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER model senior bank borrowing capacity at 100% of foreign pre-sale Minimum Guarantee face value or allow pre-shoot changes to Essential Elements.
- **WHEN:** Packaging independent film debt against foreign distribution pre-sales and cast attachments
- **WHY:** Lender haircuts of 15%–30% immediately create an unfinanced budget gap, while any cast/director departure among Essential Elements legally entitles foreign buyers to walk away from their Minimum Guarantees mid-financing.
- **PROOF:** Production lenders apply 15%–30% haircuts to foreign pre-sale MGs even in bankable territories (US/UK/DE/FR/JP) for FX, fees, and delivery risk, often require irrevocable bank Letters of Credit, and pre-sale MGs become voidable if Essential Elements (script, director, lead cast) drop out before shoot. ([source](https://jalapictures.com/film-finance-documents-checklist.html))

### `MEDIA-151` — milestone_demo_governance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT burn production engineering capacity on bespoke 48-minute showcase demos while core engine architecture and direction remain fluid.
- **WHEN:** When marketing pressure demands a feature-length public gameplay reveal years before underlying engine and platform limits are settled.
- **WHY:** Polishing a premature public showcase consumes scarce senior engineering bandwidth on vertical-slice staging while locking external expectations around an unbuilt architecture that must later be crunched into existence.
- **PROOF:** Cyberpunk 2077 development report (GameWorldObserver summarizing Bloomberg, Jan 2021): After building the engine concurrently alongside a 48-minute E3 2018 gameplay showcase, programmers still faced incoherent direction under Adam Badowski and hardware mismatches on base PS4 and Xbox One that broke the 2020 launch. ([source](https://gameworldobserver.com/2021/01/18/cd-projekt-red))

### `MEDIA-153` — corporate_resource_allocation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume corporate shared-engine specialists will remain assigned to your title when the publisher's cash-cow franchises need rescue.
- **WHEN:** When multiple studios share a single complex proprietary engine and flagship annual revenue titles share the same specialist pool.
- **WHY:** Parent publishers prioritize guaranteed flagship cash cows during crunches, stripping scarce engine experts from new IPs and leaving non-flagship teams stranded on unfixable bespoke engine defects.
- **PROOF:** Anthem postmortem (GamingBolt citing Kotaku, Apr 2019): Experienced Frostbite engineers inside BioWare were repeatedly siphoned off to support other EA titles such as FIFA, leaving the Anthem team understaffed to resolve severe engine bugs. ([source](https://gamingbolt.com/anthem-developer-bioware-responds-to-reports-of-troubled-development-in-bafflingly-ignorant-fashion))

### `MEDIA-158` — middleware_customization_debt (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rewrite the core rendering and physics subsystems of a licensed third-party engine from scratch to chase bleeding-edge visuals.
- **WHEN:** When a small studio licenses commercial middleware like Unreal for speed, then diverges from upstream subsystems to build bespoke tech.
- **WHY:** Deeply gutting licensed engines breaks vendor upgrade paths and documentation while forcing a content-focused team to maintain custom rendering and physics codebases they lack the headcount to stabilize.
- **PROOF:** Duke Nukem Forever retrospective (VG247 quoting George Broussard, 2010): Reflecting on 3D Realms' 12-year collapse after heavily rewriting licensed engines, Broussard stated, "I think what hurt us the most was licensing engines and trying to change them too much." ([source](https://www.vg247.com/duke-nukem-forevers-delay-had-nothing-to-do-with-a-quest-for-perfection-says-broussard))

### `MEDIA-161` — live_ops_monetization_lockin (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT ship a real-money custodial trading ledger in a live game assuming you can hotfix-disable it without a multi-month settlement wind-down.
- **WHEN:** When real-world fiat balances (such as Battle.net Balance) and active player auctions are entangled directly with core itemization and progression pacing.
- **WHY:** Live fiat escrows, active auction bids, and unclaimed player assets legally and operationally block an instant kill-switch even after leadership confirms the market is harming the game; removal requires freezing submissions, draining pending claims over months, and rebuilding itemization.
- **PROOF:** Blizzard Diablo III Auction House shutdown (2013-2014): after announcing the takedown in September 2013, Blizzard locked new submissions on March 18, 2014 at 6:00 a.m. ET ahead of Reaper of Souls (March 25, 2014), with a June 24, 2014 reclamation deadline for unclaimed gold/items while preserving Battle.net Balances. ([source](https://time.com/28519/the-reaper-finally-comes-for-diablo-3s-auction-house/))

### `MEDIA-165` — live_ops_incident_response (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER freeze all peer-to-peer trading, company banks, and auction houses simultaneously while leaving recurring gold-sink upkeep timers (rent, taxes, repairs) ticking.
- **WHEN:** When legitimate players receive "Coin transferal disabled" errors on company bank withdrawals and trade income while housing rent and repair sinks keep draining wallets.
- **WHY:** Halting all player-to-player liquidity cuts off legitimate trade income and locks capital inside shared company treasuries; if fixed sinks like rent and repairs keep charging, honest players go insolvent while exploiters hold off-ledger wealth.
- **PROOF:** Amazon Game Studios New World (Nov 2, 2021): disabling P2P trading, currency mailing, guild treasuries, and Trading Posts locked players out of company bank gold and trade income while repair costs and property rent remained active, sparking intense player backlash. ([source](https://www.dexerto.com/new-world/new-world-disables-trading-post-gold-duplication-exploit-1689147/))

### `MEDIA-087` — delta_compression_quantization (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT serialize position deltas as 32-bit floats, broadcast stationary entities, or truncate kilometer-scale absolute coordinates directly to 8-bit bytes.
- **WHEN:** Compressing entity transforms across multi-kilometer multiplayer worlds where per-tick movement is bounded to a few meters.
- **WHY:** Sending a Vector3 delta as three 32-bit floats consumes the same 96 bits as full state, while quantizing kilometer-wide absolute floats to 8 bits creates visible precision jitter; savings require omitting stationary entities and packing bounded per-tick deltas (e.g., <=200cm/tick) into 8-bit fixed-point.
- **PROOF:** 96-bit float Vector3 delta non-compression trap vs 8-bit fixed-point per-tick velocity-bounded delta encoding (2^8=256 for 200cm max) ([source](https://gamedev.stackexchange.com/questions/141099/how-does-delta-compression-reduce-the-amount-of-data-sent-over-the-network))

### `MEDIA-118` — playtesting_feedback_interpretation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat "this isn't fun" playtest feedback as a prescription for the fix, or rely on an unrepresentative playtester sample.
- **WHEN:** Evaluating prototype gameplay mechanics during playtesting sessions to decide what design changes to implement.
- **WHY:** Unrepresentative testers skew signal toward personal tastes rather than your target audience, and noticing a dead spot only flags a symptom without revealing the root design fix, causing teams to thrash on the wrong mechanics.
- **PROOF:** HN veteran ekianjo in "An Analysis of 155 Postmortems from Game Development" thread warns that playtesting requires representative sampling and never directly tells you the right solution to fix unfun mechanics. ([source](https://news.ycombinator.com/item?id=11843992))

### `MEDIA-129` — low_res_pixel_art_ideation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT freehand-sketch 8x8 or 16x16 pixel-art sprites or UI icons on ungridded paper before moving into pixel editors.
- **WHEN:** Designing tiny retro sprites, tilemaps, or icon assets for constrained displays like Game Boy or low-resolution pixel games.
- **WHY:** Freehand sketching hides exact pixel quantization boundaries, leading you to invent curves and silhouettes that collapse into illegible blobs when constrained down to an 8x8 or 16x16 grid.
- **PROOF:** HN veteran derefr in "Making a Game Boy Game in 2017" thread advises against freehand-sketching 8x8 or 16x16 sprites and recommends using graph paper sketchbooks to enforce grid constraints during ideation. ([source](https://news.ycombinator.com/item?id=20001151))

### `MEDIA-143` — hypercasual_ua_minigame_mismatch (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER run hypercasual-style UA creatives for a midcore or 4X F2P game unless that exact minigame opens the first-time user experience.
- **WHEN:** When fighting high post-ATT midcore CPIs by advertising simplified puzzle, shooting, or runner hooks to broaden top-of-funnel installs.
- **WHY:** Disconnected bait-and-switch ads buy cheap installs that immediately churn on mismatch, tanking D1 retention and ROAS; sustainable genre-mashing requires putting the advertised loop at minute zero and piping its rewards into the core meta.
- **PROOF:** Naavik's Strategy & Card report contrasts unsustainable fake ads with FunPlus's Stormshot placing its advertised shooting minigame at session start (feeding 4X resources) and Tap4Fun's Age of Apes pivoting three minigame designs before scaling. ([source](https://naavik.co/deep-dives/mobile-f2p-strategy-card-genre-report-2023/))

## Tier B — Behavioral, Cognitive & Social Mechanics (15)

### `MEDIA-053` — narrative_quest_design (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume RPG players will choose "No" to a reckless or harmful companion quest prompt if you have not explicitly broken prior RPG quest conditioning.
- **WHEN:** Designing RPG dialogue choices or companion prompts where declining ("No") is intended to be the prudent decision.
- **WHY:** Players transfer a deeply ingrained cross-game heuristic—that quest dialogue warnings are non-binding flavor text and refusing forfeits rewards—causing them to reflexively accept bad proposals unless explicitly taught that not all quests should be taken.
- **PROOF:** In RPG playtesting where an overconfident companion asks permission to do something harmful, testers overwhelmingly choose "Yes" because standard RPGs train players that "Yes = content/XP" and "No = missed content." ([source](https://gamedev.stackexchange.com/a/149032))

### `MEDIA-047` — economy_item_design (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER include rare, irreplaceable one-shot powerups in an RPG or action game expecting players to save them for and use them at a satisfying climax.
- **WHEN:** Granting scarce, non-replenishable single-use items that are not strictly required for immediate progression.
- **WHY:** Because rare one-shots cannot be used habitually, human habit formation locks players into saving rather than using them—deferring consumption at every tough encounter in case an even harder fight appears later, resulting in zero tactical usage.
- **PROOF:** The "Too awesome to use" syndrome causes players to hoard scarce single-use items past the point where they are outclassed or straight through the final credits. ([source](https://gamedev.stackexchange.com/a/55567))

### `MEDIA-048` — economy_item_design (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT attach arbitrary level caps or expiration timers to rare one-shot items to cure player hoarding.
- **WHEN:** Attempting to force consumption of scarce single-use items by adding artificial decay or level-ceiling rules.
- **WHY:** Artificial expiration does not build a usage habit or improve resource management; players simply hold the item until the deadline and throw it away or burn it meaninglessly when the cap hits.
- **PROOF:** Game-design analysis of "Too awesome to use" items shows level and time limits fail to encourage genuine tactical consumption, instead causing arbitrary waste at the expiration boundary. ([source](https://gamedev.stackexchange.com/a/55567))

### `MEDIA-049` — economy_item_design (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on scripted character dialogue nudges ("remember that item I gave you? Use it now!") to prompt players to spend rare one-shot items.
- **WHEN:** Using character or UI dialogue hints during specific encounters to tell players when to burn scarce consumables.
- **WHY:** Overt nudges break player autonomy and immersion by spotlighting designer intent, and introduce continuity bugs whenever dialog triggers fail to verify whether the item is still in inventory.
- **PROOF:** Design critiques of "Too awesome to use" workarounds show explicit usage reminders feel inelegant and fail when narrative state tracking overlooks that the player already consumed the item. ([source](https://gamedev.stackexchange.com/a/55567))

### `MEDIA-051` — game_ai_behavior (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT simulate AI imperfection by injecting sudden, arbitrary blunders into otherwise flawless play.
- **WHEN:** Tuning mistake rates and failure modes for physics-driven or tactical AI opponents operating near the player.
- **WHY:** Performing perfect action after perfect action followed by an absurd blunder feels worse and less believable than a purely optimal bot; mistakes must be generated by domain-authentic control inputs (e.g., modeling the exact steering inputs that induce realistic corner understeer) at a playtested rate.
- **PROOF:** Racing game AI proximity-triggered corner understeer and blown-tyre physics input modeling rather than random errors. ([source](https://gamedev.stackexchange.com/a/16574))

### `MEDIA-054` — narrative_quest_design (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT delay the first real gameplay penalty for ignoring urgent warnings or accepting bad quests until late in the game.
- **WHEN:** Games introducing consequential quest refusals, time-sensitive objectives, or harmful optional prompts that contradict standard RPG habits.
- **WHY:** If early prompts carry no teeth, players conclude urgent framing is purely cosmetic; springing a real penalty only hours later feels unfair and untelegraphed, whereas an immediate low-cost early failure lets players re-calibrate via a minimal rollback.
- **PROOF:** Deus Ex: Human Revolution breaks "flavor-text warning" conditioning within the first two minutes by killing hostages if the player lingers to explore, allowing a trivial two-minute rollback while resetting player expectations for all later choices. ([source](https://gamedev.stackexchange.com/a/149032))

### `MEDIA-055` — ux_affordances (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT ship interactive game objects or progression menus relying solely on technical capability without explicit perceptual affordance cues.
- **WHEN:** Designing mandatory progression UI (e.g., skill-point level-up menus), progression triggers, powerups, or pushable world objects.
- **WHY:** Players act on perceived affordances rather than hidden technical capability; omitting visual contrast, cursor/hover cues, physical handles, or auto-opening prompts when skill points accrue (analogous to CSS-styling a link identical to body text without pointer feedback) causes players to overlook and never trigger the mechanic.
- **PROOF:** StackExchange GameDev affordance analysis (citing Indie Game: Life After, CSS hyperlink color/cursor suppression, desk drawer handles, and mandatory level-up UI cues). ([source](https://gamedev.stackexchange.com/a/128484))

### `MEDIA-097` — pvp_disconnect_policy (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER pardon PvP disconnects as penalty-free draws, and DO NOT forfeit them at zero seconds without a 45–60s reconnect window and player reporting.
- **WHEN:** Adjudicating mid-match player disconnections in competitive online PvP or CCG matches.
- **WHY:** Penalty-free disconnects let losing players pull their cable to avoid defeat, zero-second forfeits punish transient hiccups, and lacking an in-game reporting loop leaves opponents defenseless against verbal abuse aimed at forcing quits or repeated disconnect-reconnect stalling.
- **PROOF:** Online CCG PvP production policy establishing 45-60s reconnect timeout plus CS reporting to curb plug-pulling, stalling, and abuse quits ([source](https://gamedev.stackexchange.com/questions/809/how-do-should-mmos-handle-disconnection-during-pvp))

### `MEDIA-098` — lag_masking_mechanics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on immediate client-side sound or animation cues alone to skip lag compensation in continuous steering or twitch aiming games.
- **WHEN:** Trying to avoid implementing lag compensation in real-time multiplayer via local acknowledgment feedback.
- **WHY:** Playing an immediate click, voice line, or windup animation only hides server round-trip latency when player inputs are infrequent relative to wait time; in high-frequency continuous steering or aiming, server confirmation delay remains acutely perceptible unless mechanics are abstracted to pathing, target selection, or discrete turns.
- **PROOF:** Perceptual latency-masking failure boundary between low-frequency command abstraction (pathing/target selection) and continuous steering/aiming ([source](https://gamedev.stackexchange.com/questions/48881/tricks-in-game-mechanics-to-avoid-dealing-with-network-lag-compensation))

### `MEDIA-099` — player_promise_expectation_management (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume players only expect what you explicitly intended or marketed once you expose mechanics or systems to them.
- **WHEN:** When introducing even a small set of simple mechanics or systems to players in a prototype or game.
- **WHY:** Players immediately infer specific experiential obligations from a few mechanics alone and believe the game owes them that experience; ignoring these unintended implicit promises creates hidden conflicts with your intended design.
- **PROOF:** Alex Jaffe (Riot Games R&D), GDC talk 'Cursed Problems in Game Design' (citing Zack McClendon's 'Welcome to the Yard Sale'), noting that even simple mechanics immediately cause players to believe the game owes them something specific whether intended or not. ([source](https://www.youtube.com/watch?v=8uE6-vIi1rQ))

### `MEDIA-110` — player_onboarding_punishing_games (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on startup warning screens or upfront text tutorials to prepare players for punishing mechanics or permanent character loss.
- **WHEN:** When onboarding players into a high-attrition tactical RPG where RNG, stress, and permanent hero loss are core to the experience.
- **WHY:** Players reflexively skip startup notices ('no one reads tutorials'), so text warnings never prevent player shock or rage when a hero dies—the screen functions strictly as a developer receipt to point back to later, not as effective onboarding.
- **PROOF:** Tyler Sigman (Co-founder & Design Director, Red Hook Studios) in GDC 'Darkest Dungeon: A Design Postmortem', showing the game's startup warning screen alongside streamer Ezekiel_III's shocked death reaction. ([source](https://www.youtube.com/watch?v=0IUaGQhlPwo))

### `MEDIA-115` — game_design_team_cognitive_split (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT force a systems designer actively balancing spreadsheets to simultaneously drive open-ended creative ideation in the same workflow.
- **WHEN:** When dividing creative and detail-design responsibilities between co-leads on a systems-heavy game.
- **WHY:** Spreadsheet modeling and parameter wrangling consume total analytical bandwidth ('cannot spreadsheet and think about anything else at the same time'), whereas visual drawing permits parallel conceptual thinking—requiring a deliberate back-and-forth handoff between ideation and detail design.
- **PROOF:** Tyler Sigman (Red Hook Studios) in GDC 'Darkest Dungeon: A Design Postmortem', contrasting Chris Bourassa drawing while ideating with Sigman's inability to ideate while spreadsheeting. ([source](https://www.youtube.com/watch?v=0IUaGQhlPwo))

### `MEDIA-117` — stress_vs_mental_illness_framing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT conflate situational human stress-response mechanics with clinical mental health or mental illness diagnoses.
- **WHEN:** When designing, naming, and communicating RPG affliction, resolve-check, or combat-trauma systems to players.
- **WHY:** Equating acute situational breakdown under impossible pressure (starvation, darkness, dying allies) with clinical mental illness misframes the core mechanic—turning a wargame-style morale system about human limits under stress into an inaccurate medical representation.
- **PROOF:** Tyler Sigman (Red Hook Studios) in GDC 'Darkest Dungeon: A Design Postmortem', explicitly stating Darkest Dungeon is about the human response to stress, not mental illness, and that those are very different things. ([source](https://www.youtube.com/watch?v=0IUaGQhlPwo))

### `MEDIA-120` — agile_production_scheduling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT give concrete time estimates for unbuilt features under Agile workflows; track a prioritized TODO list and monitor expectations instead.
- **WHEN:** Managing sprint commitments, producer check-ins, or milestone planning in a game studio or software team.
- **WHY:** Any estimate given last week hardens into a binding duty: missing it damages credibility and pressures devs into rushed hacks that compound future rework, while finishing early simply increases next sprint's load, and sandbagging eventually gets exposed.
- **PROOF:** HN veteran FatalBaboon in "An Analysis of 155 Postmortems from Game Development" thread warns that Agile estimates become rigid duties ("Agile is Fordism") and recommends TODO lists without timing estimates. ([source](https://news.ycombinator.com/item?id=11843992))

### `MEDIA-124` — indie_game_completion_accountability (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT attempt to finish an indie or hobby game in total isolation without engaging a peer shipping community like Pyweek or 1GAM.
- **WHEN:** Starting a solo or small-team indie game project where self-motivation and tool selection determine whether you ever ship.
- **WHY:** Working privately removes external accountability and peer tool discovery, causing completion rates to crater—practitioner experience puts finishing odds around 1% solo versus 90% inside an active jam or monthly shipping community.
- **PROOF:** HN veteran jseutter in "Post mortem of my one game a month" thread reports Pyweek community participation raised finishing probability from ~1% to ~90% and surfaced critical tooling like Pyglet via IRC. ([source](https://news.ycombinator.com/item?id=8756157))
