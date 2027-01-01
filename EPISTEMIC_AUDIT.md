# Epistemic Audit: What Code Can Prove vs. What Must Be Mined From Reality

> Every single wall in `negative-space` is tagged across **3 strict epistemic layers** inside [`data/domains/*.yaml`](data/index.yaml) and [`data/oracles.yaml`](data/oracles.yaml) so neither humans nor agents waste tokens debating linter rules in prose — or fool themselves into thinking a simulator replaces real-world legal, financial, clinical, and organizational postmortems.

## 1. Three-Layer Epistemic Partition

| Layer | Where It Lives | Count | Share | What Lives Here | Right Action |
| :--- | :--- | ---: | ---: | :--- | :--- |
| **Layer 0 — Static Tool Oracles** | [`data/oracles.yaml`](data/oracles.yaml) | **509** | — (offloaded) | Off-the-shelf static-analyzer, linter, sanitizer, and proof-checker rules across `36` tools (`slither`, `semgrep`, `squawk`, `shellcheck`, `ubsan`, `tsan`, `miri`, `bandit`, `stockfish`) | **STOP mining these.** Run the free deterministic CLI tool directly. |
| **Layer 1A — Code-Provable Negative Space** | `proof_mode: code_provable` across [`data/domains/*.yaml`](data/index.yaml) | **3,820** | **23.8%** | Deep protocol, math, ZK, crypto, physics, VLSI, DB concurrency, distributed consensus, ML eval, and quant-ruin walls missed by linters — **but** provable via a targeted PoC, formal proof, or physics/Monte-Carlo sim | **Prove / reproduce in code.** Tagged `proof_mode: code_provable` + exact `harness`. |
| **Layer 1B — Irreducible Informal-Only** | `proof_mode: informal_only` across [`data/domains/*.yaml`](data/index.yaml) | **12,228** | **76.2%** | Open-world reality: court rulings & contract clauses, SEC Chapter 11 / LBO dockets, M&A collapses, FDA 483 / clinical / surgical sentinel events, NTSB / NASA / CSB org drift, sales/pricing/board breakups & human dynamics | **Must be mined from primary texts & postmortems.** No closed-form compiler exists. |

## 2. All 13 Executable Proof / Simulation Harnesses (`proof_mode: code_provable`)

| `harness` | Label | Walls | Diamond S3 | What You Prove / Falsify | Suggested CLI / Sim Stack (`agent-primitives`) |
| :--- | :--- | ---: | ---: | :--- | :--- |
| `exploit_poc_repro` | **Exploit / Security / Fuzz PoC** | **734** | 230 | Executable smart-contract fork exploit, auth/web/memory reproducer, or differential fuzz harness | `foundry`, `pwntools`, `cargo-fuzz`, `atheris`, `pytest` |
| `python_math_sim` | **Numerical / Algorithmic Sim** | **671** | 285 | Executable counterexample for IEEE-754 precision, optimization, ODEs, graphs, or DSP | `numpy`, `scipy`, `mpmath`, `sympy` |
| `ml_eval_repro` | **ML / Statistical Eval Repro** | **385** | 53 | Synthetic data-leakage, reward-hacking, covariate-shift, or calibration stress harness | `pytorch`, `scikit-learn`, `numpy`, `scipy` |
| `physics_fea_sim` | **Physics / FEA / CFD / Robotics Sim** | **343** | 113 | Continuum mechanics, structural/thermal FEA, orbital mechanics, optics, or MuJoCo/control sim | `alloy`, `mujoco`, `openfoam`, `calculix`, `fenics`, `poliastro` |
| `lean4_math` | **Formal Theorem / Proof Kernel** | **322** | 129 | Machine-checked theorem, counterexample, or proof-obstruction verification | `lean4`, `lake`, `rocq` |
| `tla_dst_chaos` | **TLA+ / DST / Chaos Simulation** | **268** | 90 | Distributed consensus, split-brain, crash-recovery, or deterministic fault-injection sim | `tla+`, `apalache`, `jepsen`, `antithesis`, `madsim`, `turmoil` |
| `crypto_poc_script` | **Cryptographic Attack Script** | **266** | 91 | Executable lattice/LLL, padding/CPAD oracle, invalid-curve, or nonce/timing break | `sagemath`, `fpylll`, `wycheproof`, `python-cryptography` |
| `sql_db_repro` | **Concurrent SQL / Storage Repro** | **215** | 66 | Multi-session MVCC write-skew, WAL/fsync durability, or query-planner reproducer | `postgres`, `sqlite`, `sqlancer`, `jepsen` |
| `monte_carlo_quant` | **Monte Carlo / Quant / Game Theory** | **194** | 74 | Stochastic ruin, non-ergodicity, options tail-risk, actuarial, or equilibrium solver | `numpy`, `scipy`, `quantlib`, `gambit` |
| `spice_ee_sim` | **SPICE / VLSI / RF Circuit Sim** | **191** | 54 | Analog/power electronics, thermal-runaway, CDC metastability, or static timing simulation | `ngspice`, `xyce`, `verilator`, `opensta` |
| `zk_circuit_poc` | **ZK Circuit / Witness Forgery PoC** | **109** | 28 | Under-constrained circuit witness forgery, Fiat-Shamir transcript, or soundness break | `circom`, `halo2`, `picus`, `zkfuzz`, `foundry` |
| `z3_smt` | **SMT / SAT / Model Checking** | **72** | 21 | Automated counterexample synthesis for logic, bitvectors, protocols, or compiler passes | `z3`, `cvc5`, `cbmc`, `kani` |
| `proverif_tamarin` | **Symbolic Protocol Verification** | **50** | 19 | Dolev-Yao symbolic verification of key-exchange, authentication, and secrecy protocols | `proverif`, `tamarin-prover`, `verifpal` |

