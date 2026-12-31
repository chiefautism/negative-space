# negative-space

> **Experience is the entire space of what you could do, minus everything you learned NOT to do.**  
> Inspired by [*The Constraints Are the Spec*](https://chiefofautism.com/blog/constraints-are-the-spec/) · Companion to [`chiefautism/agent-primitives`](https://github.com/chiefautism/agent-primitives)

**`13,995`** verified constraints (**`11,381` primary blood · `81.3%` non-Wikipedia**) · **`85`** domains · **`6`** pillars · **`5,579`** unique source URLs · **`Tier S: 7,231`** / **`A: 5,414`** / **`B: 1,350`** · zero dependencies.

---

## Why This Exists

- **Cutting planes beat tips:** Positive advice is poisoned by survivorship bias. A verified failure wall `(DON'T, WHEN, WHY, PROOF)` slices off an entire half-space of doomed solutions at once.
- **Constraints force breakthroughs:** Unconstrained optimization — human or LLM — takes the cheapest shortcut and Goodharts the metric. Lock an optimizer inside real domain walls and the only remaining path is genuine structural novelty.
- **No context-free platitudes:** Every record binds the ban to its exact **regime (`when`)**, **causal failure mechanism (`why_it_breaks`)**, and **grounded receipt (`proof` + verified `source_url`)**.
- **One prompt pass isn't enough:** Models handwave around constraints when prompted once. `negspace loop` runs an iterative **Synthesizer ↔ Adversarial Prosecutor** loop until `violations == []`.

## Sample Walls (What Signal Density Looks Like)

- **`DEFI-028` (Tier S · Smart Contracts):** *NEVER assume `ERC20.totalSupply()` stays below `type(uint256).max` inside one tx* — MakerDAO's flash-mint module lets anyone mint up to `uint256.max` DAI within a single transaction. ([weird-erc20](https://github.com/d-xo/weird-erc20))
- **`BIZ-004` (Tier S · Chapter 11):** *DO NOT assume a parent bank holding company's Chapter 11 filing forces closure or operational freeze of its operating subsidiary bank branches* — holding-company insolvency decouples legally from regulated operating subsidiaries. ([SEC 8-K](https://www.sec.gov/Archives/edgar/data/726990/000119312510239975/d8k.htm))
- **`PROG-036` (Tier S · FHE Compilers):** *DO NOT rely on crash monitoring to verify FHE compilers* — bugs silently corrupt encrypted arithmetic while emitting valid-looking ciphertexts (HERTA uncovered 21 bugs across 3 leading FHE frameworks). ([arXiv:2606.22519](http://arxiv.org/abs/2606.22519v1))
- **`SOCIAL-106` (Tier B · Social Calibration):** *DO NOT perform intentional blunders to appear relatable before establishing high competence* — the pratfall effect raises attraction only after high status/competence is proven; beforehand it tanks perception. ([Pratfall effect](https://en.wikipedia.org/wiki/Pratfall_effect))

## Quickstart

Zero external dependencies (Python 3.10+ standard library only):

```bash
git clone https://github.com/chiefautism/negative-space.git && cd negative-space
pip install -e .   # optional: installs the `negspace` CLI (or run `PYTHONPATH=src python3 -m negspace`)

# Corpus stats & domain index
negspace stats
negspace domains --pillar 03-business-and-markets

# Search by pillar, domain, hardness tier, or substring
negspace search --domain math --tier S --limit 15
negspace search --domain dating_social --limit 20
negspace search "Chapter 11" --limit 10

# Compile a BM25-ranked Constraint Cage for ANY problem (use --primary-only to exclude Wikipedia)
negspace cage "B2B SaaS enterprise pricing and SAFE fundraising dilution" --primary-only --top 15
negspace cage "PID integral windup Kalman filter firmware OTA" --primary-only --top 15

# Generate a Synthesizer + Adversarial Prosecutor prompt pack (or run live via headless `claude` CLI)
negspace loop "Design a cloud FHE inference service" --primary-only --top 15 --mode prompt
negspace loop "Design a B2B hardware HaaS capital structure" --primary-only --top 15 --mode claude --max-rounds 4

# CEGIS writeback: commit a newly discovered counterexample/failure wall straight into the corpus
negspace add --domain math --subdomain topology_compactness --tier S --dont "..." --when "..." --why "..." --proof "..." --source-url "https://..."

# Direct SQL over the canonical dataset with DuckDB
duckdb -c "SELECT pillar, count(*) AS walls FROM read_json_auto('data/constraints.jsonl') GROUP BY 1 ORDER BY 1;"
```

## Browse All 85 Domains (6 Pillars)

| Pillar | Directory | Domains | Constraints | Scope |
| --- | --- | ---: | ---: | --- |
| **Computing, Math & Security** | [`domains/01-computing-and-math/`](domains/01-computing-and-math/README.md) | 15 | **3,292** | Mathematics, distributed systems, compilers/UB, databases, GPU/HPC, cryptography, AppSec, DeFi, ML & networks |
| **Engineering, Hardware & Physical World** | [`domains/02-engineering-and-physical/`](domains/02-engineering-and-physical/README.md) | 23 | **3,540** | Space, aviation, robotics, optics, VLSI, electrical, grids, oil/gas, chemistry, metallurgy, mining, auto, rail, maritime, real estate & crisis physics |
| **Business, Finance, Sales & Law** | [`domains/03-business-and-markets/`](domains/03-business-and-markets/README.md) | 16 | **2,455** | SEC bankruptcies, accounting forensics, VC/M&A, marketplaces, sales, marketing, UX, retail, hiring, contracts, IP/antitrust, investing, insurance & global taxes |
| **Strategy, Game Theory & Institutions** | [`domains/04-strategy-and-institutions/`](domains/04-strategy-and-institutions/README.md) | 8 | **1,018** | Macroeconomics, governance, intelligence/OSINT, game theory, poker/risk, chess/esports, military strategy & formal logic |
| **Media, Communication & Craft** | [`domains/05-media-and-craft/`](domains/05-media-and-craft/README.md) | 10 | **1,381** | Public speaking, PR crises, academic publishing, game dev, audio/music, film/visuals, writing, archival decay, localization & effective aid |
| **Biology, Medicine & Human Dynamics** | [`domains/06-biology-and-human/`](domains/06-biology-and-human/README.md) | 13 | **2,309** | Clinical trials, surgery, clinical specialties, pharma/wet-lab, veterinary, nutrition, food/agriculture, survival, athletics, burnout, learning, parenting & dating/social |

<details>
<summary><strong>Computing, Math & Security</strong> — 15 domains · 3,292 constraints</summary>

| Domain | Constraints | Focus |
| --- | ---: | --- |
| [Mathematics, Statistics & Optimization](domains/01-computing-and-math/math.md) | 219 | Counterexamples, paradoxes, false-proof obstructions & numerical traps |
| [Programming & Distributed Systems](domains/01-computing-and-math/programming.md) | 404 | Outage postmortems, K8s, Postgres Don't-Do-This, FHE & concurrency |
| [Database Internals & Storage](domains/01-computing-and-math/databases-storage.md) | 321 | Write skew, RAID write hole, XID wraparound, fsync lies, Raft/Paxos & LSM |
| [Cloud Infrastructure & SRE Outages](domains/01-computing-and-math/cloud-sre.md) | 176 | CrowdStrike/Fastly/S3 outages, retry storms, blast radius & backpressure |
| [Compilers, UB & Formal Verification](domains/01-computing-and-math/compilers-ub.md) | 258 | Strict aliasing, Rustonomicon UB, memory ordering & SMT/spec loopholes |
| [GPU Kernels, HPC & ML Infra](domains/01-computing-and-math/gpu-hpc.md) | 125 | Warp divergence, bank conflicts, NUMA/false sharing & silent data corruption |
| [Cybersecurity, AppSec & OpSec](domains/01-computing-and-math/security-opsec.md) | 422 | OWASP hard walls, padding oracles, side-channels, auth/SQLi/SSRF & supply chain |
| [Cryptographic Protocols, ZK & MPC](domains/01-computing-and-math/crypto-protocols.md) | 148 | Bleichenbacher, CRIME/POODLE/ROBOT, Fiat-Shamir, invalid-curve & RNG bugs |
| [Social Engineering & Corporate Fraud](domains/01-computing-and-math/fraud-social-eng.md) | 151 | BEC/CEO fraud, Wirecard/Madoff, SIM swaps, homograph attacks & wash trading |
| [DeFi, Smart Contracts & MEV](domains/01-computing-and-math/defi-smart-contracts.md) | 336 | Reentrancy, oracle manipulation, flash-loan exploits, weird ERC-20s & bridges |
| [AI, Machine Learning & Data Science](domains/01-computing-and-math/ai-ml-data.md) | 318 | Data leakage, reward hacking, benchmark Goodharting, model collapse & drift |
| [Networking, BGP, DNS, TCP & RF](domains/01-computing-and-math/networking-bgp-rf.md) | 125 | BGP hijacks, route leaks, bufferbloat, congestion collapse & multipath fading |
| [Semiconductors, VLSI & ASIC Tape-Out](domains/01-computing-and-math/semiconductors-vlsi.md) | 133 | CDC metastability, hold-time violations, antenna effect, electromigration & yield |
| [Embedded Systems, RTOS & IoT](domains/01-computing-and-math/embedded-firmware.md) | 78 | Priority inversion, watchdog/brownout/DMA bugs, wear-leveling & OTA bricking |
| [Open Source & Platform Governance](domains/01-computing-and-math/open-source-governance.md) | 78 | Maintainer burnout, XZ-style social engineering, license wars & bus factor |

</details>

<details>
<summary><strong>Engineering, Hardware & Physical World</strong> — 23 domains · 3,540 constraints</summary>

| Domain | Constraints | Focus |
| --- | ---: | --- |
| [Physics & Hard Engineering](domains/02-engineering-and-physical/physics-engineering.md) | 75 | Aerospace, civil, structural, nuclear, thermal & control-system disasters |
| [Orbital Mechanics & Spacecraft](domains/02-engineering-and-physical/space-orbital.md) | 135 | Kessler syndrome, Apollo/Soyuz, pogo oscillation, inverted G-switches & optics |
| [Piloting, IFR/IMC & ATC](domains/02-engineering-and-physical/aviation-piloting.md) | 314 | Spatial disorientation, graveyard spiral, density altitude, icing & mode confusion |
| [Robotics, Control & Autonomous Vehicles](domains/02-engineering-and-physical/robotics-control.md) | 123 | Integral windup, gimbal lock, Nyquist instability, Kalman divergence & sim2real |
| [Optics, Lasers & Photonics](domains/02-engineering-and-physical/optics-lasers.md) | 134 | Invisible IR retinal burns, back-reflection diode kill, fiber fuse & thermal lensing |
| [Electrical Engineering & Thermal](domains/02-engineering-and-physical/electrical-hardware.md) | 141 | Thermal runaway, ESD, latch-up, electromigration, corrosion, fatigue & PCB layout |
| [Power Grids, Blackouts & Dams](domains/02-engineering-and-physical/power-grids-dams.md) | 143 | Duck curve, black-start, frequency collapse & Banqiao/Vajont/Oroville failures |
| [Oil & Gas, Offshore & Pipelines](domains/02-engineering-and-physical/oil-gas-pipelines.md) | 79 | Well blowouts, H2S olfactory fatigue, CUI corrosion, water hammer & hydrates |
| [Chemistry & Industrial Process Safety](domains/02-engineering-and-physical/chemistry-process-safety.md) | 136 | US CSB explosions, exothermic runaway, dust/BLEVE, pyrophorics & lab fatalities |
| [Metallurgy, Welding & CNC Machining](domains/02-engineering-and-physical/metallurgy-cnc.md) | 158 | Stainless galling, work hardening, sensitization, hydrogen cold cracking & chatter |
| [Mining, Tailings Dams & Geotech](domains/02-engineering-and-physical/mining-geotech.md) | 81 | Brumadinho/Aberfan, soil liquefaction, firedamp, Lake Peigneur & subsidence |
| [Manufacturing & Medical Devices](domains/02-engineering-and-physical/manufacturing-devices.md) | 274 | FDA device recalls, DFM/materials failures, tin whiskers, bullwhip & QA traps |
| [Automotive Mechanics & NHTSA Recalls](domains/02-engineering-and-physical/automotive-nhtsa.md) | 188 | Live NHTSA federal recalls, brake fade, hydrolock, lift-off oversteer & EVs |
| [Railways, Signaling & Freight](domains/02-engineering-and-physical/rail-transit.md) | 126 | Sun kink buckling, Lac-Mégantic runaway, hot-box derailments & SPAD |
| [Naval Architecture & Shipping](domains/02-engineering-and-physical/maritime-naval.md) | 137 | Free surface effect, parametric rolling, bow-door capsizing & Vasa stability |
| [Supply Chain & Logistics Operations](domains/02-engineering-and-physical/supply-chain-ops.md) | 149 | Cascading failures, JIT fragility, human factors, CRM & single points of failure |
| [Procurement & Vendor Management](domains/02-engineering-and-physical/procurement-vendors.md) | 99 | Boeing 787 outsourcing hollowing, vendor lock-in, lowballing & counterfeits |
| [Real Estate & Construction](domains/02-engineering-and-physical/real-estate-construction.md) | 364 | Structural collapses, defective materials, liens, zoning & leveraged busts |
| [Building Physics, Acoustics & HVAC](domains/02-engineering-and-physical/architecture-hvac.md) | 152 | Thermal bridging, dew-point condensation, Legionella, room modes & fire codes |
| [Urban Planning & Civic Transit](domains/02-engineering-and-physical/urban-planning.md) | 124 | Induced demand, Braess/Downs-Thomson paradoxes, bus bunching & megaprojects |
| [Wildfire, Forestry & Hydrology](domains/02-engineering-and-physical/wildfire-hydrology.md) | 114 | Fire-suppression fuel loads, levee effect, Flint lead chemistry & subsidence |
| [Emergency Response & Crowd Physics](domains/02-engineering-and-physical/crisis-emergency.md) | 156 | Crowd-crush shockwaves, normalcy bias, flashover/backdraft & grease fires |
| [Live Events, Festivals & Venues](domains/02-engineering-and-physical/live-events-venues.md) | 138 | Fyre/Woodstock '99, single-tunnel bottlenecks, stage wind collapses & liability |

</details>

<details>
<summary><strong>Business, Finance, Sales & Law</strong> — 16 domains · 2,455 constraints</summary>

| Domain | Constraints | Focus |
| --- | ---: | --- |
| [Business & Chapter 11 Bankruptcies](domains/03-business-and-markets/bankruptcy-unit-econ.md) | 182 | SEC Chapter 11 & Item 4.02 restatements, DIP cliffs & scaling deaths |
| [Corporate Accounting & Tax Audits](domains/03-business-and-markets/accounting-forensics.md) | 121 | WorldCom CapEx fraud, Repo 105, §6672 payroll liability, Wayfair & 1099s |
| [Venture Capital, Boards & M&A](domains/03-business-and-markets/vc-fundraising-ma.md) | 165 | SAFE dilution, liquidation preferences, bad megamergers, earnouts & deadlocks |
| [E-Commerce & Marketplaces](domains/03-business-and-markets/marketplaces-ecommerce.md) | 101 | Disintermediation, cold-start failure, chargeback/return fraud & commingling |
| [Sales, Pricing & Negotiations](domains/03-business-and-markets/sales-pricing.md) | 266 | Enterprise deal killers, incentive distortions, freemium traps & ZOPA/BATNA |
| [Marketing, Branding & Growth](domains/03-business-and-markets/marketing-growth.md) | 166 | Rebrand collapses, ad fraud, brand dilution, Osborne/Streisand & attribution |
| [Product Design, UX & Human Factors](domains/03-business-and-markets/product-ux.md) | 97 | Dark patterns, feature creep, mode errors, alarm fatigue & onboarding traps |
| [Restaurants, Retail & Franchising](domains/03-business-and-markets/retail-hospitality.md) | 154 | Franchise cannibalization, loss-leader spirals, LBO debt & bad expansion |
| [Apparel, Textiles & Consumer Goods](domains/03-business-and-markets/apparel-cpg.md) | 191 | Vanity-sizing returns, sole hydrolysis, MOQ cash traps, CPSIA & crocking |
| [Hiring, Management & Org Design](domains/03-business-and-markets/hiring-management.md) | 183 | Broken incentives, interview traps, retention killers & org pathologies |
| [Law, Contracts & Corporate Governance](domains/03-business-and-markets/law-contracts.md) | 137 | 83(b), IP assignment, Revlon duties, veil piercing, non-competes & clauses |
| [Antitrust, Patents & Trademarks](domains/03-business-and-markets/antitrust-ip-patents.md) | 137 | Pre-filing disclosure destroying patents, genericide, naked licensing & GPL |
| [Investing, Trading & Financial Risk](domains/03-business-and-markets/investing-trading.md) | 161 | Leverage blowups, liquidity cliffs, backtest overfitting, options & wash sales |
| [Insurance & Actuarial Risk](domains/03-business-and-markets/insurance-actuarial.md) | 142 | Death spirals, correlated catastrophes, LMX/CDS spirals & long-tail liability |
| [Personal Finance, Scams & Freelancing](domains/03-business-and-markets/personal-finance-freelance.md) | 152 | Predatory debt, scams, scope creep, non-payment & sequence-of-returns |
| [Immigration, Visas & Global Taxes](domains/03-business-and-markets/immigration-global-tax.md) | 100 | Substantial presence, PFIC/FATCA/exit-tax traps, Schengen 90/180 & PE |

</details>

<details>
<summary><strong>Strategy, Game Theory & Institutions</strong> — 8 domains · 1,018 constraints</summary>

| Domain | Constraints | Focus |
| --- | ---: | --- |
| [Macroeconomics & Public Policy](domains/04-strategy-and-institutions/macroeconomics-policy.md) | 119 | Price controls, hyperinflation, Dutch disease, Jevons/Peltzman & Lucas critique |
| [Governance, Diplomacy & Institutions](domains/04-strategy-and-institutions/diplomacy-governance.md) | 114 | Emergency-power capture, kleptocracy, sovereign defaults & voting traps |
| [Intelligence, OSINT & Counterintel](domains/04-strategy-and-institutions/intelligence-osint.md) | 122 | Mirror imaging, circular reporting (Curveball), stovepiping & OTP reuse |
| [Game Theory & Mechanism Design](domains/04-strategy-and-institutions/game-theory-strategy.md) | 171 | Dollar auction, hold-up, adverse selection, moral hazard & brinkmanship |
| [Poker, Betting & Tail Risk](domains/04-strategy-and-institutions/poker-decision-risk.md) | 129 | Tilt, Martingale ruin, reverse implied odds, non-ergodicity & resulting |
| [Chess, Esports & Competitive Play](domains/04-strategy-and-institutions/chess-esports.md) | 122 | Zugzwang, poisoned pawns, back-rank blunders, hope chess & power creep |
| [Military Strategy & History](domains/04-strategy-and-institutions/military-geopolitics.md) | 118 | Victory disease, mission creep, overextension & historical collapses |
| [Logic, Epistemology & Reasoning](domains/04-strategy-and-institutions/logic-epistemology.md) | 123 | Chesterton's fence, map-territory, motte-and-bailey & McNamara fallacy |

</details>

<details>
<summary><strong>Media, Communication & Craft</strong> — 10 domains · 1,381 constraints</summary>

| Domain | Constraints | Focus |
| --- | ---: | --- |
| [Public Speaking & Rhetoric](domains/05-media-and-craft/public-speaking-rhetoric.md) | 121 | Gish gallop, split-attention slides (Tufte), frame adoption & burying the lede |
| [PR Crises & Reputation Warfare](domains/05-media-and-craft/pr-crisis-reputation.md) | 135 | Streisand traps, non-apologies, SLAPP backfires & fabrication scandals |
| [Academic Research & Peer Review](domains/05-media-and-craft/academic-publishing.md) | 129 | HARKing, predatory journals, salami slicing, paper mills & replication crises |
| [Game Dev, Film & Virtual Economies](domains/05-media-and-craft/gamedev-film-media.md) | 134 | Netcode cheats, virtual hyperinflation, development hell & box-office flops |
| [Music Production & Audio Mastering](domains/05-media-and-craft/music-audio.md) | 143 | Phase cancellation, comb filtering, loudness war, tinnitus & 360 deals |
| [Film, Photography & Data Viz](domains/05-media-and-craft/film-photography-viz.md) | 244 | 180-degree rule, rolling shutter, moiré, metamerism & colorblind charts |
| [Writing, Storytelling & Craft](domains/05-media-and-craft/writing-storytelling.md) | 116 | Idiot plots, exposition dumps, flanderization, Chekhov's gun & committees |
| [Archival Decay & Conservation](domains/05-media-and-craft/archival-preservation.md) | 152 | Acidic paper, vinegar syndrome, nitrate fire, sticky-shed tape & bit rot |
| [Localization, Unicode & Culture](domains/05-media-and-craft/localization-culture.md) | 122 | Turkish İ/ı crash, mojibake, RTL/LTR bugs, MM/DD dates & face-loss norms |
| [Philanthropy, NGOs & Foreign Aid](domains/05-media-and-craft/philanthropy-aid.md) | 85 | PlayPump, Scared Straight backfire, free-goods market crush & overhead myths |

</details>

<details>
<summary><strong>Biology, Medicine & Human Dynamics</strong> — 13 domains · 2,309 constraints</summary>

| Domain | Constraints | Focus |
| --- | ---: | --- |
| [Clinical Trials & Medicine](domains/06-biology-and-human/clinical-trials-medicine.md) | 150 | Terminated Phase 3 trials, FDA drug recalls, surrogate endpoints & biases |
| [Surgery, Anesthesia & Diagnostics](domains/06-biology-and-human/surgery-diagnostics.md) | 255 | Wrong-site surgery, intrathecal vincristine, malignant hyperthermia & sepsis |
| [Dentistry, Ophthalmology & Derm](domains/06-biology-and-human/dental-ophth-derm.md) | 175 | Bisphosphonate jaw necrosis, tap-water lens keratitis & steroid withdrawal |
| [Pharma Manufacturing & Wet-Lab](domains/06-biology-and-human/pharma-wetlab.md) | 138 | Ritonavir polymorphism, HeLa/Mycoplasma contamination, GMP & cold chain |
| [Veterinary, Pets & Livestock](domains/06-biology-and-human/veterinary-livestock.md) | 207 | Xylitol dog lethality, lilies/permethrin in cats, bloat/GDV & biosecurity |
| [Nutrition & Drug Interactions](domains/06-biology-and-human/nutrition-metabolism.md) | 132 | Refeeding syndrome, grapefruit CYP3A4 toxicity & lethal withdrawals |
| [Food Safety, Agriculture & Ecology](domains/06-biology-and-human/food-agriculture-ecology.md) | 224 | Monoculture collapse, FDA food recalls, botulism & invasive species |
| [Survival & Extreme Environments](domains/06-biology-and-human/survival-expeditions.md) | 200 | Summit fever, HACE/HAPE, avalanche heuristics, hypothermia & rip currents |
| [Sports Science & Biomechanics](domains/06-biology-and-human/sports-biomechanics.md) | 137 | ACL/Achilles rupture mechanics, RED-S, second-impact concussion & cutting |
| [Burnout, Addiction & Habits](domains/06-biology-and-human/burnout-habits.md) | 217 | Allostatic load, variable-ratio loops, hyperbolic discounting & rumination |
| [Learning, Academia & Cognition](domains/06-biology-and-human/learning-cognition.md) | 118 | Munger misjudgment biases, sleep debt, Dunning-Kruger & planning fallacy |
| [Parenting & Child Development](domains/06-biology-and-human/parenting-pedagogy.md) | 156 | Whole-language failures, learned helplessness, fixed-mindset praise & SIDS |
| [Social Dynamics, Dating & Relations](domains/06-biology-and-human/dating-social.md) | 200 | Attraction/trust killers, Gottman/reactance/limerence/attachment & calibration |

</details>

## Repository Layout

```text
negative-space/
├── data/
│   ├── constraints.jsonl   # Canonical machine-readable dataset (13,995 records, 1 JSON/line)
│   └── manifest.json       # Lightweight index of pillars, domains, primary-blood share & counts
├── domains/                # 85 Markdown catalogs grouped cleanly into 6 top-level pillars
│   ├── 01-computing-and-math/
│   ├── 02-engineering-and-physical/
│   ├── 03-business-and-markets/
│   ├── 04-strategy-and-institutions/
│   ├── 05-media-and-craft/
│   └── 06-biology-and-human/
├── src/negspace/           # Zero-dependency CLI (`negspace search | cage | loop | add | export | stats | domains`)
├── scripts/
│   ├── build.py            # Regenerates domains/, manifest.json, README.md & llms.txt from JSONL
│   ├── harvest_yt.py       # Batch YouTube practitioner transcript harvester (`yt-dlp` + `--proxy-file` pool + dedup)
│   └── verify.py           # Strict CI integrity check (schema, IDs, URLs, link & count parity)
├── SOURCES.md              # Curated registry of 40+ open primary-blood failure archives & prior art
├── llms.txt                # Agent-ready index
└── pyproject.toml
```

## Primary Data Sources ([Full Verified Registry → `SOURCES.md`](SOURCES.md))

- **Formal Proofs & Security Registries:** Lean 4 `mathlib4/Counterexamples`, `pi-base/data` Topology Counterexamples, MITRE CWE XML (CVE-backed software, crypto, compiler & hardware weaknesses), `Cyfrin/audit-checklist` (Solodit), `DeFiHackLabs/DeFi-Hack-Chronicle`, `SmartContractSecurity/SWC-registry`, `d-xo/weird-erc20`, `crytic/not-so-smart-contracts`, OWASP Cheat Sheets, PostgreSQL *Don't Do This* & `sbdchd/squawk`, Rustonomicon UB, C++ FQA, `BashPitfalls`, `wtfpython`/`wtfjs`, `openbmc/docs`, `Quartz/bad-data-guide`, `equinor/ml-pitfalls`, AI Incident Library.
- **Government, Aviation, Rail, Construction & Medical Blood Archives:** Harvard COLD Cases (8M+ U.S. court opinions), CUAD (41 lawyer-annotated contract traps), SEC EDGAR (`8-K` 1.03 Chapter 11 & 4.02 Restatements), NASA ASRS (110k+ pilot confessions), FRA Form 54 Railroad Accidents, NHTSA Automotive Recalls, CPSC SaferProducts Recalls, OSHA Construction Causal Trees (`constructcie`), US CSB & NRC Human Factors Ontology, IBM FailureSensorIQ & FMEA tables, TRIZ 39×39 Contradiction Matrix, Retraction Watch (50k+ retracted papers), FDA MAUDE & FAERS death/interaction reports, ClinicalTrials.gov Terminated Phase 3 trials.
- **Practitioner Trenches:** 30+ StackExchange verticals (MathOverflow, Quant, Chess, Poker, Sound, Photo, Pets, Cooking, Law, Money, Workplace, Outdoors, Expatriates, DIY, Mechanics, Fitness, Psychology, History, Economics, Chemistry, MedicalSciences, Academia, Writing, DevOps, DBA, Space, Electronics), Hacker News war-story dissections, arXiv failure-mode literature, `semanser/awesome-startup-postmortems`, `codyogden/killedbygoogle`, `yamanalab/ec-darkpattern`, and 50+ long-form expert YouTube talks.

## Schema (`data/constraints.jsonl`)

```json
{
  "id": "DEFI-028",
  "pillar": "01-computing-and-math",
  "domain": "defi_web3_smart_contracts",
  "subdomain": "erc20_flash_mint",
  "signal_tier": "S",
  "source_kind": "primary_blood",
  "dont": "NEVER assume ERC20.totalSupply() has a realistic upper bound below type(uint256).max during a single transaction.",
  "when": "Reading totalSupply() or performing supply-dependent calculations inside a transaction that can interact with flash-mintable tokens like DAI.",
  "why_it_breaks": "A flash-mintable token allows anyone to mint up to type(uint256).max tokens for the duration of a single transaction as long as they are returned by transaction end.",
  "proof": "DAI supports MakerDAO's flash-mint module, allowing flash mints up to max uint256 within one transaction.",
  "source_url": "https://github.com/d-xo/weird-erc20"
}
```

## Verification & License

Run `python3 scripts/verify.py` to validate every record, unique ID, URL syntax, domain file, pillar README, `manifest.json`, `README.md`, and `llms.txt`. Released under **CC0 1.0 Universal** (public domain).
