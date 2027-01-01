# Epistemic Audit: What Code Can Prove vs. What Must Be Mined From Reality

> Every single wall in `negative-space` was audited and partitioned across **3 strict epistemic layers** so neither humans nor coding agents waste tokens debating machine-checkable bugs in prose — or fool themselves into thinking a simulator can replace real-world legal, financial, clinical, and organizational postmortems.

## 1. Three-Layer Epistemic Partition

| Layer | File | Count | Share | What Lives Here | Right Action |
| :--- | :--- | ---: | ---: | :--- | :--- |
| **Layer 0 — Static Tool Oracles** | [`data/oracle_routes.jsonl`](data/oracle_routes.jsonl) | **509** | — (offloaded) | Off-the-shelf static-analyzer, linter, sanitizer, and proof-checker rules across `36` tools (`slither`, `semgrep`, `squawk`, `shellcheck`, `ubsan`, `tsan`, `miri`, `bandit`, `stockfish`) | **STOP mining these.** Run the free deterministic CLI tool directly. |
| **Layer 1A — Code-Provable Negative Space** | [`data/code_provable.jsonl`](data/code_provable.jsonl) | **3,567** | **28.8%** | Deep protocol, math, ZK, crypto, physics, VLSI, DB concurrency, distributed consensus, ML eval, and quant-ruin walls that generic linters miss — **but** a targeted script, formal proof, exploit PoC, or physics/Monte-Carlo model can deterministically prove or falsify | **Prove / reproduce in code.** Tagged `proof_mode: "code_provable"` + exact `proof_harness`. |
| **Layer 1B — Irreducible Informal-Only** | [`data/informal.jsonl`](data/informal.jsonl) | **8,826** | **71.2%** | Open-world reality: court rulings & contract clauses, SEC Chapter 11 / LBO dockets, M&A collapses, FDA 483 / clinical / surgical sentinel events, NTSB / NASA / CSB org drift, sales/pricing/board breakups, PR/reputation & human dynamics | **Must be mined from primary texts & postmortems.** No closed-form compiler or simulator exists. |

## 2. All 13 Executable Proof / Simulation Harnesses (`data/code_provable.jsonl`)

| `proof_harness` | Label | Walls | Diamond S3 | What You Prove / Falsify | Suggested CLI / Sim Stack (`agent-primitives`) |
| :--- | :--- | ---: | ---: | :--- | :--- |
| `exploit_poc_repro` | **Exploit / Security / Fuzz PoC** | **752** | 236 | Executable smart-contract fork exploit, auth/web/memory reproducer, or differential fuzz harness | `foundry`, `pwntools`, `cargo-fuzz`, `atheris`, `pytest` |
| `python_math_sim` | **Numerical / Algorithmic Sim** | **423** | 172 | Executable counterexample for IEEE-754 precision, optimization, ODEs, graphs, or DSP | `numpy`, `scipy`, `mpmath`, `sympy` |
| `ml_eval_repro` | **ML / Statistical Eval Repro** | **384** | 51 | Synthetic data-leakage, reward-hacking, covariate-shift, or calibration stress harness | `pytorch`, `scikit-learn`, `numpy`, `scipy` |
| `physics_fea_sim` | **Physics / FEA / CFD / Robotics Sim** | **338** | 111 | Continuum mechanics, structural/thermal FEA, orbital mechanics, optics, or MuJoCo/control sim | `alloy`, `mujoco`, `openfoam`, `calculix`, `fenics`, `poliastro` |
| `lean4_math` | **Formal Theorem / Proof Kernel** | **322** | 129 | Machine-checked theorem, counterexample, or proof-obstruction verification | `lean4`, `lake`, `rocq` |
| `tla_dst_chaos` | **TLA+ / DST / Chaos Simulation** | **282** | 91 | Distributed consensus, split-brain, crash-recovery, or deterministic fault-injection sim | `tla+`, `apalache`, `jepsen`, `antithesis`, `madsim`, `turmoil` |
| `crypto_poc_script` | **Cryptographic Attack Script** | **273** | 94 | Executable lattice/LLL, padding/CPAD oracle, invalid-curve, or nonce/timing break | `sagemath`, `fpylll`, `wycheproof`, `python-cryptography` |
| `sql_db_repro` | **Concurrent SQL / Storage Repro** | **211** | 60 | Multi-session MVCC write-skew, WAL/fsync durability, or query-planner reproducer | `postgres`, `sqlite`, `sqlancer`, `jepsen` |
| `monte_carlo_quant` | **Monte Carlo / Quant / Game Theory** | **177** | 63 | Stochastic ruin, non-ergodicity, options tail-risk, actuarial, or equilibrium solver | `numpy`, `scipy`, `quantlib`, `gambit` |
| `spice_ee_sim` | **SPICE / VLSI / RF Circuit Sim** | **168** | 45 | Analog/power electronics, thermal-runaway, CDC metastability, or static timing simulation | `ngspice`, `xyce`, `verilator`, `opensta` |
| `zk_circuit_poc` | **ZK Circuit / Witness Forgery PoC** | **115** | 28 | Under-constrained circuit witness forgery, Fiat-Shamir transcript, or soundness break | `circom`, `halo2`, `picus`, `zkfuzz`, `foundry` |
| `z3_smt` | **SMT / SAT / Model Checking** | **72** | 21 | Automated counterexample synthesis for logic, bitvectors, protocols, or compiler passes | `z3`, `cvc5`, `cbmc`, `kani` |
| `proverif_tamarin` | **Symbolic Protocol Verification** | **50** | 19 | Dolev-Yao symbolic verification of key-exchange, authentication, and secrecy protocols | `proverif`, `tamarin-prover`, `verifpal` |

