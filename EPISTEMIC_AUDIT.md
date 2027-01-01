# Epistemic Audit: What Code Can Prove vs. What Must Be Mined From Reality

> Every single wall in `negative-space` is tagged across **3 strict epistemic layers** inside [`data/domains/*.yaml`](data/index.yaml) and [`data/oracles.yaml`](data/oracles.yaml) so neither humans nor agents waste tokens debating linter rules in prose — or fool themselves into thinking a simulator replaces real-world legal, financial, clinical, and organizational postmortems.

## 1. Three-Layer Epistemic Partition

| Layer | Where It Lives | Count | Share | What Lives Here | Right Action |
| :--- | :--- | ---: | ---: | :--- | :--- |
| **Layer 0 — Static Tool Oracles** | [`data/oracles.yaml`](data/oracles.yaml) | **509** | — (offloaded) | Off-the-shelf static-analyzer, linter, sanitizer, and proof-checker rules across `36` tools (`slither`, `semgrep`, `squawk`, `shellcheck`, `ubsan`, `tsan`, `miri`, `bandit`, `stockfish`) | **STOP mining these.** Run the free deterministic CLI tool directly. |
| **Layer 1A — Code-Provable Negative Space** | `proof_mode: code_provable` across [`data/domains/*.yaml`](data/index.yaml) | **3,737** | **26.7%** | Deep protocol, math, ZK, crypto, physics, VLSI, DB concurrency, distributed consensus, ML eval, and quant-ruin walls missed by linters — **but** provable via a targeted PoC, formal proof, or physics/Monte-Carlo sim | **Prove / reproduce in code.** Tagged `proof_mode: code_provable` + exact `harness`. |
| **Layer 1B — Irreducible Informal-Only** | `proof_mode: informal_only` across [`data/domains/*.yaml`](data/index.yaml) | **10,282** | **73.3%** | Open-world reality: court rulings & contract clauses, SEC Chapter 11 / LBO dockets, M&A collapses, FDA 483 / clinical / surgical sentinel events, NTSB / NASA / CSB org drift, sales/pricing/board breakups & human dynamics | **Must be mined from primary texts & postmortems.** No closed-form compiler exists. |

## 2. All 13 Executable Proof / Simulation Harnesses (`proof_mode: code_provable`)

| `harness` | Label | Walls | Diamond S3 | What You Prove / Falsify | Suggested CLI / Sim Stack (`agent-primitives`) |
| :--- | :--- | ---: | ---: | :--- | :--- |
| `exploit_poc_repro` | **Exploit / Security / Fuzz PoC** | **734** | 230 | Executable smart-contract fork exploit, auth/web/memory reproducer, or differential fuzz harness | `foundry`, `pwntools`, `cargo-fuzz`, `atheris`, `pytest` |
| `python_math_sim` | **Numerical / Algorithmic Sim** | **618** | 266 | Executable counterexample for IEEE-754 precision, optimization, ODEs, graphs, or DSP | `numpy`, `scipy`, `mpmath`, `sympy` |
| `ml_eval_repro` | **ML / Statistical Eval Repro** | **377** | 51 | Synthetic data-leakage, reward-hacking, covariate-shift, or calibration stress harness | `pytorch`, `scikit-learn`, `numpy`, `scipy` |
| `physics_fea_sim` | **Physics / FEA / CFD / Robotics Sim** | **343** | 113 | Continuum mechanics, structural/thermal FEA, orbital mechanics, optics, or MuJoCo/control sim | `alloy`, `mujoco`, `openfoam`, `calculix`, `fenics`, `poliastro` |
| `lean4_math` | **Formal Theorem / Proof Kernel** | **322** | 129 | Machine-checked theorem, counterexample, or proof-obstruction verification | `lean4`, `lake`, `rocq` |
| `tla_dst_chaos` | **TLA+ / DST / Chaos Simulation** | **268** | 90 | Distributed consensus, split-brain, crash-recovery, or deterministic fault-injection sim | `tla+`, `apalache`, `jepsen`, `antithesis`, `madsim`, `turmoil` |
| `crypto_poc_script` | **Cryptographic Attack Script** | **266** | 91 | Executable lattice/LLL, padding/CPAD oracle, invalid-curve, or nonce/timing break | `sagemath`, `fpylll`, `wycheproof`, `python-cryptography` |
| `sql_db_repro` | **Concurrent SQL / Storage Repro** | **211** | 64 | Multi-session MVCC write-skew, WAL/fsync durability, or query-planner reproducer | `postgres`, `sqlite`, `sqlancer`, `jepsen` |
| `monte_carlo_quant` | **Monte Carlo / Quant / Game Theory** | **189** | 72 | Stochastic ruin, non-ergodicity, options tail-risk, actuarial, or equilibrium solver | `numpy`, `scipy`, `quantlib`, `gambit` |
| `spice_ee_sim` | **SPICE / VLSI / RF Circuit Sim** | **178** | 51 | Analog/power electronics, thermal-runaway, CDC metastability, or static timing simulation | `ngspice`, `xyce`, `verilator`, `opensta` |
| `zk_circuit_poc` | **ZK Circuit / Witness Forgery PoC** | **109** | 28 | Under-constrained circuit witness forgery, Fiat-Shamir transcript, or soundness break | `circom`, `halo2`, `picus`, `zkfuzz`, `foundry` |
| `z3_smt` | **SMT / SAT / Model Checking** | **72** | 21 | Automated counterexample synthesis for logic, bitvectors, protocols, or compiler passes | `z3`, `cvc5`, `cbmc`, `kani` |
| `proverif_tamarin` | **Symbolic Protocol Verification** | **50** | 19 | Dolev-Yao symbolic verification of key-exchange, authentication, and secrecy protocols | `proverif`, `tamarin-prover`, `verifpal` |

