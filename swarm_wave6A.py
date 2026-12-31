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

DOMAINS_6A = {
    "surgery_clinical_diagnostics": "Surgery, Anesthesiology, Emergency Medicine & Clinical Diagnostic Traps",
    "dentistry_ophthalmology_derm": "Dentistry, Ophthalmology, Dermatology & Specialized Procedures",
    "veterinary_animal_husbandry": "Veterinary Medicine, Pets, Livestock Biosecurity & Aquaculture",
    "metallurgy_welding_machining_cnc": "Metallurgy, Welding, CNC Machining, Casting & Corrosion",
    "optics_lasers_photonics": "Optics, Lasers, Photonics, Fiber & Imaging Physics",
    "semiconductors_vlsi_asic": "Semiconductors, VLSI, ASIC Tape-Out, CDC, Timing & Yield",
    "gpu_hpc_distributed_ml_infra": "GPU Kernels, HPC, Cache/NUMA, Distributed Training & Silent Data Corruption",
    "aviation_piloting_atc": "Piloting, IFR/IMC, Aerodynamics, Stall/Spin, Icing & ATC Human Factors",
    "rail_transit_high_speed": "Railways, Track Buckling, Signaling, Freight & High-Speed Transit",
    "oil_gas_offshore_pipelines": "Oil & Gas Drilling, Offshore Platforms, H2S, Blowouts & Pipelines",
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
for dom_key in DOMAINS_6A:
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

log(f"Wave 6A: {len(shards)} parallel shards across domains 66-75.")

async def mine_shard(t):
    dom_key, s_idx, chunk = t
    dom_label = DOMAINS_6A[dom_key]
    raw_block = format_shard(chunk)
    prompt = f"""You are a ruthless First-Principles Negative-Space Miner compiling a compressed encyclopedia of HUMAN EXPERIENCE = WHAT NOT TO DO + EXACT CONTEXT.

Domain: {dom_label} (`{dom_key}`, shard {s_idx})

Extract EVERY concrete, sharp, non-obvious NEGATIVE CONSTRAINT ("what you MUST NOT do") strictly grounded in the primary records below. Aim for 16 to 26 ultra-dense constraints from this shard.

STRICT ANTI-GENERALITY RULES:
1. ZERO GENERIC ADVICE! Every `dont` MUST name a specific surgical, clinical, veterinary, metallurgical, laser/optical, VLSI/timing, GPU/HPC, aerodynamic, railway, or oil/pipeline mistake (`NEVER ...` or `DO NOT ...`).
2. MANDATORY CONTEXT (`when`): Exact regime, material, species, frequency, altitude, voltage, temperature, or clinical presentation where this wall activates.
3. MANDATORY MECHANISM (`why_it_breaks`): Exact physical, biological, chemical, or architectural causal chain. Reject vague records (increment `rejected_generic_count`).
4. MANDATORY PROOF (`proof`) + EXACT `source_url` copied verbatim from below. Name the exact syndrome, disaster, defect, or phenomenon — NEVER write "Record 3" or "Artifact 3". NEVER fabricate URLs!
5. `signal_tier`: `S` (hard physical/medical/chemical/VLSI/aviation/rail/pipeline law or fatal failure) | `A` (empirical clinical/industrial/HPC failure) | `B` (human-factors/diagnostic cognitive trap).
6. Crisp, dense English. Zero fluff.

PRIMARY RECORDS:
{raw_block}
"""
    return await agent(prompt, schema=MINER_SCHEMA, role=f"Mine 6A {dom_key} #{s_idx}", model="flash")

phase("Wave 6A Mega-Swarm: Domains 66-75")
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

(DATA / "raw_mined_w6A.json").write_text(json.dumps({
    "total_constraints": len(all_constraints),
    "total_rejected_noise": total_rejected,
    "by_domain": by_domain,
    "constraints": all_constraints,
}, indent=2, ensure_ascii=False))

log(f"WAVE 6A MINED: {len(all_constraints)} constraints (rejected {total_rejected} noise)")
for d, cnt in sorted(by_domain.items()):
    log(f"  {d:42s}: {cnt}")
print(f"WAVE 6A DONE: {len(all_constraints)}")
