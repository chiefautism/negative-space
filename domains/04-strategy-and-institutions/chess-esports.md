# Chess, Esports & Competitive Play (`98` constraints)

> Zugzwang, poisoned pawns, back-rank blunders, hope chess & power creep  
> Pillar: [Strategy, Game Theory & Institutions](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (15)

### `CHESS-053` — fide_game_length_bounds (`PRIMARY`)
- **DON'T:** NEVER use the naive arithmetic segment bound of 17,699 or 17,700 plies as the maximum legal chess game length under the 2023 FIDE Laws.
- **WHEN:** Formalizing worst-case game-tree depth, FIDE 75-move/fivefold-repetition draw termination rules, or fuzz-testing chess state engines.
- **WHY:** Partitioning at pawn moves and captures yields at most 118 segments of <=150 plies, but every color change between successive segment endpoints sacrifices one ply; ignoring the mandatory minimum of three color parity transitions overestimates the legal maximum by 2 plies.
- **PROOF:** The maximum length of a chess game under the 2023 FIDE Laws (arXiv:2608.14762v1): proving that a 118-segment game incurs at least three endpoint color changes tightens the prior 17,699 arithmetic bound to the exact optimum of 150 * 118 - 3 = 17,697 plies, where all 16 pawns make six single-rank moves and promote. ([source](http://arxiv.org/abs/2608.14762v1))

### `CHESS-054` — endgame_combinatorial_game_theory (`PRIMARY`)
- **DON'T:** DO NOT evaluate chess endgames using purely integer, additive, or loop-free Combinatorial Game Theory valuations.
- **WHEN:** Decomposing independent endgame sub-positions, analyzing tempo battles, or proving exact theoretical values in pawn and piece endgames.
- **WHY:** Mutual Zugzwang and local tactical threats create initiative-dependent swings (switches and tinies) and repeating move cycles (loopy games) rather than well-ordered integer advantages, causing additive scalar material heuristics to misjudge the side with the winning move.
- **PROOF:** On numbers and endgames: Combinatorial game theory in chess endgames (arXiv:math/9905198v1): constructs mutual Zugzwang positions and standard pawn endgames (referencing Euwe and Hooper) exhibiting fractional values, switches, tinies, and loopy games. ([source](http://arxiv.org/abs/math/9905198v1))

### `CHESS-056` — infinite_chess_computability (`PRIMARY`)
- **DON'T:** DO NOT equate winning under deterministic computable strategies with an actual game-theoretic win in infinite chess positions.
- **WHEN:** Analyzing theoretical winning/drawing outcomes or embedding computational trees into unbounded infinite chessboards.
- **WHY:** Unbounded board geometry allows Black to exploit non-computable escape paths that defeat every deterministic computable White strategy while still leaving no computable counter-strategy, creating a formal separation between computable playability and true game-theoretic value.
- **PROOF:** Transfinite game values in infinite chess (arXiv:1302.4377v2): embedding trees into infinite chess produces a computable position that is a forced win for White if players are restricted to deterministic computable strategies, yet is a draw without that restriction. ([source](http://arxiv.org/abs/1302.4377v2))

### `CHESS-057` — infinite_chess_ordinal_bounds (`PRIMARY`)
- **DON'T:** NEVER impose finite-horizon mate-in-N or omega^3 ordinal bounds on general infinite chess game trees.
- **WHEN:** Bounding search depth, ranking forced wins, or proving termination complexity in 2D or 3D infinite chess variants.
- **WHY:** Because an unbounded board lets defenders delay defeat across nested transfinite countdowns (reaching omega^4 in 2D and every countable ordinal in 3D), any fixed finite depth limit or low transfinite cap fails to certify forced wins or losses.
- **PROOF:** A position in infinite chess with game value ω^4 (arXiv:1510.08155v1) & Transfinite game values in infinite chess (arXiv:1302.4377v2): constructs a 2D infinite chess position with ordinal value omega^4 (beating prior omega^3 bounds) and proves 3D infinite chess realizes every countable ordinal up to true omega_1. ([source](http://arxiv.org/abs/1510.08155v1))

### `CHESS-062` — insufficient_material_geometry (`PRIMARY`)
- **DON'T:** NEVER play on for checkmate or trade down into K+N vs K expecting to trap the lone King in a corner
- **WHEN:** Evaluating liquidation into King and Knight versus a lone King with no other pawns or pieces remaining on the board
- **WHY:** Checkmating a cornered lone King requires controlling four squares, but your King can cover at most two and cannot approach the enemy King, while a single Knight cannot simultaneously attack both the corner square and the adjacent escape square.
- **PROOF:** Geometric square-control proof for K+N vs K corner mate requiring four squares while King (2) and Knight (1) cannot cover both corner and adjacent escape squares ([source](https://chess.stackexchange.com/questions/1239/is-it-possible-to-checkmate-with-knight-and-king-against-king))

### `CHESS-067` — nonstandard_board_kbn_parity (`PRIMARY`)
- **DON'T:** NEVER attempt to force checkmate with King, Bishop, and Knight on an odd-sized square board when the Bishop's color cannot attack the corners
- **WHEN:** Playing K+B+N vs K on an odd-dimension board variant (e.g., 7×7) even with the 50-move rule disabled
- **WHY:** King, Bishop, and Knight can only force checkmate in a corner square controlled by the Bishop; on odd-sized square boards all four corners share the same color, so a wrong-color Bishop has zero mating corners and mate cannot be forced.
- **PROOF:** Tablebase confirmation for KBN vs K on M×N boards showing mate is impossible on 7×7 with a wrong-color Bishop, while 10×10 requires up to 47 moves and 16×16 up to 93 moves ([source](https://chess.stackexchange.com/questions/1432/kbn-vs-k-checkmate-on-nonstandard-boards))

### `CHESS-072` — full_point_zugzwang_tablebase (`PRIMARY`)
- **DON'T:** NEVER assume having the move in a pawnless, knightless endgame with major and minor pieces is always neutral or advantageous
- **WHEN:** Evaluating sharp queen-and-rook or bishop-pair endgames lacking pawns, knights, or imminent promotions
- **WHY:** Exact 8-piece tablebase enumeration proves full-point zugzwang exists even without pawns or knights: in positions like Marc Bourzutschky's 8-piece find, whichever side is to move loses by force because every legal move breaks a critical pin or defensive coordination.
- **PROOF:** 8-piece endgame tablebase full-point zugzwang (FEN 3R4/8/2q5/8/8/2k1r3/2r5/1R1K1Q2) and Javier Rodriguez Ibran's 10-piece study (FEN 8/8/8/8/8/B6b/1r4R1/1rkqQKR1) ([source](https://chess.stackexchange.com/questions/42441/what-is-the-status-for-eight-piece-endgame-tablebases))

### `CHESS-001` — Abstract Strategy Game Rules (Go, Shogi, Xiangqi) (`ENCYC`)
- **DON'T:** NEVER play a move repeating the immediately previous board position in Go under the assumption that repetition yields a draw as in chess.
- **WHEN:** Playing Go (or regional Go rulesets) as opposed to chess, xiangqi, or shogi.
- **WHY:** Go completely disallows repetition of the immediately previous board position in the first place—and some regional rulesets disallow repeating any previous board position—making the repeating move illegal rather than a draw claim.
- **PROOF:** Comparative game rules distinguishing Go's prohibition on immediate (and in some regional rulesets, any) board repetition from chess threefold repetition and xiangqi/shogi (sennichite) repetition rules. ([source](https://en.wikipedia.org/wiki/Threefold_repetition))

### `CHESS-002` — Chess Rules & Endgame Technique (`ENCYC`)
- **DON'T:** NEVER deprive a losing opponent of all legal moves while leaving their king not in check in a winning chess position.
- **WHEN:** Endgames or complex positions in modern standard chess where the superior side is closing in on a win against a mobile-starved defender.
- **WHY:** Under standardized 19th-century rules, having no legal move while not in check is stalemate and immediately scores the game as a draw, allowing an inattentive superior side to fall into a defender's swindle.
- **PROOF:** 19th-century standardization of the chess stalemate rule as a draw and classic endgame stalemate swindles. ([source](https://en.wikipedia.org/wiki/Stalemate))

### `CHESS-003` — Chess Tournament Rules & Adjudication (`ENCYC`)
- **DON'T:** DO NOT assume a tournament chess game is automatically drawn upon the third occurrence of an identical position under over-the-board rules.
- **WHEN:** Over-the-board tournament chess governed by FIDE or USCF threefold repetition rules (unlike fivefold repetition or automatic internet servers such as Chess.com).
- **WHY:** Under OTB rules, threefold repetition is never automatic; play continues unless a player on their turn explicitly claims the draw with the arbiter, whereas automatic arbiter intervention without a claim only occurs on fivefold repetition.
- **PROOF:** FIDE and USCF threefold repetition claim rules versus the mandatory FIDE fivefold repetition rule and Chess.com's automatic third-occurrence draw enforcement. ([source](https://en.wikipedia.org/wiki/Threefold_repetition))

### `CHESS-004` — Chess Tournament Rules & Adjudication (`ENCYC`)
- **DON'T:** NEVER execute the repeating move on the chessboard before announcing your threefold repetition draw claim to the arbiter.
- **WHEN:** On your turn in OTB chess when one of your legal moves will produce the third occurrence of an identical position.
- **WHY:** Tournament rules require the claim to be made either before playing the move that produces the third repetition or immediately after the opponent plays a move producing it; making the move first passes the turn without a valid claim.
- **PROOF:** Official OTB threefold repetition claim-timing procedure in FIDE and USCF tournament chess rules. ([source](https://en.wikipedia.org/wiki/Threefold_repetition))

### `CHESS-005` — Chess Tournament Rules & Adjudication (`ENCYC`)
- **DON'T:** DO NOT claim threefold repetition solely because the same pieces occupy identical squares with the same player to move.
- **WHEN:** Evaluating whether two or more board occurrences qualify as "the same position" for a threefold repetition draw claim.
- **WHY:** Position identity strictly requires four invariants: identical piece types and colors on the same squares, the same player to move, identical remaining castling rights, and identical en passant capture possibility; any difference in castling rights or en passant eligibility renders the positions legally distinct and invalidates the claim.
- **PROOF:** Formal four-part definition of identical position in FIDE threefold repetition and USCF triple occurrence of position rules. ([source](https://en.wikipedia.org/wiki/Threefold_repetition))

### `CHESS-006` — Chess Tournament Rules & Online Platforms (`ENCYC`)
- **DON'T:** DO NOT assume repeated positions must occur consecutively to trigger a threefold repetition draw claim or automatic server draw.
- **WHEN:** Tracking position recurrences across OTB chess or online platforms like Chess.com after intervening move sequences.
- **WHY:** Repeated positions need not occur in succession; non-consecutive recurrences separated by arbitrary play still accumulate toward the three occurrences, allowing an opponent to claim a draw or causing platforms like Chess.com to terminate the game automatically on the third occurrence.
- **PROOF:** Non-successive occurrence clause in standard threefold repetition rules and Chess.com's automatic third-occurrence draw behavior. ([source](https://en.wikipedia.org/wiki/Threefold_repetition))

### `CHESS-007` — Chess Variants & Historical Rulesets (`ENCYC`)
- **DON'T:** DO NOT assume stalemate is scored as a draw when playing chess variants, other chess-family games, or pre-19th-century historical rulesets.
- **WHEN:** Competing in chess variants, related chess-family games, or pre-19th-century historical chess rulesets rather than standardized modern chess.
- **WHY:** Across historical periods and chess-family variants, stalemate has been treated as a win for the stalemating player, a half-win, a loss, an illegal move, or a missed turn, invalidating any strategy built around stalemate as a drawing resource.
- **PROOF:** Pre-19th-century historical stalemate rulings and variant rules documented in the history of the stalemate rule across chess-family games. ([source](https://en.wikipedia.org/wiki/Stalemate))

### `CHESS-008` — tournament_rules (`ENCYC`)
- **DON'T:** DO NOT write your planned move on the score sheet before executing the move on the board in tournament chess.
- **WHEN:** Over-the-board tournament games governed by FIDE rules (since 2005) or US Chess Federation Rule 15A (effective January 1, 2007).
- **WHY:** Writing the move down first to take a final look violates FIDE and USCF Rule 15A regulations, which mandate executing the move on the board prior to recording it on the score sheet, exposing the player to tournament rule penalties.
- **PROOF:** FIDE 2005 rules revision and US Chess Federation Rule 15A change effective January 1, 2007 prohibiting recording a move prior to making it. ([source](https://en.wikipedia.org/wiki/Blunder_%28chess%29))

## Tier A — Empirical Failure Modes & Postmortems (51)

### `CHESS-033` — fide_two_handed_castling_ban (`PRIMARY`)
- **DON'T:** NEVER castle using both hands simultaneously, promote a pawn with two hands, or move a piece with one hand while pressing the clock with the other.
- **WHEN:** Executing castling, pawn promotion, or clock presses in over-the-board tournament chess governed by official procedure.
- **WHY:** Official rules require moving the king first and then the rook using the exact same hand; splitting actions across both hands illegally shaves clock time during moves and time scrambles, violating official tournament procedure.
- **PROOF:** Official castling procedure (Schiller 2003:19-20) requiring king-then-rook single-hand execution ([source](https://chess.stackexchange.com/questions/22312/why-is-it-illegal-to-castle-with-both-hands))

### `CHESS-034` — fide_castling_legality_rules (`PRIMARY`)
- **DON'T:** NEVER assume castling remains legal after returning a previously moved king or rook to its home square, or when an enemy piece attacks the king's transit square.
- **WHEN:** Implementing castling move generation in chess software or verifying castling legality in FIDE-governed games.
- **WHY:** Under FIDE Laws of Chess 3.8.2.1 and 3.8.2.2, moving the king or participating rook permanently destroys that castling right regardless of later return, and any attack on the king's origin, crossed, or destination square—or any intervening piece—temporarily renders castling illegal.
- **PROOF:** FIDE Laws of Chess Articles 3.8.2.1.1, 3.8.2.1.2, 3.8.2.2.1, and 3.8.2.2.2 ([source](https://chess.stackexchange.com/questions/80/when-is-castling-possible))

### `CHESS-036` — chess_ai_evolutionary_eval_intractability (`PRIMARY`)
- **DON'T:** DO NOT use naive evolutionary or genetic algorithms over full-game self-play to evolve a classical chess heuristic evaluation function from scratch.
- **WHEN:** Building a self-trained chess AI where candidate evaluation heuristics are mutated and scored strictly by playing complete chess games.
- **WHY:** A competitive chess heuristic requires hundreds to several thousand interacting positional and piece-value rules, and scoring each population member reliably demands playing ~200+ full-length games against diverse opponents per generation across hundreds of thousands to millions of generations, making compute time intractable.
- **PROOF:** 2001 evolutionary chess heuristic research analysis: multi-thousand-rule search space with ~200+ games/individual over 10^5-10^6 generations ([source](https://chess.stackexchange.com/questions/1003/a-purely-self-trained-chess-ai))

### `CHESS-037` — pinned_piece_check_rule (`PRIMARY`)
- **DON'T:** NEVER assume a square is safe for your king because the attacking opponent piece is absolutely pinned to its own king, nor skip pinned pieces in check detection.
- **WHEN:** Evaluating king safety, legal king moves, and checkmate/stalemate conditions in OTB play or chess engine move-generation code.
- **WHY:** Under FIDE Laws of Chess 3.9, a king is in check whenever it is attacked by an opponent piece even if that piece cannot legally move without exposing its own king; ignoring pinned attackers causes illegal king moves OTB and broken check/checkmate evaluation in engines.
- **PROOF:** FIDE Laws of Chess Article 3.9 definition of check by constrained/pinned pieces ([source](https://chess.stackexchange.com/questions/2348/can-a-piece-pinned-to-my-king-put-the-opponents-king-in-check))

### `CHESS-038` — online_chess_client_anticheat_bypass (`PRIMARY`)
- **DON'T:** NEVER rely on client-side telemetry such as browser or OS window-switching checks as a primary cheat-detection mechanism in online chess.
- **WHEN:** Designing or operating online chess anti-cheat systems on untrusted player machines outside physically locked-down tournament hardware.
- **WHY:** Without complete physical control over the client environment, a cheater trivially bypasses window-switch detection by running an engine on a separate computer, embedding the engine directly into the client, or modifying the client to report zero window switches.
- **PROOF:** Online chess anti-cheat architecture analysis: trivial bypass of window-switch hooks via secondary computer, integrated engine, or modified client ([source](https://chess.stackexchange.com/questions/1521/how-would-you-determine-that-the-player-is-cheating-in-online-chess))

### `CHESS-039` — online_chess_anticheat_sparsity (`PRIMARY`)
- **DON'T:** DO NOT rely on top-down historical database move-frequency comparisons ('2% of humans vs 50% of computers') to detect engine cheating past the early middlegame.
- **WHEN:** Evaluating candidate moves for computer assistance once an online chess game leaves known opening theory into the middlegame or endgame.
- **WHY:** The chess state space grows combinatorially so fast past the early middlegame that even massive historical game archives lack statistically significant human game counts for the exact board position, collapsing frequency-based discrimination.
- **PROOF:** Online chess server-side anti-cheat combinatorial sparsity wall past early middlegame ([source](https://chess.stackexchange.com/questions/1521/how-would-you-determine-that-the-player-is-cheating-in-online-chess))

### `CHESS-040` — online_chess_anticheat_false_positives (`PRIMARY`)
- **DON'T:** NEVER flag or ban an online chess player solely because their moves match a single chess engine at a single time control in an isolated game.
- **WHEN:** Building server-side move-matching anti-cheat classifiers that compare player moves against engine evaluations.
- **WHY:** Human players naturally find top engine moves in many positions, so single-engine correlation produces high false-positive rates unless corroborated across repeated games, multiple engines and time settings, and human-vs-computer pattern divergence.
- **PROOF:** Server-side reverse-Turing-test false-positive failure mode without multi-engine, multi-time-setting, and repeated-game corroboration ([source](https://chess.stackexchange.com/questions/1521/how-would-you-determine-that-the-player-is-cheating-in-online-chess))

### `CHESS-043` — chess_engine_lognormal_time_allocation (`PRIMARY`)
- **DON'T:** DO NOT budget remaining clock time in a chess engine by assuming total game length is fixed near the 79-half-move average and subtracting elapsed half-moves k.
- **WHEN:** Designing clock time-management formulas for non-blitz chess games as elapsed half-moves k grow into late middlegames and endgames.
- **WHY:** Empirical analysis of 731,000 non-blitz games above 2000 Elo shows game length follows a heavy-tailed log-normal distribution (mean 79, median 70, mode 51 half-moves), so expected remaining half-moves follows 59.3 + (72830 - 2330*k)/(2644 + k*(10 + k)) and stays substantial even past half-move 79.
- **PROOF:** 731,000 FICS non-blitz games (>2000 rating, 13 years) log-normal distribution: mean 79, median 70, mode 51 half-moves; remaining-length fit 59.3 + (72830 - 2330 k)/(2644 + k (10 + k)) ([source](https://chess.stackexchange.com/questions/2506/what-is-the-average-length-of-a-game-of-chess))

### `CHESS-044` — behavioral_cloning_time_pressure (`PRIMARY`)
- **DON'T:** NEVER train human behavioral cloning chess models solely on board states without player clock state, time control, and recent tempo tokens.
- **WHEN:** Modeling human chess move selection, pondering duration, or resignation behavior in online timed games.
- **WHY:** Clock pressure drives severe human decision degradation and resignation timing; omitting temporal conditioning tokens forces the model to average calm-clock play into scramble regimes, systematically overestimating human playing strength and mispredicting thinking time.
- **PROOF:** Temporal Conditioning for Human Behavioral Cloning in Chess (arXiv:2611.33106v1): time-agnostic behavioral cloning models exhibit systematic over-strength in critical time regimes and fail to match human move-quality degradation, thinking times, and resignations under clock pressure. ([source](http://arxiv.org/abs/2611.33106v1))

### `CHESS-045` — human_skill_calibration (`PRIMARY`)
- **DON'T:** DO NOT deploy fixed-budget standard MCTS or search-free behavioral cloning to calibrate human-aligned opponents across the 1000-2600 Elo spectrum.
- **WHEN:** Building AI sparring partners trained on human game logs to match target ratings from 1000 Elo up to 2500+ grandmaster strength.
- **WHY:** Search-free cloning cannot adapt lookahead in critical tactical positions, while uniform MCTS applies superhuman or mismatched search depth regardless of human pondering difficulty, creating large Elo calibration gaps across rating tiers.
- **PROOF:** Human-aligned Chess with a Bit of Search (arXiv:2410.03893v1): Allie's time-adaptive MCTS (scaling search by predicted human pondering time) cuts online skill gap to 49 Elo across 1000-2600 Elo opponents, substantially outperforming search-free and standard MCTS baselines. ([source](http://arxiv.org/abs/2410.03893v1))

### `CHESS-046` — anti_cheat_detection (`PRIMARY`)
- **DON'T:** NEVER rely solely on whole-game engine correlation or high move-matching volume to rule out chess cheating in competitive tournaments.
- **WHEN:** Designing anti-cheating thresholds or auditing player performance in rated competitive chess events.
- **WHY:** Selective single-move engine interventions timed at high-leverage critical states via Bellman or threshold policies convert an even 0.51 baseline into 0.71-0.82 win expectancy while leaving the vast majority of moves human or unassisted, evading aggregate move-matching detectors.
- **PROOF:** How Much Can a Few Engine Moves Help? Quantifying Limited Cheating in Chess (arXiv:2601.05386v2): in Stockfish-vs-Stockfish trials, judiciously selecting just 1 or 2 cheats via threshold or Bellman policies raises expected score from 0.51 to 0.71 and 0.82. ([source](http://arxiv.org/abs/2601.05386v2))

### `CHESS-047` — dynamic_tilt_modeling (`PRIMARY`)
- **DON'T:** DO NOT model human-like chess tilt or skill variance using only static personality presets without a move-by-move dynamic psyche state.
- **WHEN:** Simulating human behavioral variability, tilt, and overconfidence streaks in adaptive chess engines or player agents.
- **WHY:** Static presets freeze move-distribution shaping regardless of unfolding positional adversity; without recomputing a bounded psyche scalar after every move, the engine misses the sharp ~20.7-point competitive collapse observed under acute stress.
- **PROOF:** Ailed: A Psyche-Driven Chess Engine with Dynamic Emotional Modulation (arXiv:2603.05352v1): across 12,414 games vs Maia2-1100, dynamic psyche modulation yields a 20-25 percentage-point top-move agreement spread and drops competitive score from 50.8% under overconfidence to 30.1% under stress. ([source](http://arxiv.org/abs/2603.05352v1))

### `CHESS-049` — retrograde_reasoning_llm_failure (`PRIMARY`)
- **DON'T:** DO NOT trust frontier LLMs—even when equipped with code execution—to solve exact retrograde chess proof and history-reconstruction tasks without formal verification.
- **WHEN:** Applying frontier language models to strict rule-bound state reconstruction, exhaustive answer-set proofs, or exact-length move histories with scarce worked derivations.
- **WHY:** Because online retrograde archives usually omit step-by-step derivations, LLMs fail to generalize formal legality invariants, missing edge-case constructions and failing 75%-92% of trials even when permitted to write and run verification scripts.
- **PROOF:** RetroChessBench: A Benchmark for Reconstructing and Proving Chess Histories (arXiv:2610.39341v1): GPT 6 Astra High fails to produce the required final answer in 22/24 attempts without tools (14.75% mean RL reward) and 18/24 with code execution (27.19% mean RL reward). ([source](http://arxiv.org/abs/2610.39341v1))

### `CHESS-050` — retrograde_legality_deduction (`PRIMARY`)
- **DON'T:** NEVER treat temporary piece obstructions as permanent spatial blocks when pruning candidate move histories in retrograde chess analysis.
- **WHEN:** Verifying whether a target board configuration is legally reachable via backward-chaining or retrograde un-moves.
- **WHY:** In retrograde state space, squares or diagonals blocked in the terminal position may have been vacated earlier by captures, retreats, or un-promotions; assuming static present obstructions held permanently prunes valid legal pathways and yields false impossibility proofs.
- **PROOF:** RetroChessBench: A Benchmark for Reconstructing and Proving Chess Histories (arXiv:2610.39341v1): failure-mode analysis shows frontier solvers repeatedly reject legal chess histories by misclassifying temporary piece obstructions as permanent. ([source](http://arxiv.org/abs/2610.39341v1))

### `CHESS-051` — compact_searchless_architecture (`PRIMARY`)
- **DON'T:** DO NOT assume searchless neural chess networks require tens of millions of weights or standard feed-forward passes to exceed 1300-1900 Elo.
- **WHEN:** Training ultra-compact (<1M parameter) searchless chess policy networks under severe memory or edge-deployment constraints.
- **WHY:** Naive small dense networks suffer catastrophic strength collapse below a million parameters; without iterative weight reuse via block looping, rule-feature engineering, regrowth pruning, and distillation, tiny models waste capacity re-learning basic chess rules and shallow tactics.
- **PROOF:** Tiny Chess Networks Without Explicit Search (arXiv:2612.45989v1): combining policy distillation, transformer-block looping, pruning with regrowth, and rule-input features enables an 8,499-weight model (~20.9 KB fp16) to match Stockfish 1320 and 16,498 weights to match Maia 1900. ([source](http://arxiv.org/abs/2612.45989v1))

### `CHESS-052` — self_play_compute_engineering (`PRIMARY`)
- **DON'T:** NEVER extrapolate self-play chess Elo gains from isolated component micro-benchmarks instead of measuring end-to-end learning-loop throughput and strength.
- **WHEN:** Optimizing search allocation, replay/restart selection, policy heads, or quantized inference for AlphaZero-style training under strict GPU and time budgets.
- **WHY:** Self-play strength emerges from the coupled feedback between inference throughput, simulation count, replay freshness, and gradient presentations; an architectural change that improves local loss or per-step quality can starve game generation or search budget, degrading overall Elo.
- **PROOF:** Engineering Efficient Self-Play Chess: Search, Replay, and Throughput Under Limited Compute (arXiv:2609.37447v1): reaching 3,251 Elo on one 8-GPU node in 2.5 days required integrated co-design across 3.25M games, while multiple plausible isolated alternatives failed to improve the full loop or justify their cost. ([source](http://arxiv.org/abs/2609.37447v1))

### `CHESS-055` — variant_game_balance_evaluation (`PRIMARY`)
- **DON'T:** NEVER transfer classical chess piece valuations, draw-rate priors, or opening assumptions onto chess variants with atomic rule modifications without re-solving.
- **WHEN:** Designing, balancing, or building evaluation functions for modified chess rule sets or alternative competitive board games.
- **WHY:** Even single atomic rule tweaks reshape tactical patterns, piece mobility interactions, and draw-defense margins, invalidating centuries-old human heuristics and classical piece-value tables unless near-optimal play is re-derived in silico.
- **PROOF:** Assessing Game Balance with AlphaZero: Exploring Alternative Rule Sets in Chess (arXiv:2009.04374v2): AlphaZero self-play across nine atomic rule variants and Fischer Random shows piece values shift across rule sets and several variants become substantially more decisive than classical chess. ([source](http://arxiv.org/abs/2009.04374v2))

### `CHESS-058` — fortress_zugzwang_breakdown (`PRIMARY`)
- **DON'T:** NEVER assume a blocked-king fortress with no pawn breaks is a draw against a lone Queen simply because capturing your pieces triggers immediate recapture
- **WHEN:** Defending with a boxed-in King and protected Bishop/pawns against an active Queen that cannot checkmate alone
- **WHY:** Even when the Queen cannot capture directly without recapture, she forces zugzwang that compels the defending Bishop to abandon its safe diagonal (e.g. Be8), enabling sequential checks that fork King and Bishop or strip the pawns.
- **PROOF:** Lomonosov 7-man tablebase mate-in-40 refutation of FEN 7k/5BpP/3K2P1/8/8/8/8/4q3 w (1.Kd7 Qb1 2.Be8 Qb8 ... 25...Qxg6 ... 40...Qg4#) ([source](https://chess.stackexchange.com/questions/19892/is-this-endgame-sort-of-q-vs-k-a-draw))

### `CHESS-060` — queen_vs_rook_stalemate_trap (`PRIMARY`)
- **DON'T:** NEVER allow the defending Rook to deliver a protected-square check while your Queen walls off its cornered King in K+Q vs K+R
- **WHEN:** Pushing a defending King to the edge or corner in K+Q vs K+R where the Queen already restricts the King's mobility
- **WHY:** When the Queen seals off the edge-bound King's escape squares, the Rook can sacrifice itself with check (e.g., Rh7+ or Rh6+) so that capturing it leaves the defending King with zero legal moves and forces an immediate stalemate draw.
- **PROOF:** Ponziani (1782, 5k2/6r1/4Q3/8/8/8/8/7K b: 7.Kh6 Rh7+! 8.Kxh7=) and Berger (1889, 6k1/6r1/5Q2/8/8/8/8/7K b: 6.Kg6 Rh6+! 7.Kxh6=) studies in Averbakh's Comprehensive Chess Endings Vol. 3 ([source](https://chess.stackexchange.com/questions/883/how-do-you-win-with-a-queen-against-a-rook))

### `CHESS-061` — queen_vs_rook_perpetual_corridor (`PRIMARY`)
- **DON'T:** NEVER station the Queen on f1-f4 to cut off the f-file in K+Q vs K+R edge defenses when your King is exposed to lateral Rook checks
- **WHEN:** Playing K+Q vs K+R with the defender's King on g8/f8, Rook on the g-file, and the attacking King on the kingside
- **WHY:** With the Queen on f1-f4, the attacking King cannot cross the f-file and the Rook forces a perpetual check along the 7th rank (Rh7+-Rg7+-Rf7+), whereas placing the Queen on f5 wins because once the King reaches h6 the Rook loses the saving h7 check.
- **PROOF:** Y. Averbakh, Comprehensive Chess Endings Vol. 3 analysis contrasting Qf1-f4 perpetual check vs winning Qf5 against the g7 Rook ([source](https://chess.stackexchange.com/questions/883/how-do-you-win-with-a-queen-against-a-rook))

### `CHESS-063` — king_pawn_triangulation_zugzwang (`PRIMARY`)
- **DON'T:** NEVER step directly onto the critical attacking square in a King-and-Pawn endgame when your opponent draws if given the move back
- **WHEN:** Playing a mutual-timing King and Pawn endgame where the identical position is winning if the opponent is to move but drawn if you commit immediately
- **WHY:** Advancing immediately (e.g., 1...Kc4?) cedes the tempo the defender needs for a counter-break (2.e5=), whereas losing a tempo via King triangulation reaches the same square arrangement with the opponent to move and in zugzwang.
- **PROOF:** Yasser Seirawan vs Garry Kasparov (1983) after 47.f5 (FEN 8/8/5p2/p1k2P1p/Pp2P2P/3K4/8/8 b): 1...Kc4? 2.e5= vs winning triangulation 1...Kc6 2.Kc4 Kc7 3.Kd3 Kd7 4.Ke3 Kc6 5.Kd3 Kc5 ([source](https://chess.stackexchange.com/questions/28225/demystifying-seirawan-kasparov-1983-king-and-pawn-endgame))

### `CHESS-064` — stalemate_avoidance_bishop_screening (`PRIMARY`)
- **DON'T:** NEVER capture or blockade the defender's last mobile pawns when your Bishop and doubled pawns already seal the enemy King in a stalemate net
- **WHEN:** Playing a Bishop-and-pawns endgame where an immobile doubled pawn blocks the defender's King and the defender has limited pawn moves left
- **WHY:** Once the defender's remaining pawn moves (five on the a-file) run out, the game ends in stalemate unless the enemy King gets a legal move; White must keep the Bishop on a1-h8 to stop promotion while stepping the King onto the diagonal to blind the Bishop and let g7 fall without losing g6.
- **PROOF:** Josef Prokop (Prager Presse, 1924) endgame study (FEN 6k1/6P1/5BP1/p7/8/K7/p7/8 w): 1.Ka4 a1=Q+ 2.Bxa1= and 1.Kb2 a1=Q+ 2.Kxa1 a4= draw after 5 pawn moves ([source](https://chess.stackexchange.com/questions/24365/endgame-problem-how-to-avoid-stalemate-and-win))

### `CHESS-065` — pawn_underpromotion_stalemate (`PRIMARY`)
- **DON'T:** NEVER auto-promote a 7th-rank pawn to a Queen when the defending Rook can sacrifice itself with check to force stalemate
- **WHEN:** Promoting a pawn on the 8th rank against a Rook when the defending King is already boxed into a corner without legal squares
- **WHY:** Promoting to a Queen covers the diagonal needed for the Rook sacrifice (6...Rc4+!) to leave the enemy King stalemated upon capture (7.Qxc4=), whereas underpromoting to a Rook (6.c8=R!) leaves the King a legal escape after capture and wins.
- **PROOF:** Saavedra position (FEN 8/8/1KP5/3r4/8/8/8/k7 w): 6.c8=Q? Rc4+! 7.Qxc4= stalemate versus winning underpromotion 6.c8=R! Ra4 7.Kb3 ([source](https://chess.stackexchange.com/questions/730/why-would-one-promote-a-pawn-to-a-knight))

### `CHESS-066` — opening_underpromotion_tactic (`PRIMARY`)
- **DON'T:** NEVER capture the pinning dark-squared Bishop on b4 after playing e3? and allowing dxe3! in the Albin Countergambit
- **WHEN:** Playing White in the Albin Countergambit after 4.e3? Bb4+ 5.Bd2 dxe3! with the f2-pawn and e1-h4 diagonal vulnerable
- **WHY:** Taking on b4 walks into 6...exf2+ 7.Ke2, where Black avoids losing tempo by underpromoting with check (7...fxg1=N+!) and immediately follows with 8...Qh4+ and 9...Nc6 to win decisively.
- **PROOF:** Lasker Trap in Albin Countergambit: 1.d4 d5 2.c4 e5 3.dxe5 d4 4.e3? Bb4+ 5.Bd2 dxe3! 6.Bxb4?? exf2+ 7.Ke2 fxg1=N+! 8.Ke1 Qh4+ 9.Kd2 Nc6 ([source](https://chess.stackexchange.com/questions/730/why-would-one-promote-a-pawn-to-a-knight))

### `CHESS-068` — rook_vs_knight_fortress_draw (`PRIMARY`)
- **DON'T:** NEVER assume K+R vs K+N is a winning endgame when the defending King and Knight stand mutually protected with alternating waiting squares
- **WHEN:** Attacking with King and Rook against a King and Knight positioned side-by-side with safe knight oscillation squares
- **WHY:** When the defending King and Knight protect each other and the Knight can mark time between two safe squares (such as Na3 and Nb1, allowing ...Kb2), the attacking King cannot penetrate and the Rook alone cannot force mate or win the Knight.
- **PROOF:** K+R vs K+N theoretical draw in FEN 8/8/8/3n4/3k4/8/K7/R7 w and marking-time ...Na3/...Nb1 enabling ...Kb2 escape ([source](https://chess.stackexchange.com/questions/808/can-a-rook-win-against-a-knight-in-the-endgame))

### `CHESS-069` — rook_vs_knight_zugzwang_isolation (`PRIMARY`)
- **DON'T:** NEVER allow your Knight to lose contact with your King or run out of safe waiting squares on the rim in K+R vs K+N
- **WHEN:** Defending K+R vs K+N near the back rank or edge where the Knight's mobility is restricted by the Rook and enemy King
- **WHY:** Because a Knight cannot lose a tempo in place, once the Rook drives the King to the edge and denies alternating marking-time squares, a simple Rook waiting move (e.g., 1.Re2) puts the defender in zugzwang where every legal move drops the Knight or walks into mate in one.
- **PROOF:** K+R vs K+N winning line 1.Rc2+ Ke1 2.Ke3 Kd1 ... 9.Rxc1 in FEN 8/1n6/8/8/2R2K2/8/5k2/8 w and zugzwang waiting move 1.Re2 winning the Knight or mating in one ([source](https://chess.stackexchange.com/questions/808/can-a-rook-win-against-a-knight-in-the-endgame))

### `CHESS-070` — knnp_vs_kr_queen_stalemate_trap (`PRIMARY`)
- **DON'T:** NEVER promote a pawn to a Queen in K+N+N+P vs K+R when the enemy Rook can give check and attack the promoted square with a back-rank mate threat
- **WHEN:** Promoting on the 8th rank with two Knights against a Rook while your King sits on the back rank vulnerable to Rook checks
- **WHY:** After 1.b8=Q? Re2+ 2.Kd1 Rb2, capturing the Rook (3.Qxb2) stalemates Black, moving the Queen away without guarding b1 allows Rb1#, and trading Queen for Rook (3.Qb5+ Rxb5 4.Nxb5) reduces to the theoretically drawn K+2N vs K endgame; only 1.b8=R! avoids stalemate and wins.
- **PROOF:** KNNP-KR study (FEN 8/1P6/3N4/8/8/3k4/r7/4KN2 w): 1.b8=Q? Re2+ 2.Kd1 Rb2 fails to stalemate (3.Qxb2=) or drawn K+2N vs K (3.Qb5+ Rxb5 4.Nxb5) while 1.b8=R! wins ([source](https://chess.stackexchange.com/questions/20122/why-underpromote-in-this-knnp-kr-endgame))

### `CHESS-071` — knnp_vs_kr_promotion_timing (`PRIMARY`)
- **DON'T:** NEVER postpone pawn promotion or underpromote to a Knight or Bishop in K+N+N+P vs K+R against an active back-rank Rook
- **WHEN:** Playing K+N+N+P on the 7th rank vs K+R where the defender threatens to sacrifice the Rook for the pawn or attack along the 2nd rank
- **WHY:** Any non-pawn waiting move lets Black play ...Rb2 and sacrifice the Rook for the pawn (...Rxb7) to reach the drawn K+2N vs K endgame, while promoting to a Knight or Bishop allows 1...Re2+ 2.Kd1 Rb2, winning the newly promoted minor piece via the Rb1# mate threat.
- **PROOF:** KNNP-KR analysis (FEN 8/1P6/3N4/8/8/3k4/r7/4KN2 w): delaying allows ...Rb2 and ...Rxb7 (K+2N vs K draw), while b8=N or b8=B loses the promoted piece to 1...Re2+ 2.Kd1 Rb2 due to Rb1# ([source](https://chess.stackexchange.com/questions/20122/why-underpromote-in-this-knnp-kr-endgame))

### `CHESS-073` — queen_pawn_endgame_king_shelter (`PRIMARY`)
- **DON'T:** NEVER anchor your attacking King on the 8th rank to escort a pawn in Queen-and-Pawn vs Queen endgames like a Rook endgame
- **WHEN:** Trying to convert an extra g-pawn in a Queen-and-Pawn vs Queen endgame with the defending Queen active from behind
- **WHY:** Unlike Rook endgames where supporting the promotion square from the 8th rank works, keeping the attacking King on the 8th rank leaves it exposed to endless Queen checks; the winning plan requires placing the King on the same or adjacent rank/file as the defending King to gain check-shelter.
- **PROOF:** Mikhail Botvinnik (Half a Century of Chess) citing Botvinnik vs G. Ravinsky (1944) and Botvinnik vs Nikolay Minev (1954 Amsterdam Olympiad, 8/8/4Q3/k6K/8/6P1/8/q7 w) ([source](https://chess.stackexchange.com/questions/1218/chess-games-that-advanced-endgame-theory))

### `CHESS-074` — queen_pawn_endgame_defender_placement (`PRIMARY`)
- **DON'T:** NEVER follow older theoretical advice to post the defending King on a4 against an advancing g-pawn in Queen-and-Pawn vs Queen endgames
- **WHEN:** Defending Queen vs Queen and g-pawn on the queenside edge where the attacker's King seeks cross-check shelter
- **WHY:** Posting the defending King on a4 (as Minev did following Keres's analysis of Botvinnik-Ravinsky) gives the attacker's King easier alignment for check-sheltering geometry, whereas retreating the defending King into the corner square a1 maximizes perpetual-check resistance.
- **PROOF:** Botvinnik's post-adjournment analysis of Botvinnik vs Minev (1954) refuting Paul Keres's published recommendation of 61...Ka4 in favor of retreating to the a1 corner ([source](https://chess.stackexchange.com/questions/1218/chess-games-that-advanced-endgame-theory))

### `CHESS-075` — endgame_blockade_and_bishop_exchange (`PRIMARY`)
- **DON'T:** DO NOT omit trading off the opponent's f1 light-squared bishop with Bc4 when it is the sole defender of the h3 square.
- **WHEN:** In a double-rook-and-bishop endgame where White has pawns on g4 and h2 and threatens to play h2-h3.
- **WHY:** If Bc4 is skipped, White plays h2-h3 on the next turn, consolidating the light-square bind, preventing Rh3 from blockading h2, and killing Black's plan to create two connected central passed pawns.
- **PROOF:** Ivanchuk vs Anand (1992), 20...Bc4 endgame analysis: omitting 20...Bc4 allows h2-h3, locking down the light squares. ([source](https://chess.stackexchange.com/questions/27934/understanding-anands-bc4-move-vs-ivanchuk-1992))

### `CHESS-076` — endgame_tactical_pawn_defense (`PRIMARY`)
- **DON'T:** NEVER retreat the light-squared bishop from f1 to g2 to sidestep a forced bishop exchange on c4 when h2 is vulnerable.
- **WHEN:** After 20...Bc4 in a double-rook-and-bishop endgame where Black controls the open h-file and White's h2 pawn is unguarded against capture.
- **WHY:** Moving the bishop from f1 to g2 leaves the h2 pawn hanging immediately, turning a positional struggle over the light squares into direct material loss on the h-file.
- **PROOF:** Ivanchuk vs Anand (1992) critical variation: 21.Bg2 leaves h2 hanging, making the light-squared bishop trade on c4 unpreventable. ([source](https://chess.stackexchange.com/questions/27934/understanding-anands-bc4-move-vs-ivanchuk-1992))

### `CHESS-077` — endgame_tempo_and_rook_blockade (`PRIMARY`)
- **DON'T:** DO NOT rely on a slow preparatory rook move like Rg3 to enable h2-h3 once the f1 light-squared bishop is traded off.
- **WHEN:** After Black forces the light-squared bishop exchange on c4 and stands ready to occupy h3 with a rook on the open h-file.
- **WHY:** Preparing h2-h3 via Rg3 loses a critical tempo, allowing Black to land Rh3 first, permanently blockading the h2 pawn and tying White's rooks down to passive defense of both g4 and h2.
- **PROOF:** Ivanchuk vs Anand (1992) post-20...Bc4 analysis: Rg3 is too slow to prepare h3 against Black's immediate Rh3 blockade. ([source](https://chess.stackexchange.com/questions/27934/understanding-anands-bc4-move-vs-ivanchuk-1992))

### `CHESS-078` — endgame_pawn_liquidation_breaks (`PRIMARY`)
- **DON'T:** DO NOT assume advancing a weak kingside pawn like g4-g5 to trade it off neutralizes Black's connected central passed-pawn plan.
- **WHEN:** When White's rooks are tied down by a kingside bind and Black's king can step to e6 to support both d5 and f5 pawn breaks.
- **WHY:** Even after White trades the g4 pawn via g4-g5 to shed one liability, Black still executes Ke6 and d5 to trade off White's e4 pawn, achieving the decisive central passed-pawn breakthrough.
- **PROOF:** Ivanchuk vs Anand (1992): Ivanchuk pushed g5 to trade off the weak g-pawn, yet Anand still executed d5 to trade e4 and win. ([source](https://chess.stackexchange.com/questions/27934/understanding-anands-bc4-move-vs-ivanchuk-1992))

### `CHESS-079` — endgame_pawn_structure_dogma (`PRIMARY`)
- **DON'T:** DO NOT reflexively avoid trading your light-squared bishop despite holding doubled f-pawns and light-square holes in the center.
- **WHEN:** When the opponent's kingside pawns (g4 and h2) are vulnerable on the light squares and only their light-squared bishop guards the key blockade square h3.
- **WHY:** Clinging to static anti-hole dogma forfeits a concrete tactical-positional bind: exchanging the sole defender of h3 lets Rh3 paralyze White's rooks on g4/h2, buying time for Ke6, d5, and f5 to create connected central e- and f-passed pawns.
- **PROOF:** Ivanchuk vs Anand (1992): Anand played 20...Bc4 despite doubled f-pawns and light-square holes, converting the Rh3 bind into connected central passers. ([source](https://chess.stackexchange.com/questions/27934/understanding-anands-bc4-move-vs-ivanchuk-1992))

### `CHESS-082` — tactical_training_calibration (`PRIMARY`)
- **DON'T:** NEVER grind 45-minute ultra-hard tactical puzzles or mate-in-7 combinations as primary game preparation
- **WHEN:** When training around the ~1100 rating level for practical time controls or blitz chess
- **WHY:** Long 45-minute calculation puzzles do not transfer to real games or blitz because players never find mate-in-7 combinations over the board; improvement comes from compressing simple-tactic recognition from 5 seconds down to 0.1 seconds.
- **PROOF:** GM Ben Finegold ("How to Stop Blundering and Start Improving Your Chess Game") contrasting 45-minute puzzles and mate-in-7 combinations against drilling simple 5-second tactics down to Magnus Carlsen's 0.1-second recognition. ([source](https://www.youtube.com/watch?v=J4Gcl0YK034))

### `CHESS-083` — opening_study_retention (`PRIMARY`)
- **DON'T:** DO NOT review an opening theory course once and immediately go play expecting retention
- **WHEN:** When learning opening theory from reference courses such as Chessable for competitive play
- **WHY:** Single-pass exposure fails to build durable pattern recognition under game pressure; opening lines and ideas only stick when treated as an ongoing reference and reviewed repetitively over and over.
- **PROOF:** GM Ben Finegold ("How to Stop Blundering and Start Improving Your Chess Game") advising players to use Chessable opening theory courses as a repeated reference rather than viewing material once before playing. ([source](https://www.youtube.com/watch?v=J4Gcl0YK034))

### `CHESS-084` — study_modality_allocation (`PRIMARY`)
- **DON'T:** DO NOT substitute passive chess book reading for high-volume game play and post-game analysis
- **WHEN:** When trying to climb from ~1100 rating and eliminate frequent blunders
- **WHY:** Passive book reading is almost irrelevant to practical blunder reduction compared to playing hundreds of games against stronger opponents and repeatedly analyzing those games with an engine or coach.
- **PROOF:** GM Ben Finegold ("How to Stop Blundering and Start Improving Your Chess Game") stating to ~1100-rated players that reading books is almost irrelevant compared to playing hundreds of games and analyzing them. ([source](https://www.youtube.com/watch?v=J4Gcl0YK034))

### `CHESS-085` — post_game_review_loop (`PRIMARY`)
- **DON'T:** NEVER inspect an engine or coach analysis of your game once without re-studying the ideas repeatedly
- **WHEN:** When reviewing completed games with a free chess engine or coach to build tactical and positional memory
- **WHY:** A single pass through post-game analysis fades before your next match; you must review your own games repeatedly until the core ideas are memorized and actively applied in subsequent games.
- **PROOF:** GM Ben Finegold ("How to Stop Blundering and Start Improving Your Chess Game") emphasizing that you must look at your own games over and over until you remember the ideas and use that accumulated knowledge in your next games. ([source](https://www.youtube.com/watch?v=J4Gcl0YK034))

### `CHESS-086` — coaching_selection_risk (`PRIMARY`)
- **DON'T:** DO NOT take lessons from a weak or unqualified chess coach instead of using a free engine
- **WHEN:** When seeking post-game analysis and improvement guidance around the ~1100 rating level
- **WHY:** Coaches who are not strong at chess actively harm your play with bad advice and irrelevant ultra-hard showpiece puzzles, whereas a free chess engine provides accurate, zero-cost game analysis.
- **PROOF:** GM Ben Finegold ("How to Stop Blundering and Start Improving Your Chess Game") warning that 99% of chess coaching is nonsense, many coaches are not good at chess, taking lessons with a bad coach hurts your chess, and free engines are better and cheaper. ([source](https://www.youtube.com/watch?v=J4Gcl0YK034))

### `CHESS-087` — matchmaking_opponent_selection (`PRIMARY`)
- **DON'T:** DO NOT play your hundreds of practice games exclusively against weaker or equal-rated opponents
- **WHEN:** When logging high-volume practice games to break out of the ~1100 rating bracket
- **WHY:** Weaker opponents fail to exploit your tactical oversights and king-safety lapses, depriving you of the punishing losses needed to expose and analyze your real blunders.
- **PROOF:** GM Ben Finegold ("How to Stop Blundering and Start Improving Your Chess Game") instructing ~1100 players to play hundreds and hundreds of games while specifically trying to play people who are better than them. ([source](https://www.youtube.com/watch?v=J4Gcl0YK034))

### `CHESS-088` — tactical_geometry_board_sight (`PRIMARY`)
- **DON'T:** NEVER leave your king exposed while an undefended rook sits on an intersecting open diagonal
- **WHEN:** When developing minor pieces or maneuvering in open positions such as Wing Gambit lines
- **WHY:** Intersecting open lines between an exposed king and an undefended rook create an immediate tactical geometry for a Queen check-fork (e.g., Qe5+), losing the rook cleanly on the spot.
- **PROOF:** IM Kamran Shirazi vs. IM Jack Peters (c. 1983–1985 Wing Gambit) where Shirazi resigned after hanging a rook to this intersecting-line geometry, alongside GM Ben Finegold's Qe5+ check-taking-rook example. ([source](https://www.youtube.com/watch?v=SbF1bRwxIWY))

### `CHESS-092` — king_safety_awareness (`PRIMARY`)
- **DON'T:** DO NOT play moves that expose your king while assuming the position is fine because no capture occurred
- **WHEN:** When pushing pawns or moving defenders away from your king in the opening or middlegame
- **WHY:** Lack of board sight makes players unaware they weakened their king at the moment they play the move, leaving open diagonals that intersect with undefended pieces for decisive opponent checks.
- **PROOF:** GM Ben Finegold ("The Reason People Don't Get Better At Chess") describing students who lack board sight, weaken their king without knowing the move is bad at the moment they play it, and get shocked by immediate tactical punishment like Qe5+. ([source](https://www.youtube.com/watch?v=SbF1bRwxIWY))

### `CHESS-093` — chess_tactical_calculation_threat_scanning (`PRIMARY`)
- **DON'T:** DO NOT calculate only your own intended moves without scanning your opponent's immediate winning responses before moving.
- **WHEN:** During any live chess game when evaluating a candidate move, especially at club or sub-1500 rating levels.
- **WHY:** Focusing exclusively on your own plan blinds you to one-move tactical refutations, causing you to walk directly into forced material losses that end the game regardless of your strategic ideas.
- **PROOF:** GM Ben Finegold (GMBenjaminFinegold, "The Reason People Don't Get Better At Chess") explaining why low-rated players hang pieces every game: they think only about their own moves and never see when the opponent has a winning reply. ([source](https://www.youtube.com/watch?v=SbF1bRwxIWY))

### `CHESS-094` — chess_king_safety_tactical_geometry (`PRIMARY`)
- **DON'T:** NEVER weaken your king's shelter while leaving a rook undefended on an open diagonal that intersects the king's open lines.
- **WHEN:** In the opening or middlegame whenever you push pawns near your king or place a rook on an unguarded square along an open diagonal.
- **WHY:** The intersection of an exposed king and an undefended rook on an open diagonal creates an immediate double-attack target—such as Qe5+ checking the king and capturing the rook on the next move.
- **PROOF:** GM Ben Finegold (GMBenjaminFinegold) citing players who unconsciously weaken their king while leaving a rook on an open diagonal, allowing the opponent to play Qe5+ check and take the rook at the intersecting line. ([source](https://www.youtube.com/watch?v=SbF1bRwxIWY))

### `CHESS-095` — chess_postgame_tactical_remediation (`PRIMARY`)
- **DON'T:** DO NOT move past a missed tactic or blunder after a game without memorizing the exact pattern so you stop repeating it.
- **WHEN:** During post-game review after losing material to a tactical motif you failed to spot, particularly for players plateaued between 500 and 1500.
- **WHY:** Simply finishing the game without locking the tactical pattern into memory guarantees you will fall into the exact same blunder in future games—and fail to weaponize it against opponents—locking you at 500–1500 indefinitely.
- **PROOF:** GM Ben Finegold (GMBenjaminFinegold) stating that players stuck between 500 and 1500 their whole life fail to remember missed tactics after blundering, so they commit the exact same tactical blunder every game. ([source](https://www.youtube.com/watch?v=SbF1bRwxIWY))

### `CHESS-098` — chess_opening_tactical_vigilance (`PRIMARY`)
- **DON'T:** DO NOT relax tactical blunder checks simply because you are in a well-known early opening tabiya where you play familiar moves.
- **WHEN:** During early opening theory lines such as the Sicilian Wing Gambit (around Bb2 or Nf3) even for titled or experienced players.
- **WHY:** Autopilot execution in familiar opening positions lets a single oversight slip through, resulting in an immediate uncompensated rook hang and forced resignation before the real game even starts.
- **PROOF:** GM Ben Finegold (GMBenjaminFinegold) citing IM Kamran Shirazi vs. IM Jack Peters in a well-known ~1983 Wing Gambit position (Bb2 / Nf3), where Shirazi immediately hung a rook early and had to resign. ([source](https://www.youtube.com/watch?v=SbF1bRwxIWY))

### `CHESS-009` — Chess Endgames & Combinatorial Game Theory (`ENCYC`)
- **DON'T:** NEVER enter a reciprocal zugzwang configuration on the side compelled to move in king-and-pawn or elementary endgames where passing is prohibited.
- **WHEN:** Turn-based chess endgames (especially king-and-pawn endgames and elementary checkmates such as rook and king against a lone king) where passing the turn is illegal.
- **WHY:** Because chess forces the player on move to execute a legal move, every legal move in a zugzwang position worsens the position—and in combinatorial game theory terms, directly flips the game outcome from a win to a loss.
- **PROOF:** John Nunn's endgame analysis of reciprocal zugzwang; Alessandro Salvio's 1604 endgame study and 9th-century shatranj studies (formalized in 1858 German literature and Emanuel Lasker's 1905 usage). ([source](https://en.wikipedia.org/wiki/Zugzwang))

### `CHESS-010` — clock_management (`ENCYC`)
- **DON'T:** NEVER let your clock burn down to only a few seconds when approaching the final move of a time control (commonly move 40).
- **WHEN:** Time-controlled chess games entering Zeitnot (time trouble) with only seconds remaining immediately before the time-control move threshold (often move 40).
- **WHY:** Being forced to select moves in a few seconds eliminates calculation time and tactical verification, sharply raising blunder probability on the time-control move and causing otherwise avoidable game losses.
- **PROOF:** Empirical tournament Zeitnot losses concentrated on the final move before move-40 time-control increments. ([source](https://en.wikipedia.org/wiki/Time_trouble))

### `CHESS-011` — Esports & Competitive Behavior (`ENCYC`)
- **DON'T:** DO NOT remain playing unchecked in a competitive esports match once anger causes loss of emotional control.
- **WHEN:** Competitive esports matches where acute frustration or anger impairs composure.
- **WHY:** Esports tilt causes loss of control due to anger, degrading play into suboptimal aggression and escalating to "ragequits"—abruptly quitting the match, powering off the device, or smashing hardware such as monitors or controllers.
- **PROOF:** Competitive esports behavioral pattern of tilt escalating to match-forfeiting "ragequits" and destroyed monitors or controllers. ([source](https://en.wikipedia.org/wiki/Tilt_%28poker%29))

### `CHESS-012` — Poker & Competitive Psychology (`ENCYC`)
- **DON'T:** NEVER continue playing elevated-aggression lines in poker while experiencing emotional frustration, animosity, or post-bad-luck "steam" (tilt).
- **WHEN:** Live or online poker sessions triggered by bad luck, frustration, or animosity against other players.
- **WHY:** Tilt induces mental and emotional confusion that shifts decision-making into a suboptimal, overly aggressive strategy, bleeding expected value to observant opponents.
- **PROOF:** Documented poker failure mode ("tilt" / "steam", named after pinball machines flashing "TILT" and freezing flippers) routinely exploited by opponents. ([source](https://en.wikipedia.org/wiki/Tilt_%28poker%29))

## Tier B — Behavioral, Cognitive & Social Mechanics (32)

### `CHESS-032` — opening_otb_defensive_complexity (`PRIMARY`)
- **DON'T:** DO NOT play into the Fried Liver Attack (5...Nxd5 6.Nxf7!? Kxf7 7.Qf3+ Ke6 8.Nc3) over the board assuming theoretical advantage guarantees an easy hold.
- **WHEN:** Playing Black in practical over-the-board games after 1.e4 e5 2.Nf3 Nc6 3.Bc4 Nf6 4.Ng5 d5 5.exd5 Nxd5 without memorized defensive precision.
- **WHY:** White sacrifices a knight on f7 to drag Black's king out to e6 on move 7; although Black retains a slight theoretical advantage with perfect play, exact defense over the board is extremely difficult and White wins the sacrificed material back in most practical lines.
- **PROOF:** Fried Liver Attack line 1.e4 e5 2.Nf3 Nc6 3.Bc4 Nf6 4.Ng5 d5 5.exd5 Nxd5 6.Nxf7!? Kxf7 7.Qf3+ Ke6 8.Nc3 practical OTB defense asymmetry ([source](https://chess.stackexchange.com/questions/75/what-are-examples-of-very-aggressive-openings))

### `CHESS-035` — post_game_engine_premature_use (`PRIMARY`)
- **DON'T:** DO NOT turn on a chess engine at the beginning of post-game analysis before recording your in-game variations and completing manual board review.
- **WHEN:** Analyzing a completed slow or tournament game to diagnose calculation errors, positional misjudgments, and piece-placement flaws.
- **WHY:** Running an engine first reveals what the objectively best move was without exposing why you missed it or reconstructing the unplayed candidate lines you actually evaluated over the board, preventing you from diagnosing and correcting flaws in your human thought process.
- **PROOF:** Manual-first post-game analysis protocol (>=30 min slow-game hand review before engine pass and stronger-player explanation of why moves work) ([source](https://chess.stackexchange.com/questions/188/how-do-i-analyze-my-game-after-playing))

### `CHESS-041` — middlegame_calculation_without_heuristics (`PRIMARY`)
- **DON'T:** DO NOT play complex chess middlegames relying exclusively on brute-force calculation and tactical shots without positional heuristic guidance.
- **WHEN:** Navigating middlegame positions where immediate forced tactics do not settle the game and branching factor exceeds concrete calculation depth.
- **WHY:** The space of possible middlegame move sequences is too vast for pure calculation—even chess engines require built-in positional evaluation—so treating tactics as an end in themselves rather than a tool guided by positional imbalances causes aimless play and incoherent positions.
- **PROOF:** Vladimir Kramnik on Smyslov/Karpov gradual positional pressure + Jeremy Silman's 'How to Reassess Your Chess' imbalance framework ([source](https://chess.stackexchange.com/questions/1103/how-do-i-learn-to-understand-the-middlegame))

### `CHESS-042` — no_increment_blitz_flagging (`PRIMARY`)
- **DON'T:** DO NOT accept or enter blitz games with zero time increment if you expect games to be decided by board merits rather than repeated-check clock flagging.
- **WHEN:** Selecting time controls or accepting challenges in online or OTB blitz games with no increment or delay.
- **WHY:** In zero-increment time controls, flagging is an accepted, rule-legal mechanic of the format; an opponent in a losing or barren endgame can legally give repeated checks solely to waste your remaining clock and convert a board loss into a win on time.
- **PROOF:** Zero-increment blitz endgame flagging mechanic (repeated checks to exhaust opponent clock) ([source](https://chess.stackexchange.com/questions/26828/is-it-sportsmanlike-to-waste-opponents-time-by-giving-check-at-the-end-of-the-g))

### `CHESS-048` — cognitive_validation_methodology (`PRIMARY`)
- **DON'T:** NEVER claim synthetic emotion-chain chess engines accurately model human psychology without conducting explicit human-subject validation.
- **WHEN:** Evaluating or publishing psychologically inspired chess agents whose move probabilities are reshaped by heuristic signal chains.
- **WHY:** An audio-style signal chain (noise gate, compressor, EQ, limiter) produces monotonic agreement gradients independent of the underlying network, so observing score drops against another bot proves only mechanical sensitivity, not ecological fidelity to human cognition.
- **PROOF:** Ailed: A Psyche-Driven Chess Engine with Dynamic Emotional Modulation (arXiv:2603.05352v1): the study explicitly discloses that its 12,414-game Maia2-1100 experiments contain zero human-subject validation despite patterns resembling tilt and overconfidence. ([source](http://arxiv.org/abs/2603.05352v1))

### `CHESS-059` — tournament_etiquette_and_rules (`PRIMARY`)
- **DON'T:** NEVER ask or pressure an opponent to resign during an over-the-board tournament game, regardless of how lost the endgame is
- **WHEN:** Playing an over-the-board chess game when the opponent continues playing a theoretically lost endgame
- **WHY:** Over-the-board tournament rules treat asking an opponent to resign as disturbing the opponent and strictly prohibit it, whereas online players can mute chat; initiating resignation demands risks penalties or arbitration intervention.
- **PROOF:** Over-the-board prohibition cited in Viktor Korchnoi's Olympiad "Do you speak English? ... Then please resign" incident ([source](https://chess.stackexchange.com/questions/25280/is-it-rude-to-ask-my-opponent-to-resign-an-online-game-when-they-have-a-lost-end))

### `CHESS-080` — opening_theory_retention_and_prep (`PRIMARY`)
- **DON'T:** DO NOT memorize sharp opening theory lines cold upfront before playing tournament games in those openings.
- **WHEN:** When learning highly theoretical openings (such as King's Gambit, Alekhine's Defence, or Grunfeld) at intermediate tournament strength.
- **WHY:** Rote pre-game memorization of unplayed variations yields poor long-term retention and minimal over-the-board hit rate; playing the opening in live tournament games first and looking up books and GM games afterward anchors theory to actual deviations, traps, and out-of-book plans.
- **PROOF:** 2150 USCF practitioner postmortem on chess.SE: memorizing theory straight up fails retention vs post-game lookup and annotation of played tournament lines. ([source](https://chess.stackexchange.com/questions/1702/systematic-approach-to-learning-opening-endgame-theory))

### `CHESS-081` — opening_depth_quota_fallacy (`PRIMARY`)
- **DON'T:** DO NOT judge opening-theory preparedness by targeting an arbitrary fixed number of memorized moves.
- **WHEN:** When evaluating how much theory to study for complex tournament openings where opponents deviate unpredictably.
- **WHY:** A fixed move-depth quota wastes study bandwidth on lines unlikely to occur while failing to verify the two actual practical thresholds: avoiding immediate opening traps and knowing the general positional plan once out of book.
- **PROOF:** 2150 USCF tournament player benchmark on chess.SE: no fixed move count defines sufficient theory, only trap avoidance and out-of-book positional orientation. ([source](https://chess.stackexchange.com/questions/1702/systematic-approach-to-learning-opening-endgame-theory))

### `CHESS-089` — candidate_move_calculation (`PRIMARY`)
- **DON'T:** NEVER calculate only your own candidate plans without checking whether your opponent has a winning reply
- **WHEN:** Before playing any move in a live game, especially when pieces are loose or the king is exposed
- **WHY:** Egocentric tunnel vision on your own plans blinds you to forcing opponent responses such as checks and forks, causing players to repeatedly hang material and feel surprised when hit by Qe5+.
- **PROOF:** GM Ben Finegold ("The Reason People Don't Get Better At Chess") explaining that low-rated players hang pieces every game because they only think about their own moves rather than noticing when their opponent has a winning move. ([source](https://www.youtube.com/watch?v=SbF1bRwxIWY))

### `CHESS-090` — blunder_loop_remediation (`PRIMARY`)
- **DON'T:** DO NOT start the next game after missing a tactic without memorizing that pattern to stop repeating it
- **WHEN:** Immediately after blundering or falling for a tactical motif in the 500 to 1500 rating band
- **WHY:** Failing to remember the missed tactic and turn it into a weapon against future opponents guarantees you will commit the exact same blunder every game and remain stuck between 500 and 1500.
- **PROOF:** GM Ben Finegold ("The Reason People Don't Get Better At Chess") diagnosing why players stay rated 500–1500 their entire life: they fail to remember missed tactics, stop blundering them, and inflict them on others. ([source](https://www.youtube.com/watch?v=SbF1bRwxIWY))

### `CHESS-091` — emotional_risk_discipline (`PRIMARY`)
- **DON'T:** DO NOT play intentionally crazy or unsound sacrifices just for an adrenaline rush and cheap swindles
- **WHEN:** During competitive or rating-climb games in the 500 to 1500 rating bracket
- **WHY:** Chasing an adrenaline rush by sacrificing material recklessly reinforces poor board sight and substitutes hope-chess swindles for blunder elimination, keeping players trapped between 500 and 1500.
- **PROOF:** GM Ben Finegold ("The Reason People Don't Get Better At Chess") calling out players stuck in the 500–1500 bracket who play crazy on purpose and sacrifice material chasing an adrenaline rush to win. ([source](https://www.youtube.com/watch?v=SbF1bRwxIWY))

### `CHESS-096` — chess_practical_decision_making_discipline (`PRIMARY`)
- **DON'T:** DO NOT intentionally play "crazy" speculative piece sacrifices just to chase an adrenaline rush or avoid grinding a dry endgame.
- **WHEN:** In competitive or training games when tempted to give away material on vague "compensation" instead of playing a sound, patient endgame.
- **WHY:** Purposely giving pieces away for illusory compensation or flashy two-piece-sac thrills trains unsound habits that collapse against accurate defense, while leaving your endgame and blunder-prevention fundamentals undeveloped.
- **PROOF:** GM Ben Finegold (GMBenjaminFinegold) identifying deliberate "crazy" play—sacrificing two pieces for an adrenaline rush and claiming vague compensation rather than patiently playing endgames—as a primary reason weaker players never improve. ([source](https://www.youtube.com/watch?v=SbF1bRwxIWY))

### `CHESS-097` — chess_coaching_and_study_prioritization (`PRIMARY`)
- **DON'T:** NEVER prioritize studying opening theory, positional strategy, or slight-advantage evaluation while you are still hanging queens and pieces.
- **WHEN:** When structuring chess coaching or self-study for developing players who regularly blunder full pieces or queens.
- **WHY:** Positional nuances, opening preparation, and slight-advantage concepts have zero causal impact on the game outcome when basic one-move blunders instantly swing a queen or rook; coaching strategy prematurely wastes effort on irrelevant details.
- **PROOF:** GM Ben Finegold (GMBenjaminFinegold) critiquing chess coaches who teach strategy, opening knowledge, and slight advantages to students who still hang their queen every move, calling those lessons irrelevant at lower levels. ([source](https://www.youtube.com/watch?v=SbF1bRwxIWY))

### `CHESS-013` — Chess Endgame Composition & Analysis (`ENCYC`)
- **DON'T:** DO NOT prune candidate winning or drawing lines using a fixed move-count horizon when solving a composed chess endgame study.
- **WHEN:** Analyzing a composed chess endgame study, as distinct from direct-mate problems ("mate in 2") or middlegame tactical puzzles from actual games.
- **WHY:** Endgame studies impose no limit on the number of moves allowed to achieve the win or draw, so cutting calculation at a fixed move cap misses the essentially unique continuation required to reach the game's end or an obvious outcome.
- **PROOF:** Standard compositional distinction between unbounded chess endgame studies (unique winning/drawing path against any defense) and fixed-depth direct mate problems (e.g., "mate in 2"). ([source](https://en.wikipedia.org/wiki/Endgame_study))

### `CHESS-014` — Chess Endgames (`ENCYC`)
- **DON'T:** DO NOT assume repeating a king position in a king-and-pawn endgame preserves the side to move when the opposing king controls three adjacent triangle squares against your two.
- **WHEN:** King-and-pawn endgames (and select other endgames or middlegames) where one king can maneuver across three adjacent squares in a triangle while the opposing king only has two corresponding squares.
- **WHY:** The king with three squares uses three moves to return to its starting square while maintaining the basic position; because the two-square king cannot match the three-move cycle, the triangulating side loses one tempo and reaches the identical position with the opponent forced to move in zugzwang.
- **PROOF:** Classical chess endgame triangulation ("losing a tempo" / "losing a move") used in king-and-pawn endgames and applicable middlegames. ([source](https://en.wikipedia.org/wiki/Triangulation_%28chess%29))

### `CHESS-015` — Chess Material & Positional Evaluation (`ENCYC`)
- **DON'T:** DO NOT surrender a rook for a minor piece (bishop or knight) across consecutive or non-consecutive captures without concrete compensation.
- **WHEN:** Chess tactical sequences—whether on consecutive moves or separated across non-consecutive moves—resulting in losing a rook for a bishop or knight.
- **WHY:** Because a rook is usually more valuable than a minor piece, ending up down "the exchange" (distinct from an even piece exchange or the bishop-vs-knight minor exchange) imposes a lasting material disadvantage unless offset by a purposeful exchange sacrifice.
- **PROOF:** Standard chess material valuation of "the exchange" (rook vs. minor piece) and the deliberate exception of an intentional exchange sacrifice. ([source](https://en.wikipedia.org/wiki/The_exchange_%28chess%29))

### `CHESS-016` — Chess Positional Play & Prophylaxis (`ENCYC`)
- **DON'T:** DO NOT leave the king on the c-file after castling queenside when an unmoved a-pawn requires protection against queenside counterplay.
- **WHEN:** Chess positions immediately following queenside castling with an unmoved a-pawn where the opponent can generate queenside or diagonal pressure.
- **WHY:** Omitting the prophylactic king transfer Kb1/Kb8 leaves the unmoved a-pawn undefended by the king and fails to restrict the opponent's tactical and positional counter-chances on the queenside.
- **PROOF:** Classical prophylactic maneuver Kb1/Kb8 after queenside castling practiced by Aron Nimzowitsch, Tigran Petrosian, Anatoly Karpov, Mikhail Tal, and Garry Kasparov. ([source](https://en.wikipedia.org/wiki/Prophylaxis_%28chess%29))

### `CHESS-017` — Chess Positional Play & Prophylaxis (`ENCYC`)
- **DON'T:** DO NOT omit a prophylactic rook-pawn advance (a6 or h6) near a castled king when back-rank checkmates or piece pins threaten.
- **WHEN:** Castled kingside or queenside chess positions where the king lacks an escape square against back-rank threats or where an opposing piece can establish a pin.
- **WHY:** Failing to advance the rook pawn denies the castled king essential luft and leaves the pinning square uncontested, allowing the opponent to execute double-edged or aggressive tactical lines.
- **PROOF:** Standard opening and middlegame prophylactic pawn advances (a6/h6) documented in positional play by Aron Nimzowitsch, Tigran Petrosian, and Anatoly Karpov. ([source](https://en.wikipedia.org/wiki/Prophylaxis_%28chess%29))

### `CHESS-018` — Chess Tactics (`ENCYC`)
- **DON'T:** DO NOT play an expected recapture automatically without first checking for an intermediate threat (zwischenzug) or in-between check (zwischenschach).
- **WHEN:** Forcing capture or exchange sequences in chess where either side has an unaddressed high-initiative threat or check available before completing the expected recapture.
- **WHY:** Instead of immediately recapturing, the opponent interposes an intermediate move posing an immediate threat (or check) that must be answered first, altering the sequence to gain material or prevent a strong continuation before the original recapture occurs.
- **PROOF:** Master games Lichtenhein–Morphy (New York 1857), Rosenthal–De Vere (Paris 1867), and Tartakower–José Raúl Capablanca (New York 1924), codified by Fred Reinfeld and Irving Chernev in Chess Strategy and Tactics (1933). ([source](https://en.wikipedia.org/wiki/Zwischenzug))

### `CHESS-019` — endgame_theory (`ENCYC`)
- **DON'T:** NEVER step into direct opposition (two squares apart on the same rank or file) as the player forced to make the next move in a king-and-pawn endgame.
- **WHEN:** King-and-pawn endgames where both kings stand directly opposite each other two squares apart on the same rank or file.
- **WHY:** Because chess rules forbid kings from moving adjacent to one another, the two kings create a mutual blockade; the side to move enters zugzwang and must step aside, yielding access to critical squares to the opponent's king.
- **PROOF:** King-and-pawn endgame direct opposition zugzwang, where the side to move must vacate key squares because kings cannot step adjacent. ([source](https://en.wikipedia.org/wiki/Opposition_%28chess%29))

### `CHESS-020` — positional_tempo (`ENCYC`)
- **DON'T:** NEVER spend two moves to transfer a piece to a square reachable in one move (such as `Rh1–h5–h8` instead of `Rh1–h8`) unless the intermediate square poses a forcing threat.
- **WHEN:** Piece maneuvers where a target square is unobstructed in one ply and the intermediate stop generates no threat requiring an opponent's response.
- **WHY:** Taking two plies to accomplish a one-ply relocation forfeits an entire tempo (half-move), giving the opponent an uncontested free turn to advance their own plan without extracting any positional concession.
- **PROOF:** Chess tempo loss example (`Rh1–h5–h8` vs single-move `Rh1–h8`) wasting a full half-move when no threat is created on `h5`. ([source](https://en.wikipedia.org/wiki/Tempo_%28chess%29))

### `CHESS-021` — tactical_calculation (`ENCYC`)
- **DON'T:** NEVER commit to a candidate move without first checking all of the opponent's forcing replies—specifically checks, captures, and threats.
- **WHEN:** Any turn in a chess game, particularly among amateur/novice players or under time pressure or overconfidence.
- **WHY:** Skipping forcing-move enumeration leaves immediate tactical refutations unseen, allowing the opponent to execute a check, capture, or threat on the very next ply that wins material or delivers checkmate (`??`).
- **PROOF:** Grandmaster and amateur chess annotation consensus linking `??` tactical blunders to failing to scan opponent checks, captures, and threats. ([source](https://en.wikipedia.org/wiki/Blunder_%28chess%29))

### `CHESS-022` — tactical_calculation (`ENCYC`)
- **DON'T:** NEVER allow a critical defensive piece—especially an overworked defender—to be lured off its guarded square, rank, or file by an unforced capture or gambit decoy.
- **WHEN:** A single defending piece guards a critical square, rank, or file protecting the king or a valuable piece while the attacker offers a capture, sacrifice, or gambit off that line.
- **WHY:** Moving the defender to capture the decoy or answer the side threat vacates its defensive post; if the piece is already overworked, abandoning its primary assignment causes the remaining defense to collapse immediately.
- **PROOF:** Chess deflection combinations and decoy gambits that pull a key or overworked defender off the square, rank, or file protecting the king or a high-value piece. ([source](https://en.wikipedia.org/wiki/Deflection_%28chess%29))

### `CHESS-023` — tactical_calculation (`ENCYC`)
- **DON'T:** NEVER leave a king or high-value piece positioned behind an opponent's movable masking piece along an open rank, file, or diagonal without an immediate tempo-buying counter-threat.
- **WHEN:** An opponent's piece sits between an enemy line-attacker and your king or valuable target, able to move off the line while making an independent threat or check.
- **WHY:** Vacating the line reveals a direct attack while the moving piece simultaneously creates a second threat (or discovered check); the defender cannot parry two independent threats in one move unless an attacked piece escapes while capturing the other attacker or posing a higher-priority counter-threat.
- **PROOF:** Chess discovered attack and discovered check tactic, where moving a front piece reveals a line attack while creating a simultaneous second threat. ([source](https://en.wikipedia.org/wiki/Discovered_attack))

### `CHESS-024` — tactical_calculation (`ENCYC`)
- **DON'T:** NEVER place two valuable pieces—or the king alongside a second valuable piece—on squares simultaneously reachable by a single enemy piece's attack geometry.
- **WHEN:** Two or more enemy-attackable targets share a single attacker's strike geometry (such as a knight fork or pawn fork), particularly when one target is the king.
- **WHY:** A single move attacks both targets concurrently; the defender can typically move or protect only one piece per turn, and when the fork includes a check, legal check-evasion rules force answering the check first, surrendering the other piece.
- **PROOF:** Chess fork tactic, especially king-check forks where legal check-evasion priority forces loss of the second forked piece. ([source](https://en.wikipedia.org/wiki/Fork_%28chess%29))

### `CHESS-025` — tactical_calculation (`ENCYC`)
- **DON'T:** NEVER rely on a single defending piece to cover two independent defensive assignments simultaneously.
- **WHEN:** One defending piece is solely responsible for guarding two separate pieces, squares, or mating threats at the same time.
- **WHY:** When the attacker strikes or threatens the second assignment, the overloaded piece cannot fulfill the new defensive task without physically vacating or relinquishing control of its original assignment, leaving the first target undefended.
- **PROOF:** Chess overloading (overworking) tactic, where adding a second defensive task forces a piece to abandon its original protection. ([source](https://en.wikipedia.org/wiki/Overloading_%28chess%29))

### `CHESS-026` — tactical_calculation (`ENCYC`)
- **DON'T:** NEVER align a lower-value piece directly in front of a higher-value piece or the king along a rank, file, or diagonal exposed to an enemy bishop, rook, or queen.
- **WHEN:** Two friendly pieces sit on the same rank, file, or diagonal with the less valuable piece closer to an opposing sliding piece (bishop, rook, or queen) and the more valuable piece behind it.
- **WHY:** Moving the front piece off the line exposes the higher-value rear piece to capture—or illegal check exposure if the rear piece is the king—immobilizing the pinned piece and neutralizing its defensive reach.
- **PROOF:** Chess pin tactic restricting a front defender along horizontal, vertical, or diagonal lines of sliding pieces (bishop, rook, queen). ([source](https://en.wikipedia.org/wiki/Pin_%28chess%29))

### `CHESS-027` — tactical_checkmates (`ENCYC`)
- **DON'T:** NEVER leave a castled or back-rank king trapped behind unmoved second-rank pawns without an escape square or back-rank defense when an opponent's rook or queen can reach the back rank.
- **WHEN:** A king sits on its back rank with all adjacent second-rank squares occupied by friendly pieces (typically pawns) and an enemy rook or queen has access to the back rank.
- **WHY:** The enemy rook or queen delivers check along the back rank; because friendly pawns or pieces physically block every upward escape square and no defender interposes or captures the checking piece, the king has zero legal moves and is checkmated.
- **PROOF:** Back-rank (corridor) checkmate pattern where a rook or queen mates a king blocked on its back rank by friendly second-rank pieces. ([source](https://en.wikipedia.org/wiki/Back-rank_checkmate))

### `CHESS-028` — tactical_checkmates (`ENCYC`)
- **DON'T:** NEVER push both the f- and g-pawns prematurely in the opening (such as `1. f3 e6 2. g4??`) before securing the kingside diagonal to the uncastled king.
- **WHEN:** Moves 1–3 of the opening when the e1–h4 (or e8–h5) diagonal is unobstructed and both f- and g-pawns are advanced.
- **WHY:** Advancing both kingside flank pawns opens the diagonal directly to the uncastled king with zero pawn cover or interposing defenders; Black's queen lands on `h4` (`2...Qh4#`) for the fastest possible two-move checkmate (or White's queen mates in three moves analogously).
- **PROOF:** Fool's mate (`1. f3 e6 2. g4?? Qh4#`) and historical miniature games exploiting premature opening f- and g-pawn advances. ([source](https://en.wikipedia.org/wiki/Fool%27s_mate))

### `CHESS-029` — tactical_checkmates (`ENCYC`)
- **DON'T:** NEVER play `...Nf6??` to chase an early `Qh5` while an enemy `Bc4` already targets `f7` (Scholar's mate setup) without first defending `f7`.
- **WHEN:** Opening sequence where White pairs `Qh5` and `Bc4` (or Black mirrors against `f2`) converging on `f7`, which is defended solely by the king.
- **WHY:** Playing `...Nf6??` attacks the queen on `h5` without blocking the `c4–f7` diagonal or adding a defender to `f7`, allowing `Qxf7#` where the queen is protected by the bishop on `c4` and delivers immediate four-move checkmate.
- **PROOF:** Scholar's mate four-move checkmate (`1. e4 e5 2. Qh5 Nc6 3. Bc4 Nf6?? 4. Qxf7#`). ([source](https://en.wikipedia.org/wiki/Scholar%27s_mate))

### `CHESS-030` — tactical_checkmates (`ENCYC`)
- **DON'T:** DO NOT launch a premature `Qh5` plus `Bc4` Scholar's mate attack against an opponent capable of basic `f7` defense.
- **WHEN:** Early opening (`1. e4 e5 2. Qh5` / `2. Bc4`) against non-beginner opposition who defend `f7` accurately.
- **WHY:** Parrying the single-square `f7` threat is straightforward, leaving the attacker's prematurely developed queen exposed to tempo-gaining attacks while normal minor-piece development lags behind, worsening the attacker's overall position.
- **PROOF:** Scholar's mate opening refutation principle: once the simple `f7` threat is parried, the early queen exposure leaves the attacker's position worse. ([source](https://en.wikipedia.org/wiki/Scholar%27s_mate))

### `CHESS-031` — tactical_checkmates (`ENCYC`)
- **DON'T:** NEVER leave a cornered kingside-castled king completely surrounded on `h8` (or `h1`) by its own rook on `g8` (`g1`) and pawns on `g7` and `h7` (`g2`, `h2`) when an enemy knight can reach `f7` (`f2`).
- **WHEN:** Kingside castled corner structure (`Kh8`, `Rg8`, `g7`, `h7` or White `Kh1`, `Rg1`, `g2`, `h2`) with an opposing knight accessing `f7` (or `f2`).
- **WHY:** Because knights jump over intervening pieces, the surrounding friendly rook and pawns do not block the check from `f7`/`f2` and instead occupy every corner escape square, resulting in immediate checkmate if the knight cannot be captured.
- **PROOF:** Corner smothered mate (`Nf7#` vs `Kh8`/`Rg8`/`g7`/`h7` and `Nf2#` vs `Kh1`/`Rg1`/`g2`/`h2`), requiring only three surrounding pieces in a corner. ([source](https://en.wikipedia.org/wiki/Smothered_mate))
