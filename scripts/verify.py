#!/usr/bin/env python3
"""Strict CI integrity verifier for negative-space v3.4.0 (pure data + YAML compiler + anti-injection hygiene)."""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from negspace.corpus import (  # noqa: E402
    format_cage_yaml,
    query_cage,
    render_claude_rule,
    render_cursor_mdc,
    render_skill_md,
)

DATA_JSONL = ROOT / "data" / "constraints.jsonl"
CODE_PROVABLE_JSONL = ROOT / "data" / "code_provable.jsonl"
INFORMAL_JSONL = ROOT / "data" / "informal.jsonl"
DIAMOND_JSONL = ROOT / "data" / "diamond.jsonl"
ORACLE_JSONL = ROOT / "data" / "oracle_routes.jsonl"
MANIFEST = ROOT / "data" / "manifest.json"
README = ROOT / "README.md"
LLMS = ROOT / "llms.txt"
EPISTEMIC_AUDIT = ROOT / "EPISTEMIC_AUDIT.md"

# Anti-AI-Hulud security gate: reject hidden Unicode tags, BiDi overrides, zero-width smuggling, and HTML comment payloads
FORBIDDEN_INJECTION_RE = re.compile(
    r"[\u200B-\u200F\u202A-\u202E\u2066-\u2069\uFEFF\U000E0000-\U000E007F]|<!--"
)

REQUIRED = {
    "id",
    "pillar",
    "domain",
    "subdomain",
    "signal_tier",
    "source_kind",
    "verifiability",
    "proof_mode",
    "proof_harness",
    "surprisal",
    "scope",
    "dont",
    "when",
    "why_it_breaks",
    "proof",
    "source_url",
}

VALID_PROOF_HARNESSES = {
    "exploit_poc_repro",
    "ml_eval_repro",
    "python_math_sim",
    "lean4_math",
    "physics_fea_sim",
    "zk_circuit_poc",
    "crypto_poc_script",
    "tla_dst_chaos",
    "sql_db_repro",
    "spice_ee_sim",
    "monte_carlo_quant",
    "z3_smt",
    "proverif_tamarin",
}

ORACLE_REQUIRED = {
    "id",
    "pillar",
    "domain",
    "subdomain",
    "oracle_tool",
    "surprisal",
    "scope",
    "dont",
    "when",
    "why_it_breaks",
    "source_url",
}


