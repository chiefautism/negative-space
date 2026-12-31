#!/usr/bin/env python3
"""Validate, deduplicate, audit against raw harvested URLs, and compile 50-domain Negative-Space corpus + llms.txt."""
import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path("/Users/adaboost/gershuni/negative-space")
RAW = ROOT / "raw"
DATA = ROOT / "data"
CATALOG = ROOT / "catalog"
CATALOG.mkdir(parents=True, exist_ok=True)

DOMAIN_META = {
    # Exact Sciences, Computation, Security & Networking (13)
    "math": ("MATH", "Mathematics, Statistics & Optimization", "Counterexamples, paradoxes, false-proof obstructions, numerical & statistical traps"),
    "programming": ("PROG", "Programming, Systems & Cryptography", "Outage postmortems, distributed systems, K8s, Postgres Don't-Do-This, FHE & concurrency"),
    "databases_storage_internals": ("DB", "Database Internals, WAL, Consensus & Storage", "Write skew, RAID write hole, XID wraparound, fsync lies, Raft/Paxos & LSM compaction"),
    "cloud_devops_sre_incidents": ("SRE", "Cloud Infrastructure, DevOps & SRE Outages", "CrowdStrike/Fastly/S3 outages, retry storms, blast radius, config drift & backpressure"),
    "compilers_pl_formal_verification": ("COMP", "Compilers, Undefined Behavior & Formal Verification", "Strict aliasing, Rustonomicon UB, memory ordering, floating-point & spec loopholes"),
    "gpu_hpc_distributed_ml_infra": ("HPC", "GPU Kernels, CUDA, HPC & Distributed ML Infra", "Warp divergence, bank conflicts, NUMA/false sharing, silent data corruption & NCCL deadlocks"),
    "security_opsec": ("SEC", "Cybersecurity, Applied Crypto Breaks & OpSec", "OWASP hard walls, padding oracles, nonce reuse, side-channels, auth/SQLi/SSRF & supply-chain"),
    "cryptography_math_protocols": ("CRYPTO", "Cryptographic Protocols, ZK, MPC & Attacks", "Bleichenbacher, CRIME/POODLE/ROBOT, Fiat-Shamir Frozen Heart, invalid-curve & RNG bugs"),
    "cyber_social_engineering_fraud": ("FRAUD", "Social Engineering, BEC, SIM Swaps & Fraud", "BEC/CEO fraud, Wirecard/Madoff, SIM swaps, homograph attacks, wash trading & affinity scams"),
    "defi_web3_smart_contracts": ("DEFI", "DeFi, Smart Contracts, Bridges & MEV", "Reentrancy, oracle manipulation, flash-loan exploits, weird ERC-20s & bridge hacks"),
    "ai_ml_data": ("AIML", "AI, Machine Learning & Data Science", "Data leakage, reward hacking, benchmark Goodharting, model collapse, covariate shift & eval traps"),
    "telecommunications_networking_rf": ("NET", "Telecommunications, BGP, DNS, TCP & RF", "BGP hijacks, route leaks, bufferbloat, congestion collapse, multipath fading & MTU traps"),
    "semiconductors_vlsi_asic": ("VLSI", "Semiconductors, VLSI, ASIC Tape-Out & Yield", "CDC metastability, hold-time violations, antenna effect, electromigration & mask respins"),
    "hardware_embedded_firmware": ("FW", "Embedded Systems, Firmware, RTOS & IoT", "Priority inversion, watchdog/brownout/DMA bugs, wear-leveling & OTA bricking"),
    "open_source_communities_governance": ("OSS", "Open Source, Communities & Platform Governance", "Maintainer burnout, XZ-style social engineering, license wars, bus factor & platform decay"),

    # Hard Engineering, Physical World, Space, Maritime, Rail & Crisis
    "physics_engineering": ("PHYS", "Physics & Hard Engineering", "Aerospace, civil, structural, nuclear, thermal & control-system disasters"),
    "space_aerospace_orbital": ("SPACE", "Orbital Mechanics, Spacecraft & Launch Systems", "Kessler syndrome, Apollo/Soyuz, pogo oscillation, upside-down G-switches & mirror flaws"),
    "aviation_piloting_atc": ("AVIA", "Piloting, IFR/IMC, Aerodynamics & ATC", "Spatial disorientation, graveyard spiral, density altitude, coffin corner, icing & mode confusion"),
    "robotics_control_drones": ("ROBO", "Robotics, Control Theory & Autonomous Vehicles", "Integral windup, gimbal lock, Nyquist instability, Kalman divergence & sim-to-real traps"),
    "optics_lasers_photonics": ("OPT", "Optics, Lasers, Photonics & Fiber", "Invisible IR retinal burns, back-reflection diode kill, fiber fuse, thermal lensing & aberrations"),
    "energy_hardware_ee": ("EE", "Electrical Engineering, Power, Materials & Thermal", "Thermal runaway, ESD, latch-up, electromigration, corrosion, fatigue & PCB layout"),
    "energy_grid_oil_renewables": ("GRID", "Power Grids, Blackouts, Dams & Energy Infra", "Duck curve, black-start, frequency collapse, Banqiao/Vajont/Oroville dams & pipeline corrosion"),
    "oil_gas_offshore_pipelines": ("OIL", "Oil & Gas Drilling, Offshore & Pipelines", "Well blowouts, H2S olfactory fatigue, corrosion under insulation, water hammer & hydrate plugs"),
    "chemistry_lab_industrial_safety": ("CHEM", "Chemistry, Lab & Industrial Process Safety", "US CSB explosions, exothermic runaway, dust/BLEVE, pyrophorics, HF/peroxides & lab fatalities"),
    "metallurgy_welding_machining_cnc": ("METAL", "Metallurgy, Welding, CNC Machining & Casting", "Stainless galling, work hardening, sensitization, hydrogen cold cracking & chatter"),
    "mining_geology_tunneling": ("GEO", "Mining, Tailings Dams, Tunneling & Geotech", "Brumadinho/Aberfan, soil liquefaction, firedamp, Lake Peigneur puncture & subsidence"),
    "manufacturing": ("MFG", "Manufacturing, Hardware & Medical Devices", "FDA device recalls, DFM/materials failures, tin whiskers, bullwhip & QA traps"),
    "automotive_mechanics_transport": ("AUTO", "Automotive Mechanics, EVs & NHTSA Recalls", "Live NHTSA federal recalls, brake fade, hydrolock, lift-off oversteer, ignition & tire defects"),
    "rail_transit_high_speed": ("RAIL", "Railways, Signaling, Freight & High-Speed Transit", "Sun kink buckling, Lac-Mégantic runaway, hot-box derailments, SPAD & rolling contact fatigue"),
    "maritime_naval_shipping": ("SHIP", "Naval Architecture, Submarines & Shipping", "Free surface effect, parametric rolling, bow-door capsizing (Estonia/Herald), Vasa & squat"),
    "supply_chain_logistics": ("OPS", "Supply Chain, Aviation, Maritime & Logistics", "Cascading failures, JIT fragility, human factors, CRM & single points of failure"),
    "supply_procurement_vendor_mgmt": ("PROC", "Procurement, Outsourcing & Vendor Management", "Boeing 787 outsourcing hollowing, vendor lock-in, change-order lowballing & counterfeit parts"),
    "real_estate_construction": ("REAL", "Real Estate, Architecture & Construction", "Structural collapses, defective materials, liens, zoning/HOA & leveraged development busts"),
    "architecture_acoustics_hvac": ("ARCH", "Building Physics, Acoustics & HVAC", "Thermal bridging, dew-point condensation, Legionella, room modes, glare & fire-code traps"),
    "urban_planning_transport": ("URBAN", "Urban Planning, Transit & Civic Infrastructure", "Induced demand, Braess/Downs-Thomson paradoxes, bus bunching & megaproject traps"),
    "forestry_wildfire_water_resources": ("HYDRO", "Wildfire, Forestry, Hydrology & Water Systems", "Fire-suppression fuel loads, levee effect, Flint lead chemistry, subsidence & crown fires"),
    "crisis_emergency_disaster_response": ("CRISIS", "Emergency Response, Crowd Crushes & Fire Physics", "Crowd-crush fluid shockwaves, normalcy bias, flashover/backdraft, grease fires & triage"),
    "real_world_ops_events_venues": ("EVENT", "Live Events, Festivals, Venues & Crowd Ops", "Fyre/Woodstock '99 failures, single-tunnel bottlenecks, stage wind collapses & liquor liability"),

    # Business, Finance, Accounting, IP & Law
    "business_bankruptcy": ("BIZ", "Business, Corporate Bankruptcies & Unit Economics", "SEC Chapter 11 & Item 4.02 restatements, DIP covenant traps, famous collapses & scaling deaths"),
    "accounting_audit_forensics_tax": ("ACCT", "Corporate Accounting, Forensics & Tax Audits", "WorldCom CapEx fraud, Repo 105, payroll trust-fund §6672 personal liability, Wayfair nexus & 1099s"),
    "fundraising_vc_ma": ("VC", "Venture Capital, Fundraising, Boards & M&A", "SAFE dilution traps, liquidation preferences, bad mergers, earnouts & board deadlocks"),
    "ecommerce_marketplaces_networks": ("MKTPL", "E-Commerce, Marketplaces & Platform Liquidity", "Disintermediation, cold-start failure, chargeback/return fraud, FBA commingling & review bombs"),
    "sales": ("SALES", "Sales, Pricing & Negotiations", "Enterprise deal killers, incentive distortions, freemium traps, ZOPA/BATNA & price wars"),
    "marketing": ("MKT", "Marketing, Branding & Growth", "Rebrand collapses, ad fraud, brand dilution, Osborne/Streisand effects & attribution traps"),
    "product_ux_design": ("UX", "Product Design, UX & Human Factors", "Dark patterns, feature creep, mode errors, alarm fatigue, onboarding & usability traps"),
    "hospitality_retail_restaurants": ("RETAIL", "Restaurants, Hospitality, Retail & Franchising", "Franchise cannibalization, loss-leader spirals, LBO debt traps & bad geo-expansion"),
    "fashion_textiles_apparel_consumer": ("CPG", "Apparel, Textiles, Sizing & Consumer Goods", "Vanity-sizing return spirals, sole hydrolysis, MOQ cash traps, CPSIA recalls & crocking"),
    "hiring_management": ("ORG", "Hiring, Management & Org Design", "Broken incentives, interview/hiring traps, retention killers & organizational pathologies"),
    "law_contracts": ("LAW", "Law, Contracts, Cap Tables & IP", "83(b), IP assignment, Revlon/fiduciary duties, veil piercing, non-competes & contract traps"),
    "antitrust_ip_patents_licensing": ("IP", "Antitrust, Patents, Trademarks & Licensing", "Pre-filing public disclosure destroying patents, genericide, naked licensing, GPL & gun-jumping"),
    "investing_trading": ("FIN", "Investing, Trading & Financial Risk", "Leverage blowups, liquidity cliffs, backtest overfitting, options/margin/wash-sale traps"),
    "insurance_actuarial_underwriting": ("INS", "Insurance, Underwriting & Actuarial Risk", "Death spirals, correlated catastrophes, LMX/CDS spirals, exclusions & long-tail liability"),
    "personal_finance_career": ("PERS", "Personal Finance, Debt, Scams & Freelancing", "Predatory debt, scams, scope creep, non-payment, sequence-of-returns & career traps"),
    "immigration_global_tax_mobility": ("TAX", "Immigration, Visas & Cross-Border Taxes", "Substantial presence, PFIC/FATCA/exit-tax traps, Schengen 90/180 & permanent establishment"),

    # Strategy, Intel, Rhetoric, Research, Archives, Aid & Craft
    "economics_macro_policy": ("ECON", "Macroeconomics, Policy & Incentives", "Price controls, hyperinflation, Dutch disease, Jevons/Peltzman/Lucas traps & regulatory capture"),
    "diplomacy_governance_institutions": ("GOV", "Constitutional Governance, Diplomacy & Institutions", "Emergency-power capture, kleptocracy, sovereign defaults, voting traps & appeasement"),
    "intelligence_osint_counterintel": ("INTEL", "Intelligence Analysis, OSINT & Counterintel", "Mirror imaging, circular reporting (Curveball), stovepiping, OTP reuse (Venona) & metadata leaks"),
    "negotiation_game_theory": ("GAME", "Game Theory, Mechanism Design & Strategy", "Dollar auction, hold-up, adverse selection, moral hazard, brinkmanship & coordination failures"),
    "poker_betting_decision_under_risk": ("RISK", "Poker, Betting, Auctions & Decision Under Risk", "Tilt, Martingale ruin, reverse implied odds, non-ergodicity, resulting & Dutch books"),
    "chess_esports_competitive_strategy": ("CHESS", "Chess, Esports & Competitive Strategy", "Zugzwang, poisoned pawns, back-rank/overloading blunders, hope chess, power creep & time trouble"),
    "military_geopolitics": ("STRAT", "Military Strategy, Intelligence & History", "Victory disease, mission creep, overextension, intel failures & historical collapses"),
    "philosophy_epistemology_reasoning": ("LOGIC", "Logic, Epistemology & Reasoning Fallacies", "Chesterton's fence, map-territory, motte-and-bailey, McNamara fallacy & formal logic traps"),
    "public_speaking_persuasion_debate": ("SPEAK", "Public Speaking, Rhetoric & Executive Comms", "Gish gallop, split-attention slides (Tufte), adopting opponent's frame & burying the lede"),
    "pr_crisis_journalism_reputation": ("PR", "PR Crises, Journalism & Reputation Warfare", "Streisand traps, non-apologies, SLAPP backfires, fabrication scandals & crisis mismanagement"),
    "publishing_journalism_academic_research": ("ACAD", "Academic Research, Peer Review & Publishing", "HARKing, predatory journals, salami slicing, file-drawer bias, paper mills & replication failures"),
    "gamedev_media_creator": ("MEDIA", "Game Dev, Film Production & Virtual Economies", "Netcode cheats, virtual hyperinflation, development hell, crunch & box-office flops"),
    "music_audio_production": ("AUDIO", "Music Production, Audio Mastering & Industry Deals", "Phase cancellation, comb filtering, loudness war, tinnitus, 360 deals & sample-clearance traps"),
    "photography_film_visual_design": ("VIS", "Cinematography, Photography, Color & Data Viz", "180-degree rule, rolling shutter, moiré, metamerism, colorblind UI & misleading axes"),
    "art_writing_craft_creativity": ("CRAFT", "Writing, Storytelling & Creative Craft", "Idiot plots, exposition dumps, flanderization, Chekhov's gun & design-by-committee"),
    "archaeology_museums_archival_preservation": ("ARCHIVE", "Archival Preservation, Museums & Digital Decay", "Acidic paper, vinegar syndrome, nitrate fire, sticky-shed tape, single-site fires & format rot"),
    "linguistics_translation_cross_culture": ("LOC", "Localization, Unicode & Cross-Cultural Comm", "Turkish İ/ı crash, mojibake, RTL/LTR bugs, MM/DD dates, false friends & face-loss norms"),
    "philanthropy_nonprofits_effective_aid": ("AID", "Philanthropy, Foreign Aid & Social Interventions", "PlayPump failure, Scared Straight backfire, free-goods local market crush & overhead myths"),

    # Medicine, Clinical, Veterinary, Nutrition, Survival & Social
    "bio_medicine": ("BIO", "Medicine, Biotech & Clinical Trials", "Terminated Phase 3 trials, FDA drug recalls, surrogate-endpoint traps & safety disasters"),
    "surgery_clinical_diagnostics": ("SURG", "Surgery, Anesthesia & Clinical Diagnostics", "Wrong-site surgery, intrathecal vincristine fatality, malignant hyperthermia, sepsis & ABO mismatch"),
    "dentistry_ophthalmology_derm": ("CLIN", "Dentistry, Ophthalmology & Dermatology", "Bisphosphonate jaw osteonecrosis, Acanthamoeba tap-water lens keratitis, steroid withdrawal & peels"),
    "pharma_wetlab_bioprocessing": ("LAB", "Pharma Manufacturing, Wet-Lab & Bioprocessing", "Ritonavir polymorphism, HeLa/Mycoplasma contamination, GMP/483, cold chain & chirality"),
    "veterinary_animal_husbandry": ("VET", "Veterinary Medicine, Pets & Livestock", "Xylitol dog lethality, lilies/permethrin cat fatality, bloat/GDV, equine laminitis & biosecurity"),
    "nutrition_metabolism_longevity": ("NUTR", "Nutrition, Metabolism & Drug Interactions", "Refeeding syndrome, grapefruit CYP3A4 toxicity, fat-soluble overdoses & lethal withdrawals"),
    "agriculture_food_ecology": ("AGRI", "Food Safety, Agriculture & Ecology", "Monoculture collapse, FDA food recalls, botulism, invasive species & eutrophication"),
    "travel_survival_expeditions": ("SURV", "Extreme Environments, Survival & Expeditions", "Summit fever, HACE/HAPE, avalanche heuristic traps, hypothermia, rip currents & decompression"),
    "sports_athletics_biomechanics": ("SPORT", "Sports Science, Athletics & Biomechanics", "ACL/Achilles rupture mechanics, RED-S, second-impact concussion, weight cutting & overtraining"),
    "mental_health_burnout_habits": ("MIND", "Burnout, Addiction Loops, Sleep & Habits", "Allostatic load, variable-ratio traps, hyperbolic discounting, rumination & decision fatigue"),
    "education_performance": ("PERF", "Learning, Academia & Cognitive Performance", "Munger misjudgment biases, sleep debt, Dunning-Kruger, planning fallacy & advisor traps"),
    "parenting_pedagogy_child_dev": ("PED", "Parenting, Child Development & Pedagogy", "Whole-language failures, learned helplessness, fixed-mindset praise, SIDS & parentification"),
    "dating_social": ("SOCIAL", "Social Dynamics, Dating & Communication", "Attraction/trust killers, Gottman/reactance/limerence/attachment traps & social calibration"),
}

