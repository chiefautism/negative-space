#!/usr/bin/env python3
"""
Build structured Domain Experience Trees (trees/*.md) by hanging canonical constraints
from data/constraints.jsonl onto real practitioner decision/metrics trees (plus STPA
failure-mode tags) using data/tree_maps.json.
"""
from __future__ import annotations

import json
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
TREES_DIR = ROOT / "trees"

TREE_SPECS = {
    "sales": {
        "title": "B2B Sales, Pricing & Revenue Architecture",
        "regime": "Regime A — Metric Exists (Winning by Design Bowtie + David Skok SaaS Unit Economics)",
        "backbone": "Awareness / ICP → Outbound → Discovery → Demo / POC → Pricing & Packaging → Negotiation & Close → Commit→Onboard Handoff → Retention & Expansion",
        "nodes": [
            ("01_icp_positioning", "1. ICP, Positioning & Category Messaging", "ICP Fit %, Inbound Conversion %, Message-Market Fit"),
            ("02_outbound_pipeline", "2. Outbound, Cold Calling & Pipeline Generation", "Qualified Pipeline $, Reply Rate %, Outbound CAC"),
            ("03_discovery_qualification", "3. Discovery, Multi-Threading & Qualification", "SQL→Opp %, Economic-Buyer Access %, Forecast Accuracy"),
            ("04_demo_poc_product_fit", "4. Demo, POC, Free Trial & Enterprise Product Fit", "POC Win Rate %, Sales Cycle Days, Technical Sign-Off"),
            ("05_pricing_packaging", "5. Pricing Architecture, Packaging & Unit Economics", "ACV, Gross Margin %, LTV/CAC, Bracket Economics"),
            ("06_negotiation_closing", "6. Negotiation, Discounting, Procurement & Comp", "Close Rate %, Realized Discount %, Cash Upfront %"),
            ("07_handoff_onboarding_impact", "7. Sales→CS Handoff (Leaky Knot) & Time-to-Impact", "TTFV Days, First-Value Attainment %, 90-Day Churn"),
            ("08_retention_expansion_scale", "8. Retention, Churn, Expansion & Cash-Flow Scaling", "NRR %, Logo Retention %, CAC Payback Months"),
        ],
    },
    "fundraising_vc_ma": {
        "title": "Venture Capital, Cap Tables, Governance & M&A",
        "regime": "Regime A — Metric Exists (Founder Ownership, Enterprise Value, Cash Survival & Exit Proceeds)",
        "backbone": "Co-Founder Split → Seed / SAFEs → Priced Rounds & Board → Accounting & Audits → M&A & Fiduciary Duties → Distressed / LBO / Ch.11",
        "nodes": [
            ("01_cofounder_incorporation", "1. Co-Founder Split, Vesting, IP & Incorporation", "Clean Title, Founder Alignment, Dead-Equity Risk"),
            ("02_seed_safes_dilution", "2. Seed Rounds, SAFEs, Convertibles & Dilution", "Post-Money Ownership %, Valuation Cap Overhang"),
            ("03_priced_rounds_governance", "3. Priced Rounds, Liquidation Prefs, Board & Control", "Control Thresholds, Preference Stack, Down-Round Risk"),
            ("04_accounting_reporting_audits", "4. Financial Accounting, Warrants, Taxes & Restatements", "Audit Cleanliness, Item 4.02 Risk, QSBS Eligibility"),
            ("05_ma_diligence_structuring", "5. M&A Valuation, Diligence, Earnouts & Delaware Duties", "Net Exit Proceeds, Earnout Realization, Litigation Exposure"),
            ("06_distressed_lbo_restructuring", "6. Distressed Debt, LBOs, Section 363 & Chapter 11", "Liquidity Runway, Covenant Headroom, Recovery Priority"),
        ],
    },
    "cryptography_math_protocols": {
        "title": "Cryptographic Protocols, ZK Circuits, FHE & Implementation Security",
        "regime": "Regime A — Code-Provable Dominant (95% Provable via PoC / ZK Witness / ProVerif / SageMath)",
        "backbone": "Entropy & Keys → Symmetric/AEAD/Hash → Curves & Signatures → Protocols/TLS/MPC → ZK Circuits & Fiat-Shamir → FHE/Lattice/PQC → Side-Channels & Impl",
        "nodes": [
            ("01_entropy_keys_lifecycle", "1. Entropy, CSPRNG, Nonces & Key Lifecycle", "Indistinguishability, Zero Nonce Collision, Forward Secrecy"),
            ("02_symmetric_aead_hash_kdf", "2. Symmetric Ciphers, AEAD, Hashing, MACs & KDFs", "IND-CCA2 / Key Commitment, Forgery Bound"),
            ("03_asymmetric_curves_signatures", "3. RSA, Elliptic Curves, Pairings & Signatures", "EUF-CMA Security, Subgroup Validity, Zero Malleability"),
            ("04_protocols_tls_mpc_tss", "4. Network Protocols, TLS/QUIC, X.509, MPC & TSS", "Session Binding, Replay Immunity, Malicious-Majority Safety"),
            ("05_zk_circuits_fiat_shamir", "5. ZK Arithmetic Circuits, Soundness & Fiat-Shamir", "Zero Under-Constrained Witnesses, Transcript Completeness"),
            ("06_fhe_lattice_pqc", "6. FHE (CKKS/BFV/TFHE), Lattices & Post-Quantum Crypto", "IND-CPA-D Noise Budget, Lattice Reduction Margin"),
            ("07_side_channels_impl_perf", "7. Constant-Time Impl, Fault Injection, Hardware & Libs", "Zero Secret-Dependent Timing/Cache/Power Leakage"),
        ],
    },
    "dating_social": {
        "title": "Social Dynamics, Attraction, Trust & Relationship Calibration",
        "regime": "Regime B — No Scalar Metric (Minimal Criterion + Authenticity Inside Viable Set; Anti-Cringe / Gottman)",
        "backbone": "First Impression & Status → Pacing & Investment → Attraction & Polarity → Boundaries & Self-Respect → Conflict (Four Horsemen) → Long-Term Trust & Attachment",
        "nodes": [
            ("01_first_impression_approach", "1. First Impression, Presence & Status Congruence", "Minimal Criterion: zero try-hard / socially uncalibrated opener"),
            ("02_texting_pacing_investment", "2. Texting, Pacing & Investment Symmetry", "Minimal Criterion: zero over-pursuit / premature certainty"),
            ("03_attraction_polarity_calibration", "3. Attraction, Polarity, Framing & Reactance", "Minimal Criterion: zero supplication / validation-chasing / reactance"),
            ("04_boundaries_self_respect", "4. Personal Boundaries, Ultimatums & Self-Respect", "Minimal Criterion: clear standards without coercive control"),
            ("05_conflict_communication_gottman", "5. Conflict, Repair & Gottman's Four Horsemen", "Minimal Criterion: zero contempt / defensiveness / pursuer-distancer spiral"),
            ("06_trust_commitment_longterm", "6. Attachment, Limerence, Equity & Long-Term Trust", "Minimal Criterion: reciprocal investment, reality-testing over fantasy"),
        ],
    },
}

