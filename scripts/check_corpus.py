#!/usr/bin/env python3
"""Integrity checker for negative-space: validates JSONL/JSON/catalogs/README/llms.txt parity and schema."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_JSONL = ROOT / "data" / "constraints.jsonl"
DATA_JSON = ROOT / "data" / "constraints.json"
CATALOG = ROOT / "catalog"
README = ROOT / "README.md"
LLMS = ROOT / "llms.txt"

REQUIRED = {"id", "domain", "subdomain", "signal_tier", "dont", "when", "why_it_breaks", "proof", "source_url"}

def main():
    errors = []
    if not DATA_JSONL.exists() or not DATA_JSON.exists():
        sys.exit("Missing data/constraints.jsonl or data/constraints.json")

    rows = [json.loads(line) for line in DATA_JSONL.read_text(encoding="utf-8").splitlines() if line.strip()]
    jdata = json.loads(DATA_JSON.read_text(encoding="utf-8"))
    if len(rows) != len(jdata.get("constraints", [])):
        errors.append(f"JSONL ({len(rows)}) != JSON ({len(jdata.get('constraints', []))})")

    seen_ids = set()
    by_dom = {}
    for i, r in enumerate(rows, 1):
        missing = REQUIRED - set(r.keys())
        if missing:
            errors.append(f"Row {i} missing fields: {missing}")
            continue
        cid = r["id"]
        if cid in seen_ids:
            errors.append(f"Duplicate ID: {cid}")
        seen_ids.add(cid)
        if r["signal_tier"] not in ("S", "A", "B"):
            errors.append(f"{cid}: invalid tier {r['signal_tier']}")
        if not str(r["source_url"]).startswith(("http://", "https://")):
            errors.append(f"{cid}: invalid source_url {r['source_url']}")
        if len(r["dont"]) < 20 or len(r["when"]) < 15 or len(r["why_it_breaks"]) < 30:
            errors.append(f"{cid}: shallow text field")
        by_dom[r["domain"]] = by_dom.get(r["domain"], 0) + 1

    # Verify every domain catalog exists and contains every ID for that domain
    for dom, cnt in by_dom.items():
        cp = CATALOG / f"{dom}.md"
        if not cp.exists():
            errors.append(f"Missing catalog/{dom}.md")
            continue
        txt = cp.read_text(encoding="utf-8")
        found_ids = re.findall(r"^### `([A-Z]+-\d+)`", txt, re.M)
        if len(found_ids) != cnt:
            errors.append(f"catalog/{dom}.md has {len(found_ids)} entries, expected {cnt}")

    # Verify README and llms.txt reference every domain catalog
    rtxt = README.read_text(encoding="utf-8")
    ltxt = LLMS.read_text(encoding="utf-8")
    for dom in by_dom:
        if f"catalog/{dom}.md" not in rtxt:
            errors.append(f"README.md missing link to catalog/{dom}.md")
        if f"catalog/{dom}.md" not in ltxt:
            errors.append(f"llms.txt missing link to catalog/{dom}.md")

    if errors:
        print(f"FAILED with {len(errors)} error(s):")
        for e in errors[:30]:
            print(" -", e)
        sys.exit(1)

    print(f"ALL CHECKS PASSED: {len(rows)} unique verified constraints across {len(by_dom)} domains + JSON/JSONL + README + llms.txt.")

if __name__ == "__main__":
    main()