def main() -> None:
    errors: list[str] = []
    for p in (DATA_JSONL, CODE_PROVABLE_JSONL, INFORMAL_JSONL, DIAMOND_JSONL, ORACLE_JSONL, MANIFEST):
        if not p.exists():
            sys.exit(f"Missing required data artifact: {p}")

    rows = [json.loads(line) for line in DATA_JSONL.read_text(encoding="utf-8").splitlines() if line.strip()]
    cp_rows = [json.loads(line) for line in CODE_PROVABLE_JSONL.read_text(encoding="utf-8").splitlines() if line.strip()]
    inf_rows = [json.loads(line) for line in INFORMAL_JSONL.read_text(encoding="utf-8").splitlines() if line.strip()]
    diamonds = [json.loads(line) for line in DIAMOND_JSONL.read_text(encoding="utf-8").splitlines() if line.strip()]
    oracles = [json.loads(line) for line in ORACLE_JSONL.read_text(encoding="utf-8").splitlines() if line.strip()]
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))

    if len(rows) != manifest.get("total_constraints"):
        errors.append(f"JSONL rows ({len(rows)}) != manifest total_constraints ({manifest.get('total_constraints')})")
    if len(oracles) != manifest.get("oracle_routes_count"):
        errors.append(f"Oracle routes ({len(oracles)}) != manifest oracle_routes_count ({manifest.get('oracle_routes_count')})")

    expected_diamonds = sum(1 for r in rows if r.get("surprisal") == 3)
    expected_cp = sum(1 for r in rows if r.get("proof_mode") == "code_provable")
    expected_inf = sum(1 for r in rows if r.get("proof_mode") == "informal_only")

    if len(diamonds) != expected_diamonds:
        errors.append(f"data/diamond.jsonl ({len(diamonds)}) != surprisal==3 rows ({expected_diamonds})")
    if len(cp_rows) != expected_cp:
        errors.append(f"data/code_provable.jsonl ({len(cp_rows)}) != code_provable rows ({expected_cp})")
    if len(inf_rows) != expected_inf:
        errors.append(f"data/informal.jsonl ({len(inf_rows)}) != informal_only rows ({expected_inf})")
    if len(cp_rows) + len(inf_rows) != len(rows):
        errors.append(f"Partition mismatch: code_provable ({len(cp_rows)}) + informal ({len(inf_rows)}) != total ({len(rows)})")

    seen_ids: set[str] = set()
    by_dom: Counter[str] = Counter()
    for i, r in enumerate(rows, 1):
        missing = REQUIRED - set(r.keys())
        if missing:
            errors.append(f"Row {i} missing keys: {missing}")
            continue
        cid = r["id"]
        if cid in seen_ids:
            errors.append(f"Duplicate ID: {cid}")
        seen_ids.add(cid)
        if r["signal_tier"] not in ("S", "A", "B"):
            errors.append(f"{cid}: invalid tier {r['signal_tier']}")
        if r["source_kind"] != "primary_blood" or "wikipedia.org" in str(r["source_url"]).lower():
            errors.append(f"{cid}: encyclopedia/Wikipedia entry leaked into 100% primary-blood corpus: {r['source_url']}")
        if r["verifiability"] not in ("non_formal", "partial_sim"):
            errors.append(f"{cid}: machine_oracle or invalid verifiability leaked into constraints.jsonl: {r['verifiability']}")
        pm = r["proof_mode"]
        ph = r["proof_harness"]
        if pm not in ("code_provable", "informal_only"):
            errors.append(f"{cid}: invalid proof_mode {pm}")
        elif pm == "code_provable" and ph not in VALID_PROOF_HARNESSES:
            errors.append(f"{cid}: code_provable missing valid proof_harness: {ph!r}")
        elif pm == "informal_only" and ph != "":
            errors.append(f"{cid}: informal_only must have empty proof_harness, got {ph!r}")
        if r["surprisal"] not in (2, 3):
            errors.append(f"{cid}: obvious surprisal={r['surprisal']} leaked into constraints.jsonl")
        if r["scope"] not in ("spec", "craft"):
            errors.append(f"{cid}: invalid scope {r['scope']}")
        if not str(r["source_url"]).startswith(("http://", "https://")):
            errors.append(f"{cid}: invalid source_url {r['source_url']}")
        if len(r["dont"]) < 20 or len(r["when"]) < 15 or len(r["why_it_breaks"]) < 30:
            errors.append(f"{cid}: shallow text")
        by_dom[r["domain"]] += 1

    seen_oracle_ids: set[str] = set()
    for i, o in enumerate(oracles, 1):
        missing = ORACLE_REQUIRED - set(o.keys())
        if missing:
            errors.append(f"Oracle row {i} missing keys: {missing}")
            continue
        oid = o["id"]
        if oid in seen_oracle_ids or oid in seen_ids:
            errors.append(f"Duplicate oracle ID: {oid}")
        seen_oracle_ids.add(oid)
        if not str(o["oracle_tool"]).strip():
            errors.append(f"{oid}: empty oracle_tool")

    rtxt = README.read_text(encoding="utf-8")
    ltxt = LLMS.read_text(encoding="utf-8")
    etx = EPISTEMIC_AUDIT.read_text(encoding="utf-8") if EPISTEMIC_AUDIT.exists() else ""

    if (ROOT / "domains").exists():
        errors.append("Redundant domains/ Markdown mirror directory still exists — pure-data repo stores data/*.jsonl only.")

    manifest_doms: set[str] = set()
    for pm in manifest.get("pillars", []):
        for de in pm.get("domains", []):
            dom = de["domain"]
            manifest_doms.add(dom)
            if f"`{dom}`" not in rtxt:
                errors.append(f"README.md missing domain slug `{dom}`")
            if f"`{dom}`" not in ltxt:
                errors.append(f"llms.txt missing domain slug `{dom}`")
            if f"`{dom}`" not in etx:
                errors.append(f"EPISTEMIC_AUDIT.md missing domain slug `{dom}`")

    if manifest_doms != set(by_dom.keys()):
        errors.append(f"Domain set mismatch: manifest={len(manifest_doms)} vs jsonl={len(by_dom)}")

    # Anti-AI-Hulud hygiene check: zero hidden Unicode tags, BiDi overrides, zero-width smuggling, or HTML comments
    for scan_path in (DATA_JSONL, ORACLE_JSONL, ROOT / "skill" / "SKILL.md"):
        raw_txt = scan_path.read_text(encoding="utf-8")
        m = FORBIDDEN_INJECTION_RE.search(raw_txt)
        if m:
            errors.append(f"Forbidden hidden Unicode / HTML comment token {m.group(0)!r} found in {scan_path.name}")

    # Spatio-Temporal YAML Compiler & Agent Exporter smoke verification
    sample_cage = query_cage(
        goal="SaaS checkout waitlist and subscription pricing",
        domains=["sales"],
        stage="pricing",
        top_k=12,
        root=ROOT,
    )
    if not sample_cage["walls"]:
        errors.append("Spatio-Temporal query_cage returned 0 walls for sales/pricing")
    else:
        y_wrapped = format_cage_yaml(
            sample_cage["walls"],
            sample_cage["deterministic_oracles"],
            goal="SaaS pricing",
            stage="pricing",
            wrapped=True,
        )
        if not (y_wrapped.startswith("<constraints ") and y_wrapped.endswith("</constraints>")):
            errors.append("format_cage_yaml missing <constraints>...</constraints> wrapper")
        y_raw = format_cage_yaml(
            sample_cage["walls"],
            sample_cage["deterministic_oracles"],
            goal="SaaS pricing",
            stage="pricing",
            wrapped=False,
        )
        try:
            import yaml  # type: ignore

            loader = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
            parsed = yaml.load(y_raw, Loader=loader)
            if not isinstance(parsed, dict) or len(parsed.get("walls") or []) != len(sample_cage["walls"]):
                errors.append("PyYAML parse mismatch on compiled cage YAML")
            # Validate YAML serialization across EVERY wall in the corpus (full 12k+ safety check)
            all_yaml = format_cage_yaml(rows, [], wrapped=False)
            parsed_all = yaml.load(all_yaml, Loader=loader)
            if not isinstance(parsed_all, dict) or len(parsed_all.get("walls") or []) != len(rows):
                errors.append("Full-corpus YAML round-trip count mismatch")
        except ImportError:
            pass

        claude_md = render_claude_rule(
            sample_cage["walls"], sample_cage["deterministic_oracles"], title="sales", paths=["**/*.ts"]
        )
        cursor_mdc = render_cursor_mdc(
            sample_cage["walls"], sample_cage["deterministic_oracles"], title="sales", globs=["**/*.ts"]
        )
        skill_md = render_skill_md(
            sample_cage["walls"], sample_cage["deterministic_oracles"], skill_name="negspace-sales", title="sales", domains=["sales"]
        )
        if "paths:" not in claude_md or "<constraints " not in claude_md:
            errors.append("render_claude_rule missing YAML paths: or <constraints>")
        if "globs:" not in cursor_mdc or "alwaysApply: false" not in cursor_mdc:
            errors.append("render_cursor_mdc missing YAML globs: or alwaysApply:")
        if "name: negspace-sales" not in skill_md or "description:" not in skill_md:
            errors.append("render_skill_md missing YAML frontmatter name/description")
        try:
            import yaml  # type: ignore

            loader = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
            for label, doc_txt in (("claude-rules", claude_md), ("cursor-mdc", cursor_mdc), ("skill", skill_md)):
                parts = doc_txt.split("---\n", 2)
                if len(parts) < 3 or not isinstance(yaml.load(parts[1], Loader=loader), dict):
                    errors.append(f"Invalid YAML frontmatter in {label}")
        except ImportError:
            pass

    for required_doc in ("THESIS.md", "SOURCES.md", "BENCHMARK.md", "EPISTEMIC_AUDIT.md", "trees/README.md", "skill/SKILL.md"):
        if not (ROOT / required_doc).exists():
            errors.append(f"Missing {required_doc}")

    stray = sorted(p.name for p in ROOT.glob("*.py"))
    if stray:
        errors.append(f"Stray root .py scripts detected (move to src/ or scripts/): {stray}")

    if errors:
        print(f"FAILED with {len(errors)} error(s):")
        for e in errors[:30]:
            print(" -", e)
        sys.exit(1)

    print(
        f"ALL CHECKS PASSED (v3.4.0): {len(rows):,} 100% primary-blood walls "
        f"({len(cp_rows):,} code_provable in code_provable.jsonl + {len(inf_rows):,} informal_only in informal.jsonl | "
        f"{len(diamonds):,} Diamond S3 in diamond.jsonl) + {len(oracles):,} Layer-0 CLI oracle routes "
        f"across {len(by_dom)} domains in {len(manifest['pillars'])} pillars + pure data (no domains/ bloat) + anti-injection & YAML verified."
    )


if __name__ == "__main__":
    main()
