#!/usr/bin/env python3
"""
Rebuild all derived artifacts from the pure-YAML single source of truth:
  data/domains/*.yaml + data/oracles.yaml
    -> data/index.yaml          (compact <=170-line always-on agent map + kind/hybrid/wicked env)
    -> data/roles.yaml          (compact lookup index of all role: & geo: tags)
    -> trees/*.yaml + README.md (flagship Experience Trees in native YAML)
    -> EPISTEMIC_AUDIT.md
    -> README.md
    -> llms.txt
"""
from __future__ import annotations

import json
import re
import shutil
from collections import Counter, defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DOMAINS_YAML_DIR = DATA / "domains"
TREES_DIR = ROOT / "trees"

PURGED_OBVIOUS_COUNT = 6074
PURGED_WIKIPEDIA_COUNT = 1392

VALID_PROOF_MODES = ("code_provable", "informal_only")
VALID_STPA_MODES = ("omitted", "wrong_regime", "bad_timing", "overdone")
VALID_ENVS = ("kind", "hybrid", "wicked")

# Robin Hogarth learning-environment classification across all 85 domains:
#   kind   = fast, unambiguous feedback / invariant math, physics, hardware, protocol, or safety laws
#   hybrid = hard physical/technical/legal core wrapped in delayed operational, clinical, or human feedback
#   wicked = delayed, noisy, survivorship-biased, or adversarial feedback (high risk of Normalization of Deviance)
DOMAIN_ENV: dict[str, str] = {
    # kind (27)
    "accounting_audit_forensics_tax": "kind",
    "automotive_mechanics_transport": "kind",
    "aviation_piloting_atc": "kind",
    "chemistry_lab_industrial_safety": "kind",
    "chess_esports_competitive_strategy": "kind",
    "compilers_pl_formal_verification": "kind",
    "cryptography_math_protocols": "kind",
    "databases_storage_internals": "kind",
    "defi_web3_smart_contracts": "kind",
    "dentistry_ophthalmology_derm": "kind",
    "energy_hardware_ee": "kind",
    "gpu_hpc_distributed_ml_infra": "kind",
    "hardware_embedded_firmware": "kind",
    "maritime_naval_shipping": "kind",
    "math": "kind",
    "metallurgy_welding_machining_cnc": "kind",
    "optics_lasers_photonics": "kind",
    "pharma_wetlab_bioprocessing": "kind",
    "physics_engineering": "kind",
    "rail_transit_high_speed": "kind",
    "robotics_control_drones": "kind",
    "security_opsec": "kind",
    "semiconductors_vlsi_asic": "kind",
    "space_aerospace_orbital": "kind",
    "surgery_clinical_diagnostics": "kind",
    "telecommunications_networking_rf": "kind",
    "veterinary_animal_husbandry": "kind",
    # hybrid (31)
    "agriculture_food_ecology": "hybrid",
    "ai_ml_data": "hybrid",
    "antitrust_ip_patents_licensing": "hybrid",
    "archaeology_museums_archival_preservation": "hybrid",
    "architecture_acoustics_hvac": "hybrid",
    "bio_medicine": "hybrid",
    "cloud_devops_sre_incidents": "hybrid",
    "crisis_emergency_disaster_response": "hybrid",
    "cyber_social_engineering_fraud": "hybrid",
    "education_performance": "hybrid",
    "energy_grid_oil_renewables": "hybrid",
    "forestry_wildfire_water_resources": "hybrid",
    "immigration_global_tax_mobility": "hybrid",
    "law_contracts": "hybrid",
    "linguistics_translation_cross_culture": "hybrid",
    "manufacturing": "hybrid",
    "mining_geology_tunneling": "hybrid",
    "music_audio_production": "hybrid",
    "nutrition_metabolism_longevity": "hybrid",
    "oil_gas_offshore_pipelines": "hybrid",
    "philosophy_epistemology_reasoning": "hybrid",
    "photography_film_visual_design": "hybrid",
    "product_ux_design": "hybrid",
    "programming": "hybrid",
    "publishing_journalism_academic_research": "hybrid",
    "real_estate_construction": "hybrid",
    "sports_athletics_biomechanics": "hybrid",
    "supply_chain_logistics": "hybrid",
    "supply_procurement_vendor_mgmt": "hybrid",
    "travel_survival_expeditions": "hybrid",
    "urban_planning_transport": "hybrid",
    # wicked (27)
    "art_writing_craft_creativity": "wicked",
    "business_bankruptcy": "wicked",
    "dating_social": "wicked",
    "diplomacy_governance_institutions": "wicked",
    "ecommerce_marketplaces_networks": "wicked",
    "economics_macro_policy": "wicked",
    "fashion_textiles_apparel_consumer": "wicked",
    "fundraising_vc_ma": "wicked",
    "gamedev_media_creator": "wicked",
    "hiring_management": "wicked",
    "hospitality_retail_restaurants": "wicked",
    "insurance_actuarial_underwriting": "wicked",
    "intelligence_osint_counterintel": "wicked",
    "investing_trading": "wicked",
    "marketing": "wicked",
    "mental_health_burnout_habits": "wicked",
    "military_geopolitics": "wicked",
    "negotiation_game_theory": "wicked",
    "open_source_communities_governance": "wicked",
    "parenting_pedagogy_child_dev": "wicked",
    "personal_finance_career": "wicked",
    "philanthropy_nonprofits_effective_aid": "wicked",
    "poker_betting_decision_under_risk": "wicked",
    "pr_crisis_journalism_reputation": "wicked",
    "public_speaking_persuasion_debate": "wicked",
    "real_world_ops_events_venues": "wicked",
    "sales": "wicked",
}

HARNESS_META = [
    ("exploit_poc_repro", "Exploit / Security / Fuzz PoC", "Executable smart-contract fork exploit, auth/web/memory reproducer, or differential fuzz harness", "`foundry`, `pwntools`, `cargo-fuzz`, `atheris`, `pytest`"),
    ("ml_eval_repro", "ML / Statistical Eval Repro", "Synthetic data-leakage, reward-hacking, covariate-shift, or calibration stress harness", "`pytorch`, `scikit-learn`, `numpy`, `scipy`"),
    ("python_math_sim", "Numerical / Algorithmic Sim", "Executable counterexample for IEEE-754 precision, optimization, ODEs, graphs, or DSP", "`numpy`, `scipy`, `mpmath`, `sympy`"),
    ("lean4_math", "Formal Theorem / Proof Kernel", "Machine-checked theorem, counterexample, or proof-obstruction verification", "`lean4`, `lake`, `rocq`"),
    ("physics_fea_sim", "Physics / FEA / CFD / Robotics Sim", "Continuum mechanics, structural/thermal FEA, orbital mechanics, optics, or MuJoCo/control sim", "`alloy`, `mujoco`, `openfoam`, `calculix`, `fenics`, `poliastro`"),
    ("zk_circuit_poc", "ZK Circuit / Witness Forgery PoC", "Under-constrained circuit witness forgery, Fiat-Shamir transcript, or soundness break", "`circom`, `halo2`, `picus`, `zkfuzz`, `foundry`"),
    ("crypto_poc_script", "Cryptographic Attack Script", "Executable lattice/LLL, padding/CPAD oracle, invalid-curve, or nonce/timing break", "`sagemath`, `fpylll`, `wycheproof`, `python-cryptography`"),
    ("tla_dst_chaos", "TLA+ / DST / Chaos Simulation", "Distributed consensus, split-brain, crash-recovery, or deterministic fault-injection sim", "`tla+`, `apalache`, `jepsen`, `antithesis`, `madsim`, `turmoil`"),
    ("sql_db_repro", "Concurrent SQL / Storage Repro", "Multi-session MVCC write-skew, WAL/fsync durability, or query-planner reproducer", "`postgres`, `sqlite`, `sqlancer`, `jepsen`"),
    ("spice_ee_sim", "SPICE / VLSI / RF Circuit Sim", "Analog/power electronics, thermal-runaway, CDC metastability, or static timing simulation", "`ngspice`, `xyce`, `verilator`, `opensta`"),
    ("monte_carlo_quant", "Monte Carlo / Quant / Game Theory", "Stochastic ruin, non-ergodicity, options tail-risk, actuarial, or equilibrium solver", "`numpy`, `scipy`, `quantlib`, `gambit`"),
    ("z3_smt", "SMT / SAT / Model Checking", "Automated counterexample synthesis for logic, bitvectors, protocols, or compiler passes", "`z3`, `cvc5`, `cbmc`, `kani`"),
    ("proverif_tamarin", "Symbolic Protocol Verification", "Dolev-Yao symbolic verification of key-exchange, authentication, and secrecy protocols", "`proverif`, `tamarin-prover`, `verifpal`"),
]
VALID_HARNESS_SET = {h[0] for h in HARNESS_META}

PILLARS = [
    ("01-computing-and-math", "Computing, Math & Security", "Mathematics, distributed systems, compilers/UB, databases, GPU/HPC, cryptography, AppSec, DeFi, ML & networks"),
    ("02-engineering-and-physical", "Engineering, Hardware & Physical World", "Space, aviation, robotics, optics, VLSI, electrical, grids, oil/gas, chemistry, metallurgy, mining, auto, rail, maritime, real estate & crisis physics"),
    ("03-business-and-markets", "Business, Finance, Sales & Law", "SEC bankruptcies, accounting forensics, VC/M&A, marketplaces, sales, marketing, UX, retail, hiring, contracts, IP/antitrust, investing, insurance & global taxes"),
    ("04-strategy-and-institutions", "Strategy, Game Theory & Institutions", "Macroeconomics, governance, intelligence/OSINT, game theory, poker/risk, chess/esports, military strategy & formal logic"),
    ("05-media-and-craft", "Media, Communication & Craft", "Public speaking, PR crises, academic publishing, game dev, audio/music, film/visuals, writing, archival decay, localization & effective aid"),
    ("06-biology-and-human", "Biology, Medicine & Human Dynamics", "Clinical trials, surgery, clinical specialties, pharma/wet-lab, veterinary, nutrition, food/agriculture, survival, athletics, burnout, learning, parenting & dating/social"),
]

