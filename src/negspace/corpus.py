"""Core loader, weighted BM25 ranker, CEGIS writeback, and Constraint Cage formatter (zero dependencies)."""
from __future__ import annotations

import json
import math
import re
from collections import Counter
from pathlib import Path
from typing import Any


def repo_root() -> Path:
    """Locate repository root containing data/constraints.jsonl."""
    here = Path(__file__).resolve()
    for p in (here.parents[2], Path.cwd()):
        if (p / "data" / "constraints.jsonl").exists():
            return p
    raise FileNotFoundError("Could not locate data/constraints.jsonl from package or working directory.")


def classify_source_kind(source_url: str) -> str:
    return "encyclopedia" if "wikipedia.org" in (source_url or "").lower() else "primary_blood"


def load_constraints(path: Path | None = None) -> list[dict[str, Any]]:
    data_path = path or (repo_root() / "data" / "constraints.jsonl")
    out: list[dict[str, Any]] = []
    for line in data_path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        rec = json.loads(line)
        if "source_kind" not in rec:
            rec["source_kind"] = classify_source_kind(rec.get("source_url", ""))
        out.append(rec)
    return out


def _stem(w: str) -> str:
    for suf in ("ingly", "ation", "ments", "ness", "ings", "ment", "tion", "able", "ible", "ing", "ies", "ied", "ed", "es", "ly", "s"):
        if len(w) > len(suf) + 3 and w.endswith(suf):
            return w[: -len(suf)]
    return w


def tokenize(text: str) -> list[str]:
    raw = [w for w in re.findall(r"[a-z0-9_]+", (text or "").lower()) if len(w) > 2]
    # Keep both exact tokens and light stems so technical identifiers + inflections both hit
    out: list[str] = []
    for w in raw:
        out.append(w)
        st = _stem(w)
        if st != w:
            out.append(st)
    return out


def bm25_rank(
    docs: list[dict[str, Any]],
    query: str,
    top_k: int = 15,
    primary_only: bool = False,
) -> list[dict[str, Any]]:
    if primary_only:
        docs = [d for d in docs if d.get("source_kind", classify_source_kind(d.get("source_url", ""))) == "primary_blood"]
    q_toks = list(dict.fromkeys(tokenize(query)))
    if not q_toks:
        return docs[:top_k]

    doc_toks = [
        tokenize(
            " ".join(
                [
                    d.get("pillar", ""),
                    d.get("domain", ""),
                    d.get("subdomain", ""),
                    d.get("subdomain", ""),
                    d.get("dont", ""),
                    d.get("dont", ""),
                    d.get("when", ""),
                    d.get("when", ""),
                    d.get("why_it_breaks", ""),
                    d.get("proof", ""),
                ]
            )
        )
        for d in docs
    ]
    n_docs = len(docs)
    avgdl = sum(len(t) for t in doc_toks) / max(n_docs, 1)
    df: Counter[str] = Counter()
    for toks in doc_toks:
        for w in set(toks):
            df[w] += 1

    k1, b = 1.5, 0.75
    n_q = max(len(q_toks), 1)
    scored: list[tuple[float, dict[str, Any]]] = []
    for d, toks in zip(docs, doc_toks):
        tf = Counter(toks)
        dl = len(toks) or 1
        score = 0.0
        matched = 0
        for w in q_toks:
            if w not in tf:
                continue
            matched += 1
            idf = math.log((n_docs - df[w] + 0.5) / (df[w] + 0.5) + 1.0)
            score += idf * (tf[w] * (k1 + 1)) / (tf[w] + k1 * (1 - b + b * dl / avgdl))
        if score > 0:
            # Coordination boost: reward matching multiple distinct query concepts over single-term homonyms
            score *= 0.4 + 0.6 * (matched / n_q)
            if d.get("signal_tier") == "S":
                score *= 1.15
            kind = d.get("source_kind", classify_source_kind(d.get("source_url", "")))
            score *= 1.25 if kind == "primary_blood" else 0.72
            scored.append((score, d))

    scored.sort(key=lambda x: x[0], reverse=True)
    return [d for _, d in scored[:top_k]]


def append_constraint(record: dict[str, Any], path: Path | None = None) -> dict[str, Any]:
    """Validate and append a newly discovered CEGIS/failure wall to data/constraints.jsonl."""
    data_path = path or (repo_root() / "data" / "constraints.jsonl")
    required = ("id", "pillar", "domain", "subdomain", "signal_tier", "dont", "when", "why_it_breaks", "proof", "source_url")
    missing = [k for k in required if not str(record.get(k, "")).strip()]
    if missing:
        raise ValueError(f"Missing required constraint fields: {missing}")
    if record["signal_tier"] not in ("S", "A", "B"):
        raise ValueError("signal_tier must be one of S, A, B")
    if not str(record["source_url"]).startswith(("http://", "https://")):
        raise ValueError("source_url must start with http:// or https://")
    existing = load_constraints(data_path)
    if any(r["id"] == record["id"] for r in existing):
        raise ValueError(f"Duplicate constraint id: {record['id']}")
    clean = {
        "id": record["id"].strip(),
        "pillar": record["pillar"].strip(),
        "domain": record["domain"].strip(),
        "subdomain": record["subdomain"].strip(),
        "signal_tier": record["signal_tier"].strip(),
        "source_kind": record.get("source_kind") or classify_source_kind(record["source_url"]),
        "dont": record["dont"].strip(),
        "when": record["when"].strip(),
        "why_it_breaks": record["why_it_breaks"].strip(),
        "proof": record["proof"].strip(),
        "source_url": record["source_url"].strip(),
    }
    with data_path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(clean, ensure_ascii=False) + "\n")
    return clean


def format_wall(w: dict[str, Any]) -> str:
    kind = w.get("source_kind", classify_source_kind(w.get("source_url", "")))
    tag = "PRIMARY" if kind == "primary_blood" else "ENCYC"
    return (
        f"[{w['id']}] ({w['domain']} / {w['subdomain']} | Tier {w['signal_tier']} | {tag})\n"
        f"  DON'T: {w['dont']}\n"
        f"  WHEN:  {w['when']}\n"
        f"  WHY:   {w['why_it_breaks']}\n"
        f"  PROOF: {w['proof']} ({w['source_url']})"
    )


def format_cage(walls: list[dict[str, Any]]) -> str:
    return "\n\n".join(format_wall(w) for w in walls)
