import json
import math
from pathlib import Path

ROOT = Path("/Users/adaboost/gershuni/negative-space")
RAW = ROOT / "raw"
DATA = ROOT / "data"
DATA.mkdir(parents=True, exist_ok=True)

ALLOWED_DOMAINS = [
    "math", "programming", "databases_storage_internals", "cloud_devops_sre_incidents",
    "compilers_pl_formal_verification", "gpu_hpc_distributed_ml_infra", "security_opsec",
    "cryptography_math_protocols", "cyber_social_engineering_fraud", "defi_web3_smart_contracts",
    "ai_ml_data", "telecommunications_networking_rf", "semiconductors_vlsi_asic",
    "hardware_embedded_firmware", "open_source_communities_governance", "physics_engineering",
    "space_aerospace_orbital", "aviation_piloting_atc", "robotics_control_drones",
    "optics_lasers_photonics", "energy_hardware_ee", "energy_grid_oil_renewables",
    "oil_gas_offshore_pipelines", "chemistry_lab_industrial_safety", "metallurgy_welding_machining_cnc",
    "mining_geology_tunneling", "manufacturing", "automotive_mechanics_transport",
    "rail_transit_high_speed", "maritime_naval_shipping", "supply_chain_logistics",
    "supply_procurement_vendor_mgmt", "real_estate_construction", "architecture_acoustics_hvac",
    "urban_planning_transport", "forestry_wildfire_water_resources", "crisis_emergency_disaster_response",
    "real_world_ops_events_venues", "business_bankruptcy", "accounting_audit_forensics_tax",
    "fundraising_vc_ma", "ecommerce_marketplaces_networks", "sales", "marketing",
    "product_ux_design", "hospitality_retail_restaurants", "fashion_textiles_apparel_consumer",
    "hiring_management", "law_contracts", "antitrust_ip_patents_licensing",
    "investing_trading", "insurance_actuarial_underwriting", "personal_finance_career",
    "immigration_global_tax_mobility", "economics_macro_policy", "diplomacy_governance_institutions",
    "intelligence_osint_counterintel", "negotiation_game_theory", "poker_betting_decision_under_risk",
    "chess_esports_competitive_strategy", "military_geopolitics", "philosophy_epistemology_reasoning",
    "public_speaking_persuasion_debate", "pr_crisis_journalism_reputation", "publishing_journalism_academic_research",
    "gamedev_media_creator", "music_audio_production", "photography_film_visual_design",
    "art_writing_craft_creativity", "archaeology_museums_archival_preservation",
    "linguistics_translation_cross_culture", "philanthropy_nonprofits_effective_aid",
    "bio_medicine", "surgery_clinical_diagnostics", "dentistry_ophthalmology_derm",
    "pharma_wetlab_bioprocessing", "veterinary_animal_husbandry", "nutrition_metabolism_longevity",
    "agriculture_food_ecology", "travel_survival_expeditions", "sports_athletics_biomechanics",
    "mental_health_burnout_habits", "education_performance", "parenting_pedagogy_child_dev",
    "dating_social",
]

MINER_SCHEMA = {
    "type": "object",
    "properties": {
        "archive": {"type": "string"},
        "shard": {"type": "integer"},
        "constraints": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "domain": {"type": "string", "enum": ALLOWED_DOMAINS},
                    "subdomain": {"type": "string"},
                    "dont": {"type": "string"},
                    "when": {"type": "string"},
                    "why_it_breaks": {"type": "string"},
                    "proof": {"type": "string"},
                    "source_url": {"type": "string"},
                    "signal_tier": {"type": "string", "enum": ["S", "A", "B"]},
                },
                "required": [
                    "domain", "subdomain", "dont", "when", "why_it_breaks",
                    "proof", "source_url", "signal_tier"
                ],
            },
        },
        "rejected_generic_count": {"type": "integer"},
    },
    "required": ["archive", "shard", "constraints", "rejected_generic_count"],
}

