# Chess, Esports & Competitive Play (`40` distilled walls · `8` Diamond S3)

> Zugzwang, poisoned pawns, back-rank blunders, hope chess & power creep  
> Pillar: [Strategy, Game Theory & Institutions](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (12)

### `CHESS-053` — fide_game_length_bounds (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER use the naive arithmetic segment bound of 17,699 or 17,700 plies as the maximum legal chess game length under the 2023 FIDE Laws.
- **WHEN:** Formalizing worst-case game-tree depth, FIDE 75-move/fivefold-repetition draw termination rules, or fuzz-testing chess state engines.
- **WHY:** Partitioning at pawn moves and captures yields at most 118 segments of <=150 plies, but every color change between successive segment endpoints sacrifices one ply; ignoring the mandatory minimum of three color parity transitions overestimates the legal maximum by 2 plies.
- **PROOF:** The maximum length of a chess game under the 2023 FIDE Laws (arXiv:2608.14762v1): proving that a 118-segment game incurs at least three endpoint color changes tightens the prior 17,699 arithmetic bound to the exact optimum of 150 * 118 - 3 = 17,697 plies, where all 16 pawns make six single-rank moves and promote. ([source](http://arxiv.org/abs/2608.14762v1))

### `CHESS-054` — endgame_combinatorial_game_theory (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT evaluate chess endgames using purely integer, additive, or loop-free Combinatorial Game Theory valuations.
- **WHEN:** Decomposing independent endgame sub-positions, analyzing tempo battles, or proving exact theoretical values in pawn and piece endgames.
- **WHY:** Mutual Zugzwang and local tactical threats create initiative-dependent swings (switches and tinies) and repeating move cycles (loopy games) rather than well-ordered integer advantages, causing additive scalar material heuristics to misjudge the side with the winning move.
- **PROOF:** On numbers and endgames: Combinatorial game theory in chess endgames (arXiv:math/9905198v1): constructs mutual Zugzwang positions and standard pawn endgames (referencing Euwe and Hooper) exhibiting fractional values, switches, tinies, and loopy games. ([source](http://arxiv.org/abs/math/9905198v1))

### `CHESS-056` — infinite_chess_computability (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT equate winning under deterministic computable strategies with an actual game-theoretic win in infinite chess positions.
- **WHEN:** Analyzing theoretical winning/drawing outcomes or embedding computational trees into unbounded infinite chessboards.
- **WHY:** Unbounded board geometry allows Black to exploit non-computable escape paths that defeat every deterministic computable White strategy while still leaving no computable counter-strategy, creating a formal separation between computable playability and true game-theoretic value.
- **PROOF:** Transfinite game values in infinite chess (arXiv:1302.4377v2): embedding trees into infinite chess produces a computable position that is a forced win for White if players are restricted to deterministic computable strategies, yet is a draw without that restriction. ([source](http://arxiv.org/abs/1302.4377v2))

### `CHESS-057` — infinite_chess_ordinal_bounds (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER impose finite-horizon mate-in-N or omega^3 ordinal bounds on general infinite chess game trees.
- **WHEN:** Bounding search depth, ranking forced wins, or proving termination complexity in 2D or 3D infinite chess variants.
- **WHY:** Because an unbounded board lets defenders delay defeat across nested transfinite countdowns (reaching omega^4 in 2D and every countable ordinal in 3D), any fixed finite depth limit or low transfinite cap fails to certify forced wins or losses.
- **PROOF:** A position in infinite chess with game value ω^4 (arXiv:1510.08155v1) & Transfinite game values in infinite chess (arXiv:1302.4377v2): constructs a 2D infinite chess position with ordinal value omega^4 (beating prior omega^3 bounds) and proves 3D infinite chess realizes every countable ordinal up to true omega_1. ([source](http://arxiv.org/abs/1510.08155v1))

### `CHESS-067` — nonstandard_board_kbn_parity (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER attempt to force checkmate with King, Bishop, and Knight on an odd-sized square board when the Bishop's color cannot attack the corners
- **WHEN:** Playing K+B+N vs K on an odd-dimension board variant (e.g., 7×7) even with the 50-move rule disabled
- **WHY:** King, Bishop, and Knight can only force checkmate in a corner square controlled by the Bishop; on odd-sized square boards all four corners share the same color, so a wrong-color Bishop has zero mating corners and mate cannot be forced.
- **PROOF:** Tablebase confirmation for KBN vs K on M×N boards showing mate is impossible on 7×7 with a wrong-color Bishop, while 10×10 requires up to 47 moves and 16×16 up to 93 moves ([source](https://chess.stackexchange.com/questions/1432/kbn-vs-k-checkmate-on-nonstandard-boards))

### `CHESS-072` — full_point_zugzwang_tablebase (`DIAMOND-S3` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER assume having the move in a pawnless, knightless endgame with major and minor pieces is always neutral or advantageous
- **WHEN:** Evaluating sharp queen-and-rook or bishop-pair endgames lacking pawns, knights, or imminent promotions
- **WHY:** Exact 8-piece tablebase enumeration proves full-point zugzwang exists even without pawns or knights: in positions like Marc Bourzutschky's 8-piece find, whichever side is to move loses by force because every legal move breaks a critical pin or defensive coordination.
- **PROOF:** 8-piece endgame tablebase full-point zugzwang (FEN 3R4/8/2q5/8/8/2k1r3/2r5/1R1K1Q2) and Javier Rodriguez Ibran's 10-piece study (FEN 8/8/8/8/8/B6b/1r4R1/1rkqQKR1) ([source](https://chess.stackexchange.com/questions/42441/what-is-the-status-for-eight-piece-endgame-tablebases))

### `CHESS-004` — Chess Tournament Rules & Adjudication (`DIAMOND-S3` · `CRAFT` · `ENCYC`)
- **DON'T:** NEVER execute the repeating move on the chessboard before announcing your threefold repetition draw claim to the arbiter.
- **WHEN:** On your turn in OTB chess when one of your legal moves will produce the third occurrence of an identical position.
- **WHY:** Tournament rules require the claim to be made either before playing the move that produces the third repetition or immediately after the opponent plays a move producing it; making the move first passes the turn without a valid claim.
- **PROOF:** Official OTB threefold repetition claim-timing procedure in FIDE and USCF tournament chess rules. ([source](https://en.wikipedia.org/wiki/Threefold_repetition))

### `CHESS-007` — Chess Variants & Historical Rulesets (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT assume stalemate is scored as a draw when playing chess variants, other chess-family games, or pre-19th-century historical rulesets.
- **WHEN:** Competing in chess variants, related chess-family games, or pre-19th-century historical chess rulesets rather than standardized modern chess.
- **WHY:** Across historical periods and chess-family variants, stalemate has been treated as a win for the stalemating player, a half-win, a loss, an illegal move, or a missed turn, invalidating any strategy built around stalemate as a drawing resource.
- **PROOF:** Pre-19th-century historical stalemate rulings and variant rules documented in the history of the stalemate rule across chess-family games. ([source](https://en.wikipedia.org/wiki/Stalemate))

### `CHESS-003` — Chess Tournament Rules & Adjudication (`SCAR-S2` · `CRAFT` · `ENCYC`)
- **DON'T:** DO NOT assume a tournament chess game is automatically drawn upon the third occurrence of an identical position under over-the-board rules.
- **WHEN:** Over-the-board tournament chess governed by FIDE or USCF threefold repetition rules (unlike fivefold repetition or automatic internet servers such as Chess.com).
- **WHY:** Under OTB rules, threefold repetition is never automatic; play continues unless a player on their turn explicitly claims the draw with the arbiter, whereas automatic arbiter intervention without a claim only occurs on fivefold repetition.
- **PROOF:** FIDE and USCF threefold repetition claim rules versus the mandatory FIDE fivefold repetition rule and Chess.com's automatic third-occurrence draw enforcement. ([source](https://en.wikipedia.org/wiki/Threefold_repetition))

### `CHESS-005` — Chess Tournament Rules & Adjudication (`SCAR-S2` · `CRAFT` · `ENCYC`)
- **DON'T:** DO NOT claim threefold repetition solely because the same pieces occupy identical squares with the same player to move.
- **WHEN:** Evaluating whether two or more board occurrences qualify as "the same position" for a threefold repetition draw claim.
- **WHY:** Position identity strictly requires four invariants: identical piece types and colors on the same squares, the same player to move, identical remaining castling rights, and identical en passant capture possibility; any difference in castling rights or en passant eligibility renders the positions legally distinct and invalidates the claim.
- **PROOF:** Formal four-part definition of identical position in FIDE threefold repetition and USCF triple occurrence of position rules. ([source](https://en.wikipedia.org/wiki/Threefold_repetition))

### `CHESS-006` — Chess Tournament Rules & Online Platforms (`SCAR-S2` · `CRAFT` · `ENCYC`)
- **DON'T:** DO NOT assume repeated positions must occur consecutively to trigger a threefold repetition draw claim or automatic server draw.
- **WHEN:** Tracking position recurrences across OTB chess or online platforms like Chess.com after intervening move sequences.
- **WHY:** Repeated positions need not occur in succession; non-consecutive recurrences separated by arbitrary play still accumulate toward the three occurrences, allowing an opponent to claim a draw or causing platforms like Chess.com to terminate the game automatically on the third occurrence.
- **PROOF:** Non-successive occurrence clause in standard threefold repetition rules and Chess.com's automatic third-occurrence draw behavior. ([source](https://en.wikipedia.org/wiki/Threefold_repetition))

### `CHESS-008` — tournament_rules (`SCAR-S2` · `CRAFT` · `ENCYC`)
- **DON'T:** DO NOT write your planned move on the score sheet before executing the move on the board in tournament chess.
- **WHEN:** Over-the-board tournament games governed by FIDE rules (since 2005) or US Chess Federation Rule 15A (effective January 1, 2007).
- **WHY:** Writing the move down first to take a final look violates FIDE and USCF Rule 15A regulations, which mandate executing the move on the board prior to recording it on the score sheet, exposing the player to tournament rule penalties.
- **PROOF:** FIDE 2005 rules revision and US Chess Federation Rule 15A change effective January 1, 2007 prohibiting recording a move prior to making it. ([source](https://en.wikipedia.org/wiki/Blunder_%28chess%29))

## Tier A — Empirical Failure Modes & Postmortems (17)

### `CHESS-050` — retrograde_legality_deduction (`DIAMOND-S3` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER treat temporary piece obstructions as permanent spatial blocks when pruning candidate move histories in retrograde chess analysis.
- **WHEN:** Verifying whether a target board configuration is legally reachable via backward-chaining or retrograde un-moves.
- **WHY:** In retrograde state space, squares or diagonals blocked in the terminal position may have been vacated earlier by captures, retreats, or un-promotions; assuming static present obstructions held permanently prunes valid legal pathways and yields false impossibility proofs.
- **PROOF:** RetroChessBench: A Benchmark for Reconstructing and Proving Chess Histories (arXiv:2610.39341v1): failure-mode analysis shows frontier solvers repeatedly reject legal chess histories by misclassifying temporary piece obstructions as permanent. ([source](http://arxiv.org/abs/2610.39341v1))

### `CHESS-036` — chess_ai_evolutionary_eval_intractability (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT use naive evolutionary or genetic algorithms over full-game self-play to evolve a classical chess heuristic evaluation function from scratch.
- **WHEN:** Building a self-trained chess AI where candidate evaluation heuristics are mutated and scored strictly by playing complete chess games.
- **WHY:** A competitive chess heuristic requires hundreds to several thousand interacting positional and piece-value rules, and scoring each population member reliably demands playing ~200+ full-length games against diverse opponents per generation across hundreds of thousands to millions of generations, making compute time intractable.
- **PROOF:** 2001 evolutionary chess heuristic research analysis: multi-thousand-rule search space with ~200+ games/individual over 10^5-10^6 generations ([source](https://chess.stackexchange.com/questions/1003/a-purely-self-trained-chess-ai))

### `CHESS-039` — online_chess_anticheat_sparsity (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely on top-down historical database move-frequency comparisons ('2% of humans vs 50% of computers') to detect engine cheating past the early middlegame.
- **WHEN:** Evaluating candidate moves for computer assistance once an online chess game leaves known opening theory into the middlegame or endgame.
- **WHY:** The chess state space grows combinatorially so fast past the early middlegame that even massive historical game archives lack statistically significant human game counts for the exact board position, collapsing frequency-based discrimination.
- **PROOF:** Online chess server-side anti-cheat combinatorial sparsity wall past early middlegame ([source](https://chess.stackexchange.com/questions/1521/how-would-you-determine-that-the-player-is-cheating-in-online-chess))

### `CHESS-040` — online_chess_anticheat_false_positives (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER flag or ban an online chess player solely because their moves match a single chess engine at a single time control in an isolated game.
- **WHEN:** Building server-side move-matching anti-cheat classifiers that compare player moves against engine evaluations.
- **WHY:** Human players naturally find top engine moves in many positions, so single-engine correlation produces high false-positive rates unless corroborated across repeated games, multiple engines and time settings, and human-vs-computer pattern divergence.
- **PROOF:** Server-side reverse-Turing-test false-positive failure mode without multi-engine, multi-time-setting, and repeated-game corroboration ([source](https://chess.stackexchange.com/questions/1521/how-would-you-determine-that-the-player-is-cheating-in-online-chess))

### `CHESS-043` — chess_engine_lognormal_time_allocation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT budget remaining clock time in a chess engine by assuming total game length is fixed near the 79-half-move average and subtracting elapsed half-moves k.
- **WHEN:** Designing clock time-management formulas for non-blitz chess games as elapsed half-moves k grow into late middlegames and endgames.
- **WHY:** Empirical analysis of 731,000 non-blitz games above 2000 Elo shows game length follows a heavy-tailed log-normal distribution (mean 79, median 70, mode 51 half-moves), so expected remaining half-moves follows 59.3 + (72830 - 2330*k)/(2644 + k*(10 + k)) and stays substantial even past half-move 79.
- **PROOF:** 731,000 FICS non-blitz games (>2000 rating, 13 years) log-normal distribution: mean 79, median 70, mode 51 half-moves; remaining-length fit 59.3 + (72830 - 2330 k)/(2644 + k (10 + k)) ([source](https://chess.stackexchange.com/questions/2506/what-is-the-average-length-of-a-game-of-chess))

### `CHESS-044` — behavioral_cloning_time_pressure (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER train human behavioral cloning chess models solely on board states without player clock state, time control, and recent tempo tokens.
- **WHEN:** Modeling human chess move selection, pondering duration, or resignation behavior in online timed games.
- **WHY:** Clock pressure drives severe human decision degradation and resignation timing; omitting temporal conditioning tokens forces the model to average calm-clock play into scramble regimes, systematically overestimating human playing strength and mispredicting thinking time.
- **PROOF:** Temporal Conditioning for Human Behavioral Cloning in Chess (arXiv:2611.33106v1): time-agnostic behavioral cloning models exhibit systematic over-strength in critical time regimes and fail to match human move-quality degradation, thinking times, and resignations under clock pressure. ([source](http://arxiv.org/abs/2611.33106v1))

### `CHESS-045` — human_skill_calibration (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT deploy fixed-budget standard MCTS or search-free behavioral cloning to calibrate human-aligned opponents across the 1000-2600 Elo spectrum.
- **WHEN:** Building AI sparring partners trained on human game logs to match target ratings from 1000 Elo up to 2500+ grandmaster strength.
- **WHY:** Search-free cloning cannot adapt lookahead in critical tactical positions, while uniform MCTS applies superhuman or mismatched search depth regardless of human pondering difficulty, creating large Elo calibration gaps across rating tiers.
- **PROOF:** Human-aligned Chess with a Bit of Search (arXiv:2410.03893v1): Allie's time-adaptive MCTS (scaling search by predicted human pondering time) cuts online skill gap to 49 Elo across 1000-2600 Elo opponents, substantially outperforming search-free and standard MCTS baselines. ([source](http://arxiv.org/abs/2410.03893v1))

### `CHESS-046` — anti_cheat_detection (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER rely solely on whole-game engine correlation or high move-matching volume to rule out chess cheating in competitive tournaments.
- **WHEN:** Designing anti-cheating thresholds or auditing player performance in rated competitive chess events.
- **WHY:** Selective single-move engine interventions timed at high-leverage critical states via Bellman or threshold policies convert an even 0.51 baseline into 0.71-0.82 win expectancy while leaving the vast majority of moves human or unassisted, evading aggregate move-matching detectors.
- **PROOF:** How Much Can a Few Engine Moves Help? Quantifying Limited Cheating in Chess (arXiv:2601.05386v2): in Stockfish-vs-Stockfish trials, judiciously selecting just 1 or 2 cheats via threshold or Bellman policies raises expected score from 0.51 to 0.71 and 0.82. ([source](http://arxiv.org/abs/2601.05386v2))

### `CHESS-047` — dynamic_tilt_modeling (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT model human-like chess tilt or skill variance using only static personality presets without a move-by-move dynamic psyche state.
- **WHEN:** Simulating human behavioral variability, tilt, and overconfidence streaks in adaptive chess engines or player agents.
- **WHY:** Static presets freeze move-distribution shaping regardless of unfolding positional adversity; without recomputing a bounded psyche scalar after every move, the engine misses the sharp ~20.7-point competitive collapse observed under acute stress.
- **PROOF:** Ailed: A Psyche-Driven Chess Engine with Dynamic Emotional Modulation (arXiv:2603.05352v1): across 12,414 games vs Maia2-1100, dynamic psyche modulation yields a 20-25 percentage-point top-move agreement spread and drops competitive score from 50.8% under overconfidence to 30.1% under stress. ([source](http://arxiv.org/abs/2603.05352v1))

### `CHESS-049` — retrograde_reasoning_llm_failure (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT trust frontier LLMs—even when equipped with code execution—to solve exact retrograde chess proof and history-reconstruction tasks without formal verification.
- **WHEN:** Applying frontier language models to strict rule-bound state reconstruction, exhaustive answer-set proofs, or exact-length move histories with scarce worked derivations.
- **WHY:** Because online retrograde archives usually omit step-by-step derivations, LLMs fail to generalize formal legality invariants, missing edge-case constructions and failing 75%-92% of trials even when permitted to write and run verification scripts.
- **PROOF:** RetroChessBench: A Benchmark for Reconstructing and Proving Chess Histories (arXiv:2610.39341v1): GPT 6 Astra High fails to produce the required final answer in 22/24 attempts without tools (14.75% mean RL reward) and 18/24 with code execution (27.19% mean RL reward). ([source](http://arxiv.org/abs/2610.39341v1))

### `CHESS-051` — compact_searchless_architecture (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume searchless neural chess networks require tens of millions of weights or standard feed-forward passes to exceed 1300-1900 Elo.
- **WHEN:** Training ultra-compact (<1M parameter) searchless chess policy networks under severe memory or edge-deployment constraints.
- **WHY:** Naive small dense networks suffer catastrophic strength collapse below a million parameters; without iterative weight reuse via block looping, rule-feature engineering, regrowth pruning, and distillation, tiny models waste capacity re-learning basic chess rules and shallow tactics.
- **PROOF:** Tiny Chess Networks Without Explicit Search (arXiv:2612.45989v1): combining policy distillation, transformer-block looping, pruning with regrowth, and rule-input features enables an 8,499-weight model (~20.9 KB fp16) to match Stockfish 1320 and 16,498 weights to match Maia 1900. ([source](http://arxiv.org/abs/2612.45989v1))

### `CHESS-052` — self_play_compute_engineering (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER extrapolate self-play chess Elo gains from isolated component micro-benchmarks instead of measuring end-to-end learning-loop throughput and strength.
- **WHEN:** Optimizing search allocation, replay/restart selection, policy heads, or quantized inference for AlphaZero-style training under strict GPU and time budgets.
- **WHY:** Self-play strength emerges from the coupled feedback between inference throughput, simulation count, replay freshness, and gradient presentations; an architectural change that improves local loss or per-step quality can starve game generation or search budget, degrading overall Elo.
- **PROOF:** Engineering Efficient Self-Play Chess: Search, Replay, and Throughput Under Limited Compute (arXiv:2609.37447v1): reaching 3,251 Elo on one 8-GPU node in 2.5 days required integrated co-design across 3.25M games, while multiple plausible isolated alternatives failed to improve the full loop or justify their cost. ([source](http://arxiv.org/abs/2609.37447v1))

### `CHESS-033` — fide_two_handed_castling_ban (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER castle using both hands simultaneously, promote a pawn with two hands, or move a piece with one hand while pressing the clock with the other.
- **WHEN:** Executing castling, pawn promotion, or clock presses in over-the-board tournament chess governed by official procedure.
- **WHY:** Official rules require moving the king first and then the rook using the exact same hand; splitting actions across both hands illegally shaves clock time during moves and time scrambles, violating official tournament procedure.
- **PROOF:** Official castling procedure (Schiller 2003:19-20) requiring king-then-rook single-hand execution ([source](https://chess.stackexchange.com/questions/22312/why-is-it-illegal-to-castle-with-both-hands))

### `CHESS-037` — pinned_piece_check_rule (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER assume a square is safe for your king because the attacking opponent piece is absolutely pinned to its own king, nor skip pinned pieces in check detection.
- **WHEN:** Evaluating king safety, legal king moves, and checkmate/stalemate conditions in OTB play or chess engine move-generation code.
- **WHY:** Under FIDE Laws of Chess 3.9, a king is in check whenever it is attacked by an opponent piece even if that piece cannot legally move without exposing its own king; ignoring pinned attackers causes illegal king moves OTB and broken check/checkmate evaluation in engines.
- **PROOF:** FIDE Laws of Chess Article 3.9 definition of check by constrained/pinned pieces ([source](https://chess.stackexchange.com/questions/2348/can-a-piece-pinned-to-my-king-put-the-opponents-king-in-check))

### `CHESS-058` — fortress_zugzwang_breakdown (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER assume a blocked-king fortress with no pawn breaks is a draw against a lone Queen simply because capturing your pieces triggers immediate recapture
- **WHEN:** Defending with a boxed-in King and protected Bishop/pawns against an active Queen that cannot checkmate alone
- **WHY:** Even when the Queen cannot capture directly without recapture, she forces zugzwang that compels the defending Bishop to abandon its safe diagonal (e.g. Be8), enabling sequential checks that fork King and Bishop or strip the pawns.
- **PROOF:** Lomonosov 7-man tablebase mate-in-40 refutation of FEN 7k/5BpP/3K2P1/8/8/8/8/4q3 w (1.Kd7 Qb1 2.Be8 Qb8 ... 25...Qxg6 ... 40...Qg4#) ([source](https://chess.stackexchange.com/questions/19892/is-this-endgame-sort-of-q-vs-k-a-draw))

### `CHESS-082` — tactical_training_calibration (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER grind 45-minute ultra-hard tactical puzzles or mate-in-7 combinations as primary game preparation
- **WHEN:** When training around the ~1100 rating level for practical time controls or blitz chess
- **WHY:** Long 45-minute calculation puzzles do not transfer to real games or blitz because players never find mate-in-7 combinations over the board; improvement comes from compressing simple-tactic recognition from 5 seconds down to 0.1 seconds.
- **PROOF:** GM Ben Finegold ("How to Stop Blundering and Start Improving Your Chess Game") contrasting 45-minute puzzles and mate-in-7 combinations against drilling simple 5-second tactics down to Magnus Carlsen's 0.1-second recognition. ([source](https://www.youtube.com/watch?v=J4Gcl0YK034))

### `CHESS-098` — chess_opening_tactical_vigilance (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT relax tactical blunder checks simply because you are in a well-known early opening tabiya where you play familiar moves.
- **WHEN:** During early opening theory lines such as the Sicilian Wing Gambit (around Bb2 or Nf3) even for titled or experienced players.
- **WHY:** Autopilot execution in familiar opening positions lets a single oversight slip through, resulting in an immediate uncompensated rook hang and forced resignation before the real game even starts.
- **PROOF:** GM Ben Finegold (GMBenjaminFinegold) citing IM Kamran Shirazi vs. IM Jack Peters in a well-known ~1983 Wing Gambit position (Bb2 / Nf3), where Shirazi immediately hung a rook early and had to resign. ([source](https://www.youtube.com/watch?v=SbF1bRwxIWY))

## Tier B — Behavioral, Cognitive & Social Mechanics (11)

### `CHESS-117` — chess_opening_repertoire_study (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT treat buying an opening course and winning a few blitz games with the first 2–3 moves as learned preparation without unassisted full-line recall.
- **WHEN:** Learning an opening system from a course (such as a 1.e4 Vienna, ...g6, or Caro-Kann repertoire) for tournament or online play.
- **WHY:** Partial study produces false confidence ("fake training") from quick early blitz wins, causing you to repeatedly lose in real games whenever opponents play main lines or alternate replies (like the Caro-Kann Exchange) that you never drilled to unaided verbal/board recall.
- **PROOF:** GothamChess ("7 MOST COMMON Chess Mistakes", part 3) calling out players who study only 1.e4 e5 2.Nc3 in a Vienna or Caro-Kann course and cannot recite main lines like 2...Nf6, 3...d5, Nc3/f5/Nc6, or the Exchange unassisted. ([source](https://www.youtube.com/watch?v=SXrKRA_KZ5k))

### `CHESS-118` — chess_blitz_training_volume (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT count grinding 20 blitz games a day with a 45% to 55% win rate as legitimate chess study or skill improvement.
- **WHEN:** Structuring daily chess practice time and deciding between high-volume blitz queues versus deliberate study.
- **WHY:** Playing dozens of fast games at a roughly 50% win rate merely recycles existing habits under clock pressure without analysis or concept retention, creating the illusion of productive work while your actual skill stagnates.
- **PROOF:** GothamChess ("7 MOST COMMON Chess Mistakes", part 3) explicitly classifying daily 20-game blitz grinds hovering between 45% and 55% wins as "fake training" where players learn nothing. ([source](https://www.youtube.com/watch?v=SXrKRA_KZ5k))

### `CHESS-119` — chess_tactics_self_assessment (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER rely on a high tactics puzzle rating as proof of live-game tactical vision where no one warns you a winning shot exists.
- **WHEN:** Evaluating your competitive readiness or diagnosing why strong puzzle ratings fail to translate into live-game wins.
- **WHY:** Puzzle trainers artificially prime your attention by guaranteeing a forced win exists in the position, whereas live games give zero cue amid adrenaline and time anxiety, causing you to overlook equivalent tactical shots over the board.
- **PROOF:** GothamChess ("7 MOST COMMON Chess Mistakes", part 3) explaining why players with massive puzzle ratings still miss tactics under live-game anxiety, rising heart rate, and blood pumping when nobody taps them on the neck to say "you're winning." ([source](https://www.youtube.com/watch?v=SXrKRA_KZ5k))

### `CHESS-032` — opening_otb_defensive_complexity (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT play into the Fried Liver Attack (5...Nxd5 6.Nxf7!? Kxf7 7.Qf3+ Ke6 8.Nc3) over the board assuming theoretical advantage guarantees an easy hold.
- **WHEN:** Playing Black in practical over-the-board games after 1.e4 e5 2.Nf3 Nc6 3.Bc4 Nf6 4.Ng5 d5 5.exd5 Nxd5 without memorized defensive precision.
- **WHY:** White sacrifices a knight on f7 to drag Black's king out to e6 on move 7; although Black retains a slight theoretical advantage with perfect play, exact defense over the board is extremely difficult and White wins the sacrificed material back in most practical lines.
- **PROOF:** Fried Liver Attack line 1.e4 e5 2.Nf3 Nc6 3.Bc4 Nf6 4.Ng5 d5 5.exd5 Nxd5 6.Nxf7!? Kxf7 7.Qf3+ Ke6 8.Nc3 practical OTB defense asymmetry ([source](https://chess.stackexchange.com/questions/75/what-are-examples-of-very-aggressive-openings))

### `CHESS-035` — post_game_engine_premature_use (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT turn on a chess engine at the beginning of post-game analysis before recording your in-game variations and completing manual board review.
- **WHEN:** Analyzing a completed slow or tournament game to diagnose calculation errors, positional misjudgments, and piece-placement flaws.
- **WHY:** Running an engine first reveals what the objectively best move was without exposing why you missed it or reconstructing the unplayed candidate lines you actually evaluated over the board, preventing you from diagnosing and correcting flaws in your human thought process.
- **PROOF:** Manual-first post-game analysis protocol (>=30 min slow-game hand review before engine pass and stronger-player explanation of why moves work) ([source](https://chess.stackexchange.com/questions/188/how-do-i-analyze-my-game-after-playing))

### `CHESS-042` — no_increment_blitz_flagging (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT accept or enter blitz games with zero time increment if you expect games to be decided by board merits rather than repeated-check clock flagging.
- **WHEN:** Selecting time controls or accepting challenges in online or OTB blitz games with no increment or delay.
- **WHY:** In zero-increment time controls, flagging is an accepted, rule-legal mechanic of the format; an opponent in a losing or barren endgame can legally give repeated checks solely to waste your remaining clock and convert a board loss into a win on time.
- **PROOF:** Zero-increment blitz endgame flagging mechanic (repeated checks to exhaust opponent clock) ([source](https://chess.stackexchange.com/questions/26828/is-it-sportsmanlike-to-waste-opponents-time-by-giving-check-at-the-end-of-the-g))

### `CHESS-080` — opening_theory_retention_and_prep (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT memorize sharp opening theory lines cold upfront before playing tournament games in those openings.
- **WHEN:** When learning highly theoretical openings (such as King's Gambit, Alekhine's Defence, or Grunfeld) at intermediate tournament strength.
- **WHY:** Rote pre-game memorization of unplayed variations yields poor long-term retention and minimal over-the-board hit rate; playing the opening in live tournament games first and looking up books and GM games afterward anchors theory to actual deviations, traps, and out-of-book plans.
- **PROOF:** 2150 USCF practitioner postmortem on chess.SE: memorizing theory straight up fails retention vs post-game lookup and annotation of played tournament lines. ([source](https://chess.stackexchange.com/questions/1702/systematic-approach-to-learning-opening-endgame-theory))

### `CHESS-081` — opening_depth_quota_fallacy (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT judge opening-theory preparedness by targeting an arbitrary fixed number of memorized moves.
- **WHEN:** When evaluating how much theory to study for complex tournament openings where opponents deviate unpredictably.
- **WHY:** A fixed move-depth quota wastes study bandwidth on lines unlikely to occur while failing to verify the two actual practical thresholds: avoiding immediate opening traps and knowing the general positional plan once out of book.
- **PROOF:** 2150 USCF tournament player benchmark on chess.SE: no fixed move count defines sufficient theory, only trap avoidance and out-of-book positional orientation. ([source](https://chess.stackexchange.com/questions/1702/systematic-approach-to-learning-opening-endgame-theory))

### `CHESS-109` — chess_bullet_practical_defense (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT play passive, simplifying moves or mentally give up when objectively lost in fast time controls like bullet; complicate the board at all costs.
- **WHEN:** Sitting in an objectively lost or badly worse position during a fast-clock bullet game where the opponent must convert under time pressure.
- **WHY:** Clean, passive defense gives the opponent zero tactical friction and lets them convert effortlessly on speed or premoves, whereas sharp counterplay forces calculation errors and clock panic.
- **PROOF:** Magnus Carlsen (Chess Press, "Magnus Carlsen DESTROYS the FASTEST CHESS PLAYER in Bullet"), deliberately playing complicating Nc3/b5 counterchances when objectively lost ("complicate it at all costs... going to work on your mind") to win on practical pressure and speed. ([source](https://www.youtube.com/watch?v=PNQDJdjgkdU))

### `CHESS-120` — chess_tactics_conceptualization (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT finish a tactics puzzle the instant you spot the move without translating the tactical concept into explicit words in your head.
- **WHEN:** Drilling tactical puzzles to build pattern recognition that transfers into unprompted live games.
- **WHY:** Clicking through puzzles on raw intuition without verbalizing the underlying motif leaves the pattern unindexed in memory, so your brain fails to trigger recognition when the same tactical geometry appears organically in a live game.
- **PROOF:** GothamChess ("7 MOST COMMON Chess Mistakes", part 3) advising players solving tactics puzzles to conceptualize what they see into words and mark it in their brain so they can spot it in real games later. ([source](https://www.youtube.com/watch?v=SXrKRA_KZ5k))

### `CHESS-013` — Chess Endgame Composition & Analysis (`SCAR-S2` · `CRAFT` · `ENCYC`)
- **DON'T:** DO NOT prune candidate winning or drawing lines using a fixed move-count horizon when solving a composed chess endgame study.
- **WHEN:** Analyzing a composed chess endgame study, as distinct from direct-mate problems ("mate in 2") or middlegame tactical puzzles from actual games.
- **WHY:** Endgame studies impose no limit on the number of moves allowed to achieve the win or draw, so cutting calculation at a fixed move cap misses the essentially unique continuation required to reach the game's end or an obvious outcome.
- **PROOF:** Standard compositional distinction between unbounded chess endgame studies (unique winning/drawing path against any defense) and fixed-depth direct mate problems (e.g., "mate in 2"). ([source](https://en.wikipedia.org/wiki/Endgame_study))
