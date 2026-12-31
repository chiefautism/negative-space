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

DOMAINS_3B = {
    "travel_survival_expeditions": "Extreme Environments, Mountaineering, Diving, Survival & Travel Safety",
    "parenting_pedagogy_child_dev": "Parenting, Child Development, Pedagogy & Education Systems",
    "pr_crisis_journalism_reputation": "PR Crises, Communications, Journalism, Reputation & Media Warfare",
    "immigration_global_tax_mobility": "Immigration, Visas, Cross-Border Tax Residency & International Mobility",
    "open_source_communities_governance": "Open Source Maintenance, Communities, Licensing & Platform Governance",
    "hardware_embedded_firmware": "Embedded Systems, Firmware, RTOS, Microcontrollers, Flash & IoT",
    "insurance_actuarial_underwriting": "Insurance, Actuarial Risk Pooling, Underwriting & Catastrophe Liability",
    "art_writing_craft_creativity": "Writing, Storytelling, Audio Mastering, Design & Creative Execution",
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
for dom_key in DOMAINS_3B:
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

log(f"Wave 3B: {len(shards)} parallel shards across domains 33-40.")

async def mine_shard(shard_tuple):
    dom_key, s_idx, chunk = shard_tuple
    dom_label = DOMAINS_3B[dom_key]
    raw_block = format_shard(chunk)
    prompt = f"""You are a ruthless First-Principles Negative-Space Miner compiling a compressed encyclopedia of HUMAN EXPERIENCE = WHAT NOT TO DO + EXACT CONTEXT.

Domain: {dom_label} (`{dom_key}`, shard {s_idx})

Extract EVERY concrete, sharp, non-obvious NEGATIVE CONSTRAINT ("what you MUST NOT do") strictly grounded in the primary sources below. Aim for 14 to 24 ultra-dense constraints from this shard.

STRICT ANTI-GENERALITY RULES:
1. ZERO GENERIC ADVICE! Every `dont` MUST name a specific action, physiological/engineering/tax/legal/creative mistake, or broken assumption (`NEVER ...` or `DO NOT ...`).
2. MANDATORY CONTEXT (`when`): Exact regime, altitude/depth/tax threshold, legal rule, firmware state, or social/editorial context where this wall activates.
3. MANDATORY MECHANISM (`why_it_breaks`): Exact causal chain of HOW crossing the wall fails. Reject outcome-only/vague items (increment `rejected_generic_count`).
4. MANDATORY PROOF (`proof`) + EXACT `source_url` from the sources below. Name the real expedition, tax statute, firmware bug, scandal, or craft failure — NEVER write "Source 3" or "Artifact 3". NEVER fabricate URLs!
5. `signal_tier`: `S` (physiology/physics/firmware/tax-law/actuarial hard wall) | `A` (repeated empirical PR/OSS/insurance/pedagogy failure) | `B` (behavioral/parenting/creative craft failure).
6. Crisp, dense English. Zero fluff.

PRIMARY SOURCES:
{raw_block}
"""
    return await agent(
        prompt,
        schema=MINER_SCHEMA,
        role=f"Mine 3B {dom_key} #{s_idx}",
        model="flash",
    )

phase("Wave 3B Mega-Swarm: Domains 33-40")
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

(DATA / "raw_mined_w3B.json").write_text(json.dumps({
    "total_constraints": len(all_constraints),
    "total_rejected_noise": total_rejected,
    "by_domain": by_domain,
    "constraints": all_constraints,
}, indent=2, ensure_ascii=False))

log(f"WAVE 3B MINED: {len(all_constraints)} constraints (rejected {total_rejected} noise)")
for d, cnt in sorted(by_domain.items()):
    log(f"  {d:35s}: {cnt}")
print(f"WAVE 3B DONE: {len(all_constraints)}")
