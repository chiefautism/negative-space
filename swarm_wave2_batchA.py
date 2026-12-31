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

BATCH_A_DOMAINS = {
    "security_opsec": "Cybersecurity, Applied Cryptography Breaks, Authentication & OpSec",
    "real_estate_construction": "Real Estate Investing, Property Law, Architecture & Construction Disasters",
    "negotiation_game_theory": "High-Stakes Negotiation, Game Theory, Mechanism Design & Strategic Traps",
    "ai_ml_data": "AI, Machine Learning, Statistical Modeling & Production Data Science",
    "product_ux_design": "Product Design, UX, Usability, Human Factors & Behavioral Interfaces",
    "supply_chain_logistics": "Supply Chain, Aviation Safety, Maritime, Operations & Logistics",
    "energy_hardware_ee": "Electrical Engineering, Power Grids, Batteries, Materials & Thermal Design",
    "economics_macro_policy": "Macroeconomics, Price Controls, Taxation, Trade & Public Policy",
    "agriculture_food_ecology": "Food Safety, Agriculture, Ecosystems, Monoculture & Hospitality",
    "personal_finance_career": "Personal Finance, Debt, Scams, Taxes & Freelance/Client Risk",
    "education_performance": "Learning, Athletics/Injury, Academia, Cognitive Biases & Peak Performance",
    "military_geopolitics": "Military Strategy, Intelligence Failures, Logistics & Institutional Collapse",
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
for dom_key in BATCH_A_DOMAINS:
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

log(f"Batch A: {len(shards)} shards across 12 NEW domains.")

async def mine_shard(shard_tuple):
    dom_key, s_idx, chunk = shard_tuple
    dom_label = BATCH_A_DOMAINS[dom_key]
    raw_block = format_shard(chunk)
    prompt = f"""You are a ruthless First-Principles Negative-Space Miner compiling a compressed encyclopedia of HUMAN EXPERIENCE = WHAT NOT TO DO + EXACT CONTEXT.

Domain: {dom_label} (`{dom_key}`, shard {s_idx})

Extract EVERY concrete, sharp, non-obvious NEGATIVE CONSTRAINT ("what you MUST NOT do") strictly grounded in the primary artifacts below. Aim for 12 to 22 high-density constraints from this shard (extract multiple distinct constraints from rich artifacts if they reveal separate failure mechanisms).

STRICT ANTI-GENERALITY RULES:
1. ZERO GENERIC ADVICE! Never emit platitudes ("be careful", "communicate well", "diversify", "test thoroughly", "stay disciplined"). Every `dont` MUST name a specific action, design choice, structural trap, mathematical/physical assumption, or tactical blunder (`NEVER ...` or `DO NOT ...`).
2. MANDATORY CONTEXT (`when`): Exact regime, stage, scale, physical/legal/economic/social boundary condition where this breaks.
3. MANDATORY MECHANISM (`why_it_breaks`): Exact causal chain (physics, crypto, economics, game theory, human factors, biology, law) of HOW doing this fails. Reject any artifact that states only an outcome with no mechanism (increment `rejected_generic_count`).
4. MANDATORY PROOF (`proof`) + EXACT `source_url` from the artifacts below. NEVER fabricate URLs or facts!
5. `signal_tier`:
   - `S`: Mathematical/game-theoretic theorem, physical/engineering failure law, cryptographic break, aviation/nuclear/structural accident, legal/tax rule.
   - `A`: Repeated empirical business, ML/data, UX, supply-chain, freelance, or historical failure.
   - `B`: Empirical cognitive, behavioral, learning, or athletic/social failure mechanism.
6. Crisp, razor-sharp English. Zero fluff.

PRIMARY ARTIFACTS:
{raw_block}
"""
    return await agent(
        prompt,
        schema=MINER_SCHEMA,
        role=f"Mine {dom_key} #{s_idx}",
        model="flash",
    )

phase("Wave 2 Batch A: 12 New Domains Mining Swarm")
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

(DATA / "raw_mined_w2_batchA.json").write_text(json.dumps({
    "total_constraints": len(all_constraints),
    "total_rejected_noise": total_rejected,
    "by_domain": by_domain,
    "constraints": all_constraints,
}, indent=2, ensure_ascii=False))

log(f"BATCH A MINED: {len(all_constraints)} constraints (rejected {total_rejected} noise)")
for d, cnt in sorted(by_domain.items()):
    log(f"  {d:26s}: {cnt}")
print(f"BATCH A DONE: {len(all_constraints)}")
