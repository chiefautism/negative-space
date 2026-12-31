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

DOMAIN_LABELS = {
    "math": "Mathematics, Statistics & Optimization",
    "programming": "Programming, Distributed Systems, Security & Cryptography",
    "physics_engineering": "Physics, Aerospace, Civil, Structural & Nuclear Engineering",
    "manufacturing": "Hardware, Manufacturing, Materials, Supply Chain & Devices",
    "business_bankruptcy": "Business Models, Corporate Bankruptcies & Unit Economics",
    "sales": "B2B Sales, Enterprise Deals, Pricing & Negotiations",
    "marketing": "Marketing, Branding, Growth, Paid Acquisition & Positioning",
    "hiring_management": "Hiring, Management, Incentives & Organizational Design",
    "law_contracts": "Law, Contracts, Cap Tables, IP & Corporate Governance",
    "investing_trading": "Investing, Trading, Leverage, Derivatives & Financial Risk",
    "bio_medicine": "Medicine, Biotech, Clinical Trials & Biomedical Research",
    "dating_social": "Social Dynamics, Dating, Relationships, Attraction & Human Communication",
}

def format_shard(items, max_chars=32000):
    out = []
    total = 0
    for i, it in enumerate(items, 1):
        block = (
            f"--- ARTIFACT {i} [{it.get('source', '')}] ---\n"
            f"TITLE: {it.get('title', '')}\n"
            f"URL: {it.get('url', '')}\n"
            f"CONTENT: {(it.get('text') or '')[:2400]}\n"
        )
        if total + len(block) > max_chars:
            break
        out.append(block)
        total += len(block)
    return "\n".join(out)

# Build shards across all 12 domain raw files
shards = []
for dom_key in DOMAIN_LABELS:
    p = RAW / f"{dom_key}.json"
    if not p.exists():
        continue
    items = json.loads(p.read_text())
    if not items:
        continue
    # Split cleanly so every artifact gets deeply read without truncation
    n_shards = 3 if len(items) >= 30 else (2 if len(items) >= 15 else 1)
    chunk_size = math.ceil(len(items) / n_shards)
    for s_idx in range(n_shards):
        chunk = items[s_idx * chunk_size : (s_idx + 1) * chunk_size]
        if chunk:
            shards.append((dom_key, s_idx + 1, chunk))

log(f"Prepared {len(shards)} mining shards across {len(DOMAIN_LABELS)} domains.")

async def mine_shard(shard_tuple):
    dom_key, s_idx, chunk = shard_tuple
    dom_label = DOMAIN_LABELS[dom_key]
    raw_block = format_shard(chunk)
    prompt = f"""You are a ruthless First-Principles Negative-Space Miner compiling a compressed encyclopedia of HUMAN EXPERIENCE = WHAT NOT TO DO + EXACT CONTEXT.

Domain: {dom_label} (`{dom_key}`, shard {s_idx})

Extract EVERY concrete, sharp, non-obvious NEGATIVE CONSTRAINT ("what you MUST NOT do") strictly grounded in the real primary artifacts below. Aim for 10 to 20 high-density constraints from this shard (extract multiple distinct constraints from rich articles/threads if they expose different failure mechanisms).

STRICT ANTI-GENERALITY RULES (CRITICAL):
1. ZERO GENERIC ADVICE! Banished forever: "communicate better", "test your code", "manage cashflow", "be confident", "do your research", "respect boundaries generically". Every `dont` MUST name a specific action, design choice, structural pattern, assumption, or move (`NEVER ...` or `DO NOT ...`).
2. MANDATORY CONTEXT (`when`): Every constraint MUST state the exact regime, stage, scale, mathematical/physical assumption, or social/business condition under which this breaks. Without `when`, a rule is useless dogma.
3. MANDATORY MECHANISM (`why_it_breaks`): Explain the exact causal chain (physics, math, economics, law, psychology) of HOW doing this fails. If an artifact only states an outcome with zero mechanism, REJECT it and increment `rejected_generic_count`.
4. MANDATORY PROOF (`proof`) + EXACT `source_url`: Cite the real counterexample, disaster, bankruptcy, recall, court case, study, or thread directly from the artifacts below. NEVER invent URLs or facts not present in the provided artifacts!
5. `signal_tier`:
   - `S`: Mathematical counterexample/theorem, physical/engineering failure law, SEC bankruptcy/court precedent, FDA recall, cryptographic/software exploit.
   - `A`: Repeated empirical business, sales, marketing, hiring, clinical, or systems postmortem failure.
   - `B`: Empirical behavioral/social/dating/psychological failure mechanism.
6. Write all fields in crisp, dense, high-taste English (zero fluff, zero preaching, pure compressed operational signal).

PRIMARY ARTIFACTS:
{raw_block}
"""
    return await agent(
        prompt,
        schema=MINER_SCHEMA,
        role=f"Mine {dom_key} #{s_idx}",
        model="flash",
    )

phase("Parallel 12-Domain Negative-Space Mining Swarm")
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

(DATA / "raw_mined_all.json").write_text(json.dumps({
    "total_constraints": len(all_constraints),
    "total_rejected_noise": total_rejected,
    "by_domain": by_domain,
    "constraints": all_constraints,
}, indent=2, ensure_ascii=False))

log(f"MINED TOTAL: {len(all_constraints)} constraints (rejected {total_rejected} generic/no-mechanism items)")
for d, cnt in sorted(by_domain.items()):
    log(f"  {d:22s}: {cnt}")
print(f"SWARM DONE: {len(all_constraints)} constraints")
