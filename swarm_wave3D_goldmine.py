import json
import math
from pathlib import Path

ROOT = Path("/Users/adaboost/gershuni/negative-space")
RAW = ROOT / "raw"
DATA = ROOT / "data"
DATA.mkdir(parents=True, exist_ok=True)

ALLOWED_DOMAINS = [
    "math", "programming", "security_opsec", "ai_ml_data", "physics_engineering",
    "energy_hardware_ee", "manufacturing", "supply_chain_logistics", "real_estate_construction",
    "business_bankruptcy", "sales", "marketing", "product_ux_design", "hiring_management",
    "law_contracts", "investing_trading", "personal_finance_career", "economics_macro_policy",
    "negotiation_game_theory", "military_geopolitics", "bio_medicine", "agriculture_food_ecology",
    "education_performance", "dating_social", "defi_web3_smart_contracts", "robotics_control_drones",
    "chemistry_lab_industrial_safety", "fundraising_vc_ma", "gamedev_media_creator",
    "poker_betting_decision_under_risk", "hospitality_retail_restaurants", "urban_planning_transport",
    "travel_survival_expeditions", "parenting_pedagogy_child_dev", "pr_crisis_journalism_reputation",
    "immigration_global_tax_mobility", "open_source_communities_governance", "hardware_embedded_firmware",
    "insurance_actuarial_underwriting", "art_writing_craft_creativity",
]

MINER_SCHEMA = {
    "type": "object",
    "properties": {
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
    "required": ["shard", "constraints", "rejected_generic_count"],
}

items = json.loads((RAW / "archive_goldmine.json").read_text())
n_shards = max(6, math.ceil(len(items) / 10))
chunk_size = math.ceil(len(items) / n_shards)
shards = []
for s_idx in range(n_shards):
    chunk = items[s_idx * chunk_size : (s_idx + 1) * chunk_size]
    if chunk:
        shards.append((s_idx + 1, chunk))

log(f"Wave 3D Goldmine Swarm: {len(shards)} parallel shards across {len(items)} ultra-dense negative-space artifacts.")

def format_shard(chunk):
    out = []
    for i, it in enumerate(chunk, 1):
        out.append(
            f"--- ENTRY {i} [{it.get('source', '')}] ---\n"
            f"TITLE: {it.get('title', '')}\n"
            f"URL: {it.get('url', '')}\n"
            f"CONTENT: {(it.get('text') or '')[:2600]}\n"
        )
    return "\n".join(out)

async def mine_gold(t):
    s_idx, chunk = t
    raw_block = format_shard(chunk)
    prompt = f"""You are a ruthless First-Principles Negative-Space Miner extracting ULTRA-DENSE, NON-OBVIOUS "WHAT NOT TO DO" CONSTRAINTS from legendary negative-space bibles (PostgreSQL "Don't Do This" wiki, d-xo/weird-erc20, Trail of Bits Not-So-Smart-Contracts, danluu/debugging-stories, and Wikipedia master failure/bias/disaster lists).

Shard #{s_idx}: Extract EVERY concrete, falsifiable NEGATIVE CONSTRAINT grounded strictly in the entries below (aim for 15 to 28 constraints from this shard — each PostgreSQL trap, weird ERC-20 behavior, smart-contract bug class, and failure list entry is its own gold-grade constraint!). Assign the EXACT best-matching `domain` from the enum.

STRICT RULES:
1. ZERO GENERIC ADVICE! Every `dont` MUST name a specific SQL type/command, ERC-20 quirk, Solidity pattern, engineering mechanism, cognitive trap, or historical failure (`NEVER ...` or `DO NOT ...`).
2. MANDATORY CONTEXT (`when`): Exact regime / trigger condition.
3. MANDATORY MECHANISM (`why_it_breaks`): Exact causal chain. Reject bare names/dates with zero causal mechanism (increment `rejected_generic_count`).
4. MANDATORY PROOF (`proof`) + EXACT `source_url` copied verbatim from the entries below. Name the real feature, token, exploit, or incident — NEVER write "Entry 3" or "Artifact 3".
5. `signal_tier`: `S` (Postgres/ERC-20/Solidity/math/engineering hard wall) | `A` (debugging story / empirical failure) | `B` (cognitive/behavioral bias).

ENTRIES:
{raw_block}
"""
    return await agent(
        prompt,
        schema=MINER_SCHEMA,
        role=f"Mine 3D Goldmine #{s_idx}",
        model="flash",
    )

phase("Wave 3D Goldmine Swarm: Postgres Don't-Do-This, Weird-ERC20, Crytic, Debugging Stories, Master Failure Lists")
results = await parallel(shards, mine_gold)

all_constraints = []
total_rejected = 0
by_domain = {}
for res in results:
    total_rejected += res.get("rejected_generic_count", 0)
    for c in res.get("constraints", []):
        dom = c["domain"]
        all_constraints.append(c)
        by_domain[dom] = by_domain.get(dom, 0) + 1

(DATA / "raw_mined_w3D_goldmine.json").write_text(json.dumps({
    "total_constraints": len(all_constraints),
    "total_rejected_noise": total_rejected,
    "by_domain": by_domain,
    "constraints": all_constraints,
}, indent=2, ensure_ascii=False))

log(f"WAVE 3D GOLDMINE MINED: {len(all_constraints)} constraints (rejected {total_rejected} noise)")
for d, cnt in sorted(by_domain.items(), key=lambda x: -x[1]):
    log(f"  {d:35s}: {cnt}")
print(f"WAVE 3D DONE: {len(all_constraints)}")
