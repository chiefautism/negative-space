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

DOMAINS_6B = {
    "forestry_wildfire_water_resources": "Wildfire Management, Forestry, Hydrology, Levees & Water Systems",
    "accounting_audit_forensics_tax": "Corporate Accounting, Audit Forensics, Tax Liability & Revenue Fraud",
    "antitrust_ip_patents_licensing": "Antitrust, Patents, Prior Art, Trademarks, Copyleft & IP Strategy",
    "real_world_ops_events_venues": "Live Events, Festivals, Venues, Crowd Control & Stage Safety",
    "publishing_journalism_academic_research": "Academic Research, Peer Review, Replication, HARKing & Publishing",
    "archaeology_museums_archival_preservation": "Archival Preservation, Film/Tape Decay, Bit Rot & Museum Conservation",
    "fashion_textiles_apparel_consumer": "Apparel, Textiles, Sizing, Hydrolysis, MOQ & CPG Consumer Goods",
    "public_speaking_persuasion_debate": "Public Speaking, Rhetoric, Debate, Slides & Executive Communication",
    "intelligence_osint_counterintel": "Intelligence Analysis, Counterintelligence, OPSEC, Mirror Imaging & Espionage",
    "philanthropy_nonprofits_effective_aid": "Philanthropy, Foreign Aid, Charities, NGOs & Social Interventions",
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
for dom_key in DOMAINS_6B:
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

log(f"Wave 6B: {len(shards)} parallel shards across domains 76-85.")

async def mine_shard(t):
    dom_key, s_idx, chunk = t
    dom_label = DOMAINS_6B[dom_key]
    raw_block = format_shard(chunk)
    prompt = f"""You are a ruthless First-Principles Negative-Space Miner compiling a compressed encyclopedia of HUMAN EXPERIENCE = WHAT NOT TO DO + EXACT CONTEXT.

Domain: {dom_label} (`{dom_key}`, shard {s_idx})

Extract EVERY concrete, sharp, non-obvious NEGATIVE CONSTRAINT ("what you MUST NOT do") strictly grounded in the primary records below. Aim for 16 to 26 ultra-dense constraints from this shard.

STRICT ANTI-GENERALITY RULES:
1. ZERO GENERIC ADVICE! Every `dont` MUST name a specific hydrological, accounting/tax, antitrust/IP, event-ops, research-method, archival, textile/CPG, rhetorical, intelligence/OPSEC, or aid/nonprofit blunder (`NEVER ...` or `DO NOT ...`).
2. MANDATORY CONTEXT (`when`): Exact regime, legal threshold, material/humidity condition, statistical setup, or institutional context where this wall activates.
3. MANDATORY MECHANISM (`why_it_breaks`): Exact causal chain. Reject vague records (increment `rejected_generic_count`).
4. MANDATORY PROOF (`proof`) + EXACT `source_url` copied verbatim from below. Name the real crisis, statute, court case, disaster, or empirical study — NEVER write "Record 3" or "Artifact 3". NEVER fabricate URLs!
5. `signal_tier`: `S` (hard physical/legal/tax/antitrust/statistical/archival/OPSEC law) | `A` (empirical event/CPG/academic/aid failure) | `B` (rhetorical/cognitive/bias failure).
6. Crisp, dense English. Zero fluff.

PRIMARY RECORDS:
{raw_block}
"""
    return await agent(prompt, schema=MINER_SCHEMA, role=f"Mine 6B {dom_key} #{s_idx}", model="flash")

phase("Wave 6B Mega-Swarm: Domains 76-85")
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

(DATA / "raw_mined_w6B.json").write_text(json.dumps({
    "total_constraints": len(all_constraints),
    "total_rejected_noise": total_rejected,
    "by_domain": by_domain,
    "constraints": all_constraints,
}, indent=2, ensure_ascii=False))

log(f"WAVE 6B MINED: {len(all_constraints)} constraints (rejected {total_rejected} noise)")
for d, cnt in sorted(by_domain.items()):
    log(f"  {d:42s}: {cnt}")
print(f"WAVE 6B DONE: {len(all_constraints)}")
