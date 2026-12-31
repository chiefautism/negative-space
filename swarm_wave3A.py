import json
import math
from pathlib import Path

ROOT = Path("/Users/adaboost/gershuni/negative-space")
RAW = ROOT / "raw"
DATA = ROOT / "data"
DATA.mkdir(parents=True, exist_ok=True)

MINER_SCHEMA = {
    "type": "object",
    "properties": {
        "domain": {"type": "string"},
        "shard": {"type": "integer"},
        "constraints": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "subdomain": {"type": "string"},
                    "dont": {"type": "string"},
                    "when": {"type": "string"},
                    "why_it_breaks": {"type": "string"},
                    "proof": {"type": "string"},
                    "source_url": {"type": "string"},
                    "signal_tier": {"type": "string", "enum": ["S", "A", "B"]},
                },
                "required": [
                    "subdomain", "dont", "when", "why_it_breaks",
                    "proof", "source_url", "signal_tier"
                ],
            },
        },
        "rejected_generic_count": {"type": "integer"},
    },
    "required": ["domain", "shard", "constraints", "rejected_generic_count"],
}

DOMAINS_3A = {
    "defi_web3_smart_contracts": "DeFi, Smart Contracts, Bridges, Oracles, MEV & Protocol Exploits",
    "robotics_control_drones": "Robotics, Control Theory, Autonomous Vehicles, Drones & Mechatronics",
    "chemistry_lab_industrial_safety": "Chemistry, Industrial Process Safety, Materials & Lab Disasters",
    "fundraising_vc_ma": "Venture Capital, Fundraising, SAFEs, Term Sheets, Boards & M&A",
    "gamedev_media_creator": "Game Development, Multiplayer Netcode, Film/Media & Virtual Economies",
    "poker_betting_decision_under_risk": "Poker, Betting, Auctions, Tail Risk & Probabilistic Decision-Making",
    "hospitality_retail_restaurants": "Restaurants, Franchising, Hospitality & Brick-and-Mortar Retail",
    "urban_planning_transport": "Urban Planning, Transit Systems, Infrastructure & Civic Architecture",
}

def format_shard(items, max_chars=34000):
    out = []
    total = 0
    for i, it in enumerate(items, 1):
        block = (
            f"--- SOURCE {i} [{it.get('source', '')}] ---\n"
            f"TITLE: {it.get('title', '')}\n"
            f"URL: {it.get('url', '')}\n"
            f"CONTENT: {(it.get('text') or '')[:2200]}\n"
        )
        if total + len(block) > max_chars:
            break
        out.append(block)
        total += len(block)
    return "\n".join(out)

shards = []
for dom_key in DOMAINS_3A:
    p = RAW / f"{dom_key}.json"
    if not p.exists():
        continue
    items = json.loads(p.read_text())
    if not items:
        continue
    n_shards = 3 if len(items) >= 34 else (2 if len(items) >= 16 else 1)
    chunk_size = math.ceil(len(items) / n_shards)
    for s_idx in range(n_shards):
        chunk = items[s_idx * chunk_size : (s_idx + 1) * chunk_size]
        if chunk:
            shards.append((dom_key, s_idx + 1, chunk))

log(f"Wave 3A: {len(shards)} parallel shards across domains 25-32.")

async def mine_shard(shard_tuple):
    dom_key, s_idx, chunk = shard_tuple
    dom_label = DOMAINS_3A[dom_key]
    raw_block = format_shard(chunk)
    prompt = f"""You are a ruthless First-Principles Negative-Space Miner compiling a compressed encyclopedia of HUMAN EXPERIENCE = WHAT NOT TO DO + EXACT CONTEXT.

Domain: {dom_label} (`{dom_key}`, shard {s_idx})

Extract EVERY concrete, sharp, non-obvious NEGATIVE CONSTRAINT ("what you MUST NOT do") strictly grounded in the primary sources below. Aim for 14 to 24 ultra-dense constraints from this shard (extract multiple distinct constraints from rich cases/incidents if they expose separate failure mechanisms).

STRICT ANTI-GENERALITY RULES:
1. ZERO GENERIC ADVICE! Every `dont` MUST name a specific technical, financial, physical, legal, or strategic move/assumption (`NEVER ...` or `DO NOT ...`).
2. MANDATORY CONTEXT (`when`): Exact regime, threshold, scale, or boundary condition where this wall activates.
3. MANDATORY MECHANISM (`why_it_breaks`): Exact causal chain (physics, math, chemistry, control theory, game theory, finance, smart-contract execution, human factors) of HOW crossing the wall fails. Reject outcome-only/vague sources (increment `rejected_generic_count`).
4. MANDATORY PROOF (`proof`) + EXACT `source_url` from the sources below. Name the exact incident, protocol, company, chemical, or theorem — NEVER write "Source 3" or "Artifact 3". NEVER fabricate URLs!
5. `signal_tier`: `S` (hard physical/chemical/math/control/exploit/legal wall) | `A` (repeated empirical business/VC/retail/urban/gamedev failure) | `B` (behavioral/cognitive/tilt/creative failure).
6. Crisp, dense English. Zero fluff.

PRIMARY SOURCES:
{raw_block}
"""
    return await agent(
        prompt,
        schema=MINER_SCHEMA,
        role=f"Mine 3A {dom_key} #{s_idx}",
        model="flash",
    )

phase("Wave 3A Mega-Swarm: Domains 25-32")
results = await parallel(shards, mine_shard)

all_constraints = []
total_rejected = 0
by_domain = {}
for res in results:
    dom = res["domain"]
    total_rejected += res.get("rejected_generic_count", 0)
    by_domain.setdefault(dom, 0)
    for c in res.get("constraints", []):
        c["domain"] = dom
        all_constraints.append(c)
        by_domain[dom] += 1

(DATA / "raw_mined_w3A.json").write_text(json.dumps({
    "total_constraints": len(all_constraints),
    "total_rejected_noise": total_rejected,
    "by_domain": by_domain,
    "constraints": all_constraints,
}, indent=2, ensure_ascii=False))

log(f"WAVE 3A MINED: {len(all_constraints)} constraints (rejected {total_rejected} noise)")
for d, cnt in sorted(by_domain.items()):
    log(f"  {d:35s}: {cnt}")
print(f"WAVE 3A DONE: {len(all_constraints)}")
