"""Unified CLI for negative-space: search, cage, loop, domains, stats."""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from collections import Counter
from pathlib import Path

from .corpus import bm25_rank, format_cage, format_wall, load_constraints


def _filter(docs, pillar=None, domain=None, tier=None):
    if pillar:
        p = set(pillar)
        docs = [d for d in docs if d.get("pillar") in p]
    if domain:
        doms = set(domain)
        docs = [d for d in docs if d.get("domain") in doms]
    if tier:
        docs = [d for d in docs if d.get("signal_tier") == tier]
    return docs


def _synthesizer_prompt(goal: str, cage_text: str, prior_solution: str | None = None, prior_kills: str | None = None) -> str:
    base = (
        "You are solving the following problem inside a HARD CONSTRAINT CAGE mined from real historical "
        "failures, exploits, bankruptcies, counterexamples, and recalls.\n\n"
        f"GOAL:\n{goal}\n\n"
        f"HARD CONSTRAINT CAGE (EVERY APPLICABLE WALL MUST BE STRUCTURALLY SATISFIED — ZERO HANDWAVING):\n{cage_text}\n"
    )
    if prior_solution and prior_kills:
        base += (
            f"\nPREVIOUS CANDIDATE KILLED BY PROSECUTOR:\n{prior_solution}\n\n"
            f"EXACT KILLS & CONTRADICTIONS TO FIX STRUCTURALLY:\n{prior_kills}\n\n"
            "Re-architect so EVERY kill above is structurally neutralized without breaking any other wall."
        )
    else:
        base += (
            "\nAll cheap shortcuts and clichés are wall-blocked. Find a genuinely structural, non-obvious "
            "design that achieves the GOAL while surviving every applicable wall. Cite each `[ID]` neutralized."
        )
    return base


def _prosecutor_prompt(goal: str, cage_text: str, candidate: str) -> str:
    return (
        "You are a ruthless Adversarial Prosecutor. Try to KILL the candidate below by proving either:\n"
        "(a) it violates or handwaves an applicable mined wall from the Constraint Cage, OR\n"
        "(b) two of its own guards/numbers/legal terms contradict each other.\n"
        "Do NOT invent fake kills for walls whose WHEN regime does not apply.\n\n"
        f"GOAL:\n{goal}\n\n"
        f"MINED CONSTRAINT CAGE:\n{cage_text}\n\n"
        f"CANDIDATE:\n{candidate}\n\n"
        "Respond strictly in valid JSON:\n"
        '{"killed": true|false, "violations": [{"wall_id": "...", "how_it_dies": "...", "required_structural_fix": "..."}], "verdict_summary": "..."}'
    )


def _run_claude(prompt: str) -> str:
    res = subprocess.run(["claude", "-p", prompt], capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"claude CLI failed ({res.returncode}): {res.stderr.strip()}")
    return res.stdout.strip()


def _parse_json(text: str) -> dict:
    s, e = text.find("{"), text.rfind("}")
    if s == -1 or e <= s:
        return {"killed": True, "violations": [{"wall_id": "PARSE_ERR", "how_it_dies": text[:400], "required_structural_fix": "Return strict JSON"}], "verdict_summary": "Non-JSON output"}
    try:
        return json.loads(text[s : e + 1])
    except json.JSONDecodeError:
        return {"killed": True, "violations": [{"wall_id": "PARSE_ERR", "how_it_dies": text[:400], "required_structural_fix": "Return strict JSON"}], "verdict_summary": "Invalid JSON output"}


def cmd_search(args) -> None:
    docs = _filter(load_constraints(), args.pillar, args.domain, args.tier)
    if args.query:
        q = args.query.lower()
        docs = [d for d in docs if q in json.dumps(d).lower()]
    hits = docs[: args.limit]
    if args.json:
        print(json.dumps(hits, indent=2, ensure_ascii=False))
        return
    print(f"Showing {len(hits)} of {len(docs)} matching constraints:\n")
    for h in hits:
        print(format_wall(h))
        print()


def cmd_cage(args) -> None:
    docs = _filter(load_constraints(), args.pillar, args.domain, args.tier)
    hits = bm25_rank(docs, args.goal, top_k=args.top)
    if args.json:
        print(json.dumps(hits, indent=2, ensure_ascii=False))
        return
    print(f"# CONSTRAINT CAGE FOR: {args.goal}")
    print(f"# Matched {len(hits)} verified negative-space walls.\n")
    print(format_cage(hits))


