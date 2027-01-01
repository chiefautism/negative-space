# Thesis: Experience as Compiled Negative Space

> **Experience is not a textbook of positive recipes. Experience is the map of invisible walls you learned NOT to hit.**

---

## 1. The Core Problem: Why Smart Models Still Act Like Juniors

Modern LLMs can write algorithms, draft contracts, plan launches, and debate strategy. Yet in real-world execution they repeatedly behave like bright juniors: they know textbook *positive* patterns, but walk straight into traps that any 15-year practitioner smells five minutes in.

Why? Because **almost all human writing on the internet is positive and survivorship-biased** ("how we grew", "best practices", "how X works"). Real expertise is **asymmetric**:

- **Novices** hold positive rules ("do A, then B") and drown in combinatorial search or Goodharting.
- **Veterans** hold **Negative Expertise** (Marvin Minsky, 1994; Oser & Spychiger, 2005; Gartmeier et al., 2008) — a dense, context-indexed catalog of *what fails, why it breaks, and which early cues signal an active trap*. As Adriaan de Groot proved in 1946, chess grandmasters do not search deeper than amateurs; they **prune 95% of bad branches in seconds**.

---

## 2. Two Regimes of Reality — And Why Negative Space Is Primary

Every real-world problem falls into one of two regimes. **Negative Space is the universal foundation of both:**

### Regime A — Metric Exists (*Constrained Breakthrough Optimization*)
*Examples: cryptography, databases, compilers, chip design, quant finance, B2B SaaS pricing/ARR, logistics, manufacturing.*

$$\max \; \text{Metrics Tree}(x) \quad \text{subject to} \quad x \notin \text{Negative Space}$$

- The objective (**Metrics Tree** / OEC) is usually easy to write down. What is hidden inside an expert's head is not the goal, but the **unspoken constraints** (as formalized in *Inverse Constrained Reinforcement Learning*).
- In Constraint Satisfaction / SAT theory, solution quality exhibits a sharp **phase transition** by constraint density:
  - **Under-constrained:** infinite cheap solutions → LLM clichés, shortcuts, and Goodharting.
  - **Over-constrained (`UNSAT`):** zero solutions → paralysis and bureaucracy.
  - **Right on the phase-transition boundary:** every cheap shortcut is sliced away by cutting planes, forcing the solver into the tiny islands of **structural breakthroughs** (Genrich Altshuller's *TRIZ Technical Contradictions*; Patricia Stokes's *Preclude + Promote* paired constraints).

### Regime B — No Metric Exists (*Minimal Criterion & Taste*)
*Examples: dating and relationships, writing and filmmaking, product taste, parenting, culture, leadership, diplomacy, open-ended science, living a good life.*

- Trying to optimize a fake scalar metric in these domains destroys you immediately (robotic cringe, Goodharted relationships, focus-grouped slop).
- Here, **Negative Space does almost all the work by itself**:
  - **Christopher Alexander (*Notes on the Synthesis of Form*, 1964):** good design ("fit") cannot be defined positively; it is recognized strictly as the **absence of misfits**.
  - **Kenneth Stanley (*Minimal Criterion* & *Novelty Search*):** biological evolution has no global objective function — only a **viability boundary** ("don't die before reproducing") plus free novelty inside the surviving region.
  - **John Gottman:** marital collapse is predicted with >90% accuracy not from positive romantic scores, but from four negative failure modes (criticism, contempt, defensiveness, stonewalling).
  - **Taste:** great taste is an immediate allergic reaction to clichés, falsehood, clutter, and cheap tricks. Remove every misfit, and what remains is strong.

---

## 3. The AlphaEvolve Gap: Why 69% of Reality Needs Mined Blood

Google DeepMind's **AlphaEvolve** (2025–2026) proved that pairing an LLM with a strict **Verifier (Metric + Constraints)** produces genuine breakthroughs (beating 56-year-old Strassen matrix-multiplication bounds, optimizing TPU circuits and data centers).

**The catch:** AlphaEvolve only works where a **deterministic code verifier exists**. Our full 3-way epistemic audit of `negative-space` ([`EPISTEMIC_AUDIT.md`](EPISTEMIC_AUDIT.md)) measures this split empirically across 85 domains:

