import json
import math
from pathlib import Path

ROOT = Path("/Users/adaboost/gershuni/negative-space")
RAW = ROOT / "raw"
DATA = ROOT / "data"
DATA.mkdir(parents=True, exist_ok=True)

ALLOWED_DOMAINS = [
    "math", "programming", "compilers_pl_formal_verification", "security_opsec",
    "cryptography_math_protocols", "defi_web3_smart_contracts", "databases_storage_internals",
    "cloud_devops_sre_incidents", "ai_ml_data", "telecommunications_networking_rf",
    "hardware_embedded_firmware", "open_source_communities_governance", "cyber_social_engineering_fraud",
    "physics_engineering", "space_aerospace_orbital", "robotics_control_drones",
    "energy_hardware_ee", "energy_grid_oil_renewables", "chemistry_lab_industrial_safety",
    "mining_geology_tunneling", "manufacturing", "automotive_mechanics_transport",
    "maritime_naval_shipping", "supply_chain_logistics", "supply_procurement_vendor_mgmt",
    "real_estate_construction", "architecture_acoustics_hvac", "urban_planning_transport",
    "crisis_emergency_disaster_response", "business_bankruptcy", "fundraising_vc_ma",
    "ecommerce_marketplaces_networks", "sales", "marketing", "product_ux_design",
    "hospitality_retail_restaurants", "hiring_management", "law_contracts", "investing_trading",
    "insurance_actuarial_underwriting", "personal_finance_career", "immigration_global_tax_mobility",
    "economics_macro_policy", "diplomacy_governance_institutions", "negotiation_game_theory",
    "poker_betting_decision_under_risk", "chess_esports_competitive_strategy", "military_geopolitics",
    "philosophy_epistemology_reasoning", "pr_crisis_journalism_reputation", "gamedev_media_creator",
    "music_audio_production", "photography_film_visual_design", "art_writing_craft_creativity",
    "linguistics_translation_cross_culture", "bio_medicine", "pharma_wetlab_bioprocessing",
    "nutrition_metabolism_longevity", "agriculture_food_ecology", "travel_survival_expeditions",
    "sports_athletics_biomechanics", "mental_health_burnout_habits", "education_performance",
    "parenting_pedagogy_child_dev", "dating_social",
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
    "archive_w5_youtube": "22 Long-Form YouTube Talks & US CSB Safety Videos (CSB, YC, Taleb, Howard Marks, Annie Duke, Cialdini, Esther Perel, CppCon, Postgres, K8s, Sales, Dating)",
    "archive_w5_fda_food": "Live openFDA Food Enforcement Recalls (Allergens, Pathogens, Cold-Chain, Packaging)",
    "archive_w5_github_bugs": "Real Production Data-Loss, OOM, Corruption & Deadlock Issues (ClickHouse, vLLM, DuckDB, etcd, PyTorch, Redis)",
    "archive_w5_arxiv": "arXiv Wave 5 (Differential Privacy, Storage/LSM Crash Consistency, Auctions/Mechanism Design, Spacecraft Anomalies, RL/Agent Reward Hacking)",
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

log(f"Wave 5C Archives: {len(shards)} parallel shards across YouTube, FDA Food, GitHub Bugs, arXiv Wave 5.")

async def mine_arch(t):
    arch_key, label, s_idx, chunk = t
    raw_block = format_shard(chunk)
    prompt = f"""You are a ruthless First-Principles Negative-Space Miner vacuuming real-world primary archives ({label}).

Shard #{s_idx}: Extract EVERY concrete, falsifiable, non-obvious NEGATIVE CONSTRAINT ("what you MUST NOT do") strictly grounded in the entries below (aim for 14 to 24 high-density constraints). Route each constraint to its EXACT best-matching `domain` from the 65-domain enum!

STRICT ANTI-GENERALITY RULES:
1. ZERO GENERIC ADVICE! Reject intro banter, symptom-only recalls without root-cause mechanism, or vague pep-talk (increment `rejected_generic_count`).
2. MANDATORY CONTEXT (`when`): Exact regime, technical/business/relational/industrial trigger condition.
3. MANDATORY MECHANISM (`why_it_breaks`): Exact causal chain.
4. MANDATORY PROOF (`proof`) + EXACT `source_url` copied verbatim from below. Name the real speaker/talk/incident/recall/GitHub issue/arXiv paper — NEVER write "Entry 3" or "Artifact 3".
5. `signal_tier`: `S` (CSB/arXiv/GitHub DB bug/FDA hazard hard wall) | `A` (empirical startup/VC/sales/investing/K8s war story) | `B` (behavioral/dating/persuasion/decision psychology).

ENTRIES:
{raw_block}
"""
    return await agent(prompt, schema=MINER_SCHEMA, role=f"Mine 5C {arch_key.replace('archive_w5_', '')} #{s_idx}", model="flash")

phase("Wave 5C Mega-Swarm: YouTube + FDA Food + GitHub Prod Bugs + arXiv Wave 5")
results = await parallel(shards, mine_arch)

all_constraints, total_rejected, by_domain = [], 0, {}
for res in results:
    total_rejected += res.get("rejected_generic_count", 0)
    for c in res.get("constraints", []):
        dom = c["domain"]
        all_constraints.append(c)
        by_domain[dom] = by_domain.get(dom, 0) + 1

(DATA / "raw_mined_w5C.json").write_text(json.dumps({
    "total_constraints": len(all_constraints),
    "total_rejected_noise": total_rejected,
    "by_domain": by_domain,
    "constraints": all_constraints,
}, indent=2, ensure_ascii=False))

log(f"WAVE 5C MINED: {len(all_constraints)} constraints (rejected {total_rejected} noise)")
for d, cnt in sorted(by_domain.items(), key=lambda x: -x[1]):
    log(f"  {d:38s}: {cnt}")
print(f"WAVE 5C DONE: {len(all_constraints)}")
