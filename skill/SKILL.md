---
name: negative-space
description: Run a Hybrid Negative-Space Prosecutor over specs, architectures, deals, contracts, or physical/clinical plans — routing machine-checkable invariants to real CLI verifiers and using distilled high-surprisal failure scars as an additive blind-spot detector.
---

# Negative Space — Two-Layer Constrained Engineering

> **Rule 0 (Formal / Machine-Checkable Layer):** NEVER rely on prose checklists when a deterministic CLI verifier, sanitizer, linter, proof assistant, or solver exists (`slither`, `semgrep`, `shellcheck`, `squawk`, `ubsan`, `tsan`, `miri`, `lean4`, `z3`, `stockfish`). Run the tool!
>
> **Rule 1 (Non-Formal / Specification Layer):** Where no formal verifier exists — specifications, architectures, modeling assumptions, contracts, M&A, pricing, tax/equity, clinical/physical processes, and human systems — apply **Draft → Hybrid Negative-Space Prosecutor → Structural Repair**.

## Anti-Pattern Warning (Empirically Proven in `BENCHMARK.md`)
**DO NOT stuff 10 narrow walls into Turn 1 before drafting ("Cage-First").**
In blind A/B/C testing, naive Cage-First scored *below* 1-turn Vanilla (`16.5` vs `21.3`) because upfront narrow constraints cause **Cage Tunnel Vision** (chasing niche walls while dropping core fundamentals). Always draft the complete core design first, then prosecute it with `negative-space` as an **additive blind-spot detector** alongside full open adversarial critique.

## Workflow

### 1. Check Deterministic Oracles & Draft Core Architecture
Call `compile_cage(goal, top=8, scope="spec")` (or `negspace cage "<goal>" --scope spec --top 8`):
- If `deterministic_oracles` returns CLI tools (`slither`, `squawk`, `shellcheck`, `miri`, `tsan`, etc.), commit to running them directly on the implementation.
- Draft a complete, coherent, practically deployable core design first without obsessing over narrow scars.

### 2. Run Hybrid Negative-Space Prosecution (`prosecute_pack`)
Call `prosecute_pack(goal, candidate, top=8, scope="spec")` and attack the draft on TWO axes simultaneously:
1. **Unconstrained Open Audit:** Catch every general architectural, legal, security, economic, coherence, and deployability flaw.
2. **Additive Blind-Spot Check:** Inspect the retrieved `primary_blood` walls (plus any project-local `.negspace/local.jsonl` scars). ONLY flag a wall whose `WHEN` regime genuinely triggers on this draft AND whose fix is practically buildable. Ignore inapplicable walls.

### 3. Structural Repair
Rewrite the design so every real kill is structurally neutralized without dropping baseline fundamentals or introducing contradictions.

### 4. CEGIS Scar Writeback (Zero-Pretraining-Recall Memory)
Whenever a real outage, failed experiment, deal rejection, or customer bug reveals a **non-obvious, non-linter-checkable** failure mode in this repository:
- Call `record_scar` (or `negspace add --local ...`) to append it to `.negspace/local.jsonl`.
- Future `compile_cage` and `prosecute_pack` calls automatically surface project-local scars at top priority — giving the agent institutional memory that no frontier model ever saw in pretraining.

## Setup (Zero Dependencies)

```json
{
  "mcpServers": {
    "negative-space": {
      "command": "python3",
      "args": ["-m", "negspace", "mcp"],
      "env": { "PYTHONPATH": "/path/to/negative-space/src" }
    }
  }
}
```
