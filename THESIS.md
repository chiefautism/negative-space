# Thesis: Experience as Compiled Negative Space

> **Experience is not a textbook of positive recipes. Experience is the map of invisible walls you learned NOT to hit — plus the early cues that warn you before impact.**

---

## 1. The Core Problem: Why Smart Models Still Act Like Juniors

Modern LLMs can write algorithms, draft contracts, plan launches, and debate strategy. Yet in real-world execution they repeatedly behave like bright juniors: they know textbook *positive* patterns, but walk straight into traps that any 15-year practitioner smells five minutes in.

Sociologist **Harry Collins** named this exact gap decades before LLMs:
- **Interactional Expertise:** fluency in the language, vocabulary, and textbook lore of a field — **this is what pretrained LLMs have**.
- **Contributory Expertise:** tacit, consequence-tested ability to actually do the work without blowing up the bridge, the deal, or the patient — built through scars, perceptual discrimination, and feedback loops.

Because almost all public writing on the internet is positive and survivorship-biased ("how we grew", "best practices"), models absorb positive recipes while missing the asymmetric negative half-space that separates veterans from novices. As **Adriaan de Groot** proved in 1946, chess grandmasters do not calculate deeper than amateurs; they **prune 95% of bad branches in seconds**.

---

## 2. Two Regimes of Reality — And Why Negative Space Is Primary

Every real-world problem falls into one of two regimes. **Negative Space is the universal foundation of both:**

### Regime A — Metric Exists (*Constrained Breakthrough Optimization*)
*Examples: cryptography, databases, compilers, chip design, quant finance, B2B SaaS pricing/ARR, logistics, manufacturing.*

$$\max \; \text{Metrics Tree}(x) \quad \text{subject to} \quad x \notin \text{Negative Space}$$

- The objective (**Metrics Tree** / OEC) is usually easy to write down. What lives inside an expert's head is not the goal, but the **unspoken constraints** (as formalized in *Inverse Constrained Reinforcement Learning*).
- In Constraint Satisfaction / SAT theory, solution quality exhibits a sharp **phase transition** by constraint density:
  - **Under-constrained:** infinite cheap solutions → LLM clichés, shortcuts, and Goodharting.
  - **Over-constrained (`UNSAT`):** zero solutions → paralysis and bureaucracy.
  - **Right on the phase-transition boundary:** every cheap shortcut is sliced away by cutting planes, forcing the solver into tiny islands of **structural breakthroughs** (Genrich Altshuller's *TRIZ Technical Contradictions*; Patricia Stokes's *Preclude + Promote* paired constraints).

### Regime B — No Metric Exists (*Minimal Criterion & Taste*)
*Examples: dating and relationships, writing and filmmaking, product taste, parenting, culture, leadership, diplomacy, open-ended science, living a good life.*

- Trying to optimize a fake scalar metric in these domains destroys you immediately (robotic cringe, Goodharted relationships, focus-grouped slop).
- Here, **Negative Space does almost all the work by itself**:
  - **Christopher Alexander (*Notes on the Synthesis of Form*, 1964):** good design ("fit") cannot be defined positively; it is recognized strictly as the **absence of misfits**.
  - **Kenneth Stanley (*Minimal Criterion* & *Novelty Search*):** biological evolution has no global objective function — only a **viability boundary** ("don't die before reproducing") plus free novelty inside the surviving region.
  - **John Gottman:** marital collapse is predicted with >90% accuracy not from positive romantic scores, but from four negative failure modes (criticism, contempt, defensiveness, stonewalling).
  - **Taste:** great taste is an immediate allergic reaction to clichés, falsehood, clutter, and cheap tricks. Remove every misfit, and what remains is strong.

---

## 3. The Five-Layer Science of Experience (Unified Lineage)

Across philosophy, neuroscience, cognitive psychology, industrial safety, and AI, thirty years of independent work converges on the exact same five mechanisms — every one of which maps directly onto `negative-space`:

