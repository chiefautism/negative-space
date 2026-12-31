# negative-space

> **Experience is the entire space of what you could do, minus everything you have learned NOT to do.**  
> Inspired by [*The Constraints Are the Spec*](https://chiefofautism.com/blog/constraints-are-the-spec/) — a companion to [`chiefautism/agent-primitives`](https://github.com/chiefautism/agent-primitives).

A compressed, context-bound, source-verified dataset of **2,522** human failure modes, mathematical counterexamples, SEC Chapter 11 bankruptcies & accounting restatements, NHTSA/FDA recalls, smart-contract exploits, OWASP/UB/PostgreSQL hard walls, US CSB disasters, clinical trial terminations, YouTube investigation transcripts, and behavioral/social failure mechanics across **50 domains**.

**Corpus Stats:** `2,522` verified constraints | `50` domains | `1,568` unique verified source URLs | `Tier S: 1,450` · `Tier A: 729` · `Tier B: 343` | `743` vague/no-mechanism artifacts actively rejected during mining.

---

## First-Principles Thesis: Why Negative Space Forces Breakthroughs

1. **Cutting planes beat positive advice:** Positive advice is drowned in survivorship bias. A verified failure wall `(DON'T, WHEN, WHY_IT_BREAKS, PROOF)` is a **cutting plane** that slices off an entire half-space of doomed solutions at once.
2. **Constraints create generative pressure:** Unconstrained optimization — whether by humans or coding agents — flows downhill into local clichés and Goodharting. Locking a solver inside real domain walls eliminates every cheap shortcut and forces genuinely structural discoveries.
3. **Context is non-negotiable:** A bare rule (`"never do X"`) is cargo-cult dogma. Every single record here binds the ban to its exact **regime (`when`)**, **causal mechanism (`why_it_breaks`)**, and **grounded proof (`proof` + live `source_url`)**.
4. **One pass is never enough:** Models try to handwave around constraints when prompted once. Use [`cage_loop.py`](cage_loop.py) to run an iterative **Synthesizer ↔ Adversarial Prosecutor** loop until `violations == []`.

## Quickstart: Query, Compile a Cage, or Run the Prosecutor Loop

```bash
# Browse any of the 50 domains or filter by hardness tier (S = math/physics/law/SEC/FDA/exploit)
python3 query.py --domain defi_web3_smart_contracts --tier S --limit 15
python3 query.py --domain math --tier S --limit 15
python3 query.py --domain dating_social --limit 20
python3 query.py --domain sales --limit 20

# Auto-compile a BM25-ranked Constraint Cage for ANY goal (code, math, business, hardware, life)
python3 query.py --cage "optimize B2B enterprise SaaS pricing and VC SAFE dilution" --top 15
python3 query.py --cage "robotics PID integral windup Kalman filter firmware OTA" --top 15
python3 query.py --cage "first date texting attraction boundaries rejection" --top 15

# Generate a full Synthesizer + Adversarial Prosecutor prompt pack (or run live via headless claude CLI)
python3 cage_loop.py --goal "Design a cloud FHE inference engine" --top 15 --mode prompt
python3 cage_loop.py --goal "Design a B2B hardware HaaS capital structure" --top 15 --mode claude --max-rounds 4

# Instant SQL analytics with DuckDB
duckdb -c "SELECT domain, count(*) AS walls FROM read_json_auto('data/constraints.jsonl') GROUP BY 1 ORDER BY 2 DESC;"
```

## All 50 Domain Catalogs

| # | Domain | Catalog | Constraints | Focus |
| ---: | --- | --- | ---: | --- |
| 1 | **Mathematics, Statistics & Optimization** | [`catalog/math.md`](catalog/math.md) | **79** | Counterexamples, paradoxes, false-proof obstructions, numerical & statistical traps |
| 2 | **Programming, Systems & Cryptography** | [`catalog/programming.md`](catalog/programming.md) | **137** | Outage postmortems, distributed systems, K8s, Postgres Don't-Do-This, FHE & concurrency |
| 3 | **Compilers, Undefined Behavior & Formal Verification** | [`catalog/compilers_pl_formal_verification.md`](catalog/compilers_pl_formal_verification.md) | **58** | Strict aliasing, Rustonomicon UB, memory ordering, floating-point & spec loopholes |
| 4 | **Cybersecurity, Applied Crypto Breaks & OpSec** | [`catalog/security_opsec.md`](catalog/security_opsec.md) | **114** | OWASP hard walls, padding oracles, nonce reuse, side-channels, auth/SQLi/SSRF & supply-chain |
| 5 | **DeFi, Smart Contracts, Bridges & MEV** | [`catalog/defi_web3_smart_contracts.md`](catalog/defi_web3_smart_contracts.md) | **94** | Reentrancy, oracle manipulation, flash-loan exploits, weird ERC-20s & bridge hacks |
| 6 | **AI, Machine Learning & Data Science** | [`catalog/ai_ml_data.md`](catalog/ai_ml_data.md) | **85** | Data leakage, reward hacking, benchmark Goodharting, model collapse, covariate shift & eval traps |
| 7 | **Telecommunications, BGP, DNS, TCP & RF** | [`catalog/telecommunications_networking_rf.md`](catalog/telecommunications_networking_rf.md) | **42** | BGP hijacks, route leaks, bufferbloat, congestion collapse, multipath fading & MTU traps |
| 8 | **Embedded Systems, Firmware, RTOS & IoT** | [`catalog/hardware_embedded_firmware.md`](catalog/hardware_embedded_firmware.md) | **17** | Priority inversion, watchdog/brownout/DMA bugs, wear-leveling & OTA bricking |
| 9 | **Open Source, Communities & Platform Governance** | [`catalog/open_source_communities_governance.md`](catalog/open_source_communities_governance.md) | **40** | Maintainer burnout, XZ-style social engineering, license wars, bus factor & platform decay |
| 10 | **Physics & Hard Engineering** | [`catalog/physics_engineering.md`](catalog/physics_engineering.md) | **20** | Aerospace, civil, structural, nuclear, thermal & control-system disasters |
| 11 | **Robotics, Control Theory & Autonomous Vehicles** | [`catalog/robotics_control_drones.md`](catalog/robotics_control_drones.md) | **56** | Integral windup, gimbal lock, Nyquist instability, Kalman divergence & sim-to-real traps |
| 12 | **Electrical Engineering, Power, Materials & Thermal** | [`catalog/energy_hardware_ee.md`](catalog/energy_hardware_ee.md) | **53** | Thermal runaway, ESD, latch-up, electromigration, corrosion, fatigue & PCB layout |
| 13 | **Power Grids, Blackouts, Dams & Energy Infra** | [`catalog/energy_grid_oil_renewables.md`](catalog/energy_grid_oil_renewables.md) | **40** | Duck curve, black-start, frequency collapse, Banqiao/Vajont/Oroville dams & pipeline corrosion |
| 14 | **Chemistry, Lab & Industrial Process Safety** | [`catalog/chemistry_lab_industrial_safety.md`](catalog/chemistry_lab_industrial_safety.md) | **43** | US CSB explosions, exothermic runaway, dust/BLEVE, pyrophorics, HF/peroxides & lab fatalities |
| 15 | **Manufacturing, Hardware & Medical Devices** | [`catalog/manufacturing.md`](catalog/manufacturing.md) | **27** | FDA device recalls, DFM/materials failures, tin whiskers, bullwhip & QA traps |
| 16 | **Automotive Mechanics, EVs & NHTSA Recalls** | [`catalog/automotive_mechanics_transport.md`](catalog/automotive_mechanics_transport.md) | **50** | Live NHTSA federal recalls, brake fade, hydrolock, lift-off oversteer, ignition & tire defects |
| 17 | **Supply Chain, Aviation, Maritime & Logistics** | [`catalog/supply_chain_logistics.md`](catalog/supply_chain_logistics.md) | **45** | Cascading failures, JIT fragility, human factors, CRM & single points of failure |
| 18 | **Real Estate, Architecture & Construction** | [`catalog/real_estate_construction.md`](catalog/real_estate_construction.md) | **41** | Structural collapses, defective materials, liens, zoning/HOA & leveraged development busts |
| 19 | **Building Physics, Acoustics & HVAC** | [`catalog/architecture_acoustics_hvac.md`](catalog/architecture_acoustics_hvac.md) | **37** | Thermal bridging, dew-point condensation, Legionella, room modes, glare & fire-code traps |
| 20 | **Urban Planning, Transit & Civic Infrastructure** | [`catalog/urban_planning_transport.md`](catalog/urban_planning_transport.md) | **32** | Induced demand, Braess/Downs-Thomson paradoxes, bus bunching & megaproject traps |
| 21 | **Business, Corporate Bankruptcies & Unit Economics** | [`catalog/business_bankruptcy.md`](catalog/business_bankruptcy.md) | **81** | SEC Chapter 11 & Item 4.02 restatements, DIP covenant traps, famous collapses & scaling deaths |
| 22 | **Venture Capital, Fundraising, Boards & M&A** | [`catalog/fundraising_vc_ma.md`](catalog/fundraising_vc_ma.md) | **46** | SAFE dilution traps, liquidation preferences, bad mergers, earnouts & board deadlocks |
| 23 | **Sales, Pricing & Negotiations** | [`catalog/sales.md`](catalog/sales.md) | **73** | Enterprise deal killers, incentive distortions, freemium traps, ZOPA/BATNA & price wars |
| 24 | **Marketing, Branding & Growth** | [`catalog/marketing.md`](catalog/marketing.md) | **36** | Rebrand collapses, ad fraud, brand dilution, Osborne/Streisand effects & attribution traps |
| 25 | **Product Design, UX & Human Factors** | [`catalog/product_ux_design.md`](catalog/product_ux_design.md) | **52** | Dark patterns, feature creep, mode errors, alarm fatigue, onboarding & usability traps |
| 26 | **Restaurants, Hospitality, Retail & Franchising** | [`catalog/hospitality_retail_restaurants.md`](catalog/hospitality_retail_restaurants.md) | **21** | Franchise cannibalization, loss-leader spirals, LBO debt traps & bad geo-expansion |
| 27 | **Hiring, Management & Org Design** | [`catalog/hiring_management.md`](catalog/hiring_management.md) | **50** | Broken incentives, interview/hiring traps, retention killers & organizational pathologies |
| 28 | **Law, Contracts, Cap Tables & IP** | [`catalog/law_contracts.md`](catalog/law_contracts.md) | **58** | 83(b), IP assignment, Revlon/fiduciary duties, veil piercing, non-competes & contract traps |
| 29 | **Investing, Trading & Financial Risk** | [`catalog/investing_trading.md`](catalog/investing_trading.md) | **62** | Leverage blowups, liquidity cliffs, backtest overfitting, options/margin/wash-sale traps |
| 30 | **Insurance, Underwriting & Actuarial Risk** | [`catalog/insurance_actuarial_underwriting.md`](catalog/insurance_actuarial_underwriting.md) | **35** | Death spirals, correlated catastrophes, LMX/CDS spirals, exclusions & long-tail liability |
| 31 | **Personal Finance, Debt, Scams & Freelancing** | [`catalog/personal_finance_career.md`](catalog/personal_finance_career.md) | **53** | Predatory debt, scams, scope creep, non-payment, sequence-of-returns & career traps |
| 32 | **Immigration, Visas & Cross-Border Taxes** | [`catalog/immigration_global_tax_mobility.md`](catalog/immigration_global_tax_mobility.md) | **62** | Substantial presence, PFIC/FATCA/exit-tax traps, Schengen 90/180 & permanent establishment |
| 33 | **Macroeconomics, Policy & Incentives** | [`catalog/economics_macro_policy.md`](catalog/economics_macro_policy.md) | **43** | Price controls, hyperinflation, Dutch disease, Jevons/Peltzman/Lucas traps & regulatory capture |
| 34 | **Constitutional Governance, Diplomacy & Institutions** | [`catalog/diplomacy_governance_institutions.md`](catalog/diplomacy_governance_institutions.md) | **36** | Emergency-power capture, kleptocracy, sovereign defaults, voting traps & appeasement |
| 35 | **Game Theory, Mechanism Design & Strategy** | [`catalog/negotiation_game_theory.md`](catalog/negotiation_game_theory.md) | **42** | Dollar auction, hold-up, adverse selection, moral hazard, brinkmanship & coordination failures |
| 36 | **Poker, Betting, Auctions & Decision Under Risk** | [`catalog/poker_betting_decision_under_risk.md`](catalog/poker_betting_decision_under_risk.md) | **39** | Tilt, Martingale ruin, reverse implied odds, non-ergodicity, resulting & Dutch books |
| 37 | **Chess, Esports & Competitive Strategy** | [`catalog/chess_esports_competitive_strategy.md`](catalog/chess_esports_competitive_strategy.md) | **31** | Zugzwang, poisoned pawns, back-rank/overloading blunders, hope chess, power creep & time trouble |
| 38 | **Military Strategy, Intelligence & History** | [`catalog/military_geopolitics.md`](catalog/military_geopolitics.md) | **32** | Victory disease, mission creep, overextension, intel failures & historical collapses |
| 39 | **PR Crises, Journalism & Reputation Warfare** | [`catalog/pr_crisis_journalism_reputation.md`](catalog/pr_crisis_journalism_reputation.md) | **38** | Streisand traps, non-apologies, SLAPP backfires, fabrication scandals & crisis mismanagement |
| 40 | **Game Dev, Film Production & Virtual Economies** | [`catalog/gamedev_media_creator.md`](catalog/gamedev_media_creator.md) | **55** | Netcode cheats, virtual hyperinflation, development hell, crunch & box-office flops |
| 41 | **Music Production, Audio Mastering & Industry Deals** | [`catalog/music_audio_production.md`](catalog/music_audio_production.md) | **31** | Phase cancellation, comb filtering, loudness war, tinnitus, 360 deals & sample-clearance traps |
| 42 | **Writing, Storytelling & Creative Craft** | [`catalog/art_writing_craft_creativity.md`](catalog/art_writing_craft_creativity.md) | **43** | Idiot plots, exposition dumps, flanderization, Chekhov's gun & design-by-committee |
| 43 | **Medicine, Biotech & Clinical Trials** | [`catalog/bio_medicine.md`](catalog/bio_medicine.md) | **35** | Terminated Phase 3 trials, FDA drug recalls, surrogate-endpoint traps & safety disasters |
| 44 | **Pharma Manufacturing, Wet-Lab & Bioprocessing** | [`catalog/pharma_wetlab_bioprocessing.md`](catalog/pharma_wetlab_bioprocessing.md) | **32** | Ritonavir polymorphism, HeLa/Mycoplasma contamination, GMP/483, cold chain & chirality |
| 45 | **Food Safety, Agriculture & Ecology** | [`catalog/agriculture_food_ecology.md`](catalog/agriculture_food_ecology.md) | **49** | Monoculture collapse, botulism, invasive species, eutrophication & food-system disasters |
| 46 | **Extreme Environments, Survival & Expeditions** | [`catalog/travel_survival_expeditions.md`](catalog/travel_survival_expeditions.md) | **56** | Summit fever, HACE/HAPE, avalanche heuristic traps, hypothermia, rip currents & decompression |
| 47 | **Sports Science, Athletics & Biomechanics** | [`catalog/sports_athletics_biomechanics.md`](catalog/sports_athletics_biomechanics.md) | **24** | ACL/Achilles rupture mechanics, RED-S, second-impact concussion, weight cutting & overtraining |
| 48 | **Learning, Athletics, Academia & Cognition** | [`catalog/education_performance.md`](catalog/education_performance.md) | **49** | Munger misjudgment biases, sleep debt, Dunning-Kruger, planning fallacy & advisor traps |
| 49 | **Parenting, Child Development & Pedagogy** | [`catalog/parenting_pedagogy_child_dev.md`](catalog/parenting_pedagogy_child_dev.md) | **51** | Whole-language failures, learned helplessness, fixed-mindset praise, SIDS & parentification |
| 50 | **Social Dynamics, Dating & Communication** | [`catalog/dating_social.md`](catalog/dating_social.md) | **97** | Attraction/trust killers, Gottman/reactance/limerence/attachment traps & social calibration |

## Primary Data Sources Mined

- **Government & Regulatory Blood Archives:** SEC EDGAR (`8-K` Item 1.03 Chapter 11 Bankruptcies & Item 4.02 Accounting Restatements), NHTSA Federal Automotive Recalls API, openFDA Device & Drug Recalls, ClinicalTrials.gov Phase 3 & Safety Terminations, US CSB Chemical Safety Investigation Videos.
- **Hard Engineering, Crypto & Math Archives:** MathOverflow, Math/CrossValidated/Robotics/Electronics/Security/Crypto/DBA/SoftwareEngineering/Aviation/UX/GameDev StackExchange, arXiv (ZK/FHE/MPC/Distributed Systems/ML/Quant/Compilers/BGP), PostgreSQL Official *Don't Do This* Wiki, OWASP Cheat Sheet Series, Rustonomicon UB chapters, `d-xo/weird-erc20`, `SunWeb3Sec/DeFiHackLabs`, `crytic/not-so-smart-contracts`, `danluu/post-mortems`, `danluu/debugging-stories`, `kdeldycke/awesome-falsehood`, `hjacobs/kubernetes-failure-stories`.
- **Human, Business, Law & Behavioral Archives:** Law/Workplace/Money/Freelancing/Interpersonal/Parenting/Outdoors/Expatriates/Travel/Fitness/Academia/Writing StackExchange, Hacker News postmortem & war-story dissections, long-form YouTube talk transcripts (US CSB, Charlie Munger, YC, Chris Voss, Gottman), and curated Wikipedia disaster/paradox/precedent corpora.

## Schema (`data/constraints.jsonl`)

```json
{
  "id": "DEFI-025",
  "domain": "defi_web3_smart_contracts",
  "subdomain": "erc20_flash_mint",
  "signal_tier": "S",
  "dont": "NEVER assume ERC20.totalSupply() has a realistic upper bound below type(uint256).max during a single transaction.",
  "when": "Reading totalSupply() or performing supply-dependent calculations inside a transaction that can interact with flash-mintable tokens like DAI.",
  "why_it_breaks": "A flash-mintable token allows anyone to mint up to type(uint256).max tokens for the duration of a single transaction as long as they are returned by transaction end.",
  "proof": "DAI supports MakerDAO's flash-mint module, allowing flash mints up to max uint256 within one transaction.",
  "source_url": "https://github.com/d-xo/weird-erc20"
}
```

## Verification & License

Run `python3 scripts/check_corpus.py` to verify schema integrity, unique IDs, zero broken catalog links, and count parity across `README.md`, `llms.txt`, `catalog/*.md`, `data/constraints.jsonl`, and `data/constraints.json`. Released under **CC0 1.0 Universal** (public domain).
