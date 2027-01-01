# Chess, Esports & Competitive Play (`41` walls · `14` code-provable [34.1%] · `27` informal-only · `13` Diamond S3)

> Zugzwang, poisoned pawns, back-rank blunders, hope chess & power creep  
> Pillar: [Strategy, Game Theory & Institutions](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (15)

### `CHESS-053` — fide_game_length_bounds (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER use the naive arithmetic segment bound of 17,699 or 17,700 plies as the maximum legal chess game length under the 2023 FIDE Laws.
- **WHEN:** Formalizing worst-case game-tree depth, FIDE 75-move/fivefold-repetition draw termination rules, or fuzz-testing chess state engines.
- **WHY:** Partitioning at pawn moves and captures yields at most 118 segments of <=150 plies, but every color change between successive segment endpoints sacrifices one ply; ignoring the mandatory minimum of three color parity transitions overestimates the legal maximum by 2 plies.
- **PROOF:** The maximum length of a chess game under the 2023 FIDE Laws (arXiv:2608.14762v1): proving that a 118-segment game incurs at least three endpoint color changes tightens the prior 17,699 arithmetic bound to the exact optimum of 150 * 118 - 3 = 17,697 plies, where all 16 pawns make six single-rank moves and promote. ([source](http://arxiv.org/abs/2608.14762v1))

### `CHESS-054` — endgame_combinatorial_game_theory (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT evaluate chess endgames using purely integer, additive, or loop-free Combinatorial Game Theory valuations.
- **WHEN:** Decomposing independent endgame sub-positions, analyzing tempo battles, or proving exact theoretical values in pawn and piece endgames.
- **WHY:** Mutual Zugzwang and local tactical threats create initiative-dependent swings (switches and tinies) and repeating move cycles (loopy games) rather than well-ordered integer advantages, causing additive scalar material heuristics to misjudge the side with the winning move.
- **PROOF:** On numbers and endgames: Combinatorial game theory in chess endgames (arXiv:math/9905198v1): constructs mutual Zugzwang positions and standard pawn endgames (referencing Euwe and Hooper) exhibiting fractional values, switches, tinies, and loopy games. ([source](http://arxiv.org/abs/math/9905198v1))

### `CHESS-056` — infinite_chess_computability (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT equate winning under deterministic computable strategies with an actual game-theoretic win in infinite chess positions.
- **WHEN:** Analyzing theoretical winning/drawing outcomes or embedding computational trees into unbounded infinite chessboards.
- **WHY:** Unbounded board geometry allows Black to exploit non-computable escape paths that defeat every deterministic computable White strategy while still leaving no computable counter-strategy, creating a formal separation between computable playability and true game-theoretic value.
- **PROOF:** Transfinite game values in infinite chess (arXiv:1302.4377v2): embedding trees into infinite chess produces a computable position that is a forced win for White if players are restricted to deterministic computable strategies, yet is a draw without that restriction. ([source](http://arxiv.org/abs/1302.4377v2))

### `CHESS-057` — infinite_chess_ordinal_bounds (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER impose finite-horizon mate-in-N or omega^3 ordinal bounds on general infinite chess game trees.
- **WHEN:** Bounding search depth, ranking forced wins, or proving termination complexity in 2D or 3D infinite chess variants.
- **WHY:** Because an unbounded board lets defenders delay defeat across nested transfinite countdowns (reaching omega^4 in 2D and every countable ordinal in 3D), any fixed finite depth limit or low transfinite cap fails to certify forced wins or losses.
- **PROOF:** A position in infinite chess with game value ω^4 (arXiv:1510.08155v1) & Transfinite game values in infinite chess (arXiv:1302.4377v2): constructs a 2D infinite chess position with ordinal value omega^4 (beating prior omega^3 bounds) and proves 3D infinite chess realizes every countable ordinal up to true omega_1. ([source](http://arxiv.org/abs/1510.08155v1))

### `CHESS-067` — nonstandard_board_kbn_parity (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER attempt to force checkmate with King, Bishop, and Knight on an odd-sized square board when the Bishop's color cannot attack the corners
- **WHEN:** Playing K+B+N vs K on an odd-dimension board variant (e.g., 7×7) even with the 50-move rule disabled
- **WHY:** King, Bishop, and Knight can only force checkmate in a corner square controlled by the Bishop; on odd-sized square boards all four corners share the same color, so a wrong-color Bishop has zero mating corners and mate cannot be forced.
- **PROOF:** Tablebase confirmation for KBN vs K on M×N boards showing mate is impossible on 7×7 with a wrong-color Bishop, while 10×10 requires up to 47 moves and 16×16 up to 93 moves ([source](https://chess.stackexchange.com/questions/1432/kbn-vs-k-checkmate-on-nonstandard-boards))

### `CHESS-127` — strategic_satisficing (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume increased subgame complexity merely adds symmetric noise around optimal selections when humans evaluate winning vs losing lines
- **WHEN:** When comparing winning lines that differ sharply in lookahead depth-to-mate or defending against an opponent choosing from complex branches
- **WHY:** Experienced players sequentially satisfice rather than maximize; higher complexity disproportionately suppresses objectively winning moves while raising the selection probability of losing moves, and making one winning move complex shifts choices to other winning moves.
- **PROOF:** Salant and Spenkuch (2023, NBER WP 30002) across 226,955,095 Lichess endgame decisions (4.6B alternatives, 237,232 players) and a ~4,000-player experiment showed +1 SD in depth raises evaluation errors +9.0 p.p., lowers W-move choice (-0.775 p.p./100 depth), and raises L-move choice (+0.014 to +0.034), rejecting maximization (p<0.05) for >80% of 61,337 high-volume players. ([source](https://www.nber.org/system/files/working_papers/w30002/w30002.pdf))

### `CHESS-129` — meta_balance_telemetry (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT trigger esports balance changes from raw win-rate thresholds in elite/pro tiers or from raw pick-rate thresholds in casual/average tiers
- **WHEN:** When calibrating live-service balance frameworks across distinct skill brackets (casual ladder, top 0.1% solo queue, and franchised pro leagues)
- **WHY:** In lower tiers popularity reflects comfort rather than strength, whereas in elite and pro play small sample sizes and coordinated draft counter-picking compress win rates toward 50%—leaving draft Presence (Pick+Ban) as the primary distortion-free power signal.
- **PROOF:** Riot Games' Champion Balance Framework (2019) explicitly excludes pick rate as a power metric below the top 0.1% (citing Yasuo and Lee Sin popularity stability) while replacing win-rate triggers with 45% Ban Rate in Elite play and 90% single-patch or 80% consecutive-patch Presence in Pro play (vs 54.5%-52.5% WR / 49% floor in Average play). ([source](https://www.leagueoflegends.com/en-au/news/dev/dev-champion-balance-framework/))

### `CHESS-131` — pro_play_jail_asymmetry (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER pair an 'overpowered in ANY bracket triggers nerfs' rule with an 'underpowered in ALL brackets triggers buffs' rule without removing pro-skewed mechanics
- **WHEN:** When a character reaches 80-90% draft Presence in coordinated professional play while remaining balanced or weak (~47-49% WR) in solo queue
- **WHY:** The asymmetric ANY-nerf / ALL-buff ratchet creates a one-way 'pro-play jail' where pro-coordinated utility keeps triggering nerfs that gut solo-queue viability without ever qualifying for compensating buffs until the kit is mechanically reworked.
- **PROOF:** Riot Games' Champion Balance Framework (2019) defines a champion as overpowered if it crosses the top threshold for ANY of four audiences (Average, Skilled, Elite, Pro 80-90% Presence) while requiring ALL audiences below bottom thresholds (49% WR / 5% Presence) to count as underpowered, leaving pro-skewed kits exposed to repeated nerfs at sub-50% solo-queue win rates. ([source](https://www.leagueoflegends.com/en-au/news/dev/dev-champion-balance-framework/))

### `CHESS-124` — deliberation_inversion (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT continue grinding brute-force calculation past an intuitive impasse on a single turn assuming extra deliberation improves move quality
- **WHEN:** When rapid pattern recognition fails to yield a clear plan and per-move deliberation time climbs past your baseline cadence
- **WHY:** Holding objective complexity, alternative distinctiveness, and clock pressure fixed, prolonged deliberation reflects subjective inability to grasp the position's structure; extended rational search past that cognitive boundary yields worse accuracy while starving future turns of clock.
- **PROOF:** Sunde, Zegners, and Strittmatter (PNAS, 2026) matched professional tournament move timestamps against engine benchmarks across configurations against the same opponents and found longer deliberation correlates with worse move quality holding objective difficulty constant; Anderson et al. (2017, Fig. 13) similarly showed FICS moves with >=20s left blunder ~4% when played near-instantly vs >8% when spending >3s. ([source](https://www.lmu.de/en/newsroom/news-overview/news/complex-decisions-the-faster-the-better-0a3aafcb.html))

### `CHESS-125` — attentional_priming (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT evaluate a transposed or recurring position solely through the attentional framing induced by your opponent's immediately preceding move
- **WHEN:** When reaching a theoretically memoryless tactical or endgame state via an unexpected move order or right after a distracting opponent threat
- **WHY:** Although the game state is formally Markovian, the preceding move dictates which board features appear psychologically salient (Einstellung effect), producing large systematic swings in blunder probability on the exact same board configuration.
- **PROOF:** Anderson, Kleinberg, and Mullainathan (2017, ACM TKDD 11(4):45, Section 5 & Fig. 14) compared identical recurring <=6-piece positions (>=50 occurrences per preceding move) and found the opponent's immediately preceding move l vs m shifted empirical blunder rates |s_l(P)-s_m(P)| by >=0.05 in >10% of positions and >=0.20 in >1% of positions. ([source](https://sendhil.org/wp-content/uploads/2019/08/Publication-13.pdf))

### `CHESS-126` — clock_allocation (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allocate deep mid-game clock time purely because candidate lines show high evaluation variance when the shallow top move already holds
- **WHEN:** When at intermediate clock reserves in the middlegame and deep variations look noisy despite your intuitive front-runner remaining unchanged
- **WHY:** The win-probability cost of spending clock accelerates nonlinearly as remaining time T drops, yet humans trigger long thinks off perceived variance E[Delta U_C] even when true Delta U_C=0 and spend slowest at intermediate T rather than scaling down monotonically.
- **PROOF:** Russek et al. (2025, Cognitive Science 49(10):e70119, analyzing 5.17M of >12M online chess games across plies 15-75) showed move times rise concavely with expected computation variance E[Delta U_C] even when true computation gain Delta U_C=0 (Fig. 6), while empirical win-probability cost V_tc(T,U) is convex in time spent and humans burn slowest moves non-monotonically at intermediate T (Section 7.2). ([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC12553403/))

### `CHESS-128` — opponent_error_surface (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT discard an objectively winning line merely because it grants a losing opponent a wider branching factor at fixed depth-to-mate
- **WHEN:** When converting a won position and comparing two winning moves of comparable depth-to-mate that differ in opponent legal reply count
- **WHY:** Depth-to-mate assumes minimax-optimal stalling by the defender, whereas noisy real opponents with more legal replies are statistically more likely to stumble into a suboptimal defense that shortens the conversion.
- **PROOF:** Salant and Spenkuch (2023, NBER WP 30002, Table 3 cols. 3-6) across 213,902,320 W-move observations showed raw opponent width correlates positively with game length (+0.731 moves), but controlling for depth-to-mate reverses the sign to -0.093 subsequent moves per unit width (SE 0.001) on W-moves while vanishing (+0.002) on L-moves. ([source](https://www.nber.org/system/files/working_papers/w30002/w30002.pdf))

### `CHESS-130` — skill_ceiling_distortion (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT balance high-skill-ceiling characters to a 50% aggregate win rate or wire steep mastery curves directly into automatic nerf triggers
- **WHEN:** When a mechanically demanding character posts a 46-48% aggregate ladder win rate driven by novices while mains dominate high MMR
- **WHY:** Aggregate win rate conflates first-time learners with specialists; buffing the aggregate toward 50% pushes mastered output into game-breaking territory in elite/pro brackets, whereas directly nerfing steep mastery curves punishes players for investing hundreds of games.
- **PROOF:** Riot Games' Champion Balance Framework (2019) intentionally excludes mastery-curve win rates (citing Aurelion Sol and Katarina) from direct buff/nerf triggers so player skill investment is not punished, relying instead on Elite 45% Ban Rate and Pro 80-90% Presence ceilings to catch oppressive mastered output. ([source](https://www.leagueoflegends.com/en-au/news/dev/dev-champion-balance-framework/))

### `CHESS-132` — systemic_meta_collapse (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT nerf individual characters to fix collapsed competitive meta diversity when shared items, runes, or objective timers dictate the optimal class
- **WHEN:** When pro draft Presence concentrates around an entire class or role archetype exploiting the same neutral objective timer or item power spike
- **WHY:** Nerfing top characters while systemic multipliers remain overtuned simply rotates dominance to the next-best vessel in the same class; meta diversity only recovers when the systemic bottleneck itself is nerfed or retimed.
- **PROOF:** Riot Games' Champion Balance Framework (2019) documents how overtuned systemic content dictates champion selection regardless of kit tuning, requiring direct nerfing of Ardent Censer (to break mandatory enchanter drafts) and shifting Rift Scuttler spawn timers (to reopen jungle champion diversity). ([source](https://www.leagueoflegends.com/en-au/news/dev/dev-champion-balance-framework/))

### `CHESS-123` — complexity_management (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT steer into high-blunder-potential tactical positions when holding a skill or clock advantage
- **WHEN:** When holding a higher skill rating or larger clock reserve and choosing between a quiet simplification and a forcing line with many losing replies
- **WHY:** Per-move error probability is governed far more strongly by positional blunder potential beta(P)=b(P)/n(P) than by skill or remaining clock; entering high-beta chaos shifts both players onto a steep, high-error regime that neutralizes your rating and time edge.
- **PROOF:** Anderson, Kleinberg, and Mullainathan (2017, ACM TKDD 11(4):45) analyzed millions of FICS 3-minute and 880,000 GM <=6-piece tablebase instances and showed each +0.20 increment in blunder potential beta(P) raises blunder rates more than 600 Elo points; 1200-Elo players with 5-8s left at beta=0.4 blundered less often than 1800-Elo players with 42-58s left at beta=0.8. ([source](https://sendhil.org/wp-content/uploads/2019/08/Publication-13.pdf))

## Tier A — Empirical Failure Modes & Postmortems (16)

### `CHESS-050` — retrograde_legality_deduction (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER treat temporary piece obstructions as permanent spatial blocks when pruning candidate move histories in retrograde chess analysis.
- **WHEN:** Verifying whether a target board configuration is legally reachable via backward-chaining or retrograde un-moves.
- **WHY:** In retrograde state space, squares or diagonals blocked in the terminal position may have been vacated earlier by captures, retreats, or un-promotions; assuming static present obstructions held permanently prunes valid legal pathways and yields false impossibility proofs.
- **PROOF:** RetroChessBench: A Benchmark for Reconstructing and Proving Chess Histories (arXiv:2610.39341v1): failure-mode analysis shows frontier solvers repeatedly reject legal chess histories by misclassifying temporary piece obstructions as permanent. ([source](http://arxiv.org/abs/2610.39341v1))

### `CHESS-043` — chess_engine_lognormal_time_allocation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT budget remaining clock time in a chess engine by assuming total game length is fixed near the 79-half-move average and subtracting elapsed half-moves k.
- **WHEN:** Designing clock time-management formulas for non-blitz chess games as elapsed half-moves k grow into late middlegames and endgames.
- **WHY:** Empirical analysis of 731,000 non-blitz games above 2000 Elo shows game length follows a heavy-tailed log-normal distribution (mean 79, median 70, mode 51 half-moves), so expected remaining half-moves follows 59.3 + (72830 - 2330*k)/(2644 + k*(10 + k)) and stays substantial even past half-move 79.
- **PROOF:** 731,000 FICS non-blitz games (>2000 rating, 13 years) log-normal distribution: mean 79, median 70, mode 51 half-moves; remaining-length fit 59.3 + (72830 - 2330 k)/(2644 + k (10 + k)) ([source](https://chess.stackexchange.com/questions/2506/what-is-the-average-length-of-a-game-of-chess))

### `CHESS-044` — behavioral_cloning_time_pressure (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** NEVER train human behavioral cloning chess models solely on board states without player clock state, time control, and recent tempo tokens.
- **WHEN:** Modeling human chess move selection, pondering duration, or resignation behavior in online timed games.
- **WHY:** Clock pressure drives severe human decision degradation and resignation timing; omitting temporal conditioning tokens forces the model to average calm-clock play into scramble regimes, systematically overestimating human playing strength and mispredicting thinking time.
- **PROOF:** Temporal Conditioning for Human Behavioral Cloning in Chess (arXiv:2611.33106v1): time-agnostic behavioral cloning models exhibit systematic over-strength in critical time regimes and fail to match human move-quality degradation, thinking times, and resignations under clock pressure. ([source](http://arxiv.org/abs/2611.33106v1))

### `CHESS-045` — human_skill_calibration (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** DO NOT deploy fixed-budget standard MCTS or search-free behavioral cloning to calibrate human-aligned opponents across the 1000-2600 Elo spectrum.
- **WHEN:** Building AI sparring partners trained on human game logs to match target ratings from 1000 Elo up to 2500+ grandmaster strength.
- **WHY:** Search-free cloning cannot adapt lookahead in critical tactical positions, while uniform MCTS applies superhuman or mismatched search depth regardless of human pondering difficulty, creating large Elo calibration gaps across rating tiers.
- **PROOF:** Human-aligned Chess with a Bit of Search (arXiv:2410.03893v1): Allie's time-adaptive MCTS (scaling search by predicted human pondering time) cuts online skill gap to 49 Elo across 1000-2600 Elo opponents, substantially outperforming search-free and standard MCTS baselines. ([source](http://arxiv.org/abs/2410.03893v1))

### `CHESS-046` — anti_cheat_detection (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER rely solely on whole-game engine correlation or high move-matching volume to rule out chess cheating in competitive tournaments.
- **WHEN:** Designing anti-cheating thresholds or auditing player performance in rated competitive chess events.
- **WHY:** Selective single-move engine interventions timed at high-leverage critical states via Bellman or threshold policies convert an even 0.51 baseline into 0.71-0.82 win expectancy while leaving the vast majority of moves human or unassisted, evading aggregate move-matching detectors.
- **PROOF:** How Much Can a Few Engine Moves Help? Quantifying Limited Cheating in Chess (arXiv:2601.05386v2): in Stockfish-vs-Stockfish trials, judiciously selecting just 1 or 2 cheats via threshold or Bellman policies raises expected score from 0.51 to 0.71 and 0.82. ([source](http://arxiv.org/abs/2601.05386v2))

### `CHESS-047` — dynamic_tilt_modeling (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** DO NOT model human-like chess tilt or skill variance using only static personality presets without a move-by-move dynamic psyche state.
- **WHEN:** Simulating human behavioral variability, tilt, and overconfidence streaks in adaptive chess engines or player agents.
- **WHY:** Static presets freeze move-distribution shaping regardless of unfolding positional adversity; without recomputing a bounded psyche scalar after every move, the engine misses the sharp ~20.7-point competitive collapse observed under acute stress.
- **PROOF:** Ailed: A Psyche-Driven Chess Engine with Dynamic Emotional Modulation (arXiv:2603.05352v1): across 12,414 games vs Maia2-1100, dynamic psyche modulation yields a 20-25 percentage-point top-move agreement spread and drops competitive score from 50.8% under overconfidence to 30.1% under stress. ([source](http://arxiv.org/abs/2603.05352v1))

### `CHESS-049` — retrograde_reasoning_llm_failure (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** DO NOT trust frontier LLMs—even when equipped with code execution—to solve exact retrograde chess proof and history-reconstruction tasks without formal verification.
- **WHEN:** Applying frontier language models to strict rule-bound state reconstruction, exhaustive answer-set proofs, or exact-length move histories with scarce worked derivations.
- **WHY:** Because online retrograde archives usually omit step-by-step derivations, LLMs fail to generalize formal legality invariants, missing edge-case constructions and failing 75%-92% of trials even when permitted to write and run verification scripts.
- **PROOF:** RetroChessBench: A Benchmark for Reconstructing and Proving Chess Histories (arXiv:2610.39341v1): GPT 6 Astra High fails to produce the required final answer in 22/24 attempts without tools (14.75% mean RL reward) and 18/24 with code execution (27.19% mean RL reward). ([source](http://arxiv.org/abs/2610.39341v1))

### `CHESS-051` — compact_searchless_architecture (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** DO NOT assume searchless neural chess networks require tens of millions of weights or standard feed-forward passes to exceed 1300-1900 Elo.
- **WHEN:** Training ultra-compact (<1M parameter) searchless chess policy networks under severe memory or edge-deployment constraints.
- **WHY:** Naive small dense networks suffer catastrophic strength collapse below a million parameters; without iterative weight reuse via block looping, rule-feature engineering, regrowth pruning, and distillation, tiny models waste capacity re-learning basic chess rules and shallow tactics.
- **PROOF:** Tiny Chess Networks Without Explicit Search (arXiv:2612.45989v1): combining policy distillation, transformer-block looping, pruning with regrowth, and rule-input features enables an 8,499-weight model (~20.9 KB fp16) to match Stockfish 1320 and 16,498 weights to match Maia 1900. ([source](http://arxiv.org/abs/2612.45989v1))

### `CHESS-052` — self_play_compute_engineering (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** NEVER extrapolate self-play chess Elo gains from isolated component micro-benchmarks instead of measuring end-to-end learning-loop throughput and strength.
- **WHEN:** Optimizing search allocation, replay/restart selection, policy heads, or quantized inference for AlphaZero-style training under strict GPU and time budgets.
- **WHY:** Self-play strength emerges from the coupled feedback between inference throughput, simulation count, replay freshness, and gradient presentations; an architectural change that improves local loss or per-step quality can starve game generation or search budget, degrading overall Elo.
- **PROOF:** Engineering Efficient Self-Play Chess: Search, Replay, and Throughput Under Limited Compute (arXiv:2609.37447v1): reaching 3,251 Elo on one 8-GPU node in 2.5 days required integrated co-design across 3.25M games, while multiple plausible isolated alternatives failed to improve the full loop or justify their cost. ([source](http://arxiv.org/abs/2609.37447v1))

### `CHESS-036` — chess_ai_evolutionary_eval_intractability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT use naive evolutionary or genetic algorithms over full-game self-play to evolve a classical chess heuristic evaluation function from scratch.
- **WHEN:** Building a self-trained chess AI where candidate evaluation heuristics are mutated and scored strictly by playing complete chess games.
- **WHY:** A competitive chess heuristic requires hundreds to several thousand interacting positional and piece-value rules, and scoring each population member reliably demands playing ~200+ full-length games against diverse opponents per generation across hundreds of thousands to millions of generations, making compute time intractable.
- **PROOF:** 2001 evolutionary chess heuristic research analysis: multi-thousand-rule search space with ~200+ games/individual over 10^5-10^6 generations ([source](https://chess.stackexchange.com/questions/1003/a-purely-self-trained-chess-ai))

### `CHESS-039` — online_chess_anticheat_sparsity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on top-down historical database move-frequency comparisons ('2% of humans vs 50% of computers') to detect engine cheating past the early middlegame.
- **WHEN:** Evaluating candidate moves for computer assistance once an online chess game leaves known opening theory into the middlegame or endgame.
- **WHY:** The chess state space grows combinatorially so fast past the early middlegame that even massive historical game archives lack statistically significant human game counts for the exact board position, collapsing frequency-based discrimination.
- **PROOF:** Online chess server-side anti-cheat combinatorial sparsity wall past early middlegame ([source](https://chess.stackexchange.com/questions/1521/how-would-you-determine-that-the-player-is-cheating-in-online-chess))

### `CHESS-040` — online_chess_anticheat_false_positives (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER flag or ban an online chess player solely because their moves match a single chess engine at a single time control in an isolated game.
- **WHEN:** Building server-side move-matching anti-cheat classifiers that compare player moves against engine evaluations.
- **WHY:** Human players naturally find top engine moves in many positions, so single-engine correlation produces high false-positive rates unless corroborated across repeated games, multiple engines and time settings, and human-vs-computer pattern divergence.
- **PROOF:** Server-side reverse-Turing-test false-positive failure mode without multi-engine, multi-time-setting, and repeated-game corroboration ([source](https://chess.stackexchange.com/questions/1521/how-would-you-determine-that-the-player-is-cheating-in-online-chess))

### `CHESS-133` — release_power_creep (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT ship new characters or reworks slightly overtuned as 'training wheels' to offset unfamiliarity during the launch window
- **WHEN:** When launching new competitive characters or major reworks whose early solo-queue win rate looks depressed by player learning curves
- **WHY:** As players accumulate games over the first month, natural mastery gains stack on top of the inflated baseline, converting intended 'training wheels' into multi-patch dominance followed by whiplash nerfs and distorted kit expectations.
- **PROOF:** Riot Games' Summoner's Rift Balance Blog Collection (2021) reported serious drawbacks from releasing new champions and VGUs slightly strong as training wheels, prompting a 2020 policy shift starting with the Fiddlesticks update to release champions at their estimated long-term balance state. ([source](https://www.leagueoflegends.com/en-au/news/dev/balance-blog-collection/))

### `CHESS-033` — fide_two_handed_castling_ban (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER castle using both hands simultaneously, promote a pawn with two hands, or move a piece with one hand while pressing the clock with the other.
- **WHEN:** Executing castling, pawn promotion, or clock presses in over-the-board tournament chess governed by official procedure.
- **WHY:** Official rules require moving the king first and then the rook using the exact same hand; splitting actions across both hands illegally shaves clock time during moves and time scrambles, violating official tournament procedure.
- **PROOF:** Official castling procedure (Schiller 2003:19-20) requiring king-then-rook single-hand execution ([source](https://chess.stackexchange.com/questions/22312/why-is-it-illegal-to-castle-with-both-hands))

### `CHESS-082` — tactical_training_calibration (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER grind 45-minute ultra-hard tactical puzzles or mate-in-7 combinations as primary game preparation
- **WHEN:** When training around the ~1100 rating level for practical time controls or blitz chess
- **WHY:** Long 45-minute calculation puzzles do not transfer to real games or blitz because players never find mate-in-7 combinations over the board; improvement comes from compressing simple-tactic recognition from 5 seconds down to 0.1 seconds.
- **PROOF:** GM Ben Finegold ("How to Stop Blundering and Start Improving Your Chess Game") contrasting 45-minute puzzles and mate-in-7 combinations against drilling simple 5-second tactics down to Magnus Carlsen's 0.1-second recognition. ([source](https://www.youtube.com/watch?v=J4Gcl0YK034))

### `CHESS-098` — chess_opening_tactical_vigilance (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT relax tactical blunder checks simply because you are in a well-known early opening tabiya where you play familiar moves.
- **WHEN:** During early opening theory lines such as the Sicilian Wing Gambit (around Bb2 or Nf3) even for titled or experienced players.
- **WHY:** Autopilot execution in familiar opening positions lets a single oversight slip through, resulting in an immediate uncompensated rook hang and forced resignation before the real game even starts.
- **PROOF:** GM Ben Finegold (GMBenjaminFinegold) citing IM Kamran Shirazi vs. IM Jack Peters in a well-known ~1983 Wing Gambit position (Bb2 / Nf3), where Shirazi immediately hung a rook early and had to resign. ([source](https://www.youtube.com/watch?v=SbF1bRwxIWY))

## Tier B — Behavioral, Cognitive & Social Mechanics (10)

### `CHESS-117` — chess_opening_repertoire_study (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat buying an opening course and winning a few blitz games with the first 2–3 moves as learned preparation without unassisted full-line recall.
- **WHEN:** Learning an opening system from a course (such as a 1.e4 Vienna, ...g6, or Caro-Kann repertoire) for tournament or online play.
- **WHY:** Partial study produces false confidence ("fake training") from quick early blitz wins, causing you to repeatedly lose in real games whenever opponents play main lines or alternate replies (like the Caro-Kann Exchange) that you never drilled to unaided verbal/board recall.
- **PROOF:** GothamChess ("7 MOST COMMON Chess Mistakes", part 3) calling out players who study only 1.e4 e5 2.Nc3 in a Vienna or Caro-Kann course and cannot recite main lines like 2...Nf6, 3...d5, Nc3/f5/Nc6, or the Exchange unassisted. ([source](https://www.youtube.com/watch?v=SXrKRA_KZ5k))

### `CHESS-118` — chess_blitz_training_volume (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT count grinding 20 blitz games a day with a 45% to 55% win rate as legitimate chess study or skill improvement.
- **WHEN:** Structuring daily chess practice time and deciding between high-volume blitz queues versus deliberate study.
- **WHY:** Playing dozens of fast games at a roughly 50% win rate merely recycles existing habits under clock pressure without analysis or concept retention, creating the illusion of productive work while your actual skill stagnates.
- **PROOF:** GothamChess ("7 MOST COMMON Chess Mistakes", part 3) explicitly classifying daily 20-game blitz grinds hovering between 45% and 55% wins as "fake training" where players learn nothing. ([source](https://www.youtube.com/watch?v=SXrKRA_KZ5k))

### `CHESS-119` — chess_tactics_self_assessment (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on a high tactics puzzle rating as proof of live-game tactical vision where no one warns you a winning shot exists.
- **WHEN:** Evaluating your competitive readiness or diagnosing why strong puzzle ratings fail to translate into live-game wins.
- **WHY:** Puzzle trainers artificially prime your attention by guaranteeing a forced win exists in the position, whereas live games give zero cue amid adrenaline and time anxiety, causing you to overlook equivalent tactical shots over the board.
- **PROOF:** GothamChess ("7 MOST COMMON Chess Mistakes", part 3) explaining why players with massive puzzle ratings still miss tactics under live-game anxiety, rising heart rate, and blood pumping when nobody taps them on the neck to say "you're winning." ([source](https://www.youtube.com/watch?v=SXrKRA_KZ5k))

### `CHESS-032` — opening_otb_defensive_complexity (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT play into the Fried Liver Attack (5...Nxd5 6.Nxf7!? Kxf7 7.Qf3+ Ke6 8.Nc3) over the board assuming theoretical advantage guarantees an easy hold.
- **WHEN:** Playing Black in practical over-the-board games after 1.e4 e5 2.Nf3 Nc6 3.Bc4 Nf6 4.Ng5 d5 5.exd5 Nxd5 without memorized defensive precision.
- **WHY:** White sacrifices a knight on f7 to drag Black's king out to e6 on move 7; although Black retains a slight theoretical advantage with perfect play, exact defense over the board is extremely difficult and White wins the sacrificed material back in most practical lines.
- **PROOF:** Fried Liver Attack line 1.e4 e5 2.Nf3 Nc6 3.Bc4 Nf6 4.Ng5 d5 5.exd5 Nxd5 6.Nxf7!? Kxf7 7.Qf3+ Ke6 8.Nc3 practical OTB defense asymmetry ([source](https://chess.stackexchange.com/questions/75/what-are-examples-of-very-aggressive-openings))

### `CHESS-035` — post_game_engine_premature_use (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT turn on a chess engine at the beginning of post-game analysis before recording your in-game variations and completing manual board review.
- **WHEN:** Analyzing a completed slow or tournament game to diagnose calculation errors, positional misjudgments, and piece-placement flaws.
- **WHY:** Running an engine first reveals what the objectively best move was without exposing why you missed it or reconstructing the unplayed candidate lines you actually evaluated over the board, preventing you from diagnosing and correcting flaws in your human thought process.
- **PROOF:** Manual-first post-game analysis protocol (>=30 min slow-game hand review before engine pass and stronger-player explanation of why moves work) ([source](https://chess.stackexchange.com/questions/188/how-do-i-analyze-my-game-after-playing))

### `CHESS-042` — no_increment_blitz_flagging (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT accept or enter blitz games with zero time increment if you expect games to be decided by board merits rather than repeated-check clock flagging.
- **WHEN:** Selecting time controls or accepting challenges in online or OTB blitz games with no increment or delay.
- **WHY:** In zero-increment time controls, flagging is an accepted, rule-legal mechanic of the format; an opponent in a losing or barren endgame can legally give repeated checks solely to waste your remaining clock and convert a board loss into a win on time.
- **PROOF:** Zero-increment blitz endgame flagging mechanic (repeated checks to exhaust opponent clock) ([source](https://chess.stackexchange.com/questions/26828/is-it-sportsmanlike-to-waste-opponents-time-by-giving-check-at-the-end-of-the-g))

### `CHESS-080` — opening_theory_retention_and_prep (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT memorize sharp opening theory lines cold upfront before playing tournament games in those openings.
- **WHEN:** When learning highly theoretical openings (such as King's Gambit, Alekhine's Defence, or Grunfeld) at intermediate tournament strength.
- **WHY:** Rote pre-game memorization of unplayed variations yields poor long-term retention and minimal over-the-board hit rate; playing the opening in live tournament games first and looking up books and GM games afterward anchors theory to actual deviations, traps, and out-of-book plans.
- **PROOF:** 2150 USCF practitioner postmortem on chess.SE: memorizing theory straight up fails retention vs post-game lookup and annotation of played tournament lines. ([source](https://chess.stackexchange.com/questions/1702/systematic-approach-to-learning-opening-endgame-theory))

### `CHESS-081` — opening_depth_quota_fallacy (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT judge opening-theory preparedness by targeting an arbitrary fixed number of memorized moves.
- **WHEN:** When evaluating how much theory to study for complex tournament openings where opponents deviate unpredictably.
- **WHY:** A fixed move-depth quota wastes study bandwidth on lines unlikely to occur while failing to verify the two actual practical thresholds: avoiding immediate opening traps and knowing the general positional plan once out of book.
- **PROOF:** 2150 USCF tournament player benchmark on chess.SE: no fixed move count defines sufficient theory, only trap avoidance and out-of-book positional orientation. ([source](https://chess.stackexchange.com/questions/1702/systematic-approach-to-learning-opening-endgame-theory))

### `CHESS-109` — chess_bullet_practical_defense (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT play passive, simplifying moves or mentally give up when objectively lost in fast time controls like bullet; complicate the board at all costs.
- **WHEN:** Sitting in an objectively lost or badly worse position during a fast-clock bullet game where the opponent must convert under time pressure.
- **WHY:** Clean, passive defense gives the opponent zero tactical friction and lets them convert effortlessly on speed or premoves, whereas sharp counterplay forces calculation errors and clock panic.
- **PROOF:** Magnus Carlsen (Chess Press, "Magnus Carlsen DESTROYS the FASTEST CHESS PLAYER in Bullet"), deliberately playing complicating Nc3/b5 counterchances when objectively lost ("complicate it at all costs... going to work on your mind") to win on practical pressure and speed. ([source](https://www.youtube.com/watch?v=PNQDJdjgkdU))

### `CHESS-120` — chess_tactics_conceptualization (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT finish a tactics puzzle the instant you spot the move without translating the tactical concept into explicit words in your head.
- **WHEN:** Drilling tactical puzzles to build pattern recognition that transfers into unprompted live games.
- **WHY:** Clicking through puzzles on raw intuition without verbalizing the underlying motif leaves the pattern unindexed in memory, so your brain fails to trigger recognition when the same tactical geometry appears organically in a live game.
- **PROOF:** GothamChess ("7 MOST COMMON Chess Mistakes", part 3) advising players solving tactics puzzles to conceptualize what they see into words and mark it in their brain so they can spot it in real games later. ([source](https://www.youtube.com/watch?v=SXrKRA_KZ5k))
