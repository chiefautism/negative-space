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
    "archive_arxiv_crypto_systems": ("arXiv Cryptography (ZK/FHE/MPC) & Distributed Systems Attacks/Bugs", "programming"),
    "archive_arxiv_ml_quant": ("arXiv ML/RL Failure Modes & Quant Finance Backtesting Traps", "ai_ml_data"),
    "archive_fda_drug_recalls": ("Live openFDA Drug Enforcement Recalls (Pharma Manufacturing & QA)", "bio_medicine"),
    "archive_clinicaltrials_safety": ("Live ClinicalTrials.gov Safety/Toxicity/Futility Terminations", "bio_medicine"),
    "archive_sec_edgar_defaults": ("Live SEC EDGAR 8-K Event-of-Default & Chapter 11 Bankruptcy Filings", "business_bankruptcy"),
    "archive_hn_war_stories": ("Live Hacker News Ask-HN Mistakes, Outages & Career/Startup War Stories", "programming"),
}

def format_shard(items, max_chars=34000):
    out = []
    total = 0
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
for arch_key, (label, default_dom) in ARCHIVES.items():
    p = RAW / f"{arch_key}.json"
    if not p.exists():
        continue
    items = json.loads(p.read_text())
    if not items:
        continue
    n_shards = 3 if len(items) >= 30 else (2 if len(items) >= 14 else 1)
    chunk_size = math.ceil(len(items) / n_shards)
    for s_idx in range(n_shards):
        chunk = items[s_idx * chunk_size : (s_idx + 1) * chunk_size]
        if chunk:
            shards.append((arch_key, label, s_idx + 1, chunk))

log(f"Wave 3C Deep Archive Vacuum: {len(shards)} parallel shards across 6 live archives.")

async def mine_archive(t):
    arch_key, label, s_idx, chunk = t
    raw_block = format_shard(chunk)
    prompt = f"""You are a ruthless First-Principles Negative-Space Miner vacuuming REAL RAW ARCHIVES (arXiv papers, FDA drug recalls, ClinicalTrials safety terminations, SEC EDGAR bankruptcy defaults, and HN practitioner war stories).

Archive: {label} (`{arch_key}`, shard {s_idx})

Extract EVERY concrete, falsifiable, non-obvious NEGATIVE CONSTRAINT ("what you MUST NOT do") strictly grounded in the records below. Aim for 12 to 22 high-density constraints. Assign each constraint to the EXACT best-matching `domain` from the schema enum!

STRICT ANTI-GENERALITY RULES:
1. ZERO GENERIC ADVICE! Reject pure symptom-only recalls ("failed potency spec" with no root cause), pure null trials with no mechanism, or vague HN anecdotes — increment `rejected_generic_count`.
2. MANDATORY CONTEXT (`when`): Exact regime, molecule/dosage/protocol/covenant/architecture/market condition where the failure activates.
3. MANDATORY MECHANISM (`why_it_breaks`): Exact causal chain (chemistry, cryptography, finance, systems, biology, incentives).
4. MANDATORY PROOF (`proof`) + EXACT `source_url` from the records below. Name the exact paper, recall number, NCT ID, SEC company, or HN thread — NEVER write "Record 3" or "Artifact 3". NEVER fabricate URLs!
5. `signal_tier`: `S` (arXiv crypto/math/systems proof, FDA/ClinicalTrials safety mechanism, SEC default/covenant) | `A` (empirical startup/career/engineering war story) | `B` (behavioral/social).

RAW ARCHIVE RECORDS:
{raw_block}
"""
    return await agent(
        prompt,
        schema=MINER_SCHEMA,
        role=f"Mine 3C {arch_key.replace('archive_', '')} #{s_idx}",
        model="flash",
    )

phase("Wave 3C Mega-Swarm: Live Deep Archives Vacuum")
results = await parallel(shards, mine_archive)

all_constraints = []
total_rejected = 0
by_domain = {}
for res in results:
    total_rejected += res.get("rejected_generic_count", 0)
    for c in res.get("constraints", []):
        dom = c["domain"]
        all_constraints.append(c)
        by_domain[dom] = by_domain.get(dom, 0) + 1

(DATA / "raw_mined_w3C.json").write_text(json.dumps({
    "total_constraints": len(all_constraints),
    "total_rejected_noise": total_rejected,
    "by_domain": by_domain,
    "constraints": all_constraints,
}, indent=2, ensure_ascii=False))

log(f"WAVE 3C ARCHIVES MINED: {len(all_constraints)} constraints (rejected {total_rejected} noise)")
for d, cnt in sorted(by_domain.items(), key=lambda x: -x[1]):
    log(f"  {d:35s}: {cnt}")
print(f"WAVE 3C DONE: {len(all_constraints)}")