## 3. Domain-by-Domain Epistemic Map (All 85 Domains)

### A. Code-Provable Dominant Domains (`>= 60% code_provable` — 9 domains)
In these domains, build formal models, exploit PoCs, fuzzers, SMT checks, or physics/circuit simulators first; prose scars tell you *which subtle invariants to test*.

| Domain | Total | Code-Provable | Informal-Only | Diamond S3 | Dominant Harnesses |
| :--- | ---: | ---: | ---: | ---: | :--- |
| [Mathematics, Statistics & Optimization](domains/01-computing-and-math/math.md) | 317 | **302 (95.3%)** | 15 | 122 | `lean4_math` (219), `python_math_sim` (68) |
| [Cryptographic Protocols, ZK & MPC](domains/01-computing-and-math/crypto-protocols.md) | 460 | **437 (95.0%)** | 23 | 130 | `crypto_poc_script` (226), `zk_circuit_poc` (97) |
| [Database Internals & Storage](domains/01-computing-and-math/databases-storage.md) | 335 | **294 (87.8%)** | 41 | 94 | `sql_db_repro` (166), `tla_dst_chaos` (120) |
| [DeFi, Smart Contracts & MEV](domains/01-computing-and-math/defi-smart-contracts.md) | 225 | **195 (86.7%)** | 30 | 66 | `exploit_poc_repro` (174), `zk_circuit_poc` (10) |
| [Compilers, UB & Formal Verification](domains/01-computing-and-math/compilers-ub.md) | 301 | **212 (70.4%)** | 89 | 88 | `exploit_poc_repro` (107), `lean4_math` (61) |
| [Semiconductors, VLSI & ASIC Tape-Out](domains/01-computing-and-math/semiconductors-vlsi.md) | 110 | **74 (67.3%)** | 36 | 25 | `spice_ee_sim` (36), `exploit_poc_repro` (35) |
| [GPU Kernels, HPC & ML Infra](domains/01-computing-and-math/gpu-hpc.md) | 117 | **78 (66.7%)** | 39 | 22 | `ml_eval_repro` (56), `exploit_poc_repro` (12) |
| [AI, Machine Learning & Data Science](domains/01-computing-and-math/ai-ml-data.md) | 285 | **183 (64.2%)** | 102 | 41 | `ml_eval_repro` (149), `python_math_sim` (22) |
| [Cybersecurity, AppSec & OpSec](domains/01-computing-and-math/security-opsec.md) | 411 | **252 (61.3%)** | 159 | 94 | `exploit_poc_repro` (210), `crypto_poc_script` (23) |

### B. Hybrid Domains (`15%–59% code_provable` — 28 domains)
Physical/mathematical/protocol mechanisms are code-provable (`code_provable`), while regulatory, maintenance, human-factors, and operational drift live in `informal_only`.

