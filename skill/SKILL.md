---
name: negative-space
description: Pure-YAML negative-space failure audit using native Unix tools (rg, yq, head) over data/domains/*.yaml, data/oracles.yaml, and trees/*.yaml — strictly separating Layer 0 static CLI oracles, Layer 1A code-provable harnesses, and Layer 1B irreducible informal-only postmortem scars.
---

# Negative Space — Pure-YAML Epistemic Failure Audit

> **Zero custom CLI, zero install, zero JSONL.** All walls live as clean, human- and LLM-native YAML files sorted **Diamond S3, multi-source confirmed & Tier S first**:
> - **`data/index.yaml`** (<170 lines): Always-on map of all 85 domains, counts, and Experience Trees.
> - **`data/oracles.yaml`** (Layer 0): Off-the-shelf static-analyzer / linter / sanitizer rules (`slither`, `semgrep`, `shellcheck`, `squawk`, `ubsan`, `tsan`, `miri`, `bandit`, `stockfish`). **Run the CLI tool — never debate linter rules in prose.**
> - **`data/domains/<domain>.yaml`** (Layer 1A + 1B):
>   - `proof_mode: code_provable` + `harness:` — write and run a minimal PoC / proof / simulation instead of debating in prose.
>   - `proof_mode: informal_only` — real-world court, SEC, FDA, NTSB, sales, pricing, M&A & human postmortems. Use as an additive blind-spot detector.
>   - Respect `unless:` decision boundaries and prefer grounded `instead:` structural escapes when repairing.
> - **`trees/<domain>.yaml`**: Native nested YAML Experience Trees (`stage -> criterion -> walls[]` + STPA tags).

## Anti-Pattern Warning (`BENCHMARK.md` + ETH Zurich / IFScale)
1. **DO NOT stuff narrow walls into Turn 1 before drafting ("Cage-First").** Blind A/B/C testing proved Cage-First causes **Cage Tunnel Vision** (`16.5` vs Vanilla `21.3`). Always draft the complete core design first, then prosecute it with `negative-space`.
2. **Pull only the top 10–15 relevant walls.** Never dump a full 250-wall file into context; grep with `-C 5` or slice the top Diamond S3 block.

## Workflow: Draft → Hybrid Prosecutor → Repair
1. **Orient & Check Layer 0 Oracles:**
   ```bash
   cat data/index.yaml
   rg -i -C 3 "<tech/domain keywords>" data/oracles.yaml | head -n 40
   ```
   Commit to running any matched deterministic CLI tools directly. Draft a complete, practically deployable core design first.
2. **Pull Top 10–15 Triggered Walls from Relevant Domain YAML / Tree:**
   ```bash
   # Direct grep with clean YAML context blocks (or filter by profession via role: / region via geo:)
   rg -i -C 5 "<keyword1>|<keyword2>" data/domains/<domain>.yaml | head -n 90
   rg -i -C 5 "role: (first_time_founder|electrician|plumber|agency_owner|er_nurse|trucker|trial_lawyer|sre|therapist)" data/domains/ | head -n 90
   rg -i -C 5 "geo: (CN|JP|KR|DE|EU|BR|IN|SEA|UAE|KSA|MENA|US)" data/domains/ | head -n 90

   # Top Diamond S3 walls are sorted to the very top of every domain YAML file
   head -n 95 data/domains/<domain>.yaml

   # Pull a single Experience Tree stage directly in native YAML
   rg -A 60 "stage: 05_pricing_packaging" trees/sales.yaml

   # Optional structured filter via yq
   yq '.walls | map(select(.surprisal == 3 and .proof_mode == "code_provable")) | .[:12]' data/domains/cryptography_math_protocols.yaml
   ```
3. **Hybrid Prosecution (3 Axes):**
   - **Open Audit:** Catch every general architectural, legal, security, economic, and deployability flaw.
   - **Code-Provable (`proof_mode: code_provable`):** Verify triggered invariants with an executable test, PoC, or simulation.
   - **Informal-Only (`proof_mode: informal_only`):** Flag a wall **only** when its `if` regime genuinely triggers, `unless` does NOT exempt it, AND the fix is practically buildable.
4. **Structural Repair & CEGIS Writeback:**
   Fix every real kill structurally (using `instead:` where applicable) without dropping baseline fundamentals. When a real project incident uncovers a new non-obvious failure mode, append a YAML entry to project-local `.negspace/local.yaml` and grep it alongside `data/domains/*.yaml` in future sessions.