| Layer | Core Insight & Lineage | How `negative-space` Encodes It |
| :--- | :--- | :--- |
| **1. Negative Memory & Expectation Failure** | **Hans-Georg Gadamer** (*Erfahrung* is fundamentally negative — reality refuting an expectation), **Antonio Damasio** (Somatic Markers: body-tagged warnings before rational analysis), **Roger Schank** (Dynamic Memory indexed by *Expectation Failures*), **Patrick Winston** (*Near Misses* define concept boundaries), **Marvin Minsky** (*Negative Expertise*), **Oser & Gartmeier** (*Negatives Wissen*) | `if:` + `forbid:` + `why:` + `proof:` — failure scars indexed by exact triggering regime, not positive platitudes |
| **2. Perceptual & Motor Differentiation** | **Eleanor Gibson** (*Perceptual Learning*: novices blur features; experts spot subtle invariant differences), **Pyotr Galperin** (*OBA* — Orienting Basis of Action before execution), **Nikolai Bernstein** (*Repetition without Repetition*: calibrating degrees of freedom), **Gary Klein** (*Recognition-Primed Decision Making* & *ShadowBox*) | `cue:` (early observable warning sign noticed before failure), `role:` (200+ craft/trade viewpoints), `trees/*.yaml` (orienting backbones) |
| **3. Environment & Boundary Calibration** | **Robin Hogarth** (*Kind vs. Wicked* learning environments: repetition builds mastery in *kind* worlds, but breeds *false confidence* in *wicked* worlds), **Hatano & Bransford** (*Routine vs. Adaptive Expertise*), **Jens Rasmussen** (*Drift to Danger*), **Diane Vaughan** (*Normalization of Deviance*), **Richard Cook** (*How Complex Systems Fail*) | `env: kind \| hybrid \| wicked` on every domain in `data/index.yaml`, `unless:` regime boundaries, `instead:` escapes, `stpa:` control-flaw tags |
| **4. Epistemic Division of Labor** | **Harry Collins** (*Interactional vs. Contributory Expertise*), **Shigeo Shingo** (*Poka-Yoke*: fool-proofing so an error becomes physically/mechanically impossible rather than relying on memory) | **3-Layer Epistemic Partition**: Layer 0 CLI oracles (`data/oracles.yaml`) + Layer 1A `code_provable` harnesses + Layer 1B `informal_only` prose + *Poka-Yoke* rule in `skill/SKILL.md` |
| **5. Closed-Loop Trying & Undergoing** | **John Dewey** (experience = *trying* an action + *undergoing* its real consequence), **John Boyd** (*OODA* destructive deduction), **Christian Bessière** (`QUACQ` active constraint acquisition), **Silver & Sutton** (*The Era of Experience*) | `Draft → Hybrid Prosecutor → Repair → .negspace/local.yaml` writeback + ShadowBox expert interrogation |

---

## 4. The AlphaEvolve Gap: Why ~76% of Reality Needs Mined Blood

Google DeepMind's **AlphaEvolve** (2025–2026) proved that pairing an LLM with a strict **Verifier (Metric + Constraints)** produces genuine breakthroughs (beating 56-year-old Strassen matrix-multiplication bounds, optimizing TPU circuits and data centers).

**The catch:** AlphaEvolve only works where a **deterministic code verifier exists**. Our full 3-way epistemic audit of `negative-space` ([`EPISTEMIC_AUDIT.md`](EPISTEMIC_AUDIT.md)) measures this split empirically across 85 domains (live exact counts in `data/index.yaml`):