## 3. Domain-by-Domain Epistemic Map (All 85 Domains)

### A. Code-Provable Dominant Domains (`>= 60% code_provable` — 7 domains)
In these domains, build formal models, exploit PoCs, fuzzers, SMT checks, or physics/circuit simulators first; prose scars tell you *which subtle invariants to test*.

| Domain | YAML File | Total | Code-Provable | Informal-Only | Diamond S3 | Dominant Harnesses |
| :--- | :--- | ---: | ---: | ---: | ---: | :--- |
| **Cryptographic Protocols, ZK & MPC** | [`cryptography_math_protocols.yaml`](data/domains/cryptography_math_protocols.yaml) | 444 | **424 (95.5%)** | 20 | 127 | `crypto_poc_script` (219), `zk_circuit_poc` (91) |
| **Mathematics, Statistics & Optimization** | [`math.yaml`](data/domains/math.yaml) | 317 | **302 (95.3%)** | 15 | 122 | `lean4_math` (219), `python_math_sim` (68) |
| **DeFi, Smart Contracts & MEV** | [`defi_web3_smart_contracts.yaml`](data/domains/defi_web3_smart_contracts.yaml) | 230 | **194 (84.3%)** | 36 | 72 | `exploit_poc_repro` (168), `zk_circuit_poc` (10) |
| **Database Internals & Storage** | [`databases_storage_internals.yaml`](data/domains/databases_storage_internals.yaml) | 338 | **282 (83.4%)** | 56 | 109 | `sql_db_repro` (167), `tla_dst_chaos` (106) |
| **Compilers, UB & Formal Verification** | [`compilers_pl_formal_verification.yaml`](data/domains/compilers_pl_formal_verification.yaml) | 301 | **212 (70.4%)** | 89 | 88 | `exploit_poc_repro` (107), `lean4_math` (61) |
| **GPU Kernels, HPC & ML Infra** | [`gpu_hpc_distributed_ml_infra.yaml`](data/domains/gpu_hpc_distributed_ml_infra.yaml) | 119 | **80 (67.2%)** | 39 | 23 | `ml_eval_repro` (56), `exploit_poc_repro` (12) |
| **AI, Machine Learning & Data Science** | [`ai_ml_data.yaml`](data/domains/ai_ml_data.yaml) | 306 | **184 (60.1%)** | 122 | 51 | `ml_eval_repro` (148), `python_math_sim` (24) |

### B. Hybrid Domains (`15%–59% code_provable` — 30 domains)
Physical/mathematical/protocol mechanisms are code-provable (`code_provable`), while regulatory, maintenance, human-factors, and operational drift live in `informal_only`.