## 3. Domain-by-Domain Epistemic Map (All 85 Domains)

### A. Code-Provable Dominant Domains (`>= 60% code_provable` — 9 domains)
In these domains, build formal models, exploit PoCs, fuzzers, SMT checks, or physics/circuit simulators first; prose scars tell you *which subtle invariants to test*.

| Domain | YAML File | Total | Code-Provable | Informal-Only | Diamond S3 | Dominant Harnesses |
| :--- | :--- | ---: | ---: | ---: | ---: | :--- |
| **Cryptographic Protocols, ZK & MPC** | [`cryptography_math_protocols.yaml`](data/domains/cryptography_math_protocols.yaml) | 444 | **424 (95.5%)** | 20 | 127 | `crypto_poc_script` (219), `zk_circuit_poc` (91) |
| **Mathematics, Statistics & Optimization** | [`math.yaml`](data/domains/math.yaml) | 317 | **302 (95.3%)** | 15 | 122 | `lean4_math` (219), `python_math_sim` (68) |
| **Database Internals & Storage** | [`databases_storage_internals.yaml`](data/domains/databases_storage_internals.yaml) | 328 | **277 (84.5%)** | 51 | 104 | `sql_db_repro` (163), `tla_dst_chaos` (106) |
| **DeFi, Smart Contracts & MEV** | [`defi_web3_smart_contracts.yaml`](data/domains/defi_web3_smart_contracts.yaml) | 230 | **194 (84.3%)** | 36 | 72 | `exploit_poc_repro` (168), `zk_circuit_poc` (10) |
| **Compilers, UB & Formal Verification** | [`compilers_pl_formal_verification.yaml`](data/domains/compilers_pl_formal_verification.yaml) | 301 | **212 (70.4%)** | 89 | 88 | `exploit_poc_repro` (107), `lean4_math` (61) |
| **Semiconductors, VLSI & ASIC Tape-Out** | [`semiconductors_vlsi_asic.yaml`](data/domains/semiconductors_vlsi_asic.yaml) | 110 | **74 (67.3%)** | 36 | 25 | `spice_ee_sim` (36), `exploit_poc_repro` (35) |
| **GPU Kernels, HPC & ML Infra** | [`gpu_hpc_distributed_ml_infra.yaml`](data/domains/gpu_hpc_distributed_ml_infra.yaml) | 117 | **78 (66.7%)** | 39 | 22 | `ml_eval_repro` (56), `exploit_poc_repro` (12) |
| **AI, Machine Learning & Data Science** | [`ai_ml_data.yaml`](data/domains/ai_ml_data.yaml) | 276 | **175 (63.4%)** | 101 | 40 | `ml_eval_repro` (141), `python_math_sim` (22) |
| **Cybersecurity, AppSec & OpSec** | [`security_opsec.yaml`](data/domains/security_opsec.yaml) | 387 | **241 (62.3%)** | 146 | 89 | `exploit_poc_repro` (199), `crypto_poc_script` (23) |