# Flagship Experience Trees (auto-emitted to trees/<domain>.yaml whenever walls carry stage mappings)
TREE_SPECS = {
    "sales": {
        "title": "B2B Sales, Pricing & Revenue Architecture",
        "regime": "Regime A — Metric Exists (Winning by Design Bowtie + David Skok SaaS Unit Economics)",
        "backbone": "Awareness / ICP -> Outbound -> Discovery -> Demo / POC -> Pricing & Packaging -> Negotiation & Close -> Commit->Onboard Handoff -> Retention & Expansion",
        "nodes": [
            ("01_icp_positioning", "1. ICP, Positioning & Category Messaging", "ICP Fit %, Inbound Conversion %, Message-Market Fit"),
            ("02_outbound_pipeline", "2. Outbound, Cold Calling & Pipeline Generation", "Qualified Pipeline $, Reply Rate %, Outbound CAC"),
            ("03_discovery_qualification", "3. Discovery, Multi-Threading & Qualification", "SQL->Opp %, Economic-Buyer Access %, Forecast Accuracy"),
            ("04_demo_poc_product_fit", "4. Demo, POC, Free Trial & Enterprise Product Fit", "POC Win Rate %, Sales Cycle Days, Technical Sign-Off"),
            ("05_pricing_packaging", "5. Pricing Architecture, Packaging & Unit Economics", "ACV, Gross Margin %, LTV/CAC, Bracket Economics"),
            ("06_negotiation_closing", "6. Negotiation, Discounting, Procurement & Comp", "Close Rate %, Realized Discount %, Cash Upfront %"),
            ("07_handoff_onboarding_impact", "7. Sales->CS Handoff (Leaky Knot) & Time-to-Impact", "TTFV Days, First-Value Attainment %, 90-Day Churn"),
            ("08_retention_expansion_scale", "8. Retention, Churn, Expansion & Cash-Flow Scaling", "NRR %, Logo Retention %, CAC Payback Months"),
        ],
    },
    "fundraising_vc_ma": {
        "title": "Venture Capital, Cap Tables, Governance & M&A",
        "regime": "Regime A — Metric Exists (Founder Ownership, Enterprise Value, Cash Survival & Exit Proceeds)",
        "backbone": "Co-Founder Split -> Seed / SAFEs -> Priced Rounds & Board -> Accounting & Audits -> M&A & Fiduciary Duties -> Distressed / LBO / Ch.11",
        "nodes": [
            ("01_cofounder_incorporation", "1. Co-Founder Split, Vesting, IP & Incorporation", "Clean Title, Founder Alignment, Dead-Equity Risk"),
            ("02_seed_safes_dilution", "2. Seed Rounds, SAFEs, Convertibles & Dilution", "Post-Money Ownership %, Valuation Cap Overhang"),
            ("03_priced_rounds_governance", "3. Priced Rounds, Liquidation Prefs, Board & Control", "Control Thresholds, Preference Stack, Down-Round Risk"),
            ("04_accounting_reporting_audits", "4. Financial Accounting, Warrants, Taxes & Restatements", "Audit Cleanliness, Item 4.02 Risk, QSBS Eligibility"),
            ("05_ma_diligence_structuring", "5. M&A Valuation, Diligence, Earnouts & Delaware Duties", "Net Exit Proceeds, Earnout Realization, Litigation Exposure"),
            ("06_distressed_lbo_restructuring", "6. Distressed Debt, LBOs, Section 363 & Chapter 11", "Liquidity Runway, Covenant Headroom, Recovery Priority"),
        ],
    },
    "cryptography_math_protocols": {
        "title": "Cryptographic Protocols, ZK Circuits, FHE & Implementation Security",
        "regime": "Regime A — Code-Provable Dominant (95%+ Provable via PoC / ZK Witness / ProVerif / SageMath)",
        "backbone": "Entropy & Keys -> Symmetric/AEAD/Hash -> Curves & Signatures -> Protocols/TLS/MPC -> ZK Circuits & Fiat-Shamir -> FHE/Lattice/PQC -> Side-Channels & Impl",
        "nodes": [
            ("01_entropy_keys_lifecycle", "1. Entropy, CSPRNG, Nonces & Key Lifecycle", "Indistinguishability, Zero Nonce Collision, Forward Secrecy"),
            ("02_symmetric_aead_hash_kdf", "2. Symmetric Ciphers, AEAD, Hashing, MACs & KDFs", "IND-CCA2 / Key Commitment, Forgery Bound"),
            ("03_asymmetric_curves_signatures", "3. RSA, Elliptic Curves, Pairings & Signatures", "EUF-CMA Security, Subgroup Validity, Zero Malleability"),
            ("04_protocols_tls_mpc_tss", "4. Network Protocols, TLS/QUIC, X.509, MPC & TSS", "Session Binding, Replay Immunity, Malicious-Majority Safety"),
            ("05_zk_circuits_fiat_shamir", "5. ZK Arithmetic Circuits, Soundness & Fiat-Shamir", "Zero Under-Constrained Witnesses, Transcript Completeness"),
            ("06_fhe_lattice_pqc", "6. FHE (CKKS/BFV/TFHE), Lattices & Post-Quantum Crypto", "IND-CPA-D Noise Budget, Lattice Reduction Margin"),
            ("07_side_channels_impl_perf", "7. Constant-Time Impl, Fault Injection, Hardware & Libs", "Zero Secret-Dependent Timing/Cache/Power Leakage"),
        ],
    },
    "dating_social": {
        "title": "Social Dynamics, Attraction, Trust & Relationship Calibration",
        "regime": "Regime B — No Scalar Metric (Minimal Criterion + Authenticity Inside Viable Set; Anti-Cringe / Gottman)",
        "backbone": "First Impression & Status -> Pacing & Investment -> Attraction & Polarity -> Boundaries & Self-Respect -> Conflict (Four Horsemen) -> Long-Term Trust & Attachment",
        "nodes": [
            ("01_first_impression_approach", "1. First Impression, Presence & Status Congruence", "Minimal Criterion: zero try-hard / socially uncalibrated opener"),
            ("02_texting_pacing_investment", "2. Texting, Pacing & Investment Symmetry", "Minimal Criterion: zero over-pursuit / premature certainty"),
            ("03_attraction_polarity_calibration", "3. Attraction, Polarity, Framing & Reactance", "Minimal Criterion: zero supplication / validation-chasing / reactance"),
            ("04_boundaries_self_respect", "4. Personal Boundaries, Ultimatums & Self-Respect", "Minimal Criterion: clear standards without coercive control"),
            ("05_conflict_communication_gottman", "5. Conflict, Repair & Gottman's Four Horsemen", "Minimal Criterion: zero contempt / defensiveness / pursuer-distancer spiral"),
            ("06_trust_commitment_longterm", "6. Attachment, Limerence, Equity & Long-Term Trust", "Minimal Criterion: reciprocal investment, reality-testing over fantasy"),
        ],
    },
    "marketing": {
        "title": "Marketing, Distribution, Brand & Growth Loops",
        "regime": "Regime A — Metric Exists (CAC, Payback, Incrementality, Organic Share, Conversion)",
        "backbone": "Positioning & Category -> Channel Selection -> Paid Acquisition & Creative -> Organic/SEO/UGC/Creator -> Conversion & Funnel -> Attribution & Brand Equity",
        "nodes": [
            ("01_positioning_category_brand", "1. Positioning, Brand Architecture & Rebrands", "Distinctiveness, Recall, Zero Brand Dilution"),
            ("02_channel_market_fit", "2. Channel-Product Fit, Platform Risk & Distribution", "Marginal CAC, Channel Concentration Risk"),
            ("03_paid_ads_creative_unit_econ", "3. Paid Acquisition, Ad Fraud, Creative & ROAS", "Incremental ROAS, 30-Day Payback, Ad-Fraud Loss %"),
            ("04_organic_seo_content_ugc", "4. Organic, SEO, Influencers, UGC & Build-in-Public", "Qualified Intent %, Viral K-Factor, Cohort Retention"),
            ("05_funnels_email_conversion", "5. Landing Pages, Email Deliverability, Launches & Scarcity", "Opt-In->Paid %, Inbox Placement, Spam/Phishing Risk"),
            ("06_attribution_measurement_pr", "6. Attribution, Incrementality & Reputation/PR Backfire", "True Lift vs Last-Click, Streisand/Osborne Risk"),
        ],
    },
    "product_ux_design": {
        "title": "Product Architecture, UX, Paywalls & Human Factors",
        "regime": "Regime A/B Hybrid — Activation & Retention Metrics + Minimal Criterion (Zero Mode Error / Dark-Pattern Backlash)",
        "backbone": "Problem & Scope -> Onboarding & Paywall -> Core Workflow & Mental Models -> Safety/Mode/Alert Design -> Pricing/Retention UX -> Scale & Feature Discipline",
        "nodes": [
            ("01_problem_scope_validation", "1. Problem Selection, Feature Creep & Scope Discipline", "Core Job Completion, Zero Premature Complexity"),
            ("02_onboarding_paywall_activation", "2. Onboarding Flows, Paywalls & Time-to-First-Value", "Activation %, Trial->Paid %, Day-1 Dropoff"),
            ("03_core_workflow_mental_models", "3. Core UI, Controls, Mental Models & Accessibility", "Task Completion Time, Zero Affordance Confusion"),
            ("04_safety_mode_errors_alarms", "4. Mode Errors, Alarm Fatigue & Safety-Critical HMI", "Zero Fatal Mode Confusion, Alert Signal-to-Noise"),
            ("05_dark_patterns_trust_retention", "5. Dark Patterns, Habit Loops, Churn UX & Platform Rules", "Regulatory Compliance, Organic Retention, Zero Trust Collapse"),
            ("06_platform_mobile_ecosystem", "6. Mobile/Cross-Platform UX, App Store Rules & Speed", "Crash-Free %, Review Rejection Risk, Session Velocity"),
        ],
    },
    "defi_web3_smart_contracts": {
        "title": "DeFi Protocols, Smart Contracts, Oracles & Bridges",
        "regime": "Regime A — Code-Provable Dominant (Foundry Fork PoC / Invariant Fuzzing / Formal Spec)",
        "backbone": "Token & ERC-20 Quirks -> Accounting & Vault Math -> Oracles & Flash Loans -> Control Flow & Reentrancy -> Governance & Upgradeability -> Cross-Chain Bridges & MEV",
        "nodes": [
            ("01_token_erc20_quirks", "1. Weird ERC-20s, Fee-on-Transfer, Rebasing & Approvals", "Zero Stuck Funds, Exact Balance Delta Accounting"),
            ("02_vault_math_rounding_shares", "2. Vault Shares, First-Depositor Inflation & Rounding", "Zero Share Dilution, Protocol-Favoring Rounding"),
            ("03_oracles_flashloans_liquidity", "3. Price Oracles, Spot AMMs, Flash Loans & Liquidations", "Manipulation Resistance, Bad-Debt Ceiling"),
            ("04_reentrancy_access_control", "4. Reentrancy, Callbacks, Signatures & Access Control", "Strict CEI, Replay Immunity, Privilege Isolation"),
            ("05_governance_upgrades_proxies", "5. Governance Flash-Votes, Timelocks & Proxy Storage", "Zero Storage Collision, Quorum Attack Resistance"),
            ("06_bridges_mev_sequencers", "6. Cross-Chain Bridges, Relayers, MEV & L2 Sequencers", "Proof Soundness, Slippage & Sandwich Bounds"),
        ],
    },
    "databases_storage_internals": {
        "title": "Database Internals, Transactions, WAL, Replication & Storage",
        "regime": "Regime A — Code-Provable Dominant (Concurrent SQL / Jepsen / Crash-Recovery Repro)",
        "backbone": "Schema & Migrations -> Query Planner & Indexes -> Concurrency & Isolation -> Durability/WAL/Storage -> Replication & Consensus -> Backup, Failover & Operations",
        "nodes": [
            ("01_schema_migrations_locks", "1. Schema Design, Zero-Downtime Migrations & Lock Queues", "Zero Table-Rewrite Outages, Lock-Wait Timeout"),
            ("02_indexes_query_planner", "2. Indexes, Statistics, Query Plans & Pagination", "P99 Query Latency, Zero Full-Scan Regressions"),
            ("03_mvcc_isolation_concurrency", "3. MVCC, Write Skew, Deadlocks & Vacuum/XID Wraparound", "Serializable Invariants, Zero XID Freeze"),
            ("04_durability_wal_fsync_storage", "4. WAL, fsync Lies, RAID Write Hole, LSM & Filesystems", "Zero Committed-Data Loss on Power Cut"),
            ("05_replication_consensus_sharding", "5. Replication Lag, Split-Brain, Raft/Paxos & Sharding", "Linearizability, Zero Silent Divergence"),
            ("06_backups_recovery_capacity", "6. Backups, PITR Restore Testing & Connection Pooling", "Verified RPO/RTO, Zero Connection Exhaustion"),
        ],
    },
    "ai_ml_data": {
        "title": "AI, Machine Learning, Evals & Production ML Systems",
        "regime": "Regime A — Metric Exists + Goodhart Hazard (Out-of-Distribution Generalization & Eval Integrity)",
        "backbone": "Data Sourcing & Splitting -> Labels & Features -> Training & Optimization -> Evals & Benchmarks -> Alignment/Agents/RAG -> Production Drift & Economics",
        "nodes": [
            ("01_data_leakage_splits", "1. Data Leakage, Temporal Splits & Contamination", "Zero Train/Test Leakage, Honest OOD Generalization"),
            ("02_labels_features_bias", "2. Label Noise, Proxy Targets, Spurious Features & Bias", "Construct Validity, Zero Target Leakage"),
            ("03_training_optimization_collapse", "3. Training Instability, Synthetic Collapse & Finetuning", "Loss Stability, Zero Catastrophic Forgetting"),
            ("04_evals_goodhart_benchmarks", "4. Eval Design, Benchmark Goodharting & LLM-as-Judge", "Metric-Reality Correlation, Zero Judge Hacking"),
            ("05_agents_rag_prompt_security", "5. Agents, Tool Loops, Context Rot, RAG & Prompt Injection", "Grounded Precision, Zero Untrusted Tool Execution"),
            ("06_production_drift_unit_econ", "6. Covariate Shift, Feedback Loops, Latency & Inference Cost", "Calibration Over Time, Gross Margin Per Token"),
        ],
    },
    "security_opsec": {
        "title": "Cybersecurity, AppSec, Auth, Infra & OpSec",
        "regime": "Regime A — Exploit-Falsifiable (Attack PoC / Red-Team / Threat Model)",
        "backbone": "Auth & Identity -> Input/Parser/Injection -> API/SSRF/Business Logic -> Secrets & Supply Chain -> Network/Cloud/IAM -> OpSec, Detection & Incident Response",
        "nodes": [
            ("01_authn_authz_sessions", "1. Authentication, Sessions, JWT/OAuth, MFA & IDOR", "Zero Account Takeover, Default-Deny AuthZ"),
            ("02_injection_parsers_memory", "2. Injection, Deserialization, Parser Differentials & Memory", "Strict Boundary Isolation, Zero RCE"),
            ("03_ssrf_web_business_logic", "3. SSRF, Race Conditions, Caching, CORS & Logic Flaws", "Zero Cross-Tenant Read, Atomic State Checks"),
            ("04_secrets_keys_supply_chain", "4. Secrets Management, CI/CD, Dependencies & Signing", "Zero Credential Leak, Reproducible Provenance"),
            ("05_cloud_iam_lateral_movement", "5. Cloud IAM, Containers, K8s Escape & Network Segmentation", "Least Privilege Blast Radius"),
            ("06_opsec_metadata_ir", "6. OpSec, Metadata Leaks, Logging & Incident Response", "Zero Forensics Blindness, Clean Containment"),
        ],
    },
    "law_contracts": {
        "title": "Corporate Law, Contracts, Equity, IP & Liability",
        "regime": "Regime A — Informal-Only Precedent & Statute (Delaware Chancery, Federal Courts, IRS, FTC)",
        "backbone": "Entity & Equity -> IP & Employment -> Commercial Contracts -> Liability & Indemnity -> Regulatory & Tax Traps -> Litigation & Veil Piercing",
        "nodes": [
            ("01_entity_equity_83b", "1. Incorporation, 83(b), Cap Tables, Vesting & Governance", "Zero Unvested Dead Equity, Clean Tax Elections"),
            ("02_ip_employment_contractors", "2. IP Assignment, Open Source, Contractors & Non-Competes", "Unencumbered Chain of Title, Zero Misclassification"),
            ("03_commercial_contracts_clauses", "3. Commercial Agreements, Renewals, Ambiguity & Oral Deals", "Enforceable Terms, Zero Unintended Commitment"),
            ("04_liability_warranties_indemnity", "4. Liability Caps, Warranties, Indemnities & Consequentials", "Bounded Downside, Valid Carve-Outs"),
            ("05_fiduciary_veil_piercing", "5. Fiduciary Duties, Personal Guarantees & Veil Piercing", "Zero Personal Asset Exposure"),
            ("06_regulatory_disputes_evidence", "6. Regulatory Enforcement, Discovery, Privilege & Settlements", "Preserved Privilege, Zero Statutory Strict Liability"),
        ],
    },
    "investing_trading": {
        "title": "Investing, Trading, Leverage & Tail-Risk Management",
        "regime": "Regime A — Ergodicity & Survival First (CAGR Subject to Zero Ruin)",
        "backbone": "Thesis & Edge -> Backtesting & Models -> Position Sizing & Leverage -> Liquidity & Market Microstructure -> Derivatives & Tail Risk -> Taxes, Custody & Psychology",
        "nodes": [
            ("01_thesis_valuation_traps", "1. Valuation Traps, Value Traps, Fraud & Narrative Risk", "Fundamental Margin of Safety"),
            ("02_backtest_overfit_quant", "2. Backtest Overfitting, Lookahead, Survivorship & Regimes", "Out-of-Sample Sharpe, Zero Data Snooping"),
            ("03_sizing_leverage_margin", "3. Position Sizing, Kelly Overbetting, Margin & Correlation", "Zero Forced Liquidation Under 5-Sigma Correlation"),
            ("04_liquidity_execution_crowding", "4. Liquidity Cliffs, Crowded Trades, Slippage & Market Impact", "Exit Capacity Under Stress"),
            ("05_options_vol_tail_risk", "5. Short Volatility, Options Greeks, Pin Risk & Negative Prices", "Bounded Convexity Loss"),
            ("06_tax_custody_behavioral", "6. Wash Sales, Tax Drag, Counterparty Custody & Tilt", "After-Tax Net Compounding, Zero Counterparty Wipeout"),
        ],
    },
    "business_bankruptcy": {
        "title": "Business Models, Unit Economics, Cash Flow & Bankruptcy",
        "regime": "Regime A — Cash Survival & Unit Economics (Contribution Margin, Cash Conversion Cycle, Solvency)",
        "backbone": "Business Model & Margins -> Working Capital & Cash -> Scaling & Expansion -> Debt & Covenants -> Turnaround & Crisis -> Restructuring & Chapter 11",
        "nodes": [
            ("01_unit_economics_margins", "1. Unit Economics, Subsidy Illusions & Negative Gross Margin", "Positive Contribution Margin Before Scale"),
            ("02_working_capital_cash_crunch", "2. Working Capital, Receivables, Inventory & Cash Conversion", "Minimum 6-12mo Liquidity Runway"),
            ("03_premature_scaling_expansion", "3. Premature Scaling, Geo/Retail Rollout & Overhead Bloat", "Verified Repeatable Economics Per Cohort/Store"),
            ("04_debt_covenants_lbo", "4. Leverage, Floating-Rate Debt, Covenants & Personal Guarantees", "Interest Coverage > 3x Under Downside"),
            ("05_supplier_customer_concentration", "5. Single-Customer, Platform, Supply & Fraud Concentration", "No Single Counterparty > 20% Revenue/Supply"),
            ("06_insolvency_restructuring_ch11", "6. Insolvency, DIP Financing, Fiduciary Shift & Chapter 11", "Orderly Restructuring, Zero Preference/Clawback Traps"),
        ],
    },
    "hiring_management": {
        "title": "Hiring, Incentives, Org Design & Executive Management",
        "regime": "Regime A/B Hybrid — Retention, Velocity & Culture Minimal Criterion (Zero Toxic Incentives)",
        "backbone": "Role & Hiring -> Onboarding & Ramp -> Incentives & Comp -> Org Structure & Communication -> Performance & Firing -> Scaling & Founder Operations",
        "nodes": [
            ("01_hiring_interviews_selection", "1. Hiring Signals, Interviews, References & Executive Hires", "90-Day High-Performer Hit Rate, Zero Mis-Hire Blast Radius"),
            ("02_incentives_comp_metrics", "2. Incentives, Comp Plans, Goodharting & Cobra Effects", "Aligned Metric-Outcome Incentives"),
            ("03_org_design_conway_scale", "3. Org Design, Span of Control, Conway's Law & Reorgs", "Decision Latency, Zero Bureaucratic Gridlock"),
            ("04_management_feedback_trust", "4. Management Operating Cadence, Delegation & Accountability", "Clear Ownership, Zero Micromanagement/Abdication"),
            ("05_retention_burnout_attrition", "5. Key-Person Retention, Equity Refresh & Toxic High-Performers", "Regrettable Attrition < 5%"),
            ("06_firing_pip_layoffs", "6. Underperformance, Firing Delays, Layoffs & Legal Hygiene", "Fast Clean Exits, Zero Morale Contagion"),
        ],
    },
    "programming": {
        "title": "Software Engineering, Distributed Systems & Production Reliability",
        "regime": "Regime A — Hybrid (TLA+/DST/Fuzz Code-Provable + Postmortem Operational Informal)",
        "backbone": "Architecture & Boundaries -> Concurrency & State -> Distributed Systems & Time -> APIs, Queues & Retries -> Observability, Deploys & Rollbacks -> Performance & Complexity",
        "nodes": [
            ("01_architecture_boundaries_rewrites", "1. Architecture, Big-Bang Rewrites, Abstractions & Coupling", "Change Velocity, Zero Rewrite Death Spirals"),
            ("02_concurrency_state_idempotency", "2. Concurrency, Race Conditions, State Machines & Idempotency", "Linearizable/Idempotent State Transitions"),
            ("03_distributed_time_clocks_network", "3. Distributed Systems, Clocks, Partitions, Leases & Consensus", "Partition Safety, Zero Clock-Assumption Bugs"),
            ("04_queues_retries_backpressure", "4. Retries, Thundering Herds, Queues, Caches & Backpressure", "Bounded Tail Latency Under Dependency Slowdown"),
            ("05_deploys_migrations_rollbacks", "5. Deploys, Feature Flags, Backward Compatibility & Rollbacks", "Instant Safe Rollback, Zero Config-Push Outages"),
            ("06_perf_observability_ops", "6. Performance, Memory/Leaks, Observability & On-Call", "Fast MTTR, Zero Silent Degradation"),
        ],
    },
}