| Layer | Role | Primitive |
| :--- | :--- | :--- |
| **Layer 0 — Static Tool Oracles** (`data/oracle_routes.jsonl`) | Off-the-shelf linter, sanitizer, and static-analyzer bugs | **Never mine as prose.** Run the CLI tool (`slither`, `semgrep`, `squawk`, `shellcheck`, `ubsan`, `tsan`, `miri`, `stockfish`). |
| **Layer 1A — Code-Provable Negative Space** (`data/code_provable.jsonl`, ~31%) | Deep math, ZK, crypto, DB concurrency, consensus, physics, SPICE, ML eval, and quant-ruin walls missed by generic linters | **Prove or falsify in code.** Tagged `CODE-PROVABLE:<harness>` across 13 executable harnesses (paired with [`agent-primitives`](https://github.com/chiefautism/agent-primitives)). |
| **Layer 1B — Irreducible Informal-Only** (`data/informal.jsonl`, ~69%) | Court rulings, contract clauses, SEC Chapter 11 / LBO dockets, M&A collapses, FDA 483 / clinical / surgical sentinel events, NTSB / NASA / CSB org drift, sales/pricing/board breakups, social & taste traps | **No compiler exists.** Must be mined from primary-blood postmortems and bound to exact `WHEN` regimes. |

Closing the **AlphaEvolve Gap** means bringing **verifier-grade negative constraints** to the 69% of reality that has no compiler — while pushing the 31% straight into executable proofs and simulations.

---

## 4. How Experience Is Actually Extracted (Breaking Polanyi's Paradox)

Why did 1980s expert systems fail? **Michael Polanyi's Paradox** (*"we can know more than we can tell"*): ask a veteran to list all their rules on a blank page (**Recall**), and you get vague platitudes.

**The solution is *Active Constraint Acquisition* (Christian Bessière's `QUACQ`, 2013–2026) — exploiting *Recognition over Recall*:**
Show an expert a **concrete, aggressive draft** that violates an unspoken boundary, and they instantly shout: *"NO — you can't do that because of X!"*

Every wall in `negative-space` is mined through two complementary modes:
1. **Offline Vacuum (Frozen Historical Rejections):** Postmortems, court opinions, SEC restatements, FDA/NHTSA/CSB reports, CVE disclosures, PR/bug rejections — every one is reality itself saying *"NO, this broke because of X in regime WHEN."*
2. **Online Interrogation (Active Constraint Acquisition + `.negspace/local.jsonl`):** Propose an aggressive optimization to a domain expert (or live market) → get killed → extract the hidden wall → record it locally via CEGIS writeback so neither humans nor agents bleed on the same knife twice.

---

## 5. Escaping `UNSAT` Collisions Without Compromising

When pushing a metric collides with two constraints at once, mediocre teams compromise. Breakthrough engineering checks two exact escape hatches:

1. **Hard Law vs. Obsolete Dogma (Borning Constraint Hierarchies · Goldratt *Evaporating Cloud* · Chesterton's Fence):**
   Check each colliding wall's `WHEN` regime. Is it a law of physics, mathematics, cryptography, or statute (**Hard** — never break)? Or a legacy heuristic whose underlying assumption died (**Soft/Obsolete** — evaporate it once you verify why the fence was built)?
2. **TRIZ Separation Principles (Genrich Altshuller):**
   When both walls are genuinely hard, separate the conflicting requirements across **Time**, **Space**, **Scale (parts vs. whole)**, or **Condition** rather than trading one off against the other.

---

## 6. Execution Architecture (Validated Empirically in [`BENCHMARK.md`](BENCHMARK.md))

Dumping 10 narrow walls *before* drafting induces **Cage Tunnel Vision** (proven in `BENCHMARK.md` Exp 1, scoring below 1-turn vanilla) and mirrors the ETH Zurich `AGENTS.md` over-compliance penalty.

The validated operating loop is **Draft → Hybrid Negative-Space Prosecutor → Structural Repair**:
1. **Draft** a complete, coherent design targeting the goal / Metrics Tree (routing Layer 0 checks to CLI tools).
2. **Prosecute** on three axes simultaneously: (a) unconstrained open audit, (b) executable proof/simulation for any triggered `CODE-PROVABLE:<harness>` scar, and (c) additive blind-spot audit against `INFORMAL-ONLY` primary-blood scars whose `WHEN` regime genuinely fires.
3. **Resolve collisions** (evaporate obsolete assumptions or apply TRIZ separation) and **repair structurally**.
4. **Write back** newly discovered local scars into `.negspace/local.jsonl`.