| Domain | YAML File | Total | Code-Provable | Informal-Only | Diamond S3 | Dominant Harnesses |
| :--- | :--- | ---: | ---: | ---: | ---: | :--- |
| **Cybersecurity, AppSec & OpSec** | [`security_opsec.yaml`](data/domains/security_opsec.yaml) | 438 | **241 (55.0%)** | 197 | 104 | `exploit_poc_repro` (199), `crypto_poc_script` (23) |
| **Semiconductors, VLSI & ASIC Tape-Out** | [`semiconductors_vlsi_asic.yaml`](data/domains/semiconductors_vlsi_asic.yaml) | 142 | **78 (54.9%)** | 64 | 35 | `spice_ee_sim` (36), `exploit_poc_repro` (35) |
| **Physics & Hard Engineering** | [`physics_engineering.yaml`](data/domains/physics_engineering.yaml) | 121 | **66 (54.5%)** | 55 | 48 | `physics_fea_sim` (48), `python_math_sim` (13) |
| **Networking, BGP, DNS, TCP & RF** | [`telecommunications_networking_rf.yaml`](data/domains/telecommunications_networking_rf.yaml) | 123 | **63 (51.2%)** | 60 | 37 | `exploit_poc_repro` (19), `tla_dst_chaos` (15) |
| **Electrical Engineering & Thermal** | [`energy_hardware_ee.yaml`](data/domains/energy_hardware_ee.yaml) | 138 | **70 (50.7%)** | 68 | 35 | `spice_ee_sim` (68), `physics_fea_sim` (1) |
| **Logic, Epistemology & Reasoning** | [`philosophy_epistemology_reasoning.yaml`](data/domains/philosophy_epistemology_reasoning.yaml) | 65 | **32 (49.2%)** | 33 | 22 | `python_math_sim` (23), `lean4_math` (6) |
| **Poker, Betting & Tail Risk** | [`poker_betting_decision_under_risk.yaml`](data/domains/poker_betting_decision_under_risk.yaml) | 83 | **39 (47.0%)** | 44 | 18 | `monte_carlo_quant` (22), `python_math_sim` (16) |
| **Programming & Distributed Systems** | [`programming.yaml`](data/domains/programming.yaml) | 262 | **122 (46.6%)** | 140 | 51 | `exploit_poc_repro` (48), `sql_db_repro` (31) |
| **Robotics, Control & Autonomous Vehicles** | [`robotics_control_drones.yaml`](data/domains/robotics_control_drones.yaml) | 102 | **47 (46.1%)** | 55 | 20 | `physics_fea_sim` (29), `ml_eval_repro` (8) |
| **Optics, Lasers & Photonics** | [`optics_lasers_photonics.yaml`](data/domains/optics_lasers_photonics.yaml) | 89 | **40 (44.9%)** | 49 | 24 | `physics_fea_sim` (26), `python_math_sim` (13) |
| **Cloud Infrastructure & SRE Outages** | [`cloud_devops_sre_incidents.yaml`](data/domains/cloud_devops_sre_incidents.yaml) | 247 | **110 (44.5%)** | 137 | 66 | `tla_dst_chaos` (85), `exploit_poc_repro` (16) |
| **Power Grids, Blackouts & Dams** | [`energy_grid_oil_renewables.yaml`](data/domains/energy_grid_oil_renewables.yaml) | 161 | **71 (44.1%)** | 90 | 44 | `spice_ee_sim` (58), `python_math_sim` (5) |
| **Localization, Unicode & Culture** | [`linguistics_translation_cross_culture.yaml`](data/domains/linguistics_translation_cross_culture.yaml) | 100 | **43 (43.0%)** | 57 | 16 | `ml_eval_repro` (25), `exploit_poc_repro` (10) |
| **Embedded Systems, RTOS & IoT** | [`hardware_embedded_firmware.yaml`](data/domains/hardware_embedded_firmware.yaml) | 136 | **57 (41.9%)** | 79 | 27 | `exploit_poc_repro` (43), `z3_smt` (5) |
| **Orbital Mechanics & Spacecraft** | [`space_aerospace_orbital.yaml`](data/domains/space_aerospace_orbital.yaml) | 152 | **55 (36.2%)** | 97 | 45 | `physics_fea_sim` (40), `python_math_sim` (7) |
| **Investing, Trading & Financial Risk** | [`investing_trading.yaml`](data/domains/investing_trading.yaml) | 246 | **88 (35.8%)** | 158 | 72 | `monte_carlo_quant` (69), `python_math_sim` (16) |
| **Railways, Signaling & Freight** | [`rail_transit_high_speed.yaml`](data/domains/rail_transit_high_speed.yaml) | 86 | **28 (32.6%)** | 58 | 21 | `physics_fea_sim` (24), `spice_ee_sim` (1) |
| **Game Theory & Mechanism Design** | [`negotiation_game_theory.yaml`](data/domains/negotiation_game_theory.yaml) | 154 | **48 (31.2%)** | 106 | 50 | `python_math_sim` (26), `lean4_math` (13) |
| **Intelligence, OSINT & Counterintel** | [`intelligence_osint_counterintel.yaml`](data/domains/intelligence_osint_counterintel.yaml) | 101 | **29 (28.7%)** | 72 | 27 | `crypto_poc_script` (11), `exploit_poc_repro` (7) |
| **Chess, Esports & Competitive Play** | [`chess_esports_competitive_strategy.yaml`](data/domains/chess_esports_competitive_strategy.yaml) | 54 | **14 (25.9%)** | 40 | 18 | `ml_eval_repro` (6), `python_math_sim` (5) |
| **Macroeconomics & Public Policy** | [`economics_macro_policy.yaml`](data/domains/economics_macro_policy.yaml) | 127 | **32 (25.2%)** | 95 | 33 | `python_math_sim` (23), `lean4_math` (7) |
| **Governance, Diplomacy & Institutions** | [`diplomacy_governance_institutions.yaml`](data/domains/diplomacy_governance_institutions.yaml) | 80 | **20 (25.0%)** | 60 | 22 | `lean4_math` (10), `python_math_sim` (6) |
| **Mining, Tailings Dams & Geotech** | [`mining_geology_tunneling.yaml`](data/domains/mining_geology_tunneling.yaml) | 88 | **21 (23.9%)** | 67 | 23 | `physics_fea_sim` (20), `python_math_sim` (1) |
| **Music Production & Audio Mastering** | [`music_audio_production.yaml`](data/domains/music_audio_production.yaml) | 110 | **25 (22.7%)** | 85 | 26 | `python_math_sim` (14), `ml_eval_repro` (8) |
| **Wildfire, Forestry & Hydrology** | [`forestry_wildfire_water_resources.yaml`](data/domains/forestry_wildfire_water_resources.yaml) | 106 | **22 (20.8%)** | 84 | 27 | `physics_fea_sim` (10), `ml_eval_repro` (9) |
| **Academic Research & Peer Review** | [`publishing_journalism_academic_research.yaml`](data/domains/publishing_journalism_academic_research.yaml) | 109 | **22 (20.2%)** | 87 | 25 | `python_math_sim` (21), `ml_eval_repro` (1) |
| **Naval Architecture & Shipping** | [`maritime_naval_shipping.yaml`](data/domains/maritime_naval_shipping.yaml) | 180 | **36 (20.0%)** | 144 | 53 | `python_math_sim` (19), `physics_fea_sim` (17) |
| **Insurance & Actuarial Risk** | [`insurance_actuarial_underwriting.yaml`](data/domains/insurance_actuarial_underwriting.yaml) | 166 | **32 (19.3%)** | 134 | 49 | `monte_carlo_quant` (24), `python_math_sim` (6) |
| **Game Dev, Film & Virtual Economies** | [`gamedev_media_creator.yaml`](data/domains/gamedev_media_creator.yaml) | 164 | **31 (18.9%)** | 133 | 37 | `python_math_sim` (16), `tla_dst_chaos` (5) |
| **Venture Capital, Boards & M&A** | [`fundraising_vc_ma.yaml`](data/domains/fundraising_vc_ma.yaml) | 514 | **93 (18.1%)** | 421 | 170 | `python_math_sim` (83), `monte_carlo_quant` (10) |