ARCHIVES = {
    "archive_w6_youtube": "25 Long-Form YouTube Talks & Investigations (US CSB, Practical Engineering, Aviation, Hormozi, Dunford, Rory Sutherland, Huberman, Walker, Cantrill, Kleppmann, Lopez de Prado, Trail of Bits, PG/Dalton, Gawande, Welding, Audio, Expat Tax, Real Estate)",
    "archive_w6_github": "Production Bugs/UB/CVEs/Outages (Rust, Go, Kubernetes, Kafka, Envoy, OpenSSL, Node.js, Django)",
    "archive_w6_arxiv": "arXiv Wave 6 (GPU/CUDA SDC, Hardware Side-Channels, Medical AI Shortcut Learning, Power Grid Blackouts, SMT Solver Soundness, Causal Inference)",
    "archive_w6_nhtsa": "NHTSA 2023-2024 Federal Automotive & EV Recalls",
}

def format_shard(items, max_chars=34000):
    out, total = [], 0
    for i, it in enumerate(items, 1):
        block = (
            f"--- ENTRY {i} [{it.get('source', '')}] ---\n"
            f"TITLE: {it.get('title', '')}\n"
            f"URL: {it.get('url', '')}\n"
            f"CONTENT: {(it.get('text') or '')[:2400]}\n"
        )
        if total + len(block) > max_chars:
            break
        out.append(block)
        total += len(block)
    return "\n".join(out)

shards = []
for arch_key, label in ARCHIVES.items():
    p = RAW / f"{arch_key}.json"
    if not p.exists():
        continue
    items = json.loads(p.read_text())
    if not items:
        continue
    n_shards = max(1, math.ceil(len(items) / 11))
    chunk_size = math.ceil(len(items) / n_shards)
    for s_idx in range(n_shards):
        chunk = items[s_idx * chunk_size : (s_idx + 1) * chunk_size]
        if chunk:
            shards.append((arch_key, label, s_idx + 1, chunk))

log(f"Wave 6C Archives: {len(shards)} parallel shards across YouTube, GitHub, arXiv Wave 6, NHTSA.")

async def mine_arch(t):
    arch_key, label, s_idx, chunk = t
    raw_block = format_shard(chunk)
    prompt = f"""You are a ruthless First-Principles Negative-Space Miner vacuuming real-world primary archives ({label}).

Shard #{s_idx}: Extract EVERY concrete, falsifiable, non-obvious NEGATIVE CONSTRAINT ("what you MUST NOT do") strictly grounded in the entries below (aim for 15 to 25 high-density constraints). Route each constraint to its EXACT best-matching `domain` from the 85-domain enum!

STRICT ANTI-GENERALITY RULES:
1. ZERO GENERIC ADVICE! Reject intro banter, symptom-only items with no root-cause mechanism, or vague advice (increment `rejected_generic_count`).
2. MANDATORY CONTEXT (`when`): Exact regime / trigger condition.
3. MANDATORY MECHANISM (`why_it_breaks`): Exact causal chain.
4. MANDATORY PROOF (`proof`) + EXACT `source_url` copied verbatim from below. Name the real speaker/talk/incident/recall/GitHub issue/arXiv paper — NEVER write "Entry 3" or "Artifact 3".
5. `signal_tier`: `S` (CSB/NHTSA/arXiv/GitHub/hardware/medical hard wall) | `A` (empirical startup/positioning/marketing/real-estate/systems war story) | `B` (behavioral/sleep/dopamine/dating/persuasion).

ENTRIES:
{raw_block}
"""
    return await agent(prompt, schema=MINER_SCHEMA, role=f"Mine 6C {arch_key.replace('archive_w6_', '')} #{s_idx}", model="flash")

phase("Wave 6C Mega-Swarm: YouTube + GitHub + arXiv Wave 6 + NHTSA")
results = await parallel(shards, mine_arch)

all_constraints, total_rejected, by_domain = [], 0, {}
for res in results:
    total_rejected += res.get("rejected_generic_count", 0)
    for c in res.get("constraints", []):
        dom = c["domain"]
        all_constraints.append(c)
        by_domain[dom] = by_domain.get(dom, 0) + 1

(DATA / "raw_mined_w6C.json").write_text(json.dumps({
    "total_constraints": len(all_constraints),
    "total_rejected_noise": total_rejected,
    "by_domain": by_domain,
    "constraints": all_constraints,
}, indent=2, ensure_ascii=False))

log(f"WAVE 6C MINED: {len(all_constraints)} constraints (rejected {total_rejected} noise)")
for d, cnt in sorted(by_domain.items(), key=lambda x: -x[1]):
    log(f"  {d:42s}: {cnt}")
print(f"WAVE 6C DONE: {len(all_constraints)}")
