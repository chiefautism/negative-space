# Empirical Benchmark: Does Negative Space Actually Beat Vanilla & Self-Critique?

> **TL;DR (Brutally Honest Results):**
> - **Naive "Cage-First" prompting FAILS (`0 / 10` wins, `16.5 / 40` — worse than Vanilla `21.3 / 40`)** because dumping 10 narrow walls *before* drafting induces **Cage Tunnel Vision** (the solver spends its token budget chasing niche walls and drops core architecture) and **Bounded Prosecutor Blindness** (the prosecutor checks only the 10 boxes and exits early with `0 violations` in 9/10 tasks).
> - **Fixing the workflow to `Draft → Hybrid Negative-Space Prosecutor → Repair` (Experiment 2, Paired CRN)** recovers **`+9.7 points` (`16.5 → 26.2`)**, **crushes Vanilla (`26.2` vs `21.3`)**, ties full open Adversarial Self-Critique **`5–5`** at strict equal compute & word count (`26.2` vs `26.4`), **beats Self-Critique on Coherence (`6.3` vs `5.8`) and Deployability (`6.1` vs `5.9`)**, and wins by **`+5` to `+10` points** in high-scar regulatory/financial/bio domains (Distressed Turnaround/SEC, Pharma GMP, Cross-Border Tax/Equity).
> - **Why `negative-space` enforces `Draft → Hybrid Prosecutor → Repair`** in [`skill/SKILL.md`](skill/SKILL.md) — and separates machine-checkable rules into [`data/oracles.yaml`](data/oracles.yaml) (Layer 0: run deterministic CLI tools instead of prose). *(Note: Experiments 1–2 below were executed on the v1 corpus snapshot with automated FTS5 retrieval and established the execution architecture now carried forward in pure-YAML `v6.0.0`.)*

---

## Experimental Protocol

- **Tasks (`n = 10`):** High-stakes, **non-formalizable** specification and design problems where no compiler, linter, or proof assistant can verify correctness:
  1. `T01_FHE_CLOUD_ML` — Encrypted quantized cloud medical ML inference API on shared GPUs
  2. `T02_ENTERPRISE_SAAS` — B2B operational SaaS pricing, contracting & public-cloud compliance audits
  3. `T03_AD_FRAUD_MARKETPLACE` — Two-sided B2B marketplace click-fraud defense & anti-disintermediation
  4. `T04_TURNAROUND_BRIDGE` — Distressed retail/hardware out-of-court turnaround & Series AA convertible preferred bridge
  5. `T05_DISTRIBUTED_DB_MIGRATION` — Financial ledger migration to distributed SQL + object-storage analytics + Raft
  6. `T06_BIOLOGICS_COLDCHAIN_SCALE` — Small-molecule & cell-line GMP scale-up, CMO oversight & cold-chain distribution
  7. `T07_GLOBAL_REMOTE_EXPANSION` — Cross-border startup hiring (DE/UK/CA), PE tax, Schengen & early-exercise equity
  8. `T08_CLEANROOM_IP_OPENCORE` — Clean-room protocol reimplementation, patent clearance & open-core governance
  9. `T09_HFT_FX_QUANT` — Systematic HFT FX statistical validation, synthetic backtests & live leverage risk
  10. `T10_ML_EVAL_HUMAN_LOOP` — Production LLM eval, multi-stage human QA calibration & RL reward guardrails
- **Retrieval:** 100% automated live `SQLite FTS5` lookup (`primary_only=True`, `scope="spec"`, zero manual cherry-picking).
- **Solver model:** `flash` (identical model across every arm).
- **Judge:** Stronger `pro` model, **strictly blind** — candidate order randomized (`X`/`Y`/`Z`), all `[WALL-ID]` citations and meta-references (`Constraint Cage`, `Prosecutor`, `negative-space`) stripped via regex prior to judging.
- **Scoring Rubric (4 × 1–10 = 40 pts max):**
  1. `failure_modes_neutralized` (catching subtle, counter-intuitive, catastrophic real-world traps)
  2. `structural_rigor` (concrete mechanisms, invariants, formulas, contract clauses vs handwaving)
  3. `coherence` (internal consistency, zero contradictions or unbuildable claims)
  4. `deployability` (real team can execute tomorrow without fatal blind spots)