def cmd_loop(args) -> None:
    docs = _filter(load_constraints(), args.pillar, args.domain, args.tier)
    walls = bm25_rank(docs, args.goal, top_k=args.top)
    if not walls:
        sys.exit("No matching constraints found. Broaden --goal or filters.")
    cage_text = format_cage(walls)

    if args.mode == "prompt":
        print("=" * 78)
        print("SYNTHESIZER PROMPT")
        print("=" * 78)
        print(_synthesizer_prompt(args.goal, cage_text))
        print("\n" + "=" * 78)
        print("ADVERSARIAL PROSECUTOR PROMPT")
        print("=" * 78)
        print(_prosecutor_prompt(args.goal, cage_text, "<PASTE CANDIDATE SOLUTION HERE>"))
        return

    if not shutil.which("claude"):
        sys.exit("`claude` CLI not found on PATH. Use --mode prompt or install Claude Code.")

    history, candidate, kills = [], None, None
    for r in range(1, args.max_rounds + 1):
        print(f"[ROUND {r}/{args.max_rounds}] Synthesizing inside {len(walls)}-wall cage...", file=sys.stderr)
        candidate = _run_claude(_synthesizer_prompt(args.goal, cage_text, candidate, kills))
        print(f"[ROUND {r}/{args.max_rounds}] Prosecuting candidate...", file=sys.stderr)
        verdict = _parse_json(_run_claude(_prosecutor_prompt(args.goal, cage_text, candidate)))
        v_count = len(verdict.get("violations") or [])
        killed = bool(verdict.get("killed", v_count > 0))
        print(f"[ROUND {r}/{args.max_rounds}] killed={killed} ({v_count} violations) — {verdict.get('verdict_summary', '')}", file=sys.stderr)
        history.append({"round": r, "candidate": candidate, "prosecution": verdict})
        if not killed and v_count == 0:
            break
        kills = json.dumps(verdict, indent=2)

    if args.out:
        Path(args.out).write_text(json.dumps({"goal": args.goal, "walls": walls, "history": history}, indent=2, ensure_ascii=False))
    print(candidate)


def cmd_stats(_args) -> None:
    docs = load_constraints()
    pillars = Counter(d.get("pillar", "unknown") for d in docs)
    tiers = Counter(d.get("signal_tier", "?") for d in docs)
    domains = Counter(d.get("domain", "?") for d in docs)
    urls = len({d.get("source_url") for d in docs})
    print(f"Constraints : {len(docs):,}")
    print(f"Domains     : {len(domains)}")
    print(f"Unique URLs : {urls:,}")
    print(f"Tiers       : S={tiers['S']:,}  A={tiers['A']:,}  B={tiers['B']:,}\n")
    print("By Pillar:")
    for p, cnt in sorted(pillars.items()):
        print(f"  {p:30s} {cnt:5d}")


def cmd_domains(args) -> None:
    docs = _filter(load_constraints(), args.pillar, None, None)
    counts = Counter((d.get("pillar", ""), d.get("domain", "")) for d in docs)
    for (p, dom), cnt in sorted(counts.items()):
        print(f"{p:30s} {dom:42s} {cnt:4d}")


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(prog="negspace", description="Query negative-space constraints or run an adversarial Constraint Cage.")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_s = sub.add_parser("search", help="Filter or search constraints")
    p_s.add_argument("query", nargs="?", help="Optional substring filter")
    p_s.add_argument("--pillar", action="append", help="Filter by pillar slug")
    p_s.add_argument("--domain", action="append", help="Filter by domain slug")
    p_s.add_argument("--tier", choices=["S", "A", "B"])
    p_s.add_argument("--limit", type=int, default=15)
    p_s.add_argument("--json", action="store_true")
    p_s.set_defaults(fn=cmd_search)

    p_c = sub.add_parser("cage", help="Compile a BM25-ranked Constraint Cage for any goal")
    p_c.add_argument("goal", help="Problem, architecture, deal, or plan")
    p_c.add_argument("--pillar", action="append")
    p_c.add_argument("--domain", action="append")
    p_c.add_argument("--tier", choices=["S", "A", "B"])
    p_c.add_argument("--top", type=int, default=15)
    p_c.add_argument("--json", action="store_true")
    p_c.set_defaults(fn=cmd_cage)

    p_l = sub.add_parser("loop", help="Generate or run Synthesizer <-> Adversarial Prosecutor loop")
    p_l.add_argument("goal", help="Problem, architecture, deal, or plan")
    p_l.add_argument("--pillar", action="append")
    p_l.add_argument("--domain", action="append")
    p_l.add_argument("--tier", choices=["S", "A", "B"])
    p_l.add_argument("--top", type=int, default=15)
    p_l.add_argument("--mode", choices=["prompt", "claude"], default="prompt")
    p_l.add_argument("--max-rounds", type=int, default=4)
    p_l.add_argument("--out", help="Save JSON trace path (in --mode claude)")
    p_l.set_defaults(fn=cmd_loop)

    p_st = sub.add_parser("stats", help="Show corpus statistics")
    p_st.set_defaults(fn=cmd_stats)

    p_d = sub.add_parser("domains", help="List all 85 domains with counts")
    p_d.add_argument("--pillar", action="append")
    p_d.set_defaults(fn=cmd_domains)

    args = ap.parse_args(argv)
    args.fn(args)


if __name__ == "__main__":
    main()
