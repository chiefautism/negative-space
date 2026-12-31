#!/usr/bin/env python3
"""Query the Negative-Space constraint corpus or compile a Constraint Cage for any goal."""
import argparse
import json
import math
import re
from collections import Counter
from pathlib import Path

DATA_PATH = Path(__file__).parent / "data" / "constraints.jsonl"

def tokenize(text):
    return [w for w in re.findall(r"[a-z0-9_]+", (text or "").lower()) if len(w) > 2]

def load_all():
    if not DATA_PATH.exists():
        raise SystemExit(f"Corpus not found at {DATA_PATH}. Run harvest.py -> swarm_mine.py -> build_corpus.py first.")
    return [json.loads(line) for line in DATA_PATH.read_text(encoding="utf-8").splitlines() if line.strip()]

def bm25_rank(docs, query_str, top_k=12):
    q_toks = tokenize(query_str)
    if not q_toks:
        return docs[:top_k]
    doc_toks = [
        tokenize(" ".join([d["domain"], d["subdomain"], d["dont"], d["when"], d["why_it_breaks"], d["proof"]]))
        for d in docs
    ]
    N = len(docs)
    avgdl = sum(len(t) for t in doc_toks) / max(N, 1)
    df = Counter()
    for toks in doc_toks:
        for w in set(toks):
            df[w] += 1
    k1, b = 1.5, 0.75
    scored = []
    for d, toks in zip(docs, doc_toks):
        tf = Counter(toks)
        dl = len(toks) or 1
        score = 0.0
        for w in q_toks:
            if w not in tf:
                continue
            idf = math.log((N - df[w] + 0.5) / (df[w] + 0.5) + 1.0)
            score += idf * (tf[w] * (k1 + 1)) / (tf[w] + k1 * (1 - b + b * dl / avgdl))
        # slight boost for Tier S
        if score > 0 and d.get("signal_tier") == "S":
            score *= 1.15
        if score > 0:
            scored.append((score, d))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [d for _, d in scored[:top_k]]

def main():
    ap = argparse.ArgumentParser(description="Query Negative-Space constraints or emit a Constraint Cage.")
    ap.add_argument("--domain", help="Filter by domain slug (e.g. math, sales, dating_social, law_contracts)")
    ap.add_argument("--tier", choices=["S", "A", "B"], help="Filter by signal tier")
    ap.add_argument("--search", help="Case-insensitive substring search")
    ap.add_argument("--cage", help="Compile a BM25-matched Constraint Cage prompt block for a target goal/problem")
    ap.add_argument("--top", "--limit", dest="limit", type=int, default=15, help="Max results (default 15)")
    ap.add_argument("--json", action="store_true", help="Emit JSON output")
    args = ap.parse_args()

    docs = load_all()
    if args.domain:
        docs = [d for d in docs if d["domain"] == args.domain]
    if args.tier:
        docs = [d for d in docs if d["signal_tier"] == args.tier]

    if args.cage:
        hits = bm25_rank(docs, args.cage, top_k=args.limit)
        if args.json:
            print(json.dumps(hits, indent=2, ensure_ascii=False))
            return
        print(f"# CONSTRAINT CAGE FOR: {args.cage}")
        print(f"# Matched {len(hits)} verified negative-space walls. Every candidate solution MUST survive all walls below.\n")
        for h in hits:
            print(f"[{h['id']}] ({h['domain']} / {h['subdomain']} | Tier {h['signal_tier']})")
            print(f"  DON'T: {h['dont']}")
            print(f"  WHEN:  {h['when']}")
            print(f"  WHY:   {h['why_it_breaks']}")
            print(f"  PROOF: {h['proof']} ({h['source_url']})\n")
        return

    if args.search:
        q = args.search.lower()
        docs = [d for d in docs if q in json.dumps(d).lower()]

    hits = docs[:args.limit]
    if args.json:
        print(json.dumps(hits, indent=2, ensure_ascii=False))
        return
    print(f"Showing {len(hits)} of {len(docs)} matching constraints:\n")
    for h in hits:
        print(f"[{h['id']}] ({h['domain']} / {h['subdomain']} | Tier {h['signal_tier']})")
        print(f"  DON'T: {h['dont']}")
        print(f"  WHEN:  {h['when']}")
        print(f"  WHY:   {h['why_it_breaks']}")
        print(f"  PROOF: {h['proof']} ({h['source_url']})\n")

if __name__ == "__main__":
    main()