| Domain | Total | Code-Provable | Informal-Only | Diamond S3 | Dominant Harnesses |
| :--- | ---: | ---: | ---: | ---: | :--- |
| [Localization, Unicode & Culture](domains/05-media-and-craft/localization-culture.md) | 72 | **43 (59.7%)** | 29 | 8 | `ml_eval_repro` (25), `exploit_poc_repro` (10) |
| [Networking, BGP, DNS, TCP & RF](domains/01-computing-and-math/networking-bgp-rf.md) | 105 | **59 (56.2%)** | 46 | 32 | `exploit_poc_repro` (19), `tla_dst_chaos` (15) |
| [Physics & Hard Engineering](domains/02-engineering-and-physical/physics-engineering.md) | 103 | **56 (54.4%)** | 47 | 40 | `physics_fea_sim` (45), `python_math_sim` (6) |
| [Embedded Systems, RTOS & IoT](domains/01-computing-and-math/embedded-firmware.md) | 99 | **53 (53.5%)** | 46 | 17 | `exploit_poc_repro` (43), `z3_smt` (5) |
| [Optics, Lasers & Photonics](domains/02-engineering-and-physical/optics-lasers.md) | 72 | **38 (52.8%)** | 34 | 19 | `physics_fea_sim` (26), `python_math_sim` (11) |
| [Electrical Engineering & Thermal](domains/02-engineering-and-physical/electrical-hardware.md) | 103 | **53 (51.5%)** | 50 | 21 | `spice_ee_sim` (53) |
| [Robotics, Control & Autonomous Vehicles](domains/02-engineering-and-physical/robotics-control.md) | 89 | **45 (50.6%)** | 44 | 16 | `physics_fea_sim` (29), `ml_eval_repro` (8) |
| [Logic, Epistemology & Reasoning](domains/04-strategy-and-institutions/logic-epistemology.md) | 65 | **32 (49.2%)** | 33 | 22 | `python_math_sim` (23), `lean4_math` (6) |
| [Power Grids, Blackouts & Dams](domains/02-engineering-and-physical/power-grids-dams.md) | 145 | **71 (49.0%)** | 74 | 38 | `spice_ee_sim` (58), `python_math_sim` (5) |
| [Programming & Distributed Systems](domains/01-computing-and-math/programming.md) | 252 | **123 (48.8%)** | 129 | 45 | `exploit_poc_repro` (49), `sql_db_repro` (31) |
| [Cloud Infrastructure & SRE Outages](domains/01-computing-and-math/cloud-sre.md) | 224 | **107 (47.8%)** | 117 | 58 | `tla_dst_chaos` (85), `exploit_poc_repro` (16) |
| [Poker, Betting & Tail Risk](domains/04-strategy-and-institutions/poker-decision-risk.md) | 83 | **39 (47.0%)** | 44 | 18 | `monte_carlo_quant` (22), `python_math_sim` (16) |
| [Railways, Signaling & Freight](domains/02-engineering-and-physical/rail-transit.md) | 71 | **28 (39.4%)** | 43 | 17 | `physics_fea_sim` (24), `ml_eval_repro` (1) |
| [Orbital Mechanics & Spacecraft](domains/02-engineering-and-physical/space-orbital.md) | 152 | **55 (36.2%)** | 97 | 45 | `physics_fea_sim` (40), `python_math_sim` (7) |
| [Chess, Esports & Competitive Play](domains/04-strategy-and-institutions/chess-esports.md) | 41 | **14 (34.1%)** | 27 | 13 | `ml_eval_repro` (6), `python_math_sim` (5) |
| [Investing, Trading & Financial Risk](domains/03-business-and-markets/investing-trading.md) | 203 | **69 (34.0%)** | 134 | 56 | `monte_carlo_quant` (66), `python_math_sim` (3) |
| [Intelligence, OSINT & Counterintel](domains/04-strategy-and-institutions/intelligence-osint.md) | 87 | **29 (33.3%)** | 58 | 22 | `crypto_poc_script` (11), `exploit_poc_repro` (7) |
| [Game Theory & Mechanism Design](domains/04-strategy-and-institutions/game-theory-strategy.md) | 148 | **48 (32.4%)** | 100 | 47 | `python_math_sim` (26), `lean4_math` (13) |
| [Mining, Tailings Dams & Geotech](domains/02-engineering-and-physical/mining-geotech.md) | 70 | **21 (30.0%)** | 49 | 17 | `physics_fea_sim` (20), `python_math_sim` (1) |
| [Macroeconomics & Public Policy](domains/04-strategy-and-institutions/macroeconomics-policy.md) | 127 | **32 (25.2%)** | 95 | 33 | `python_math_sim` (23), `lean4_math` (7) |
| [Governance, Diplomacy & Institutions](domains/04-strategy-and-institutions/diplomacy-governance.md) | 80 | **20 (25.0%)** | 60 | 22 | `lean4_math` (10), `python_math_sim` (6) |
| [Wildfire, Forestry & Hydrology](domains/02-engineering-and-physical/wildfire-hydrology.md) | 89 | **22 (24.7%)** | 67 | 22 | `physics_fea_sim` (10), `ml_eval_repro` (9) |
| [Music Production & Audio Mastering](domains/05-media-and-craft/music-audio.md) | 90 | **22 (24.4%)** | 68 | 18 | `python_math_sim` (11), `ml_eval_repro` (8) |
| [Game Dev, Film & Virtual Economies](domains/05-media-and-craft/gamedev-film-media.md) | 129 | **29 (22.5%)** | 100 | 26 | `python_math_sim` (14), `tla_dst_chaos` (5) |
| [Insurance & Actuarial Risk](domains/03-business-and-markets/insurance-actuarial.md) | 150 | **30 (20.0%)** | 120 | 43 | `monte_carlo_quant` (23), `python_math_sim` (5) |
| [Academic Research & Peer Review](domains/05-media-and-craft/academic-publishing.md) | 88 | **16 (18.2%)** | 72 | 19 | `python_math_sim` (16) |
| [Real Estate & Construction](domains/02-engineering-and-physical/real-estate-construction.md) | 235 | **41 (17.4%)** | 194 | 41 | `physics_fea_sim` (27), `monte_carlo_quant` (10) |
| [Building Physics, Acoustics & HVAC](domains/02-engineering-and-physical/architecture-hvac.md) | 110 | **17 (15.5%)** | 93 | 12 | `physics_fea_sim` (9), `ml_eval_repro` (6) |