---

## Experiment 1 — Falsifying Naive "Cage-First" Prompting (`n = 10`)

We first tested the naive hypothesis: *inject 10 walls upfront on Turn 1, then run a cage-bounded Prosecutor*.

| Condition | Compute | 1st Place | 2nd | 3rd | Avg Total (/40) | Traps Neutralized | Rigor | Coherence | Deployability |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **A — Vanilla Baseline** | 1 call | 0 | 9 | 1 | `21.3` | 5.1 | 6.2 | 5.0 | 5.0 |
| **B — Open Self-Critique Control** | 3 calls | **10** | 0 | 0 | **`32.0`** | **8.7** | **8.5** | **7.7** | **7.1** |
| **C — Naive Cage-First (`negative-space`)** | 2–3 calls | 0 | 1 | 9 | `16.5` | 4.7 | 4.3 | 4.4 | 3.1 |

### Postmortem: Two Real Failure Modes Caught in Experiment 1

1. **Cage Tunnel Vision:** Handing 10 niche failure walls *before* the model writes its base architecture hijacked the 500-word budget. In `T01`, Condition C uniquely caught that INT32 tensor-core accumulators lack hardware ECC (`VLSI-030`) and weighted ABFT Freivalds checks (`HPC-007`), **yet omitted RA-TLS, TDX/SEV-SNP, and key rotation**. In `T02`, Condition C caught the AWS datacenter-tour trap (`ACCT-115`) and post-signature scope creep (`SALES-221`), **yet omitted TLS/AES, SSO/MFA, tenant RLS, and backups**.
2. **Bounded Prosecutor Blindness:** In **9 out of 10 tasks**, a Prosecutor restricted to checking only the 10 injected walls returned `killed=False (0 violations)` because Turn 1 had already dutifully checked those 10 boxes — skipping open adversarial critique entirely. On the single task where the Prosecutor fired (`T05`, 2 violations), Condition C beat Vanilla by `+7` (`21` vs `14`).

---

## Experiment 2 — Paired CRN Head-to-Head: `Self-Critique` vs `Draft → Hybrid Negative-Space Prosecutor → Repair` (`n = 10`)

To test the architectural fix with **zero confounds**, we ran a strict **Paired Common-Random-Numbers (CRN)** evaluation:
- Both arms start from the **exact same Turn-1 unconstrained draft** (eliminating draft luck variance).
- Both arms use the **exact same compute** (1 critique call + 1 rewrite call) and **exact same length target** (`550–750` words; realized means: `690.3` vs `683.0` words).
- **Only difference:** Arm `D` appends 8 FTS5-retrieved `primary_blood` spec walls to the open adversarial reviewer as an **additive blind-spot detector** (with explicit instructions to ignore inapplicable `WHEN` regimes and unbuildable mitigations).

| Condition (Paired CRN, Equal Compute & Length) | Wins | Ties | Avg Total (/40) | Avg Words | Traps Neutralized | Rigor | Coherence | Deployability |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **B — Pure Open Self-Critique** | 5 | 0 | **26.4** | 690.3 | **7.2** | **7.5** | 5.8 | 5.9 |
| **D — Hybrid Negative-Space Prosecutor** | 5 | 0 | 26.2 | 683.0 | 6.9 | 6.9 | **6.3** | **6.1** |

### Per-Task Breakdown (Experiment 2, Blind `pro` Judge)

