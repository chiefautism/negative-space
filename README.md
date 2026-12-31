# negative-space

> **Experience is the entire space of what you could do, minus everything you have learned NOT to do.**  
> Inspired by [*The Constraints Are the Spec*](https://chiefofautism.com/blog/constraints-are-the-spec/) — a companion to [`chiefautism/agent-primitives`](https://github.com/chiefautism/agent-primitives).

A compressed, context-bound, source-verified dataset of **4,364** human failure modes, mathematical counterexamples, SEC Chapter 11 bankruptcies & accounting restatements, NHTSA/FDA recalls, smart-contract exploits, OWASP/UB/PostgreSQL hard walls, US CSB disasters, clinical trial terminations, YouTube investigation transcripts, and behavioral/social failure mechanics across **85 domains**.

**Corpus Stats:** `4,364` verified constraints | `85` domains | `2,383` unique verified source URLs | `Tier S: 2,593` · `Tier A: 1,205` · `Tier B: 566` | `1,194` vague/no-mechanism artifacts actively rejected during mining.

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

## All 85 Domain Catalogs

| # | Domain | Catalog | Constraints | Focus |
| ---: | --- | --- | ---: | --- |
| 1 | **Mathematics, Statistics & Optimization** | [`catalog/math.md`](catalog/math.md) | **82** | Counterexamples, paradoxes, false-proof obstructions, numerical & statistical traps |
| 2 | **Programming, Systems & Cryptography** | [`catalog/programming.md`](catalog/programming.md) | **149** | Outage postmortems, distributed systems, K8s, Postgres Don't-Do-This, FHE & concurrency |
| 3 | **Database Internals, WAL, Consensus & Storage** | [`catalog/databases_storage_internals.md`](catalog/databases_storage_internals.md) | **88** | Write skew, RAID write hole, XID wraparound, fsync lies, Raft/Paxos & LSM compaction |
| 4 | **Cloud Infrastructure, DevOps & SRE Outages** | [`catalog/cloud_devops_sre_incidents.md`](catalog/cloud_devops_sre_incidents.md) | **28** | CrowdStrike/Fastly/S3 outages, retry storms, blast radius, config drift & backpressure |
| 5 | **Compilers, Undefined Behavior & Formal Verification** | [`catalog/compilers_pl_formal_verification.md`](catalog/compilers_pl_formal_verification.md) | **72** | Strict aliasing, Rustonomicon UB, memory ordering, floating-point & spec loopholes |
| 6 | **GPU Kernels, CUDA, HPC & Distributed ML Infra** | [`catalog/gpu_hpc_distributed_ml_infra.md`](catalog/gpu_hpc_distributed_ml_infra.md) | **37** | Warp divergence, bank conflicts, NUMA/false sharing, silent data corruption & NCCL deadlocks |
| 7 | **Cybersecurity, Applied Crypto Breaks & OpSec** | [`catalog/security_opsec.md`](catalog/security_opsec.md) | **137** | OWASP hard walls, padding oracles, nonce reuse, side-channels, auth/SQLi/SSRF & supply-chain |
| 8 | **Cryptographic Protocols, ZK, MPC & Attacks** | [`catalog/cryptography_math_protocols.md`](catalog/cryptography_math_protocols.md) | **46** | Bleichenbacher, CRIME/POODLE/ROBOT, Fiat-Shamir Frozen Heart, invalid-curve & RNG bugs |
| 9 | **Social Engineering, BEC, SIM Swaps & Fraud** | [`catalog/cyber_social_engineering_fraud.md`](catalog/cyber_social_engineering_fraud.md) | **44** | BEC/CEO fraud, Wirecard/Madoff, SIM swaps, homograph attacks, wash trading & affinity scams |
| 10 | **DeFi, Smart Contracts, Bridges & MEV** | [`catalog/defi_web3_smart_contracts.md`](catalog/defi_web3_smart_contracts.md) | **104** | Reentrancy, oracle manipulation, flash-loan exploits, weird ERC-20s & bridge hacks |
| 11 | **AI, Machine Learning & Data Science** | [`catalog/ai_ml_data.md`](catalog/ai_ml_data.md) | **146** | Data leakage, reward hacking, benchmark Goodharting, model collapse, covariate shift & eval traps |
| 12 | **Telecommunications, BGP, DNS, TCP & RF** | [`catalog/telecommunications_networking_rf.md`](catalog/telecommunications_networking_rf.md) | **47** | BGP hijacks, route leaks, bufferbloat, congestion collapse, multipath fading & MTU traps |
| 13 | **Semiconductors, VLSI, ASIC Tape-Out & Yield** | [`catalog/semiconductors_vlsi_asic.md`](catalog/semiconductors_vlsi_asic.md) | **44** | CDC metastability, hold-time violations, antenna effect, electromigration & mask respins |
| 14 | **Embedded Systems, Firmware, RTOS & IoT** | [`catalog/hardware_embedded_firmware.md`](catalog/hardware_embedded_firmware.md) | **25** | Priority inversion, watchdog/brownout/DMA bugs, wear-leveling & OTA bricking |
| 15 | **Open Source, Communities & Platform Governance** | [`catalog/open_source_communities_governance.md`](catalog/open_source_communities_governance.md) | **46** | Maintainer burnout, XZ-style social engineering, license wars, bus factor & platform decay |
| 16 | **Physics & Hard Engineering** | [`catalog/physics_engineering.md`](catalog/physics_engineering.md) | **25** | Aerospace, civil, structural, nuclear, thermal & control-system disasters |
| 17 | **Orbital Mechanics, Spacecraft & Launch Systems** | [`catalog/space_aerospace_orbital.md`](catalog/space_aerospace_orbital.md) | **50** | Kessler syndrome, Apollo/Soyuz, pogo oscillation, upside-down G-switches & mirror flaws |
| 18 | **Piloting, IFR/IMC, Aerodynamics & ATC** | [`catalog/aviation_piloting_atc.md`](catalog/aviation_piloting_atc.md) | **49** | Spatial disorientation, graveyard spiral, density altitude, coffin corner, icing & mode confusion |
| 19 | **Robotics, Control Theory & Autonomous Vehicles** | [`catalog/robotics_control_drones.md`](catalog/robotics_control_drones.md) | **57** | Integral windup, gimbal lock, Nyquist instability, Kalman divergence & sim-to-real traps |
| 20 | **Optics, Lasers, Photonics & Fiber** | [`catalog/optics_lasers_photonics.md`](catalog/optics_lasers_photonics.md) | **46** | Invisible IR retinal burns, back-reflection diode kill, fiber fuse, thermal lensing & aberrations |
| 21 | **Electrical Engineering, Power, Materials & Thermal** | [`catalog/energy_hardware_ee.md`](catalog/energy_hardware_ee.md) | **60** | Thermal runaway, ESD, latch-up, electromigration, corrosion, fatigue & PCB layout |
| 22 | **Power Grids, Blackouts, Dams & Energy Infra** | [`catalog/energy_grid_oil_renewables.md`](catalog/energy_grid_oil_renewables.md) | **55** | Duck curve, black-start, frequency collapse, Banqiao/Vajont/Oroville dams & pipeline corrosion |
| 23 | **Oil & Gas Drilling, Offshore & Pipelines** | [`catalog/oil_gas_offshore_pipelines.md`](catalog/oil_gas_offshore_pipelines.md) | **30** | Well blowouts, H2S olfactory fatigue, corrosion under insulation, water hammer & hydrate plugs |
| 24 | **Chemistry, Lab & Industrial Process Safety** | [`catalog/chemistry_lab_industrial_safety.md`](catalog/chemistry_lab_industrial_safety.md) | **70** | US CSB explosions, exothermic runaway, dust/BLEVE, pyrophorics, HF/peroxides & lab fatalities |
| 25 | **Metallurgy, Welding, CNC Machining & Casting** | [`catalog/metallurgy_welding_machining_cnc.md`](catalog/metallurgy_welding_machining_cnc.md) | **43** | Stainless galling, work hardening, sensitization, hydrogen cold cracking & chatter |
| 26 | **Mining, Tailings Dams, Tunneling & Geotech** | [`catalog/mining_geology_tunneling.md`](catalog/mining_geology_tunneling.md) | **40** | Brumadinho/Aberfan, soil liquefaction, firedamp, Lake Peigneur puncture & subsidence |
| 27 | **Manufacturing, Hardware & Medical Devices** | [`catalog/manufacturing.md`](catalog/manufacturing.md) | **40** | FDA device recalls, DFM/materials failures, tin whiskers, bullwhip & QA traps |
| 28 | **Automotive Mechanics, EVs & NHTSA Recalls** | [`catalog/automotive_mechanics_transport.md`](catalog/automotive_mechanics_transport.md) | **68** | Live NHTSA federal recalls, brake fade, hydrolock, lift-off oversteer, ignition & tire defects |
| 29 | **Railways, Signaling, Freight & High-Speed Transit** | [`catalog/rail_transit_high_speed.md`](catalog/rail_transit_high_speed.md) | **36** | Sun kink buckling, Lac-Mégantic runaway, hot-box derailments, SPAD & rolling contact fatigue |
| 30 | **Naval Architecture, Submarines & Shipping** | [`catalog/maritime_naval_shipping.md`](catalog/maritime_naval_shipping.md) | **40** | Free surface effect, parametric rolling, bow-door capsizing (Estonia/Herald), Vasa & squat |
| 31 | **Supply Chain, Aviation, Maritime & Logistics** | [`catalog/supply_chain_logistics.md`](catalog/supply_chain_logistics.md) | **47** | Cascading failures, JIT fragility, human factors, CRM & single points of failure |
| 32 | **Procurement, Outsourcing & Vendor Management** | [`catalog/supply_procurement_vendor_mgmt.md`](catalog/supply_procurement_vendor_mgmt.md) | **27** | Boeing 787 outsourcing hollowing, vendor lock-in, change-order lowballing & counterfeit parts |
| 33 | **Real Estate, Architecture & Construction** | [`catalog/real_estate_construction.md`](catalog/real_estate_construction.md) | **45** | Structural collapses, defective materials, liens, zoning/HOA & leveraged development busts |
| 34 | **Building Physics, Acoustics & HVAC** | [`catalog/architecture_acoustics_hvac.md`](catalog/architecture_acoustics_hvac.md) | **37** | Thermal bridging, dew-point condensation, Legionella, room modes, glare & fire-code traps |
| 35 | **Urban Planning, Transit & Civic Infrastructure** | [`catalog/urban_planning_transport.md`](catalog/urban_planning_transport.md) | **32** | Induced demand, Braess/Downs-Thomson paradoxes, bus bunching & megaproject traps |
| 36 | **Wildfire, Forestry, Hydrology & Water Systems** | [`catalog/forestry_wildfire_water_resources.md`](catalog/forestry_wildfire_water_resources.md) | **45** | Fire-suppression fuel loads, levee effect, Flint lead chemistry, subsidence & crown fires |
| 37 | **Emergency Response, Crowd Crushes & Fire Physics** | [`catalog/crisis_emergency_disaster_response.md`](catalog/crisis_emergency_disaster_response.md) | **44** | Crowd-crush fluid shockwaves, normalcy bias, flashover/backdraft, grease fires & triage |
| 38 | **Live Events, Festivals, Venues & Crowd Ops** | [`catalog/real_world_ops_events_venues.md`](catalog/real_world_ops_events_venues.md) | **36** | Fyre/Woodstock '99 failures, single-tunnel bottlenecks, stage wind collapses & liquor liability |
| 39 | **Business, Corporate Bankruptcies & Unit Economics** | [`catalog/business_bankruptcy.md`](catalog/business_bankruptcy.md) | **81** | SEC Chapter 11 & Item 4.02 restatements, DIP covenant traps, famous collapses & scaling deaths |
| 40 | **Corporate Accounting, Forensics & Tax Audits** | [`catalog/accounting_audit_forensics_tax.md`](catalog/accounting_audit_forensics_tax.md) | **39** | WorldCom CapEx fraud, Repo 105, payroll trust-fund §6672 personal liability, Wayfair nexus & 1099s |
| 41 | **Venture Capital, Fundraising, Boards & M&A** | [`catalog/fundraising_vc_ma.md`](catalog/fundraising_vc_ma.md) | **56** | SAFE dilution traps, liquidation preferences, bad mergers, earnouts & board deadlocks |
| 42 | **E-Commerce, Marketplaces & Platform Liquidity** | [`catalog/ecommerce_marketplaces_networks.md`](catalog/ecommerce_marketplaces_networks.md) | **45** | Disintermediation, cold-start failure, chargeback/return fraud, FBA commingling & review bombs |
| 43 | **Sales, Pricing & Negotiations** | [`catalog/sales.md`](catalog/sales.md) | **93** | Enterprise deal killers, incentive distortions, freemium traps, ZOPA/BATNA & price wars |
| 44 | **Marketing, Branding & Growth** | [`catalog/marketing.md`](catalog/marketing.md) | **49** | Rebrand collapses, ad fraud, brand dilution, Osborne/Streisand effects & attribution traps |
| 45 | **Product Design, UX & Human Factors** | [`catalog/product_ux_design.md`](catalog/product_ux_design.md) | **54** | Dark patterns, feature creep, mode errors, alarm fatigue, onboarding & usability traps |
| 46 | **Restaurants, Hospitality, Retail & Franchising** | [`catalog/hospitality_retail_restaurants.md`](catalog/hospitality_retail_restaurants.md) | **22** | Franchise cannibalization, loss-leader spirals, LBO debt traps & bad geo-expansion |
| 47 | **Apparel, Textiles, Sizing & Consumer Goods** | [`catalog/fashion_textiles_apparel_consumer.md`](catalog/fashion_textiles_apparel_consumer.md) | **30** | Vanity-sizing return spirals, sole hydrolysis, MOQ cash traps, CPSIA recalls & crocking |
| 48 | **Hiring, Management & Org Design** | [`catalog/hiring_management.md`](catalog/hiring_management.md) | **55** | Broken incentives, interview/hiring traps, retention killers & organizational pathologies |
| 49 | **Law, Contracts, Cap Tables & IP** | [`catalog/law_contracts.md`](catalog/law_contracts.md) | **63** | 83(b), IP assignment, Revlon/fiduciary duties, veil piercing, non-competes & contract traps |
| 50 | **Antitrust, Patents, Trademarks & Licensing** | [`catalog/antitrust_ip_patents_licensing.md`](catalog/antitrust_ip_patents_licensing.md) | **45** | Pre-filing public disclosure destroying patents, genericide, naked licensing, GPL & gun-jumping |
| 51 | **Investing, Trading & Financial Risk** | [`catalog/investing_trading.md`](catalog/investing_trading.md) | **73** | Leverage blowups, liquidity cliffs, backtest overfitting, options/margin/wash-sale traps |
| 52 | **Insurance, Underwriting & Actuarial Risk** | [`catalog/insurance_actuarial_underwriting.md`](catalog/insurance_actuarial_underwriting.md) | **35** | Death spirals, correlated catastrophes, LMX/CDS spirals, exclusions & long-tail liability |
| 53 | **Personal Finance, Debt, Scams & Freelancing** | [`catalog/personal_finance_career.md`](catalog/personal_finance_career.md) | **54** | Predatory debt, scams, scope creep, non-payment, sequence-of-returns & career traps |
| 54 | **Immigration, Visas & Cross-Border Taxes** | [`catalog/immigration_global_tax_mobility.md`](catalog/immigration_global_tax_mobility.md) | **71** | Substantial presence, PFIC/FATCA/exit-tax traps, Schengen 90/180 & permanent establishment |
| 55 | **Macroeconomics, Policy & Incentives** | [`catalog/economics_macro_policy.md`](catalog/economics_macro_policy.md) | **55** | Price controls, hyperinflation, Dutch disease, Jevons/Peltzman/Lucas traps & regulatory capture |
| 56 | **Constitutional Governance, Diplomacy & Institutions** | [`catalog/diplomacy_governance_institutions.md`](catalog/diplomacy_governance_institutions.md) | **36** | Emergency-power capture, kleptocracy, sovereign defaults, voting traps & appeasement |
| 57 | **Intelligence Analysis, OSINT & Counterintel** | [`catalog/intelligence_osint_counterintel.md`](catalog/intelligence_osint_counterintel.md) | **43** | Mirror imaging, circular reporting (Curveball), stovepiping, OTP reuse (Venona) & metadata leaks |
| 58 | **Game Theory, Mechanism Design & Strategy** | [`catalog/negotiation_game_theory.md`](catalog/negotiation_game_theory.md) | **60** | Dollar auction, hold-up, adverse selection, moral hazard, brinkmanship & coordination failures |
| 59 | **Poker, Betting, Auctions & Decision Under Risk** | [`catalog/poker_betting_decision_under_risk.md`](catalog/poker_betting_decision_under_risk.md) | **42** | Tilt, Martingale ruin, reverse implied odds, non-ergodicity, resulting & Dutch books |
| 60 | **Chess, Esports & Competitive Strategy** | [`catalog/chess_esports_competitive_strategy.md`](catalog/chess_esports_competitive_strategy.md) | **31** | Zugzwang, poisoned pawns, back-rank/overloading blunders, hope chess, power creep & time trouble |
| 61 | **Military Strategy, Intelligence & History** | [`catalog/military_geopolitics.md`](catalog/military_geopolitics.md) | **32** | Victory disease, mission creep, overextension, intel failures & historical collapses |
| 62 | **Logic, Epistemology & Reasoning Fallacies** | [`catalog/philosophy_epistemology_reasoning.md`](catalog/philosophy_epistemology_reasoning.md) | **46** | Chesterton's fence, map-territory, motte-and-bailey, McNamara fallacy & formal logic traps |
| 63 | **Public Speaking, Rhetoric & Executive Comms** | [`catalog/public_speaking_persuasion_debate.md`](catalog/public_speaking_persuasion_debate.md) | **35** | Gish gallop, split-attention slides (Tufte), adopting opponent's frame & burying the lede |
| 64 | **PR Crises, Journalism & Reputation Warfare** | [`catalog/pr_crisis_journalism_reputation.md`](catalog/pr_crisis_journalism_reputation.md) | **38** | Streisand traps, non-apologies, SLAPP backfires, fabrication scandals & crisis mismanagement |
| 65 | **Academic Research, Peer Review & Publishing** | [`catalog/publishing_journalism_academic_research.md`](catalog/publishing_journalism_academic_research.md) | **41** | HARKing, predatory journals, salami slicing, file-drawer bias, paper mills & replication failures |
| 66 | **Game Dev, Film Production & Virtual Economies** | [`catalog/gamedev_media_creator.md`](catalog/gamedev_media_creator.md) | **55** | Netcode cheats, virtual hyperinflation, development hell, crunch & box-office flops |
| 67 | **Music Production, Audio Mastering & Industry Deals** | [`catalog/music_audio_production.md`](catalog/music_audio_production.md) | **34** | Phase cancellation, comb filtering, loudness war, tinnitus, 360 deals & sample-clearance traps |
| 68 | **Cinematography, Photography, Color & Data Viz** | [`catalog/photography_film_visual_design.md`](catalog/photography_film_visual_design.md) | **40** | 180-degree rule, rolling shutter, moiré, metamerism, colorblind UI & misleading axes |
| 69 | **Writing, Storytelling & Creative Craft** | [`catalog/art_writing_craft_creativity.md`](catalog/art_writing_craft_creativity.md) | **43** | Idiot plots, exposition dumps, flanderization, Chekhov's gun & design-by-committee |
| 70 | **Archival Preservation, Museums & Digital Decay** | [`catalog/archaeology_museums_archival_preservation.md`](catalog/archaeology_museums_archival_preservation.md) | **41** | Acidic paper, vinegar syndrome, nitrate fire, sticky-shed tape, single-site fires & format rot |
| 71 | **Localization, Unicode & Cross-Cultural Comm** | [`catalog/linguistics_translation_cross_culture.md`](catalog/linguistics_translation_cross_culture.md) | **48** | Turkish İ/ı crash, mojibake, RTL/LTR bugs, MM/DD dates, false friends & face-loss norms |
| 72 | **Philanthropy, Foreign Aid & Social Interventions** | [`catalog/philanthropy_nonprofits_effective_aid.md`](catalog/philanthropy_nonprofits_effective_aid.md) | **28** | PlayPump failure, Scared Straight backfire, free-goods local market crush & overhead myths |
| 73 | **Medicine, Biotech & Clinical Trials** | [`catalog/bio_medicine.md`](catalog/bio_medicine.md) | **46** | Terminated Phase 3 trials, FDA drug recalls, surrogate-endpoint traps & safety disasters |
| 74 | **Surgery, Anesthesia & Clinical Diagnostics** | [`catalog/surgery_clinical_diagnostics.md`](catalog/surgery_clinical_diagnostics.md) | **39** | Wrong-site surgery, intrathecal vincristine fatality, malignant hyperthermia, sepsis & ABO mismatch |
| 75 | **Dentistry, Ophthalmology & Dermatology** | [`catalog/dentistry_ophthalmology_derm.md`](catalog/dentistry_ophthalmology_derm.md) | **43** | Bisphosphonate jaw osteonecrosis, Acanthamoeba tap-water lens keratitis, steroid withdrawal & peels |
| 76 | **Pharma Manufacturing, Wet-Lab & Bioprocessing** | [`catalog/pharma_wetlab_bioprocessing.md`](catalog/pharma_wetlab_bioprocessing.md) | **34** | Ritonavir polymorphism, HeLa/Mycoplasma contamination, GMP/483, cold chain & chirality |
| 77 | **Veterinary Medicine, Pets & Livestock** | [`catalog/veterinary_animal_husbandry.md`](catalog/veterinary_animal_husbandry.md) | **42** | Xylitol dog lethality, lilies/permethrin cat fatality, bloat/GDV, equine laminitis & biosecurity |
| 78 | **Nutrition, Metabolism & Drug Interactions** | [`catalog/nutrition_metabolism_longevity.md`](catalog/nutrition_metabolism_longevity.md) | **46** | Refeeding syndrome, grapefruit CYP3A4 toxicity, fat-soluble overdoses & lethal withdrawals |
| 79 | **Food Safety, Agriculture & Ecology** | [`catalog/agriculture_food_ecology.md`](catalog/agriculture_food_ecology.md) | **53** | Monoculture collapse, FDA food recalls, botulism, invasive species & eutrophication |
| 80 | **Extreme Environments, Survival & Expeditions** | [`catalog/travel_survival_expeditions.md`](catalog/travel_survival_expeditions.md) | **56** | Summit fever, HACE/HAPE, avalanche heuristic traps, hypothermia, rip currents & decompression |
| 81 | **Sports Science, Athletics & Biomechanics** | [`catalog/sports_athletics_biomechanics.md`](catalog/sports_athletics_biomechanics.md) | **24** | ACL/Achilles rupture mechanics, RED-S, second-impact concussion, weight cutting & overtraining |
| 82 | **Burnout, Addiction Loops, Sleep & Habits** | [`catalog/mental_health_burnout_habits.md`](catalog/mental_health_burnout_habits.md) | **42** | Allostatic load, variable-ratio traps, hyperbolic discounting, rumination & decision fatigue |
| 83 | **Learning, Academia & Cognitive Performance** | [`catalog/education_performance.md`](catalog/education_performance.md) | **49** | Munger misjudgment biases, sleep debt, Dunning-Kruger, planning fallacy & advisor traps |
| 84 | **Parenting, Child Development & Pedagogy** | [`catalog/parenting_pedagogy_child_dev.md`](catalog/parenting_pedagogy_child_dev.md) | **51** | Whole-language failures, learned helplessness, fixed-mindset praise, SIDS & parentification |
| 85 | **Social Dynamics, Dating & Communication** | [`catalog/dating_social.md`](catalog/dating_social.md) | **109** | Attraction/trust killers, Gottman/reactance/limerence/attachment traps & social calibration |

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