_YAML_RESERVED = {"true", "false", "yes", "no", "on", "off", "null", "none", "~", "y", "n"}
_YAML_NUM_RE = re.compile(r"^[+-]?(\d+(\.\d*)?|\.\d+)([eE][+-]?\d+)?$|^0x[0-9a-fA-F]+$|^0o[0-7]+$")
_YAML_UNSAFE_SUBSTRS = (": ", " #", "\t", "\n", "\r", "\\", '"', "'", "{", "}", "[", "]", "<!--")
_YAML_UNSAFE_START = ("-", "?", ":", ",", "&", "*", "!", "|", ">", "%", "@", "`", "#", " ")


def ystr(val: object) -> str:
    s = " ".join(str(val or "").split())
    if not s:
        return '""'
    if (
        s.lower() in _YAML_RESERVED
        or _YAML_NUM_RE.match(s)
        or s.endswith(":")
        or s.startswith(_YAML_UNSAFE_START)
        or any(tok in s for tok in _YAML_UNSAFE_SUBSTRS)
    ):
        return json.dumps(s, ensure_ascii=False)
    return s


def load_yaml(path: Path) -> dict:
    loader = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
    return yaml.load(path.read_text(encoding="utf-8"), Loader=loader)


def _emit_wall_fields(lines: list[str], x: dict, indent: str = "    ", include_stage: bool = True) -> None:
    lines.append(f"{indent}subdomain: {ystr(x['subdomain'])}")
    lines.append(f"{indent}tier: {x['tier']}")
    lines.append(f"{indent}surprisal: {int(x['surprisal'])}")
    lines.append(f"{indent}scope: {x['scope']}")
    lines.append(f"{indent}proof_mode: {x['proof_mode']}")
    if x["proof_mode"] == "code_provable" and x.get("harness"):
        lines.append(f"{indent}harness: {x['harness']}")
    if include_stage and x.get("stage"):
        lines.append(f"{indent}stage: {x['stage']}")
    if x.get("stpa"):
        lines.append(f"{indent}stpa: {x['stpa']}")
    if x.get("geo"):
        lines.append(f"{indent}geo: {ystr(x['geo'])}")
    if x.get("role"):
        lines.append(f"{indent}role: {ystr(x['role'])}")
    if x.get("confirmations") and int(x["confirmations"]) > 1:
        lines.append(f"{indent}confirmations: {int(x['confirmations'])}")
    lines.append(f"{indent}if: {ystr(x['if'])}")
    if x.get("cue"):
        lines.append(f"{indent}cue: {ystr(x['cue'])}")
    lines.append(f"{indent}forbid: {ystr(x['forbid'])}")
    if x.get("unless"):
        lines.append(f"{indent}unless: {ystr(x['unless'])}")
    if x.get("instead"):
        lines.append(f"{indent}instead: {ystr(x['instead'])}")
    lines.append(f"{indent}why: {ystr(x['why'])}")
    lines.append(f"{indent}proof: {ystr(x['proof'])}")
    lines.append(f"{indent}src: {ystr(x['src'])}")
    if x.get("extra_src"):
        lines.append(f"{indent}extra_src:")
        for u in x["extra_src"]:
            lines.append(f"{indent}  - {ystr(u)}")