### B. Hybrid Domains (`15%–59% code_provable` — 29 domains)
Physical/mathematical/protocol mechanisms are code-provable (`code_provable`), while regulatory, maintenance, human-factors, and operational drift live in `informal_only`.

| Domain | YAML File | Total | Code-Provable | Informal-Only | Diamond S3 | Dominant Harnesses |
| :--- | :--- | ---: | ---: | ---: | ---: | :--- |
| **Networking, BGP, DNS, TCP & RF** | [`telecommunications_networking_rf.yaml`](data/domains/telecommunications_networking_rf.yaml) | 105 | **59 (56.2%)** | 46 | 32 | `exploit_poc_repro` (19), `tla_dst_chaos` (15) |
| **Physics & Hard Engineering** | [`physics_engineering.yaml`](data/domains/physics_engineering.yaml) | 109 | **61 (56.0%)** | 48 | 43 | `physics_fea_sim` (48), `python_math_sim` (8) |
| **Embedded Systems, RTOS & IoT** | [`hardware_embedded_firmware.yaml`](data/domains/hardware_embedded_firmware.yaml) | 99 | **53 (53.5%)** | 46 | 17 | `exploit_poc_repro` (43), `z3_smt` (5) |
| **Optics, Lasers & Photonics** | [`optics_lasers_photonics.yaml`](data/domains/optics_lasers_photonics.yaml) | 72 | **38 (52.8%)** | 34 | 19 | `physics_fea_sim` (26), `python_math_sim` (11) |
| **Localization, Unicode & Culture** | [`linguistics_translation_cross_culture.yaml`](data/domains/linguistics_translation_cross_culture.yaml) | 82 | **43 (52.4%)** | 39 | 11 | `ml_eval_repro` (25), `exploit_poc_repro` (10) |
| **Electrical Engineering & Thermal** | [`energy_hardware_ee.yaml`](data/domains/energy_hardware_ee.yaml) | 121 | **63 (52.1%)** | 58 | 28 | `spice_ee_sim` (61), `physics_fea_sim` (1) |
| **Robotics, Control & Autonomous Vehicles** | [`robotics_control_drones.yaml`](data/domains/robotics_control_drones.yaml) | 89 | **45 (50.6%)** | 44 | 16 | `physics_fea_sim` (29), `ml_eval_repro` (8) |
| **Logic, Epistemology & Reasoning** | [`philosophy_epistemology_reasoning.yaml`](data/domains/philosophy_epistemology_reasoning.yaml) | 65 | **32 (49.2%)** | 33 | 22 | `python_math_sim` (23), `lean4_math` (6) |
| **Power Grids, Blackouts & Dams** | [`energy_grid_oil_renewables.yaml`](data/domains/energy_grid_oil_renewables.yaml) | 145 | **71 (49.0%)** | 74 | 38 | `spice_ee_sim` (58), `python_math_sim` (5) |
| **Programming & Distributed Systems** | [`programming.yaml`](data/domains/programming.yaml) | 250 | **122 (48.8%)** | 128 | 47 | `exploit_poc_repro` (48), `sql_db_repro` (31) |
| **Poker, Betting & Tail Risk** | [`poker_betting_decision_under_risk.yaml`](data/domains/poker_betting_decision_under_risk.yaml) | 83 | **39 (47.0%)** | 44 | 18 | `monte_carlo_quant` (22), `python_math_sim` (16) |
| **Cloud Infrastructure & SRE Outages** | [`cloud_devops_sre_incidents.yaml`](data/domains/cloud_devops_sre_incidents.yaml) | 241 | **107 (44.4%)** | 134 | 64 | `tla_dst_chaos` (85), `exploit_poc_repro` (16) |
| **Railways, Signaling & Freight** | [`rail_transit_high_speed.yaml`](data/domains/rail_transit_high_speed.yaml) | 71 | **28 (39.4%)** | 43 | 17 | `physics_fea_sim` (24), `spice_ee_sim` (1) |
| **Orbital Mechanics & Spacecraft** | [`space_aerospace_orbital.yaml`](data/domains/space_aerospace_orbital.yaml) | 152 | **55 (36.2%)** | 97 | 45 | `physics_fea_sim` (40), `python_math_sim` (7) |
| **Investing, Trading & Financial Risk** | [`investing_trading.yaml`](data/domains/investing_trading.yaml) | 228 | **80 (35.1%)** | 148 | 65 | `monte_carlo_quant` (66), `python_math_sim` (11) |
| **Chess, Esports & Competitive Play** | [`chess_esports_competitive_strategy.yaml`](data/domains/chess_esports_competitive_strategy.yaml) | 41 | **14 (34.1%)** | 27 | 13 | `ml_eval_repro` (6), `python_math_sim` (5) |
| **Intelligence, OSINT & Counterintel** | [`intelligence_osint_counterintel.yaml`](data/domains/intelligence_osint_counterintel.yaml) | 87 | **29 (33.3%)** | 58 | 22 | `crypto_poc_script` (11), `exploit_poc_repro` (7) |
| **Game Theory & Mechanism Design** | [`negotiation_game_theory.yaml`](data/domains/negotiation_game_theory.yaml) | 148 | **48 (32.4%)** | 100 | 47 | `python_math_sim` (26), `lean4_math` (13) |
| **Mining, Tailings Dams & Geotech** | [`mining_geology_tunneling.yaml`](data/domains/mining_geology_tunneling.yaml) | 70 | **21 (30.0%)** | 49 | 17 | `physics_fea_sim` (20), `python_math_sim` (1) |
| **Macroeconomics & Public Policy** | [`economics_macro_policy.yaml`](data/domains/economics_macro_policy.yaml) | 127 | **32 (25.2%)** | 95 | 33 | `python_math_sim` (23), `lean4_math` (7) |
| **Governance, Diplomacy & Institutions** | [`diplomacy_governance_institutions.yaml`](data/domains/diplomacy_governance_institutions.yaml) | 80 | **20 (25.0%)** | 60 | 22 | `lean4_math` (10), `python_math_sim` (6) |
| **Wildfire, Forestry & Hydrology** | [`forestry_wildfire_water_resources.yaml`](data/domains/forestry_wildfire_water_resources.yaml) | 89 | **22 (24.7%)** | 67 | 22 | `physics_fea_sim` (10), `ml_eval_repro` (9) |
| **Music Production & Audio Mastering** | [`music_audio_production.yaml`](data/domains/music_audio_production.yaml) | 104 | **25 (24.0%)** | 79 | 23 | `python_math_sim` (14), `ml_eval_repro` (8) |
| **Game Dev, Film & Virtual Economies** | [`gamedev_media_creator.yaml`](data/domains/gamedev_media_creator.yaml) | 153 | **31 (20.3%)** | 122 | 34 | `python_math_sim` (16), `tla_dst_chaos` (5) |
| **Naval Architecture & Shipping** | [`maritime_naval_shipping.yaml`](data/domains/maritime_naval_shipping.yaml) | 164 | **33 (20.1%)** | 131 | 46 | `physics_fea_sim` (17), `python_math_sim` (16) |
| **Insurance & Actuarial Risk** | [`insurance_actuarial_underwriting.yaml`](data/domains/insurance_actuarial_underwriting.yaml) | 166 | **32 (19.3%)** | 134 | 49 | `monte_carlo_quant` (24), `python_math_sim` (6) |
| **Venture Capital, Boards & M&A** | [`fundraising_vc_ma.yaml`](data/domains/fundraising_vc_ma.yaml) | 490 | **93 (19.0%)** | 397 | 163 | `python_math_sim` (83), `monte_carlo_quant` (10) |
| **Academic Research & Peer Review** | [`publishing_journalism_academic_research.yaml`](data/domains/publishing_journalism_academic_research.yaml) | 91 | **16 (17.6%)** | 75 | 21 | `python_math_sim` (16) |
| **E-Commerce & Marketplaces** | [`ecommerce_marketplaces_networks.yaml`](data/domains/ecommerce_marketplaces_networks.yaml) | 171 | **29 (17.0%)** | 142 | 45 | `ml_eval_repro` (13), `python_math_sim` (12) |

