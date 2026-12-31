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

DOMAINS_5A = {
    "space_aerospace_orbital": "Orbital Mechanics, Spacecraft, Launch Vehicles & Deep Space Failures",
    "maritime_naval_shipping": "Naval Architecture, Ship Stability, Submarines & Maritime Disasters",
    "mining_geology_tunneling": "Mining, Tailings Dams, Tunneling, Liquefaction & Geotechnical Disasters",
    "cryptography_math_protocols": "Cryptographic Protocol Breaks, Padding/Curve/Lattice/Side-Channel Attacks",
    "databases_storage_internals": "Database Engines, WAL, Isolation, Consensus, RAID & Storage Internals",
    "cloud_devops_sre_incidents": "Cloud Outages, SRE, Retry Storms, Blast Radius, Canary & DevOps",
    "cyber_social_engineering_fraud": "Social Engineering, BEC, SIM Swaps, Corporate Fraud & Financial Scams",
    "supply_procurement_vendor_mgmt": "Procurement, Outsourcing, Offshoring, Vendor Lock-In & Contracting",
}

def format_shard(items, max_chars=34000):
    out, total = [], 0
    for i, it in enumerate(items, 1):
        block = (
            f"--- RECORD {i} [{it.get('source', '')}] ---\n"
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
for dom_key in DOMAINS_5A:
    p = RAW / f"{dom_key}.json"
    if not p.exists():
        continue
    items = json.loads(p.read_text())
    if not items:
        continue
    n_shards = 2 if len(items) >= 16 else 1
    chunk_size = math.ceil(len(items) / n_shards)
    for s_idx in range(n_shards):
        chunk = items[s_idx * chunk_size : (s_idx + 1) * chunk_size]
        if chunk:
            shards.append((dom_key, s_idx + 1, chunk))

log(f"Wave 5A: {len(shards)} parallel shards across domains 51-58.")

async def mine_shard(t):
    dom_key, s_idx, chunk = t
    dom_label = DOMAINS_5A[dom_key]
    raw_block = format_shard(chunk)
    prompt = f"""You are a ruthless First-Principles Negative-Space Miner compiling a compressed encyclopedia of HUMAN EXPERIENCE = WHAT NOT TO DO + EXACT CONTEXT.

Domain: {dom_label} (`{dom_key}`, shard {s_idx})

Extract EVERY concrete, sharp, non-obvious NEGATIVE CONSTRAINT ("what you MUST NOT do") strictly grounded in the primary records below. Aim for 16 to 26 ultra-dense constraints from this shard.

STRICT ANTI-GENERALITY RULES:
1. ZERO GENERIC ADVICE! Every `dont` MUST name a specific physical, orbital, naval, geotechnical, cryptographic, storage-engine, SRE, fraud, or procurement move/assumption (`NEVER ...` or `DO NOT ...`).
2. MANDATORY CONTEXT (`when`): Exact regime, threshold, protocol, physical state, or operational condition where this wall activates.
3. MANDATORY MECHANISM (`why_it_breaks`): Exact causal chain of HOW crossing the wall fails. Reject vague or outcome-only records (increment `rejected_generic_count`).
4. MANDATORY PROOF (`proof`) + EXACT `source_url` copied verbatim from below. Name the real spacecraft, ship, dam, attack, outage, or scandal — NEVER write "Record 3" or "Artifact 3". NEVER fabricate URLs!
5. `signal_tier`: `S` (hard physical/orbital/naval/geotech/crypto/DB/SRE law or incident) | `A` (empirical fraud/procurement/enterprise failure) | `B` (social-engineering/human behavioral trap).
6. Crisp, dense English. Zero fluff.

PRIMARY RECORDS:
{raw_block}
"""
    return await agent(prompt, schema=MINER_SCHEMA, role=f"Mine 5A {dom_key} #{s_idx}", model="flash")

phase("Wave 5A Mega-Swarm: Domains 51-58")
results = await parallel(shards, mine_shard)

all_constraints, total_rejected, by_domain = [], 0, {}
for res in results:
    dom = res["domain"]
    total_rejected += res.get("rejected_generic_count", 0)
    by_domain.setdefault(dom, 0)
    for c in res.get("constraints", []):
        c["domain"] = dom
        all_constraints.append(c)
        by_domain[dom] += 1

(DATA / "raw_mined_w5A.json").write_text(json.dumps({
    "total_constraints": len(all_constraints),
    "total_rejected_noise": total_rejected,
    "by_domain": by_domain,
    "constraints": all_constraints,
}, indent=2, ensure_ascii=False))

log(f"WAVE 5A MINED: {len(all_constraints)} constraints (rejected {total_rejected} noise)")
for d, cnt in sorted(by_domain.items()):
    log(f"  {d:38s}: {cnt}")
print(f"WAVE 5A DONE: {len(all_constraints)}")
