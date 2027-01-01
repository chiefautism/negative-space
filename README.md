# negative-space

> **Experience is the entire space of what you could do, minus everything you learned NOT to do.**  
> Inspired by [*The Constraints Are the Spec*](https://chiefofautism.com/blog/constraints-are-the-spec/) · Companion to [`chiefautism/agent-primitives`](https://github.com/chiefautism/agent-primitives)

**`10,566`** distilled non-formal walls (**`100%` primary blood · `0%` Wikipedia** · **`2,129` Diamond S3** in [`data/diamond.jsonl`](data/diamond.jsonl)) · **`492`** deterministic CLI oracle routes (**`32`** tools) · **`5,441`** obvious & **`1,392`** Wikipedia walls purged · **`85`** domains · **`5,691`** verified source URLs · **zero dependencies**.

---

## Two-Layer Architecture (Why Prose Alone Is Wrong)

| Layer | What Breaks | Right Primitive |
| :--- | :--- | :--- |
| **Layer 0 — Formal / Machine-Checkable** (`data/oracle_routes.jsonl`, `492` rules) | Code UB, reentrancy, SQL migration locks, shell word-splitting, weak RNG, chess tactics, proof steps | **Don't use prose.** Run deterministic CLI tools (`slither`, `squawk`, `shellcheck`, `tsan`, `ubsan`, `miri`, `semgrep`, `lean4`, `stockfish`) from [`agent-primitives`](https://github.com/chiefautism/agent-primitives). `negspace` automatically routes matching queries to the exact CLI verifier. |
| **Layer 1 — Non-Formal / Specification & Open World** (`data/constraints.jsonl`, `10,566` walls) | Wrong specs, modeling errors, SEC/tax/IP/contract traps, physical/metallurgical/bio incompatibilities, operational cascades | **No compiler exists.** Use `negative-space` as an **additive blind-spot detector** inside a Hybrid Adversarial Prosecutor + persist project-specific incidents in `.negspace/local.jsonl`. |

Every raw record was audited across **3 strict axes**:
1. **Oracle Separation:** `492` machine-checkable rules were extracted out of prose into `data/oracle_routes.jsonl`.
2. **Surprisal & Source Distillation:** `5,441` zero-entropy / Captain-Obvious walls (`surprisal = 1`) and all `1,392` legacy Wikipedia entries were **permanently purged**, leaving **100% primary blood**: `8,437` practitioner scars (`S2`) and `2,129` counter-intuitive Diamond walls (`S3`, mirrored in [`data/diamond.jsonl`](data/diamond.jsonl)).
3. **Scope Tagging:** `8,431` high-leverage `spec` walls (architecture, protocols, contracts, law, economics, physics) separated from `2,135` hands-on `craft` micro-procedures.

## Empirical Benchmark ([Full Report → `BENCHMARK.md`](BENCHMARK.md))

We ran two strictly blind (`pro`-judged, anonymized X/Y/Z, stripped wall IDs) benchmarks across 10 hard non-formalizable design tasks:

- **Experiment 1 falsified Naive "Cage-First" prompting (`0/10` wins, `16.5/40` vs Vanilla `21.3/40` vs Self-Critique `32.0/40`):** dumping 10 narrow walls *before* drafting induces **Cage Tunnel Vision** (chasing niche walls while dropping baseline architecture) and **Bounded Prosecutor Blindness** (`0 violations` in 9/10 tasks).
- **Experiment 2 (Paired CRN, identical Turn-1 draft, equal 3-call compute & ~685-word budget) validated `Draft → Hybrid Negative-Space Prosecutor → Repair`:** recovered **`+9.7 pts` (`16.5 → 26.2`)**, crushed Vanilla (`26.2` vs `21.3`), tied full open Self-Critique **`5–5`** (`26.2` vs `26.4`), **beat Self-Critique on Coherence (`6.3` vs `5.8`) and Deployability (`6.1` vs `5.9`)**, and won by **`+10` / `+5` / `+5`** in high-scar regulatory/financial/pharma regimes (SEC Turnaround, Pharma GMP, Cross-Border Tax/Equity).
- `negspace loop`, `negspace mcp`, and [`skill/SKILL.md`](skill/SKILL.md) all implement this proven **Draft → Hybrid Prosecutor → Repair** architecture by default.

## Sample Diamond S3 Walls (Counter-Intuitive, Non-Formalizable)

- **`VLSI-030` (`DIAMOND-S3 · SPEC · PRIMARY`):** *Do NOT assume INT32 tensor-core accumulators in quantized integer GPU GEMMs are protected by hardware parity or ECC* — silent data corruption occurs with zero CUDA interrupts. ([arXiv:2609.19743](http://arxiv.org/abs/2609.19743v1))
- **`MKT-126` (`DIAMOND-S3 · SPEC · PRIMARY`):** *DO NOT immediately hard-block or return errors to coordinated click-fraud IPs* — immediate hard blocks hand the botnet a live calibration oracle to bypass your detector. ([HN](https://news.ycombinator.com/item?id=9628967))
- **`OPS-049` (`DIAMOND-S3 · SPEC · PRIMARY`):** *NEVER list a third-party transloader or warehouseman as sole consignee on a rail bill of lading* — creates non-party demurrage liability traps in U.S. courts. ([Harvard COLD](https://huggingface.co/datasets/harvard-lil/cold-cases))
- **`METAL-068` (`DIAMOND-S3 · SPEC · PRIMARY`):** *DO NOT directly DED-weld SS316L stainless steel into Cu-bearing Monel400 without a Ni-enriched transition layer* — copper dilution triggers hot cracking. ([arXiv:2407.16050](http://arxiv.org/abs/2407.16050v1))
- **`DB-167` (`DIAMOND-S3 · SPEC · PRIMARY`):** *NEVER assume ClickHouse MergeTree data in S3/GCS/Azure object storage is self-contained or recoverable via bucket-only backups and ATTACH.* ([ClickHouse #54644](https://github.com/ClickHouse/ClickHouse/issues/54644))

## Quickstart (CLI + Zero-Dependency MCP Server + Agent Skill)

Python 3.10+ standard library only (built-in **SQLite FTS5** index — `<15 ms` warm queries):

```bash
git clone https://github.com/chiefautism/negative-space.git && cd negative-space
pip install -e .   # optional (or run `PYTHONPATH=src python3 -m negspace`)

# 0. Direct agent bash/rg/duckdb queries (no embeddings or MCP required)
rg -i "fiat-shamir|ckks|halo2|disintermediation|fsync" data/diamond.jsonl
duckdb -c "SELECT id, domain, dont FROM 'data/diamond.jsonl' WHERE domain = 'cryptography_math_protocols' LIMIT 20;"

# 1. Compile a high-surprisal primary-blood Cage + automatic CLI oracle routing
negspace cage "Solidity staking vault division rounding and Postgres migration locking" --top 8
negspace cage "B2B enterprise SaaS pricing and cross-border contractor PE tax" --scope spec --min-surprisal 3

# 2. Generate the proven 3-step Draft -> Hybrid Negative-Space Prosecutor -> Repair pack
negspace loop "Design a cloud encrypted medical ML inference API" --scope spec --top 8 --mode prompt
negspace loop "Design a distressed hardware turnaround bridge" --scope spec --top 8 --mode claude

# 3. Query deterministic CLI oracle routes directly (Rule 0)
negspace oracles
negspace oracles "Rust unsafe pointer aliasing and shell word splitting"

# 4. Project-local CEGIS memory: record an incident your repo hit so agents never repeat it
negspace add --local --domain programming --subdomain cache_stampede --tier S --surprisal 3 \
  --dont "..." --when "..." --why "..." --proof "..." --source-url "local://postmortem-42"

# 5. Run zero-dependency stdio MCP server (for Claude Code / Codex / Antigravity)
negspace mcp
```

### Wire into Claude Code / Cursor / Antigravity MCP

```json
{
  "mcpServers": {
    "negative-space": {
      "command": "python3",
      "args": ["-m", "negspace", "mcp"],
      "env": { "PYTHONPATH": "/absolute/path/to/negative-space/src" }
    }
  }
}
```

Drop [`skill/SKILL.md`](skill/SKILL.md) into your agent's skills directory for automatic **Two-Layer Rule** enforcement.

## Browse All 85 Domains (6 Pillars)

| Pillar | Directory | Domains | Walls | Diamond S3 | Scope |
| --- | --- | ---: | ---: | ---: | --- |
| **Computing, Math & Security** | [`domains/01-computing-and-math/`](domains/01-computing-and-math/README.md) | 15 | **3,265** | 829 | Mathematics, distributed systems, compilers/UB, databases, GPU/HPC, cryptography, AppSec, DeFi, ML & networks |
| **Engineering, Hardware & Physical World** | [`domains/02-engineering-and-physical/`](domains/02-engineering-and-physical/README.md) | 23 | **2,432** | 450 | Space, aviation, robotics, optics, VLSI, electrical, grids, oil/gas, chemistry, metallurgy, mining, auto, rail, maritime, real estate & crisis physics |
| **Business, Finance, Sales & Law** | [`domains/03-business-and-markets/`](domains/03-business-and-markets/README.md) | 16 | **2,209** | 468 | SEC bankruptcies, accounting forensics, VC/M&A, marketplaces, sales, marketing, UX, retail, hiring, contracts, IP/antitrust, investing, insurance & global taxes |
| **Strategy, Game Theory & Institutions** | [`domains/04-strategy-and-institutions/`](domains/04-strategy-and-institutions/README.md) | 8 | **563** | 130 | Macroeconomics, governance, intelligence/OSINT, game theory, poker/risk, chess/esports, military strategy & formal logic |
| **Media, Communication & Craft** | [`domains/05-media-and-craft/`](domains/05-media-and-craft/README.md) | 10 | **793** | 110 | Public speaking, PR crises, academic publishing, game dev, audio/music, film/visuals, writing, archival decay, localization & effective aid |
| **Biology, Medicine & Human Dynamics** | [`domains/06-biology-and-human/`](domains/06-biology-and-human/README.md) | 13 | **1,304** | 142 | Clinical trials, surgery, clinical specialties, pharma/wet-lab, veterinary, nutrition, food/agriculture, survival, athletics, burnout, learning, parenting & dating/social |

<details>
<summary><strong>Computing, Math & Security</strong> — 15 domains · 3,265 walls (829 Diamond S3)</summary>

| Domain | Walls | Diamond S3 | Focus |
| --- | ---: | ---: | --- |
| [Mathematics, Statistics & Optimization](domains/01-computing-and-math/math.md) | 317 | 122 | Counterexamples, paradoxes, false-proof obstructions & numerical traps |
| [Programming & Distributed Systems](domains/01-computing-and-math/programming.md) | 242 | 43 | Outage postmortems, K8s, Postgres Don't-Do-This, FHE & concurrency |
| [Database Internals & Storage](domains/01-computing-and-math/databases-storage.md) | 335 | 94 | Write skew, RAID write hole, XID wraparound, fsync lies, Raft/Paxos & LSM |
| [Cloud Infrastructure & SRE Outages](domains/01-computing-and-math/cloud-sre.md) | 197 | 48 | CrowdStrike/Fastly/S3 outages, retry storms, blast radius & backpressure |
| [Compilers, UB & Formal Verification](domains/01-computing-and-math/compilers-ub.md) | 304 | 88 | Strict aliasing, Rustonomicon UB, memory ordering & SMT/spec loopholes |
| [GPU Kernels, HPC & ML Infra](domains/01-computing-and-math/gpu-hpc.md) | 117 | 22 | Warp divergence, bank conflicts, NUMA/false sharing & silent data corruption |
| [Cybersecurity, AppSec & OpSec](domains/01-computing-and-math/security-opsec.md) | 382 | 86 | OWASP hard walls, padding oracles, side-channels, auth/SQLi/SSRF & supply chain |
| [Cryptographic Protocols, ZK & MPC](domains/01-computing-and-math/crypto-protocols.md) | 460 | 130 | Bleichenbacher, CRIME/POODLE/ROBOT, Fiat-Shamir, invalid-curve & RNG bugs |
| [Social Engineering & Corporate Fraud](domains/01-computing-and-math/fraud-social-eng.md) | 69 | 20 | BEC/CEO fraud, Wirecard/Madoff, SIM swaps, homograph attacks & wash trading |
| [DeFi, Smart Contracts & MEV](domains/01-computing-and-math/defi-smart-contracts.md) | 226 | 66 | Reentrancy, oracle manipulation, flash-loan exploits, weird ERC-20s & bridges |
| [AI, Machine Learning & Data Science](domains/01-computing-and-math/ai-ml-data.md) | 263 | 39 | Data leakage, reward hacking, benchmark Goodharting, model collapse & drift |
| [Networking, BGP, DNS, TCP & RF](domains/01-computing-and-math/networking-bgp-rf.md) | 100 | 30 | BGP hijacks, route leaks, bufferbloat, congestion collapse & multipath fading |
| [Semiconductors, VLSI & ASIC Tape-Out](domains/01-computing-and-math/semiconductors-vlsi.md) | 99 | 18 | CDC metastability, hold-time violations, antenna effect, electromigration & yield |
| [Embedded Systems, RTOS & IoT](domains/01-computing-and-math/embedded-firmware.md) | 94 | 15 | Priority inversion, watchdog/brownout/DMA bugs, wear-leveling & OTA bricking |
| [Open Source & Platform Governance](domains/01-computing-and-math/open-source-governance.md) | 60 | 8 | Maintainer burnout, XZ-style social engineering, license wars & bus factor |

</details>

<details>
<summary><strong>Engineering, Hardware & Physical World</strong> — 23 domains · 2,432 walls (450 Diamond S3)</summary>

| Domain | Walls | Diamond S3 | Focus |
| --- | ---: | ---: | --- |
| [Physics & Hard Engineering](domains/02-engineering-and-physical/physics-engineering.md) | 76 | 22 | Aerospace, civil, structural, nuclear, thermal & control-system disasters |
| [Orbital Mechanics & Spacecraft](domains/02-engineering-and-physical/space-orbital.md) | 108 | 27 | Kessler syndrome, Apollo/Soyuz, pogo oscillation, inverted G-switches & optics |
| [Piloting, IFR/IMC & ATC](domains/02-engineering-and-physical/aviation-piloting.md) | 224 | 35 | Spatial disorientation, graveyard spiral, density altitude, icing & mode confusion |
| [Robotics, Control & Autonomous Vehicles](domains/02-engineering-and-physical/robotics-control.md) | 87 | 14 | Integral windup, gimbal lock, Nyquist instability, Kalman divergence & sim2real |
| [Optics, Lasers & Photonics](domains/02-engineering-and-physical/optics-lasers.md) | 72 | 19 | Invisible IR retinal burns, back-reflection diode kill, fiber fuse & thermal lensing |
| [Electrical Engineering & Thermal](domains/02-engineering-and-physical/electrical-hardware.md) | 103 | 21 | Thermal runaway, ESD, latch-up, electromigration, corrosion, fatigue & PCB layout |
| [Power Grids, Blackouts & Dams](domains/02-engineering-and-physical/power-grids-dams.md) | 121 | 29 | Duck curve, black-start, frequency collapse & Banqiao/Vajont/Oroville failures |
| [Oil & Gas, Offshore & Pipelines](domains/02-engineering-and-physical/oil-gas-pipelines.md) | 69 | 21 | Well blowouts, H2S olfactory fatigue, CUI corrosion, water hammer & hydrates |
| [Chemistry & Industrial Process Safety](domains/02-engineering-and-physical/chemistry-process-safety.md) | 90 | 15 | US CSB explosions, exothermic runaway, dust/BLEVE, pyrophorics & lab fatalities |
| [Metallurgy, Welding & CNC Machining](domains/02-engineering-and-physical/metallurgy-cnc.md) | 106 | 17 | Stainless galling, work hardening, sensitization, hydrogen cold cracking & chatter |
| [Mining, Tailings Dams & Geotech](domains/02-engineering-and-physical/mining-geotech.md) | 56 | 10 | Brumadinho/Aberfan, soil liquefaction, firedamp, Lake Peigneur & subsidence |
| [Manufacturing & Medical Devices](domains/02-engineering-and-physical/manufacturing-devices.md) | 210 | 27 | FDA device recalls, DFM/materials failures, tin whiskers, bullwhip & QA traps |
| [Automotive Mechanics & NHTSA Recalls](domains/02-engineering-and-physical/automotive-nhtsa.md) | 129 | 14 | Live NHTSA federal recalls, brake fade, hydrolock, lift-off oversteer & EVs |
| [Railways, Signaling & Freight](domains/02-engineering-and-physical/rail-transit.md) | 71 | 17 | Sun kink buckling, Lac-Mégantic runaway, hot-box derailments & SPAD |
| [Naval Architecture & Shipping](domains/02-engineering-and-physical/maritime-naval.md) | 87 | 21 | Free surface effect, parametric rolling, bow-door capsizing & Vasa stability |
| [Supply Chain & Logistics Operations](domains/02-engineering-and-physical/supply-chain-ops.md) | 147 | 34 | Cascading failures, JIT fragility, human factors, CRM & single points of failure |
| [Procurement & Vendor Management](domains/02-engineering-and-physical/procurement-vendors.md) | 62 | 11 | Boeing 787 outsourcing hollowing, vendor lock-in, lowballing & counterfeits |
| [Real Estate & Construction](domains/02-engineering-and-physical/real-estate-construction.md) | 198 | 26 | Structural collapses, defective materials, liens, zoning & leveraged busts |
| [Building Physics, Acoustics & HVAC](domains/02-engineering-and-physical/architecture-hvac.md) | 100 | 7 | Thermal bridging, dew-point condensation, Legionella, room modes & fire codes |
| [Urban Planning & Civic Transit](domains/02-engineering-and-physical/urban-planning.md) | 81 | 14 | Induced demand, Braess/Downs-Thomson paradoxes, bus bunching & megaprojects |
| [Wildfire, Forestry & Hydrology](domains/02-engineering-and-physical/wildfire-hydrology.md) | 73 | 19 | Fire-suppression fuel loads, levee effect, Flint lead chemistry & subsidence |
| [Emergency Response & Crowd Physics](domains/02-engineering-and-physical/crisis-emergency.md) | 86 | 21 | Crowd-crush shockwaves, normalcy bias, flashover/backdraft & grease fires |
| [Live Events, Festivals & Venues](domains/02-engineering-and-physical/live-events-venues.md) | 76 | 9 | Fyre/Woodstock '99, single-tunnel bottlenecks, stage wind collapses & liability |

</details>

<details>
<summary><strong>Business, Finance, Sales & Law</strong> — 16 domains · 2,209 walls (468 Diamond S3)</summary>

| Domain | Walls | Diamond S3 | Focus |
| --- | ---: | ---: | --- |
| [Business & Chapter 11 Bankruptcies](domains/03-business-and-markets/bankruptcy-unit-econ.md) | 226 | 49 | SEC Chapter 11 & Item 4.02 restatements, DIP cliffs & scaling deaths |
| [Corporate Accounting & Tax Audits](domains/03-business-and-markets/accounting-forensics.md) | 143 | 45 | WorldCom CapEx fraud, Repo 105, §6672 payroll liability, Wayfair & 1099s |
| [Venture Capital, Boards & M&A](domains/03-business-and-markets/vc-fundraising-ma.md) | 136 | 29 | SAFE dilution, liquidation preferences, bad megamergers, earnouts & deadlocks |
| [E-Commerce & Marketplaces](domains/03-business-and-markets/marketplaces-ecommerce.md) | 93 | 20 | Disintermediation, cold-start failure, chargeback/return fraud & commingling |
| [Sales, Pricing & Negotiations](domains/03-business-and-markets/sales-pricing.md) | 195 | 23 | Enterprise deal killers, incentive distortions, freemium traps & ZOPA/BATNA |
| [Marketing, Branding & Growth](domains/03-business-and-markets/marketing-growth.md) | 113 | 6 | Rebrand collapses, ad fraud, brand dilution, Osborne/Streisand & attribution |
| [Product Design, UX & Human Factors](domains/03-business-and-markets/product-ux.md) | 71 | 6 | Dark patterns, feature creep, mode errors, alarm fatigue & onboarding traps |
| [Restaurants, Retail & Franchising](domains/03-business-and-markets/retail-hospitality.md) | 116 | 13 | Franchise cannibalization, loss-leader spirals, LBO debt & bad expansion |
| [Apparel, Textiles & Consumer Goods](domains/03-business-and-markets/apparel-cpg.md) | 122 | 18 | Vanity-sizing returns, sole hydrolysis, MOQ cash traps, CPSIA & crocking |
| [Hiring, Management & Org Design](domains/03-business-and-markets/hiring-management.md) | 120 | 13 | Broken incentives, interview traps, retention killers & org pathologies |
| [Law, Contracts & Corporate Governance](domains/03-business-and-markets/law-contracts.md) | 296 | 96 | 83(b), IP assignment, Revlon duties, veil piercing, non-competes & clauses |
| [Antitrust, Patents & Trademarks](domains/03-business-and-markets/antitrust-ip-patents.md) | 108 | 40 | Pre-filing disclosure destroying patents, genericide, naked licensing & GPL |
| [Investing, Trading & Financial Risk](domains/03-business-and-markets/investing-trading.md) | 163 | 41 | Leverage blowups, liquidity cliffs, backtest overfitting, options & wash sales |
| [Insurance & Actuarial Risk](domains/03-business-and-markets/insurance-actuarial.md) | 139 | 38 | Death spirals, correlated catastrophes, LMX/CDS spirals & long-tail liability |
| [Personal Finance, Scams & Freelancing](domains/03-business-and-markets/personal-finance-freelance.md) | 97 | 6 | Predatory debt, scams, scope creep, non-payment & sequence-of-returns |
| [Immigration, Visas & Global Taxes](domains/03-business-and-markets/immigration-global-tax.md) | 71 | 25 | Substantial presence, PFIC/FATCA/exit-tax traps, Schengen 90/180 & PE |

</details>

<details>
<summary><strong>Strategy, Game Theory & Institutions</strong> — 8 domains · 563 walls (130 Diamond S3)</summary>

| Domain | Walls | Diamond S3 | Focus |
| --- | ---: | ---: | --- |
| [Macroeconomics & Public Policy](domains/04-strategy-and-institutions/macroeconomics-policy.md) | 96 | 17 | Price controls, hyperinflation, Dutch disease, Jevons/Peltzman & Lucas critique |
| [Governance, Diplomacy & Institutions](domains/04-strategy-and-institutions/diplomacy-governance.md) | 65 | 18 | Emergency-power capture, kleptocracy, sovereign defaults & voting traps |
| [Intelligence, OSINT & Counterintel](domains/04-strategy-and-institutions/intelligence-osint.md) | 67 | 15 | Mirror imaging, circular reporting (Curveball), stovepiping & OTP reuse |
| [Game Theory & Mechanism Design](domains/04-strategy-and-institutions/game-theory-strategy.md) | 129 | 41 | Dollar auction, hold-up, adverse selection, moral hazard & brinkmanship |
| [Poker, Betting & Tail Risk](domains/04-strategy-and-institutions/poker-decision-risk.md) | 68 | 12 | Tilt, Martingale ruin, reverse implied odds, non-ergodicity & resulting |
| [Chess, Esports & Competitive Play](domains/04-strategy-and-institutions/chess-esports.md) | 33 | 7 | Zugzwang, poisoned pawns, back-rank blunders, hope chess & power creep |
| [Military Strategy & History](domains/04-strategy-and-institutions/military-geopolitics.md) | 61 | 10 | Victory disease, mission creep, overextension & historical collapses |
| [Logic, Epistemology & Reasoning](domains/04-strategy-and-institutions/logic-epistemology.md) | 44 | 10 | Chesterton's fence, map-territory, motte-and-bailey & McNamara fallacy |

</details>

<details>
<summary><strong>Media, Communication & Craft</strong> — 10 domains · 793 walls (110 Diamond S3)</summary>

| Domain | Walls | Diamond S3 | Focus |
| --- | ---: | ---: | --- |
| [Public Speaking & Rhetoric](domains/05-media-and-craft/public-speaking-rhetoric.md) | 49 | 8 | Gish gallop, split-attention slides (Tufte), frame adoption & burying the lede |
| [PR Crises & Reputation Warfare](domains/05-media-and-craft/pr-crisis-reputation.md) | 63 | 8 | Streisand traps, non-apologies, SLAPP backfires & fabrication scandals |
| [Academic Research & Peer Review](domains/05-media-and-craft/academic-publishing.md) | 69 | 10 | HARKing, predatory journals, salami slicing, paper mills & replication crises |
| [Game Dev, Film & Virtual Economies](domains/05-media-and-craft/gamedev-film-media.md) | 98 | 15 | Netcode cheats, virtual hyperinflation, development hell & box-office flops |
| [Music Production & Audio Mastering](domains/05-media-and-craft/music-audio.md) | 88 | 16 | Phase cancellation, comb filtering, loudness war, tinnitus & 360 deals |
| [Film, Photography & Data Viz](domains/05-media-and-craft/film-photography-viz.md) | 153 | 14 | 180-degree rule, rolling shutter, moiré, metamerism & colorblind charts |
| [Writing, Storytelling & Craft](domains/05-media-and-craft/writing-storytelling.md) | 70 | 10 | Idiot plots, exposition dumps, flanderization, Chekhov's gun & committees |
| [Archival Decay & Conservation](domains/05-media-and-craft/archival-preservation.md) | 77 | 9 | Acidic paper, vinegar syndrome, nitrate fire, sticky-shed tape & bit rot |
| [Localization, Unicode & Culture](domains/05-media-and-craft/localization-culture.md) | 70 | 8 | Turkish İ/ı crash, mojibake, RTL/LTR bugs, MM/DD dates & face-loss norms |
| [Philanthropy, NGOs & Foreign Aid](domains/05-media-and-craft/philanthropy-aid.md) | 56 | 12 | PlayPump, Scared Straight backfire, free-goods market crush & overhead myths |

</details>

<details>
<summary><strong>Biology, Medicine & Human Dynamics</strong> — 13 domains · 1,304 walls (142 Diamond S3)</summary>

| Domain | Walls | Diamond S3 | Focus |
| --- | ---: | ---: | --- |
| [Clinical Trials & Medicine](domains/06-biology-and-human/clinical-trials-medicine.md) | 122 | 24 | Terminated Phase 3 trials, FDA drug recalls, surrogate endpoints & biases |
| [Surgery, Anesthesia & Diagnostics](domains/06-biology-and-human/surgery-diagnostics.md) | 174 | 18 | Wrong-site surgery, intrathecal vincristine, malignant hyperthermia & sepsis |
| [Dentistry, Ophthalmology & Derm](domains/06-biology-and-human/dental-ophth-derm.md) | 85 | 8 | Bisphosphonate jaw necrosis, tap-water lens keratitis & steroid withdrawal |
| [Pharma Manufacturing & Wet-Lab](domains/06-biology-and-human/pharma-wetlab.md) | 83 | 14 | Ritonavir polymorphism, HeLa/Mycoplasma contamination, GMP & cold chain |
| [Veterinary, Pets & Livestock](domains/06-biology-and-human/veterinary-livestock.md) | 91 | 4 | Xylitol dog lethality, lilies/permethrin in cats, bloat/GDV & biosecurity |
| [Nutrition & Drug Interactions](domains/06-biology-and-human/nutrition-metabolism.md) | 70 | 10 | Refeeding syndrome, grapefruit CYP3A4 toxicity & lethal withdrawals |
| [Food Safety, Agriculture & Ecology](domains/06-biology-and-human/food-agriculture-ecology.md) | 138 | 11 | Monoculture collapse, FDA food recalls, botulism & invasive species |
| [Survival & Extreme Environments](domains/06-biology-and-human/survival-expeditions.md) | 116 | 17 | Summit fever, HACE/HAPE, avalanche heuristics, hypothermia & rip currents |
| [Sports Science & Biomechanics](domains/06-biology-and-human/sports-biomechanics.md) | 83 | 7 | ACL/Achilles rupture mechanics, RED-S, second-impact concussion & cutting |
| [Burnout, Addiction & Habits](domains/06-biology-and-human/burnout-habits.md) | 101 | 11 | Allostatic load, variable-ratio loops, hyperbolic discounting & rumination |
| [Learning, Academia & Cognition](domains/06-biology-and-human/learning-cognition.md) | 64 | 7 | Munger misjudgment biases, sleep debt, Dunning-Kruger & planning fallacy |
| [Parenting & Child Development](domains/06-biology-and-human/parenting-pedagogy.md) | 81 | 5 | Whole-language failures, learned helplessness, fixed-mindset praise & SIDS |
| [Social Dynamics, Dating & Relations](domains/06-biology-and-human/dating-social.md) | 96 | 6 | Attraction/trust killers, Gottman/reactance/limerence/attachment & calibration |

</details>

## Repository Layout

```text
negative-space/
├── data/
│   ├── diamond.jsonl        # 2,129 counter-intuitive Diamond S3 walls only (agent fast-scan concentrate)
│   ├── constraints.jsonl    # 10,566 distilled 100% primary-blood non-formal walls (0% Wikipedia, 5,441 obvious purged)
│   ├── oracle_routes.jsonl  # 492 machine-checkable rules routed to 32 deterministic CLI tools
│   └── manifest.json        # Compact taxonomy, primary-blood share & Diamond S3 stats
├── domains/                 # 85 Markdown catalogs grouped into 6 pillars (Diamond S3 sorted first)
├── src/negspace/            # Zero-dependency SQLite FTS5 engine, oracle router, CLI & stdio MCP server
├── skill/SKILL.md           # Drop-in agent skill (Two-Layer Rule + Draft -> Hybrid Prosecutor -> Repair)
├── scripts/
│   ├── build.py             # Rebuilds domains/, manifest.json, README.md & llms.txt from JSONL
│   ├── harvest_yt.py        # Batch YouTube practitioner harvester (`yt-dlp` + proxy rotation + dedup)
│   └── verify.py            # Strict CI check (schema, zero obvious/oracle leaks, link & count parity)
├── BENCHMARK.md             # Honest blind A/B/C + Paired CRN empirical evaluation
├── SOURCES.md               # Verified open registry of 40+ primary-blood archives & prior art
├── llms.txt                 # Agent-ready index
└── pyproject.toml
```

## Schema (`data/constraints.jsonl`)

```json
{
  "id": "VLSI-030",
  "pillar": "01-computing-and-math",
  "domain": "semiconductors_vlsi_asic",
  "subdomain": "tensor_core_reliability",
  "signal_tier": "S",
  "source_kind": "primary_blood",
  "verifiability": "non_formal",
  "surprisal": 3,
  "scope": "spec",
  "dont": "Do NOT assume INT32 tensor-core accumulators used in quantized integer GPU GEMMs are protected by hardware parity or ECC.",
  "when": "Running quantized integer matrix multiplications (e.g., INT8 LLM inference) on GPU tensor cores.",
  "why_it_breaks": "Because tensor-core INT32 accumulators lack both parity and ECC hardware, single or multi-bit transient faults produce silent numerical corruption without raising any hardware or CUDA error.",
  "proof": "arXiv:2609.19743v1 (\"Syndrome Decoding for Silent Data Corruption in Quantized Integer GPU Arithmetic\") explicitly documents that INT32 accumulators inside GPU tensor cores have neither parity nor ECC, causing transient datapath faults to return valid-format wrong integers with no interrupt.",
  "source_url": "http://arxiv.org/abs/2609.19743v1"
}
```

## Verification & License

Run `python3 scripts/verify.py` to enforce zero Captain-Obvious (`surprisal=1`) leaks, zero `machine_oracle` leaks inside `constraints.jsonl`, unique IDs, valid URLs, and 100% parity across all 85 domain files, `manifest.json`, `README.md`, and `llms.txt`. Released under **CC0 1.0 Universal** (public domain).
