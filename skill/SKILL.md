---
name: negative-space
description: Pure-YAML negative-space experience audit and closed-loop scar compiler using native Unix tools (rg, yq, head) over data/index.yaml, data/roles.yaml, data/oracles.yaml, data/domains/*.yaml, and trees/*.yaml — enforcing Hogarth kind/wicked calibration, ShadowBox expert interrogation, and Shingo Poka-Yoke compilation.
---

# Negative Space — Pure-YAML Epistemic Experience Loop

> **Zero custom CLI, zero install, zero JSONL.** All failure scars live as clean YAML sorted **Diamond S3, multi-source confirmed & Tier S first**:
> - **`data/index.yaml`** (<170 lines): Always-on map of all 85 domains, counts, Experience Trees, and Robin Hogarth **`env: kind | hybrid | wicked`** tags.
> - **`data/roles.yaml`**: Exact lookup table of all **200+ `role:` profession slugs** and **`geo:` regional/market codes** — check here first so you never guess a role tag.
> - **`data/oracles.yaml`** (Layer 0): Off-the-shelf static-analyzer / linter / sanitizer rules (`slither`, `semgrep`, `shellcheck`, `squawk`, `ubsan`, `tsan`, `miri`, `bandit`, `stockfish`). **Run the CLI tool — never debate linter rules in prose.**
> - **`data/domains/<domain>.yaml`** (Layer 1A + 1B):
>   - `proof_mode: code_provable` + `harness:` — write and run a minimal PoC / proof / simulation instead of debating in prose.
>   - `proof_mode: informal_only` — real-world court, SEC, FDA, NTSB, trade, agency, ops & human postmortems.
>   - Check **`cue:`** (early warning symptom already visible before blowup), respect **`unless:`** boundaries, and apply **`instead:`** structural escapes.
> - **`trees/<domain>.yaml`**: Native nested YAML Experience Trees (`stage -> criterion -> walls[]` + STPA tags).

## Anti-Pattern Warning (`BENCHMARK.md` + ETH Zurich / IFScale)
1. **NEVER stuff narrow walls into Turn 1 before drafting ("Cage-First").** Blind A/B/C testing proved Cage-First causes **Cage Tunnel Vision** (`16.5` vs Vanilla `21.3`). Always draft the complete core design first, then prosecute it with `negative-space`.
2. **Pull only the top 10–15 relevant walls.** Never dump a full 250-wall file into context; grep with `-C 6` or slice the top Diamond S3 block.

## Workflow: Orient → Draft → Hybrid Prosecutor → Repair → Writeback / Poka-Yoke

### 1. Orient (`index.yaml` + `roles.yaml` + Layer 0 Oracles)
```bash
cat data/index.yaml
rg -i "<profession|industry|country>" data/roles.yaml
rg -i -C 3 "<tech/domain keywords>" data/oracles.yaml | head -n 40
```
- Note the domain's **`env:`** (`kind`, `hybrid`, or `wicked`).
- Commit to executing any matched Layer 0 CLI tool directly.
- Draft a complete, practically deployable core design first (or, if collaborating with a live human domain expert, use **ShadowBox Interrogation** below).

### 2. Pull Top 10–15 Triggered Walls
```bash
# Exact role: or geo: grep (using slugs found in data/roles.yaml)
rg -i -C 6 "role: first_time_founder$" data/domains/ | head -n 100
rg -i -C 6 "geo: (US|CN|DE|EU|RU|UAE)" data/domains/ | head -n 100

# Keyword grep inside a target domain YAML
rg -i -C 6 "<keyword1>|<keyword2>" data/domains/<domain>.yaml | head -n 100

# Top Diamond S3 walls sit at the very top of every domain YAML file
head -n 100 data/domains/<domain>.yaml

# Single Experience Tree stage in native YAML
rg -A 60 "stage: 05_pricing_packaging" trees/sales.yaml

# Optional structured slice via yq
yq '.walls | map(select(.surprisal == 3 and .proof_mode == "code_provable")) | .[:12]' data/domains/cryptography_math_protocols.yaml
```

### 3. Hybrid Prosecution — Calibrated by `env: kind` vs `env: wicked`
Audit the draft across three axes simultaneously (plus project-local `.negspace/local.yaml` if present):
- **Open Audit:** Catch general architectural, legal, security, economic, and deployability flaws (never collapse into box-checking only retrieved walls).
- **Early Warning Scan (`cue:`):** Check whether any retrieved wall's `cue:` symptom is *already* present in the current codebase, deal, contract, or system state.
- **If `env: kind` (or `proof_mode: code_provable`):** Treat triggered walls as hard invariant laws. Do not rationalize around them — reproduce/falsify via the named `harness` or deterministic CLI tool.
- **If `env: wicked` (or `proof_mode: informal_only`):**
  - Flag a wall **only** when its `if:` regime genuinely fires, `unless:` does **not** exempt the current situation, and the repair is practically buildable.
  - Watch explicitly for **Normalization of Deviance** (Diane Vaughan): *"we ignored this signal twice before and survived"* is evidence of deferred catastrophe, not safety.
  - Prefer small, cheap, reversible bets (**Dewey trying/undergoing**) that buy real feedback before scaling irreversible commitments.

### 4. Active Expert Interrogation (ShadowBox / Critical Decision Method)
When working with a human practitioner or domain specialist, **do NOT ask open-ended questions** (*"list all your edge cases/constraints"* — blocked by Polanyi's Paradox). Instead:
1. Present a **concrete, slightly aggressive draft** (architecture, pricing, contract clause, or trade procedure).
2. Let **Recognition over Recall** trigger their tacit boundary (*"NO — we never do X here because Y"*).
3. Ask two pinpoint follow-ups: *"What early `cue:` warns you it's happening?"* and *"When (`unless:`) is it actually safe to break that rule?"*
4. Log the captured wall immediately to `.negspace/local.yaml`.

### 5. Structural Repair, Failure Writeback & Shingo *Poka-Yoke* Compilation
- Repair every confirmed kill structurally using `instead:` where applicable without dropping baseline fundamentals.
- **Mandatory Failure Writeback (Schank / Dewey):** Whenever real execution, production, or a human expert uncovers a new non-obvious failure mode, append a clean YAML entry (`id`, `if`, `cue`, `forbid`, `unless`, `instead`, `why`, `proof`) to project-local **`.negspace/local.yaml`** and grep it on every future audit.
- **Shingo *Poka-Yoke* Rule:** Prose memory is a fallback, not the end state. Whenever a recurring scar can be detected mechanically (test assertion, schema validator, type check, linter rule, pre-commit hook, CI gate), **compile it into code** so the mistake becomes impossible to ship.