### C. Irreducible Informal-Only Domains (`< 15% code_provable` — 48 domains)
No compiler, theorem prover, or closed-form simulator captures these failure modes. Mining primary-blood postmortems, court dockets, filings, and practitioner autopsies is the **only** way to map this negative space.

| Domain | YAML File | Total | Code-Provable | Informal-Only | Diamond S3 | Dominant Harnesses |
| :--- | :--- | ---: | ---: | ---: | ---: | :--- |
| **Sales, Pricing & Negotiations** | [`sales.yaml`](data/domains/sales.yaml) | 525 | 20 (3.8%) | **505** | 120 | `python_math_sim` (16), `ml_eval_repro` (4) |
| **Business & Chapter 11 Bankruptcies** | [`business_bankruptcy.yaml`](data/domains/business_bankruptcy.yaml) | 509 | 38 (7.5%) | **471** | 152 | `python_math_sim` (22), `monte_carlo_quant` (16) |
| **Law, Contracts & Corporate Governance** | [`law_contracts.yaml`](data/domains/law_contracts.yaml) | 470 | 5 (1.1%) | **465** | 161 | `python_math_sim` (5) |
| **Real Estate & Construction** | [`real_estate_construction.yaml`](data/domains/real_estate_construction.yaml) | 446 | 46 (10.3%) | **400** | 94 | `physics_fea_sim` (28), `monte_carlo_quant` (10) |
| **Marketing, Branding & Growth** | [`marketing.yaml`](data/domains/marketing.yaml) | 318 | 6 (1.9%) | **312** | 73 | `python_math_sim` (5), `monte_carlo_quant` (1) |
| **Surgery, Anesthesia & Diagnostics** | [`surgery_clinical_diagnostics.yaml`](data/domains/surgery_clinical_diagnostics.yaml) | 295 | 2 (0.7%) | **293** | 58 | `python_math_sim` (1), `tla_dst_chaos` (1) |
| **Hiring, Management & Org Design** | [`hiring_management.yaml`](data/domains/hiring_management.yaml) | 291 | 6 (2.1%) | **285** | 65 | `ml_eval_repro` (4), `python_math_sim` (2) |
| **Piloting, IFR/IMC & ATC** | [`aviation_piloting_atc.yaml`](data/domains/aviation_piloting_atc.yaml) | 317 | 41 (12.9%) | **276** | 65 | `physics_fea_sim` (27), `python_math_sim` (8) |
| **Manufacturing & Medical Devices** | [`manufacturing.yaml`](data/domains/manufacturing.yaml) | 277 | 10 (3.6%) | **267** | 49 | `python_math_sim` (5), `physics_fea_sim` (3) |
| **Corporate Accounting & Tax Audits** | [`accounting_audit_forensics_tax.yaml`](data/domains/accounting_audit_forensics_tax.yaml) | 277 | 15 (5.4%) | **262** | 95 | `python_math_sim` (10), `monte_carlo_quant` (4) |
| **Restaurants, Retail & Franchising** | [`hospitality_retail_restaurants.yaml`](data/domains/hospitality_retail_restaurants.yaml) | 248 | 3 (1.2%) | **245** | 50 | `python_math_sim` (2), `monte_carlo_quant` (1) |
| **Supply Chain & Logistics Operations** | [`supply_chain_logistics.yaml`](data/domains/supply_chain_logistics.yaml) | 256 | 21 (8.2%) | **235** | 73 | `python_math_sim` (11), `physics_fea_sim` (4) |
| **Personal Finance, Scams & Freelancing** | [`personal_finance_career.yaml`](data/domains/personal_finance_career.yaml) | 225 | 9 (4.0%) | **216** | 50 | `monte_carlo_quant` (6), `python_math_sim` (3) |
| **Film, Photography & Data Viz** | [`photography_film_visual_design.yaml`](data/domains/photography_film_visual_design.yaml) | 227 | 12 (5.3%) | **215** | 37 | `python_math_sim` (8), `ml_eval_repro` (3) |
| **Food Safety, Agriculture & Ecology** | [`agriculture_food_ecology.yaml`](data/domains/agriculture_food_ecology.yaml) | 212 | 1 (0.5%) | **211** | 33 | `python_math_sim` (1) |
| **E-Commerce & Marketplaces** | [`ecommerce_marketplaces_networks.yaml`](data/domains/ecommerce_marketplaces_networks.yaml) | 236 | 29 (12.3%) | **207** | 59 | `ml_eval_repro` (13), `python_math_sim` (12) |
| **Product Design, UX & Human Factors** | [`product_ux_design.yaml`](data/domains/product_ux_design.yaml) | 212 | 7 (3.3%) | **205** | 64 | `tla_dst_chaos` (3), `python_math_sim` (2) |
| **Automotive Mechanics & NHTSA Recalls** | [`automotive_mechanics_transport.yaml`](data/domains/automotive_mechanics_transport.yaml) | 213 | 19 (8.9%) | **194** | 38 | `physics_fea_sim` (8), `spice_ee_sim` (6) |
| **Clinical Trials & Medicine** | [`bio_medicine.yaml`](data/domains/bio_medicine.yaml) | 195 | 16 (8.2%) | **179** | 51 | `python_math_sim` (14), `ml_eval_repro` (2) |
| **Survival & Extreme Environments** | [`travel_survival_expeditions.yaml`](data/domains/travel_survival_expeditions.yaml) | 176 | 3 (1.7%) | **173** | 30 | `physics_fea_sim` (2), `python_math_sim` (1) |
| **Veterinary, Pets & Livestock** | [`veterinary_animal_husbandry.yaml`](data/domains/veterinary_animal_husbandry.yaml) | 170 | 0 (0.0%) | **170** | 30 | — |
| **Chemistry & Industrial Process Safety** | [`chemistry_lab_industrial_safety.yaml`](data/domains/chemistry_lab_industrial_safety.yaml) | 176 | 8 (4.5%) | **168** | 48 | `physics_fea_sim` (6), `python_math_sim` (2) |
| **Building Physics, Acoustics & HVAC** | [`architecture_acoustics_hvac.yaml`](data/domains/architecture_acoustics_hvac.yaml) | 166 | 17 (10.2%) | **149** | 32 | `physics_fea_sim` (9), `ml_eval_repro` (6) |
| **Apparel, Textiles & Consumer Goods** | [`fashion_textiles_apparel_consumer.yaml`](data/domains/fashion_textiles_apparel_consumer.yaml) | 165 | 16 (9.7%) | **149** | 31 | `ml_eval_repro` (8), `python_math_sim` (6) |
| **Metallurgy, Welding & CNC Machining** | [`metallurgy_welding_machining_cnc.yaml`](data/domains/metallurgy_welding_machining_cnc.yaml) | 165 | 16 (9.7%) | **149** | 40 | `physics_fea_sim` (14), `ml_eval_repro` (2) |
| **Antitrust, Patents & Trademarks** | [`antitrust_ip_patents_licensing.yaml`](data/domains/antitrust_ip_patents_licensing.yaml) | 144 | 0 (0.0%) | **144** | 54 | — |
| **Burnout, Addiction & Habits** | [`mental_health_burnout_habits.yaml`](data/domains/mental_health_burnout_habits.yaml) | 144 | 0 (0.0%) | **144** | 24 | — |
| **Live Events, Festivals & Venues** | [`real_world_ops_events_venues.yaml`](data/domains/real_world_ops_events_venues.yaml) | 148 | 7 (4.7%) | **141** | 23 | `python_math_sim` (4), `physics_fea_sim` (3) |
| **Sports Science & Biomechanics** | [`sports_athletics_biomechanics.yaml`](data/domains/sports_athletics_biomechanics.yaml) | 142 | 2 (1.4%) | **140** | 27 | `physics_fea_sim` (2) |
| **Dentistry, Ophthalmology & Derm** | [`dentistry_ophthalmology_derm.yaml`](data/domains/dentistry_ophthalmology_derm.yaml) | 137 | 0 (0.0%) | **137** | 26 | — |
| **Pharma Manufacturing & Wet-Lab** | [`pharma_wetlab_bioprocessing.yaml`](data/domains/pharma_wetlab_bioprocessing.yaml) | 123 | 1 (0.8%) | **122** | 28 | `python_math_sim` (1) |
| **Social Dynamics, Dating & Relations** | [`dating_social.yaml`](data/domains/dating_social.yaml) | 121 | 0 (0.0%) | **121** | 15 | — |
| **Emergency Response & Crowd Physics** | [`crisis_emergency_disaster_response.yaml`](data/domains/crisis_emergency_disaster_response.yaml) | 130 | 13 (10.0%) | **117** | 35 | `physics_fea_sim` (6), `python_math_sim` (5) |
| **Social Engineering & Corporate Fraud** | [`cyber_social_engineering_fraud.yaml`](data/domains/cyber_social_engineering_fraud.yaml) | 121 | 12 (9.9%) | **109** | 33 | `ml_eval_repro` (5), `python_math_sim` (3) |
| **Immigration, Visas & Global Taxes** | [`immigration_global_tax_mobility.yaml`](data/domains/immigration_global_tax_mobility.yaml) | 106 | 0 (0.0%) | **106** | 44 | — |
| **Parenting & Child Development** | [`parenting_pedagogy_child_dev.yaml`](data/domains/parenting_pedagogy_child_dev.yaml) | 109 | 3 (2.8%) | **106** | 15 | `monte_carlo_quant` (1), `python_math_sim` (1) |
| **Procurement & Vendor Management** | [`supply_procurement_vendor_mgmt.yaml`](data/domains/supply_procurement_vendor_mgmt.yaml) | 109 | 4 (3.7%) | **105** | 29 | `python_math_sim` (4) |
| **Archival Decay & Conservation** | [`archaeology_museums_archival_preservation.yaml`](data/domains/archaeology_museums_archival_preservation.yaml) | 115 | 12 (10.4%) | **103** | 21 | `ml_eval_repro` (11), `tla_dst_chaos` (1) |
| **PR Crises & Reputation Warfare** | [`pr_crisis_journalism_reputation.yaml`](data/domains/pr_crisis_journalism_reputation.yaml) | 105 | 2 (1.9%) | **103** | 21 | `python_math_sim` (2) |
| **Learning, Academia & Cognition** | [`education_performance.yaml`](data/domains/education_performance.yaml) | 102 | 0 (0.0%) | **102** | 26 | — |
| **Nutrition & Drug Interactions** | [`nutrition_metabolism_longevity.yaml`](data/domains/nutrition_metabolism_longevity.yaml) | 96 | 0 (0.0%) | **96** | 23 | — |
| **Writing, Storytelling & Craft** | [`art_writing_craft_creativity.yaml`](data/domains/art_writing_craft_creativity.yaml) | 99 | 6 (6.1%) | **93** | 18 | `ml_eval_repro` (6) |
| **Oil & Gas, Offshore & Pipelines** | [`oil_gas_offshore_pipelines.yaml`](data/domains/oil_gas_offshore_pipelines.yaml) | 101 | 9 (8.9%) | **92** | 31 | `physics_fea_sim` (6), `spice_ee_sim` (2) |
| **Urban Planning & Civic Transit** | [`urban_planning_transport.yaml`](data/domains/urban_planning_transport.yaml) | 105 | 13 (12.4%) | **92** | 23 | `python_math_sim` (13) |
| **Philanthropy, NGOs & Foreign Aid** | [`philanthropy_nonprofits_effective_aid.yaml`](data/domains/philanthropy_nonprofits_effective_aid.yaml) | 88 | 1 (1.1%) | **87** | 23 | `python_math_sim` (1) |
| **Military Strategy & History** | [`military_geopolitics.yaml`](data/domains/military_geopolitics.yaml) | 89 | 5 (5.6%) | **84** | 17 | `python_math_sim` (2), `ml_eval_repro` (2) |
| **Open Source & Platform Governance** | [`open_source_communities_governance.yaml`](data/domains/open_source_communities_governance.yaml) | 79 | 4 (5.1%) | **75** | 12 | `exploit_poc_repro` (4) |
| **Public Speaking & Rhetoric** | [`public_speaking_persuasion_debate.yaml`](data/domains/public_speaking_persuasion_debate.yaml) | 69 | 7 (10.1%) | **62** | 11 | `ml_eval_repro` (7) |

## 4. Layer 0 Static Tool Oracle Registry ([`data/oracles.yaml`](data/oracles.yaml) — 509 offloaded rules across 36 tools)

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
| `go vet` | 4 |
| `verilator` | 4 |
| `bandit` | 3 |
| `mypy` | 3 |
| `opensta` | 3 |
| `pylint` | 3 |
| `solc` | 3 |
| `valgrind` | 3 |
| `sqlfluff` | 2 |
| `caracal` | 1 |
| `clippy` | 1 |
| `comparator` | 1 |
| `gosec` | 1 |
| `hadolint` | 1 |
| `istioctl` | 1 |
| `klayout` | 1 |
| `recheck` | 1 |
| `rocqchk` | 1 |
| `rustc` | 1 |
| `spotbugs` | 1 |
| `spyglass` | 1 |
