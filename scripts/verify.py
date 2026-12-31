#!/usr/bin/env python3
"""Strict CI integrity verifier for negative-space v1.0."""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_JSONL = ROOT / "data" / "constraints.jsonl"
ORACLE_JSONL = ROOT / "data" / "oracle_routes.jsonl"
MANIFEST = ROOT / "data" / "manifest.json"
README = ROOT / "README.md"
LLMS = ROOT / "llms.txt"

REQUIRED = {
    "id",
    "pillar",
    "domain",
    "subdomain",
    "signal_tier",
    "source_kind",
    "verifiability",
    "surprisal",
    "scope",
    "dont",
    "when",
    "why_it_breaks",
    "proof",
    "source_url",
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
    if not DATA_JSONL.exists() or not MANIFEST.exists() or not ORACLE_JSONL.exists():
        sys.exit("Missing data/constraints.jsonl, data/oracle_routes.jsonl, or data/manifest.json")

    rows = [json.loads(line) for line in DATA_JSONL.read_text(encoding="utf-8").splitlines() if line.strip()]
    oracles = [json.loads(line) for line in ORACLE_JSONL.read_text(encoding="utf-8").splitlines() if line.strip()]
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))

    if len(rows) != manifest.get("total_constraints"):
        errors.append(f"JSONL rows ({len(rows)}) != manifest total_constraints ({manifest.get('total_constraints')})")
    if len(oracles) != manifest.get("oracle_routes_count"):
        errors.append(f"Oracle routes ({len(oracles)}) != manifest oracle_routes_count ({manifest.get('oracle_routes_count')})")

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
        if r["source_kind"] not in ("primary_blood", "encyclopedia"):
            errors.append(f"{cid}: invalid source_kind {r['source_kind']}")
        if r["verifiability"] not in ("non_formal", "partial_sim"):
            errors.append(f"{cid}: machine_oracle or invalid verifiability leaked into constraints.jsonl: {r['verifiability']}")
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

    manifest_doms: set[str] = set()
    for pm in manifest.get("pillars", []):
        p_readme = ROOT / "domains" / pm["slug"] / "README.md"
        if not p_readme.exists():
            errors.append(f"Missing {p_readme}")
        for de in pm.get("domains", []):
            dom = de["domain"]
            manifest_doms.add(dom)
            dp = ROOT / de["path"]
            if not dp.exists():
                errors.append(f"Missing {de['path']}")
                continue
            found_ids = re.findall(r"^### `([A-Z]+-\d+)`", dp.read_text(encoding="utf-8"), re.M)
            if len(found_ids) != by_dom[dom]:
                errors.append(f"{de['path']} has {len(found_ids)} entries, expected {by_dom[dom]}")
            if de["path"] not in rtxt:
                errors.append(f"README.md missing link to {de['path']}")
            if de["path"] not in ltxt:
                errors.append(f"llms.txt missing link to {de['path']}")

    if manifest_doms != set(by_dom.keys()):
        errors.append(f"Domain set mismatch: manifest={len(manifest_doms)} vs jsonl={len(by_dom)}")

    for required_doc in ("SOURCES.md", "BENCHMARK.md", "skill/SKILL.md", "src/negspace/mcp_server.py"):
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
        f"ALL CHECKS PASSED: {len(rows):,} distilled non-formal walls + {len(oracles):,} CLI oracle routes "
        f"across {len(by_dom)} domains in {len(manifest['pillars'])} pillars + MCP + Skill + Benchmark + clean root."
    )


if __name__ == "__main__":
    main()
