import json
import math
from pathlib import Path

ROOT = Path("/Users/adaboost/gershuni/negative-space")
RAW = ROOT / "raw"
DATA = ROOT / "data"
DATA.mkdir(parents=True, exist_ok=True)

ALLOWED_DOMAINS = [
    "math", "programming", "security_opsec", "defi_web3_smart_contracts", "ai_ml_data",
    "hardware_embedded_firmware", "open_source_communities_governance", "compilers_pl_formal_verification",
    "telecommunications_networking_rf", "physics_engineering", "robotics_control_drones",
    "energy_hardware_ee", "energy_grid_oil_renewables", "chemistry_lab_industrial_safety",
    "manufacturing", "automotive_mechanics_transport", "supply_chain_logistics",
    "real_estate_construction", "architecture_acoustics_hvac", "urban_planning_transport",
    "business_bankruptcy", "fundraising_vc_ma", "sales", "marketing", "product_ux_design",
    "hospitality_retail_restaurants", "hiring_management", "law_contracts", "investing_trading",
    "insurance_actuarial_underwriting", "personal_finance_career", "immigration_global_tax_mobility",
    "economics_macro_policy", "diplomacy_governance_institutions", "negotiation_game_theory",
    "poker_betting_decision_under_risk", "chess_esports_competitive_strategy", "military_geopolitics",
    "pr_crisis_journalism_reputation", "gamedev_media_creator", "music_audio_production",
    "art_writing_craft_creativity", "bio_medicine", "pharma_wetlab_bioprocessing",
    "agriculture_food_ecology", "travel_survival_expeditions", "sports_athletics_biomechanics",
    "education_performance", "parenting_pedagogy_child_dev", "dating_social",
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
    "archive_w4_owasp": "OWASP Cheat Sheet Series (Production AppSec & Auth Hard Walls)",
    "archive_w4_youtube": "YouTube Long-Form Talks & Investigation Transcripts (US CSB, Munger, YC, Negotiation, Dating, Postmortems)",
    "archive_w4_arxiv": "arXiv Wave 4 (Numerical PDEs, Compilers/UB, BGP/DNS/TLS, LLM Benchmarks/Goodhart, Clinical Bias)",
    "archive_w4_sec_restatements": "SEC EDGAR 8-K Item 4.02 Accounting Restatements & Material Weaknesses",
}

def format_shard(items, max_chars=34000):
    out = []
    total = 0
    for i, it in enumerate(items, 1):
        block = (
            f"--- ENTRY {i} [{it.get('source', '')}] ---\n"
            f"TITLE: {it.get('title', '')}\n"
            f"URL: {it.get('url', '')}\n"
            f"CONTENT: {(it.get('text') or '')[:2600]}\n"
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
    n_shards = 4 if len(items) >= 44 else (3 if len(items) >= 24 else (2 if len(items) >= 12 else 1))
    chunk_size = math.ceil(len(items) / n_shards)
    for s_idx in range(n_shards):
        chunk = items[s_idx * chunk_size : (s_idx + 1) * chunk_size]
        if chunk:
            shards.append((arch_key, label, s_idx + 1, chunk))

log(f"Wave 4B Archives: {len(shards)} parallel shards across OWASP, YouTube, arXiv, SEC 4.02.")

async def mine_arch(t):
    arch_key, label, s_idx, chunk = t
    raw_block = format_shard(chunk)
    prompt = f"""You are a ruthless First-Principles Negative-Space Miner extracting ULTRA-CONCRETE, CONTEXT-BOUND NEGATIVE CONSTRAINTS from primary archives ({label}).

Shard #{s_idx}: Extract EVERY concrete, falsifiable NEGATIVE CONSTRAINT ("what you MUST NOT do") strictly grounded in the entries below (aim for 12 to 24 sharp constraints). Route each constraint to its EXACT best-matching `domain` from the schema enum!

STRICT ANTI-GENERALITY RULES:
1. ZERO GENERIC ADVICE! Reject boilerplate, intros, or symptom-only filings with no mechanism (increment `rejected_generic_count`).
2. MANDATORY CONTEXT (`when`): Exact regime / condition where the failure activates.
3. MANDATORY MECHANISM (`why_it_breaks`): Exact causal chain.
4. MANDATORY PROOF (`proof`) + EXACT `source_url` copied verbatim from below. Name the exact OWASP cheat sheet, YouTube talk/speaker, arXiv paper, or SEC restatement company — NEVER write "Entry 3" or "Artifact 3".
5. `signal_tier`: `S` (OWASP/arXiv/SEC/CSB hard wall) | `A` (empirical startup/sales/engineering war story) | `B` (behavioral/negotiation/dating/cognitive mechanism).

ENTRIES:
{raw_block}
"""
    return await agent(
        prompt,
        schema=MINER_SCHEMA,
        role=f"Mine 4B {arch_key.replace('archive_w4_', '')} #{s_idx}",
        model="flash",
    )

phase("Wave 4B Mega-Swarm: OWASP, YouTube Transcripts, arXiv Wave 4, SEC 4.02 Restatements")
results = await parallel(shards, mine_arch)

all_constraints = []
total_rejected = 0
by_domain = {}
for res in results:
    total_rejected += res.get("rejected_generic_count", 0)
    for c in res.get("constraints", []):
        dom = c["domain"]
        all_constraints.append(c)
        by_domain[dom] = by_domain.get(dom, 0) + 1

(DATA / "raw_mined_w4B.json").write_text(json.dumps({
    "total_constraints": len(all_constraints),
    "total_rejected_noise": total_rejected,
    "by_domain": by_domain,
    "constraints": all_constraints,
}, indent=2, ensure_ascii=False))

log(f"WAVE 4B MINED: {len(all_constraints)} constraints (rejected {total_rejected} noise)")
for d, cnt in sorted(by_domain.items(), key=lambda x: -x[1]):
    log(f"  {d:36s}: {cnt}")
print(f"WAVE 4B DONE: {len(all_constraints)}")