### C. Irreducible Informal-Only Domains (`< 15% code_provable` — 48 domains)
No compiler, theorem prover, or closed-form simulator captures these failure modes. Mining primary-blood postmortems, court dockets, filings, and practitioner autopsies is the **only** way to map this negative space.

| Domain | Total | Code-Provable | Informal-Only | Diamond S3 | Dominant Harnesses |
| :--- | ---: | ---: | ---: | ---: | :--- |
| [Law, Contracts & Corporate Governance](domains/03-business-and-markets/law-contracts.md) | 368 | 0 (0.0%) | **368** | 119 | — |
| [Business & Chapter 11 Bankruptcies](domains/03-business-and-markets/bankruptcy-unit-econ.md) | 289 | 15 (5.2%) | **274** | 66 | `monte_carlo_quant` (14), `python_math_sim` (1) |
| [Sales, Pricing & Negotiations](domains/03-business-and-markets/sales-pricing.md) | 258 | 13 (5.0%) | **245** | 42 | `python_math_sim` (9), `ml_eval_repro` (4) |
| [Piloting, IFR/IMC & ATC](domains/02-engineering-and-physical/aviation-piloting.md) | 265 | 33 (12.5%) | **232** | 50 | `physics_fea_sim` (27), `z3_smt` (5) |
| [Surgery, Anesthesia & Diagnostics](domains/06-biology-and-human/surgery-diagnostics.md) | 220 | 2 (0.9%) | **218** | 31 | `tla_dst_chaos` (1), `python_math_sim` (1) |
| [Manufacturing & Medical Devices](domains/02-engineering-and-physical/manufacturing-devices.md) | 223 | 6 (2.7%) | **217** | 31 | `physics_fea_sim` (3), `tla_dst_chaos` (2) |
| [Marketing, Branding & Growth](domains/03-business-and-markets/marketing-growth.md) | 189 | 0 (0.0%) | **189** | 37 | — |
| [Corporate Accounting & Tax Audits](domains/03-business-and-markets/accounting-forensics.md) | 180 | 4 (2.2%) | **176** | 62 | `monte_carlo_quant` (4) |
| [Venture Capital, Boards & M&A](domains/03-business-and-markets/vc-fundraising-ma.md) | 190 | 14 (7.4%) | **176** | 48 | `monte_carlo_quant` (7), `python_math_sim` (7) |
| [Food Safety, Agriculture & Ecology](domains/06-biology-and-human/food-agriculture-ecology.md) | 164 | 1 (0.6%) | **163** | 18 | `python_math_sim` (1) |
| [Film, Photography & Data Viz](domains/05-media-and-craft/film-photography-viz.md) | 163 | 9 (5.5%) | **154** | 16 | `python_math_sim` (5), `ml_eval_repro` (3) |
| [Survival & Extreme Environments](domains/06-biology-and-human/survival-expeditions.md) | 150 | 3 (2.0%) | **147** | 28 | `physics_fea_sim` (2), `python_math_sim` (1) |
| [Clinical Trials & Medicine](domains/06-biology-and-human/clinical-trials-medicine.md) | 162 | 16 (9.9%) | **146** | 41 | `python_math_sim` (14), `ml_eval_repro` (2) |
| [Hiring, Management & Org Design](domains/03-business-and-markets/hiring-management.md) | 149 | 4 (2.7%) | **145** | 26 | `ml_eval_repro` (4) |
| [Supply Chain & Logistics Operations](domains/02-engineering-and-physical/supply-chain-ops.md) | 161 | 19 (11.8%) | **142** | 38 | `python_math_sim` (9), `physics_fea_sim` (4) |
| [Chemistry & Industrial Process Safety](domains/02-engineering-and-physical/chemistry-process-safety.md) | 146 | 6 (4.1%) | **140** | 38 | `physics_fea_sim` (6) |
| [Antitrust, Patents & Trademarks](domains/03-business-and-markets/antitrust-ip-patents.md) | 136 | 0 (0.0%) | **136** | 50 | — |
| [Product Design, UX & Human Factors](domains/03-business-and-markets/product-ux.md) | 134 | 3 (2.2%) | **131** | 32 | `tla_dst_chaos` (3) |
| [Restaurants, Retail & Franchising](domains/03-business-and-markets/retail-hospitality.md) | 122 | 1 (0.8%) | **121** | 14 | `python_math_sim` (1) |
| [Automotive Mechanics & NHTSA Recalls](domains/02-engineering-and-physical/automotive-nhtsa.md) | 129 | 11 (8.5%) | **118** | 14 | `physics_fea_sim` (8), `exploit_poc_repro` (2) |
| [Social Dynamics, Dating & Relations](domains/06-biology-and-human/dating-social.md) | 117 | 0 (0.0%) | **117** | 15 | — |
| [Veterinary, Pets & Livestock](domains/06-biology-and-human/veterinary-livestock.md) | 117 | 0 (0.0%) | **117** | 14 | — |
| [Burnout, Addiction & Habits](domains/06-biology-and-human/burnout-habits.md) | 112 | 0 (0.0%) | **112** | 16 | — |
| [Personal Finance, Scams & Freelancing](domains/03-business-and-markets/personal-finance-freelance.md) | 118 | 7 (5.9%) | **111** | 17 | `monte_carlo_quant` (6), `python_math_sim` (1) |
| [Apparel, Textiles & Consumer Goods](domains/03-business-and-markets/apparel-cpg.md) | 122 | 14 (11.5%) | **108** | 18 | `ml_eval_repro` (8), `python_math_sim` (4) |
| [Pharma Manufacturing & Wet-Lab](domains/06-biology-and-human/pharma-wetlab.md) | 108 | 0 (0.0%) | **108** | 25 | — |
| [Sports Science & Biomechanics](domains/06-biology-and-human/sports-biomechanics.md) | 110 | 2 (1.8%) | **108** | 17 | `physics_fea_sim` (2) |
| [Naval Architecture & Shipping](domains/02-engineering-and-physical/maritime-naval.md) | 123 | 18 (14.6%) | **105** | 33 | `physics_fea_sim` (17), `python_math_sim` (1) |
| [Dentistry, Ophthalmology & Derm](domains/06-biology-and-human/dental-ophth-derm.md) | 101 | 0 (0.0%) | **101** | 16 | — |
| [E-Commerce & Marketplaces](domains/03-business-and-markets/marketplaces-ecommerce.md) | 118 | 17 (14.4%) | **101** | 27 | `ml_eval_repro` (13), `python_math_sim` (3) |
| [Metallurgy, Welding & CNC Machining](domains/02-engineering-and-physical/metallurgy-cnc.md) | 116 | 16 (13.8%) | **100** | 23 | `physics_fea_sim` (14), `ml_eval_repro` (2) |
| [Procurement & Vendor Management](domains/02-engineering-and-physical/procurement-vendors.md) | 103 | 4 (3.9%) | **99** | 28 | `python_math_sim` (4) |
| [Live Events, Festivals & Venues](domains/02-engineering-and-physical/live-events-venues.md) | 102 | 4 (3.9%) | **98** | 15 | `physics_fea_sim` (3), `python_math_sim` (1) |
| [Emergency Response & Crowd Physics](domains/02-engineering-and-physical/crisis-emergency.md) | 106 | 13 (12.3%) | **93** | 26 | `physics_fea_sim` (6), `python_math_sim` (5) |
| [Immigration, Visas & Global Taxes](domains/03-business-and-markets/immigration-global-tax.md) | 93 | 0 (0.0%) | **93** | 35 | — |
| [Urban Planning & Civic Transit](domains/02-engineering-and-physical/urban-planning.md) | 105 | 13 (12.4%) | **92** | 23 | `python_math_sim` (13) |
| [Parenting & Child Development](domains/06-biology-and-human/parenting-pedagogy.md) | 93 | 3 (3.2%) | **90** | 12 | `ml_eval_repro` (1), `python_math_sim` (1) |
| [Archival Decay & Conservation](domains/05-media-and-craft/archival-preservation.md) | 97 | 12 (12.4%) | **85** | 16 | `ml_eval_repro` (11), `tla_dst_chaos` (1) |
| [Learning, Academia & Cognition](domains/06-biology-and-human/learning-cognition.md) | 85 | 0 (0.0%) | **85** | 21 | — |
| [Military Strategy & History](domains/04-strategy-and-institutions/military-geopolitics.md) | 89 | 5 (5.6%) | **84** | 17 | `python_math_sim` (2), `ml_eval_repro` (2) |
| [PR Crises & Reputation Warfare](domains/05-media-and-craft/pr-crisis-reputation.md) | 82 | 2 (2.4%) | **80** | 15 | `python_math_sim` (2) |
| [Nutrition & Drug Interactions](domains/06-biology-and-human/nutrition-metabolism.md) | 78 | 0 (0.0%) | **78** | 17 | — |
| [Writing, Storytelling & Craft](domains/05-media-and-craft/writing-storytelling.md) | 83 | 6 (7.2%) | **77** | 13 | `ml_eval_repro` (6) |
| [Social Engineering & Corporate Fraud](domains/01-computing-and-math/fraud-social-eng.md) | 87 | 11 (12.6%) | **76** | 24 | `ml_eval_repro` (5), `python_math_sim` (3) |
| [Open Source & Platform Governance](domains/01-computing-and-math/open-source-governance.md) | 79 | 4 (5.1%) | **75** | 12 | `exploit_poc_repro` (4) |
| [Philanthropy, NGOs & Foreign Aid](domains/05-media-and-craft/philanthropy-aid.md) | 71 | 1 (1.4%) | **70** | 17 | `python_math_sim` (1) |
| [Oil & Gas, Offshore & Pipelines](domains/02-engineering-and-physical/oil-gas-pipelines.md) | 78 | 9 (11.5%) | **69** | 23 | `physics_fea_sim` (6), `spice_ee_sim` (2) |
| [Public Speaking & Rhetoric](domains/05-media-and-craft/public-speaking-rhetoric.md) | 59 | 7 (11.9%) | **52** | 11 | `ml_eval_repro` (7) |

