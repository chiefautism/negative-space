#!/usr/bin/env python3
"""
Rebuild all derived artifacts (domains/, data/code_provable.jsonl, data/informal.jsonl,
data/diamond.jsonl, data/manifest.json, EPISTEMIC_AUDIT.md, README.md, llms.txt)
from the single canonical source of truth: data/constraints.jsonl + data/oracle_routes.jsonl.
"""
from __future__ import annotations

import json
import shutil
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DOMAINS_DIR = ROOT / "domains"

# Cumulative purged counts tracked across mining waves
PURGED_OBVIOUS_COUNT = 5697
PURGED_WIKIPEDIA_COUNT = 1392

VALID_PROOF_MODES = ("code_provable", "informal_only")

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

# Maps canonical domain slug -> (pillar_slug, file_slug, title, focus)
DOMAIN_MAP = {
    # 01-computing-and-math (15)
    "math": ("01-computing-and-math", "math", "Mathematics, Statistics & Optimization", "Counterexamples, paradoxes, false-proof obstructions & numerical traps"),
    "programming": ("01-computing-and-math", "programming", "Programming & Distributed Systems", "Outage postmortems, K8s, Postgres Don't-Do-This, FHE & concurrency"),
    "databases_storage_internals": ("01-computing-and-math", "databases-storage", "Database Internals & Storage", "Write skew, RAID write hole, XID wraparound, fsync lies, Raft/Paxos & LSM"),
    "cloud_devops_sre_incidents": ("01-computing-and-math", "cloud-sre", "Cloud Infrastructure & SRE Outages", "CrowdStrike/Fastly/S3 outages, retry storms, blast radius & backpressure"),
    "compilers_pl_formal_verification": ("01-computing-and-math", "compilers-ub", "Compilers, UB & Formal Verification", "Strict aliasing, Rustonomicon UB, memory ordering & SMT/spec loopholes"),
    "gpu_hpc_distributed_ml_infra": ("01-computing-and-math", "gpu-hpc", "GPU Kernels, HPC & ML Infra", "Warp divergence, bank conflicts, NUMA/false sharing & silent data corruption"),
    "security_opsec": ("01-computing-and-math", "security-opsec", "Cybersecurity, AppSec & OpSec", "OWASP hard walls, padding oracles, side-channels, auth/SQLi/SSRF & supply chain"),
    "cryptography_math_protocols": ("01-computing-and-math", "crypto-protocols", "Cryptographic Protocols, ZK & MPC", "Bleichenbacher, CRIME/POODLE/ROBOT, Fiat-Shamir, invalid-curve & RNG bugs"),
    "cyber_social_engineering_fraud": ("01-computing-and-math", "fraud-social-eng", "Social Engineering & Corporate Fraud", "BEC/CEO fraud, Wirecard/Madoff, SIM swaps, homograph attacks & wash trading"),
    "defi_web3_smart_contracts": ("01-computing-and-math", "defi-smart-contracts", "DeFi, Smart Contracts & MEV", "Reentrancy, oracle manipulation, flash-loan exploits, weird ERC-20s & bridges"),
    "ai_ml_data": ("01-computing-and-math", "ai-ml-data", "AI, Machine Learning & Data Science", "Data leakage, reward hacking, benchmark Goodharting, model collapse & drift"),
    "telecommunications_networking_rf": ("01-computing-and-math", "networking-bgp-rf", "Networking, BGP, DNS, TCP & RF", "BGP hijacks, route leaks, bufferbloat, congestion collapse & multipath fading"),
    "semiconductors_vlsi_asic": ("01-computing-and-math", "semiconductors-vlsi", "Semiconductors, VLSI & ASIC Tape-Out", "CDC metastability, hold-time violations, antenna effect, electromigration & yield"),
    "hardware_embedded_firmware": ("01-computing-and-math", "embedded-firmware", "Embedded Systems, RTOS & IoT", "Priority inversion, watchdog/brownout/DMA bugs, wear-leveling & OTA bricking"),
    "open_source_communities_governance": ("01-computing-and-math", "open-source-governance", "Open Source & Platform Governance", "Maintainer burnout, XZ-style social engineering, license wars & bus factor"),

    # 02-engineering-and-physical (23)
    "physics_engineering": ("02-engineering-and-physical", "physics-engineering", "Physics & Hard Engineering", "Aerospace, civil, structural, nuclear, thermal & control-system disasters"),
    "space_aerospace_orbital": ("02-engineering-and-physical", "space-orbital", "Orbital Mechanics & Spacecraft", "Kessler syndrome, Apollo/Soyuz, pogo oscillation, inverted G-switches & optics"),
    "aviation_piloting_atc": ("02-engineering-and-physical", "aviation-piloting", "Piloting, IFR/IMC & ATC", "Spatial disorientation, graveyard spiral, density altitude, icing & mode confusion"),
    "robotics_control_drones": ("02-engineering-and-physical", "robotics-control", "Robotics, Control & Autonomous Vehicles", "Integral windup, gimbal lock, Nyquist instability, Kalman divergence & sim2real"),
    "optics_lasers_photonics": ("02-engineering-and-physical", "optics-lasers", "Optics, Lasers & Photonics", "Invisible IR retinal burns, back-reflection diode kill, fiber fuse & thermal lensing"),
    "energy_hardware_ee": ("02-engineering-and-physical", "electrical-hardware", "Electrical Engineering & Thermal", "Thermal runaway, ESD, latch-up, electromigration, corrosion, fatigue & PCB layout"),
    "energy_grid_oil_renewables": ("02-engineering-and-physical", "power-grids-dams", "Power Grids, Blackouts & Dams", "Duck curve, black-start, frequency collapse & Banqiao/Vajont/Oroville failures"),
    "oil_gas_offshore_pipelines": ("02-engineering-and-physical", "oil-gas-pipelines", "Oil & Gas, Offshore & Pipelines", "Well blowouts, H2S olfactory fatigue, CUI corrosion, water hammer & hydrates"),
    "chemistry_lab_industrial_safety": ("02-engineering-and-physical", "chemistry-process-safety", "Chemistry & Industrial Process Safety", "US CSB explosions, exothermic runaway, dust/BLEVE, pyrophorics & lab fatalities"),
    "metallurgy_welding_machining_cnc": ("02-engineering-and-physical", "metallurgy-cnc", "Metallurgy, Welding & CNC Machining", "Stainless galling, work hardening, sensitization, hydrogen cold cracking & chatter"),
    "mining_geology_tunneling": ("02-engineering-and-physical", "mining-geotech", "Mining, Tailings Dams & Geotech", "Brumadinho/Aberfan, soil liquefaction, firedamp, Lake Peigneur & subsidence"),
    "manufacturing": ("02-engineering-and-physical", "manufacturing-devices", "Manufacturing & Medical Devices", "FDA device recalls, DFM/materials failures, tin whiskers, bullwhip & QA traps"),
    "automotive_mechanics_transport": ("02-engineering-and-physical", "automotive-nhtsa", "Automotive Mechanics & NHTSA Recalls", "Live NHTSA federal recalls, brake fade, hydrolock, lift-off oversteer & EVs"),
    "rail_transit_high_speed": ("02-engineering-and-physical", "rail-transit", "Railways, Signaling & Freight", "Sun kink buckling, Lac-Mégantic runaway, hot-box derailments & SPAD"),
    "maritime_naval_shipping": ("02-engineering-and-physical", "maritime-naval", "Naval Architecture & Shipping", "Free surface effect, parametric rolling, bow-door capsizing & Vasa stability"),
    "supply_chain_logistics": ("02-engineering-and-physical", "supply-chain-ops", "Supply Chain & Logistics Operations", "Cascading failures, JIT fragility, human factors, CRM & single points of failure"),
    "supply_procurement_vendor_mgmt": ("02-engineering-and-physical", "procurement-vendors", "Procurement & Vendor Management", "Boeing 787 outsourcing hollowing, vendor lock-in, lowballing & counterfeits"),
    "real_estate_construction": ("02-engineering-and-physical", "real-estate-construction", "Real Estate & Construction", "Structural collapses, defective materials, liens, zoning & leveraged busts"),
    "architecture_acoustics_hvac": ("02-engineering-and-physical", "architecture-hvac", "Building Physics, Acoustics & HVAC", "Thermal bridging, dew-point condensation, Legionella, room modes & fire codes"),
    "urban_planning_transport": ("02-engineering-and-physical", "urban-planning", "Urban Planning & Civic Transit", "Induced demand, Braess/Downs-Thomson paradoxes, bus bunching & megaprojects"),
    "forestry_wildfire_water_resources": ("02-engineering-and-physical", "wildfire-hydrology", "Wildfire, Forestry & Hydrology", "Fire-suppression fuel loads, levee effect, Flint lead chemistry & subsidence"),
    "crisis_emergency_disaster_response": ("02-engineering-and-physical", "crisis-emergency", "Emergency Response & Crowd Physics", "Crowd-crush shockwaves, normalcy bias, flashover/backdraft & grease fires"),
    "real_world_ops_events_venues": ("02-engineering-and-physical", "live-events-venues", "Live Events, Festivals & Venues", "Fyre/Woodstock '99, single-tunnel bottlenecks, stage wind collapses & liability"),

    # 03-business-and-markets (16)
    "business_bankruptcy": ("03-business-and-markets", "bankruptcy-unit-econ", "Business & Chapter 11 Bankruptcies", "SEC Chapter 11 & Item 4.02 restatements, DIP cliffs & scaling deaths"),
    "accounting_audit_forensics_tax": ("03-business-and-markets", "accounting-forensics", "Corporate Accounting & Tax Audits", "WorldCom CapEx fraud, Repo 105, §6672 payroll liability, Wayfair & 1099s"),
    "fundraising_vc_ma": ("03-business-and-markets", "vc-fundraising-ma", "Venture Capital, Boards & M&A", "SAFE dilution, liquidation preferences, bad megamergers, earnouts & deadlocks"),
    "ecommerce_marketplaces_networks": ("03-business-and-markets", "marketplaces-ecommerce", "E-Commerce & Marketplaces", "Disintermediation, cold-start failure, chargeback/return fraud & commingling"),
    "sales": ("03-business-and-markets", "sales-pricing", "Sales, Pricing & Negotiations", "Enterprise deal killers, incentive distortions, freemium traps & ZOPA/BATNA"),
    "marketing": ("03-business-and-markets", "marketing-growth", "Marketing, Branding & Growth", "Rebrand collapses, ad fraud, brand dilution, Osborne/Streisand & attribution"),
    "product_ux_design": ("03-business-and-markets", "product-ux", "Product Design, UX & Human Factors", "Dark patterns, feature creep, mode errors, alarm fatigue & onboarding traps"),
    "hospitality_retail_restaurants": ("03-business-and-markets", "retail-hospitality", "Restaurants, Retail & Franchising", "Franchise cannibalization, loss-leader spirals, LBO debt & bad expansion"),
    "fashion_textiles_apparel_consumer": ("03-business-and-markets", "apparel-cpg", "Apparel, Textiles & Consumer Goods", "Vanity-sizing returns, sole hydrolysis, MOQ cash traps, CPSIA & crocking"),
    "hiring_management": ("03-business-and-markets", "hiring-management", "Hiring, Management & Org Design", "Broken incentives, interview traps, retention killers & org pathologies"),
    "law_contracts": ("03-business-and-markets", "law-contracts", "Law, Contracts & Corporate Governance", "83(b), IP assignment, Revlon duties, veil piercing, non-competes & clauses"),
    "antitrust_ip_patents_licensing": ("03-business-and-markets", "antitrust-ip-patents", "Antitrust, Patents & Trademarks", "Pre-filing disclosure destroying patents, genericide, naked licensing & GPL"),
    "investing_trading": ("03-business-and-markets", "investing-trading", "Investing, Trading & Financial Risk", "Leverage blowups, liquidity cliffs, backtest overfitting, options & wash sales"),
    "insurance_actuarial_underwriting": ("03-business-and-markets", "insurance-actuarial", "Insurance & Actuarial Risk", "Death spirals, correlated catastrophes, LMX/CDS spirals & long-tail liability"),
    "personal_finance_career": ("03-business-and-markets", "personal-finance-freelance", "Personal Finance, Scams & Freelancing", "Predatory debt, scams, scope creep, non-payment & sequence-of-returns"),
    "immigration_global_tax_mobility": ("03-business-and-markets", "immigration-global-tax", "Immigration, Visas & Global Taxes", "Substantial presence, PFIC/FATCA/exit-tax traps, Schengen 90/180 & PE"),

    # 04-strategy-and-institutions (8)
    "economics_macro_policy": ("04-strategy-and-institutions", "macroeconomics-policy", "Macroeconomics & Public Policy", "Price controls, hyperinflation, Dutch disease, Jevons/Peltzman & Lucas critique"),
    "diplomacy_governance_institutions": ("04-strategy-and-institutions", "diplomacy-governance", "Governance, Diplomacy & Institutions", "Emergency-power capture, kleptocracy, sovereign defaults & voting traps"),
    "intelligence_osint_counterintel": ("04-strategy-and-institutions", "intelligence-osint", "Intelligence, OSINT & Counterintel", "Mirror imaging, circular reporting (Curveball), stovepiping & OTP reuse"),
    "negotiation_game_theory": ("04-strategy-and-institutions", "game-theory-strategy", "Game Theory & Mechanism Design", "Dollar auction, hold-up, adverse selection, moral hazard & brinkmanship"),
    "poker_betting_decision_under_risk": ("04-strategy-and-institutions", "poker-decision-risk", "Poker, Betting & Tail Risk", "Tilt, Martingale ruin, reverse implied odds, non-ergodicity & resulting"),
    "chess_esports_competitive_strategy": ("04-strategy-and-institutions", "chess-esports", "Chess, Esports & Competitive Play", "Zugzwang, poisoned pawns, back-rank blunders, hope chess & power creep"),
    "military_geopolitics": ("04-strategy-and-institutions", "military-geopolitics", "Military Strategy & History", "Victory disease, mission creep, overextension & historical collapses"),
    "philosophy_epistemology_reasoning": ("04-strategy-and-institutions", "logic-epistemology", "Logic, Epistemology & Reasoning", "Chesterton's fence, map-territory, motte-and-bailey & McNamara fallacy"),

    # 05-media-and-craft (10)
    "public_speaking_persuasion_debate": ("05-media-and-craft", "public-speaking-rhetoric", "Public Speaking & Rhetoric", "Gish gallop, split-attention slides (Tufte), frame adoption & burying the lede"),
    "pr_crisis_journalism_reputation": ("05-media-and-craft", "pr-crisis-reputation", "PR Crises & Reputation Warfare", "Streisand traps, non-apologies, SLAPP backfires & fabrication scandals"),
    "publishing_journalism_academic_research": ("05-media-and-craft", "academic-publishing", "Academic Research & Peer Review", "HARKing, predatory journals, salami slicing, paper mills & replication crises"),
    "gamedev_media_creator": ("05-media-and-craft", "gamedev-film-media", "Game Dev, Film & Virtual Economies", "Netcode cheats, virtual hyperinflation, development hell & box-office flops"),
    "music_audio_production": ("05-media-and-craft", "music-audio", "Music Production & Audio Mastering", "Phase cancellation, comb filtering, loudness war, tinnitus & 360 deals"),
    "photography_film_visual_design": ("05-media-and-craft", "film-photography-viz", "Film, Photography & Data Viz", "180-degree rule, rolling shutter, moiré, metamerism & colorblind charts"),
    "art_writing_craft_creativity": ("05-media-and-craft", "writing-storytelling", "Writing, Storytelling & Craft", "Idiot plots, exposition dumps, flanderization, Chekhov's gun & committees"),
    "archaeology_museums_archival_preservation": ("05-media-and-craft", "archival-preservation", "Archival Decay & Conservation", "Acidic paper, vinegar syndrome, nitrate fire, sticky-shed tape & bit rot"),
    "linguistics_translation_cross_culture": ("05-media-and-craft", "localization-culture", "Localization, Unicode & Culture", "Turkish İ/ı crash, mojibake, RTL/LTR bugs, MM/DD dates & face-loss norms"),
    "philanthropy_nonprofits_effective_aid": ("05-media-and-craft", "philanthropy-aid", "Philanthropy, NGOs & Foreign Aid", "PlayPump, Scared Straight backfire, free-goods market crush & overhead myths"),

    # 06-biology-and-human (13)
    "bio_medicine": ("06-biology-and-human", "clinical-trials-medicine", "Clinical Trials & Medicine", "Terminated Phase 3 trials, FDA drug recalls, surrogate endpoints & biases"),
    "surgery_clinical_diagnostics": ("06-biology-and-human", "surgery-diagnostics", "Surgery, Anesthesia & Diagnostics", "Wrong-site surgery, intrathecal vincristine, malignant hyperthermia & sepsis"),
    "dentistry_ophthalmology_derm": ("06-biology-and-human", "dental-ophth-derm", "Dentistry, Ophthalmology & Derm", "Bisphosphonate jaw necrosis, tap-water lens keratitis & steroid withdrawal"),
    "pharma_wetlab_bioprocessing": ("06-biology-and-human", "pharma-wetlab", "Pharma Manufacturing & Wet-Lab", "Ritonavir polymorphism, HeLa/Mycoplasma contamination, GMP & cold chain"),
    "veterinary_animal_husbandry": ("06-biology-and-human", "veterinary-livestock", "Veterinary, Pets & Livestock", "Xylitol dog lethality, lilies/permethrin in cats, bloat/GDV & biosecurity"),
    "nutrition_metabolism_longevity": ("06-biology-and-human", "nutrition-metabolism", "Nutrition & Drug Interactions", "Refeeding syndrome, grapefruit CYP3A4 toxicity & lethal withdrawals"),
    "agriculture_food_ecology": ("06-biology-and-human", "food-agriculture-ecology", "Food Safety, Agriculture & Ecology", "Monoculture collapse, FDA food recalls, botulism & invasive species"),
    "travel_survival_expeditions": ("06-biology-and-human", "survival-expeditions", "Survival & Extreme Environments", "Summit fever, HACE/HAPE, avalanche heuristics, hypothermia & rip currents"),
    "sports_athletics_biomechanics": ("06-biology-and-human", "sports-biomechanics", "Sports Science & Biomechanics", "ACL/Achilles rupture mechanics, RED-S, second-impact concussion & cutting"),
    "mental_health_burnout_habits": ("06-biology-and-human", "burnout-habits", "Burnout, Addiction & Habits", "Allostatic load, variable-ratio loops, hyperbolic discounting & rumination"),
    "education_performance": ("06-biology-and-human", "learning-cognition", "Learning, Academia & Cognition", "Munger misjudgment biases, sleep debt, Dunning-Kruger & planning fallacy"),
    "parenting_pedagogy_child_dev": ("06-biology-and-human", "parenting-pedagogy", "Parenting & Child Development", "Whole-language failures, learned helplessness, fixed-mindset praise & SIDS"),
    "dating_social": ("06-biology-and-human", "dating-social", "Social Dynamics, Dating & Relations", "Attraction/trust killers, Gottman/reactance/limerence/attachment & calibration"),
}


