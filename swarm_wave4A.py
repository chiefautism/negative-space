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

DOMAINS_4A = {
    "automotive_mechanics_transport": "Automotive Mechanics, EV/ICE Engineering & NHTSA Safety Recalls",
    "sports_athletics_biomechanics": "Sports Science, Athletics, Combat, Biomechanics & Overuse Injuries",
    "chess_esports_competitive_strategy": "Chess, Competitive Games, Esports, Openings & Positional/Tactical Traps",
    "architecture_acoustics_hvac": "Building Physics, Architecture, Acoustics, HVAC, Moisture & Fire Codes",
    "telecommunications_networking_rf": "Telecommunications, BGP, DNS, TCP Congestion, Bufferbloat & RF Engineering",
    "compilers_pl_formal_verification": "Compilers, Undefined Behavior, Rustonomicon, Memory Models & Formal Verification",
    "music_audio_production": "Music Production, Audio Mastering, Acoustics, Hearing & Music Industry Contracts",
    "energy_grid_oil_renewables": "Power Grids, Blackouts, Hydro/Dam Failures, Pipelines & Energy Infrastructure",
    "pharma_wetlab_bioprocessing": "Pharma Manufacturing, Wet-Lab Contamination, Polymorphism, GMP & Cold Chain",
    "diplomacy_governance_institutions": "Constitutional Governance, Diplomacy, Sovereign Debt, Voting & Institutional Collapse",
}

def format_shard(items, max_chars=34000):
    out = []
    total = 0
    for i, it in enumerate(items, 1):
        block = (
            f"--- ITEM {i} [{it.get('source', '')}] ---\n"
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
for dom_key in DOMAINS_4A:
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

log(f"Wave 4A: {len(shards)} parallel shards across domains 41-50.")

async def mine_shard(t):
    dom_key, s_idx, chunk = t
    dom_label = DOMAINS_4A[dom_key]
    raw_block = format_shard(chunk)
    prompt = f"""You are a ruthless First-Principles Negative-Space Miner compiling a compressed encyclopedia of HUMAN EXPERIENCE = WHAT NOT TO DO + EXACT CONTEXT.

Domain: {dom_label} (`{dom_key}`, shard {s_idx})

Extract EVERY concrete, sharp, non-obvious NEGATIVE CONSTRAINT ("what you MUST NOT do") strictly grounded in the primary records below. Aim for 14 to 24 ultra-dense constraints from this shard.

STRICT ANTI-GENERALITY RULES:
1. ZERO GENERIC ADVICE! Every `dont` MUST name a specific physical, mechanical, compiler/UB, networking, acoustic, pharmaceutical, tactical, or institutional mistake (`NEVER ...` or `DO NOT ...`).
2. MANDATORY CONTEXT (`when`): Exact regime, threshold, hardware/protocol/chemical/game/constitutional condition where this wall activates.
3. MANDATORY MECHANISM (`why_it_breaks`): Exact causal chain of HOW crossing the wall fails. Reject vague or symptom-only records (increment `rejected_generic_count`).
4. MANDATORY PROOF (`proof`) + EXACT `source_url` copied verbatim from below. Name the real NHTSA campaign, dam/grid blackout, BGP outage, UB rule, drug polymorphism disaster, or historical event — NEVER write "Item 3" or "Artifact 3". NEVER fabricate URLs!
5. `signal_tier`: `S` (hard physical/UB/networking/NHTSA/pharma/grid/constitutional wall) | `A` (repeated empirical failure) | `B` (tactical/athletic/creative/behavioral failure).
6. Crisp, dense English. Zero fluff.

PRIMARY RECORDS:
{raw_block}
"""
    return await agent(
        prompt,
        schema=MINER_SCHEMA,
        role=f"Mine 4A {dom_key} #{s_idx}",
        model="flash",
    )

phase("Wave 4A Mega-Swarm: Domains 41-50")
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

(DATA / "raw_mined_w4A.json").write_text(json.dumps({
    "total_constraints": len(all_constraints),
    "total_rejected_noise": total_rejected,
    "by_domain": by_domain,
    "constraints": all_constraints,
}, indent=2, ensure_ascii=False))

log(f"WAVE 4A MINED: {len(all_constraints)} constraints (rejected {total_rejected} noise)")
for d, cnt in sorted(by_domain.items()):
    log(f"  {d:36s}: {cnt}")
print(f"WAVE 4A DONE: {len(all_constraints)}")