STPA_LABELS = {
    "omitted": "STPA:OMITTED",
    "wrong_regime": "STPA:WRONG-REGIME",
    "bad_timing": "STPA:BAD-TIMING",
    "overdone": "STPA:OVERDONE",
}


def main() -> None:
    map_path = DATA / "tree_maps.json"
    if not map_path.exists():
        raise SystemExit(f"Missing {map_path}. Run classification workflow first.")
    tree_maps = json.loads(map_path.read_text(encoding="utf-8"))
    rows = [json.loads(l) for l in (DATA / "constraints.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    by_dom: dict[str, list[dict]] = defaultdict(list)
    for r in rows:
        by_dom[r["domain"]].append(r)

    TREES_DIR.mkdir(parents=True, exist_ok=True)
    index_lines = [
        "# Domain Experience Trees (`Metrics Tree / Minimal Criterion` + `Negative Space`)",
        "",
        "> Instead of reading a flat pile of disconnected `DON'T` walls, each flagship tree below hangs every verified wall in that domain directly onto its **real decision/metrics backbone** (with STPA failure-mode tags + epistemic `CODE-PROVABLE` / `INFORMAL-ONLY` badges) — covering both **Regime A (Metric Exists)** and **Regime B (No Scalar Metric / Minimal Criterion)**. See [`THESIS.md`](../THESIS.md).",
        "",
        "| Domain Tree | Regime | Walls Mapped | Diamond S3 | Code-Provable | Backbone |",
        "| :--- | :--- | ---: | ---: | ---: | :--- |",
    ]

    for dom, spec in TREE_SPECS.items():
        d_rows = by_dom[dom]
        valid_nodes = {n[0] for n in spec["nodes"]}
        fallback_node = spec["nodes"][0][0]
        by_node: dict[str, list[tuple[dict, str]]] = defaultdict(list)
        stpa_counts = Counter()
        for r in d_rows:
            entry = tree_maps.get(r["id"], {})
            node = entry.get("node", fallback_node)
            if node not in valid_nodes:
                node = fallback_node
            stpa = entry.get("stpa", "wrong_regime")
            if stpa not in STPA_LABELS:
                stpa = "wrong_regime"
            by_node[node].append((r, stpa))
            stpa_counts[stpa] += 1

        d_s3 = sum(1 for r in d_rows if r["surprisal"] >= 3)
        d_cp = sum(1 for r in d_rows if r["proof_mode"] == "code_provable")
        index_lines.append(
            f"| [**{spec['title']}**]({dom}.md) | {spec['regime'].split('(')[0].strip()} | **{len(d_rows)}** | {d_s3} | {d_cp} ({round(100*d_cp/max(len(d_rows),1),1)}%) | {spec['backbone']} |"
        )

        lines = [
            f"# {spec['title']} — Experience Tree (`{len(d_rows)}` walls · `{d_s3}` Diamond S3)",
            "",
            f"> **{spec['regime']}**  ",
            f"> **Backbone:** `{spec['backbone']}`  ",
            "> [← All Trees](README.md) · [Thesis](../THESIS.md) · [Epistemic Audit](../EPISTEMIC_AUDIT.md) · [Root](../README.md)",
            "",
            "## Coverage & Bottleneck Map (Spot Thin Nodes Immediately)",
            "",
            "| Stage / Node | Metric or Minimal Criterion | Walls | Diamond S3 | Code-Provable | Informal-Only |",
            "| :--- | :--- | ---: | ---: | ---: | ---: |",
        ]
        for n_slug, n_title, n_metric in spec["nodes"]:
            items = by_node[n_slug]
            n_s3 = sum(1 for r, _ in items if r["surprisal"] >= 3)
            n_cp = sum(1 for r, _ in items if r["proof_mode"] == "code_provable")
            n_inf = len(items) - n_cp
            anchor = n_title.lower().replace(" ", "-").replace(".", "").replace(",", "").replace("&", "").replace("→", "").replace("(", "").replace(")", "").replace("/", "").replace("--", "-")
            lines.append(f"| **{n_title}** | {n_metric} | **{len(items)}** | {n_s3} | {n_cp} | {n_inf} |")

        lines += [
            "",
            f"**STPA Failure Distribution:** `OMITTED`={stpa_counts['omitted']} · `WRONG-REGIME`={stpa_counts['wrong_regime']} · `BAD-TIMING`={stpa_counts['bad_timing']} · `OVERDONE`={stpa_counts['overdone']}",
            "",
            "---",
            "",
        ]

        for n_slug, n_title, n_metric in spec["nodes"]:
            items = sorted(
                by_node[n_slug],
                key=lambda pair: (
                    0 if pair[0]["surprisal"] >= 3 else 1,
                    0 if pair[0]["signal_tier"] == "S" else (1 if pair[0]["signal_tier"] == "A" else 2),
                    pair[0]["id"],
                ),
            )
            n_s3 = sum(1 for r, _ in items if r["surprisal"] >= 3)
            lines.append(f"## {n_title} (`{len(items)}` walls · `{n_s3}` Diamond S3)")
            lines.append(f"> **Target / Criterion:** {n_metric}")
            lines.append("")
            for r, stpa in items:
                s_badge = "DIAMOND-S3" if r["surprisal"] >= 3 else "SCAR-S2"
                ep_badge = f"CODE-PROVABLE:{r['proof_harness']}" if r["proof_mode"] == "code_provable" else "INFORMAL-ONLY"
                stpa_badge = STPA_LABELS[stpa]
                lines.append(f"### `{r['id']}` — {r['subdomain']} (`{s_badge}` · `{ep_badge}` · `{stpa_badge}`)")
                lines.append(f"- **DON'T:** {r['dont']}")
                lines.append(f"- **WHEN:** {r['when']}")
                lines.append(f"- **WHY:** {r['why_it_breaks']}")
                lines.append(f"- **PROOF:** {r['proof']} ([source]({r['source_url']}))")
                lines.append("")

        (TREES_DIR / f"{dom}.md").write_text("\n".join(lines), encoding="utf-8")

    (TREES_DIR / "README.md").write_text("\n".join(index_lines) + "\n", encoding="utf-8")
    print(f"BUILT {len(TREE_SPECS)} FLAGSHIP EXPERIENCE TREES in trees/")


if __name__ == "__main__":
    main()