## 4. Layer 0 Static Tool Oracle Registry (`data/oracle_routes.jsonl` — 509 offloaded rules across 36 tools)

| CLI Tool | Offloaded Rules |
| :--- | ---: |
| `slither` | 84 |
| `semgrep` | 74 |
| `stockfish` | 63 |
| `lean4` | 41 |
| `shellcheck` | 31 |
| `asan` | 30 |
| `clang-tidy` | 30 |
| `squawk` | 28 |
| `ruff` | 27 |
| `ubsan` | 17 |
| `miri` | 12 |
| `eslint` | 10 |
| `tealer` | 10 |
| `tsan` | 7 |
| `mythril` | 5 |
| `verilator` | 4 |
| `go vet` | 4 |
| `valgrind` | 3 |
| `bandit` | 3 |
| `opensta` | 3 |
| `solc` | 3 |
| `mypy` | 3 |
| `pylint` | 3 |
| `sqlfluff` | 2 |
| `rustc` | 1 |
| `klayout` | 1 |
| `caracal` | 1 |
| `gosec` | 1 |
| `hadolint` | 1 |
| `recheck` | 1 |
| `spyglass` | 1 |
| `spotbugs` | 1 |
| `istioctl` | 1 |
| `clippy` | 1 |
| `comparator` | 1 |
| `rocqchk` | 1 |
