# Chess, Esports & Competitive Strategy — Negative-Space Constraints (`31` verified)

> Zugzwang, poisoned pawns, back-rank/overloading blunders, hope chess, power creep & time trouble  
> **Compressed constraints:** `31` | **Back to:** [README.md](../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (8)

### `CHESS-001` — Abstract Strategy Game Rules (Go, Shogi, Xiangqi)
- **DON'T:** NEVER play a move repeating the immediately previous board position in Go under the assumption that repetition yields a draw as in chess.
- **WHEN (Context/Regime):** Playing Go (or regional Go rulesets) as opposed to chess, xiangqi, or shogi.
- **WHY IT BREAKS:** Go completely disallows repetition of the immediately previous board position in the first place—and some regional rulesets disallow repeating any previous board position—making the repeating move illegal rather than a draw claim.
- **PROOF:** Comparative game rules distinguishing Go's prohibition on immediate (and in some regional rulesets, any) board repetition from chess threefold repetition and xiangqi/shogi (sennichite) repetition rules. ([source](https://en.wikipedia.org/wiki/Threefold_repetition))

### `CHESS-002` — Chess Rules & Endgame Technique
- **DON'T:** NEVER deprive a losing opponent of all legal moves while leaving their king not in check in a winning chess position.
- **WHEN (Context/Regime):** Endgames or complex positions in modern standard chess where the superior side is closing in on a win against a mobile-starved defender.
- **WHY IT BREAKS:** Under standardized 19th-century rules, having no legal move while not in check is stalemate and immediately scores the game as a draw, allowing an inattentive superior side to fall into a defender's swindle.
- **PROOF:** 19th-century standardization of the chess stalemate rule as a draw and classic endgame stalemate swindles. ([source](https://en.wikipedia.org/wiki/Stalemate))

### `CHESS-003` — Chess Tournament Rules & Adjudication
- **DON'T:** DO NOT assume a tournament chess game is automatically drawn upon the third occurrence of an identical position under over-the-board rules.
- **WHEN (Context/Regime):** Over-the-board tournament chess governed by FIDE or USCF threefold repetition rules (unlike fivefold repetition or automatic internet servers such as Chess.com).
- **WHY IT BREAKS:** Under OTB rules, threefold repetition is never automatic; play continues unless a player on their turn explicitly claims the draw with the arbiter, whereas automatic arbiter intervention without a claim only occurs on fivefold repetition.
- **PROOF:** FIDE and USCF threefold repetition claim rules versus the mandatory FIDE fivefold repetition rule and Chess.com's automatic third-occurrence draw enforcement. ([source](https://en.wikipedia.org/wiki/Threefold_repetition))

### `CHESS-004` — Chess Tournament Rules & Adjudication
- **DON'T:** NEVER execute the repeating move on the chessboard before announcing your threefold repetition draw claim to the arbiter.
- **WHEN (Context/Regime):** On your turn in OTB chess when one of your legal moves will produce the third occurrence of an identical position.
- **WHY IT BREAKS:** Tournament rules require the claim to be made either before playing the move that produces the third repetition or immediately after the opponent plays a move producing it; making the move first passes the turn without a valid claim.
- **PROOF:** Official OTB threefold repetition claim-timing procedure in FIDE and USCF tournament chess rules. ([source](https://en.wikipedia.org/wiki/Threefold_repetition))

### `CHESS-005` — Chess Tournament Rules & Adjudication
- **DON'T:** DO NOT claim threefold repetition solely because the same pieces occupy identical squares with the same player to move.
- **WHEN (Context/Regime):** Evaluating whether two or more board occurrences qualify as "the same position" for a threefold repetition draw claim.
- **WHY IT BREAKS:** Position identity strictly requires four invariants: identical piece types and colors on the same squares, the same player to move, identical remaining castling rights, and identical en passant capture possibility; any difference in castling rights or en passant eligibility renders the positions legally distinct and invalidates the claim.
- **PROOF:** Formal four-part definition of identical position in FIDE threefold repetition and USCF triple occurrence of position rules. ([source](https://en.wikipedia.org/wiki/Threefold_repetition))

### `CHESS-006` — Chess Tournament Rules & Online Platforms
- **DON'T:** DO NOT assume repeated positions must occur consecutively to trigger a threefold repetition draw claim or automatic server draw.
- **WHEN (Context/Regime):** Tracking position recurrences across OTB chess or online platforms like Chess.com after intervening move sequences.
- **WHY IT BREAKS:** Repeated positions need not occur in succession; non-consecutive recurrences separated by arbitrary play still accumulate toward the three occurrences, allowing an opponent to claim a draw or causing platforms like Chess.com to terminate the game automatically on the third occurrence.
- **PROOF:** Non-successive occurrence clause in standard threefold repetition rules and Chess.com's automatic third-occurrence draw behavior. ([source](https://en.wikipedia.org/wiki/Threefold_repetition))

### `CHESS-007` — Chess Variants & Historical Rulesets
- **DON'T:** DO NOT assume stalemate is scored as a draw when playing chess variants, other chess-family games, or pre-19th-century historical rulesets.
- **WHEN (Context/Regime):** Competing in chess variants, related chess-family games, or pre-19th-century historical chess rulesets rather than standardized modern chess.
- **WHY IT BREAKS:** Across historical periods and chess-family variants, stalemate has been treated as a win for the stalemating player, a half-win, a loss, an illegal move, or a missed turn, invalidating any strategy built around stalemate as a drawing resource.
- **PROOF:** Pre-19th-century historical stalemate rulings and variant rules documented in the history of the stalemate rule across chess-family games. ([source](https://en.wikipedia.org/wiki/Stalemate))

### `CHESS-008` — tournament_rules
- **DON'T:** DO NOT write your planned move on the score sheet before executing the move on the board in tournament chess.
- **WHEN (Context/Regime):** Over-the-board tournament games governed by FIDE rules (since 2005) or US Chess Federation Rule 15A (effective January 1, 2007).
- **WHY IT BREAKS:** Writing the move down first to take a final look violates FIDE and USCF Rule 15A regulations, which mandate executing the move on the board prior to recording it on the score sheet, exposing the player to tournament rule penalties.
- **PROOF:** FIDE 2005 rules revision and US Chess Federation Rule 15A change effective January 1, 2007 prohibiting recording a move prior to making it. ([source](https://en.wikipedia.org/wiki/Blunder_%28chess%29))

## Tier A — Repeated Empirical Failure Modes & Postmortems (4)

### `CHESS-009` — Chess Endgames & Combinatorial Game Theory
- **DON'T:** NEVER enter a reciprocal zugzwang configuration on the side compelled to move in king-and-pawn or elementary endgames where passing is prohibited.
- **WHEN (Context/Regime):** Turn-based chess endgames (especially king-and-pawn endgames and elementary checkmates such as rook and king against a lone king) where passing the turn is illegal.
- **WHY IT BREAKS:** Because chess forces the player on move to execute a legal move, every legal move in a zugzwang position worsens the position—and in combinatorial game theory terms, directly flips the game outcome from a win to a loss.
- **PROOF:** John Nunn's endgame analysis of reciprocal zugzwang; Alessandro Salvio's 1604 endgame study and 9th-century shatranj studies (formalized in 1858 German literature and Emanuel Lasker's 1905 usage). ([source](https://en.wikipedia.org/wiki/Zugzwang))

### `CHESS-010` — clock_management
- **DON'T:** NEVER let your clock burn down to only a few seconds when approaching the final move of a time control (commonly move 40).
- **WHEN (Context/Regime):** Time-controlled chess games entering Zeitnot (time trouble) with only seconds remaining immediately before the time-control move threshold (often move 40).
- **WHY IT BREAKS:** Being forced to select moves in a few seconds eliminates calculation time and tactical verification, sharply raising blunder probability on the time-control move and causing otherwise avoidable game losses.
- **PROOF:** Empirical tournament Zeitnot losses concentrated on the final move before move-40 time-control increments. ([source](https://en.wikipedia.org/wiki/Time_trouble))

### `CHESS-011` — Esports & Competitive Behavior
- **DON'T:** DO NOT remain playing unchecked in a competitive esports match once anger causes loss of emotional control.
- **WHEN (Context/Regime):** Competitive esports matches where acute frustration or anger impairs composure.
- **WHY IT BREAKS:** Esports tilt causes loss of control due to anger, degrading play into suboptimal aggression and escalating to "ragequits"—abruptly quitting the match, powering off the device, or smashing hardware such as monitors or controllers.
- **PROOF:** Competitive esports behavioral pattern of tilt escalating to match-forfeiting "ragequits" and destroyed monitors or controllers. ([source](https://en.wikipedia.org/wiki/Tilt_%28poker%29))

### `CHESS-012` — Poker & Competitive Psychology
- **DON'T:** NEVER continue playing elevated-aggression lines in poker while experiencing emotional frustration, animosity, or post-bad-luck "steam" (tilt).
- **WHEN (Context/Regime):** Live or online poker sessions triggered by bad luck, frustration, or animosity against other players.
- **WHY IT BREAKS:** Tilt induces mental and emotional confusion that shifts decision-making into a suboptimal, overly aggressive strategy, bleeding expected value to observant opponents.
- **PROOF:** Documented poker failure mode ("tilt" / "steam", named after pinball machines flashing "TILT" and freezing flippers) routinely exploited by opponents. ([source](https://en.wikipedia.org/wiki/Tilt_%28poker%29))

## Tier B — Behavioral, Cognitive & Social Failure Mechanics (19)

### `CHESS-013` — Chess Endgame Composition & Analysis
- **DON'T:** DO NOT prune candidate winning or drawing lines using a fixed move-count horizon when solving a composed chess endgame study.
- **WHEN (Context/Regime):** Analyzing a composed chess endgame study, as distinct from direct-mate problems ("mate in 2") or middlegame tactical puzzles from actual games.
- **WHY IT BREAKS:** Endgame studies impose no limit on the number of moves allowed to achieve the win or draw, so cutting calculation at a fixed move cap misses the essentially unique continuation required to reach the game's end or an obvious outcome.
- **PROOF:** Standard compositional distinction between unbounded chess endgame studies (unique winning/drawing path against any defense) and fixed-depth direct mate problems (e.g., "mate in 2"). ([source](https://en.wikipedia.org/wiki/Endgame_study))

### `CHESS-014` — Chess Endgames
- **DON'T:** DO NOT assume repeating a king position in a king-and-pawn endgame preserves the side to move when the opposing king controls three adjacent triangle squares against your two.
- **WHEN (Context/Regime):** King-and-pawn endgames (and select other endgames or middlegames) where one king can maneuver across three adjacent squares in a triangle while the opposing king only has two corresponding squares.
- **WHY IT BREAKS:** The king with three squares uses three moves to return to its starting square while maintaining the basic position; because the two-square king cannot match the three-move cycle, the triangulating side loses one tempo and reaches the identical position with the opponent forced to move in zugzwang.
- **PROOF:** Classical chess endgame triangulation ("losing a tempo" / "losing a move") used in king-and-pawn endgames and applicable middlegames. ([source](https://en.wikipedia.org/wiki/Triangulation_%28chess%29))

### `CHESS-015` — Chess Material & Positional Evaluation
- **DON'T:** DO NOT surrender a rook for a minor piece (bishop or knight) across consecutive or non-consecutive captures without concrete compensation.
- **WHEN (Context/Regime):** Chess tactical sequences—whether on consecutive moves or separated across non-consecutive moves—resulting in losing a rook for a bishop or knight.
- **WHY IT BREAKS:** Because a rook is usually more valuable than a minor piece, ending up down "the exchange" (distinct from an even piece exchange or the bishop-vs-knight minor exchange) imposes a lasting material disadvantage unless offset by a purposeful exchange sacrifice.
- **PROOF:** Standard chess material valuation of "the exchange" (rook vs. minor piece) and the deliberate exception of an intentional exchange sacrifice. ([source](https://en.wikipedia.org/wiki/The_exchange_%28chess%29))

### `CHESS-016` — Chess Positional Play & Prophylaxis
- **DON'T:** DO NOT leave the king on the c-file after castling queenside when an unmoved a-pawn requires protection against queenside counterplay.
- **WHEN (Context/Regime):** Chess positions immediately following queenside castling with an unmoved a-pawn where the opponent can generate queenside or diagonal pressure.
- **WHY IT BREAKS:** Omitting the prophylactic king transfer Kb1/Kb8 leaves the unmoved a-pawn undefended by the king and fails to restrict the opponent's tactical and positional counter-chances on the queenside.
- **PROOF:** Classical prophylactic maneuver Kb1/Kb8 after queenside castling practiced by Aron Nimzowitsch, Tigran Petrosian, Anatoly Karpov, Mikhail Tal, and Garry Kasparov. ([source](https://en.wikipedia.org/wiki/Prophylaxis_%28chess%29))

### `CHESS-017` — Chess Positional Play & Prophylaxis
- **DON'T:** DO NOT omit a prophylactic rook-pawn advance (a6 or h6) near a castled king when back-rank checkmates or piece pins threaten.
- **WHEN (Context/Regime):** Castled kingside or queenside chess positions where the king lacks an escape square against back-rank threats or where an opposing piece can establish a pin.
- **WHY IT BREAKS:** Failing to advance the rook pawn denies the castled king essential luft and leaves the pinning square uncontested, allowing the opponent to execute double-edged or aggressive tactical lines.
- **PROOF:** Standard opening and middlegame prophylactic pawn advances (a6/h6) documented in positional play by Aron Nimzowitsch, Tigran Petrosian, and Anatoly Karpov. ([source](https://en.wikipedia.org/wiki/Prophylaxis_%28chess%29))

### `CHESS-018` — Chess Tactics
- **DON'T:** DO NOT play an expected recapture automatically without first checking for an intermediate threat (zwischenzug) or in-between check (zwischenschach).
- **WHEN (Context/Regime):** Forcing capture or exchange sequences in chess where either side has an unaddressed high-initiative threat or check available before completing the expected recapture.
- **WHY IT BREAKS:** Instead of immediately recapturing, the opponent interposes an intermediate move posing an immediate threat (or check) that must be answered first, altering the sequence to gain material or prevent a strong continuation before the original recapture occurs.
- **PROOF:** Master games Lichtenhein–Morphy (New York 1857), Rosenthal–De Vere (Paris 1867), and Tartakower–José Raúl Capablanca (New York 1924), codified by Fred Reinfeld and Irving Chernev in Chess Strategy and Tactics (1933). ([source](https://en.wikipedia.org/wiki/Zwischenzug))

### `CHESS-019` — endgame_theory
- **DON'T:** NEVER step into direct opposition (two squares apart on the same rank or file) as the player forced to make the next move in a king-and-pawn endgame.
- **WHEN (Context/Regime):** King-and-pawn endgames where both kings stand directly opposite each other two squares apart on the same rank or file.
- **WHY IT BREAKS:** Because chess rules forbid kings from moving adjacent to one another, the two kings create a mutual blockade; the side to move enters zugzwang and must step aside, yielding access to critical squares to the opponent's king.
- **PROOF:** King-and-pawn endgame direct opposition zugzwang, where the side to move must vacate key squares because kings cannot step adjacent. ([source](https://en.wikipedia.org/wiki/Opposition_%28chess%29))

### `CHESS-020` — positional_tempo
- **DON'T:** NEVER spend two moves to transfer a piece to a square reachable in one move (such as `Rh1–h5–h8` instead of `Rh1–h8`) unless the intermediate square poses a forcing threat.
- **WHEN (Context/Regime):** Piece maneuvers where a target square is unobstructed in one ply and the intermediate stop generates no threat requiring an opponent's response.
- **WHY IT BREAKS:** Taking two plies to accomplish a one-ply relocation forfeits an entire tempo (half-move), giving the opponent an uncontested free turn to advance their own plan without extracting any positional concession.
- **PROOF:** Chess tempo loss example (`Rh1–h5–h8` vs single-move `Rh1–h8`) wasting a full half-move when no threat is created on `h5`. ([source](https://en.wikipedia.org/wiki/Tempo_%28chess%29))

### `CHESS-021` — tactical_calculation
- **DON'T:** NEVER commit to a candidate move without first checking all of the opponent's forcing replies—specifically checks, captures, and threats.
- **WHEN (Context/Regime):** Any turn in a chess game, particularly among amateur/novice players or under time pressure or overconfidence.
- **WHY IT BREAKS:** Skipping forcing-move enumeration leaves immediate tactical refutations unseen, allowing the opponent to execute a check, capture, or threat on the very next ply that wins material or delivers checkmate (`??`).
- **PROOF:** Grandmaster and amateur chess annotation consensus linking `??` tactical blunders to failing to scan opponent checks, captures, and threats. ([source](https://en.wikipedia.org/wiki/Blunder_%28chess%29))

### `CHESS-022` — tactical_calculation
- **DON'T:** NEVER allow a critical defensive piece—especially an overworked defender—to be lured off its guarded square, rank, or file by an unforced capture or gambit decoy.
- **WHEN (Context/Regime):** A single defending piece guards a critical square, rank, or file protecting the king or a valuable piece while the attacker offers a capture, sacrifice, or gambit off that line.
- **WHY IT BREAKS:** Moving the defender to capture the decoy or answer the side threat vacates its defensive post; if the piece is already overworked, abandoning its primary assignment causes the remaining defense to collapse immediately.
- **PROOF:** Chess deflection combinations and decoy gambits that pull a key or overworked defender off the square, rank, or file protecting the king or a high-value piece. ([source](https://en.wikipedia.org/wiki/Deflection_%28chess%29))

### `CHESS-023` — tactical_calculation
- **DON'T:** NEVER leave a king or high-value piece positioned behind an opponent's movable masking piece along an open rank, file, or diagonal without an immediate tempo-buying counter-threat.
- **WHEN (Context/Regime):** An opponent's piece sits between an enemy line-attacker and your king or valuable target, able to move off the line while making an independent threat or check.
- **WHY IT BREAKS:** Vacating the line reveals a direct attack while the moving piece simultaneously creates a second threat (or discovered check); the defender cannot parry two independent threats in one move unless an attacked piece escapes while capturing the other attacker or posing a higher-priority counter-threat.
- **PROOF:** Chess discovered attack and discovered check tactic, where moving a front piece reveals a line attack while creating a simultaneous second threat. ([source](https://en.wikipedia.org/wiki/Discovered_attack))

### `CHESS-024` — tactical_calculation
- **DON'T:** NEVER place two valuable pieces—or the king alongside a second valuable piece—on squares simultaneously reachable by a single enemy piece's attack geometry.
- **WHEN (Context/Regime):** Two or more enemy-attackable targets share a single attacker's strike geometry (such as a knight fork or pawn fork), particularly when one target is the king.
- **WHY IT BREAKS:** A single move attacks both targets concurrently; the defender can typically move or protect only one piece per turn, and when the fork includes a check, legal check-evasion rules force answering the check first, surrendering the other piece.
- **PROOF:** Chess fork tactic, especially king-check forks where legal check-evasion priority forces loss of the second forked piece. ([source](https://en.wikipedia.org/wiki/Fork_%28chess%29))

### `CHESS-025` — tactical_calculation
- **DON'T:** NEVER rely on a single defending piece to cover two independent defensive assignments simultaneously.
- **WHEN (Context/Regime):** One defending piece is solely responsible for guarding two separate pieces, squares, or mating threats at the same time.
- **WHY IT BREAKS:** When the attacker strikes or threatens the second assignment, the overloaded piece cannot fulfill the new defensive task without physically vacating or relinquishing control of its original assignment, leaving the first target undefended.
- **PROOF:** Chess overloading (overworking) tactic, where adding a second defensive task forces a piece to abandon its original protection. ([source](https://en.wikipedia.org/wiki/Overloading_%28chess%29))

### `CHESS-026` — tactical_calculation
- **DON'T:** NEVER align a lower-value piece directly in front of a higher-value piece or the king along a rank, file, or diagonal exposed to an enemy bishop, rook, or queen.
- **WHEN (Context/Regime):** Two friendly pieces sit on the same rank, file, or diagonal with the less valuable piece closer to an opposing sliding piece (bishop, rook, or queen) and the more valuable piece behind it.
- **WHY IT BREAKS:** Moving the front piece off the line exposes the higher-value rear piece to capture—or illegal check exposure if the rear piece is the king—immobilizing the pinned piece and neutralizing its defensive reach.
- **PROOF:** Chess pin tactic restricting a front defender along horizontal, vertical, or diagonal lines of sliding pieces (bishop, rook, queen). ([source](https://en.wikipedia.org/wiki/Pin_%28chess%29))

### `CHESS-027` — tactical_checkmates
- **DON'T:** NEVER leave a castled or back-rank king trapped behind unmoved second-rank pawns without an escape square or back-rank defense when an opponent's rook or queen can reach the back rank.
- **WHEN (Context/Regime):** A king sits on its back rank with all adjacent second-rank squares occupied by friendly pieces (typically pawns) and an enemy rook or queen has access to the back rank.
- **WHY IT BREAKS:** The enemy rook or queen delivers check along the back rank; because friendly pawns or pieces physically block every upward escape square and no defender interposes or captures the checking piece, the king has zero legal moves and is checkmated.
- **PROOF:** Back-rank (corridor) checkmate pattern where a rook or queen mates a king blocked on its back rank by friendly second-rank pieces. ([source](https://en.wikipedia.org/wiki/Back-rank_checkmate))

### `CHESS-028` — tactical_checkmates
- **DON'T:** NEVER push both the f- and g-pawns prematurely in the opening (such as `1. f3 e6 2. g4??`) before securing the kingside diagonal to the uncastled king.
- **WHEN (Context/Regime):** Moves 1–3 of the opening when the e1–h4 (or e8–h5) diagonal is unobstructed and both f- and g-pawns are advanced.
- **WHY IT BREAKS:** Advancing both kingside flank pawns opens the diagonal directly to the uncastled king with zero pawn cover or interposing defenders; Black's queen lands on `h4` (`2...Qh4#`) for the fastest possible two-move checkmate (or White's queen mates in three moves analogously).
- **PROOF:** Fool's mate (`1. f3 e6 2. g4?? Qh4#`) and historical miniature games exploiting premature opening f- and g-pawn advances. ([source](https://en.wikipedia.org/wiki/Fool%27s_mate))

### `CHESS-029` — tactical_checkmates
- **DON'T:** NEVER play `...Nf6??` to chase an early `Qh5` while an enemy `Bc4` already targets `f7` (Scholar's mate setup) without first defending `f7`.
- **WHEN (Context/Regime):** Opening sequence where White pairs `Qh5` and `Bc4` (or Black mirrors against `f2`) converging on `f7`, which is defended solely by the king.
- **WHY IT BREAKS:** Playing `...Nf6??` attacks the queen on `h5` without blocking the `c4–f7` diagonal or adding a defender to `f7`, allowing `Qxf7#` where the queen is protected by the bishop on `c4` and delivers immediate four-move checkmate.
- **PROOF:** Scholar's mate four-move checkmate (`1. e4 e5 2. Qh5 Nc6 3. Bc4 Nf6?? 4. Qxf7#`). ([source](https://en.wikipedia.org/wiki/Scholar%27s_mate))

### `CHESS-030` — tactical_checkmates
- **DON'T:** DO NOT launch a premature `Qh5` plus `Bc4` Scholar's mate attack against an opponent capable of basic `f7` defense.
- **WHEN (Context/Regime):** Early opening (`1. e4 e5 2. Qh5` / `2. Bc4`) against non-beginner opposition who defend `f7` accurately.
- **WHY IT BREAKS:** Parrying the single-square `f7` threat is straightforward, leaving the attacker's prematurely developed queen exposed to tempo-gaining attacks while normal minor-piece development lags behind, worsening the attacker's overall position.
- **PROOF:** Scholar's mate opening refutation principle: once the simple `f7` threat is parried, the early queen exposure leaves the attacker's position worse. ([source](https://en.wikipedia.org/wiki/Scholar%27s_mate))

### `CHESS-031` — tactical_checkmates
- **DON'T:** NEVER leave a cornered kingside-castled king completely surrounded on `h8` (or `h1`) by its own rook on `g8` (`g1`) and pawns on `g7` and `h7` (`g2`, `h2`) when an enemy knight can reach `f7` (`f2`).
- **WHEN (Context/Regime):** Kingside castled corner structure (`Kh8`, `Rg8`, `g7`, `h7` or White `Kh1`, `Rg1`, `g2`, `h2`) with an opposing knight accessing `f7` (or `f2`).
- **WHY IT BREAKS:** Because knights jump over intervening pieces, the surrounding friendly rook and pawns do not block the check from `f7`/`f2` and instead occupy every corner escape square, resulting in immediate checkmate if the knight cannot be captured.
- **PROOF:** Corner smothered mate (`Nf7#` vs `Kh8`/`Rg8`/`g7`/`h7` and `Nf2#` vs `Kh1`/`Rg1`/`g2`/`h2`), requiring only three surrounding pieces in a corner. ([source](https://en.wikipedia.org/wiki/Smothered_mate))
