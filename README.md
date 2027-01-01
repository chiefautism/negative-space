# negative-space

> **Experience = Compiled Negative Space** — with a **Metrics Tree** where a metric exists (Constrained Breakthrough Optimization), or **Minimal Criterion + Free Exploration** where no metric exists (taste, dating, art, life).  
> Read the full **[`THESIS.md`](THESIS.md)** · **[`EPISTEMIC_AUDIT.md`](EPISTEMIC_AUDIT.md)** · **[`trees/`](trees/README.md)** · Companion to [`chiefautism/agent-primitives`](https://github.com/chiefautism/agent-primitives)

**`11,345`** distilled walls (**`100%` primary blood · `0%` Wikipedia**) strictly partitioned into **`3,458` code-provable (`30.5%`, [`data/code_provable.jsonl`](data/code_provable.jsonl))** + **`7,887` irreducible informal-only (`69.5%`, [`data/informal.jsonl`](data/informal.jsonl))** · **`2,419` Diamond S3** ([`data/diamond.jsonl`](data/diamond.jsonl)) · **`509`** offloaded static CLI oracle routes (**`36`** tools) · **`5,697`** obvious & **`1,392`** Wikipedia walls purged · **`85`** domains · **`6,259`** verified source URLs · **zero dependencies**.

---

## Three-Layer Epistemic Architecture ([Full Audit → `EPISTEMIC_AUDIT.md`](EPISTEMIC_AUDIT.md))

Every single failure mode in the corpus is classified by **whether code can prove it** — so agents never waste tokens debating linter rules in prose, prove code-provable invariants with executable harnesses, and use mined text exclusively for irreducible real-world blood:

| Layer | Dataset | Count | What Breaks | Right Primitive |
| :--- | :--- | ---: | :--- | :--- |
| **Layer 0 — Static Tool Oracles** | [`data/oracle_routes.jsonl`](data/oracle_routes.jsonl) | **`509`** | Off-the-shelf static-analyzer bugs (SQLi, reentrancy, shell word-splitting, Postgres lock lint, UB sanitizers, chess tactics) | **Never mine or debate in prose.** Run deterministic CLI tools (`slither`, `squawk`, `shellcheck`, `tsan`, `ubsan`, `miri`, `semgrep`, `bandit`, `stockfish`) from [`agent-primitives`](https://github.com/chiefautism/agent-primitives). |
| **Layer 1A — Code-Provable Negative Space** | [`data/code_provable.jsonl`](data/code_provable.jsonl) | **`3,458` (`30.5%`)** | Deep protocol, math, ZK circuit, crypto attack, TLA+/DST consensus, SQL concurrency, SPICE/VLSI, FEA/physics, ML eval & quant-ruin traps missed by linters | **Tagged `proof_mode: "code_provable"` + exact `proof_harness`** (13 harnesses). Agents write and execute a minimal PoC, Lean 4 / Z3 / ProVerif proof, or physics/Monte-Carlo sim. |
| **Layer 1B — Irreducible Informal-Only** | [`data/informal.jsonl`](data/informal.jsonl) | **`7,887` (`69.5%`)** | Court rulings & contract clauses, SEC Ch.11/LBO bankruptcies, M&A collapses, FDA 483 / clinical / surgical sentinel events, NTSB/NASA/CSB org drift, sales/pricing/board & human dynamics | **No compiler exists.** Tagged `proof_mode: "informal_only"`. Mine primary postmortems and run **Draft → Hybrid Prosecutor → Repair** + `.negspace/local.jsonl` CEGIS memory. |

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

## Quickstart (Direct `rg` / `duckdb` + Zero-Dependency SQLite FTS5 CLI)

No embeddings, no vector DBs, no MCP server bloat — flat JSONL slices plus a stdlib SQLite FTS5 CLI (`<15 ms` warm queries):

```bash
git clone https://github.com/chiefautism/negative-space.git && cd negative-space
pip install -e .   # optional (or run `PYTHONPATH=src python3 -m negspace`)

# 0. Direct agent bash / rg / duckdb queries over exact epistemic slices
rg -i "fiat-shamir|ckks|halo2|disintermediation|fsync" data/diamond.jsonl
duckdb -c "SELECT proof_harness, count(*) FROM 'data/code_provable.jsonl' GROUP BY 1 ORDER BY 2 DESC;"
duckdb -c "SELECT id, domain, dont FROM 'data/informal.jsonl' WHERE surprisal = 3 AND domain = 'law_contracts' LIMIT 15;"

# 1. Compile a Constraint Cage filtered by epistemic layer (code-provable vs informal-only)
negspace cage "ZK circuit Fiat-Shamir transcript under-constrained witness" --proof-mode code_provable --top 8
negspace cage "B2B enterprise SaaS pricing, M&A earnout, and cross-border PE tax" --proof-mode informal_only --scope spec --top 8
negspace cage "Solidity staking vault division rounding and Postgres migration locking" --top 8

# 2. Generate the proven 3-step Draft -> Hybrid Negative-Space Prosecutor -> Repair pack
negspace loop "Design a cloud encrypted medical ML inference API" --scope spec --top 8 --mode prompt
negspace loop "Design a distressed hardware turnaround bridge" --proof-mode informal_only --scope spec --top 8 --mode claude

# 2b. Active Constraint Acquisition (QUACQ) + Goldratt/TRIZ breakthrough interrogation pack
negspace elicit "Optimize B2B SaaS pricing from $50k to $500k ACV" --metric "Net New ARR & NRR" --domain sales
negspace elicit "First-date pacing and attraction calibration" --no-metric --domain dating_social

# 3. Query offloaded Layer 0 CLI oracle routes directly
negspace oracles
negspace oracles "Rust unsafe pointer aliasing and shell word splitting"

# 4. Project-local CEGIS memory: record an incident your repo hit so agents never repeat it
negspace add --local --domain programming --subdomain cache_stampede --tier S --surprisal 3 \
  --proof-mode code_provable --harness tla_dst_chaos \
  --dont "..." --when "..." --why "..." --proof "..." --source-url "local://postmortem-42"
```

Drop [`skill/SKILL.md`](skill/SKILL.md) into your agent's skills directory for automatic **Three-Layer Epistemic Rule** enforcement.

## Browse All 85 Domains (6 Pillars)

| Pillar | Directory | Domains | Walls | Code-Provable | Informal-Only | Diamond S3 | Scope |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| **Computing, Math & Security** | [`domains/01-computing-and-math/`](domains/01-computing-and-math/README.md) | 15 | **3,310** | 2,363 (71.4%) | 947 | 840 | Mathematics, distributed systems, compilers/UB, databases, GPU/HPC, cryptography, AppSec, DeFi, ML & networks |
| **Engineering, Hardware & Physical World** | [`domains/02-engineering-and-physical/`](domains/02-engineering-and-physical/README.md) | 23 | **2,583** | 540 (20.9%) | 2,043 | 505 | Space, aviation, robotics, optics, VLSI, electrical, grids, oil/gas, chemistry, metallurgy, mining, auto, rail, maritime, real estate & crisis physics |
| **Business, Finance, Sales & Law** | [`domains/03-business-and-markets/`](domains/03-business-and-markets/README.md) | 16 | **2,418** | 175 (7.2%) | 2,243 | 551 | SEC bankruptcies, accounting forensics, VC/M&A, marketplaces, sales, marketing, UX, retail, hiring, contracts, IP/antitrust, investing, insurance & global taxes |
| **Strategy, Game Theory & Institutions** | [`domains/04-strategy-and-institutions/`](domains/04-strategy-and-institutions/README.md) | 8 | **648** | 215 (33.2%) | 433 | 165 | Macroeconomics, governance, intelligence/OSINT, game theory, poker/risk, chess/esports, military strategy & formal logic |
| **Media, Communication & Craft** | [`domains/05-media-and-craft/`](domains/05-media-and-craft/README.md) | 10 | **896** | 139 (15.5%) | 757 | 144 | Public speaking, PR crises, academic publishing, game dev, audio/music, film/visuals, writing, archival decay, localization & effective aid |
| **Biology, Medicine & Human Dynamics** | [`domains/06-biology-and-human/`](domains/06-biology-and-human/README.md) | 13 | **1,490** | 26 (1.7%) | 1,464 | 214 | Clinical trials, surgery, clinical specialties, pharma/wet-lab, veterinary, nutrition, food/agriculture, survival, athletics, burnout, learning, parenting & dating/social |

<details>
<summary><strong>Computing, Math & Security</strong> — 15 domains · 3,310 walls (2,363 code-provable · 947 informal · 840 Diamond S3)</summary>

| Domain | Walls | Code-Provable | Informal-Only | Diamond S3 | Focus |
| --- | ---: | ---: | ---: | ---: | --- |
| [Mathematics, Statistics & Optimization](domains/01-computing-and-math/math.md) | 317 | 302 | 15 | 122 | Counterexamples, paradoxes, false-proof obstructions & numerical traps |
| [Programming & Distributed Systems](domains/01-computing-and-math/programming.md) | 239 | 122 | 117 | 44 | Outage postmortems, K8s, Postgres Don't-Do-This, FHE & concurrency |
| [Database Internals & Storage](domains/01-computing-and-math/databases-storage.md) | 335 | 294 | 41 | 94 | Write skew, RAID write hole, XID wraparound, fsync lies, Raft/Paxos & LSM |
| [Cloud Infrastructure & SRE Outages](domains/01-computing-and-math/cloud-sre.md) | 210 | 105 | 105 | 51 | CrowdStrike/Fastly/S3 outages, retry storms, blast radius & backpressure |
| [Compilers, UB & Formal Verification](domains/01-computing-and-math/compilers-ub.md) | 301 | 212 | 89 | 88 | Strict aliasing, Rustonomicon UB, memory ordering & SMT/spec loopholes |
| [GPU Kernels, HPC & ML Infra](domains/01-computing-and-math/gpu-hpc.md) | 117 | 78 | 39 | 22 | Warp divergence, bank conflicts, NUMA/false sharing & silent data corruption |
| [Cybersecurity, AppSec & OpSec](domains/01-computing-and-math/security-opsec.md) | 390 | 249 | 141 | 87 | OWASP hard walls, padding oracles, side-channels, auth/SQLi/SSRF & supply chain |
| [Cryptographic Protocols, ZK & MPC](domains/01-computing-and-math/crypto-protocols.md) | 460 | 437 | 23 | 130 | Bleichenbacher, CRIME/POODLE/ROBOT, Fiat-Shamir, invalid-curve & RNG bugs |
| [Social Engineering & Corporate Fraud](domains/01-computing-and-math/fraud-social-eng.md) | 81 | 10 | 71 | 22 | BEC/CEO fraud, Wirecard/Madoff, SIM swaps, homograph attacks & wash trading |
| [DeFi, Smart Contracts & MEV](domains/01-computing-and-math/defi-smart-contracts.md) | 225 | 195 | 30 | 66 | Reentrancy, oracle manipulation, flash-loan exploits, weird ERC-20s & bridges |
| [AI, Machine Learning & Data Science](domains/01-computing-and-math/ai-ml-data.md) | 263 | 178 | 85 | 39 | Data leakage, reward hacking, benchmark Goodharting, model collapse & drift |
| [Networking, BGP, DNS, TCP & RF](domains/01-computing-and-math/networking-bgp-rf.md) | 100 | 57 | 43 | 30 | BGP hijacks, route leaks, bufferbloat, congestion collapse & multipath fading |
| [Semiconductors, VLSI & ASIC Tape-Out](domains/01-computing-and-math/semiconductors-vlsi.md) | 99 | 68 | 31 | 18 | CDC metastability, hold-time violations, antenna effect, electromigration & yield |
| [Embedded Systems, RTOS & IoT](domains/01-computing-and-math/embedded-firmware.md) | 94 | 52 | 42 | 15 | Priority inversion, watchdog/brownout/DMA bugs, wear-leveling & OTA bricking |
| [Open Source & Platform Governance](domains/01-computing-and-math/open-source-governance.md) | 79 | 4 | 75 | 12 | Maintainer burnout, XZ-style social engineering, license wars & bus factor |

</details>

<details>
<summary><strong>Engineering, Hardware & Physical World</strong> — 23 domains · 2,583 walls (540 code-provable · 2,043 informal · 505 Diamond S3)</summary>

| Domain | Walls | Code-Provable | Informal-Only | Diamond S3 | Focus |
| --- | ---: | ---: | ---: | ---: | --- |
| [Physics & Hard Engineering](domains/02-engineering-and-physical/physics-engineering.md) | 76 | 43 | 33 | 22 | Aerospace, civil, structural, nuclear, thermal & control-system disasters |
| [Orbital Mechanics & Spacecraft](domains/02-engineering-and-physical/space-orbital.md) | 120 | 44 | 76 | 32 | Kessler syndrome, Apollo/Soyuz, pogo oscillation, inverted G-switches & optics |
| [Piloting, IFR/IMC & ATC](domains/02-engineering-and-physical/aviation-piloting.md) | 240 | 25 | 215 | 41 | Spatial disorientation, graveyard spiral, density altitude, icing & mode confusion |
| [Robotics, Control & Autonomous Vehicles](domains/02-engineering-and-physical/robotics-control.md) | 87 | 43 | 44 | 14 | Integral windup, gimbal lock, Nyquist instability, Kalman divergence & sim2real |
| [Optics, Lasers & Photonics](domains/02-engineering-and-physical/optics-lasers.md) | 72 | 38 | 34 | 19 | Invisible IR retinal burns, back-reflection diode kill, fiber fuse & thermal lensing |
| [Electrical Engineering & Thermal](domains/02-engineering-and-physical/electrical-hardware.md) | 103 | 53 | 50 | 21 | Thermal runaway, ESD, latch-up, electromigration, corrosion, fatigue & PCB layout |
| [Power Grids, Blackouts & Dams](domains/02-engineering-and-physical/power-grids-dams.md) | 121 | 61 | 60 | 29 | Duck curve, black-start, frequency collapse & Banqiao/Vajont/Oroville failures |
| [Oil & Gas, Offshore & Pipelines](domains/02-engineering-and-physical/oil-gas-pipelines.md) | 78 | 9 | 69 | 23 | Well blowouts, H2S olfactory fatigue, CUI corrosion, water hammer & hydrates |
| [Chemistry & Industrial Process Safety](domains/02-engineering-and-physical/chemistry-process-safety.md) | 99 | 6 | 93 | 18 | US CSB explosions, exothermic runaway, dust/BLEVE, pyrophorics & lab fatalities |
| [Metallurgy, Welding & CNC Machining](domains/02-engineering-and-physical/metallurgy-cnc.md) | 106 | 15 | 91 | 17 | Stainless galling, work hardening, sensitization, hydrogen cold cracking & chatter |
| [Mining, Tailings Dams & Geotech](domains/02-engineering-and-physical/mining-geotech.md) | 64 | 19 | 45 | 14 | Brumadinho/Aberfan, soil liquefaction, firedamp, Lake Peigneur & subsidence |
| [Manufacturing & Medical Devices](domains/02-engineering-and-physical/manufacturing-devices.md) | 210 | 5 | 205 | 27 | FDA device recalls, DFM/materials failures, tin whiskers, bullwhip & QA traps |
| [Automotive Mechanics & NHTSA Recalls](domains/02-engineering-and-physical/automotive-nhtsa.md) | 129 | 11 | 118 | 14 | Live NHTSA federal recalls, brake fade, hydrolock, lift-off oversteer & EVs |
| [Railways, Signaling & Freight](domains/02-engineering-and-physical/rail-transit.md) | 71 | 28 | 43 | 17 | Sun kink buckling, Lac-Mégantic runaway, hot-box derailments & SPAD |
| [Naval Architecture & Shipping](domains/02-engineering-and-physical/maritime-naval.md) | 95 | 17 | 78 | 23 | Free surface effect, parametric rolling, bow-door capsizing & Vasa stability |
| [Supply Chain & Logistics Operations](domains/02-engineering-and-physical/supply-chain-ops.md) | 153 | 19 | 134 | 35 | Cascading failures, JIT fragility, human factors, CRM & single points of failure |
| [Procurement & Vendor Management](domains/02-engineering-and-physical/procurement-vendors.md) | 77 | 4 | 73 | 17 | Boeing 787 outsourcing hollowing, vendor lock-in, lowballing & counterfeits |
| [Real Estate & Construction](domains/02-engineering-and-physical/real-estate-construction.md) | 211 | 35 | 176 | 33 | Structural collapses, defective materials, liens, zoning & leveraged busts |
| [Building Physics, Acoustics & HVAC](domains/02-engineering-and-physical/architecture-hvac.md) | 110 | 17 | 93 | 12 | Thermal bridging, dew-point condensation, Legionella, room modes & fire codes |
| [Urban Planning & Civic Transit](domains/02-engineering-and-physical/urban-planning.md) | 105 | 13 | 92 | 23 | Induced demand, Braess/Downs-Thomson paradoxes, bus bunching & megaprojects |
| [Wildfire, Forestry & Hydrology](domains/02-engineering-and-physical/wildfire-hydrology.md) | 74 | 22 | 52 | 19 | Fire-suppression fuel loads, levee effect, Flint lead chemistry & subsidence |
| [Emergency Response & Crowd Physics](domains/02-engineering-and-physical/crisis-emergency.md) | 95 | 12 | 83 | 23 | Crowd-crush shockwaves, normalcy bias, flashover/backdraft & grease fires |
| [Live Events, Festivals & Venues](domains/02-engineering-and-physical/live-events-venues.md) | 87 | 1 | 86 | 12 | Fyre/Woodstock '99, single-tunnel bottlenecks, stage wind collapses & liability |

</details>

<details>
<summary><strong>Business, Finance, Sales & Law</strong> — 16 domains · 2,418 walls (175 code-provable · 2,243 informal · 551 Diamond S3)</summary>

| Domain | Walls | Code-Provable | Informal-Only | Diamond S3 | Focus |
| --- | ---: | ---: | ---: | ---: | --- |
| [Business & Chapter 11 Bankruptcies](domains/03-business-and-markets/bankruptcy-unit-econ.md) | 241 | 14 | 227 | 54 | SEC Chapter 11 & Item 4.02 restatements, DIP cliffs & scaling deaths |
| [Corporate Accounting & Tax Audits](domains/03-business-and-markets/accounting-forensics.md) | 162 | 4 | 158 | 51 | WorldCom CapEx fraud, Repo 105, §6672 payroll liability, Wayfair & 1099s |
| [Venture Capital, Boards & M&A](domains/03-business-and-markets/vc-fundraising-ma.md) | 163 | 9 | 154 | 42 | SAFE dilution, liquidation preferences, bad megamergers, earnouts & deadlocks |
| [E-Commerce & Marketplaces](domains/03-business-and-markets/marketplaces-ecommerce.md) | 98 | 16 | 82 | 22 | Disintermediation, cold-start failure, chargeback/return fraud & commingling |
| [Sales, Pricing & Negotiations](domains/03-business-and-markets/sales-pricing.md) | 212 | 12 | 200 | 28 | Enterprise deal killers, incentive distortions, freemium traps & ZOPA/BATNA |
| [Marketing, Branding & Growth](domains/03-business-and-markets/marketing-growth.md) | 128 | 0 | 128 | 15 | Rebrand collapses, ad fraud, brand dilution, Osborne/Streisand & attribution |
| [Product Design, UX & Human Factors](domains/03-business-and-markets/product-ux.md) | 78 | 2 | 76 | 8 | Dark patterns, feature creep, mode errors, alarm fatigue & onboarding traps |
| [Restaurants, Retail & Franchising](domains/03-business-and-markets/retail-hospitality.md) | 121 | 1 | 120 | 14 | Franchise cannibalization, loss-leader spirals, LBO debt & bad expansion |
| [Apparel, Textiles & Consumer Goods](domains/03-business-and-markets/apparel-cpg.md) | 122 | 14 | 108 | 18 | Vanity-sizing returns, sole hydrolysis, MOQ cash traps, CPSIA & crocking |
| [Hiring, Management & Org Design](domains/03-business-and-markets/hiring-management.md) | 146 | 4 | 142 | 23 | Broken incentives, interview traps, retention killers & org pathologies |
| [Law, Contracts & Corporate Governance](domains/03-business-and-markets/law-contracts.md) | 328 | 0 | 328 | 108 | 83(b), IP assignment, Revlon duties, veil piercing, non-competes & clauses |
| [Antitrust, Patents & Trademarks](domains/03-business-and-markets/antitrust-ip-patents.md) | 113 | 0 | 113 | 42 | Pre-filing disclosure destroying patents, genericide, naked licensing & GPL |
| [Investing, Trading & Financial Risk](domains/03-business-and-markets/investing-trading.md) | 174 | 66 | 108 | 44 | Leverage blowups, liquidity cliffs, backtest overfitting, options & wash sales |
| [Insurance & Actuarial Risk](domains/03-business-and-markets/insurance-actuarial.md) | 139 | 27 | 112 | 38 | Death spirals, correlated catastrophes, LMX/CDS spirals & long-tail liability |
| [Personal Finance, Scams & Freelancing](domains/03-business-and-markets/personal-finance-freelance.md) | 109 | 6 | 103 | 13 | Predatory debt, scams, scope creep, non-payment & sequence-of-returns |
| [Immigration, Visas & Global Taxes](domains/03-business-and-markets/immigration-global-tax.md) | 84 | 0 | 84 | 31 | Substantial presence, PFIC/FATCA/exit-tax traps, Schengen 90/180 & PE |

</details>

<details>
<summary><strong>Strategy, Game Theory & Institutions</strong> — 8 domains · 648 walls (215 code-provable · 433 informal · 165 Diamond S3)</summary>

| Domain | Walls | Code-Provable | Informal-Only | Diamond S3 | Focus |
| --- | ---: | ---: | ---: | ---: | --- |
| [Macroeconomics & Public Policy](domains/04-strategy-and-institutions/macroeconomics-policy.md) | 108 | 28 | 80 | 24 | Price controls, hyperinflation, Dutch disease, Jevons/Peltzman & Lucas critique |
| [Governance, Diplomacy & Institutions](domains/04-strategy-and-institutions/diplomacy-governance.md) | 74 | 20 | 54 | 21 | Emergency-power capture, kleptocracy, sovereign defaults & voting traps |
| [Intelligence, OSINT & Counterintel](domains/04-strategy-and-institutions/intelligence-osint.md) | 79 | 29 | 50 | 19 | Mirror imaging, circular reporting (Curveball), stovepiping & OTP reuse |
| [Game Theory & Mechanism Design](domains/04-strategy-and-institutions/game-theory-strategy.md) | 140 | 48 | 92 | 45 | Dollar auction, hold-up, adverse selection, moral hazard & brinkmanship |
| [Poker, Betting & Tail Risk](domains/04-strategy-and-institutions/poker-decision-risk.md) | 77 | 39 | 38 | 16 | Tilt, Martingale ruin, reverse implied odds, non-ergodicity & resulting |
| [Chess, Esports & Competitive Play](domains/04-strategy-and-institutions/chess-esports.md) | 41 | 14 | 27 | 13 | Zugzwang, poisoned pawns, back-rank blunders, hope chess & power creep |
| [Military Strategy & History](domains/04-strategy-and-institutions/military-geopolitics.md) | 75 | 5 | 70 | 12 | Victory disease, mission creep, overextension & historical collapses |
| [Logic, Epistemology & Reasoning](domains/04-strategy-and-institutions/logic-epistemology.md) | 54 | 32 | 22 | 15 | Chesterton's fence, map-territory, motte-and-bailey & McNamara fallacy |

</details>

<details>
<summary><strong>Media, Communication & Craft</strong> — 10 domains · 896 walls (139 code-provable · 757 informal · 144 Diamond S3)</summary>

| Domain | Walls | Code-Provable | Informal-Only | Diamond S3 | Focus |
| --- | ---: | ---: | ---: | ---: | --- |
| [Public Speaking & Rhetoric](domains/05-media-and-craft/public-speaking-rhetoric.md) | 56 | 7 | 49 | 10 | Gish gallop, split-attention slides (Tufte), frame adoption & burying the lede |
| [PR Crises & Reputation Warfare](domains/05-media-and-craft/pr-crisis-reputation.md) | 82 | 2 | 80 | 15 | Streisand traps, non-apologies, SLAPP backfires & fabrication scandals |
| [Academic Research & Peer Review](domains/05-media-and-craft/academic-publishing.md) | 86 | 16 | 70 | 18 | HARKing, predatory journals, salami slicing, paper mills & replication crises |
| [Game Dev, Film & Virtual Economies](domains/05-media-and-craft/gamedev-film-media.md) | 109 | 21 | 88 | 15 | Netcode cheats, virtual hyperinflation, development hell & box-office flops |
| [Music Production & Audio Mastering](domains/05-media-and-craft/music-audio.md) | 90 | 22 | 68 | 18 | Phase cancellation, comb filtering, loudness war, tinnitus & 360 deals |
| [Film, Photography & Data Viz](domains/05-media-and-craft/film-photography-viz.md) | 157 | 9 | 148 | 15 | 180-degree rule, rolling shutter, moiré, metamerism & colorblind charts |
| [Writing, Storytelling & Craft](domains/05-media-and-craft/writing-storytelling.md) | 76 | 6 | 70 | 12 | Idiot plots, exposition dumps, flanderization, Chekhov's gun & committees |
| [Archival Decay & Conservation](domains/05-media-and-craft/archival-preservation.md) | 97 | 12 | 85 | 16 | Acidic paper, vinegar syndrome, nitrate fire, sticky-shed tape & bit rot |
| [Localization, Unicode & Culture](domains/05-media-and-craft/localization-culture.md) | 72 | 43 | 29 | 8 | Turkish İ/ı crash, mojibake, RTL/LTR bugs, MM/DD dates & face-loss norms |
| [Philanthropy, NGOs & Foreign Aid](domains/05-media-and-craft/philanthropy-aid.md) | 71 | 1 | 70 | 17 | PlayPump, Scared Straight backfire, free-goods market crush & overhead myths |

</details>

<details>
<summary><strong>Biology, Medicine & Human Dynamics</strong> — 13 domains · 1,490 walls (26 code-provable · 1,464 informal · 214 Diamond S3)</summary>

| Domain | Walls | Code-Provable | Informal-Only | Diamond S3 | Focus |
| --- | ---: | ---: | ---: | ---: | --- |
| [Clinical Trials & Medicine](domains/06-biology-and-human/clinical-trials-medicine.md) | 142 | 16 | 126 | 28 | Terminated Phase 3 trials, FDA drug recalls, surrogate endpoints & biases |
| [Surgery, Anesthesia & Diagnostics](domains/06-biology-and-human/surgery-diagnostics.md) | 194 | 2 | 192 | 21 | Wrong-site surgery, intrathecal vincristine, malignant hyperthermia & sepsis |
| [Dentistry, Ophthalmology & Derm](domains/06-biology-and-human/dental-ophth-derm.md) | 101 | 0 | 101 | 16 | Bisphosphonate jaw necrosis, tap-water lens keratitis & steroid withdrawal |
| [Pharma Manufacturing & Wet-Lab](domains/06-biology-and-human/pharma-wetlab.md) | 99 | 0 | 99 | 20 | Ritonavir polymorphism, HeLa/Mycoplasma contamination, GMP & cold chain |
| [Veterinary, Pets & Livestock](domains/06-biology-and-human/veterinary-livestock.md) | 104 | 0 | 104 | 8 | Xylitol dog lethality, lilies/permethrin in cats, bloat/GDV & biosecurity |
| [Nutrition & Drug Interactions](domains/06-biology-and-human/nutrition-metabolism.md) | 78 | 0 | 78 | 17 | Refeeding syndrome, grapefruit CYP3A4 toxicity & lethal withdrawals |
| [Food Safety, Agriculture & Ecology](domains/06-biology-and-human/food-agriculture-ecology.md) | 154 | 0 | 154 | 15 | Monoculture collapse, FDA food recalls, botulism & invasive species |
| [Survival & Extreme Environments](domains/06-biology-and-human/survival-expeditions.md) | 127 | 3 | 124 | 18 | Summit fever, HACE/HAPE, avalanche heuristics, hypothermia & rip currents |
| [Sports Science & Biomechanics](domains/06-biology-and-human/sports-biomechanics.md) | 103 | 2 | 101 | 13 | ACL/Achilles rupture mechanics, RED-S, second-impact concussion & cutting |
| [Burnout, Addiction & Habits](domains/06-biology-and-human/burnout-habits.md) | 106 | 0 | 106 | 14 | Allostatic load, variable-ratio loops, hyperbolic discounting & rumination |
| [Learning, Academia & Cognition](domains/06-biology-and-human/learning-cognition.md) | 82 | 0 | 82 | 20 | Munger misjudgment biases, sleep debt, Dunning-Kruger & planning fallacy |
| [Parenting & Child Development](domains/06-biology-and-human/parenting-pedagogy.md) | 93 | 3 | 90 | 12 | Whole-language failures, learned helplessness, fixed-mindset praise & SIDS |
| [Social Dynamics, Dating & Relations](domains/06-biology-and-human/dating-social.md) | 107 | 0 | 107 | 12 | Attraction/trust killers, Gottman/reactance/limerence/attachment & calibration |

</details>

## Repository Layout

```text
negative-space/
├── data/
│   ├── diamond.jsonl        # 2,419 counter-intuitive Diamond S3 walls only (agent fast-scan concentrate)
│   ├── code_provable.jsonl  # 3,458 code-provable walls tagged with 13 executable proof harnesses
│   ├── informal.jsonl       # 7,887 irreducible informal-only postmortem/court/SEC/FDA/org walls
│   ├── constraints.jsonl    # 11,345 unified 100% primary-blood corpus (0% Wikipedia, 5,697 obvious purged)
│   ├── oracle_routes.jsonl  # 509 offloaded static-analyzer rules routed to 36 deterministic CLI tools
│   └── manifest.json        # Compact taxonomy, epistemic split & Diamond S3 stats
├── domains/                 # 85 Markdown catalogs grouped into 6 pillars (Diamond S3 + epistemic badges)
├── trees/                   # Flagship Domain Experience Trees (Metrics Tree / Minimal Criterion + STPA tags)
├── src/negspace/            # Zero-dependency SQLite FTS5 engine, oracle router, Active Elicitation & CLI
├── skill/SKILL.md           # Drop-in agent skill (Three-Layer Epistemic Rule + Draft -> Hybrid Prosecutor -> Repair)
├── scripts/
│   ├── build.py             # Rebuilds splits, domains/, EPISTEMIC_AUDIT.md, manifest.json, README.md & llms.txt
│   ├── build_trees.py       # Rebuilds flagship Domain Experience Trees from constraints.jsonl + tree_maps.json
│   ├── harvest_yt.py        # Batch YouTube practitioner harvester (`yt-dlp` + proxy rotation + dedup)
│   └── verify.py            # Strict CI check (schema, epistemic parity, zero obvious/wiki/oracle leaks)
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

Run `python3 scripts/verify.py` to enforce valid `proof_mode` / `proof_harness` tagging, exact row-count parity across `constraints.jsonl`, `code_provable.jsonl`, `informal.jsonl`, `diamond.jsonl`, and `oracle_routes.jsonl`, zero Captain-Obvious (`surprisal=1`) leaks, zero Wikipedia leaks, zero static-oracle leaks, unique IDs, and 100% link parity across all 85 domain catalogs, `EPISTEMIC_AUDIT.md`, `manifest.json`, `README.md`, and `llms.txt`. Released under **CC0 1.0 Universal** (public domain).