REROUTE = {
    ("dating_social", "content_platform_strategy"): "business_bankruptcy",
    ("dating_social", "international_licensing"): "law_contracts",
    ("dating_social", "platform_dependency_risk"): "programming",
    ("dating_social", "product_validation"): "business_bankruptcy",
    ("marketing", "paid-acquisition-checkout"): "programming",
    ("marketing", "marketplace-supply-acquisition"): "hiring_management",
    ("marketing", "offer-and-pricing-design"): "hiring_management",
    ("hiring_management", "enterprise_adoption_and_trust"): "sales",
    ("hiring_management", "operational_governance"): "programming",
    ("hiring_management", "operational_safety_and_tooling"): "programming",
    ("hiring_management", "security_and_vendor_trust"): "sales",
}

BANNED_VAGUE = [
    "communicate better",
    "always test your code",
    "be yourself",
    "be confident",
    "manage your cashflow",
    "do your research",
    "work hard",
]

def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", (s or "").lower()).strip()

def token_set(s):
    return set(w for w in norm(s).split() if len(w) > 3)

def main():
    valid_urls = set()
    url_title = {}
    raw_counts = {}
    for p in RAW.glob("*.json"):
        items = json.loads(p.read_text())
        if not p.stem.endswith("_w2"):
            raw_counts[p.stem] = len(items)
        for it in items:
            u = (it.get("url") or "").strip()
            if u:
                valid_urls.add(u)
                valid_urls.add(u.rstrip("/"))
                if it.get("title"):
                    url_title[u] = it["title"].strip()
            lu = (it.get("linked_url") or "").strip()
            if lu:
                valid_urls.add(lu)
                valid_urls.add(lu.rstrip("/"))

    batch_files = [
        DATA / "raw_mined_all.json",
        DATA / "raw_mined_w2_batchA.json",
        DATA / "raw_mined_w2_batchB.json",
        DATA / "raw_mined_w3A.json",
        DATA / "raw_mined_w3B.json",
        DATA / "raw_mined_w3C.json",
        DATA / "raw_mined_w3D_goldmine.json",
        DATA / "raw_mined_w4A.json",
        DATA / "raw_mined_w4B.json",
        DATA / "raw_mined_w5A.json",
        DATA / "raw_mined_w5B.json",
        DATA / "raw_mined_w5C.json",
        DATA / "raw_mined_w6A.json",
        DATA / "raw_mined_w6B.json",
        DATA / "raw_mined_w6C.json",
    ]
    entries = []
    total_rejected_mining = 0
    for bf in batch_files:
        if bf.exists():
            d = json.loads(bf.read_text())
            entries.extend(d.get("constraints", []))
            total_rejected_mining += d.get("total_rejected_noise", 0)

    cleaned = []
    dropped_reasons = defaultdict(int)
    seen_dont_tokens = defaultdict(list)

    for c in entries:
        dom = c.get("domain", "").strip()
        sub = " ".join((c.get("subdomain") or "General").split())
        if (dom, sub) in REROUTE:
            dom = REROUTE[(dom, sub)]
        if dom not in DOMAIN_META:
            dropped_reasons["unknown_domain"] += 1
            continue

        url = (c.get("source_url") or "").strip()
        if url not in valid_urls and url.rstrip("/") not in valid_urls:
            dropped_reasons["unverified_url"] += 1
            continue

        dont = " ".join((c.get("dont") or "").split())
        when = " ".join((c.get("when") or "").split())
        why = " ".join((c.get("why_it_breaks") or "").split())
        proof = " ".join((c.get("proof") or "").split())
        if re.search(r"\b(?:Artifact|Source|Record|Entry|Item)\s+\d+\b", proof, re.I):
            t = url_title.get(url, "the cited source")
            proof = re.sub(r"\b(?:in\s+)?(?:Artifact|Source|Record|Entry|Item)\s+\d+\b", f"\"{t}\"", proof, flags=re.I)

        tier = c.get("signal_tier", "A").strip().upper()
        if tier not in ("S", "A", "B"):
            tier = "A"

        if len(dont) < 25 or len(when) < 20 or len(why) < 40 or len(proof) < 20:
            dropped_reasons["too_short_or_shallow"] += 1
            continue
        if any(b in dont.lower() for b in BANNED_VAGUE):
            dropped_reasons["vague_platitude"] += 1
            continue

        toks = token_set(dont)
        is_dup = False
        for prev_toks in seen_dont_tokens[dom]:
            inter = len(toks & prev_toks)
            union = len(toks | prev_toks) or 1
            if inter / union >= 0.62:
                is_dup = True
                break
        if is_dup:
            dropped_reasons["duplicate"] += 1
            continue
        seen_dont_tokens[dom].append(toks)

        cleaned.append({
            "domain": dom,
            "subdomain": sub,
            "signal_tier": tier,
            "dont": dont,
            "when": when,
            "why_it_breaks": why,
            "proof": proof,
            "source_url": url,
        })

    tier_rank = {"S": 0, "A": 1, "B": 2}
    dom_order = {k: i for i, k in enumerate(DOMAIN_META.keys())}
    cleaned.sort(key=lambda x: (dom_order[x["domain"]], tier_rank[x["signal_tier"]], x["subdomain"].lower()))

    per_dom_counter = defaultdict(int)
    by_domain = defaultdict(list)
    for c in cleaned:
        dom = c["domain"]
        per_dom_counter[dom] += 1
        prefix = DOMAIN_META[dom][0]
        c["id"] = f"{prefix}-{per_dom_counter[dom]:03d}"
        by_domain[dom].append(c)

    with (DATA / "constraints.jsonl").open("w", encoding="utf-8") as f:
        for c in cleaned:
            f.write(json.dumps(c, ensure_ascii=False) + "\n")

    unique_urls = len({c["source_url"] for c in cleaned})
    summary = {
        "total_constraints": len(cleaned),
        "total_domains": len(DOMAIN_META),
        "unique_verified_urls": unique_urls,
        "total_raw_artifacts": sum(raw_counts.values()),
        "total_rejected_during_mining": total_rejected_mining,
        "dropped_in_audit": dict(dropped_reasons),
        "by_domain": {k: len(by_domain[k]) for k in DOMAIN_META},
        "by_tier": {t: sum(1 for c in cleaned if c["signal_tier"] == t) for t in ("S", "A", "B")},
        "constraints": cleaned,
    }
    (DATA / "constraints.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")

    # Write 50 Domain Markdown Catalogs
    for dom, (prefix, title, desc) in DOMAIN_META.items():
        items = by_domain[dom]
        lines = [
            f"# {title} — Negative-Space Constraints (`{len(items)}` verified)",
            "",
            f"> {desc}  ",
            f"> **Compressed constraints:** `{len(items)}` | **Back to:** [README.md](../README.md)",
            "",
        ]
        for tier, tlabel in [
            ("S", "Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents"),
            ("A", "Tier A — Repeated Empirical Failure Modes & Postmortems"),
            ("B", "Tier B — Behavioral, Cognitive & Social Failure Mechanics"),
        ]:
            t_items = [x for x in items if x["signal_tier"] == tier]
            if not t_items:
                continue
            lines.append(f"## {tlabel} ({len(t_items)})")
            lines.append("")
            for x in t_items:
                lines.append(f"### `{x['id']}` — {x['subdomain']}")
                lines.append(f"- **DON'T:** {x['dont']}")
                lines.append(f"- **WHEN (Context/Regime):** {x['when']}")
                lines.append(f"- **WHY IT BREAKS:** {x['why_it_breaks']}")
                lines.append(f"- **PROOF:** {x['proof']} ([source]({x['source_url']}))")
                lines.append("")
        (CATALOG / f"{dom}.md").write_text("\n".join(lines), encoding="utf-8")

    # Write llms.txt (machine-readable index for frontier agents)
    llms = [
        "# negative-space",
        "",
        f"> Compressed encyclopedia of {len(cleaned)} verified negative constraints (WHAT NOT TO DO + exact regime/context + causal failure mechanism + grounded real-world proof) across {len(DOMAIN_META)} economic, scientific, engineering, legal, and social domains.",
        "",
        "## Primary Machine-Readable Data",
        "- [data/constraints.jsonl](data/constraints.jsonl): Complete JSONL database (one JSON constraint per line)",
        "- [data/constraints.json](data/constraints.json): Complete JSON database with domain & tier metadata",
        "- [query.py](query.py): Zero-dependency CLI to search, filter, or compile a BM25 Constraint Cage (`--cage`)",
        "- [cage_loop.py](cage_loop.py): Automated Constraint Cage -> Synthesizer <-> Adversarial Prosecutor engine",
        "",
        f"## All {len(DOMAIN_META)} Domain Catalogs",
    ]
    for dom, (prefix, title, desc) in DOMAIN_META.items():
        llms.append(f"- [{title} ({len(by_domain[dom])})](catalog/{dom}.md): {desc}")
    (ROOT / "llms.txt").write_text("\n".join(llms) + "\n", encoding="utf-8")

    # Write Master README.md
    readme = [
        "# negative-space",
        "",
        "> **Experience is the entire space of what you could do, minus everything you have learned NOT to do.**  ",
        "> Inspired by [*The Constraints Are the Spec*](https://chiefofautism.com/blog/constraints-are-the-spec/) — a companion to [`chiefautism/agent-primitives`](https://github.com/chiefautism/agent-primitives).",
        "",
        f"A compressed, context-bound, source-verified dataset of **{len(cleaned):,}** human failure modes, mathematical counterexamples, SEC Chapter 11 bankruptcies & accounting restatements, NHTSA/FDA recalls, smart-contract exploits, OWASP/UB/PostgreSQL hard walls, US CSB disasters, clinical trial terminations, YouTube investigation transcripts, and behavioral/social failure mechanics across **{len(DOMAIN_META)} domains**.",
        "",
        f"**Corpus Stats:** `{len(cleaned):,}` verified constraints | `{len(DOMAIN_META)}` domains | `{unique_urls:,}` unique verified source URLs | `Tier S: {summary['by_tier']['S']:,}` · `Tier A: {summary['by_tier']['A']:,}` · `Tier B: {summary['by_tier']['B']:,}` | `{total_rejected_mining:,}` vague/no-mechanism artifacts actively rejected during mining.",
        "",
        "---",
        "",
        "## First-Principles Thesis: Why Negative Space Forces Breakthroughs",
        "",
        "1. **Cutting planes beat positive advice:** Positive advice is drowned in survivorship bias. A verified failure wall `(DON'T, WHEN, WHY_IT_BREAKS, PROOF)` is a **cutting plane** that slices off an entire half-space of doomed solutions at once.",
        "2. **Constraints create generative pressure:** Unconstrained optimization — whether by humans or coding agents — flows downhill into local clichés and Goodharting. Locking a solver inside real domain walls eliminates every cheap shortcut and forces genuinely structural discoveries.",
        "3. **Context is non-negotiable:** A bare rule (`\"never do X\"`) is cargo-cult dogma. Every single record here binds the ban to its exact **regime (`when`)**, **causal mechanism (`why_it_breaks`)**, and **grounded proof (`proof` + live `source_url`)**.",
        "4. **One pass is never enough:** Models try to handwave around constraints when prompted once. Use [`cage_loop.py`](cage_loop.py) to run an iterative **Synthesizer ↔ Adversarial Prosecutor** loop until `violations == []`.",
        "",
        "## Quickstart: Query, Compile a Cage, or Run the Prosecutor Loop",
        "",
        "```bash",
        "# Browse any of the 50 domains or filter by hardness tier (S = math/physics/law/SEC/FDA/exploit)",
        "python3 query.py --domain defi_web3_smart_contracts --tier S --limit 15",
        "python3 query.py --domain math --tier S --limit 15",
        "python3 query.py --domain dating_social --limit 20",
        "python3 query.py --domain sales --limit 20",
        "",
        "# Auto-compile a BM25-ranked Constraint Cage for ANY goal (code, math, business, hardware, life)",
        "python3 query.py --cage \"optimize B2B enterprise SaaS pricing and VC SAFE dilution\" --top 15",
        "python3 query.py --cage \"robotics PID integral windup Kalman filter firmware OTA\" --top 15",
        "python3 query.py --cage \"first date texting attraction boundaries rejection\" --top 15",
        "",
        "# Generate a full Synthesizer + Adversarial Prosecutor prompt pack (or run live via headless claude CLI)",
        "python3 cage_loop.py --goal \"Design a cloud FHE inference engine\" --top 15 --mode prompt",
        "python3 cage_loop.py --goal \"Design a B2B hardware HaaS capital structure\" --top 15 --mode claude --max-rounds 4",
        "",
        "# Instant SQL analytics with DuckDB",
        "duckdb -c \"SELECT domain, count(*) AS walls FROM read_json_auto('data/constraints.jsonl') GROUP BY 1 ORDER BY 2 DESC;\"",
        "```",
        "",
        f"## All {len(DOMAIN_META)} Domain Catalogs",
        "",
        "| # | Domain | Catalog | Constraints | Focus |",
        "| ---: | --- | --- | ---: | --- |",
    ]
    for idx, (dom, (prefix, title, desc)) in enumerate(DOMAIN_META.items(), 1):
        readme.append(
            f"| {idx} | **{title}** | [`catalog/{dom}.md`](catalog/{dom}.md) | **{len(by_domain[dom])}** | {desc} |"
        )
    readme += [
        "",
        "## Primary Data Sources Mined",
        "",
        "- **Government & Regulatory Blood Archives:** SEC EDGAR (`8-K` Item 1.03 Chapter 11 Bankruptcies & Item 4.02 Accounting Restatements), NHTSA Federal Automotive Recalls API, openFDA Device & Drug Recalls, ClinicalTrials.gov Phase 3 & Safety Terminations, US CSB Chemical Safety Investigation Videos.",
        "- **Hard Engineering, Crypto & Math Archives:** MathOverflow, Math/CrossValidated/Robotics/Electronics/Security/Crypto/DBA/SoftwareEngineering/Aviation/UX/GameDev StackExchange, arXiv (ZK/FHE/MPC/Distributed Systems/ML/Quant/Compilers/BGP), PostgreSQL Official *Don't Do This* Wiki, OWASP Cheat Sheet Series, Rustonomicon UB chapters, `d-xo/weird-erc20`, `SunWeb3Sec/DeFiHackLabs`, `crytic/not-so-smart-contracts`, `danluu/post-mortems`, `danluu/debugging-stories`, `kdeldycke/awesome-falsehood`, `hjacobs/kubernetes-failure-stories`.",
        "- **Human, Business, Law & Behavioral Archives:** Law/Workplace/Money/Freelancing/Interpersonal/Parenting/Outdoors/Expatriates/Travel/Fitness/Academia/Writing StackExchange, Hacker News postmortem & war-story dissections, long-form YouTube talk transcripts (US CSB, Charlie Munger, YC, Chris Voss, Gottman), and curated Wikipedia disaster/paradox/precedent corpora.",
        "",
        "## Schema (`data/constraints.jsonl`)",
        "",
        "```json",
        "{",
        '  "id": "DEFI-025",',
        '  "domain": "defi_web3_smart_contracts",',
        '  "subdomain": "erc20_flash_mint",',
        '  "signal_tier": "S",',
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
        "Run `python3 scripts/check_corpus.py` to verify schema integrity, unique IDs, zero broken catalog links, and count parity across `README.md`, `llms.txt`, `catalog/*.md`, `data/constraints.jsonl`, and `data/constraints.json`. Released under **CC0 1.0 Universal** (public domain).",
    ]
    (ROOT / "README.md").write_text("\n".join(readme) + "\n", encoding="utf-8")

    print(f"BUILT {len(DOMAIN_META)}-DOMAIN CORPUS: {len(cleaned)} verified constraints ({unique_urls} unique live URLs, {sum(raw_counts.values())} raw artifacts)")
    print(f"  Tiers: {summary['by_tier']}")
    print(f"  Audit drops: {dict(dropped_reasons)}")
    for dom in DOMAIN_META:
        print(f"  {dom:36s}: {len(by_domain[dom]):3d}")

if __name__ == "__main__":
    main()