| Layer | Role | Primitive |
| :--- | :--- | :--- |
| **Layer 0 — Static Tool Oracles** ([`data/oracles.yaml`](data/oracles.yaml)) | Off-the-shelf linter, sanitizer, and static-analyzer bugs | **Never mine as prose.** Run the CLI tool (`slither`, `semgrep`, `squawk`, `shellcheck`, `ubsan`, `tsan`, `miri`, `bandit`, `stockfish`). |
| **Layer 1A — Code-Provable Negative Space** (`proof_mode: code_provable` in `data/domains/*.yaml`, ~24%) | Deep math, ZK, crypto, DB concurrency, consensus, physics, SPICE, ML eval, and quant-ruin walls missed by generic linters | **Prove or falsify in code.** Tagged `proof_mode: code_provable` + exact `harness:` across 13 executable harnesses (paired with [`agent-primitives`](https://github.com/chiefautism/agent-primitives)). |
| **Layer 1B — Irreducible Informal-Only** (`proof_mode: informal_only` in `data/domains/*.yaml`, ~76%) | Court rulings, contract clauses, SEC Chapter 11 / LBO dockets, M&A collapses, FDA 483 / clinical / surgical sentinel events, NTSB / NASA / CSB org drift, trade & agency craft, sales/pricing/board breakups & human dynamics | **No compiler exists.** Must be mined from primary-blood postmortems and practitioners, bound to exact `if:` regimes, `cue:` symptoms, and `unless:` boundaries. |

Closing the **AlphaEvolve Gap** means bringing **verifier-grade negative constraints** to the ~76% of reality that has no compiler — while pushing the ~24% straight into executable proofs, simulations, and *Poka-Yoke* CI checks.

---

## 5. How Experience Is Actually Extracted (Breaking Polanyi's Paradox)

Why did 1980s expert systems fail? **Michael Polanyi's Paradox** (*"we can know more than we can tell"*): ask a veteran to list all their rules on a blank page (**Recall**), and you get vague platitudes.

**The solution is *Active Constraint Acquisition* (Christian Bessière's `QUACQ`, 2013–2026) & Gary Klein's *ShadowBox* — exploiting *Recognition over Recall*:**
Show an expert a **concrete, aggressive draft** that violates an unspoken boundary, and they instantly shout: *"NO — you can't do that because of X!"*

Every wall in `negative-space` is mined through two complementary modes:
1. **Offline Vacuum (Frozen Historical Rejections):** Postmortems, court opinions, SEC restatements, FDA/NHTSA/CSB reports, CVE disclosures, and real-operator war stories — every one is reality itself saying *"NO, this broke because of X in regime `if:`."*
2. **Online Interrogation (ShadowBox + `.negspace/local.yaml`):** Propose an aggressive optimization to a domain expert (or live market) → hit a wall → extract `if:` / `cue:` / `forbid:` / `unless:` / `instead:` → record it locally in `.negspace/local.yaml` (or compile it into a *Poka-Yoke* test/linter if deterministic) so neither humans nor agents bleed on the same knife twice.

---

## 6. Escaping `UNSAT` Collisions Without Compromising

When pushing a metric collides with two constraints at once, mediocre teams compromise. Breakthrough engineering checks two exact escape hatches:

1. **Hard Law vs. Obsolete Dogma (Borning Constraint Hierarchies · Goldratt *Evaporating Cloud* · Chesterton's Fence):**
   Check each colliding wall's `if:` and `unless:` regime (and its domain `env:`). Is it a law of physics, mathematics, cryptography, or statute (**Hard** — never break)? Or a legacy heuristic whose underlying assumption died (**Soft/Obsolete** — evaporate it once you verify why the fence was built)?
2. **TRIZ Separation Principles (Genrich Altshuller):**
   When both walls are genuinely hard, separate the conflicting requirements across **Time**, **Space**, **Scale (parts vs. whole)**, or **Condition** rather than trading one off against the other.

---

## 7. Execution Architecture (Validated Empirically in [`BENCHMARK.md`](BENCHMARK.md))

Dumping 10 narrow walls *before* drafting induces **Cage Tunnel Vision** (proven in `BENCHMARK.md` Exp 1, scoring below 1-turn vanilla) and mirrors the ETH Zurich `AGENTS.md` over-compliance penalty.

The validated operating loop (enforced in [`skill/SKILL.md`](skill/SKILL.md)) is **Orient → Draft → Hybrid Negative-Space Prosecutor → Structural Repair → Writeback / *Poka-Yoke***:
1. **Orient** via `data/index.yaml` (`env: kind|hybrid|wicked`), `data/roles.yaml`, and Layer 0 CLI oracles (`data/oracles.yaml`).
2. **Draft** a complete, coherent design targeting the goal / Metrics Tree.
3. **Prosecute** on three axes simultaneously: (a) unconstrained open audit, (b) executable proof/simulation for any triggered `code_provable` scar, and (c) additive blind-spot audit against `informal_only` scars whose `if:` regime genuinely fires (checking `cue:` and `unless:`).
4. **Resolve collisions** (evaporate obsolete assumptions or apply TRIZ separation) and **repair structurally** using `instead:`.
5. **Write back & compile** newly discovered local scars into `.negspace/local.yaml` — and promote any machine-checkable scar into an automated *Poka-Yoke* test or CI gate.