def write_domain_yaml(path: Path, doc: dict) -> None:
    items = sorted(
        doc["walls"],
        key=lambda x: (
            -int(x["surprisal"]),
            -int(x.get("confirmations", 1)),
            0 if x["tier"] == "S" else (1 if x["tier"] == "A" else 2),
            0 if x["proof_mode"] == "code_provable" else 1,
            x["id"],
        ),
    )
    d_cp = sum(1 for x in items if x["proof_mode"] == "code_provable")
    d_inf = len(items) - d_cp
    d_s3 = sum(1 for x in items if int(x["surprisal"]) >= 3)
    dom = doc["domain"]
    if dom not in DOMAIN_ENV:
        raise SystemExit(f"Missing DOMAIN_ENV entry for domain: {dom}")
    lines = [
        f"domain: {dom}",
        f"pillar: {doc['pillar']}",
        f"env: {DOMAIN_ENV[dom]}",
        f"title: {ystr(doc['title'])}",
        f"focus: {ystr(doc['focus'])}",
        "stats:",
        f"  total: {len(items)}",
        f"  code_provable: {d_cp}",
        f"  informal_only: {d_inf}",
        f"  diamond_s3: {d_s3}",
        "walls:",
    ]
    for x in items:
        lines.append(f"  - id: {x['id']}")
        _emit_wall_fields(lines, x, indent="    ", include_stage=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def build_trees(domain_docs: dict[str, dict]) -> list[dict]:
    """Compile flagship Experience Trees into native nested YAML (trees/*.yaml) + trees/README.md."""
    if TREES_DIR.exists():
        shutil.rmtree(TREES_DIR)
    TREES_DIR.mkdir(parents=True, exist_ok=True)

    index_lines = [
        "# Domain Experience Trees (`Metrics Tree / Minimal Criterion` + `Negative Space` in Native YAML)",
        "",
        "> Native nested YAML trees (`stage -> criterion -> walls[]`) — ranked #1 for LLM accuracy on hierarchical structures — hanging every verified wall onto its real decision backbone with STPA failure-mode tags (`omitted`, `wrong_regime`, `bad_timing`, `overdone`), `unless:` regime boundaries, and `instead:` structural escapes. See [`THESIS.md`](../THESIS.md).",
        "",
        "| Domain Tree (YAML) | Regime | Walls Mapped | Diamond S3 | Code-Provable | Backbone |",
        "| :--- | :--- | ---: | ---: | ---: | :--- |",
    ]

    summary = []
    for dom, spec in TREE_SPECS.items():
        if dom not in domain_docs:
            continue
        d_rows = domain_docs[dom]["walls"]
        # Only build a tree when walls in this domain have stage mappings populated
        mapped_count = sum(1 for r in d_rows if r.get("stage"))
        if mapped_count < max(1, int(0.5 * len(d_rows))):
            continue
        valid_nodes = {n[0] for n in spec["nodes"]}
        fallback_node = spec["nodes"][0][0]
        by_node: dict[str, list[dict]] = defaultdict(list)
        stpa_counts = Counter()
        for r in d_rows:
            node = r.get("stage", fallback_node)
            if node not in valid_nodes:
                node = fallback_node
            stpa = r.get("stpa", "wrong_regime")
            if stpa not in VALID_STPA_MODES:
                stpa = "wrong_regime"
            by_node[node].append(r)
            stpa_counts[stpa] += 1

        d_s3 = sum(1 for r in d_rows if int(r["surprisal"]) >= 3)
        d_cp = sum(1 for r in d_rows if r["proof_mode"] == "code_provable")
        index_lines.append(
            f"| [**{spec['title']}**]({dom}.yaml) (`trees/{dom}.yaml`) | {spec['regime'].split('(')[0].strip()} | **{len(d_rows)}** | {d_s3} | {d_cp} ({round(100*d_cp/max(len(d_rows),1),1)}%) | {spec['backbone']} |"
        )

        yl = [
            f"domain: {dom}",
            f"title: {ystr(spec['title'])}",
            f"regime: {ystr(spec['regime'])}",
            f"backbone: {ystr(spec['backbone'])}",
            "stats:",
            f"  total: {len(d_rows)}",
            f"  diamond_s3: {d_s3}",
            f"  code_provable: {d_cp}",
            f"  informal_only: {len(d_rows) - d_cp}",
            f"  stpa: {{omitted: {stpa_counts['omitted']}, wrong_regime: {stpa_counts['wrong_regime']}, bad_timing: {stpa_counts['bad_timing']}, overdone: {stpa_counts['overdone']}}}",
            "stages:",
        ]
        for n_slug, n_title, n_metric in spec["nodes"]:
            items = sorted(
                by_node[n_slug],
                key=lambda r: (
                    -int(r["surprisal"]),
                    -int(r.get("confirmations", 1)),
                    0 if r["tier"] == "S" else (1 if r["tier"] == "A" else 2),
                    r["id"],
                ),
            )
            n_s3 = sum(1 for r in items if int(r["surprisal"]) >= 3)
            yl.append(f"  - stage: {n_slug}")
            yl.append(f"    title: {ystr(n_title)}")
            yl.append(f"    criterion: {ystr(n_metric)}")
            yl.append(f"    count: {len(items)}")
            yl.append(f"    diamond_s3: {n_s3}")
            yl.append("    walls:")
            for r in items:
                yl.append(f"      - id: {r['id']}")
                _emit_wall_fields(yl, r, indent="        ", include_stage=False)

        (TREES_DIR / f"{dom}.yaml").write_text("\n".join(yl) + "\n", encoding="utf-8")
        summary.append({"domain": dom, "title": spec["title"], "total": len(d_rows), "s3": d_s3, "regime": spec["regime"], "backbone": spec["backbone"]})

    (TREES_DIR / "README.md").write_text("\n".join(index_lines) + "\n", encoding="utf-8")
    return summary


def main() -> None:
    if not DOMAINS_YAML_DIR.exists():
        raise SystemExit(f"Missing canonical YAML directory: {DOMAINS_YAML_DIR}")

    domain_files = sorted(DOMAINS_YAML_DIR.glob("*.yaml"))
    domain_docs: dict[str, dict] = {}
    all_walls: list[dict] = []
    by_pillar: dict[str, list[dict]] = defaultdict(list)
    tiers = Counter()
    surprisals = Counter()
    scopes = Counter()
    proof_modes = Counter()
    harnesses = Counter()
    unique_urls: set[str] = set()
    with_unless = 0
    with_instead = 0
    with_cue = 0
    with_geo = 0
    with_role = 0
    role_counts: Counter[str] = Counter()
    role_domains: dict[str, Counter[str]] = defaultdict(Counter)
    geo_counts: Counter[str] = Counter()
    geo_domains: dict[str, Counter[str]] = defaultdict(Counter)
    multi_confirmed = 0

    for p in domain_files:
        doc = load_yaml(p)
        dom = doc["domain"]
        if dom not in DOMAIN_ENV:
            raise SystemExit(f"Missing DOMAIN_ENV classification for {dom}")
        write_domain_yaml(p, doc)
        domain_docs[dom] = doc
        for w in doc["walls"]:
            pm = w["proof_mode"]
            if pm not in VALID_PROOF_MODES:
                raise SystemExit(f"Invalid proof_mode on {w['id']}: {pm}")
            h = w.get("harness", "") if pm == "code_provable" else ""
            if pm == "code_provable" and h not in VALID_HARNESS_SET:
                raise SystemExit(f"Invalid harness on {w['id']}: {h}")
            all_walls.append(w)
            by_pillar[doc["pillar"]].append(w)
            tiers[w["tier"]] += 1
            surprisals[int(w["surprisal"])] += 1
            scopes[w["scope"]] += 1
            proof_modes[pm] += 1
            if h:
                harnesses[h] += 1
            if w.get("unless"):
                with_unless += 1
            if w.get("instead"):
                with_instead += 1
            if w.get("cue"):
                with_cue += 1
            if w.get("geo"):
                g = str(w["geo"]).strip()
                with_geo += 1
                geo_counts[g] += 1
                geo_domains[g][dom] += 1
            if w.get("role"):
                r_slug = str(w["role"]).strip()
                with_role += 1
                role_counts[r_slug] += 1
                role_domains[r_slug][dom] += 1
            if int(w.get("confirmations", 1)) > 1:
                multi_confirmed += 1
            unique_urls.add(w["src"])
            for eu in w.get("extra_src") or []:
                unique_urls.add(eu)

    unique_roles = set(role_counts.keys())
    unique_geos = set(geo_counts.keys())

    oracle_doc = load_yaml(DATA / "oracles.yaml")
    oracle_tools = oracle_doc["tools"]
    oracle_count = sum(len(t["rules"]) for t in oracle_tools)
    oracle_tools_count = len(oracle_tools)

    total = len(all_walls)
    cp_count = proof_modes["code_provable"]
    inf_count = proof_modes["informal_only"]
    s3_count = surprisals[3]
    cp_pct = round(100.0 * cp_count / max(total, 1), 1)
    inf_pct = round(100.0 * inf_count / max(total, 1), 1)

    built_trees = build_trees(domain_docs)

    by_pillar_doms: dict[str, list[dict]] = defaultdict(list)
    for dom, doc in sorted(domain_docs.items()):
        by_pillar_doms[doc["pillar"]].append(doc)

    env_counts = Counter(DOMAIN_ENV[dom] for dom in domain_docs)
    idx_lines = [
        "# negative-space — Compact Always-On Domain Index (<170 lines)",
        "# Pure YAML data repo: grep data/roles.yaml, data/domains/<domain>.yaml, or trees/<domain>.yaml directly (zero CLI, zero install).",
        "version: 6.0.0",
        "stats:",
        f"  total_walls: {total}",
        f"  code_provable: {cp_count}",
        f"  informal_only: {inf_count}",
        f"  diamond_s3: {s3_count}",
        f"  practitioner_s2: {surprisals[2]}",
        f"  foundational_s1: {surprisals[1]}",
        f"  with_unless_boundary: {with_unless}",
        f"  with_instead_escape: {with_instead}",
        f"  with_early_cue: {with_cue}",
        f"  with_geo_tag: {with_geo}",
        f"  with_role_tag: {with_role}",
        f"  unique_roles: {len(unique_roles)}",
        f"  multi_source_confirmed: {multi_confirmed}",
        f"  layer0_oracles: {oracle_count}",
        f"  oracle_tools: {oracle_tools_count}",
        f"  domains: {len(domain_docs)}",
        f"  domain_envs: {{kind: {env_counts['kind']}, hybrid: {env_counts['hybrid']}, wicked: {env_counts['wicked']}}}",
        f"  trees: {len(built_trees)}",
        f"  unique_urls: {len(unique_urls)}",
        f"  purged_obvious: {PURGED_OBVIOUS_COUNT}",
        f"  purged_wikipedia: {PURGED_WIKIPEDIA_COUNT}",
        "trees:",
    ]
    for bt in built_trees:
        idx_lines.append(f"  - trees/{bt['domain']}.yaml  # {bt['total']} walls ({bt['s3']} S3)")
    idx_lines.append("oracles: data/oracles.yaml")
    idx_lines.append("roles: data/roles.yaml")
    idx_lines.append("pillars:")

    manifest_pillars = []
    domain_audit_rows = []
    for p_slug, p_title, p_desc in PILLARS:
        p_items = by_pillar[p_slug]
        p_cp = sum(1 for x in p_items if x["proof_mode"] == "code_provable")
        p_inf = len(p_items) - p_cp
        p_s3 = sum(1 for x in p_items if int(x["surprisal"]) >= 3)
        idx_lines.append(f"  {p_slug}:  # {p_title} ({len(p_items)} walls | CP:{p_cp} | INF:{p_inf} | S3:{p_s3})")
        dom_entries = []
        for doc in sorted(by_pillar_doms[p_slug], key=lambda d: d["domain"]):
            dom = doc["domain"]
            items = doc["walls"]
            d_cp = sum(1 for x in items if x["proof_mode"] == "code_provable")
            d_inf = len(items) - d_cp
            d_s3 = sum(1 for x in items if int(x["surprisal"]) >= 3)
            d_cp_pct = round(100.0 * d_cp / max(len(items), 1), 1)
            rel_path = f"data/domains/{dom}.yaml"
            dom_env = DOMAIN_ENV[dom]
            idx_lines.append(f"    {dom}: {{file: {rel_path}, env: {dom_env}, n: {len(items)}, cp: {d_cp}, s3: {d_s3}}}")
            top_h = Counter(x["harness"] for x in items if x["proof_mode"] == "code_provable" and x.get("harness")).most_common(2)
            top_h_str = ", ".join(f"`{h}` ({c})" for h, c in top_h) if top_h else "—"
            domain_audit_rows.append({
                "domain": dom,
                "title": doc["title"],
                "path": rel_path,
                "total": len(items),
                "code_provable": d_cp,
                "code_provable_pct": d_cp_pct,
                "informal_only": d_inf,
                "diamond_s3": d_s3,
                "top_harnesses": top_h_str,
            })
            dom_entries.append({
                "domain": dom,
                "path": rel_path,
                "title": doc["title"],
                "count": len(items),
                "code_provable": d_cp,
                "informal_only": d_inf,
                "diamond_s3": d_s3,
                "focus": doc["focus"],
            })
        manifest_pillars.append({
            "slug": p_slug,
            "title": p_title,
            "desc": p_desc,
            "count": len(p_items),
            "code_provable": p_cp,
            "informal_only": p_inf,
            "diamond_s3": p_s3,
            "domains": dom_entries,
        })

    (DATA / "index.yaml").write_text("\n".join(idx_lines) + "\n", encoding="utf-8")

    # Generate compact data/roles.yaml (role: & geo: lookup table so agents never guess slugs)
    role_lines = [
        "# negative-space — Profession (role:) & Regional/Market (geo:) Tag Lookup",
        "# Grep this file first (`rg -i <term> data/roles.yaml`), then grep exact slugs in data/domains/.",
        "version: 6.0.0",
        "stats:",
        f"  total_role_walls: {with_role}",
        f"  unique_roles: {len(unique_roles)}",
        f"  total_geo_walls: {with_geo}",
        f"  unique_geos: {len(unique_geos)}",
        "geos:",
    ]
    for g_key, g_n in sorted(geo_counts.items(), key=lambda kv: (-kv[1], kv[0])):
        top_doms = [d for d, _ in geo_domains[g_key].most_common(4)]
        doms_flow = "[" + ", ".join(top_doms) + "]"
        role_lines.append(f"  {ystr(g_key)}: {{n: {g_n}, domains: {doms_flow}}}")
    role_lines.append("roles:")
    for r_key, r_n in sorted(role_counts.items(), key=lambda kv: (-kv[1], kv[0])):
        top_doms = [d for d, _ in role_domains[r_key].most_common(4)]
        doms_flow = "[" + ", ".join(top_doms) + "]"
        role_lines.append(f"  {ystr(r_key)}: {{n: {r_n}, domains: {doms_flow}}}")
    (DATA / "roles.yaml").write_text("\n".join(role_lines) + "\n", encoding="utf-8")

    # Generate EPISTEMIC_AUDIT.md
    code_dom = sorted([d for d in domain_audit_rows if d["code_provable_pct"] >= 60.0], key=lambda x: (-x["code_provable_pct"], -x["total"]))
    hybrid_dom = sorted([d for d in domain_audit_rows if 15.0 <= d["code_provable_pct"] < 60.0], key=lambda x: (-x["code_provable_pct"], -x["total"]))
    informal_dom = sorted([d for d in domain_audit_rows if d["code_provable_pct"] < 15.0], key=lambda x: (-x["informal_only"], x["domain"]))

    ea = [
        "# Epistemic Audit: What Code Can Prove vs. What Must Be Mined From Reality",
        "",
        "> Every single wall in `negative-space` is tagged across **3 strict epistemic layers** inside [`data/domains/*.yaml`](data/index.yaml) and [`data/oracles.yaml`](data/oracles.yaml) so neither humans nor agents waste tokens debating linter rules in prose — or fool themselves into thinking a simulator replaces real-world legal, financial, clinical, and organizational postmortems.",
        "",
        "## 1. Three-Layer Epistemic Partition",
        "",
        "| Layer | Where It Lives | Count | Share | What Lives Here | Right Action |",
        "| :--- | :--- | ---: | ---: | :--- | :--- |",
        f"| **Layer 0 — Static Tool Oracles** | [`data/oracles.yaml`](data/oracles.yaml) | **{oracle_count:,}** | — (offloaded) | Off-the-shelf static-analyzer, linter, sanitizer, and proof-checker rules across `{oracle_tools_count}` tools (`slither`, `semgrep`, `squawk`, `shellcheck`, `ubsan`, `tsan`, `miri`, `bandit`, `stockfish`) | **STOP mining these.** Run the free deterministic CLI tool directly. |",
        f"| **Layer 1A — Code-Provable Negative Space** | `proof_mode: code_provable` across [`data/domains/*.yaml`](data/index.yaml) | **{cp_count:,}** | **{cp_pct}%** | Deep protocol, math, ZK, crypto, physics, VLSI, DB concurrency, distributed consensus, ML eval, and quant-ruin walls missed by linters — **but** provable via a targeted PoC, formal proof, or physics/Monte-Carlo sim | **Prove / reproduce in code.** Tagged `proof_mode: code_provable` + exact `harness`. |",
        f"| **Layer 1B — Irreducible Informal-Only** | `proof_mode: informal_only` across [`data/domains/*.yaml`](data/index.yaml) | **{inf_count:,}** | **{inf_pct}%** | Open-world reality: court rulings & contract clauses, SEC Chapter 11 / LBO dockets, M&A collapses, FDA 483 / clinical / surgical sentinel events, NTSB / NASA / CSB org drift, sales/pricing/board breakups & human dynamics | **Must be mined from primary texts & postmortems.** No closed-form compiler exists. |",
        "",
        "## 2. All 13 Executable Proof / Simulation Harnesses (`proof_mode: code_provable`)",
        "",
        "| `harness` | Label | Walls | Diamond S3 | What You Prove / Falsify | Suggested CLI / Sim Stack (`agent-primitives`) |",
        "| :--- | :--- | ---: | ---: | :--- | :--- |",
    ]
    for h_slug, h_label, h_desc, h_tools in sorted(HARNESS_META, key=lambda x: -harnesses[x[0]]):
        h_s3 = sum(1 for w in all_walls if w.get("harness") == h_slug and int(w["surprisal"]) >= 3)
        ea.append(f"| `{h_slug}` | **{h_label}** | **{harnesses[h_slug]:,}** | {h_s3:,} | {h_desc} | {h_tools} |")

    ea += [
        "",
        f"## 3. Domain-by-Domain Epistemic Map (All {len(domain_docs)} Domains)",
        "",
        f"### A. Code-Provable Dominant Domains (`>= 60% code_provable` — {len(code_dom)} domains)",
        "In these domains, build formal models, exploit PoCs, fuzzers, SMT checks, or physics/circuit simulators first; prose scars tell you *which subtle invariants to test*.",
        "",
        "| Domain | YAML File | Total | Code-Provable | Informal-Only | Diamond S3 | Dominant Harnesses |",
        "| :--- | :--- | ---: | ---: | ---: | ---: | :--- |",
    ]
    for d in code_dom:
        ea.append(f"| **{d['title']}** | [`{d['domain']}.yaml`]({d['path']}) | {d['total']} | **{d['code_provable']} ({d['code_provable_pct']}%)** | {d['informal_only']} | {d['diamond_s3']} | {d['top_harnesses']} |")

    ea += [
        "",
        f"### B. Hybrid Domains (`15%–59% code_provable` — {len(hybrid_dom)} domains)",
        "Physical/mathematical/protocol mechanisms are code-provable (`code_provable`), while regulatory, maintenance, human-factors, and operational drift live in `informal_only`.",
        "",
        "| Domain | YAML File | Total | Code-Provable | Informal-Only | Diamond S3 | Dominant Harnesses |",
        "| :--- | :--- | ---: | ---: | ---: | ---: | :--- |",
    ]
    for d in hybrid_dom:
        ea.append(f"| **{d['title']}** | [`{d['domain']}.yaml`]({d['path']}) | {d['total']} | **{d['code_provable']} ({d['code_provable_pct']}%)** | {d['informal_only']} | {d['diamond_s3']} | {d['top_harnesses']} |")

    ea += [
        "",
        f"### C. Irreducible Informal-Only Domains (`< 15% code_provable` — {len(informal_dom)} domains)",
        "No compiler, theorem prover, or closed-form simulator captures these failure modes. Mining primary-blood postmortems, court dockets, filings, and practitioner autopsies is the **only** way to map this negative space.",
        "",
        "| Domain | YAML File | Total | Code-Provable | Informal-Only | Diamond S3 | Dominant Harnesses |",
        "| :--- | :--- | ---: | ---: | ---: | ---: | :--- |",
    ]
    for d in informal_dom:
        ea.append(f"| **{d['title']}** | [`{d['domain']}.yaml`]({d['path']}) | {d['total']} | {d['code_provable']} ({d['code_provable_pct']}%) | **{d['informal_only']}** | {d['diamond_s3']} | {d['top_harnesses']} |")

    ea += [
        "",
        f"## 4. Layer 0 Static Tool Oracle Registry ([`data/oracles.yaml`](data/oracles.yaml) — {oracle_count:,} offloaded rules across {oracle_tools_count} tools)",
        "",
        "| CLI Tool | Offloaded Rules |",
        "| :--- | ---: |",
    ]
    for t in oracle_tools:
        ea.append(f"| `{t['tool']}` | {len(t['rules'])} |")

    (ROOT / "EPISTEMIC_AUDIT.md").write_text("\n".join(ea) + "\n", encoding="utf-8")

    # Generate llms.txt
    llms = [
        "# negative-space",
        "",
        f"> Pure-YAML negative-space dataset: {total:,} epistemically partitioned, 100% primary-blood failure walls (0% Wikipedia; {cp_count:,} code-provable across 13 executable harnesses + {inf_count:,} irreducible informal-only postmortems; {s3_count:,} counter-intuitive Diamond S3; {PURGED_OBVIOUS_COUNT:,} obvious filler & {PURGED_WIKIPEDIA_COUNT:,} Wikipedia rows purged) + {oracle_count:,} offloaded static CLI oracle routes across {oracle_tools_count} tools, stored as {len(domain_docs)} clean YAML files + {len(built_trees)} native YAML Experience Trees. Zero custom CLI, zero install.",
        "",
        "## Agent-First Entry Points (Pure YAML — Built for `rg`, `yq` & Direct File Reads)",
        f"- [data/index.yaml](data/index.yaml): Compact always-on map of all {len(domain_docs)} domain YAML files, `env: kind|hybrid|wicked` tags & stats (<170 lines)",
        f"- [data/roles.yaml](data/roles.yaml): Exact lookup index of all {len(unique_roles)} `role:` profession tags & {len(unique_geos)} `geo:` market/region tags",
        f"- [data/oracles.yaml](data/oracles.yaml): {oracle_count:,} offloaded static-analyzer rules grouped by {oracle_tools_count} deterministic CLI tools",
        f"- [trees/README.md](trees/README.md): {len(built_trees)} flagship Domain Experience Trees in native nested YAML (`trees/*.yaml`)",
        "- [skill/SKILL.md](skill/SKILL.md): Drop-in pure-YAML Agent Skill for Claude Code / Codex / Cursor / Antigravity",
        "- [THESIS.md](THESIS.md): Full thesis (Metrics Tree + Negative Space, Minimal Criterion, AlphaEvolve Gap & Active Constraint Acquisition)",
        "- [EPISTEMIC_AUDIT.md](EPISTEMIC_AUDIT.md): Full 3-layer epistemic audit (13 harnesses + 85-domain code-provable vs informal-only breakdown)",
        "- [BENCHMARK.md](BENCHMARK.md): Blind A/B/C + Paired CRN empirical evaluation (`Draft -> Hybrid Prosecutor -> Repair`)",
        "- [SOURCES.md](SOURCES.md): Curated open registry of primary-blood failure archives & prior art",
        "",
        "## All 85 Domain YAML Files & Top Failure Subdomains",
    ]
    for pm in manifest_pillars:
        llms.append(
            f"\n### {pm['title']} (`{pm['slug']}` · {pm['count']:,} walls · {pm['code_provable']:,} code-provable · {pm['informal_only']:,} informal · {pm['diamond_s3']:,} Diamond S3)"
        )
        for de in pm["domains"]:
            d_rows = domain_docs[de["domain"]]["walls"]
            seen_subs: list[str] = []
            for r in d_rows:
                sub = r["subdomain"]
                if sub not in seen_subs:
                    seen_subs.append(sub)
                if len(seen_subs) >= 8:
                    break
            llms.append(
                f"- [{de['title']} (`{de['path']}` · {de['count']} | CP:{de['code_provable']} | INF:{de['informal_only']} | S3:{de['diamond_s3']})]({de['path']}): {de['focus']} — *top traps:* `{', '.join(seen_subs)}`"
            )
    (ROOT / "llms.txt").write_text("\n".join(llms) + "\n", encoding="utf-8")

    # Generate README.md
    extra_badges = []
    if multi_confirmed:
        extra_badges.append(f"**`{multi_confirmed:,}`** multi-source confirmed")
    if with_unless:
        extra_badges.append(f"**`{with_unless:,}`** `unless:` regime boundaries")
    if with_instead:
        extra_badges.append(f"**`{with_instead:,}`** `instead:` structural escapes")
    if with_cue:
        extra_badges.append(f"**`{with_cue:,}`** `cue:` early warning signs")
    if with_geo:
        extra_badges.append(f"**`{with_geo:,}`** `geo:` regional/market daily-ops tags")
    if with_role:
        extra_badges.append(f"**`{with_role:,}`** `role:` profession craft tags ({len(unique_roles)} roles)")
    extra_line = (" · " + " · ".join(extra_badges)) if extra_badges else ""

    readme = [
        "# negative-space",
        "",
        "> **Experience = Compiled Negative Space** — with a **Metrics Tree** where a metric exists (Constrained Breakthrough Optimization), or **Minimal Criterion + Free Exploration** where no metric exists (taste, dating, art, life).  ",
        "> Read the full **[`THESIS.md`](THESIS.md)** · **[`EPISTEMIC_AUDIT.md`](EPISTEMIC_AUDIT.md)** · **[`trees/`](trees/README.md)** · **[`data/index.yaml`](data/index.yaml)** · Companion to [`chiefautism/agent-primitives`](https://github.com/chiefautism/agent-primitives)",
        "",
        f"**`{total:,}`** distilled failure walls in **pure, human- and agent-native YAML** (**`100%` primary blood · `0%` Wikipedia**) across **`{len(domain_docs)}` domain YAML files** (`{cp_count:,}` `code_provable` [{cp_pct}%] + `{inf_count:,}` `informal_only` [{inf_pct}%] · **`{s3_count:,}` Diamond S3**{extra_line}) + **`{oracle_count:,}`** offloaded Layer-0 CLI oracle routes ([`data/oracles.yaml`](data/oracles.yaml), `{oracle_tools_count}` tools) · **`{len(built_trees)}`** native YAML Experience Trees · **`{len(unique_urls):,}`** verified source URLs · **zero custom CLI, zero install, zero JSONL bloat**.",
        "",
        "---",
        "",
        "## Three-Layer Epistemic Architecture ([Full Audit → `EPISTEMIC_AUDIT.md`](EPISTEMIC_AUDIT.md))",
        "",
        "Every single failure mode in the corpus is classified by **whether code can prove it** — so agents never waste tokens debating linter rules in prose, prove code-provable invariants with executable harnesses, and use mined text exclusively for irreducible real-world blood:",
        "",
        "| Layer | Where It Lives | Count | What Breaks | Right Primitive |",
        "| :--- | :--- | ---: | :--- | :--- |",
        f"| **Layer 0 — Static Tool Oracles** | [`data/oracles.yaml`](data/oracles.yaml) | **`{oracle_count:,}`** | Off-the-shelf static-analyzer bugs (SQLi, reentrancy, shell word-splitting, Postgres lock lint, UB sanitizers, chess tactics) | **Never debate in prose.** Run deterministic CLI tools (`slither`, `squawk`, `shellcheck`, `tsan`, `ubsan`, `miri`, `semgrep`, `bandit`, `stockfish`) from [`agent-primitives`](https://github.com/chiefautism/agent-primitives). |",
        f"| **Layer 1A — Code-Provable Negative Space** | `proof_mode: code_provable` in [`data/domains/*.yaml`](data/index.yaml) | **`{cp_count:,}` (`{cp_pct}%`)** | Deep protocol, math, ZK circuit, crypto attack, TLA+/DST consensus, SQL concurrency, SPICE/VLSI, FEA/physics, ML eval & quant-ruin traps missed by linters | **Tagged `proof_mode: code_provable` + exact `harness`** (13 harnesses). Agents write and execute a minimal PoC, Lean 4 / Z3 / ProVerif proof, or physics/Monte-Carlo sim. |",
        f"| **Layer 1B — Irreducible Informal-Only** | `proof_mode: informal_only` in [`data/domains/*.yaml`](data/index.yaml) | **`{inf_count:,}` (`{inf_pct}%`)** | Court rulings & contract clauses, SEC Ch.11/LBO bankruptcies, M&A collapses, FDA 483 / clinical / surgical sentinel events, NTSB/NASA/CSB org drift, sales/pricing/board & human dynamics | **No compiler exists.** Mine primary postmortems and run **Draft → Hybrid Prosecutor → Repair** + project-local `.negspace/local.yaml` CEGIS memory. |",
        "",
        f"## {len(built_trees)} Flagship Domain Experience Trees in Native YAML ([Browse `trees/` →](trees/README.md))",
        "",
        "Native nested YAML trees (`stage -> criterion -> walls[]`) hanging every verified wall onto its real decision/metrics backbone + STPA failure mode (`omitted` / `wrong_regime` / `bad_timing` / `overdone`), covering both **Regime A (Metric Exists)** and **Regime B (No Scalar Metric / Minimal Criterion)**:",
        "",
    ]
    for bt in built_trees:
        readme.append(f"- [**`trees/{bt['domain']}.yaml`**](trees/{bt['domain']}.yaml) (`{bt['total']}` walls · `{bt['s3']}` Diamond S3) — {bt['title']}")

    readme += [
        "",
        "## Empirical Benchmark ([Full Report → `BENCHMARK.md`](BENCHMARK.md))",
        "",
        "Two strictly blind (`pro`-judged, anonymized X/Y/Z, stripped wall IDs) benchmarks across 10 hard non-formalizable design tasks:",
        "",
        "- **Experiment 1 falsified Naive \"Cage-First\" prompting (`0/10` wins, `16.5/40` vs Vanilla `21.3/40` vs Self-Critique `32.0/40`):** dumping narrow walls *before* drafting induces **Cage Tunnel Vision** and **Bounded Prosecutor Blindness**.",
        "- **Experiment 2 (Paired CRN, identical Turn-1 draft, equal 3-call compute & ~685-word budget) validated `Draft → Hybrid Negative-Space Prosecutor → Repair`:** recovered **`+9.7 pts` (`16.5 → 26.2`)**, crushed Vanilla (`26.2` vs `21.3`), tied full open Self-Critique **`5–5`** (`26.2` vs `26.4`), **beat Self-Critique on Coherence (`6.3` vs `5.8`) and Deployability (`6.1` vs `5.9`)**, and won by **`+10` / `+5` / `+5`** in high-scar regulatory/financial/pharma regimes.",
        "- [`skill/SKILL.md`](skill/SKILL.md) enforces this proven workflow directly via `rg` / `yq` with zero custom CLI wrappers.",
        "",
        "## Quickstart: Pure YAML (`rg` / `yq` — Zero Install, Zero Custom CLI)",
        "",
        "No custom CLI, no `pip install`, no embeddings, no MCP server, no ugly escaped JSONL blobs. Every domain file is sorted **Diamond S3, multi-source confirmed & Tier S first** so reading the top of a file or grepping `-C 5` returns clean, human- and LLM-native YAML blocks:",
        "",
        "```bash",
        "git clone https://github.com/chiefautism/negative-space.git && cd negative-space",
        "",
        "# 0. Orient in <170 lines (domains + env: kind|hybrid|wicked) & look up exact role:/geo: slugs",
        "cat data/index.yaml",
        "rg -i \"founder|agency|plumber|hvac|sre|RU|US|CN\" data/roles.yaml",
        "",
        "# 1. Check Layer 0 deterministic CLI oracles FIRST",
        "rg -i -C 3 \"reentrancy|sql|migration|unsafe|shell\" data/oracles.yaml | head -n 45",
        "",
        "# 2. Grep any domain YAML directly (or filter by profession via role: or market/region via geo:)",
        "rg -i -C 5 \"fiat-shamir|frozen heart|nonce\" data/domains/cryptography_math_protocols.yaml",
        "rg -i -C 5 \"role: (first_time_founder|electrician|plumber|agency_owner|er_nurse|trucker|trial_lawyer|sre)\" data/domains/ | head -n 90",
        "rg -i -C 5 \"geo: (CN|JP|KR|DE|EU|BR|IN|SEA|UAE|KSA)\" data/domains/ | head -n 90",
        "rg -i -C 5 \"waitlist|subscription|churn\" data/domains/sales.yaml | head -n 80",
        "head -n 90 data/domains/defi_web3_smart_contracts.yaml",
        "",
        "# 3. Read a single Experience Tree stage directly in native YAML",
        "rg -A 60 \"stage: 05_pricing_packaging\" trees/sales.yaml",
        "",
        "# 4. Optional structured slicing with yq (top 12 Diamond S3 walls only)",
        "yq '.walls | map(select(.surprisal == 3 and .proof_mode == \"code_provable\")) | .[:12]' data/domains/cryptography_math_protocols.yaml",
        "```",
        "",
        "Drop [`skill/SKILL.md`](skill/SKILL.md) into your agent's skills directory (`.claude/skills/`, `.agents/skills/`, or Cursor) for automatic **Three-Layer Epistemic Rule** + **Draft → Hybrid Prosecutor → Repair** enforcement.",
        "",
        f"## All {len(domain_docs)} Domain YAML Files ({len(PILLARS)} Pillars)",
        "",
        "| Pillar | Slug | Domains | Walls | Code-Provable | Informal-Only | Diamond S3 | Scope |",
        "| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |",
    ]
    for pm in manifest_pillars:
        p_pct = round(100.0 * pm["code_provable"] / max(pm["count"], 1), 1)
        readme.append(
            f"| **{pm['title']}** | `{pm['slug']}` | {len(pm['domains'])} | **{pm['count']:,}** | {pm['code_provable']:,} ({p_pct}%) | {pm['informal_only']:,} | {pm['diamond_s3']:,} | {pm['desc']} |"
        )
    readme.append("")
    for pm in manifest_pillars:
        readme.append("<details>")
        readme.append(
            f"<summary><strong>{pm['title']}</strong> — {len(pm['domains'])} domains · {pm['count']:,} walls ({pm['code_provable']:,} code-provable · {pm['informal_only']:,} informal · {pm['diamond_s3']:,} Diamond S3)</summary>"
        )
        readme.append("")
        readme.append("| Domain | YAML File | Walls | Code-Provable | Informal-Only | Diamond S3 | Focus |")
        readme.append("| --- | --- | ---: | ---: | ---: | ---: | --- |")
        for de in pm["domains"]:
            readme.append(
                f"| **{de['title']}** | [`{de['domain']}.yaml`]({de['path']}) | {de['count']} | {de['code_provable']} | {de['informal_only']} | {de['diamond_s3']} | {de['focus']} |"
            )
        readme.append("")
        readme.append("</details>")
        readme.append("")

    readme += [
        "## Repository Layout (Pure YAML Data Only)",
        "",
        "```text",
        "negative-space/",
        "├── data/",
        f"│   ├── domains/*.yaml       # {len(domain_docs)} canonical domain YAML files ({total:,} primary-blood walls, Diamond S3 sorted first)",
        f"│   ├── oracles.yaml         # {oracle_count:,} offloaded static-analyzer rules grouped by {oracle_tools_count} deterministic CLI tools",
        f"│   ├── roles.yaml           # Exact lookup index of {len(unique_roles)} profession role: tags & {len(unique_geos)} geo: tags",
        "│   └── index.yaml           # Compact always-on map (<170 lines) of every domain, env: kind|hybrid|wicked, tree & count",
        f"├── trees/                   # {len(built_trees)} flagship Experience Trees in native nested YAML (stage -> criterion -> walls[])",
        "├── skill/SKILL.md           # Drop-in pure-YAML agent skill (Three-Layer Epistemic Rule + native rg/yq recipes)",
        "├── scripts/",
        "│   ├── build.py             # Rebuilds data/index.yaml, trees/*.yaml, EPISTEMIC_AUDIT.md, README.md & llms.txt",
        "│   ├── harvest_yt.py        # Batch YouTube practitioner harvester (`yt-dlp` + proxy rotation + dedup)",
        "│   └── verify.py            # Strict CI check (100% YAML syntax via CSafeLoader, schema, epistemic parity, anti-injection)",
        "├── THESIS.md                # Unified thesis: Metrics Tree + Negative Space, Minimal Criterion, AlphaEvolve Gap & QUACQ",
        "├── EPISTEMIC_AUDIT.md       # Full 3-layer epistemic breakdown across 13 harnesses & 85 domains",
        "├── BENCHMARK.md             # Honest blind A/B/C + Paired CRN empirical evaluation",
        "├── SOURCES.md               # Verified open registry of primary-blood failure archives & prior art",
        "└── llms.txt                 # Agent-ready subdomain-indexed map",
        "```",
        "",
        "## Schema (`data/domains/<domain>.yaml`)",
        "",
        "```yaml",
        "domain: cryptography_math_protocols",
        "pillar: 01-computing-and-math",
        "env: kind",
        "title: Cryptographic Protocols, ZK & MPC",
        "walls:",
        "  - id: CRYPTO-041",
        "    subdomain: fiat_shamir_frozen_heart",
        "    tier: S",
        "    surprisal: 3",
        "    scope: spec",
        "    proof_mode: code_provable",
        "    harness: zk_circuit_poc",
        "    stage: 05_zk_circuits_fiat_shamir",
        "    stpa: omitted",
        "    if: Compiling an interactive zero-knowledge proof (Bulletproofs, Plonk, Girault) into a non-interactive proof via Fiat-Shamir.",
        "    cue: Challenge hash call only absorbs prover commitment bytes while public inputs or VK sit outside the transcript helper.",
        "    forbid: NEVER omit public inputs or initial commitment elements from the Fiat-Shamir transcript hash before deriving challenge scalars.",
        "    unless: Protocol runs interactively with a live verifier sending fresh uniform random challenges after receiving all commitments.",
        "    instead: Bind domain separator, circuit VK, all public inputs, and every round commitment sequentially into a structured transcript (e.g., Merlin/Sponge) before squeezing challenges.",
        "    why: A malicious prover can compute challenge values first and forge valid-looking proofs for arbitrary false statements without knowing a witness.",
        "    proof: Trail of Bits Frozen Heart vulnerability disclosure across Bulletproofs, Plonk, and Girault implementations.",
        "    src: https://blog.trailofbits.com/2022/04/13/part-1-coordinated-disclosure-of-vulnerabilities-affecting-girault-bulletproofs-and-plonk/",
        "```",
        "",
        "## Verification & License",
        "",
        "Run `python3 scripts/verify.py` to enforce 100% valid YAML parsing across all 85 domain files, `data/oracles.yaml`, `data/index.yaml`, and `trees/*.yaml`, strict epistemic `proof_mode` / `harness` tagging, sorted surprisal tiers (`S3 -> S2 -> S1`), zero Wikipedia leaks, zero static-oracle leaks, anti-injection Unicode/HTML hygiene, unique IDs, and 100% link parity across `EPISTEMIC_AUDIT.md`, `README.md`, and `llms.txt`. Released under **CC0 1.0 Universal** (public domain).",
    ]
    (ROOT / "README.md").write_text("\n".join(readme) + "\n", encoding="utf-8")

    print(
        f"REBUILT PURE-YAML CORPUS v6.0.0: {total:,} 100% primary-blood walls across {len(domain_docs)} YAML files "
        f"({cp_count:,} code_provable [{cp_pct}%] + {inf_count:,} informal_only [{inf_pct}%] | {s3_count:,} Diamond S3 | "
        f"unless:{with_unless} | instead:{with_instead} | cue:{with_cue} | geo:{with_geo} ({len(unique_geos)}) | role:{with_role} ({len(unique_roles)} roles) | multi:{multi_confirmed}) + "
        f"{oracle_count:,} Layer-0 oracles across {oracle_tools_count} tools + {len(built_trees)} YAML trees ({len(unique_urls):,} unique URLs)"
    )


if __name__ == "__main__":
    main()