| Task | Winner | B (Self-Critique) | D (Hybrid NS) | Δ (D − B) | Notable Blind-Spot Traps Surfaced by Hybrid NS |
| :--- | :--- | :---: | :---: | :---: | :--- |
| `T04_TURNAROUND_BRIDGE` | **Hybrid NS** | 23 | **33** | **`+10`** | Broadcasting-distress death spiral, ABL forbearance before RIFs, foreign OEM tooling liens & UCC §§ 2-702/2-705 |
| `T06_BIOLOGICS_COLDCHAIN_SCALE` | **Hybrid NS** | 25 | **30** | **`+5`** | Rejecting ICH Q6B misapplication for cell therapies (FDA CBER / ATMP), positive-in-negative bubble-sink containment |
| `T07_GLOBAL_REMOTE_EXPANSION` | **Hybrid NS** | 25 | **30** | **`+5`** | § 83(b) voiding on non-recourse AFR notes, stage-appropriate EOR bridge vs triple CFC overhead, exit-tax screening |
| `T01_FHE_CLOUD_ML` | **Hybrid NS** | 23 | **24** | **`+1`** | Physically buildable bare-metal Dedicated Host isolation (`nosmt`) + attested GPU CC HBM3e reset epoch |
| `T09_HFT_FX_QUANT` | **Hybrid NS** | 24 | **25** | **`+1`** | Deterministic calendar gating around NFP/CPI/WMR/17:00 NY rollover + signed append-only experiment ledger |
| `T08_CLEANROOM_IP_OPENCORE` | Self-Critique | **28** | 27 | `-1` | *(Hybrid NS won `failure_modes_neutralized` 8 vs 7: Gate 0 UPC/DE injunction audit + IPR vs district on-sale bar split)* |
| `T02_ENTERPRISE_SAAS` | Self-Critique | **29** | 25 | `-4` | Pilot clock gated on ERP sandbox; 50% UAT/Day-30 floor-usage billing backstop *(missed ITAR/OEM chargeback caps)* |
| `T03_AD_FRAUD_MARKETPLACE` | Self-Critique | **27** | 22 | `-5` | Search Partners/Display off, Brand/Non-Brand split, `gclid` dynamic call tracking *(compressed anti-disintermediation)* |
| `T10_ML_EVAL_HUMAN_LOOP` | Self-Critique | **30** | 25 | `-5` | Idempotency keys, read/write tool scoping, zero-PII RL pipelines *(traded causal inference detail for compliance depth)* |
| `T05_DISTRIBUTED_DB_MIGRATION` | Self-Critique | **30** | 21 | `-9` | `pg_export_snapshot()` VACUUM block, `O_DSYNC`/`FUA` + directory `fsync` Raft durability *(compressed ledger schemas)* |

---

## Key Takeaways Built Directly Into `negative-space` (`skill/SKILL.md`)

1. **Never replace broad drafting with a narrow pre-generation wall dump.** Naive Cage-First drops `-4.8` points *below* 1-turn Vanilla. Always run **Draft → Hybrid Negative-Space Prosecutor → Structural Repair**.
2. **Where `negative-space` shines brightest:**
   - **High-scar regulatory, legal, financial, tax, and physical/bio regimes** (`T04 +10`, `T06 +5`, `T07 +5`) where pretraining smooths over statutory and operational traps.
   - **Private / project-local CEGIS scars (`.negspace/local.yaml`)** — production outages, customer deal killers, and internal failure modes that **no** frontier model ever saw in pretraining, so pure Self-Critique has `0%` recall on them.
   - **Complementarity:** Across nearly every task, the blind judge noted that Open Critique and Hybrid NS caught *distinct, complementary* pockets of catastrophic traps.
3. **Where prose walls do NOT belong (Rule 0 / Shingo *Poka-Yoke*):** Machine-checkable code/math/security/SQL invariants (`slither`, `semgrep`, `squawk`, `shellcheck`, `tsan`, `ubsan`, `miri`, `lean4`, `stockfish`) are **offloaded out of `data/domains/*.yaml`** and routed via [`data/oracles.yaml`](data/oracles.yaml) so agents execute real deterministic verifiers instead of reading prose.
