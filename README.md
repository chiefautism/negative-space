# negative-space

> **Experience = Compiled Negative Space** — with a **Metrics Tree** where a metric exists (Constrained Breakthrough Optimization), or **Minimal Criterion + Free Exploration** where no metric exists (taste, dating, art, life).  
> Read the full **[`THESIS.md`](THESIS.md)** · **[`EPISTEMIC_AUDIT.md`](EPISTEMIC_AUDIT.md)** · **[`trees/`](trees/README.md)** · **[`data/index.yaml`](data/index.yaml)** · Companion to [`chiefautism/agent-primitives`](https://github.com/chiefautism/agent-primitives)

**`16,048`** distilled failure walls in **pure, human- and agent-native YAML** (**`100%` primary blood · `0%` Wikipedia**) across **`85` domain YAML files** (`3,820` `code_provable` [23.8%] + `12,228` `informal_only` [76.2%] · **`4,014` Diamond S3** · **`210`** multi-source confirmed · **`6,568`** `unless:` regime boundaries · **`6,812`** `instead:` structural escapes · **`4,014`** `cue:` early warning signs · **`2,949`** `geo:` regional/market daily-ops tags · **`2,642`** `role:` profession craft tags (209 roles)) + **`509`** offloaded Layer-0 CLI oracle routes ([`data/oracles.yaml`](data/oracles.yaml), `36` tools) · **`15`** native YAML Experience Trees · **`10,290`** verified source URLs · **zero custom CLI, zero install, zero JSONL bloat**.

---

## Three-Layer Epistemic Architecture ([Full Audit → `EPISTEMIC_AUDIT.md`](EPISTEMIC_AUDIT.md))

Every single failure mode in the corpus is classified by **whether code can prove it** — so agents never waste tokens debating linter rules in prose, prove code-provable invariants with executable harnesses, and use mined text exclusively for irreducible real-world blood:

| Layer | Where It Lives | Count | What Breaks | Right Primitive |
| :--- | :--- | ---: | :--- | :--- |
| **Layer 0 — Static Tool Oracles** | [`data/oracles.yaml`](data/oracles.yaml) | **`509`** | Off-the-shelf static-analyzer bugs (SQLi, reentrancy, shell word-splitting, Postgres lock lint, UB sanitizers, chess tactics) | **Never debate in prose.** Run deterministic CLI tools (`slither`, `squawk`, `shellcheck`, `tsan`, `ubsan`, `miri`, `semgrep`, `bandit`, `stockfish`) from [`agent-primitives`](https://github.com/chiefautism/agent-primitives). |
| **Layer 1A — Code-Provable Negative Space** | `proof_mode: code_provable` in [`data/domains/*.yaml`](data/index.yaml) | **`3,820` (`23.8%`)** | Deep protocol, math, ZK circuit, crypto attack, TLA+/DST consensus, SQL concurrency, SPICE/VLSI, FEA/physics, ML eval & quant-ruin traps missed by linters | **Tagged `proof_mode: code_provable` + exact `harness`** (13 harnesses). Agents write and execute a minimal PoC, Lean 4 / Z3 / ProVerif proof, or physics/Monte-Carlo sim. |
| **Layer 1B — Irreducible Informal-Only** | `proof_mode: informal_only` in [`data/domains/*.yaml`](data/index.yaml) | **`12,228` (`76.2%`)** | Court rulings & contract clauses, SEC Ch.11/LBO bankruptcies, M&A collapses, FDA 483 / clinical / surgical sentinel events, NTSB/NASA/CSB org drift, sales/pricing/board & human dynamics | **No compiler exists.** Mine primary postmortems and run **Draft → Hybrid Prosecutor → Repair** + project-local `.negspace/local.yaml` CEGIS memory. |

## 15 Flagship Domain Experience Trees in Native YAML ([Browse `trees/` →](trees/README.md))

Native nested YAML trees (`stage -> criterion -> walls[]`) hanging every verified wall onto its real decision/metrics backbone + STPA failure mode (`omitted` / `wrong_regime` / `bad_timing` / `overdone`), covering both **Regime A (Metric Exists)** and **Regime B (No Scalar Metric / Minimal Criterion)**:

- [**`trees/sales.yaml`**](trees/sales.yaml) (`525` walls · `120` Diamond S3) — B2B Sales, Pricing & Revenue Architecture
- [**`trees/fundraising_vc_ma.yaml`**](trees/fundraising_vc_ma.yaml) (`514` walls · `170` Diamond S3) — Venture Capital, Cap Tables, Governance & M&A
- [**`trees/cryptography_math_protocols.yaml`**](trees/cryptography_math_protocols.yaml) (`444` walls · `127` Diamond S3) — Cryptographic Protocols, ZK Circuits, FHE & Implementation Security
- [**`trees/dating_social.yaml`**](trees/dating_social.yaml) (`121` walls · `15` Diamond S3) — Social Dynamics, Attraction, Trust & Relationship Calibration
- [**`trees/marketing.yaml`**](trees/marketing.yaml) (`318` walls · `73` Diamond S3) — Marketing, Distribution, Brand & Growth Loops
- [**`trees/product_ux_design.yaml`**](trees/product_ux_design.yaml) (`212` walls · `64` Diamond S3) — Product Architecture, UX, Paywalls & Human Factors
- [**`trees/defi_web3_smart_contracts.yaml`**](trees/defi_web3_smart_contracts.yaml) (`230` walls · `72` Diamond S3) — DeFi Protocols, Smart Contracts, Oracles & Bridges
- [**`trees/databases_storage_internals.yaml`**](trees/databases_storage_internals.yaml) (`338` walls · `109` Diamond S3) — Database Internals, Transactions, WAL, Replication & Storage
- [**`trees/ai_ml_data.yaml`**](trees/ai_ml_data.yaml) (`306` walls · `51` Diamond S3) — AI, Machine Learning, Evals & Production ML Systems
- [**`trees/security_opsec.yaml`**](trees/security_opsec.yaml) (`438` walls · `104` Diamond S3) — Cybersecurity, AppSec, Auth, Infra & OpSec
- [**`trees/law_contracts.yaml`**](trees/law_contracts.yaml) (`470` walls · `161` Diamond S3) — Corporate Law, Contracts, Equity, IP & Liability
- [**`trees/investing_trading.yaml`**](trees/investing_trading.yaml) (`246` walls · `72` Diamond S3) — Investing, Trading, Leverage & Tail-Risk Management
- [**`trees/business_bankruptcy.yaml`**](trees/business_bankruptcy.yaml) (`509` walls · `152` Diamond S3) — Business Models, Unit Economics, Cash Flow & Bankruptcy
- [**`trees/hiring_management.yaml`**](trees/hiring_management.yaml) (`291` walls · `65` Diamond S3) — Hiring, Incentives, Org Design & Executive Management
- [**`trees/programming.yaml`**](trees/programming.yaml) (`262` walls · `51` Diamond S3) — Software Engineering, Distributed Systems & Production Reliability

## Empirical Benchmark ([Full Report → `BENCHMARK.md`](BENCHMARK.md))

Two strictly blind (`pro`-judged, anonymized X/Y/Z, stripped wall IDs) benchmarks across 10 hard non-formalizable design tasks:

- **Experiment 1 falsified Naive "Cage-First" prompting (`0/10` wins, `16.5/40` vs Vanilla `21.3/40` vs Self-Critique `32.0/40`):** dumping narrow walls *before* drafting induces **Cage Tunnel Vision** and **Bounded Prosecutor Blindness**.
- **Experiment 2 (Paired CRN, identical Turn-1 draft, equal 3-call compute & ~685-word budget) validated `Draft → Hybrid Negative-Space Prosecutor → Repair`:** recovered **`+9.7 pts` (`16.5 → 26.2`)**, crushed Vanilla (`26.2` vs `21.3`), tied full open Self-Critique **`5–5`** (`26.2` vs `26.4`), **beat Self-Critique on Coherence (`6.3` vs `5.8`) and Deployability (`6.1` vs `5.9`)**, and won by **`+10` / `+5` / `+5`** in high-scar regulatory/financial/pharma regimes.
- [`skill/SKILL.md`](skill/SKILL.md) enforces this proven workflow directly via `rg` / `yq` with zero custom CLI wrappers.

## Quickstart: Pure YAML (`rg` / `yq` — Zero Install, Zero Custom CLI)

No custom CLI, no `pip install`, no embeddings, no MCP server, no ugly escaped JSONL blobs. Every domain file is sorted **Diamond S3, multi-source confirmed & Tier S first** so reading the top of a file or grepping `-C 5` returns clean, human- and LLM-native YAML blocks:

```bash
git clone https://github.com/chiefautism/negative-space.git && cd negative-space

# 0. Orient in <170 lines (domains + env: kind|hybrid|wicked) & look up exact role:/geo: slugs
cat data/index.yaml
rg -i "founder|agency|plumber|hvac|sre|RU|US|CN" data/roles.yaml

# 1. Check Layer 0 deterministic CLI oracles FIRST
rg -i -C 3 "reentrancy|sql|migration|unsafe|shell" data/oracles.yaml | head -n 45

# 2. Grep any domain YAML directly (or filter by profession via role: or market/region via geo:)
rg -i -C 5 "fiat-shamir|frozen heart|nonce" data/domains/cryptography_math_protocols.yaml
rg -i -C 5 "role: (first_time_founder|electrician|plumber|agency_owner|er_nurse|trucker|trial_lawyer|sre)" data/domains/ | head -n 90
rg -i -C 5 "geo: (CN|JP|KR|DE|EU|BR|IN|SEA|UAE|KSA)" data/domains/ | head -n 90
rg -i -C 5 "waitlist|subscription|churn" data/domains/sales.yaml | head -n 80
head -n 90 data/domains/defi_web3_smart_contracts.yaml

# 3. Read a single Experience Tree stage directly in native YAML
rg -A 60 "stage: 05_pricing_packaging" trees/sales.yaml

# 4. Optional structured slicing with yq (top 12 Diamond S3 walls only)
yq '.walls | map(select(.surprisal == 3 and .proof_mode == "code_provable")) | .[:12]' data/domains/cryptography_math_protocols.yaml
```

Drop [`skill/SKILL.md`](skill/SKILL.md) into your agent's skills directory (`.claude/skills/`, `.agents/skills/`, or Cursor) for automatic **Three-Layer Epistemic Rule** + **Draft → Hybrid Prosecutor → Repair** enforcement.

## All 85 Domain YAML Files (6 Pillars)

| Pillar | Slug | Domains | Walls | Code-Provable | Informal-Only | Diamond S3 | Scope |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| **Computing, Math & Security** | `01-computing-and-math` | 15 | **3,603** | 2,365 (65.6%) | 1,238 | 957 | Mathematics, distributed systems, compilers/UB, databases, GPU/HPC, cryptography, AppSec, DeFi, ML & networks |
| **Engineering, Hardware & Physical World** | `02-engineering-and-physical` | 23 | **3,832** | 680 (17.7%) | 3,152 | 920 | Space, aviation, robotics, optics, VLSI, electrical, grids, oil/gas, chemistry, metallurgy, mining, auto, rail, maritime, real estate & crisis physics |
| **Business, Finance, Sales & Law** | `03-business-and-markets` | 16 | **4,652** | 367 (7.9%) | 4,285 | 1,309 | SEC bankruptcies, accounting forensics, VC/M&A, marketplaces, sales, marketing, UX, retail, hiring, contracts, IP/antitrust, investing, insurance & global taxes |
| **Strategy, Game Theory & Institutions** | `04-strategy-and-institutions` | 8 | **753** | 219 (29.1%) | 534 | 207 | Macroeconomics, governance, intelligence/OSINT, game theory, poker/risk, chess/esports, military strategy & formal logic |
| **Media, Communication & Craft** | `05-media-and-craft` | 10 | **1,186** | 161 (13.6%) | 1,025 | 235 | Public speaking, PR crises, academic publishing, game dev, audio/music, film/visuals, writing, archival decay, localization & effective aid |
| **Biology, Medicine & Human Dynamics** | `06-biology-and-human` | 13 | **2,022** | 28 (1.4%) | 1,994 | 386 | Clinical trials, surgery, clinical specialties, pharma/wet-lab, veterinary, nutrition, food/agriculture, survival, athletics, burnout, learning, parenting & dating/social |

<details>
<summary><strong>Computing, Math & Security</strong> — 15 domains · 3,603 walls (2,365 code-provable · 1,238 informal · 957 Diamond S3)</summary>

| Domain | YAML File | Walls | Code-Provable | Informal-Only | Diamond S3 | Focus |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| **AI, Machine Learning & Data Science** | [`ai_ml_data.yaml`](data/domains/ai_ml_data.yaml) | 306 | 184 | 122 | 51 | Data leakage, reward hacking, benchmark Goodharting, model collapse & drift |
| **Cloud Infrastructure & SRE Outages** | [`cloud_devops_sre_incidents.yaml`](data/domains/cloud_devops_sre_incidents.yaml) | 247 | 110 | 137 | 66 | CrowdStrike/Fastly/S3 outages, retry storms, blast radius & backpressure |
| **Compilers, UB & Formal Verification** | [`compilers_pl_formal_verification.yaml`](data/domains/compilers_pl_formal_verification.yaml) | 301 | 212 | 89 | 88 | Strict aliasing, Rustonomicon UB, memory ordering & SMT/spec loopholes |
| **Cryptographic Protocols, ZK & MPC** | [`cryptography_math_protocols.yaml`](data/domains/cryptography_math_protocols.yaml) | 444 | 424 | 20 | 127 | Bleichenbacher, CRIME/POODLE/ROBOT, Fiat-Shamir, invalid-curve & RNG bugs |
| **Social Engineering & Corporate Fraud** | [`cyber_social_engineering_fraud.yaml`](data/domains/cyber_social_engineering_fraud.yaml) | 121 | 12 | 109 | 33 | BEC/CEO fraud, Wirecard/Madoff, SIM swaps, homograph attacks & wash trading |
| **Database Internals & Storage** | [`databases_storage_internals.yaml`](data/domains/databases_storage_internals.yaml) | 338 | 282 | 56 | 109 | Write skew, RAID write hole, XID wraparound, fsync lies, Raft/Paxos & LSM |
| **DeFi, Smart Contracts & MEV** | [`defi_web3_smart_contracts.yaml`](data/domains/defi_web3_smart_contracts.yaml) | 230 | 194 | 36 | 72 | Reentrancy, oracle manipulation, flash-loan exploits, weird ERC-20s & bridges |
| **GPU Kernels, HPC & ML Infra** | [`gpu_hpc_distributed_ml_infra.yaml`](data/domains/gpu_hpc_distributed_ml_infra.yaml) | 119 | 80 | 39 | 23 | Warp divergence, bank conflicts, NUMA/false sharing & silent data corruption |
| **Embedded Systems, RTOS & IoT** | [`hardware_embedded_firmware.yaml`](data/domains/hardware_embedded_firmware.yaml) | 136 | 57 | 79 | 27 | Priority inversion, watchdog/brownout/DMA bugs, wear-leveling & OTA bricking |
| **Mathematics, Statistics & Optimization** | [`math.yaml`](data/domains/math.yaml) | 317 | 302 | 15 | 122 | Counterexamples, paradoxes, false-proof obstructions & numerical traps |
| **Open Source & Platform Governance** | [`open_source_communities_governance.yaml`](data/domains/open_source_communities_governance.yaml) | 79 | 4 | 75 | 12 | Maintainer burnout, XZ-style social engineering, license wars & bus factor |
| **Programming & Distributed Systems** | [`programming.yaml`](data/domains/programming.yaml) | 262 | 122 | 140 | 51 | Outage postmortems, K8s, Postgres Don't-Do-This, FHE & concurrency |
| **Cybersecurity, AppSec & OpSec** | [`security_opsec.yaml`](data/domains/security_opsec.yaml) | 438 | 241 | 197 | 104 | OWASP hard walls, padding oracles, side-channels, auth/SQLi/SSRF & supply chain |
| **Semiconductors, VLSI & ASIC Tape-Out** | [`semiconductors_vlsi_asic.yaml`](data/domains/semiconductors_vlsi_asic.yaml) | 142 | 78 | 64 | 35 | CDC metastability, hold-time violations, antenna effect, electromigration & yield |
| **Networking, BGP, DNS, TCP & RF** | [`telecommunications_networking_rf.yaml`](data/domains/telecommunications_networking_rf.yaml) | 123 | 63 | 60 | 37 | BGP hijacks, route leaks, bufferbloat, congestion collapse & multipath fading |

</details>

<details>
<summary><strong>Engineering, Hardware & Physical World</strong> — 23 domains · 3,832 walls (680 code-provable · 3,152 informal · 920 Diamond S3)</summary>

| Domain | YAML File | Walls | Code-Provable | Informal-Only | Diamond S3 | Focus |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| **Building Physics, Acoustics & HVAC** | [`architecture_acoustics_hvac.yaml`](data/domains/architecture_acoustics_hvac.yaml) | 166 | 17 | 149 | 32 | Thermal bridging, dew-point condensation, Legionella, room modes & fire codes |
| **Automotive Mechanics & NHTSA Recalls** | [`automotive_mechanics_transport.yaml`](data/domains/automotive_mechanics_transport.yaml) | 213 | 19 | 194 | 38 | Live NHTSA federal recalls, brake fade, hydrolock, lift-off oversteer & EVs |
| **Piloting, IFR/IMC & ATC** | [`aviation_piloting_atc.yaml`](data/domains/aviation_piloting_atc.yaml) | 317 | 41 | 276 | 65 | Spatial disorientation, graveyard spiral, density altitude, icing & mode confusion |
| **Chemistry & Industrial Process Safety** | [`chemistry_lab_industrial_safety.yaml`](data/domains/chemistry_lab_industrial_safety.yaml) | 176 | 8 | 168 | 48 | US CSB explosions, exothermic runaway, dust/BLEVE, pyrophorics & lab fatalities |
| **Emergency Response & Crowd Physics** | [`crisis_emergency_disaster_response.yaml`](data/domains/crisis_emergency_disaster_response.yaml) | 130 | 13 | 117 | 35 | Crowd-crush shockwaves, normalcy bias, flashover/backdraft & grease fires |
| **Power Grids, Blackouts & Dams** | [`energy_grid_oil_renewables.yaml`](data/domains/energy_grid_oil_renewables.yaml) | 161 | 71 | 90 | 44 | Duck curve, black-start, frequency collapse & Banqiao/Vajont/Oroville failures |
| **Electrical Engineering & Thermal** | [`energy_hardware_ee.yaml`](data/domains/energy_hardware_ee.yaml) | 138 | 70 | 68 | 35 | Thermal runaway, ESD, latch-up, electromigration, corrosion, fatigue & PCB layout |
| **Wildfire, Forestry & Hydrology** | [`forestry_wildfire_water_resources.yaml`](data/domains/forestry_wildfire_water_resources.yaml) | 106 | 22 | 84 | 27 | Fire-suppression fuel loads, levee effect, Flint lead chemistry & subsidence |
| **Manufacturing & Medical Devices** | [`manufacturing.yaml`](data/domains/manufacturing.yaml) | 277 | 10 | 267 | 49 | FDA device recalls, DFM/materials failures, tin whiskers, bullwhip & QA traps |
| **Naval Architecture & Shipping** | [`maritime_naval_shipping.yaml`](data/domains/maritime_naval_shipping.yaml) | 180 | 36 | 144 | 53 | Free surface effect, parametric rolling, bow-door capsizing & Vasa stability |
| **Metallurgy, Welding & CNC Machining** | [`metallurgy_welding_machining_cnc.yaml`](data/domains/metallurgy_welding_machining_cnc.yaml) | 165 | 16 | 149 | 40 | Stainless galling, work hardening, sensitization, hydrogen cold cracking & chatter |
| **Mining, Tailings Dams & Geotech** | [`mining_geology_tunneling.yaml`](data/domains/mining_geology_tunneling.yaml) | 88 | 21 | 67 | 23 | Brumadinho/Aberfan, soil liquefaction, firedamp, Lake Peigneur & subsidence |
| **Oil & Gas, Offshore & Pipelines** | [`oil_gas_offshore_pipelines.yaml`](data/domains/oil_gas_offshore_pipelines.yaml) | 101 | 9 | 92 | 31 | Well blowouts, H2S olfactory fatigue, CUI corrosion, water hammer & hydrates |
| **Optics, Lasers & Photonics** | [`optics_lasers_photonics.yaml`](data/domains/optics_lasers_photonics.yaml) | 89 | 40 | 49 | 24 | Invisible IR retinal burns, back-reflection diode kill, fiber fuse & thermal lensing |
| **Physics & Hard Engineering** | [`physics_engineering.yaml`](data/domains/physics_engineering.yaml) | 121 | 66 | 55 | 48 | Aerospace, civil, structural, nuclear, thermal & control-system disasters |
| **Railways, Signaling & Freight** | [`rail_transit_high_speed.yaml`](data/domains/rail_transit_high_speed.yaml) | 86 | 28 | 58 | 21 | Sun kink buckling, Lac-Mégantic runaway, hot-box derailments & SPAD |
| **Real Estate & Construction** | [`real_estate_construction.yaml`](data/domains/real_estate_construction.yaml) | 446 | 46 | 400 | 94 | Structural collapses, defective materials, liens, zoning & leveraged busts |
| **Live Events, Festivals & Venues** | [`real_world_ops_events_venues.yaml`](data/domains/real_world_ops_events_venues.yaml) | 148 | 7 | 141 | 23 | Fyre/Woodstock '99, single-tunnel bottlenecks, stage wind collapses & liability |
| **Robotics, Control & Autonomous Vehicles** | [`robotics_control_drones.yaml`](data/domains/robotics_control_drones.yaml) | 102 | 47 | 55 | 20 | Integral windup, gimbal lock, Nyquist instability, Kalman divergence & sim2real |
| **Orbital Mechanics & Spacecraft** | [`space_aerospace_orbital.yaml`](data/domains/space_aerospace_orbital.yaml) | 152 | 55 | 97 | 45 | Kessler syndrome, Apollo/Soyuz, pogo oscillation, inverted G-switches & optics |
| **Supply Chain & Logistics Operations** | [`supply_chain_logistics.yaml`](data/domains/supply_chain_logistics.yaml) | 256 | 21 | 235 | 73 | Cascading failures, JIT fragility, human factors, CRM & single points of failure |
| **Procurement & Vendor Management** | [`supply_procurement_vendor_mgmt.yaml`](data/domains/supply_procurement_vendor_mgmt.yaml) | 109 | 4 | 105 | 29 | Boeing 787 outsourcing hollowing, vendor lock-in, lowballing & counterfeits |
| **Urban Planning & Civic Transit** | [`urban_planning_transport.yaml`](data/domains/urban_planning_transport.yaml) | 105 | 13 | 92 | 23 | Induced demand, Braess/Downs-Thomson paradoxes, bus bunching & megaprojects |

</details>

<details>
<summary><strong>Business, Finance, Sales & Law</strong> — 16 domains · 4,652 walls (367 code-provable · 4,285 informal · 1,309 Diamond S3)</summary>

| Domain | YAML File | Walls | Code-Provable | Informal-Only | Diamond S3 | Focus |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| **Corporate Accounting & Tax Audits** | [`accounting_audit_forensics_tax.yaml`](data/domains/accounting_audit_forensics_tax.yaml) | 277 | 15 | 262 | 95 | WorldCom CapEx fraud, Repo 105, §6672 payroll liability, Wayfair & 1099s |
| **Antitrust, Patents & Trademarks** | [`antitrust_ip_patents_licensing.yaml`](data/domains/antitrust_ip_patents_licensing.yaml) | 144 | 0 | 144 | 54 | Pre-filing disclosure destroying patents, genericide, naked licensing & GPL |
| **Business & Chapter 11 Bankruptcies** | [`business_bankruptcy.yaml`](data/domains/business_bankruptcy.yaml) | 509 | 38 | 471 | 152 | SEC Chapter 11 & Item 4.02 restatements, DIP cliffs & scaling deaths |
| **E-Commerce & Marketplaces** | [`ecommerce_marketplaces_networks.yaml`](data/domains/ecommerce_marketplaces_networks.yaml) | 236 | 29 | 207 | 59 | Disintermediation, cold-start failure, chargeback/return fraud & commingling |
| **Apparel, Textiles & Consumer Goods** | [`fashion_textiles_apparel_consumer.yaml`](data/domains/fashion_textiles_apparel_consumer.yaml) | 165 | 16 | 149 | 31 | Vanity-sizing returns, sole hydrolysis, MOQ cash traps, CPSIA & crocking |
| **Venture Capital, Boards & M&A** | [`fundraising_vc_ma.yaml`](data/domains/fundraising_vc_ma.yaml) | 514 | 93 | 421 | 170 | SAFE dilution, liquidation preferences, bad megamergers, earnouts & deadlocks |
| **Hiring, Management & Org Design** | [`hiring_management.yaml`](data/domains/hiring_management.yaml) | 291 | 6 | 285 | 65 | Broken incentives, interview traps, retention killers & org pathologies |
| **Restaurants, Retail & Franchising** | [`hospitality_retail_restaurants.yaml`](data/domains/hospitality_retail_restaurants.yaml) | 248 | 3 | 245 | 50 | Franchise cannibalization, loss-leader spirals, LBO debt & bad expansion |
| **Immigration, Visas & Global Taxes** | [`immigration_global_tax_mobility.yaml`](data/domains/immigration_global_tax_mobility.yaml) | 106 | 0 | 106 | 44 | Substantial presence, PFIC/FATCA/exit-tax traps, Schengen 90/180 & PE |
| **Insurance & Actuarial Risk** | [`insurance_actuarial_underwriting.yaml`](data/domains/insurance_actuarial_underwriting.yaml) | 166 | 32 | 134 | 49 | Death spirals, correlated catastrophes, LMX/CDS spirals & long-tail liability |
| **Investing, Trading & Financial Risk** | [`investing_trading.yaml`](data/domains/investing_trading.yaml) | 246 | 88 | 158 | 72 | Leverage blowups, liquidity cliffs, backtest overfitting, options & wash sales |
| **Law, Contracts & Corporate Governance** | [`law_contracts.yaml`](data/domains/law_contracts.yaml) | 470 | 5 | 465 | 161 | 83(b), IP assignment, Revlon duties, veil piercing, non-competes & clauses |
| **Marketing, Branding & Growth** | [`marketing.yaml`](data/domains/marketing.yaml) | 318 | 6 | 312 | 73 | Rebrand collapses, ad fraud, brand dilution, Osborne/Streisand & attribution |
| **Personal Finance, Scams & Freelancing** | [`personal_finance_career.yaml`](data/domains/personal_finance_career.yaml) | 225 | 9 | 216 | 50 | Predatory debt, scams, scope creep, non-payment & sequence-of-returns |
| **Product Design, UX & Human Factors** | [`product_ux_design.yaml`](data/domains/product_ux_design.yaml) | 212 | 7 | 205 | 64 | Dark patterns, feature creep, mode errors, alarm fatigue & onboarding traps |
| **Sales, Pricing & Negotiations** | [`sales.yaml`](data/domains/sales.yaml) | 525 | 20 | 505 | 120 | Enterprise deal killers, incentive distortions, freemium traps & ZOPA/BATNA |

</details>

<details>
<summary><strong>Strategy, Game Theory & Institutions</strong> — 8 domains · 753 walls (219 code-provable · 534 informal · 207 Diamond S3)</summary>

| Domain | YAML File | Walls | Code-Provable | Informal-Only | Diamond S3 | Focus |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| **Chess, Esports & Competitive Play** | [`chess_esports_competitive_strategy.yaml`](data/domains/chess_esports_competitive_strategy.yaml) | 54 | 14 | 40 | 18 | Zugzwang, poisoned pawns, back-rank blunders, hope chess & power creep |
| **Governance, Diplomacy & Institutions** | [`diplomacy_governance_institutions.yaml`](data/domains/diplomacy_governance_institutions.yaml) | 80 | 20 | 60 | 22 | Emergency-power capture, kleptocracy, sovereign defaults & voting traps |
| **Macroeconomics & Public Policy** | [`economics_macro_policy.yaml`](data/domains/economics_macro_policy.yaml) | 127 | 32 | 95 | 33 | Price controls, hyperinflation, Dutch disease, Jevons/Peltzman & Lucas critique |
| **Intelligence, OSINT & Counterintel** | [`intelligence_osint_counterintel.yaml`](data/domains/intelligence_osint_counterintel.yaml) | 101 | 29 | 72 | 27 | Mirror imaging, circular reporting (Curveball), stovepiping & OTP reuse |
| **Military Strategy & History** | [`military_geopolitics.yaml`](data/domains/military_geopolitics.yaml) | 89 | 5 | 84 | 17 | Victory disease, mission creep, overextension & historical collapses |
| **Game Theory & Mechanism Design** | [`negotiation_game_theory.yaml`](data/domains/negotiation_game_theory.yaml) | 154 | 48 | 106 | 50 | Dollar auction, hold-up, adverse selection, moral hazard & brinkmanship |
| **Logic, Epistemology & Reasoning** | [`philosophy_epistemology_reasoning.yaml`](data/domains/philosophy_epistemology_reasoning.yaml) | 65 | 32 | 33 | 22 | Chesterton's fence, map-territory, motte-and-bailey & McNamara fallacy |
| **Poker, Betting & Tail Risk** | [`poker_betting_decision_under_risk.yaml`](data/domains/poker_betting_decision_under_risk.yaml) | 83 | 39 | 44 | 18 | Tilt, Martingale ruin, reverse implied odds, non-ergodicity & resulting |

</details>

<details>
<summary><strong>Media, Communication & Craft</strong> — 10 domains · 1,186 walls (161 code-provable · 1,025 informal · 235 Diamond S3)</summary>

| Domain | YAML File | Walls | Code-Provable | Informal-Only | Diamond S3 | Focus |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| **Archival Decay & Conservation** | [`archaeology_museums_archival_preservation.yaml`](data/domains/archaeology_museums_archival_preservation.yaml) | 115 | 12 | 103 | 21 | Acidic paper, vinegar syndrome, nitrate fire, sticky-shed tape & bit rot |
| **Writing, Storytelling & Craft** | [`art_writing_craft_creativity.yaml`](data/domains/art_writing_craft_creativity.yaml) | 99 | 6 | 93 | 18 | Idiot plots, exposition dumps, flanderization, Chekhov's gun & committees |
| **Game Dev, Film & Virtual Economies** | [`gamedev_media_creator.yaml`](data/domains/gamedev_media_creator.yaml) | 164 | 31 | 133 | 37 | Netcode cheats, virtual hyperinflation, development hell & box-office flops |
| **Localization, Unicode & Culture** | [`linguistics_translation_cross_culture.yaml`](data/domains/linguistics_translation_cross_culture.yaml) | 100 | 43 | 57 | 16 | Turkish İ/ı crash, mojibake, RTL/LTR bugs, MM/DD dates & face-loss norms |
| **Music Production & Audio Mastering** | [`music_audio_production.yaml`](data/domains/music_audio_production.yaml) | 110 | 25 | 85 | 26 | Phase cancellation, comb filtering, loudness war, tinnitus & 360 deals |
| **Philanthropy, NGOs & Foreign Aid** | [`philanthropy_nonprofits_effective_aid.yaml`](data/domains/philanthropy_nonprofits_effective_aid.yaml) | 88 | 1 | 87 | 23 | PlayPump, Scared Straight backfire, free-goods market crush & overhead myths |
| **Film, Photography & Data Viz** | [`photography_film_visual_design.yaml`](data/domains/photography_film_visual_design.yaml) | 227 | 12 | 215 | 37 | 180-degree rule, rolling shutter, moiré, metamerism & colorblind charts |
| **PR Crises & Reputation Warfare** | [`pr_crisis_journalism_reputation.yaml`](data/domains/pr_crisis_journalism_reputation.yaml) | 105 | 2 | 103 | 21 | Streisand traps, non-apologies, SLAPP backfires & fabrication scandals |
| **Public Speaking & Rhetoric** | [`public_speaking_persuasion_debate.yaml`](data/domains/public_speaking_persuasion_debate.yaml) | 69 | 7 | 62 | 11 | Gish gallop, split-attention slides (Tufte), frame adoption & burying the lede |
| **Academic Research & Peer Review** | [`publishing_journalism_academic_research.yaml`](data/domains/publishing_journalism_academic_research.yaml) | 109 | 22 | 87 | 25 | HARKing, predatory journals, salami slicing, paper mills & replication crises |

</details>

<details>
<summary><strong>Biology, Medicine & Human Dynamics</strong> — 13 domains · 2,022 walls (28 code-provable · 1,994 informal · 386 Diamond S3)</summary>

| Domain | YAML File | Walls | Code-Provable | Informal-Only | Diamond S3 | Focus |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| **Food Safety, Agriculture & Ecology** | [`agriculture_food_ecology.yaml`](data/domains/agriculture_food_ecology.yaml) | 212 | 1 | 211 | 33 | Monoculture collapse, FDA food recalls, botulism & invasive species |
| **Clinical Trials & Medicine** | [`bio_medicine.yaml`](data/domains/bio_medicine.yaml) | 195 | 16 | 179 | 51 | Terminated Phase 3 trials, FDA drug recalls, surrogate endpoints & biases |
| **Social Dynamics, Dating & Relations** | [`dating_social.yaml`](data/domains/dating_social.yaml) | 121 | 0 | 121 | 15 | Attraction/trust killers, Gottman/reactance/limerence/attachment & calibration |
| **Dentistry, Ophthalmology & Derm** | [`dentistry_ophthalmology_derm.yaml`](data/domains/dentistry_ophthalmology_derm.yaml) | 137 | 0 | 137 | 26 | Bisphosphonate jaw necrosis, tap-water lens keratitis & steroid withdrawal |
| **Learning, Academia & Cognition** | [`education_performance.yaml`](data/domains/education_performance.yaml) | 102 | 0 | 102 | 26 | Munger misjudgment biases, sleep debt, Dunning-Kruger & planning fallacy |
| **Burnout, Addiction & Habits** | [`mental_health_burnout_habits.yaml`](data/domains/mental_health_burnout_habits.yaml) | 144 | 0 | 144 | 24 | Allostatic load, variable-ratio loops, hyperbolic discounting & rumination |
| **Nutrition & Drug Interactions** | [`nutrition_metabolism_longevity.yaml`](data/domains/nutrition_metabolism_longevity.yaml) | 96 | 0 | 96 | 23 | Refeeding syndrome, grapefruit CYP3A4 toxicity & lethal withdrawals |
| **Parenting & Child Development** | [`parenting_pedagogy_child_dev.yaml`](data/domains/parenting_pedagogy_child_dev.yaml) | 109 | 3 | 106 | 15 | Whole-language failures, learned helplessness, fixed-mindset praise & SIDS |
| **Pharma Manufacturing & Wet-Lab** | [`pharma_wetlab_bioprocessing.yaml`](data/domains/pharma_wetlab_bioprocessing.yaml) | 123 | 1 | 122 | 28 | Ritonavir polymorphism, HeLa/Mycoplasma contamination, GMP & cold chain |
| **Sports Science & Biomechanics** | [`sports_athletics_biomechanics.yaml`](data/domains/sports_athletics_biomechanics.yaml) | 142 | 2 | 140 | 27 | ACL/Achilles rupture mechanics, RED-S, second-impact concussion & cutting |
| **Surgery, Anesthesia & Diagnostics** | [`surgery_clinical_diagnostics.yaml`](data/domains/surgery_clinical_diagnostics.yaml) | 295 | 2 | 293 | 58 | Wrong-site surgery, intrathecal vincristine, malignant hyperthermia & sepsis |
| **Survival & Extreme Environments** | [`travel_survival_expeditions.yaml`](data/domains/travel_survival_expeditions.yaml) | 176 | 3 | 173 | 30 | Summit fever, HACE/HAPE, avalanche heuristics, hypothermia & rip currents |
| **Veterinary, Pets & Livestock** | [`veterinary_animal_husbandry.yaml`](data/domains/veterinary_animal_husbandry.yaml) | 170 | 0 | 170 | 30 | Xylitol dog lethality, lilies/permethrin in cats, bloat/GDV & biosecurity |

</details>

## Repository Layout (Pure YAML Data Only)

```text
negative-space/
├── data/
│   ├── domains/*.yaml       # 85 canonical domain YAML files (16,048 primary-blood walls, Diamond S3 sorted first)
│   ├── oracles.yaml         # 509 offloaded static-analyzer rules grouped by 36 deterministic CLI tools
│   ├── roles.yaml           # Exact lookup index of 209 profession role: tags & 29 geo: tags
│   └── index.yaml           # Compact always-on map (<170 lines) of every domain, env: kind|hybrid|wicked, tree & count
├── trees/                   # 15 flagship Experience Trees in native nested YAML (stage -> criterion -> walls[])
├── skill/SKILL.md           # Drop-in pure-YAML agent skill (Three-Layer Epistemic Rule + native rg/yq recipes)
├── scripts/
│   ├── build.py             # Rebuilds data/index.yaml, trees/*.yaml, EPISTEMIC_AUDIT.md, README.md & llms.txt
│   ├── harvest_yt.py        # Batch YouTube practitioner harvester (`yt-dlp` + proxy rotation + dedup)
│   └── verify.py            # Strict CI check (100% YAML syntax via CSafeLoader, schema, epistemic parity, anti-injection)
├── THESIS.md                # Unified thesis: Metrics Tree + Negative Space, Minimal Criterion, AlphaEvolve Gap & QUACQ
├── EPISTEMIC_AUDIT.md       # Full 3-layer epistemic breakdown across 13 harnesses & 85 domains
├── BENCHMARK.md             # Honest blind A/B/C + Paired CRN empirical evaluation
├── SOURCES.md               # Verified open registry of primary-blood failure archives & prior art
└── llms.txt                 # Agent-ready subdomain-indexed map
```

## Schema (`data/domains/<domain>.yaml`)

```yaml
domain: cryptography_math_protocols
pillar: 01-computing-and-math
env: kind
title: Cryptographic Protocols, ZK & MPC
walls:
  - id: CRYPTO-041
    subdomain: fiat_shamir_frozen_heart
    tier: S
    surprisal: 3
    scope: spec
    proof_mode: code_provable
    harness: zk_circuit_poc
    stage: 05_zk_circuits_fiat_shamir
    stpa: omitted
    if: Compiling an interactive zero-knowledge proof (Bulletproofs, Plonk, Girault) into a non-interactive proof via Fiat-Shamir.
    cue: Challenge hash call only absorbs prover commitment bytes while public inputs or VK sit outside the transcript helper.
    forbid: NEVER omit public inputs or initial commitment elements from the Fiat-Shamir transcript hash before deriving challenge scalars.
    unless: Protocol runs interactively with a live verifier sending fresh uniform random challenges after receiving all commitments.
    instead: Bind domain separator, circuit VK, all public inputs, and every round commitment sequentially into a structured transcript (e.g., Merlin/Sponge) before squeezing challenges.
    why: A malicious prover can compute challenge values first and forge valid-looking proofs for arbitrary false statements without knowing a witness.
    proof: Trail of Bits Frozen Heart vulnerability disclosure across Bulletproofs, Plonk, and Girault implementations.
    src: https://blog.trailofbits.com/2022/04/13/part-1-coordinated-disclosure-of-vulnerabilities-affecting-girault-bulletproofs-and-plonk/
```

## Verification & License

Run `python3 scripts/verify.py` to enforce 100% valid YAML parsing across all 85 domain files, `data/oracles.yaml`, `data/index.yaml`, and `trees/*.yaml`, strict epistemic `proof_mode` / `harness` tagging, sorted surprisal tiers (`S3 -> S2 -> S1`), zero Wikipedia leaks, zero static-oracle leaks, anti-injection Unicode/HTML hygiene, unique IDs, and 100% link parity across `EPISTEMIC_AUDIT.md`, `README.md`, and `llms.txt`. Released under **CC0 1.0 Universal** (public domain).
