# negative-space

> **Experience = Compiled Negative Space** — with a **Metrics Tree** where a metric exists (Constrained Breakthrough Optimization), or **Minimal Criterion + Free Exploration** where no metric exists (taste, dating, art, life).  
> Read the full **[`THESIS.md`](THESIS.md)** · **[`EPISTEMIC_AUDIT.md`](EPISTEMIC_AUDIT.md)** · **[`trees/`](trees/README.md)** · Companion to [`chiefautism/agent-primitives`](https://github.com/chiefautism/agent-primitives)

**`12,393`** distilled walls (**`100%` primary blood · `0%` Wikipedia**) strictly partitioned into **`3,567` code-provable (`28.8%`, [`data/code_provable.jsonl`](data/code_provable.jsonl))** + **`8,826` irreducible informal-only (`71.2%`, [`data/informal.jsonl`](data/informal.jsonl))** · **`2,816` Diamond S3** ([`data/diamond.jsonl`](data/diamond.jsonl)) · **`509`** offloaded static CLI oracle routes (**`36`** tools) · **`6,074`** obvious & **`1,392`** Wikipedia walls purged · **`85`** domains · **`6,893`** verified source URLs · **zero dependencies**.

---

## Three-Layer Epistemic Architecture ([Full Audit → `EPISTEMIC_AUDIT.md`](EPISTEMIC_AUDIT.md))

Every single failure mode in the corpus is classified by **whether code can prove it** — so agents never waste tokens debating linter rules in prose, prove code-provable invariants with executable harnesses, and use mined text exclusively for irreducible real-world blood:

| Layer | Dataset | Count | What Breaks | Right Primitive |
| :--- | :--- | ---: | :--- | :--- |
| **Layer 0 — Static Tool Oracles** | [`data/oracle_routes.jsonl`](data/oracle_routes.jsonl) | **`509`** | Off-the-shelf static-analyzer bugs (SQLi, reentrancy, shell word-splitting, Postgres lock lint, UB sanitizers, chess tactics) | **Never mine or debate in prose.** Run deterministic CLI tools (`slither`, `squawk`, `shellcheck`, `tsan`, `ubsan`, `miri`, `semgrep`, `bandit`, `stockfish`) from [`agent-primitives`](https://github.com/chiefautism/agent-primitives). |
| **Layer 1A — Code-Provable Negative Space** | [`data/code_provable.jsonl`](data/code_provable.jsonl) | **`3,567` (`28.8%`)** | Deep protocol, math, ZK circuit, crypto attack, TLA+/DST consensus, SQL concurrency, SPICE/VLSI, FEA/physics, ML eval & quant-ruin traps missed by linters | **Tagged `proof_mode: "code_provable"` + exact `proof_harness`** (13 harnesses). Agents write and execute a minimal PoC, Lean 4 / Z3 / ProVerif proof, or physics/Monte-Carlo sim. |
| **Layer 1B — Irreducible Informal-Only** | [`data/informal.jsonl`](data/informal.jsonl) | **`8,826` (`71.2%`)** | Court rulings & contract clauses, SEC Ch.11/LBO bankruptcies, M&A collapses, FDA 483 / clinical / surgical sentinel events, NTSB/NASA/CSB org drift, sales/pricing/board & human dynamics | **No compiler exists.** Tagged `proof_mode: "informal_only"`. Mine primary postmortems and run **Draft → Hybrid Prosecutor → Repair** + `.negspace/local.jsonl` CEGIS memory. |

## Flagship Domain Experience Trees ([Browse `trees/` →](trees/README.md))

Instead of flat piles of disconnected `DON'T` rows, flagship domains are also organized into **Experience Trees** hanging every verified wall directly onto its decision/metrics backbone + STPA failure mode (`OMITTED` / `WRONG-REGIME` / `BAD-TIMING` / `OVERDONE`), covering both **Regime A (Metric Exists)** and **Regime B (No Scalar Metric / Minimal Criterion)**:

- [**B2B Sales, Pricing & Revenue Architecture**](trees/sales.md) — 8-stage Winning-by-Design Bowtie + David Skok SaaS Unit Economics
- [**Venture Capital, Cap Tables, Governance & M&A**](trees/fundraising_vc_ma.md) — 6-stage Startup Capital & M&A Lifecycle
- [**Cryptographic Protocols, ZK Circuits, FHE & Impl**](trees/cryptography_math_protocols.md) — 7-layer Code-Provable Crypto Engineering Stack
- [**Social Dynamics, Attraction, Trust & Calibration**](trees/dating_social.md) — 6-stage Metric-Free Minimal Criterion / Gottman & Calibration Tree

## Empirical Benchmark ([Full Report → `BENCHMARK.md`](BENCHMARK.md))

We ran two strictly blind (`pro`-judged, anonymized X/Y/Z, stripped wall IDs) benchmarks across 10 hard non-formalizable design tasks:

- **Experiment 1 falsified Naive "Cage-First" prompting (`0/10` wins, `16.5/40` vs Vanilla `21.3/40` vs Self-Critique `32.0/40`):** dumping 10 narrow walls *before* drafting induces **Cage Tunnel Vision** (chasing niche walls while dropping baseline architecture) and **Bounded Prosecutor Blindness** (`0 violations` in 9/10 tasks).
- **Experiment 2 (Paired CRN, identical Turn-1 draft, equal 3-call compute & ~685-word budget) validated `Draft → Hybrid Negative-Space Prosecutor → Repair`:** recovered **`+9.7 pts` (`16.5 → 26.2`)**, crushed Vanilla (`26.2` vs `21.3`), tied full open Self-Critique **`5–5`** (`26.2` vs `26.4`), **beat Self-Critique on Coherence (`6.3` vs `5.8`) and Deployability (`6.1` vs `5.9`)**, and won by **`+10` / `+5` / `+5`** in high-scar regulatory/financial/pharma regimes (SEC Turnaround, Pharma GMP, Cross-Border Tax/Equity).
- `negspace loop` and [`skill/SKILL.md`](skill/SKILL.md) implement this proven **Draft → Hybrid Prosecutor → Repair** workflow by default.

## Quickstart: Pure Data (`rg` / `duckdb`) + Spatio-Temporal YAML Compiler & Agent Exporter

Pure canonical JSONL data (no 85-file Markdown mirror bloat, no embeddings, no MCP server) + a zero-dependency SQLite FTS5 **Spatio-Temporal Runtime Compiler** (`<15 ms` warm queries) that emits focused **10–15 wall YAML guides wrapped in `<constraints>...</constraints>`** (avoiding IFScale / ETH Zurich context rot) and exports drop-in rule packs for Claude Code, Cursor, and AAIF Skills in one command:

```bash
git clone https://github.com/chiefautism/negative-space.git && cd negative-space
pip install -e .   # optional (or run `PYTHONPATH=src python3 -m negspace`)

# 0. Direct agent grep / duckdb over pure canonical JSONL slices
rg -i "fiat-shamir|ckks|halo2|disintermediation|fsync" data/diamond.jsonl
duckdb -c "SELECT proof_harness, count(*) FROM 'data/code_provable.jsonl' GROUP BY 1 ORDER BY 2 DESC;"
duckdb -c "SELECT id, domain, dont FROM 'data/informal.jsonl' WHERE surprisal = 3 AND domain = 'law_contracts' LIMIT 15;"

# 1. Spatio-Temporal Runtime Compiler (default: tight YAML wrapped in <constraints>...</constraints>)
negspace cage "ZK circuit Fiat-Shamir transcript under-constrained witness" --proof-mode code_provable --top 12
negspace cage "B2B SaaS checkout waitlist and subscription pricing" --domain sales --stage pricing --compact --top 12
negspace cage "Solidity staking vault division rounding and Postgres migration locking" --format yaml --top 10

# 2. One-command export to Claude Code (.claude/rules/*.md), Cursor (.cursor/rules/*.mdc), and AAIF SKILL.md
negspace export --target claude-rules --domain defi_web3_smart_contracts --goal "vault oracle & ERC20" --paths "**/*.sol" --out-dir .
negspace export --target cursor-mdc   --domain databases_storage_internals --goal "Postgres migrations & MVCC" --globs "**/*.sql" --out-dir .
negspace export --target skill        --domain sales --stage pricing --goal "B2B SaaS pricing" --out-dir .
negspace export --target all          --domain cryptography_math_protocols --stage zk_circuits --out-dir .

# 3. Proven 3-step Draft -> Hybrid Negative-Space Prosecutor -> Repair loop
negspace loop "Design a cloud encrypted medical ML inference API" --scope spec --top 10 --mode prompt
negspace loop "Design a distressed hardware turnaround bridge" --proof-mode informal_only --scope spec --top 10 --mode claude

# 4. Active Constraint Acquisition (QUACQ) + Goldratt/TRIZ breakthrough interrogation pack
negspace elicit "Optimize B2B SaaS pricing from $50k to $500k ACV" --metric "Net New ARR & NRR" --domain sales --stage pricing
negspace elicit "First-date pacing and attraction calibration" --no-metric --domain dating_social --stage texting

# 5. Layer-0 CLI oracles & project-local CEGIS memory
negspace oracles "Rust unsafe pointer aliasing and shell word splitting"
negspace add --local --domain programming --subdomain cache_stampede --tier S --surprisal 3 \
  --proof-mode code_provable --harness tla_dst_chaos \
  --dont "..." --when "..." --why "..." --proof "..." --source-url "local://postmortem-42"
```

Drop [`skill/SKILL.md`](skill/SKILL.md) into your agent's skills directory for automatic **Three-Layer Epistemic Rule** enforcement.

## All 85 Domains (6 Pillars — Query via `rg` or `--domain <slug>`)

| Pillar | Slug | Domains | Walls | Code-Provable | Informal-Only | Diamond S3 | Scope |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| **Computing, Math & Security** | `01-computing-and-math` | 15 | **3,407** | 2,384 (70.0%) | 1,023 | 870 | Mathematics, distributed systems, compilers/UB, databases, GPU/HPC, cryptography, AppSec, DeFi, ML & networks |
| **Engineering, Hardware & Physical World** | `02-engineering-and-physical` | 23 | **2,896** | 599 (20.7%) | 2,297 | 630 | Space, aviation, robotics, optics, VLSI, electrical, grids, oil/gas, chemistry, metallurgy, mining, auto, rail, maritime, real estate & crisis physics |
| **Business, Finance, Sales & Law** | `03-business-and-markets` | 16 | **2,819** | 191 (6.8%) | 2,628 | 692 | SEC bankruptcies, accounting forensics, VC/M&A, marketplaces, sales, marketing, UX, retail, hiring, contracts, IP/antitrust, investing, insurance & global taxes |
| **Strategy, Game Theory & Institutions** | `04-strategy-and-institutions` | 8 | **720** | 219 (30.4%) | 501 | 194 | Macroeconomics, governance, intelligence/OSINT, game theory, poker/risk, chess/esports, military strategy & formal logic |
| **Media, Communication & Craft** | `05-media-and-craft` | 10 | **934** | 147 (15.7%) | 787 | 159 | Public speaking, PR crises, academic publishing, game dev, audio/music, film/visuals, writing, archival decay, localization & effective aid |
| **Biology, Medicine & Human Dynamics** | `06-biology-and-human` | 13 | **1,617** | 27 (1.7%) | 1,590 | 271 | Clinical trials, surgery, clinical specialties, pharma/wet-lab, veterinary, nutrition, food/agriculture, survival, athletics, burnout, learning, parenting & dating/social |

<details>
<summary><strong>Computing, Math & Security</strong> — 15 domains · 3,407 walls (2,384 code-provable · 1,023 informal · 870 Diamond S3)</summary>

| Domain | `--domain` Slug | Walls | Code-Provable | Informal-Only | Diamond S3 | Focus |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| **Mathematics, Statistics & Optimization** | `math` | 317 | 302 | 15 | 122 | Counterexamples, paradoxes, false-proof obstructions & numerical traps |
| **Programming & Distributed Systems** | `programming` | 252 | 123 | 129 | 45 | Outage postmortems, K8s, Postgres Don't-Do-This, FHE & concurrency |
| **Database Internals & Storage** | `databases_storage_internals` | 335 | 294 | 41 | 94 | Write skew, RAID write hole, XID wraparound, fsync lies, Raft/Paxos & LSM |
| **Cloud Infrastructure & SRE Outages** | `cloud_devops_sre_incidents` | 224 | 107 | 117 | 58 | CrowdStrike/Fastly/S3 outages, retry storms, blast radius & backpressure |
| **Compilers, UB & Formal Verification** | `compilers_pl_formal_verification` | 301 | 212 | 89 | 88 | Strict aliasing, Rustonomicon UB, memory ordering & SMT/spec loopholes |
| **GPU Kernels, HPC & ML Infra** | `gpu_hpc_distributed_ml_infra` | 117 | 78 | 39 | 22 | Warp divergence, bank conflicts, NUMA/false sharing & silent data corruption |
| **Cybersecurity, AppSec & OpSec** | `security_opsec` | 411 | 252 | 159 | 94 | OWASP hard walls, padding oracles, side-channels, auth/SQLi/SSRF & supply chain |
| **Cryptographic Protocols, ZK & MPC** | `cryptography_math_protocols` | 460 | 437 | 23 | 130 | Bleichenbacher, CRIME/POODLE/ROBOT, Fiat-Shamir, invalid-curve & RNG bugs |
| **Social Engineering & Corporate Fraud** | `cyber_social_engineering_fraud` | 87 | 11 | 76 | 24 | BEC/CEO fraud, Wirecard/Madoff, SIM swaps, homograph attacks & wash trading |
| **DeFi, Smart Contracts & MEV** | `defi_web3_smart_contracts` | 225 | 195 | 30 | 66 | Reentrancy, oracle manipulation, flash-loan exploits, weird ERC-20s & bridges |
| **AI, Machine Learning & Data Science** | `ai_ml_data` | 285 | 183 | 102 | 41 | Data leakage, reward hacking, benchmark Goodharting, model collapse & drift |
| **Networking, BGP, DNS, TCP & RF** | `telecommunications_networking_rf` | 105 | 59 | 46 | 32 | BGP hijacks, route leaks, bufferbloat, congestion collapse & multipath fading |
| **Semiconductors, VLSI & ASIC Tape-Out** | `semiconductors_vlsi_asic` | 110 | 74 | 36 | 25 | CDC metastability, hold-time violations, antenna effect, electromigration & yield |
| **Embedded Systems, RTOS & IoT** | `hardware_embedded_firmware` | 99 | 53 | 46 | 17 | Priority inversion, watchdog/brownout/DMA bugs, wear-leveling & OTA bricking |
| **Open Source & Platform Governance** | `open_source_communities_governance` | 79 | 4 | 75 | 12 | Maintainer burnout, XZ-style social engineering, license wars & bus factor |

</details>

<details>
<summary><strong>Engineering, Hardware & Physical World</strong> — 23 domains · 2,896 walls (599 code-provable · 2,297 informal · 630 Diamond S3)</summary>

| Domain | `--domain` Slug | Walls | Code-Provable | Informal-Only | Diamond S3 | Focus |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| **Physics & Hard Engineering** | `physics_engineering` | 103 | 56 | 47 | 40 | Aerospace, civil, structural, nuclear, thermal & control-system disasters |
| **Orbital Mechanics & Spacecraft** | `space_aerospace_orbital` | 152 | 55 | 97 | 45 | Kessler syndrome, Apollo/Soyuz, pogo oscillation, inverted G-switches & optics |
| **Piloting, IFR/IMC & ATC** | `aviation_piloting_atc` | 265 | 33 | 232 | 50 | Spatial disorientation, graveyard spiral, density altitude, icing & mode confusion |
| **Robotics, Control & Autonomous Vehicles** | `robotics_control_drones` | 89 | 45 | 44 | 16 | Integral windup, gimbal lock, Nyquist instability, Kalman divergence & sim2real |
| **Optics, Lasers & Photonics** | `optics_lasers_photonics` | 72 | 38 | 34 | 19 | Invisible IR retinal burns, back-reflection diode kill, fiber fuse & thermal lensing |
| **Electrical Engineering & Thermal** | `energy_hardware_ee` | 103 | 53 | 50 | 21 | Thermal runaway, ESD, latch-up, electromigration, corrosion, fatigue & PCB layout |
| **Power Grids, Blackouts & Dams** | `energy_grid_oil_renewables` | 145 | 71 | 74 | 38 | Duck curve, black-start, frequency collapse & Banqiao/Vajont/Oroville failures |
| **Oil & Gas, Offshore & Pipelines** | `oil_gas_offshore_pipelines` | 78 | 9 | 69 | 23 | Well blowouts, H2S olfactory fatigue, CUI corrosion, water hammer & hydrates |
| **Chemistry & Industrial Process Safety** | `chemistry_lab_industrial_safety` | 146 | 6 | 140 | 38 | US CSB explosions, exothermic runaway, dust/BLEVE, pyrophorics & lab fatalities |
| **Metallurgy, Welding & CNC Machining** | `metallurgy_welding_machining_cnc` | 116 | 16 | 100 | 23 | Stainless galling, work hardening, sensitization, hydrogen cold cracking & chatter |
| **Mining, Tailings Dams & Geotech** | `mining_geology_tunneling` | 70 | 21 | 49 | 17 | Brumadinho/Aberfan, soil liquefaction, firedamp, Lake Peigneur & subsidence |
| **Manufacturing & Medical Devices** | `manufacturing` | 223 | 6 | 217 | 31 | FDA device recalls, DFM/materials failures, tin whiskers, bullwhip & QA traps |
| **Automotive Mechanics & NHTSA Recalls** | `automotive_mechanics_transport` | 129 | 11 | 118 | 14 | Live NHTSA federal recalls, brake fade, hydrolock, lift-off oversteer & EVs |
| **Railways, Signaling & Freight** | `rail_transit_high_speed` | 71 | 28 | 43 | 17 | Sun kink buckling, Lac-Mégantic runaway, hot-box derailments & SPAD |
| **Naval Architecture & Shipping** | `maritime_naval_shipping` | 123 | 18 | 105 | 33 | Free surface effect, parametric rolling, bow-door capsizing & Vasa stability |
| **Supply Chain & Logistics Operations** | `supply_chain_logistics` | 161 | 19 | 142 | 38 | Cascading failures, JIT fragility, human factors, CRM & single points of failure |
| **Procurement & Vendor Management** | `supply_procurement_vendor_mgmt` | 103 | 4 | 99 | 28 | Boeing 787 outsourcing hollowing, vendor lock-in, lowballing & counterfeits |
| **Real Estate & Construction** | `real_estate_construction` | 235 | 41 | 194 | 41 | Structural collapses, defective materials, liens, zoning & leveraged busts |
| **Building Physics, Acoustics & HVAC** | `architecture_acoustics_hvac` | 110 | 17 | 93 | 12 | Thermal bridging, dew-point condensation, Legionella, room modes & fire codes |
| **Urban Planning & Civic Transit** | `urban_planning_transport` | 105 | 13 | 92 | 23 | Induced demand, Braess/Downs-Thomson paradoxes, bus bunching & megaprojects |
| **Wildfire, Forestry & Hydrology** | `forestry_wildfire_water_resources` | 89 | 22 | 67 | 22 | Fire-suppression fuel loads, levee effect, Flint lead chemistry & subsidence |
| **Emergency Response & Crowd Physics** | `crisis_emergency_disaster_response` | 106 | 13 | 93 | 26 | Crowd-crush shockwaves, normalcy bias, flashover/backdraft & grease fires |
| **Live Events, Festivals & Venues** | `real_world_ops_events_venues` | 102 | 4 | 98 | 15 | Fyre/Woodstock '99, single-tunnel bottlenecks, stage wind collapses & liability |

</details>

<details>
<summary><strong>Business, Finance, Sales & Law</strong> — 16 domains · 2,819 walls (191 code-provable · 2,628 informal · 692 Diamond S3)</summary>

| Domain | `--domain` Slug | Walls | Code-Provable | Informal-Only | Diamond S3 | Focus |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| **Business & Chapter 11 Bankruptcies** | `business_bankruptcy` | 289 | 15 | 274 | 66 | SEC Chapter 11 & Item 4.02 restatements, DIP cliffs & scaling deaths |
| **Corporate Accounting & Tax Audits** | `accounting_audit_forensics_tax` | 180 | 4 | 176 | 62 | WorldCom CapEx fraud, Repo 105, §6672 payroll liability, Wayfair & 1099s |
| **Venture Capital, Boards & M&A** | `fundraising_vc_ma` | 190 | 14 | 176 | 48 | SAFE dilution, liquidation preferences, bad megamergers, earnouts & deadlocks |
| **E-Commerce & Marketplaces** | `ecommerce_marketplaces_networks` | 118 | 17 | 101 | 27 | Disintermediation, cold-start failure, chargeback/return fraud & commingling |
| **Sales, Pricing & Negotiations** | `sales` | 258 | 13 | 245 | 42 | Enterprise deal killers, incentive distortions, freemium traps & ZOPA/BATNA |
| **Marketing, Branding & Growth** | `marketing` | 189 | 0 | 189 | 37 | Rebrand collapses, ad fraud, brand dilution, Osborne/Streisand & attribution |
| **Product Design, UX & Human Factors** | `product_ux_design` | 134 | 3 | 131 | 32 | Dark patterns, feature creep, mode errors, alarm fatigue & onboarding traps |
| **Restaurants, Retail & Franchising** | `hospitality_retail_restaurants` | 122 | 1 | 121 | 14 | Franchise cannibalization, loss-leader spirals, LBO debt & bad expansion |
| **Apparel, Textiles & Consumer Goods** | `fashion_textiles_apparel_consumer` | 122 | 14 | 108 | 18 | Vanity-sizing returns, sole hydrolysis, MOQ cash traps, CPSIA & crocking |
| **Hiring, Management & Org Design** | `hiring_management` | 149 | 4 | 145 | 26 | Broken incentives, interview traps, retention killers & org pathologies |
| **Law, Contracts & Corporate Governance** | `law_contracts` | 368 | 0 | 368 | 119 | 83(b), IP assignment, Revlon duties, veil piercing, non-competes & clauses |
| **Antitrust, Patents & Trademarks** | `antitrust_ip_patents_licensing` | 136 | 0 | 136 | 50 | Pre-filing disclosure destroying patents, genericide, naked licensing & GPL |
| **Investing, Trading & Financial Risk** | `investing_trading` | 203 | 69 | 134 | 56 | Leverage blowups, liquidity cliffs, backtest overfitting, options & wash sales |
| **Insurance & Actuarial Risk** | `insurance_actuarial_underwriting` | 150 | 30 | 120 | 43 | Death spirals, correlated catastrophes, LMX/CDS spirals & long-tail liability |
| **Personal Finance, Scams & Freelancing** | `personal_finance_career` | 118 | 7 | 111 | 17 | Predatory debt, scams, scope creep, non-payment & sequence-of-returns |
| **Immigration, Visas & Global Taxes** | `immigration_global_tax_mobility` | 93 | 0 | 93 | 35 | Substantial presence, PFIC/FATCA/exit-tax traps, Schengen 90/180 & PE |

</details>

<details>
<summary><strong>Strategy, Game Theory & Institutions</strong> — 8 domains · 720 walls (219 code-provable · 501 informal · 194 Diamond S3)</summary>

| Domain | `--domain` Slug | Walls | Code-Provable | Informal-Only | Diamond S3 | Focus |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| **Macroeconomics & Public Policy** | `economics_macro_policy` | 127 | 32 | 95 | 33 | Price controls, hyperinflation, Dutch disease, Jevons/Peltzman & Lucas critique |
| **Governance, Diplomacy & Institutions** | `diplomacy_governance_institutions` | 80 | 20 | 60 | 22 | Emergency-power capture, kleptocracy, sovereign defaults & voting traps |
| **Intelligence, OSINT & Counterintel** | `intelligence_osint_counterintel` | 87 | 29 | 58 | 22 | Mirror imaging, circular reporting (Curveball), stovepiping & OTP reuse |
| **Game Theory & Mechanism Design** | `negotiation_game_theory` | 148 | 48 | 100 | 47 | Dollar auction, hold-up, adverse selection, moral hazard & brinkmanship |
| **Poker, Betting & Tail Risk** | `poker_betting_decision_under_risk` | 83 | 39 | 44 | 18 | Tilt, Martingale ruin, reverse implied odds, non-ergodicity & resulting |
| **Chess, Esports & Competitive Play** | `chess_esports_competitive_strategy` | 41 | 14 | 27 | 13 | Zugzwang, poisoned pawns, back-rank blunders, hope chess & power creep |
| **Military Strategy & History** | `military_geopolitics` | 89 | 5 | 84 | 17 | Victory disease, mission creep, overextension & historical collapses |
| **Logic, Epistemology & Reasoning** | `philosophy_epistemology_reasoning` | 65 | 32 | 33 | 22 | Chesterton's fence, map-territory, motte-and-bailey & McNamara fallacy |

</details>

<details>
<summary><strong>Media, Communication & Craft</strong> — 10 domains · 934 walls (147 code-provable · 787 informal · 159 Diamond S3)</summary>

| Domain | `--domain` Slug | Walls | Code-Provable | Informal-Only | Diamond S3 | Focus |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| **Public Speaking & Rhetoric** | `public_speaking_persuasion_debate` | 59 | 7 | 52 | 11 | Gish gallop, split-attention slides (Tufte), frame adoption & burying the lede |
| **PR Crises & Reputation Warfare** | `pr_crisis_journalism_reputation` | 82 | 2 | 80 | 15 | Streisand traps, non-apologies, SLAPP backfires & fabrication scandals |
| **Academic Research & Peer Review** | `publishing_journalism_academic_research` | 88 | 16 | 72 | 19 | HARKing, predatory journals, salami slicing, paper mills & replication crises |
| **Game Dev, Film & Virtual Economies** | `gamedev_media_creator` | 129 | 29 | 100 | 26 | Netcode cheats, virtual hyperinflation, development hell & box-office flops |
| **Music Production & Audio Mastering** | `music_audio_production` | 90 | 22 | 68 | 18 | Phase cancellation, comb filtering, loudness war, tinnitus & 360 deals |
| **Film, Photography & Data Viz** | `photography_film_visual_design` | 163 | 9 | 154 | 16 | 180-degree rule, rolling shutter, moiré, metamerism & colorblind charts |
| **Writing, Storytelling & Craft** | `art_writing_craft_creativity` | 83 | 6 | 77 | 13 | Idiot plots, exposition dumps, flanderization, Chekhov's gun & committees |
| **Archival Decay & Conservation** | `archaeology_museums_archival_preservation` | 97 | 12 | 85 | 16 | Acidic paper, vinegar syndrome, nitrate fire, sticky-shed tape & bit rot |
| **Localization, Unicode & Culture** | `linguistics_translation_cross_culture` | 72 | 43 | 29 | 8 | Turkish İ/ı crash, mojibake, RTL/LTR bugs, MM/DD dates & face-loss norms |
| **Philanthropy, NGOs & Foreign Aid** | `philanthropy_nonprofits_effective_aid` | 71 | 1 | 70 | 17 | PlayPump, Scared Straight backfire, free-goods market crush & overhead myths |

</details>

<details>
<summary><strong>Biology, Medicine & Human Dynamics</strong> — 13 domains · 1,617 walls (27 code-provable · 1,590 informal · 271 Diamond S3)</summary>

| Domain | `--domain` Slug | Walls | Code-Provable | Informal-Only | Diamond S3 | Focus |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| **Clinical Trials & Medicine** | `bio_medicine` | 162 | 16 | 146 | 41 | Terminated Phase 3 trials, FDA drug recalls, surrogate endpoints & biases |
| **Surgery, Anesthesia & Diagnostics** | `surgery_clinical_diagnostics` | 220 | 2 | 218 | 31 | Wrong-site surgery, intrathecal vincristine, malignant hyperthermia & sepsis |
| **Dentistry, Ophthalmology & Derm** | `dentistry_ophthalmology_derm` | 101 | 0 | 101 | 16 | Bisphosphonate jaw necrosis, tap-water lens keratitis & steroid withdrawal |
| **Pharma Manufacturing & Wet-Lab** | `pharma_wetlab_bioprocessing` | 108 | 0 | 108 | 25 | Ritonavir polymorphism, HeLa/Mycoplasma contamination, GMP & cold chain |
| **Veterinary, Pets & Livestock** | `veterinary_animal_husbandry` | 117 | 0 | 117 | 14 | Xylitol dog lethality, lilies/permethrin in cats, bloat/GDV & biosecurity |
| **Nutrition & Drug Interactions** | `nutrition_metabolism_longevity` | 78 | 0 | 78 | 17 | Refeeding syndrome, grapefruit CYP3A4 toxicity & lethal withdrawals |
| **Food Safety, Agriculture & Ecology** | `agriculture_food_ecology` | 164 | 1 | 163 | 18 | Monoculture collapse, FDA food recalls, botulism & invasive species |
| **Survival & Extreme Environments** | `travel_survival_expeditions` | 150 | 3 | 147 | 28 | Summit fever, HACE/HAPE, avalanche heuristics, hypothermia & rip currents |
| **Sports Science & Biomechanics** | `sports_athletics_biomechanics` | 110 | 2 | 108 | 17 | ACL/Achilles rupture mechanics, RED-S, second-impact concussion & cutting |
| **Burnout, Addiction & Habits** | `mental_health_burnout_habits` | 112 | 0 | 112 | 16 | Allostatic load, variable-ratio loops, hyperbolic discounting & rumination |
| **Learning, Academia & Cognition** | `education_performance` | 85 | 0 | 85 | 21 | Munger misjudgment biases, sleep debt, Dunning-Kruger & planning fallacy |
| **Parenting & Child Development** | `parenting_pedagogy_child_dev` | 93 | 3 | 90 | 12 | Whole-language failures, learned helplessness, fixed-mindset praise & SIDS |
| **Social Dynamics, Dating & Relations** | `dating_social` | 117 | 0 | 117 | 15 | Attraction/trust killers, Gottman/reactance/limerence/attachment & calibration |

</details>

## Repository Layout (Pure Data + Runtime Compiler)

```text
negative-space/
├── data/
│   ├── diamond.jsonl        # 2,816 counter-intuitive Diamond S3 walls only (agent fast-scan concentrate)
│   ├── code_provable.jsonl  # 3,567 code-provable walls tagged with 13 executable proof harnesses
│   ├── informal.jsonl       # 8,826 irreducible informal-only postmortem/court/SEC/FDA/org walls
│   ├── constraints.jsonl    # 12,393 unified 100% primary-blood corpus (0% Wikipedia, 6,074 obvious purged)
│   ├── oracle_routes.jsonl  # 509 offloaded static-analyzer rules routed to 36 deterministic CLI tools
│   ├── tree_maps.json       # Decision-tree stage & STPA failure-mode mappings for flagship Experience Trees
│   └── manifest.json        # Compact taxonomy, epistemic split & Diamond S3 stats
├── trees/                   # Flagship Domain Experience Trees (Metrics Tree / Minimal Criterion + STPA tags)
├── src/negspace/            # Zero-dependency SQLite FTS5 engine, Spatio-Temporal YAML compiler & agent exporter
├── skill/SKILL.md           # Drop-in agent skill (Three-Layer Epistemic Rule + Draft -> Hybrid Prosecutor -> Repair)
├── scripts/
│   ├── build.py             # Rebuilds splits, EPISTEMIC_AUDIT.md, manifest.json, README.md & llms.txt
│   ├── build_trees.py       # Rebuilds flagship Domain Experience Trees from constraints.jsonl + tree_maps.json
│   ├── harvest_yt.py        # Batch YouTube practitioner harvester (`yt-dlp` + proxy rotation + dedup)
│   └── verify.py            # Strict CI check (schema, epistemic parity, YAML validity, anti-injection hygiene)
├── THESIS.md                # Unified thesis: Metrics Tree + Negative Space, Minimal Criterion, AlphaEvolve Gap & QUACQ
├── EPISTEMIC_AUDIT.md       # Full 3-layer epistemic breakdown across 13 harnesses & 85 domains
├── BENCHMARK.md             # Honest blind A/B/C + Paired CRN empirical evaluation
├── SOURCES.md               # Verified open registry of primary-blood failure archives & prior art
├── llms.txt                 # Agent-ready subdomain-indexed map
└── pyproject.toml
```

## Schema (`data/constraints.jsonl`)

```json
{
  "id": "CRYPTO-041",
  "pillar": "01-computing-and-math",
  "domain": "cryptography_math_protocols",
  "subdomain": "fiat_shamir_frozen_heart",
  "signal_tier": "S",
  "source_kind": "primary_blood",
  "verifiability": "partial_sim",
  "proof_mode": "code_provable",
  "proof_harness": "zk_circuit_poc",
  "surprisal": 3,
  "scope": "spec",
  "dont": "NEVER omit public inputs or initial commitment elements from the Fiat-Shamir transcript hash before deriving challenge scalars.",
  "when": "Compiling an interactive zero-knowledge proof (Bulletproofs, Plonk, Girault) into a non-interactive proof via Fiat-Shamir.",
  "why_it_breaks": "A malicious prover can compute challenge values first and forge valid-looking proofs for arbitrary false statements without knowing a witness.",
  "proof": "Trail of Bits Frozen Heart vulnerability disclosure across Bulletproofs, Plonk, and Girault implementations.",
  "source_url": "https://blog.trailofbits.com/2022/04/13/part-1-coordinated-disclosure-of-vulnerabilities-affecting-girault-bulletproofs-and-plonk/"
}
```

## Verification & License

Run `python3 scripts/verify.py` to enforce valid `proof_mode` / `proof_harness` tagging, exact row-count parity across `constraints.jsonl`, `code_provable.jsonl`, `informal.jsonl`, `diamond.jsonl`, and `oracle_routes.jsonl`, zero Captain-Obvious (`surprisal=1`) leaks, zero Wikipedia leaks, zero static-oracle leaks, anti-injection Unicode/HTML hygiene, valid YAML compilation, unique IDs, and 100% domain coverage across `EPISTEMIC_AUDIT.md`, `manifest.json`, `README.md`, and `llms.txt`. Released under **CC0 1.0 Universal** (public domain).