def main() -> None:
    jsonl_path = DATA / "constraints.jsonl"
    oracle_path = DATA / "oracle_routes.jsonl"
    rows = [json.loads(line) for line in jsonl_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    oracles = [json.loads(line) for line in oracle_path.read_text(encoding="utf-8").splitlines() if line.strip()] if oracle_path.exists() else []

    enriched = []
    by_pillar: dict[str, list[dict]] = defaultdict(list)
    by_domain: dict[str, list[dict]] = defaultdict(list)
    tiers = defaultdict(int)
    kinds = defaultdict(int)
    surprisals = defaultdict(int)
    scopes = defaultdict(int)
    vers = defaultdict(int)
    proof_modes = defaultdict(int)
    harnesses = defaultdict(int)

    for r in rows:
        dom = r["domain"]
        if dom not in DOMAIN_MAP:
            raise SystemExit(f"Unmapped domain: {dom}")
        pillar_slug = DOMAIN_MAP[dom][0]
        src_url = r["source_url"]
        src_kind = "encyclopedia" if "wikipedia.org" in src_url.lower() else "primary_blood"
        pm = r.get("proof_mode", "informal_only")
        if pm not in VALID_PROOF_MODES:
            raise SystemExit(f"Invalid proof_mode on {r['id']}: {pm}")
        ph = r.get("proof_harness", "") if pm == "code_provable" else ""
        if pm == "code_provable" and ph not in VALID_HARNESS_SET:
            raise SystemExit(f"Invalid proof_harness on {r['id']}: {ph}")
        ver = r.get("verifiability", "partial_sim" if pm == "code_provable" else "non_formal")
        surp = int(r.get("surprisal", 2))
        sc = r.get("scope", "spec")
        rec = {
            "id": r["id"],
            "pillar": pillar_slug,
            "domain": dom,
            "subdomain": r["subdomain"],
            "signal_tier": r["signal_tier"],
            "source_kind": src_kind,
            "verifiability": ver,
            "proof_mode": pm,
            "proof_harness": ph,
            "surprisal": surp,
            "scope": sc,
            "dont": r["dont"],
            "when": r["when"],
            "why_it_breaks": r["why_it_breaks"],
            "proof": r["proof"],
            "source_url": src_url,
        }
        enriched.append(rec)
        by_pillar[pillar_slug].append(rec)
        by_domain[dom].append(rec)
        tiers[rec["signal_tier"]] += 1
        kinds[src_kind] += 1
        surprisals[surp] += 1
        scopes[sc] += 1
        vers[ver] += 1
        proof_modes[pm] += 1
        if ph:
            harnesses[ph] += 1

    with jsonl_path.open("w", encoding="utf-8") as f:
        for rec in enriched:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")

    # Emit compact agent-first JSONL splits
    diamonds = sorted(
        [r for r in enriched if r["surprisal"] >= 3],
        key=lambda x: (x["pillar"], x["domain"], x["id"]),
    )
    code_provable_rows = sorted(
        [r for r in enriched if r["proof_mode"] == "code_provable"],
        key=lambda x: (x["proof_harness"], x["domain"], x["id"]),
    )
    informal_rows = sorted(
        [r for r in enriched if r["proof_mode"] == "informal_only"],
        key=lambda x: (x["pillar"], x["domain"], x["id"]),
    )

    (DATA / "diamond.jsonl").write_text(
        "\n".join(json.dumps(r, ensure_ascii=False) for r in diamonds) + "\n",
        encoding="utf-8",
    )
    (DATA / "code_provable.jsonl").write_text(
        "\n".join(json.dumps(r, ensure_ascii=False) for r in code_provable_rows) + "\n",
        encoding="utf-8",
    )
    (DATA / "informal.jsonl").write_text(
        "\n".join(json.dumps(r, ensure_ascii=False) for r in informal_rows) + "\n",
        encoding="utf-8",
    )

    if DOMAINS_DIR.exists():
        shutil.rmtree(DOMAINS_DIR)
    DOMAINS_DIR.mkdir(parents=True, exist_ok=True)

    manifest_pillars = []
    domain_audit_rows = []

    for p_slug, p_title, p_desc in PILLARS:
        p_dir = DOMAINS_DIR / p_slug
        p_dir.mkdir(parents=True, exist_ok=True)

        p_domains = [
            (dom, f_slug, title, focus)
            for dom, (ps, f_slug, title, focus) in DOMAIN_MAP.items()
            if ps == p_slug
        ]
        p_items = by_pillar[p_slug]
        p_s3 = sum(1 for x in p_items if x["surprisal"] >= 3)
        p_cp = sum(1 for x in p_items if x["proof_mode"] == "code_provable")
        p_inf = len(p_items) - p_cp
        p_cp_pct = round(100.0 * p_cp / max(len(p_items), 1), 1)
        p_readme = [
            f"# {p_title}",
            "",
            f"> {p_desc}",
            "",
            f"**{len(p_items):,} distilled walls** (`{p_cp:,}` code-provable [{p_cp_pct}%] · `{p_inf:,}` informal-only · `{p_s3:,}` Diamond S3) across **{len(p_domains)} domains** · [← Back to Root](../../README.md)",
            "",
            "| Domain | File | Walls | Code-Provable | Informal-Only | Diamond S3 | Focus |",
            "| --- | --- | ---: | ---: | ---: | ---: | --- |",
        ]
        dom_entries = []
        for dom, f_slug, title, focus in p_domains:
            items = by_domain[dom]
            d_s3 = sum(1 for x in items if x["surprisal"] >= 3)
            d_cp = sum(1 for x in items if x["proof_mode"] == "code_provable")
            d_inf = len(items) - d_cp
            d_cp_pct = round(100.0 * d_cp / max(len(items), 1), 1)
            rel_file = f"{f_slug}.md"
            p_readme.append(
                f"| **{title}** | [`{rel_file}`]({rel_file}) | **{len(items)}** | {d_cp} ({d_cp_pct}%) | {d_inf} | {d_s3} | {focus} |"
            )
            top_h = Counter(x["proof_harness"] for x in items if x["proof_mode"] == "code_provable").most_common(2)
            top_h_str = ", ".join(f"`{h}` ({c})" for h, c in top_h) if top_h else "—"
            domain_audit_rows.append({
                "domain": dom,
                "title": title,
                "path": f"domains/{p_slug}/{rel_file}",
                "total": len(items),
                "code_provable": d_cp,
                "code_provable_pct": d_cp_pct,
                "informal_only": d_inf,
                "diamond_s3": d_s3,
                "top_harnesses": top_h_str,
            })
            dom_entries.append({
                "domain": dom,
                "path": f"domains/{p_slug}/{rel_file}",
                "title": title,
                "count": len(items),
                "code_provable": d_cp,
                "informal_only": d_inf,
                "diamond_s3": d_s3,
                "focus": focus,
            })

            d_lines = [
                f"# {title} (`{len(items)}` walls · `{d_cp}` code-provable [{d_cp_pct}%] · `{d_inf}` informal-only · `{d_s3}` Diamond S3)",
                "",
                f"> {focus}  ",
                f"> Pillar: [{p_title}](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)",
                "",
            ]
            for tier, tlabel in [
                ("S", "Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents"),
                ("A", "Tier A — Empirical Failure Modes & Postmortems"),
                ("B", "Tier B — Behavioral, Cognitive & Social Mechanics"),
            ]:
                t_items = sorted(
                    [x for x in items if x["signal_tier"] == tier],
                    key=lambda x: (
                        0 if x["surprisal"] >= 3 else 1,
                        0 if x["proof_mode"] == "code_provable" else 1,
                        0 if x["scope"] == "spec" else 1,
                        x["id"],
                    ),
                )
                if not t_items:
                    continue
                d_lines.append(f"## {tlabel} ({len(t_items)})")
                d_lines.append("")
                for x in t_items:
                    s_badge = "DIAMOND-S3" if x["surprisal"] >= 3 else "SCAR-S2"
                    sc_badge = x["scope"].upper()
                    ep_badge = f"CODE-PROVABLE:{x['proof_harness']}" if x["proof_mode"] == "code_provable" else "INFORMAL-ONLY"
                    d_lines.append(f"### `{x['id']}` — {x['subdomain']} (`{s_badge}` · `{sc_badge}` · `{ep_badge}`)")
                    d_lines.append(f"- **DON'T:** {x['dont']}")
                    d_lines.append(f"- **WHEN:** {x['when']}")
                    d_lines.append(f"- **WHY:** {x['why_it_breaks']}")
                    d_lines.append(f"- **PROOF:** {x['proof']} ([source]({x['source_url']}))")
                    d_lines.append("")
            (p_dir / rel_file).write_text("\n".join(d_lines), encoding="utf-8")

        (p_dir / "README.md").write_text("\n".join(p_readme) + "\n", encoding="utf-8")
        manifest_pillars.append({
            "slug": p_slug,
            "title": p_title,
            "count": len(p_items),
            "code_provable": p_cp,
            "informal_only": p_inf,
            "diamond_s3": p_s3,
            "domains": dom_entries,
        })

    unique_urls = len({r["source_url"] for r in enriched})
    pb_count = kinds["primary_blood"]
    enc_count = kinds["encyclopedia"]
    pb_pct = round(100.0 * pb_count / max(len(enriched), 1), 1)
    s3_count = surprisals[3]
    spec_count = scopes["spec"]
    cp_count = proof_modes["code_provable"]
    inf_count = proof_modes["informal_only"]
    cp_pct = round(100.0 * cp_count / max(len(enriched), 1), 1)
    inf_pct = round(100.0 * inf_count / max(len(enriched), 1), 1)
    oracle_tools_counts = Counter(o["oracle_tool"] for o in oracles)
    oracle_tools_count = len(oracle_tools_counts)

    manifest = {
        "schema_version": "3.0.0",
        "total_constraints": len(enriched),
        "primary_blood_count": pb_count,
        "primary_blood_pct": pb_pct,
        "encyclopedia_count": enc_count,
        "epistemic_partition": {
            "code_provable_count": cp_count,
            "code_provable_pct": cp_pct,
            "code_provable_path": "data/code_provable.jsonl",
            "informal_only_count": inf_count,
            "informal_only_pct": inf_pct,
            "informal_only_path": "data/informal.jsonl",
            "by_proof_harness": {h: harnesses[h] for h, *_ in HARNESS_META},
        },
        "diamond_s3_count": s3_count,
        "diamond_path": "data/diamond.jsonl",
        "practitioner_s2_count": surprisals[2],
        "spec_scope_count": spec_count,
        "craft_scope_count": scopes["craft"],
        "verifiability": {"non_formal": vers["non_formal"], "partial_sim": vers["partial_sim"]},
        "oracle_routes_count": len(oracles),
        "oracle_tools_count": oracle_tools_count,
        "purged_obvious_count": PURGED_OBVIOUS_COUNT,
        "purged_wikipedia_count": PURGED_WIKIPEDIA_COUNT,
        "total_domains": len(DOMAIN_MAP),
        "total_pillars": len(PILLARS),
        "unique_source_urls": unique_urls,
        "tiers": {"S": tiers["S"], "A": tiers["A"], "B": tiers["B"]},
        "pillars": manifest_pillars,
    }
    (DATA / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # Generate EPISTEMIC_AUDIT.md
    code_dom = sorted([d for d in domain_audit_rows if d["code_provable_pct"] >= 60.0], key=lambda x: (-x["code_provable_pct"], -x["total"]))
    hybrid_dom = sorted([d for d in domain_audit_rows if 15.0 <= d["code_provable_pct"] < 60.0], key=lambda x: (-x["code_provable_pct"], -x["total"]))
    informal_dom = sorted([d for d in domain_audit_rows if d["code_provable_pct"] < 15.0], key=lambda x: (-x["informal_only"], x["domain"]))

    ea = [
        "# Epistemic Audit: What Code Can Prove vs. What Must Be Mined From Reality",
        "",
        "> Every single wall in `negative-space` was audited and partitioned across **3 strict epistemic layers** so neither humans nor coding agents waste tokens debating machine-checkable bugs in prose — or fool themselves into thinking a simulator can replace real-world legal, financial, clinical, and organizational postmortems.",
        "",
        "## 1. Three-Layer Epistemic Partition",
        "",
        "| Layer | File | Count | Share | What Lives Here | Right Action |",
        "| :--- | :--- | ---: | ---: | :--- | :--- |",
        f"| **Layer 0 — Static Tool Oracles** | [`data/oracle_routes.jsonl`](data/oracle_routes.jsonl) | **{len(oracles):,}** | — (offloaded) | Off-the-shelf static-analyzer, linter, sanitizer, and proof-checker rules across `{oracle_tools_count}` tools (`slither`, `semgrep`, `squawk`, `shellcheck`, `ubsan`, `tsan`, `miri`, `bandit`, `stockfish`) | **STOP mining these.** Run the free deterministic CLI tool directly. |",
        f"| **Layer 1A — Code-Provable Negative Space** | [`data/code_provable.jsonl`](data/code_provable.jsonl) | **{cp_count:,}** | **{cp_pct}%** | Deep protocol, math, ZK, crypto, physics, VLSI, DB concurrency, distributed consensus, ML eval, and quant-ruin walls that generic linters miss — **but** a targeted script, formal proof, exploit PoC, or physics/Monte-Carlo model can deterministically prove or falsify | **Prove / reproduce in code.** Tagged `proof_mode: \"code_provable\"` + exact `proof_harness`. |",
        f"| **Layer 1B — Irreducible Informal-Only** | [`data/informal.jsonl`](data/informal.jsonl) | **{inf_count:,}** | **{inf_pct}%** | Open-world reality: court rulings & contract clauses, SEC Chapter 11 / LBO dockets, M&A collapses, FDA 483 / clinical / surgical sentinel events, NTSB / NASA / CSB org drift, sales/pricing/board breakups, PR/reputation & human dynamics | **Must be mined from primary texts & postmortems.** No closed-form compiler or simulator exists. |",
        "",
        "## 2. All 13 Executable Proof / Simulation Harnesses (`data/code_provable.jsonl`)",
        "",
        "| `proof_harness` | Label | Walls | Diamond S3 | What You Prove / Falsify | Suggested CLI / Sim Stack (`agent-primitives`) |",
        "| :--- | :--- | ---: | ---: | :--- | :--- |",
    ]
    for h_slug, h_label, h_desc, h_tools in sorted(HARNESS_META, key=lambda x: -harnesses[x[0]]):
        h_s3 = sum(1 for r in code_provable_rows if r["proof_harness"] == h_slug and r["surprisal"] >= 3)
        ea.append(f"| `{h_slug}` | **{h_label}** | **{harnesses[h_slug]:,}** | {h_s3:,} | {h_desc} | {h_tools} |")

    ea += [
        "",
        f"## 3. Domain-by-Domain Epistemic Map (All {len(DOMAIN_MAP)} Domains)",
        "",
        f"### A. Code-Provable Dominant Domains (`>= 60% code_provable` — {len(code_dom)} domains)",
        "In these domains, build formal models, exploit PoCs, fuzzers, SMT checks, or physics/circuit simulators first; prose scars tell you *which subtle invariants to test*.",
        "",
        "| Domain | Total | Code-Provable | Informal-Only | Diamond S3 | Dominant Harnesses |",
        "| :--- | ---: | ---: | ---: | ---: | :--- |",
    ]
    for d in code_dom:
        ea.append(f"| [{d['title']}]({d['path']}) | {d['total']} | **{d['code_provable']} ({d['code_provable_pct']}%)** | {d['informal_only']} | {d['diamond_s3']} | {d['top_harnesses']} |")

    ea += [
        "",
        f"### B. Hybrid Domains (`15%–59% code_provable` — {len(hybrid_dom)} domains)",
        "Physical/mathematical/protocol mechanisms are code-provable (`code_provable`), while regulatory, maintenance, human-factors, and operational drift live in `informal_only`.",
        "",
        "| Domain | Total | Code-Provable | Informal-Only | Diamond S3 | Dominant Harnesses |",
        "| :--- | ---: | ---: | ---: | ---: | :--- |",
    ]
    for d in hybrid_dom:
        ea.append(f"| [{d['title']}]({d['path']}) | {d['total']} | **{d['code_provable']} ({d['code_provable_pct']}%)** | {d['informal_only']} | {d['diamond_s3']} | {d['top_harnesses']} |")

    ea += [
        "",
        f"### C. Irreducible Informal-Only Domains (`< 15% code_provable` — {len(informal_dom)} domains)",
        "No compiler, theorem prover, or closed-form simulator captures these failure modes. Mining primary-blood postmortems, court dockets, filings, and practitioner autopsies is the **only** way to map this negative space.",
        "",
        "| Domain | Total | Code-Provable | Informal-Only | Diamond S3 | Dominant Harnesses |",
        "| :--- | ---: | ---: | ---: | ---: | :--- |",
    ]
    for d in informal_dom:
        ea.append(f"| [{d['title']}]({d['path']}) | {d['total']} | {d['code_provable']} ({d['code_provable_pct']}%) | **{d['informal_only']}** | {d['diamond_s3']} | {d['top_harnesses']} |")

    ea += [
        "",
        f"## 4. Layer 0 Static Tool Oracle Registry (`data/oracle_routes.jsonl` — {len(oracles):,} offloaded rules across {oracle_tools_count} tools)",
        "",
        "| CLI Tool | Offloaded Rules |",
        "| :--- | ---: |",
    ]
    for tool, cnt in oracle_tools_counts.most_common():
        ea.append(f"| `{tool}` | {cnt} |")

    (ROOT / "EPISTEMIC_AUDIT.md").write_text("\n".join(ea) + "\n", encoding="utf-8")

    llms = [
        "# negative-space",
        "",
        f"> {len(enriched):,} epistemically partitioned, 100% primary-blood negative constraints (0% Wikipedia; {cp_count:,} code-provable across 13 executable harnesses + {inf_count:,} irreducible informal-only postmortems; {s3_count:,} counter-intuitive Diamond S3; {PURGED_OBVIOUS_COUNT:,} obvious filler & {PURGED_WIKIPEDIA_COUNT:,} Wikipedia rows purged) + {len(oracles):,} offloaded static CLI oracle routes across {oracle_tools_count} tools, spanning {len(DOMAIN_MAP)} domains in {len(PILLARS)} pillars.",
        "",
        "## Agent-First Entry Points (Flat JSONL Built for `rg`, `duckdb` & `jq` — No Embeddings, No MCP Overhead)",
        f"- [data/diamond.jsonl](data/diamond.jsonl): Compact counter-intuitive concentrate ({len(diamonds):,} Diamond S3 walls only — fastest first scan)",
        f"- [data/code_provable.jsonl](data/code_provable.jsonl): {len(code_provable_rows):,} code-provable negative-space walls tagged with exact `proof_harness` (build/run PoC, Lean 4/Z3/ProVerif proof, TLA+/SQL repro, FEA/SPICE/Monte-Carlo model)",
        f"- [data/informal.jsonl](data/informal.jsonl): {len(informal_rows):,} irreducible informal-only real-world postmortem/court/SEC/FDA/NTSB/org walls (cannot be proven by code)",
        f"- [data/constraints.jsonl](data/constraints.jsonl): Complete unified 100% primary-blood corpus ({len(enriched):,} walls, `surprisal >= 2`)",
        f"- [data/oracle_routes.jsonl](data/oracle_routes.jsonl): {len(oracles):,} offloaded static-analyzer rules routed to {oracle_tools_count} deterministic CLI verifiers (`slither`, `semgrep`, `squawk`, `shellcheck`, `ubsan`, `tsan`, `miri`, `bandit`, `stockfish`)",
        "- [THESIS.md](THESIS.md): Full thesis (Metrics Tree + Negative Space, Minimal Criterion for metric-free domains, AlphaEvolve Gap, Active Constraint Acquisition & TRIZ separation)",
        "- [trees/README.md](trees/README.md): 4 flagship Domain Experience Trees (`sales`, `fundraising_vc_ma`, `cryptography_math_protocols`, `dating_social`) hanging real walls onto decision/metrics backbones + STPA tags",
        "- [EPISTEMIC_AUDIT.md](EPISTEMIC_AUDIT.md): Full 3-layer epistemic audit (13 harnesses + 85-domain code-provable vs informal-only breakdown)",
        "- [data/manifest.json](data/manifest.json): Domain taxonomy, epistemic split & Diamond S3 stats",
        "- [BENCHMARK.md](BENCHMARK.md): Blind A/B/C + Paired CRN empirical evaluation (falsifying naive Cage-First, validating Draft -> Hybrid Prosecutor -> Repair)",
        "- [SOURCES.md](SOURCES.md): Curated open registry of primary-blood failure archives & prior art",
        "- [skill/SKILL.md](skill/SKILL.md): Drop-in Agent Skill for Claude Code / Codex / Antigravity",
        "- [src/negspace/cli.py](src/negspace/cli.py): Zero-dependency SQLite FTS5 CLI (`negspace cage | loop | elicit | oracles | search | add --local | export | stats`)",
        "",
        "## Pillars, Domains & Top Failure Subdomains",
    ]
    for pm in manifest_pillars:
        llms.append(
            f"\n### {pm['title']} ({pm['count']:,} walls · {pm['code_provable']:,} code-provable · {pm['informal_only']:,} informal · {pm['diamond_s3']:,} Diamond S3)"
        )
        for de in pm["domains"]:
            d_rows = by_domain[de["domain"]]
            seen_subs: list[str] = []
            for r in sorted(d_rows, key=lambda x: (0 if x["surprisal"] >= 3 else 1, x["id"])):
                sub = r["subdomain"]
                if sub not in seen_subs:
                    seen_subs.append(sub)
                if len(seen_subs) >= 8:
                    break
            sub_str = ", ".join(seen_subs)
            llms.append(
                f"- [{de['title']} ({de['count']} | CP:{de['code_provable']} | INF:{de['informal_only']} | S3:{de['diamond_s3']})]({de['path']}): {de['focus']} — *top traps:* `{sub_str}`"
            )
    (ROOT / "llms.txt").write_text("\n".join(llms) + "\n", encoding="utf-8")

    readme = [
        "# negative-space",
        "",
        "> **Experience = Compiled Negative Space** — with a **Metrics Tree** where a metric exists (Constrained Breakthrough Optimization), or **Minimal Criterion + Free Exploration** where no metric exists (taste, dating, art, life).  ",
        "> Read the full **[`THESIS.md`](THESIS.md)** · **[`EPISTEMIC_AUDIT.md`](EPISTEMIC_AUDIT.md)** · **[`trees/`](trees/README.md)** · Companion to [`chiefautism/agent-primitives`](https://github.com/chiefautism/agent-primitives)",
        "",
        f"**`{len(enriched):,}`** distilled walls (**`100%` primary blood · `0%` Wikipedia**) strictly partitioned into **`{cp_count:,}` code-provable (`{cp_pct}%`, [`data/code_provable.jsonl`](data/code_provable.jsonl))** + **`{inf_count:,}` irreducible informal-only (`{inf_pct}%`, [`data/informal.jsonl`](data/informal.jsonl))** · **`{s3_count:,}` Diamond S3** ([`data/diamond.jsonl`](data/diamond.jsonl)) · **`{len(oracles):,}`** offloaded static CLI oracle routes (**`{oracle_tools_count}`** tools) · **`{PURGED_OBVIOUS_COUNT:,}`** obvious & **`{PURGED_WIKIPEDIA_COUNT:,}`** Wikipedia walls purged · **`{len(DOMAIN_MAP)}`** domains · **`{unique_urls:,}`** verified source URLs · **zero dependencies**.",
        "",
        "---",
        "",
        "## Three-Layer Epistemic Architecture ([Full Audit → `EPISTEMIC_AUDIT.md`](EPISTEMIC_AUDIT.md))",
        "",
        "Every single failure mode in the corpus is classified by **whether code can prove it** — so agents never waste tokens debating linter rules in prose, prove code-provable invariants with executable harnesses, and use mined text exclusively for irreducible real-world blood:",
        "",
        "| Layer | Dataset | Count | What Breaks | Right Primitive |",
        "| :--- | :--- | ---: | :--- | :--- |",
        f"| **Layer 0 — Static Tool Oracles** | [`data/oracle_routes.jsonl`](data/oracle_routes.jsonl) | **`{len(oracles):,}`** | Off-the-shelf static-analyzer bugs (SQLi, reentrancy, shell word-splitting, Postgres lock lint, UB sanitizers, chess tactics) | **Never mine or debate in prose.** Run deterministic CLI tools (`slither`, `squawk`, `shellcheck`, `tsan`, `ubsan`, `miri`, `semgrep`, `bandit`, `stockfish`) from [`agent-primitives`](https://github.com/chiefautism/agent-primitives). |",
        f"| **Layer 1A — Code-Provable Negative Space** | [`data/code_provable.jsonl`](data/code_provable.jsonl) | **`{cp_count:,}` (`{cp_pct}%`)** | Deep protocol, math, ZK circuit, crypto attack, TLA+/DST consensus, SQL concurrency, SPICE/VLSI, FEA/physics, ML eval & quant-ruin traps missed by linters | **Tagged `proof_mode: \"code_provable\"` + exact `proof_harness`** (13 harnesses). Agents write and execute a minimal PoC, Lean 4 / Z3 / ProVerif proof, or physics/Monte-Carlo sim. |",
        f"| **Layer 1B — Irreducible Informal-Only** | [`data/informal.jsonl`](data/informal.jsonl) | **`{inf_count:,}` (`{inf_pct}%`)** | Court rulings & contract clauses, SEC Ch.11/LBO bankruptcies, M&A collapses, FDA 483 / clinical / surgical sentinel events, NTSB/NASA/CSB org drift, sales/pricing/board & human dynamics | **No compiler exists.** Tagged `proof_mode: \"informal_only\"`. Mine primary postmortems and run **Draft → Hybrid Prosecutor → Repair** + `.negspace/local.jsonl` CEGIS memory. |",
        "",
        "## Flagship Domain Experience Trees ([Browse `trees/` →](trees/README.md))",
        "",
        "Instead of flat piles of disconnected `DON'T` rows, flagship domains are also organized into **Experience Trees** hanging every verified wall directly onto its decision/metrics backbone + STPA failure mode (`OMITTED` / `WRONG-REGIME` / `BAD-TIMING` / `OVERDONE`), covering both **Regime A (Metric Exists)** and **Regime B (No Scalar Metric / Minimal Criterion)**:",
        "",
        "- [**B2B Sales, Pricing & Revenue Architecture**](trees/sales.md) — 8-stage Winning-by-Design Bowtie + David Skok SaaS Unit Economics",
        "- [**Venture Capital, Cap Tables, Governance & M&A**](trees/fundraising_vc_ma.md) — 6-stage Startup Capital & M&A Lifecycle",
        "- [**Cryptographic Protocols, ZK Circuits, FHE & Impl**](trees/cryptography_math_protocols.md) — 7-layer Code-Provable Crypto Engineering Stack",
        "- [**Social Dynamics, Attraction, Trust & Calibration**](trees/dating_social.md) — 6-stage Metric-Free Minimal Criterion / Gottman & Calibration Tree",
        "",
        "## Empirical Benchmark ([Full Report → `BENCHMARK.md`](BENCHMARK.md))",
        "",
        "We ran two strictly blind (`pro`-judged, anonymized X/Y/Z, stripped wall IDs) benchmarks across 10 hard non-formalizable design tasks:",
        "",
        "- **Experiment 1 falsified Naive \"Cage-First\" prompting (`0/10` wins, `16.5/40` vs Vanilla `21.3/40` vs Self-Critique `32.0/40`):** dumping 10 narrow walls *before* drafting induces **Cage Tunnel Vision** (chasing niche walls while dropping baseline architecture) and **Bounded Prosecutor Blindness** (`0 violations` in 9/10 tasks).",
        "- **Experiment 2 (Paired CRN, identical Turn-1 draft, equal 3-call compute & ~685-word budget) validated `Draft → Hybrid Negative-Space Prosecutor → Repair`:** recovered **`+9.7 pts` (`16.5 → 26.2`)**, crushed Vanilla (`26.2` vs `21.3`), tied full open Self-Critique **`5–5`** (`26.2` vs `26.4`), **beat Self-Critique on Coherence (`6.3` vs `5.8`) and Deployability (`6.1` vs `5.9`)**, and won by **`+10` / `+5` / `+5`** in high-scar regulatory/financial/pharma regimes (SEC Turnaround, Pharma GMP, Cross-Border Tax/Equity).",
        "- `negspace loop` and [`skill/SKILL.md`](skill/SKILL.md) implement this proven **Draft → Hybrid Prosecutor → Repair** workflow by default.",
        "",
        "## Quickstart (Direct `rg` / `duckdb` + Zero-Dependency SQLite FTS5 CLI)",
        "",
        "No embeddings, no vector DBs, no MCP server bloat — flat JSONL slices plus a stdlib SQLite FTS5 CLI (`<15 ms` warm queries):",
        "",
        "```bash",
        "git clone https://github.com/chiefautism/negative-space.git && cd negative-space",
        "pip install -e .   # optional (or run `PYTHONPATH=src python3 -m negspace`)",
        "",
        "# 0. Direct agent bash / rg / duckdb queries over exact epistemic slices",
        "rg -i \"fiat-shamir|ckks|halo2|disintermediation|fsync\" data/diamond.jsonl",
        "duckdb -c \"SELECT proof_harness, count(*) FROM 'data/code_provable.jsonl' GROUP BY 1 ORDER BY 2 DESC;\"",
        "duckdb -c \"SELECT id, domain, dont FROM 'data/informal.jsonl' WHERE surprisal = 3 AND domain = 'law_contracts' LIMIT 15;\"",
        "",
        "# 1. Compile a Constraint Cage filtered by epistemic layer (code-provable vs informal-only)",
        "negspace cage \"ZK circuit Fiat-Shamir transcript under-constrained witness\" --proof-mode code_provable --top 8",
        "negspace cage \"B2B enterprise SaaS pricing, M&A earnout, and cross-border PE tax\" --proof-mode informal_only --scope spec --top 8",
        "negspace cage \"Solidity staking vault division rounding and Postgres migration locking\" --top 8",
        "",
        "# 2. Generate the proven 3-step Draft -> Hybrid Negative-Space Prosecutor -> Repair pack",
        "negspace loop \"Design a cloud encrypted medical ML inference API\" --scope spec --top 8 --mode prompt",
        "negspace loop \"Design a distressed hardware turnaround bridge\" --proof-mode informal_only --scope spec --top 8 --mode claude",
        "",
        "# 2b. Active Constraint Acquisition (QUACQ) + Goldratt/TRIZ breakthrough interrogation pack",
        "negspace elicit \"Optimize B2B SaaS pricing from $50k to $500k ACV\" --metric \"Net New ARR & NRR\" --domain sales",
        "negspace elicit \"First-date pacing and attraction calibration\" --no-metric --domain dating_social",
        "",
        "# 3. Query offloaded Layer 0 CLI oracle routes directly",
        "negspace oracles",
        "negspace oracles \"Rust unsafe pointer aliasing and shell word splitting\"",
        "",
        "# 4. Project-local CEGIS memory: record an incident your repo hit so agents never repeat it",
        "negspace add --local --domain programming --subdomain cache_stampede --tier S --surprisal 3 \\",
        "  --proof-mode code_provable --harness tla_dst_chaos \\",
        "  --dont \"...\" --when \"...\" --why \"...\" --proof \"...\" --source-url \"local://postmortem-42\"",
        "```",
        "",
        "Drop [`skill/SKILL.md`](skill/SKILL.md) into your agent's skills directory for automatic **Three-Layer Epistemic Rule** enforcement.",
        "",
        f"## Browse All {len(DOMAIN_MAP)} Domains ({len(PILLARS)} Pillars)",
        "",
        "| Pillar | Directory | Domains | Walls | Code-Provable | Informal-Only | Diamond S3 | Scope |",
        "| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |",
    ]
    for pm, (_, _, p_desc) in zip(manifest_pillars, PILLARS):
        p_pct = round(100.0 * pm["code_provable"] / max(pm["count"], 1), 1)
        readme.append(
            f"| **{pm['title']}** | [`domains/{pm['slug']}/`](domains/{pm['slug']}/README.md) | {len(pm['domains'])} | **{pm['count']:,}** | {pm['code_provable']:,} ({p_pct}%) | {pm['informal_only']:,} | {pm['diamond_s3']:,} | {p_desc} |"
        )
    readme.append("")
    for pm in manifest_pillars:
        readme.append("<details>")
        readme.append(
            f"<summary><strong>{pm['title']}</strong> — {len(pm['domains'])} domains · {pm['count']:,} walls ({pm['code_provable']:,} code-provable · {pm['informal_only']:,} informal · {pm['diamond_s3']:,} Diamond S3)</summary>"
        )
        readme.append("")
        readme.append("| Domain | Walls | Code-Provable | Informal-Only | Diamond S3 | Focus |")
        readme.append("| --- | ---: | ---: | ---: | ---: | --- |")
        for de in pm["domains"]:
            readme.append(
                f"| [{de['title']}]({de['path']}) | {de['count']} | {de['code_provable']} | {de['informal_only']} | {de['diamond_s3']} | {de['focus']} |"
            )
        readme.append("")
        readme.append("</details>")
        readme.append("")

    readme += [
        "## Repository Layout",
        "",
        "```text",
        "negative-space/",
        "├── data/",
        f"│   ├── diamond.jsonl        # {len(diamonds):,} counter-intuitive Diamond S3 walls only (agent fast-scan concentrate)",
        f"│   ├── code_provable.jsonl  # {len(code_provable_rows):,} code-provable walls tagged with 13 executable proof harnesses",
        f"│   ├── informal.jsonl       # {len(informal_rows):,} irreducible informal-only postmortem/court/SEC/FDA/org walls",
        f"│   ├── constraints.jsonl    # {len(enriched):,} unified 100% primary-blood corpus (0% Wikipedia, {PURGED_OBVIOUS_COUNT:,} obvious purged)",
        f"│   ├── oracle_routes.jsonl  # {len(oracles):,} offloaded static-analyzer rules routed to {oracle_tools_count} deterministic CLI tools",
        "│   └── manifest.json        # Compact taxonomy, epistemic split & Diamond S3 stats",
        "├── domains/                 # 85 Markdown catalogs grouped into 6 pillars (Diamond S3 + epistemic badges)",
        "├── trees/                   # Flagship Domain Experience Trees (Metrics Tree / Minimal Criterion + STPA tags)",
        "├── src/negspace/            # Zero-dependency SQLite FTS5 engine, oracle router, Active Elicitation & CLI",
        "├── skill/SKILL.md           # Drop-in agent skill (Three-Layer Epistemic Rule + Draft -> Hybrid Prosecutor -> Repair)",
        "├── scripts/",
        "│   ├── build.py             # Rebuilds splits, domains/, EPISTEMIC_AUDIT.md, manifest.json, README.md & llms.txt",
        "│   ├── build_trees.py       # Rebuilds flagship Domain Experience Trees from constraints.jsonl + tree_maps.json",
        "│   ├── harvest_yt.py        # Batch YouTube practitioner harvester (`yt-dlp` + proxy rotation + dedup)",
        "│   └── verify.py            # Strict CI check (schema, epistemic parity, zero obvious/wiki/oracle leaks)",
        "├── THESIS.md                # Unified thesis: Metrics Tree + Negative Space, Minimal Criterion, AlphaEvolve Gap & QUACQ",
        "├── EPISTEMIC_AUDIT.md       # Full 3-layer epistemic breakdown across 13 harnesses & 85 domains",
        "├── BENCHMARK.md             # Honest blind A/B/C + Paired CRN empirical evaluation",
        "├── SOURCES.md               # Verified open registry of primary-blood failure archives & prior art",
        "├── llms.txt                 # Agent-ready subdomain-indexed map",
        "└── pyproject.toml",
        "```",
        "",
        "## Schema (`data/constraints.jsonl`)",
        "",
        "```json",
        "{",
        '  "id": "CRYPTO-041",',
        '  "pillar": "01-computing-and-math",',
        '  "domain": "cryptography_math_protocols",',
        '  "subdomain": "fiat_shamir_frozen_heart",',
        '  "signal_tier": "S",',
        '  "source_kind": "primary_blood",',
        '  "verifiability": "partial_sim",',
        '  "proof_mode": "code_provable",',
        '  "proof_harness": "zk_circuit_poc",',
        '  "surprisal": 3,',
        '  "scope": "spec",',
        '  "dont": "NEVER omit public inputs or initial commitment elements from the Fiat-Shamir transcript hash before deriving challenge scalars.",',
        '  "when": "Compiling an interactive zero-knowledge proof (Bulletproofs, Plonk, Girault) into a non-interactive proof via Fiat-Shamir.",',
        '  "why_it_breaks": "A malicious prover can compute challenge values first and forge valid-looking proofs for arbitrary false statements without knowing a witness.",',
        '  "proof": "Trail of Bits Frozen Heart vulnerability disclosure across Bulletproofs, Plonk, and Girault implementations.",',
        '  "source_url": "https://blog.trailofbits.com/2022/04/13/part-1-coordinated-disclosure-of-vulnerabilities-affecting-girault-bulletproofs-and-plonk/"',
        "}",
        "```",
        "",
        "## Verification & License",
        "",
        "Run `python3 scripts/verify.py` to enforce valid `proof_mode` / `proof_harness` tagging, exact row-count parity across `constraints.jsonl`, `code_provable.jsonl`, `informal.jsonl`, `diamond.jsonl`, and `oracle_routes.jsonl`, zero Captain-Obvious (`surprisal=1`) leaks, zero Wikipedia leaks, zero static-oracle leaks, unique IDs, and 100% link parity across all 85 domain catalogs, `EPISTEMIC_AUDIT.md`, `manifest.json`, `README.md`, and `llms.txt`. Released under **CC0 1.0 Universal** (public domain).",
    ]
    (ROOT / "README.md").write_text("\n".join(readme) + "\n", encoding="utf-8")

    print(
        f"REBUILT v3.0.0 CORPUS: {len(enriched):,} 100% primary-blood walls "
        f"({cp_count:,} code_provable [{cp_pct}%] + {inf_count:,} informal_only [{inf_pct}%] | {s3_count:,} Diamond S3) + "
        f"{len(oracles):,} Layer-0 static oracle routes across {oracle_tools_count} tools ({unique_urls:,} unique URLs)"
    )
    for pm in manifest_pillars:
        print(
            f"  {pm['slug']:30s} : {len(pm['domains']):2d} domains, {pm['count']:4d} walls "
            f"(code_provable: {pm['code_provable']:4d} | informal: {pm['informal_only']:4d} | S3: {pm['diamond_s3']:3d})"
        )


if __name__ == "__main__":
    main()
