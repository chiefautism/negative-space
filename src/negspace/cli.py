"""Unified CLI for negative-space: search, cage, loop, add, domains, stats."""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from collections import Counter
from pathlib import Path

from .corpus import append_constraint, bm25_rank, classify_source_kind, format_cage, format_wall, load_constraints


def _filter(docs, pillar=None, domain=None, tier=None, primary_only=False):
    if pillar:
        p = set(pillar)
        docs = [d for d in docs if d.get("pillar") in p]
    if domain:
        doms = set(domain)
        docs = [d for d in docs if d.get("domain") in doms]
    if tier:
        docs = [d for d in docs if d.get("signal_tier") == tier]
    if primary_only:
        docs = [d for d in docs if d.get("source_kind", classify_source_kind(d.get("source_url", ""))) == "primary_blood"]
    return docs


def _synthesizer_prompt(goal: str, cage_text: str, prior_solution: str | None = None, prior_kills: str | None = None) -> str:
    base = (
        "You are solving the following problem inside a HARD CONSTRAINT CAGE mined from real historical "
        "failures, exploits, court rulings, bankruptcies, formal counterexamples, and safety recalls.\n\n"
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
        "(b) two of its own guards/numbers/legal terms contradict each other, OR\n"
        "(c) it exposes a NEW unrecorded domain failure wall (emit it under `discovered_walls`).\n"
        "Do NOT invent fake kills for walls whose WHEN regime does not apply.\n\n"
        f"GOAL:\n{goal}\n\n"
        f"MINED CONSTRAINT CAGE:\n{cage_text}\n\n"
        f"CANDIDATE:\n{candidate}\n\n"
        "Respond strictly in valid JSON:\n"
        '{"killed": true|false, "violations": [{"wall_id": "...", "how_it_dies": "...", "required_structural_fix": "..."}], '
        '"discovered_walls": [{"dont": "...", "when": "...", "why_it_breaks": "..."}], "verdict_summary": "..."}'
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
    docs = _filter(load_constraints(), args.pillar, args.domain, args.tier, args.primary_only)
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
    docs = _filter(load_constraints(), args.pillar, args.domain, args.tier, args.primary_only)
    hits = bm25_rank(docs, args.goal, top_k=args.top, primary_only=args.primary_only)
    if args.json:
        print(json.dumps(hits, indent=2, ensure_ascii=False))
        return
    mode_tag = " [primary-blood only]" if args.primary_only else ""
    print(f"# CONSTRAINT CAGE FOR: {args.goal}{mode_tag}")
    print(f"# Matched {len(hits)} verified negative-space walls.\n")
    print(format_cage(hits))


def cmd_loop(args) -> None:
    docs = _filter(load_constraints(), args.pillar, args.domain, args.tier, args.primary_only)
    walls = bm25_rank(docs, args.goal, top_k=args.top, primary_only=args.primary_only)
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
    discovered: list[dict] = []
    for r in range(1, args.max_rounds + 1):
        print(f"[ROUND {r}/{args.max_rounds}] Synthesizing inside {len(walls)}-wall cage...", file=sys.stderr)
        candidate = _run_claude(_synthesizer_prompt(args.goal, cage_text, candidate, kills))
        print(f"[ROUND {r}/{args.max_rounds}] Prosecuting candidate...", file=sys.stderr)
        verdict = _parse_json(_run_claude(_prosecutor_prompt(args.goal, cage_text, candidate)))
        v_count = len(verdict.get("violations") or [])
        killed = bool(verdict.get("killed", v_count > 0))
        if verdict.get("discovered_walls"):
            discovered.extend(verdict["discovered_walls"])
        print(f"[ROUND {r}/{args.max_rounds}] killed={killed} ({v_count} violations) — {verdict.get('verdict_summary', '')}", file=sys.stderr)
        history.append({"round": r, "candidate": candidate, "prosecution": verdict})
        if not killed and v_count == 0:
            break
        kills = json.dumps(verdict, indent=2)

    if args.out:
        Path(args.out).write_text(
            json.dumps({"goal": args.goal, "walls": walls, "discovered_walls": discovered, "history": history}, indent=2, ensure_ascii=False),
            encoding="utf-8",
        )
    print(candidate)


def cmd_add(args) -> None:
    docs = load_constraints()
    # Infer pillar from existing domain if omitted
    pillar = args.pillar
    if not pillar:
        match = next((d["pillar"] for d in docs if d["domain"] == args.domain), None)
        if not match:
            sys.exit(f"Unknown domain `{args.domain}` — pass --pillar explicitly or pick a valid domain from `negspace domains`.")
        pillar = match

    cid = args.id
    if not cid:
        prefix = next((d["id"].split("-")[0] for d in docs if d["domain"] == args.domain), args.domain[:4].upper())
        nums = [int(d["id"].split("-")[1]) for d in docs if d["id"].startswith(prefix + "-") and d["id"].split("-")[1].isdigit()]
        cid = f"{prefix}-{max(nums, default=0) + 1:03d}"

    rec = append_constraint({
        "id": cid,
        "pillar": pillar,
        "domain": args.domain,
        "subdomain": args.subdomain,
        "signal_tier": args.tier,
        "dont": args.dont,
        "when": args.when,
        "why_it_breaks": args.why,
        "proof": args.proof,
        "source_url": args.source_url,
    })
    print(f"Added {rec['id']} ({rec['domain']} | {rec['source_kind']}). Run `python3 scripts/build.py` to refresh catalogs.")


def cmd_stats(_args) -> None:
    docs = load_constraints()
    pillars = Counter(d.get("pillar", "unknown") for d in docs)
    tiers = Counter(d.get("signal_tier", "?") for d in docs)
    kinds = Counter(d.get("source_kind", classify_source_kind(d.get("source_url", ""))) for d in docs)
    domains = Counter(d.get("domain", "?") for d in docs)
    urls = len({d.get("source_url") for d in docs})
    pb = kinds["primary_blood"]
    enc = kinds["encyclopedia"]
    pct = (100.0 * pb / len(docs)) if docs else 0.0
    print(f"Constraints   : {len(docs):,}")
    print(f"Primary Blood : {pb:,} ({pct:.1f}%)  |  Encyclopedia: {enc:,} ({100 - pct:.1f}%)")
    print(f"Domains       : {len(domains)}")
    print(f"Unique URLs   : {urls:,}")
    print(f"Tiers         : S={tiers['S']:,}  A={tiers['A']:,}  B={tiers['B']:,}\n")
    print("By Pillar:")
    for p, cnt in sorted(pillars.items()):
        p_pb = sum(1 for d in docs if d.get("pillar") == p and d.get("source_kind", classify_source_kind(d.get("source_url", ""))) == "primary_blood")
        print(f"  {p:30s} {cnt:5d}  (primary blood: {p_pb:5d}, {100*p_pb/max(cnt,1):4.1f}%)")


def cmd_domains(args) -> None:
    docs = _filter(load_constraints(), args.pillar, None, None, args.primary_only)
    counts = Counter((d.get("pillar", ""), d.get("domain", "")) for d in docs)
    for (p, dom), cnt in sorted(counts.items()):
        print(f"{p:30s} {dom:42s} {cnt:4d}")


def cmd_export(args) -> None:
    docs = _filter(load_constraints(), args.pillar, args.domain, args.tier, args.primary_only)
    payload = "\n".join(json.dumps(d, ensure_ascii=False) for d in docs) + "\n"
    if args.out:
        Path(args.out).write_text(payload, encoding="utf-8")
        print(f"Exported {len(docs):,} constraints to {args.out}")
    else:
        sys.stdout.write(payload)


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(prog="negspace", description="Query negative-space constraints or run an adversarial Constraint Cage.")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_s = sub.add_parser("search", help="Filter or search constraints")
    p_s.add_argument("query", nargs="?", help="Optional substring filter")
    p_s.add_argument("--pillar", action="append", help="Filter by pillar slug")
    p_s.add_argument("--domain", action="append", help="Filter by domain slug")
    p_s.add_argument("--tier", choices=["S", "A", "B"])
    p_s.add_argument("--primary-only", action="store_true", help="Exclude encyclopedia/Wikipedia entries")
    p_s.add_argument("--limit", type=int, default=15)
    p_s.add_argument("--json", action="store_true")
    p_s.set_defaults(fn=cmd_search)

    p_c = sub.add_parser("cage", help="Compile a BM25-ranked Constraint Cage for any goal")
    p_c.add_argument("goal", help="Problem, architecture, deal, or plan")
    p_c.add_argument("--pillar", action="append")
    p_c.add_argument("--domain", action="append")
    p_c.add_argument("--tier", choices=["S", "A", "B"])
    p_c.add_argument("--primary-only", action="store_true", help="Compile cage strictly from primary-blood sources")
    p_c.add_argument("--top", type=int, default=15)
    p_c.add_argument("--json", action="store_true")
    p_c.set_defaults(fn=cmd_cage)

    p_l = sub.add_parser("loop", help="Generate or run Synthesizer <-> Adversarial Prosecutor loop")
    p_l.add_argument("goal", help="Problem, architecture, deal, or plan")
    p_l.add_argument("--pillar", action="append")
    p_l.add_argument("--domain", action="append")
    p_l.add_argument("--tier", choices=["S", "A", "B"])
    p_l.add_argument("--primary-only", action="store_true", help="Compile cage strictly from primary-blood sources")
    p_l.add_argument("--top", type=int, default=15)
    p_l.add_argument("--mode", choices=["prompt", "claude"], default="prompt")
    p_l.add_argument("--max-rounds", type=int, default=4)
    p_l.add_argument("--out", help="Save JSON trace + discovered CEGIS walls path (in --mode claude)")
    p_l.set_defaults(fn=cmd_loop)

    p_a = sub.add_parser("add", help="Append a newly verified counterexample or failure wall (CEGIS writeback)")
    p_a.add_argument("--domain", required=True)
    p_a.add_argument("--pillar")
    p_a.add_argument("--id")
    p_a.add_argument("--subdomain", required=True)
    p_a.add_argument("--tier", choices=["S", "A", "B"], default="A")
    p_a.add_argument("--dont", required=True)
    p_a.add_argument("--when", required=True)
    p_a.add_argument("--why", required=True)
    p_a.add_argument("--proof", required=True)
    p_a.add_argument("--source-url", required=True)
    p_a.set_defaults(fn=cmd_add)

    p_st = sub.add_parser("stats", help="Show corpus statistics")
    p_st.set_defaults(fn=cmd_stats)

    p_d = sub.add_parser("domains", help="List all 85 domains with counts")
    p_d.add_argument("--pillar", action="append")
    p_d.add_argument("--primary-only", action="store_true")
    p_d.set_defaults(fn=cmd_domains)

    p_e = sub.add_parser("export", help="Export filtered JSONL slice (e.g. --primary-only)")
    p_e.add_argument("--pillar", action="append")
    p_e.add_argument("--domain", action="append")
    p_e.add_argument("--tier", choices=["S", "A", "B"])
    p_e.add_argument("--primary-only", action="store_true")
    p_e.add_argument("--out", help="Output .jsonl path (stdout if omitted)")
    p_e.set_defaults(fn=cmd_export)

    args = ap.parse_args(argv)
    args.fn(args)


if __name__ == "__main__":
    main()
