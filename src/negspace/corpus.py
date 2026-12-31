"""Core loader, BM25 ranker, and Constraint Cage formatter (zero external dependencies)."""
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


def load_constraints(path: Path | None = None) -> list[dict[str, Any]]:
    data_path = path or (repo_root() / "data" / "constraints.jsonl")
    return [
        json.loads(line)
        for line in data_path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


def tokenize(text: str) -> list[str]:
    return [w for w in re.findall(r"[a-z0-9_]+", (text or "").lower()) if len(w) > 2]


def bm25_rank(docs: list[dict[str, Any]], query: str, top_k: int = 15) -> list[dict[str, Any]]:
    q_toks = tokenize(query)
    if not q_toks:
        return docs[:top_k]

    doc_toks = [
        tokenize(
            " ".join(
                [
                    d.get("pillar", ""),
                    d.get("domain", ""),
                    d.get("subdomain", ""),
                    d.get("dont", ""),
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
    scored: list[tuple[float, dict[str, Any]]] = []
    for d, toks in zip(docs, doc_toks):
        tf = Counter(toks)
        dl = len(toks) or 1
        score = 0.0
        for w in q_toks:
            if w not in tf:
                continue
            idf = math.log((n_docs - df[w] + 0.5) / (df[w] + 0.5) + 1.0)
            score += idf * (tf[w] * (k1 + 1)) / (tf[w] + k1 * (1 - b + b * dl / avgdl))
        if score > 0 and d.get("signal_tier") == "S":
            score *= 1.15
        if score > 0:
            scored.append((score, d))

    scored.sort(key=lambda x: x[0], reverse=True)
    return [d for _, d in scored[:top_k]]


def format_wall(w: dict[str, Any]) -> str:
    return (
        f"[{w['id']}] ({w['domain']} / {w['subdomain']} | Tier {w['signal_tier']})\n"
        f"  DON'T: {w['dont']}\n"
        f"  WHEN:  {w['when']}\n"
        f"  WHY:   {w['why_it_breaks']}\n"
        f"  PROOF: {w['proof']} ({w['source_url']})"
    )


def format_cage(walls: list[dict[str, Any]]) -> str:
    return "\n\n".join(format_wall(w) for w in walls)
