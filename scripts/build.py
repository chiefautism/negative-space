#!/usr/bin/env python3
"""
Rebuild all derived artifacts (domains/, data/manifest.json, README.md, llms.txt)
from the single canonical source of truth: data/constraints.jsonl.
"""
from __future__ import annotations

import json
import re
import shutil
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DOMAINS_DIR = ROOT / "domains"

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
    rows = [json.loads(line) for line in jsonl_path.read_text(encoding="utf-8").splitlines() if line.strip()]

    # Attach pillar slug to every record and rewrite canonical data/constraints.jsonl
    enriched = []
    by_pillar: dict[str, list[dict]] = defaultdict(list)
    by_domain: dict[str, list[dict]] = defaultdict(list)
    tiers = defaultdict(int)
    kinds = defaultdict(int)

    for r in rows:
        dom = r["domain"]
        if dom not in DOMAIN_MAP:
            raise SystemExit(f"Unmapped domain: {dom}")
        pillar_slug = DOMAIN_MAP[dom][0]
        src_url = r["source_url"]
        src_kind = "encyclopedia" if "wikipedia.org" in src_url.lower() else "primary_blood"
        rec = {
            "id": r["id"],
            "pillar": pillar_slug,
            "domain": dom,
            "subdomain": r["subdomain"],
            "signal_tier": r["signal_tier"],
            "source_kind": src_kind,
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

    with jsonl_path.open("w", encoding="utf-8") as f:
        for rec in enriched:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")

    # Clean & regenerate domains/ directory cleanly
    if DOMAINS_DIR.exists():
        shutil.rmtree(DOMAINS_DIR)
    DOMAINS_DIR.mkdir(parents=True, exist_ok=True)

    pillar_meta_map = {slug: (title, desc) for slug, title, desc in PILLARS}
    manifest_pillars = []

    for p_slug, p_title, p_desc in PILLARS:
        p_dir = DOMAINS_DIR / p_slug
        p_dir.mkdir(parents=True, exist_ok=True)

        p_domains = [
            (dom, f_slug, title, focus)
            for dom, (ps, f_slug, title, focus) in DOMAIN_MAP.items()
            if ps == p_slug
        ]
        # Write per-pillar README.md
        p_readme = [
            f"# {p_title}",
            "",
            f"> {p_desc}",
            "",
            f"**{len(by_pillar[p_slug]):,} verified constraints** across **{len(p_domains)} domains** · [← Back to Root](../../README.md)",
            "",
            "| Domain | File | Constraints | Focus |",
            "| --- | --- | ---: | --- |",
        ]
        dom_entries = []
        for dom, f_slug, title, focus in p_domains:
            items = by_domain[dom]
            rel_file = f"{f_slug}.md"
            p_readme.append(f"| **{title}** | [`{rel_file}`]({rel_file}) | **{len(items)}** | {focus} |")
            dom_entries.append({
                "domain": dom,
                "path": f"domains/{p_slug}/{rel_file}",
                "title": title,
                "count": len(items),
                "focus": focus,
            })

            # Write clean domain markdown file
            d_lines = [
                f"# {title} (`{len(items)}` constraints)",
                "",
                f"> {focus}  ",
                f"> Pillar: [{p_title}](README.md) · [Root](../../README.md)",
                "",
            ]
            for tier, tlabel in [
                ("S", "Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents"),
                ("A", "Tier A — Empirical Failure Modes & Postmortems"),
                ("B", "Tier B — Behavioral, Cognitive & Social Mechanics"),
            ]:
                # Sort primary_blood ahead of encyclopedia within each tier
                t_items = sorted(
                    [x for x in items if x["signal_tier"] == tier],
                    key=lambda x: (0 if x["source_kind"] == "primary_blood" else 1, x["id"]),
                )
                if not t_items:
                    continue
                d_lines.append(f"## {tlabel} ({len(t_items)})")
                d_lines.append("")
                for x in t_items:
                    badge = "PRIMARY" if x["source_kind"] == "primary_blood" else "ENCYC"
                    d_lines.append(f"### `{x['id']}` — {x['subdomain']} (`{badge}`)")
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
            "count": len(by_pillar[p_slug]),
            "domains": dom_entries,
        })

    unique_urls = len({r["source_url"] for r in enriched})
    pb_count = kinds["primary_blood"]
    enc_count = kinds["encyclopedia"]
    pb_pct = round(100.0 * pb_count / max(len(enriched), 1), 1)

    # Write compact data/manifest.json (~12 KB instead of duplicating JSONL)
    manifest = {
        "total_constraints": len(enriched),
        "primary_blood_count": pb_count,
        "primary_blood_pct": pb_pct,
        "encyclopedia_count": enc_count,
        "total_domains": len(DOMAIN_MAP),
        "total_pillars": len(PILLARS),
        "unique_source_urls": unique_urls,
        "tiers": {"S": tiers["S"], "A": tiers["A"], "B": tiers["B"]},
        "pillars": manifest_pillars,
    }
    (DATA / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # Write crisp llms.txt
    llms = [
        "# negative-space",
        "",
        f"> {len(enriched):,} verified, context-bound negative constraints ({pb_count:,} primary-blood / {pb_pct}% non-Wikipedia) across {len(DOMAIN_MAP)} domains organized into {len(PILLARS)} pillars.",
        "",
        "## Machine-Readable Entry Points",
        "- [data/constraints.jsonl](data/constraints.jsonl): Complete JSONL dataset (one verified constraint per line)",
        "- [data/manifest.json](data/manifest.json): Domain taxonomy, paths, and counts",
        "- [SOURCES.md](SOURCES.md): Verified open registry of 40+ primary-blood failure archives & prior art",
        "- [src/negspace/cli.py](src/negspace/cli.py): Unified CLI (`negspace search`, `negspace cage --primary-only`, `negspace loop`, `negspace add`)",
        "",
        "## Pillars & Domains",
    ]
    for pm in manifest_pillars:
        llms.append(f"\n### {pm['title']} ({pm['count']:,})")
        for de in pm["domains"]:
            llms.append(f"- [{de['title']} ({de['count']})]({de['path']}): {de['focus']}")
    (ROOT / "llms.txt").write_text("\n".join(llms) + "\n", encoding="utf-8")

    # Write razor-sharp, scannable root README.md (6-pillar table + collapsible domain lists, ZERO 85-row wall!)
    readme = [
        "# negative-space",
        "",
        "> **Experience is the entire space of what you could do, minus everything you learned NOT to do.**  ",
        "> Inspired by [*The Constraints Are the Spec*](https://chiefofautism.com/blog/constraints-are-the-spec/) · Companion to [`chiefautism/agent-primitives`](https://github.com/chiefautism/agent-primitives)",
        "",
        f"**`{len(enriched):,}`** verified constraints (**`{pb_count:,}` primary blood · `{pb_pct}%` non-Wikipedia**) · **`{len(DOMAIN_MAP)}`** domains · **`{len(PILLARS)}`** pillars · **`{unique_urls:,}`** unique source URLs · **`Tier S: {tiers['S']:,}`** / **`A: {tiers['A']:,}`** / **`B: {tiers['B']:,}`** · zero dependencies.",
        "",
        "---",
        "",
        "## Why This Exists",
        "",
        "- **Cutting planes beat tips:** Positive advice is poisoned by survivorship bias. A verified failure wall `(DON'T, WHEN, WHY, PROOF)` slices off an entire half-space of doomed solutions at once.",
        "- **Constraints force breakthroughs:** Unconstrained optimization — human or LLM — takes the cheapest shortcut and Goodharts the metric. Lock an optimizer inside real domain walls and the only remaining path is genuine structural novelty.",
        "- **No context-free platitudes:** Every record binds the ban to its exact **regime (`when`)**, **causal failure mechanism (`why_it_breaks`)**, and **grounded receipt (`proof` + verified `source_url`)**.",
        "- **One prompt pass isn't enough:** Models handwave around constraints when prompted once. `negspace loop` runs an iterative **Synthesizer ↔ Adversarial Prosecutor** loop until `violations == []`.",
        "",
        "## Sample Walls (What Signal Density Looks Like)",
        "",
        "- **`DEFI-028` (Tier S · Smart Contracts):** *NEVER assume `ERC20.totalSupply()` stays below `type(uint256).max` inside one tx* — MakerDAO's flash-mint module lets anyone mint up to `uint256.max` DAI within a single transaction. ([weird-erc20](https://github.com/d-xo/weird-erc20))",
        "- **`BIZ-004` (Tier S · Chapter 11):** *DO NOT assume a parent bank holding company's Chapter 11 filing forces closure or operational freeze of its operating subsidiary bank branches* — holding-company insolvency decouples legally from regulated operating subsidiaries. ([SEC 8-K](https://www.sec.gov/Archives/edgar/data/726990/000119312510239975/d8k.htm))",
        "- **`PROG-036` (Tier S · FHE Compilers):** *DO NOT rely on crash monitoring to verify FHE compilers* — bugs silently corrupt encrypted arithmetic while emitting valid-looking ciphertexts (HERTA uncovered 21 bugs across 3 leading FHE frameworks). ([arXiv:2606.22519](http://arxiv.org/abs/2606.22519v1))",
        "- **`SOCIAL-106` (Tier B · Social Calibration):** *DO NOT perform intentional blunders to appear relatable before establishing high competence* — the pratfall effect raises attraction only after high status/competence is proven; beforehand it tanks perception. ([Pratfall effect](https://en.wikipedia.org/wiki/Pratfall_effect))",
        "",
        "## Quickstart",
        "",
        "Zero external dependencies (Python 3.10+ standard library only):",
        "",
        "```bash",
        "git clone https://github.com/chiefautism/negative-space.git && cd negative-space",
        "pip install -e .   # optional: installs the `negspace` CLI (or run `PYTHONPATH=src python3 -m negspace`)",
        "",
        "# Corpus stats & domain index",
        "negspace stats",
        "negspace domains --pillar 03-business-and-markets",
        "",
        "# Search by pillar, domain, hardness tier, or substring",
        "negspace search --domain math --tier S --limit 15",
        "negspace search --domain dating_social --limit 20",
        "negspace search \"Chapter 11\" --limit 10",
        "",
        "# Compile a BM25-ranked Constraint Cage for ANY problem (use --primary-only to exclude Wikipedia)",
        "negspace cage \"B2B SaaS enterprise pricing and SAFE fundraising dilution\" --primary-only --top 15",
        "negspace cage \"PID integral windup Kalman filter firmware OTA\" --primary-only --top 15",
        "",
        "# Generate a Synthesizer + Adversarial Prosecutor prompt pack (or run live via headless `claude` CLI)",
        "negspace loop \"Design a cloud FHE inference service\" --primary-only --top 15 --mode prompt",
        "negspace loop \"Design a B2B hardware HaaS capital structure\" --primary-only --top 15 --mode claude --max-rounds 4",
        "",
        "# CEGIS writeback: commit a newly discovered counterexample/failure wall straight into the corpus",
        "negspace add --domain math --subdomain topology_compactness --tier S --dont \"...\" --when \"...\" --why \"...\" --proof \"...\" --source-url \"https://...\"",
        "",
        "# Direct SQL over the canonical dataset with DuckDB",
        "duckdb -c \"SELECT pillar, count(*) AS walls FROM read_json_auto('data/constraints.jsonl') GROUP BY 1 ORDER BY 1;\"",
        "```",
        "",
        f"## Browse All {len(DOMAIN_MAP)} Domains ({len(PILLARS)} Pillars)",
        "",
        "| Pillar | Directory | Domains | Constraints | Scope |",
        "| --- | --- | ---: | ---: | --- |",
    ]
    for pm, (_, _, p_desc) in zip(manifest_pillars, PILLARS):
        readme.append(
            f"| **{pm['title']}** | [`domains/{pm['slug']}/`](domains/{pm['slug']}/README.md) | {len(pm['domains'])} | **{pm['count']:,}** | {p_desc} |"
        )
    readme.append("")
    for pm in manifest_pillars:
        readme.append(f"<details>")
        readme.append(f"<summary><strong>{pm['title']}</strong> — {len(pm['domains'])} domains · {pm['count']:,} constraints</summary>")
        readme.append("")
        readme.append("| Domain | Constraints | Focus |")
        readme.append("| --- | ---: | --- |")
        for de in pm["domains"]:
            readme.append(f"| [{de['title']}]({de['path']}) | {de['count']} | {de['focus']} |")
        readme.append("")
        readme.append("</details>")
        readme.append("")

    readme += [
        "## Repository Layout",
        "",
        "```text",
        "negative-space/",
        "├── data/",
        f"│   ├── constraints.jsonl   # Canonical machine-readable dataset ({len(enriched):,} records, 1 JSON/line)",
        "│   └── manifest.json       # Lightweight index of pillars, domains, primary-blood share & counts",
        "├── domains/                # 85 Markdown catalogs grouped cleanly into 6 top-level pillars",
        "│   ├── 01-computing-and-math/",
        "│   ├── 02-engineering-and-physical/",
        "│   ├── 03-business-and-markets/",
        "│   ├── 04-strategy-and-institutions/",
        "│   ├── 05-media-and-craft/",
        "│   └── 06-biology-and-human/",
        "├── src/negspace/           # Zero-dependency CLI (`negspace search | cage | loop | add | export | stats | domains`)",
        "├── scripts/",
        "│   ├── build.py            # Regenerates domains/, manifest.json, README.md & llms.txt from JSONL",
        "│   ├── harvest_yt.py       # Batch YouTube practitioner transcript harvester (`yt-dlp` + `--proxy-file` pool + dedup)",
        "│   └── verify.py           # Strict CI integrity check (schema, IDs, URLs, link & count parity)",
        "├── SOURCES.md              # Curated registry of 40+ open primary-blood failure archives & prior art",
        "├── llms.txt                # Agent-ready index",
        "└── pyproject.toml",
        "```",
        "",
        "## Primary Data Sources ([Full Verified Registry → `SOURCES.md`](SOURCES.md))",
        "",
        "- **Formal Proofs & Security Registries:** Lean 4 `mathlib4/Counterexamples`, `pi-base/data` Topology Counterexamples, MITRE CWE XML (CVE-backed software, crypto, compiler & hardware weaknesses), `Cyfrin/audit-checklist` (Solodit), `DeFiHackLabs/DeFi-Hack-Chronicle`, `SmartContractSecurity/SWC-registry`, `d-xo/weird-erc20`, `crytic/not-so-smart-contracts`, OWASP Cheat Sheets, PostgreSQL *Don't Do This* & `sbdchd/squawk`, Rustonomicon UB, C++ FQA, `BashPitfalls`, `wtfpython`/`wtfjs`, `openbmc/docs`, `Quartz/bad-data-guide`, `equinor/ml-pitfalls`, AI Incident Library.",
        "- **Government, Aviation, Rail, Construction & Medical Blood Archives:** Harvard COLD Cases (8M+ U.S. court opinions), CUAD (41 lawyer-annotated contract traps), SEC EDGAR (`8-K` 1.03 Chapter 11 & 4.02 Restatements), NASA ASRS (110k+ pilot confessions), FRA Form 54 Railroad Accidents, NHTSA Automotive Recalls, CPSC SaferProducts Recalls, OSHA Construction Causal Trees (`constructcie`), US CSB & NRC Human Factors Ontology, IBM FailureSensorIQ & FMEA tables, TRIZ 39×39 Contradiction Matrix, Retraction Watch (50k+ retracted papers), FDA MAUDE & FAERS death/interaction reports, ClinicalTrials.gov Terminated Phase 3 trials.",
        "- **Practitioner Trenches:** 30+ StackExchange verticals (MathOverflow, Quant, Chess, Poker, Sound, Photo, Pets, Cooking, Law, Money, Workplace, Outdoors, Expatriates, DIY, Mechanics, Fitness, Psychology, History, Economics, Chemistry, MedicalSciences, Academia, Writing, DevOps, DBA, Space, Electronics), Hacker News war-story dissections, arXiv failure-mode literature, `semanser/awesome-startup-postmortems`, `codyogden/killedbygoogle`, `yamanalab/ec-darkpattern`, and 50+ long-form expert YouTube talks.",
        "",
        "## Schema (`data/constraints.jsonl`)",
        "",
        "```json",
        "{",
        '  "id": "DEFI-028",',
        '  "pillar": "01-computing-and-math",',
        '  "domain": "defi_web3_smart_contracts",',
        '  "subdomain": "erc20_flash_mint",',
        '  "signal_tier": "S",',
        '  "source_kind": "primary_blood",',
        '  "dont": "NEVER assume ERC20.totalSupply() has a realistic upper bound below type(uint256).max during a single transaction.",',
        '  "when": "Reading totalSupply() or performing supply-dependent calculations inside a transaction that can interact with flash-mintable tokens like DAI.",',
        '  "why_it_breaks": "A flash-mintable token allows anyone to mint up to type(uint256).max tokens for the duration of a single transaction as long as they are returned by transaction end.",',
        '  "proof": "DAI supports MakerDAO\'s flash-mint module, allowing flash mints up to max uint256 within one transaction.",',
        '  "source_url": "https://github.com/d-xo/weird-erc20"',
        "}",
        "```",
        "",
        "## Verification & License",
        "",
        "Run `python3 scripts/verify.py` to validate every record, unique ID, URL syntax, domain file, pillar README, `manifest.json`, `README.md`, and `llms.txt`. Released under **CC0 1.0 Universal** (public domain).",
    ]
    (ROOT / "README.md").write_text("\n".join(readme) + "\n", encoding="utf-8")

    print(f"REBUILT CLEAN 6-PILLAR / {len(DOMAIN_MAP)}-DOMAIN CORPUS: {len(enriched):,} constraints ({unique_urls:,} unique URLs)")
    for pm in manifest_pillars:
        print(f"  {pm['slug']:30s} : {len(pm['domains']):2d} domains, {pm['count']:4d} constraints")


if __name__ == "__main__":
    main()
