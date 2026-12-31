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

BATCH_B_DOMAINS = {
    "math": "Mathematics, Probability, Numerical Analysis & Paradoxes (Wave 2 Deepening)",
    "dating_social": "Social Dynamics, Dating, Relationships, Manipulation & Communication (Wave 2 Deepening)",
    "programming": "Systems Programming, Databases, Concurrency & Kubernetes Outages (Wave 2 Deepening)",
    "business_bankruptcy": "Corporate Bankruptcies, Covenant Defaults & Famous Company Collapses (Wave 2 Deepening)",
    "sales": "Pricing, Market Dynamics & Commercial Traps (Wave 2 Deepening)",
    "marketing": "Marketing, Ad Fraud, Brand Dilution & Consumer Psychology (Wave 2 Deepening)",
}

def format_shard(items, max_chars=34000):
    out = []
    total = 0
    for i, it in enumerate(items, 1):
        block = (
            f"--- ARTIFACT {i} [{it.get('source', '')}] ---\n"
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
for dom_key in BATCH_B_DOMAINS:
    p = RAW / f"{dom_key}_w2.json"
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

log(f"Batch B: {len(shards)} shards across 6 deepened core domains.")

async def mine_shard(shard_tuple):
    dom_key, s_idx, chunk = shard_tuple
    dom_label = BATCH_B_DOMAINS[dom_key]
    raw_block = format_shard(chunk)
    prompt = f"""You are a ruthless First-Principles Negative-Space Miner compiling a compressed encyclopedia of HUMAN EXPERIENCE = WHAT NOT TO DO + EXACT CONTEXT.

Domain: {dom_label} (`{dom_key}`, wave-2 shard {s_idx})

Extract EVERY concrete, sharp, non-obvious NEGATIVE CONSTRAINT ("what you MUST NOT do") strictly grounded in the primary artifacts below. Aim for 12 to 22 high-density constraints from this shard.

STRICT ANTI-GENERALITY RULES:
1. ZERO GENERIC ADVICE! Every `dont` MUST name a specific action, assumption, pattern, covenant, or behavioral move (`NEVER ...` or `DO NOT ...`).
2. MANDATORY CONTEXT (`when`): Exact regime / boundary condition where this breaks.
3. MANDATORY MECHANISM (`why_it_breaks`): Exact causal chain of HOW doing this fails. Reject outcome-only or vague items (increment `rejected_generic_count`).
4. MANDATORY PROOF (`proof`) + EXACT `source_url` from the artifacts below. NEVER fabricate URLs or facts!
5. `signal_tier`: `S` (math/physical/legal/SEC/DB/K8s hard wall) | `A` (repeated empirical business/sales/marketing failure) | `B` (behavioral/social/dating failure mechanism).
6. Crisp, razor-sharp English. Zero fluff.

PRIMARY ARTIFACTS:
{raw_block}
"""
    return await agent(
        prompt,
        schema=MINER_SCHEMA,
        role=f"Mine W2 {dom_key} #{s_idx}",
        model="flash",
    )

phase("Wave 2 Batch B: 6 Deepened Core Domains Mining Swarm")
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

(DATA / "raw_mined_w2_batchB.json").write_text(json.dumps({
    "total_constraints": len(all_constraints),
    "total_rejected_noise": total_rejected,
    "by_domain": by_domain,
    "constraints": all_constraints,
}, indent=2, ensure_ascii=False))

log(f"BATCH B MINED: {len(all_constraints)} constraints (rejected {total_rejected} noise)")
for d, cnt in sorted(by_domain.items()):
    log(f"  {d:26s}: {cnt}")
print(f"BATCH B DONE: {len(all_constraints)}")