### C. Irreducible Informal-Only Domains (`< 15% code_provable` — 47 domains)
No compiler, theorem prover, or closed-form simulator captures these failure modes. Mining primary-blood postmortems, court dockets, filings, and practitioner autopsies is the **only** way to map this negative space.

| Domain | YAML File | Total | Code-Provable | Informal-Only | Diamond S3 | Dominant Harnesses |
| :--- | :--- | ---: | ---: | ---: | ---: | :--- |
| **Law, Contracts & Corporate Governance** | [`law_contracts.yaml`](data/domains/law_contracts.yaml) | 455 | 5 (1.1%) | **450** | 159 | `python_math_sim` (5) |
| **Sales, Pricing & Negotiations** | [`sales.yaml`](data/domains/sales.yaml) | 365 | 19 (5.2%) | **346** | 76 | `python_math_sim` (15), `ml_eval_repro` (4) |
| **Business & Chapter 11 Bankruptcies** | [`business_bankruptcy.yaml`](data/domains/business_bankruptcy.yaml) | 357 | 33 (9.2%) | **324** | 85 | `python_math_sim` (17), `monte_carlo_quant` (16) |
| **Real Estate & Construction** | [`real_estate_construction.yaml`](data/domains/real_estate_construction.yaml) | 316 | 45 (14.2%) | **271** | 62 | `physics_fea_sim` (28), `monte_carlo_quant` (10) |
| **Piloting, IFR/IMC & ATC** | [`aviation_piloting_atc.yaml`](data/domains/aviation_piloting_atc.yaml) | 300 | 38 (12.7%) | **262** | 59 | `physics_fea_sim` (27), `z3_smt` (5) |
| **Manufacturing & Medical Devices** | [`manufacturing.yaml`](data/domains/manufacturing.yaml) | 271 | 10 (3.7%) | **261** | 47 | `python_math_sim` (5), `physics_fea_sim` (3) |
| **Surgery, Anesthesia & Diagnostics** | [`surgery_clinical_diagnostics.yaml`](data/domains/surgery_clinical_diagnostics.yaml) | 256 | 2 (0.8%) | **254** | 43 | `python_math_sim` (1), `tla_dst_chaos` (1) |
| **Corporate Accounting & Tax Audits** | [`accounting_audit_forensics_tax.yaml`](data/domains/accounting_audit_forensics_tax.yaml) | 239 | 15 (6.3%) | **224** | 85 | `python_math_sim` (10), `monte_carlo_quant` (4) |
| **Marketing, Branding & Growth** | [`marketing.yaml`](data/domains/marketing.yaml) | 228 | 4 (1.8%) | **224** | 48 | `python_math_sim` (4) |
| **Hiring, Management & Org Design** | [`hiring_management.yaml`](data/domains/hiring_management.yaml) | 219 | 5 (2.3%) | **214** | 47 | `ml_eval_repro` (4), `python_math_sim` (1) |
| **Supply Chain & Logistics Operations** | [`supply_chain_logistics.yaml`](data/domains/supply_chain_logistics.yaml) | 216 | 21 (9.7%) | **195** | 59 | `python_math_sim` (11), `physics_fea_sim` (4) |
| **Product Design, UX & Human Factors** | [`product_ux_design.yaml`](data/domains/product_ux_design.yaml) | 197 | 7 (3.6%) | **190** | 60 | `tla_dst_chaos` (3), `python_math_sim` (2) |
| **Restaurants, Retail & Franchising** | [`hospitality_retail_restaurants.yaml`](data/domains/hospitality_retail_restaurants.yaml) | 190 | 3 (1.6%) | **187** | 37 | `python_math_sim` (2), `monte_carlo_quant` (1) |
| **Food Safety, Agriculture & Ecology** | [`agriculture_food_ecology.yaml`](data/domains/agriculture_food_ecology.yaml) | 182 | 1 (0.5%) | **181** | 24 | `python_math_sim` (1) |
| **Film, Photography & Data Viz** | [`photography_film_visual_design.yaml`](data/domains/photography_film_visual_design.yaml) | 186 | 12 (6.5%) | **174** | 24 | `python_math_sim` (8), `ml_eval_repro` (3) |
| **Clinical Trials & Medicine** | [`bio_medicine.yaml`](data/domains/bio_medicine.yaml) | 180 | 16 (8.9%) | **164** | 46 | `python_math_sim` (14), `ml_eval_repro` (2) |
| **Chemistry & Industrial Process Safety** | [`chemistry_lab_industrial_safety.yaml`](data/domains/chemistry_lab_industrial_safety.yaml) | 162 | 8 (4.9%) | **154** | 44 | `physics_fea_sim` (6), `python_math_sim` (2) |
| **Survival & Extreme Environments** | [`travel_survival_expeditions.yaml`](data/domains/travel_survival_expeditions.yaml) | 150 | 3 (2.0%) | **147** | 28 | `physics_fea_sim` (2), `python_math_sim` (1) |
| **Antitrust, Patents & Trademarks** | [`antitrust_ip_patents_licensing.yaml`](data/domains/antitrust_ip_patents_licensing.yaml) | 144 | 0 (0.0%) | **144** | 54 | — |
| **Veterinary, Pets & Livestock** | [`veterinary_animal_husbandry.yaml`](data/domains/veterinary_animal_husbandry.yaml) | 133 | 0 (0.0%) | **133** | 20 | — |
| **Apparel, Textiles & Consumer Goods** | [`fashion_textiles_apparel_consumer.yaml`](data/domains/fashion_textiles_apparel_consumer.yaml) | 148 | 16 (10.8%) | **132** | 28 | `ml_eval_repro` (8), `python_math_sim` (6) |
| **Automotive Mechanics & NHTSA Recalls** | [`automotive_mechanics_transport.yaml`](data/domains/automotive_mechanics_transport.yaml) | 145 | 14 (9.7%) | **131** | 20 | `physics_fea_sim` (8), `exploit_poc_repro` (2) |
| **Burnout, Addiction & Habits** | [`mental_health_burnout_habits.yaml`](data/domains/mental_health_burnout_habits.yaml) | 130 | 0 (0.0%) | **130** | 21 | — |
| **Sports Science & Biomechanics** | [`sports_athletics_biomechanics.yaml`](data/domains/sports_athletics_biomechanics.yaml) | 125 | 2 (1.6%) | **123** | 22 | `physics_fea_sim` (2) |
| **Personal Finance, Scams & Freelancing** | [`personal_finance_career.yaml`](data/domains/personal_finance_career.yaml) | 129 | 9 (7.0%) | **120** | 21 | `monte_carlo_quant` (6), `python_math_sim` (3) |
| **Pharma Manufacturing & Wet-Lab** | [`pharma_wetlab_bioprocessing.yaml`](data/domains/pharma_wetlab_bioprocessing.yaml) | 121 | 1 (0.8%) | **120** | 28 | `python_math_sim` (1) |
| **Dentistry, Ophthalmology & Derm** | [`dentistry_ophthalmology_derm.yaml`](data/domains/dentistry_ophthalmology_derm.yaml) | 119 | 0 (0.0%) | **119** | 21 | — |
| **Metallurgy, Welding & CNC Machining** | [`metallurgy_welding_machining_cnc.yaml`](data/domains/metallurgy_welding_machining_cnc.yaml) | 134 | 16 (11.9%) | **118** | 29 | `physics_fea_sim` (14), `ml_eval_repro` (2) |
| **Emergency Response & Crowd Physics** | [`crisis_emergency_disaster_response.yaml`](data/domains/crisis_emergency_disaster_response.yaml) | 127 | 13 (10.2%) | **114** | 33 | `physics_fea_sim` (6), `python_math_sim` (5) |
| **Social Dynamics, Dating & Relations** | [`dating_social.yaml`](data/domains/dating_social.yaml) | 112 | 0 (0.0%) | **112** | 15 | — |
| **Live Events, Festivals & Venues** | [`real_world_ops_events_venues.yaml`](data/domains/real_world_ops_events_venues.yaml) | 119 | 7 (5.9%) | **112** | 19 | `python_math_sim` (4), `physics_fea_sim` (3) |
| **Building Physics, Acoustics & HVAC** | [`architecture_acoustics_hvac.yaml`](data/domains/architecture_acoustics_hvac.yaml) | 123 | 17 (13.8%) | **106** | 17 | `physics_fea_sim` (9), `ml_eval_repro` (6) |
| **Immigration, Visas & Global Taxes** | [`immigration_global_tax_mobility.yaml`](data/domains/immigration_global_tax_mobility.yaml) | 106 | 0 (0.0%) | **106** | 44 | — |
| **Procurement & Vendor Management** | [`supply_procurement_vendor_mgmt.yaml`](data/domains/supply_procurement_vendor_mgmt.yaml) | 109 | 4 (3.7%) | **105** | 29 | `python_math_sim` (4) |
| **Learning, Academia & Cognition** | [`education_performance.yaml`](data/domains/education_performance.yaml) | 102 | 0 (0.0%) | **102** | 26 | — |
| **PR Crises & Reputation Warfare** | [`pr_crisis_journalism_reputation.yaml`](data/domains/pr_crisis_journalism_reputation.yaml) | 95 | 2 (2.1%) | **93** | 18 | `python_math_sim` (2) |
| **Urban Planning & Civic Transit** | [`urban_planning_transport.yaml`](data/domains/urban_planning_transport.yaml) | 105 | 13 (12.4%) | **92** | 23 | `python_math_sim` (13) |
| **Parenting & Child Development** | [`parenting_pedagogy_child_dev.yaml`](data/domains/parenting_pedagogy_child_dev.yaml) | 93 | 3 (3.2%) | **90** | 12 | `monte_carlo_quant` (1), `python_math_sim` (1) |
| **Archival Decay & Conservation** | [`archaeology_museums_archival_preservation.yaml`](data/domains/archaeology_museums_archival_preservation.yaml) | 97 | 12 (12.4%) | **85** | 16 | `ml_eval_repro` (11), `tla_dst_chaos` (1) |
| **Military Strategy & History** | [`military_geopolitics.yaml`](data/domains/military_geopolitics.yaml) | 89 | 5 (5.6%) | **84** | 17 | `python_math_sim` (2), `ml_eval_repro` (2) |
| **Social Engineering & Corporate Fraud** | [`cyber_social_engineering_fraud.yaml`](data/domains/cyber_social_engineering_fraud.yaml) | 93 | 11 (11.8%) | **82** | 24 | `ml_eval_repro` (5), `python_math_sim` (3) |
| **Nutrition & Drug Interactions** | [`nutrition_metabolism_longevity.yaml`](data/domains/nutrition_metabolism_longevity.yaml) | 79 | 0 (0.0%) | **79** | 17 | — |
| **Writing, Storytelling & Craft** | [`art_writing_craft_creativity.yaml`](data/domains/art_writing_craft_creativity.yaml) | 83 | 6 (7.2%) | **77** | 13 | `ml_eval_repro` (6) |
| **Open Source & Platform Governance** | [`open_source_communities_governance.yaml`](data/domains/open_source_communities_governance.yaml) | 79 | 4 (5.1%) | **75** | 12 | `exploit_poc_repro` (4) |
| **Philanthropy, NGOs & Foreign Aid** | [`philanthropy_nonprofits_effective_aid.yaml`](data/domains/philanthropy_nonprofits_effective_aid.yaml) | 71 | 1 (1.4%) | **70** | 17 | `python_math_sim` (1) |
| **Oil & Gas, Offshore & Pipelines** | [`oil_gas_offshore_pipelines.yaml`](data/domains/oil_gas_offshore_pipelines.yaml) | 78 | 9 (11.5%) | **69** | 23 | `physics_fea_sim` (6), `spice_ee_sim` (2) |
| **Public Speaking & Rhetoric** | [`public_speaking_persuasion_debate.yaml`](data/domains/public_speaking_persuasion_debate.yaml) | 59 | 7 (11.9%) | **52** | 11 | `ml_eval_repro` (7) |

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
