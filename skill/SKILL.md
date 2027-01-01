---
name: negative-space
description: Run a Hybrid Negative-Space Prosecutor over specs, architectures, deals, contracts, or physical/clinical plans — strictly separating Layer 0 static CLI oracles, Layer 1A code-provable harnesses, and Layer 1B irreducible informal-only postmortem scars.
---

# Negative Space — Three-Layer Epistemic Engineering

> **Layer 0 — Static Tool Oracles (`data/oracle_routes.jsonl`):** NEVER rely on prose checklists when an off-the-shelf static analyzer, linter, sanitizer, or checker exists (`slither`, `semgrep`, `shellcheck`, `squawk`, `ubsan`, `tsan`, `miri`, `clippy`, `bandit`, `stockfish`). Run the tool!
>
> **Layer 1A — Code-Provable Negative Space (`data/code_provable.jsonl`, tagged `CODE-PROVABLE:<harness>`):** Not caught by generic linters, *but* deterministically provable or falsifiable by writing a targeted exploit PoC, Lean 4 / Z3 / ProVerif proof, TLA+ / DST / SQL concurrency repro, SPICE / FEA physics simulation, or Monte Carlo model. **Prove or reproduce it in code rather than debating it in prose.**
>
> **Layer 1B — Irreducible Informal-Only Negative Space (`data/informal.jsonl`, tagged `INFORMAL-ONLY`):** Open-world court rulings, SEC/LBO bankruptcies, M&A/pricing/contract traps, FDA/surgical sentinel events, NTSB/CSB/NASA safety-culture cascades, and human dynamics where no closed-form compiler exists. Apply **Draft → Hybrid Negative-Space Prosecutor → Structural Repair**.

## Anti-Pattern Warning (Empirically Proven in `BENCHMARK.md`)
**DO NOT stuff 10 narrow walls into Turn 1 before drafting ("Cage-First").**
In blind A/B/C testing, naive Cage-First scored *below* 1-turn Vanilla (`16.5` vs `21.3`) because upfront narrow constraints cause **Cage Tunnel Vision** (chasing niche walls while dropping core fundamentals). Always draft the complete core design first, then prosecute it with `negative-space` as an **additive blind-spot detector** alongside full open adversarial critique.

## Workflow

### 1. Check Layer 0 Oracles & Draft Core Architecture
Run the Spatio-Temporal YAML Compiler (`negspace cage "<goal>" --scope spec --top 12`, default output is tight YAML wrapped in `<constraints>...</constraints>` — or grep `data/diamond.jsonl`, `data/code_provable.jsonl`, `data/informal.jsonl` directly with `rg` / `duckdb`):
- If `run_oracles_first` returns CLI tools (`slither`, `squawk`, `shellcheck`, `miri`, `tsan`, etc.), commit to running them directly on the implementation.
- Draft a complete, coherent, practically deployable core design first without obsessing over narrow scars.

### 2. Run Hybrid Negative-Space Prosecution (`negspace loop`)
Run `negspace loop "<goal>" --scope spec --top 12 --mode prompt` and attack the draft on THREE axes simultaneously:
1. **Unconstrained Open Audit:** Catch every general architectural, legal, security, economic, coherence, and deployability flaw.
2. **Code-Provable Verification (`code_provable:<harness>`):** When a triggered scar is code-provable (e.g. `lean4_math`, `z3_smt`, `zk_circuit_poc`, `crypto_poc_script`, `tla_dst_chaos`, `physics_fea_sim`, `sql_db_repro`), write and run a minimal executable test/model/PoC to verify the invariant deterministically.
3. **Informal-Only Blind-Spot Check (`informal_only`):** Inspect retrieved `primary_blood` scars (plus any project-local `.negspace/local.jsonl` scars). ONLY flag a scar whose `if` regime genuinely triggers on this draft AND whose fix is practically buildable. Ignore inapplicable walls.

### 3. Structural Repair
Rewrite the design so every real kill is structurally neutralized without dropping baseline fundamentals or introducing contradictions.

### 4. CEGIS Scar Writeback (Zero-Pretraining-Recall Memory)
Whenever a real outage, failed experiment, deal rejection, or customer bug reveals a **non-obvious, non-linter-checkable** failure mode in this repository:
- Run `negspace add --local --proof-mode informal_only ...` to append it to `.negspace/local.jsonl`.
- Future `negspace cage` and `negspace loop` calls automatically surface project-local scars at top priority — giving the agent institutional memory that no frontier model ever saw in pretraining.

## Direct CLI / Bash Usage (Zero Dependencies)

```bash
# Direct grep over pure canonical JSONL data
rg -i "fiat-shamir|ckks|disintermediation|fsync" data/diamond.jsonl

# Spatio-Temporal YAML Compiler (default: top 12 walls wrapped in <constraints>...</constraints>)
negspace cage "<goal>" --scope spec --top 12
negspace cage "<goal>" --domain sales --stage pricing --compact --top 12
negspace cage "<goal>" --proof-mode code_provable --top 10

# One-command agent rule/skill export (Claude Code, Cursor, AAIF SKILL.md)
negspace export --target claude-rules --domain defi_web3_smart_contracts --paths "**/*.sol" --out-dir .
negspace export --target cursor-mdc   --domain databases_storage_internals --globs "**/*.sql" --out-dir .
negspace export --target skill        --domain sales --stage pricing --out-dir .
negspace export --target all          --domain cryptography_math_protocols --stage zk_circuits --out-dir .

# Proven Draft -> Hybrid Prosecutor -> Repair loop
negspace loop "<goal>" --scope spec --top 10 --mode prompt
```
