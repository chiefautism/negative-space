"""Unified CLI for negative-space: Spatio-Temporal YAML cage, loop, elicit, export (claude-rules / cursor-mdc / skill), search, oracles, add, domains, stats."""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from collections import Counter
from pathlib import Path

from .corpus import (
    VALID_PROOF_HARNESSES,
    VALID_PROOF_MODES,
    VALID_STPA_MODES,
    append_constraint,
    classify_source_kind,
    format_cage,
    format_cage_yaml,
    format_oracles,
    format_wall,
    load_constraints,
    load_oracle_routes,
    load_tree_maps,
    query_cage,
    render_claude_rule,
    render_cursor_mdc,
    render_skill_md,
    resolve_default_paths,
    route_oracles,
    slugify_name,
)


def _filter(
    docs,
    pillar=None,
    domain=None,
    tier=None,
    primary_only=False,
    min_surprisal=1,
    scope=None,
    verifiability=None,
    proof_mode=None,
    proof_harness=None,
    stage=None,
    stpa=None,
):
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
    if min_surprisal > 1:
        docs = [d for d in docs if int(d.get("surprisal", 2)) >= min_surprisal]
    if scope:
        docs = [d for d in docs if d.get("scope") == scope]
    if verifiability:
        docs = [d for d in docs if d.get("verifiability") == verifiability]
    if proof_mode:
        docs = [d for d in docs if d.get("proof_mode", "informal_only") == proof_mode]
    if proof_harness:
        docs = [d for d in docs if d.get("proof_harness", "") == proof_harness]
    if stage or stpa:
        tmaps = load_tree_maps()
        stage_q = (stage or "").strip().lower()
        stpa_q = (stpa or "").strip().lower()
        filtered = []
        for d in docs:
            tm = tmaps.get(d["id"])
            if tm:
                d = dict(d)
                d["_stage"] = tm.get("node", "")
                d["_stpa"] = tm.get("stpa", "")
            if stpa_q and d.get("_stpa", "").lower() != stpa_q:
                continue
            if stage_q:
                if (
                    stage_q not in d.get("_stage", "").lower()
                    and stage_q not in d.get("subdomain", "").lower()
                    and stage_q not in d.get("when", "").lower()
                ):
                    continue
            filtered.append(d)
        docs = filtered
    return docs


def _draft_prompt(goal: str, oracles_text: str = "") -> str:
    extra = f"\n\n{oracles_text}\n" if oracles_text else "\n"
    return (
        "You are a principal engineer/strategist. Produce a complete, coherent, practically deployable design "
        "for the goal below using concrete mechanisms, invariants, tolerances, and contract/protocol specifics."
        f"{extra}\nGOAL:\n{goal}"
    )


def _hybrid_prosecutor_prompt(goal: str, cage_text: str, candidate: str) -> str:
    return (
        "You are a ruthless Hybrid Adversarial Prosecutor.\n"
        "1) Perform a COMPLETE, UNCONSTRAINED adversarial audit of the candidate below — find every general "
        "architectural, legal, security, economic, statistical, coherence, and deployability flaw.\n"
        "2) IN ADDITION, inspect the empirical real-world failure scars in the Constraint Cage below as an "
        "ADDITIVE blind-spot detector:\n"
        "   - ONLY emit a kill for a scar when its WHEN regime genuinely triggers on this candidate AND the fix "
        "is practically buildable/deployable.\n"
        "   - IGNORE inapplicable scars; NEVER sacrifice core architecture to chase irrelevant walls.\n"
        "   - If a scar is tagged `CODE-PROVABLE:<harness>`, prefer writing and running an executable reproducer/proof "
        "harness over debating it in prose.\n"
        "   - If deterministic CLI oracles are listed, require running them instead of hand-checking code.\n"
        "   - Emit any newly uncovered non-obvious domain failure mode under `discovered_walls`.\n\n"
        f"GOAL:\n{goal}\n\n"
        f"CANDIDATE:\n{candidate}\n\n"
        f"EMPIRICAL FAILURE SCARS & ORACLES TO CHECK:\n{cage_text}\n\n"
        "Respond strictly in valid JSON:\n"
        '{"killed": true|false, "run_oracles_first": ["..."], '
        '"violations": [{"wall_id": "OPEN_AUDIT or WALL-ID", "how_it_dies": "...", "required_structural_fix": "..."}], '
        '"discovered_walls": [{"dont": "...", "when": "...", "why_it_breaks": "..."}], "verdict_summary": "..."}'
    )


def _repair_prompt(goal: str, prior_solution: str, prior_kills: str, oracles_text: str = "") -> str:
    extra = f"\n{oracles_text}\n" if oracles_text else ""
    return (
        "Rewrite the candidate design below so EVERY kill and contradiction from the Hybrid Prosecutor is "
        "structurally neutralized while keeping the entire core architecture complete, coherent, and deployable "
        "(zero handwaving, zero unbuildable fantasies)."
        f"{extra}\nGOAL:\n{goal}\n\n"
        f"PREVIOUS CANDIDATE:\n{prior_solution}\n\n"
        f"PROSECUTOR KILLS TO FIX STRUCTURALLY:\n{prior_kills}"
    )


def _run_claude(prompt: str) -> str:
    res = subprocess.run(["claude", "-p", prompt], capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"claude CLI failed ({res.returncode}): {res.stderr.strip()}")
    return res.stdout.strip()


def _parse_json(text: str) -> dict:
    s, e = text.find("{"), text.rfind("}")
    if s == -1 or e <= s:
        return {
            "killed": True,
            "violations": [{"wall_id": "PARSE_ERR", "how_it_dies": text[:400], "required_structural_fix": "Return strict JSON"}],
            "verdict_summary": "Non-JSON output",
        }
    try:
        return json.loads(text[s : e + 1])
    except json.JSONDecodeError:
        return {
            "killed": True,
            "violations": [{"wall_id": "PARSE_ERR", "how_it_dies": text[:400], "required_structural_fix": "Return strict JSON"}],
            "verdict_summary": "Invalid JSON output",
        }


def cmd_search(args) -> None:
    local_dir = Path(args.local_dir) if args.local_dir else Path.cwd()
    docs = _filter(
        load_constraints(local_dir=local_dir),
        pillar=args.pillar,
        domain=args.domain,
        tier=args.tier,
        primary_only=args.primary_only,
        min_surprisal=args.min_surprisal,
        scope=args.scope,
        verifiability=args.verifiability,
        proof_mode=args.proof_mode,
        proof_harness=args.harness,
        stage=args.stage,
        stpa=args.stpa,
    )
    if args.query:
        q = args.query.lower()
        docs = [d for d in docs if q in json.dumps(d).lower()]
    hits = docs[: args.limit]
    fmt = "json" if args.json else args.format
    if fmt == "json":
        print(json.dumps(hits, indent=2, ensure_ascii=False))
        return
    if fmt == "yaml":
        print(
            format_cage_yaml(
                hits,
                [],
                goal=args.query or (",".join(args.domain) if args.domain else "search"),
                stage=args.stage,
                stpa=args.stpa,
                compact=args.compact,
                wrapped=not args.no_wrap,
            )
        )
        return
    print(f"Showing {len(hits)} of {len(docs)} matching constraints:\n")
    for h in hits:
        print(format_wall(h))
        print()


def cmd_cage(args) -> None:
    local_dir = Path(args.local_dir) if args.local_dir else Path.cwd()
    res = query_cage(
        goal=args.goal,
        top_k=args.top,
        pillars=args.pillar,
        domains=args.domain,
        tier=args.tier,
        primary_only=not args.include_encyclopedia,
        min_surprisal=args.min_surprisal,
        scope=args.scope,
        verifiability=args.verifiability,
        proof_mode=args.proof_mode,
        proof_harness=args.harness,
        stage=args.stage,
        stpa=args.stpa,
        local_dir=local_dir,
        include_oracles=not args.no_oracles,
    )
    fmt = "json" if args.json else args.format
    if fmt == "json":
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return
    if fmt == "yaml":
        print(
            format_cage_yaml(
                res["walls"],
                res["deterministic_oracles"],
                goal=args.goal,
                stage=args.stage,
                stpa=args.stpa,
                compact=args.compact,
                wrapped=not args.no_wrap,
            )
        )
        return
    tags = ["primary-blood" if not args.include_encyclopedia else "all-sources"]
    if args.min_surprisal >= 3:
        tags.append("diamond-S3")
    if args.scope:
        tags.append(f"scope={args.scope}")
    if args.proof_mode:
        tags.append(f"proof_mode={args.proof_mode}")
    if args.harness:
        tags.append(f"harness={args.harness}")
    if args.stage:
        tags.append(f"stage={args.stage}")
    if args.stpa:
        tags.append(f"stpa={args.stpa}")
    print(f"# CONSTRAINT CAGE FOR: {args.goal} [{', '.join(tags)}]")
    print(f"# Matched {len(res['walls'])} walls + {len(res['deterministic_oracles'])} CLI oracle tool route(s).\n")
    print(format_cage(res["walls"], res["deterministic_oracles"]))


def cmd_loop(args) -> None:
    local_dir = Path(args.local_dir) if args.local_dir else Path.cwd()
    res = query_cage(
        goal=args.goal,
        top_k=args.top,
        pillars=args.pillar,
        domains=args.domain,
        tier=args.tier,
        primary_only=not args.include_encyclopedia,
        min_surprisal=args.min_surprisal,
        scope=args.scope,
        proof_mode=args.proof_mode,
        proof_harness=args.harness,
        stage=args.stage,
        stpa=args.stpa,
        local_dir=local_dir,
        include_oracles=True,
    )
    walls = res["walls"]
    oracles = res["deterministic_oracles"]
    if not walls:
        sys.exit("No matching constraints found. Broaden --goal or filters.")
    cage_text = format_cage_yaml(
        walls,
        oracles,
        goal=args.goal,
        stage=args.stage,
        stpa=args.stpa,
        compact=args.compact,
        wrapped=True,
    )
    oracles_text = format_oracles(oracles)

    if args.mode == "prompt":
        print("=" * 78)
        print("STEP 1 — UNCONSTRAINED CORE DRAFT PROMPT (Avoids Cage Tunnel Vision; see BENCHMARK.md)")
        print("=" * 78)
        print(_draft_prompt(args.goal, oracles_text))
        print("\n" + "=" * 78)
        print("STEP 2 — HYBRID NEGATIVE-SPACE PROSECUTOR PROMPT (Open Audit + Additive Empirical Scars)")
        print("=" * 78)
        print(_hybrid_prosecutor_prompt(args.goal, cage_text, "<PASTE STEP 1 DRAFT HERE>"))
        print("\n" + "=" * 78)
        print("STEP 3 — STRUCTURAL REPAIR PROMPT")
        print("=" * 78)
        print(_repair_prompt(args.goal, "<PASTE STEP 1 DRAFT HERE>", "<PASTE STEP 2 PROSECUTOR JSON HERE>", oracles_text))
        return

    if not shutil.which("claude"):
        sys.exit("`claude` CLI not found on PATH. Use --mode prompt or install Claude Code.")

    history, kills = [], None
    discovered: list[dict] = []
    print("[STEP 1] Drafting unconstrained core architecture (avoiding upfront tunnel vision)...", file=sys.stderr)
    candidate = _run_claude(_draft_prompt(args.goal, oracles_text))
    for r in range(1, args.max_rounds + 1):
        print(f"[ROUND {r}/{args.max_rounds}] Running Hybrid Prosecutor (open audit + {len(walls)} empirical scars)...", file=sys.stderr)
        verdict = _parse_json(_run_claude(_hybrid_prosecutor_prompt(args.goal, cage_text, candidate)))
        v_count = len(verdict.get("violations") or [])
        killed = bool(verdict.get("killed", v_count > 0))
        if verdict.get("discovered_walls"):
            discovered.extend(verdict["discovered_walls"])
        print(f"[ROUND {r}/{args.max_rounds}] killed={killed} ({v_count} violations) — {verdict.get('verdict_summary', '')}", file=sys.stderr)
        history.append({"round": r, "candidate": candidate, "prosecution": verdict})
        if not killed and v_count == 0:
            break
        kills = json.dumps(verdict, indent=2)
        if r < args.max_rounds:
            print(f"[ROUND {r}/{args.max_rounds}] Structurally repairing candidate...", file=sys.stderr)
            candidate = _run_claude(_repair_prompt(args.goal, candidate, kills, oracles_text))

    if args.out:
        Path(args.out).write_text(
            json.dumps(
                {"goal": args.goal, "deterministic_oracles": oracles, "walls": walls, "discovered_walls": discovered, "history": history},
                indent=2,
                ensure_ascii=False,
            ),
            encoding="utf-8",
        )
    print(candidate)


def _elicit_prompt(goal: str, cage_text: str, metric: str = "", no_metric: bool = False) -> str:
    if no_metric:
        regime_block = (
            "REGIME B — NO SCALAR METRIC (Minimal Criterion + Free Exploration / Taste Mode):\n"
            "Do NOT invent a fake scalar metric (Goodharting destroys taste, trust, and authenticity).\n"
            "Target: eliminate every catastrophic misfit / cringe / trust-killer while staying authentic and novel inside the viable set."
        )
    else:
        m_txt = metric or "<define the concrete primary metric / Metrics Tree node you are optimizing>"
        regime_block = (
            f"REGIME A — CONSTRAINED OPTIMIZATION MODE (Metrics Tree + Negative Space):\n"
            f"Target Metric / Lever: {m_txt}\n"
            "Goal: push the metric hard toward the SAT phase-transition boundary without violating any hard wall."
        )
    return (
        "ACTIVE CONSTRAINT ACQUISITION & CONTRADICTION BREAKER PACK (QUACQ + Goldratt + TRIZ)\n"
        f"{regime_block}\n\n"
        f"GOAL:\n{goal}\n\n"
        f"KNOWN NEGATIVE SPACE & LAYER-0 ORACLES ALREADY IN CORPUS:\n{cage_text or '(none matched — greenfield domain)'}\n\n"
        "=== PHASE 1: AGGRESSIVE PROBE DRAFT (Recognition over Recall) ===\n"
        "Experts cannot list tacit rules on a blank page, but immediately reject a concrete draft that breaks one.\n"
        "Produce a bold, concrete, high-leverage proposal (specific numbers, clauses, architecture, or wording) that:\n"
        "  1) Satisfies all applicable known walls above (run any Layer-0 CLI oracles or CODE-PROVABLE harnesses first).\n"
        "  2) Pushes aggressively on the target goal so any *hidden* local constraint gets flushed into the open.\n"
        "  3) Explicitly lists 3–5 sharp yes/no probe questions ('Can we cut X?', 'What breaks if we do Y?').\n\n"
        "=== PHASE 2: INTERROGATE EXPERT / REALITY -> EXTRACT CUTTING PLANES ===\n"
        "Show Phase 1 to the domain expert (or run against real market/simulator). For EVERY 'NO, you can't do that because X':\n"
        "  - Classify HARD (physics/math/crypto/statute) vs SOFT/LEGACY (regime-dependent heuristic).\n"
        "  - Record the exact observable WHEN trigger, causal WHY, and PROOF via:\n"
        '    negspace add --local --domain <domain> --subdomain <sub_slug> --tier S --surprisal 3 \\\n'
        '      --proof-mode <code_provable|informal_only> [--harness <harness>] \\\n'
        '      --dont "NEVER ..." --when "..." --why "..." --proof "..." --source-url "local://elicit-01"\n\n'
        "=== PHASE 3: BREAK UNSAT COLLISIONS (NO CHEAP COMPROMISE) ===\n"
        "If optimizing the goal collides with two walls at once:\n"
        "  1) Goldratt Evaporating Cloud / Chesterton's Fence: verify WHY each wall exists; if one is an obsolete soft assumption whose WHEN regime no longer holds, evaporate it explicitly.\n"
        "  2) TRIZ Separation Principles: if BOTH walls are genuinely hard, separate the conflicting requirements across:\n"
        "     - TIME (state A now, state B later)\n"
        "     - SPACE (property A here, property B there)\n"
        "     - SCALE (property A at system level, property B in components)\n"
        "     - CONDITION (switch behavior dynamically on an observable threshold)"
    )


def cmd_elicit(args) -> None:
    local_dir = Path(args.local_dir) if args.local_dir else Path.cwd()
    res = query_cage(
        goal=args.goal,
        top_k=args.top,
        pillars=args.pillar,
        domains=args.domain,
        tier=args.tier,
        primary_only=not args.include_encyclopedia,
        min_surprisal=args.min_surprisal,
        scope=args.scope,
        proof_mode=args.proof_mode,
        proof_harness=args.harness,
        stage=args.stage,
        stpa=args.stpa,
        local_dir=local_dir,
        include_oracles=True,
    )
    cage_text = format_cage_yaml(
        res["walls"],
        res["deterministic_oracles"],
        goal=args.goal,
        stage=args.stage,
        stpa=args.stpa,
        compact=args.compact,
        wrapped=True,
    )
    print(_elicit_prompt(args.goal, cage_text, metric=args.metric or "", no_metric=args.no_metric))


def cmd_oracles(args) -> None:
    if args.query:
        hits = route_oracles(args.query, domains=args.domain, pillars=args.pillar, max_tools=args.limit)
        if args.json:
            print(json.dumps(hits, indent=2, ensure_ascii=False))
            return
        if not hits:
            print("No deterministic CLI oracle tools matched — this task lives in non-formal negative space.")
            return
        print(format_oracles(hits))
        return

    rows = load_oracle_routes()
    tools = Counter(r["oracle_tool"] for r in rows)
    if args.json:
        print(json.dumps({"total_routed_rules": len(rows), "tools": dict(tools.most_common())}, indent=2))
        return
    print(f"Deterministic CLI Oracle Registry: {len(rows):,} machine-checkable rules routed across {len(tools)} tools:\n")
    for tool, cnt in tools.most_common():
        print(f"  {tool:20s} {cnt:4d} rules")


def cmd_add(args) -> None:
    docs = load_constraints()
    pillar = args.pillar
    if not pillar:
        match = next((d["pillar"] for d in docs if d["domain"] == args.domain), None)
        if not match:
            sys.exit(f"Unknown domain `{args.domain}` — pass --pillar explicitly or pick a valid domain from `negspace domains`.")
        pillar = match

    local_dir = Path(args.local_dir) if args.local_dir else (Path.cwd() if args.local else None)
    cid = args.id
    if not cid:
        if local_dir is not None:
            lf = local_dir / ".negspace" / "local.jsonl"
            cnt = len([l for l in lf.read_text(encoding="utf-8").splitlines() if l.strip()]) if lf.exists() else 0
            cid = f"LOCAL-{cnt + 1:03d}"
        else:
            prefix = next((d["id"].split("-")[0] for d in docs if d["domain"] == args.domain), args.domain[:4].upper())
            nums = [int(d["id"].split("-")[1]) for d in docs if d["id"].startswith(prefix + "-") and d["id"].split("-")[1].isdigit()]
            cid = f"{prefix}-{max(nums, default=0) + 1:03d}"

    rec = append_constraint(
        {
            "id": cid,
            "pillar": pillar,
            "domain": args.domain,
            "subdomain": args.subdomain,
            "signal_tier": args.tier,
            "verifiability": args.verifiability,
            "proof_mode": args.proof_mode,
            "proof_harness": args.harness or "",
            "surprisal": args.surprisal,
            "scope": args.scope,
            "dont": args.dont,
            "when": args.when,
            "why_it_breaks": args.why,
            "proof": args.proof,
            "source_url": args.source_url,
        },
        local_dir=local_dir,
    )
    if local_dir is not None:
        print(f"Added project-local CEGIS scar {rec['id']} to {local_dir / '.negspace' / 'local.jsonl'}.")
    else:
        print(f"Added {rec['id']} ({rec['domain']} | {rec['proof_mode']} | S{rec['surprisal']}). Run `python3 scripts/build.py` to refresh catalogs.")


def cmd_stats(_args) -> None:
    docs = load_constraints()
    oracles = load_oracle_routes()
    pillars = Counter(d.get("pillar", "unknown") for d in docs)
    tiers = Counter(d.get("signal_tier", "?") for d in docs)
    kinds = Counter(d.get("source_kind", classify_source_kind(d.get("source_url", ""))) for d in docs)
    surp = Counter(int(d.get("surprisal", 2)) for d in docs)
    scopes = Counter(d.get("scope", "spec") for d in docs)
    pmodes = Counter(d.get("proof_mode", "informal_only") for d in docs)
    harnesses = Counter(d.get("proof_harness", "") for d in docs if d.get("proof_mode") == "code_provable")
    domains = Counter(d.get("domain", "?") for d in docs)
    urls = len({d.get("source_url") for d in docs})
    pb = kinds["primary_blood"]
    pct = (100.0 * pb / len(docs)) if docs else 0.0
    cp = pmodes["code_provable"]
    inf = pmodes["informal_only"]
    print(f"Distilled Walls  : {len(docs):,}  (100% primary blood, 0% Wikipedia, surprisal >= 2)")
    print(f"Epistemic Split  : informal_only={inf:,} ({100*inf/max(len(docs),1):.1f}%)  |  code_provable={cp:,} ({100*cp/max(len(docs),1):.1f}%)")
    print(f"Layer 0 Oracles  : {len(oracles):,} static-analyzer rules routed to {len({o['oracle_tool'] for o in oracles})} deterministic CLI tools")
    print(f"Primary Blood    : {pb:,} ({pct:.1f}%)")
    print(f"Surprisal        : Diamond S3={surp[3]:,} ({100*surp[3]/max(len(docs),1):.1f}%)  |  Practitioner S2={surp[2]:,}")
    print(f"Scope            : Spec/Structural={scopes['spec']:,} ({100*scopes['spec']/max(len(docs),1):.1f}%)  |  Craft={scopes['craft']:,}")
    print(f"Domains / URLs   : {len(domains)} domains  |  {urls:,} unique verified source URLs")
    print(f"Signal Tiers     : S={tiers['S']:,}  A={tiers['A']:,}  B={tiers['B']:,}\n")
    print("Code-Provable Harnesses (Layer 1A — data/code_provable.jsonl):")
    for h, cnt in harnesses.most_common():
        print(f"  {h:22s} {cnt:5d}")
    print("\nBy Pillar:")
    for p, cnt in sorted(pillars.items()):
        p_cp = sum(1 for d in docs if d.get("pillar") == p and d.get("proof_mode") == "code_provable")
        p_s3 = sum(1 for d in docs if d.get("pillar") == p and int(d.get("surprisal", 2)) >= 3)
        print(f"  {p:30s} {cnt:5d}  (code-provable: {p_cp:4d} [{100*p_cp/max(cnt,1):4.1f}%] | diamond S3: {p_s3:4d})")


def cmd_domains(args) -> None:
    docs = _filter(
        load_constraints(),
        args.pillar,
        None,
        None,
        args.primary_only,
        args.min_surprisal,
        args.scope,
        proof_mode=args.proof_mode,
        proof_harness=args.harness,
    )
    counts = Counter((d.get("pillar", ""), d.get("domain", "")) for d in docs)
    for (p, dom), cnt in sorted(counts.items()):
        print(f"{p:30s} {dom:42s} {cnt:4d}")


def cmd_export(args) -> None:
    target = args.target
    if target == "jsonl":
        docs = _filter(
            load_constraints(),
            args.pillar,
            args.domain,
            args.tier,
            args.primary_only,
            args.min_surprisal,
            args.scope,
            proof_mode=args.proof_mode,
            proof_harness=args.harness,
            stage=args.stage,
            stpa=args.stpa,
        )
        if args.top:
            docs = docs[: args.top]
        payload = "\n".join(json.dumps(d, ensure_ascii=False) for d in docs) + ("\n" if docs else "")
        if args.out:
            Path(args.out).write_text(payload, encoding="utf-8")
            print(f"Exported {len(docs):,} constraints to {args.out}")
        else:
            sys.stdout.write(payload)
        return

    # Compiled Spatio-Temporal Agent / YAML targets (strictly bounded top-K to avoid IFScale / ETH Zurich context rot)
    top_k = args.top if args.top is not None else 12
    goal_str = (args.goal or "").strip()
    local_dir = Path(args.local_dir) if args.local_dir else Path.cwd()
    res = query_cage(
        goal=goal_str,
        top_k=top_k,
        pillars=args.pillar,
        domains=args.domain,
        tier=args.tier,
        primary_only=True,
        min_surprisal=args.min_surprisal,
        scope=args.scope,
        proof_mode=args.proof_mode,
        proof_harness=args.harness,
        stage=args.stage,
        stpa=args.stpa,
        local_dir=local_dir,
        include_oracles=not args.no_oracles,
    )
    walls = res["walls"]
    oracles = res["deterministic_oracles"]
    if not walls:
        sys.exit("No matching constraints found for export. Broaden --goal, --domain, or --stage.")

    dom_list = args.domain or sorted({w["domain"] for w in walls})[:3]
    raw_name = args.name or (
        f"{'-'.join(args.domain)}-{args.stage}" if (args.domain and args.stage) else
        ("-".join(args.domain) if args.domain else (args.stage or (goal_str[:36] if goal_str else "rules")))
    )
    slug = slugify_name(raw_name)
    title = args.name or (goal_str or ", ".join(dom_list))
    paths = resolve_default_paths(args.domain, args.paths)
    globs = resolve_default_paths(args.domain, args.globs or args.paths)
    compact = not args.full

    if target == "yaml":
        payload = format_cage_yaml(
            walls,
            oracles,
            goal=goal_str or title,
            stage=args.stage,
            stpa=args.stpa,
            compact=compact,
            wrapped=not args.no_wrap,
        ) + "\n"
        if args.out:
            p = Path(args.out)
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(payload, encoding="utf-8")
            print(f"Exported {len(walls)} compiled YAML walls to {p}")
        else:
            sys.stdout.write(payload)
        return

    targets = ["claude-rules", "cursor-mdc", "skill"] if target == "all" else [target]
    if len(targets) > 1 and args.out:
        sys.exit("Use --out-dir (not --out) when exporting --target all.")

    written: list[Path] = []
    for t in targets:
        if t == "claude-rules":
            content = render_claude_rule(
                walls, oracles, title=title, goal=goal_str, stage=args.stage, stpa=args.stpa, paths=paths, compact=compact
            )
            rel = Path(".claude") / "rules" / f"negspace-{slug}.md"
        elif t == "cursor-mdc":
            content = render_cursor_mdc(
                walls,
                oracles,
                title=title,
                goal=goal_str,
                stage=args.stage,
                stpa=args.stpa,
                globs=globs,
                always_apply=args.always_apply,
                compact=compact,
            )
            rel = Path(".cursor") / "rules" / f"negspace-{slug}.mdc"
        elif t == "skill":
            content = render_skill_md(
                walls,
                oracles,
                skill_name=f"negspace-{slug}",
                title=title,
                goal=goal_str,
                domains=args.domain,
                stage=args.stage,
                stpa=args.stpa,
                compact=compact,
            )
            rel = Path(".claude") / "skills" / f"negspace-{slug}" / "SKILL.md"
        else:
            sys.exit(f"Unsupported export target: {t}")

        if args.out:
            dest = Path(args.out)
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(content, encoding="utf-8")
            written.append(dest)
        elif args.out_dir:
            dest = Path(args.out_dir) / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(content, encoding="utf-8")
            written.append(dest)
        else:
            if len(targets) > 1:
                sys.stdout.write(f"=== {rel} ===\n")
            sys.stdout.write(content)
            if len(targets) > 1:
                sys.stdout.write("\n")

    if written:
        for p in written:
            lines = len(p.read_text(encoding="utf-8").splitlines())
            print(f"Exported {len(walls)} walls ({lines} lines) -> {p}")


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(
        prog="negspace",
        description="Query epistemically partitioned negative constraints (code-provable vs informal-only) and route static CLI oracles.",
    )
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_s = sub.add_parser("search", help="Filter or search constraints")
    p_s.add_argument("query", nargs="?", help="Optional substring filter")
    p_s.add_argument("--pillar", action="append", help="Filter by pillar slug")
    p_s.add_argument("--domain", action="append", help="Filter by domain slug")
    p_s.add_argument("--tier", choices=["S", "A", "B"])
    p_s.add_argument("--primary-only", action="store_true", help="Exclude legacy Wikipedia entries")
    p_s.add_argument("--min-surprisal", type=int, choices=[2, 3], default=2)
    p_s.add_argument("--scope", choices=["spec", "craft"])
    p_s.add_argument("--verifiability", choices=["non_formal", "partial_sim"])
    p_s.add_argument("--proof-mode", choices=list(VALID_PROOF_MODES), help="Filter to code_provable or informal_only")
    p_s.add_argument("--harness", choices=list(VALID_PROOF_HARNESSES), help="Filter to a specific code-provable harness")
    p_s.add_argument("--stage", help="Filter by Experience Tree stage slug or substring (e.g. pricing, zk_circuits)")
    p_s.add_argument("--stpa", choices=list(VALID_STPA_MODES), help="Filter by STPA failure mode")
    p_s.add_argument("--local-dir", help="Project directory containing .negspace/local.jsonl")
    p_s.add_argument("--limit", type=int, default=15)
    p_s.add_argument("--format", choices=["text", "yaml", "json"], default="text")
    p_s.add_argument("--compact", action="store_true", help="Omit proof/src in YAML output for tight prompt budgets")
    p_s.add_argument("--no-wrap", action="store_true", help="Omit <constraints>...</constraints> XML wrapper in YAML output")
    p_s.add_argument("--json", action="store_true", help="Alias for --format json")
    p_s.set_defaults(fn=cmd_search)

    p_c = sub.add_parser("cage", help="Spatio-Temporal Runtime Compiler: emit focused YAML <constraints> guide (top 10-15) + CLI oracle routing")
    p_c.add_argument("goal", help="Problem, architecture, contract, deal, or plan")
    p_c.add_argument("--pillar", action="append")
    p_c.add_argument("--domain", action="append")
    p_c.add_argument("--tier", choices=["S", "A", "B"])
    p_c.add_argument("--include-encyclopedia", action="store_true", help="Include legacy Wikipedia entries (default: primary blood only)")
    p_c.add_argument("--primary-only", action="store_true", help="(Deprecated no-op: primary-only is now default)")
    p_c.add_argument("--min-surprisal", type=int, choices=[2, 3], default=2)
    p_c.add_argument("--scope", choices=["spec", "craft"])
    p_c.add_argument("--verifiability", choices=["non_formal", "partial_sim"])
    p_c.add_argument("--proof-mode", choices=list(VALID_PROOF_MODES), help="Filter to code_provable or informal_only")
    p_c.add_argument("--harness", choices=list(VALID_PROOF_HARNESSES), help="Filter to a specific code-provable harness")
    p_c.add_argument("--stage", help="Filter/boost by Experience Tree stage or lifecycle phase (e.g. pricing, outbound, zk_circuits)")
    p_c.add_argument("--stpa", choices=list(VALID_STPA_MODES), help="Filter by STPA failure mode (omitted|wrong_regime|bad_timing|overdone)")
    p_c.add_argument("--no-oracles", action="store_true", help="Suppress deterministic CLI oracle recommendations")
    p_c.add_argument("--local-dir", help="Project directory containing .negspace/local.jsonl")
    p_c.add_argument("--top", type=int, default=12, help="Max walls to compile (default 12; stay within 10-15 to avoid IFScale degradation)")
    p_c.add_argument("--format", choices=["yaml", "text", "json"], default="yaml", help="Output format (default: yaml wrapped in <constraints>)")
    p_c.add_argument("--compact", action="store_true", help="Compact prompt YAML (id/domain/if/forbid/why without proof/src — ~53% smaller)")
    p_c.add_argument("--no-wrap", action="store_true", help="Emit raw YAML without <constraints>...</constraints> wrapper")
    p_c.add_argument("--json", action="store_true", help="Alias for --format json")
    p_c.set_defaults(fn=cmd_cage)

    p_l = sub.add_parser("loop", help="Generate or run Draft -> Hybrid Negative-Space Prosecutor -> Repair loop")
    p_l.add_argument("goal", help="Problem, architecture, contract, deal, or plan")
    p_l.add_argument("--pillar", action="append")
    p_l.add_argument("--domain", action="append")
    p_l.add_argument("--tier", choices=["S", "A", "B"])
    p_l.add_argument("--include-encyclopedia", action="store_true")
    p_l.add_argument("--primary-only", action="store_true")
    p_l.add_argument("--min-surprisal", type=int, choices=[2, 3], default=2)
    p_l.add_argument("--scope", choices=["spec", "craft"])
    p_l.add_argument("--proof-mode", choices=list(VALID_PROOF_MODES))
    p_l.add_argument("--harness", choices=list(VALID_PROOF_HARNESSES))
    p_l.add_argument("--stage", help="Experience Tree stage filter/boost")
    p_l.add_argument("--stpa", choices=list(VALID_STPA_MODES))
    p_l.add_argument("--compact", action="store_true", help="Use compact YAML walls inside prosecutor prompt")
    p_l.add_argument("--local-dir")
    p_l.add_argument("--top", type=int, default=12)
    p_l.add_argument("--mode", choices=["prompt", "claude"], default="prompt")
    p_l.add_argument("--max-rounds", type=int, default=4)
    p_l.add_argument("--out", help="Save JSON trace + discovered CEGIS walls path (in --mode claude)")
    p_l.set_defaults(fn=cmd_loop)

    p_el = sub.add_parser("elicit", help="Generate Active Constraint Acquisition (QUACQ) + Goldratt/TRIZ breakthrough prompt pack")
    p_el.add_argument("goal", help="Problem, system, deal, craft, or situation to interrogate")
    p_el.add_argument("--metric", help="Primary metric / Metrics Tree node to optimize (Regime A)")
    p_el.add_argument("--no-metric", action="store_true", help="Use Regime B (Minimal Criterion / taste / open-ended mode without scalar metric)")
    p_el.add_argument("--pillar", action="append")
    p_el.add_argument("--domain", action="append")
    p_el.add_argument("--tier", choices=["S", "A", "B"])
    p_el.add_argument("--include-encyclopedia", action="store_true")
    p_el.add_argument("--min-surprisal", type=int, choices=[2, 3], default=2)
    p_el.add_argument("--scope", choices=["spec", "craft"])
    p_el.add_argument("--proof-mode", choices=list(VALID_PROOF_MODES))
    p_el.add_argument("--harness", choices=list(VALID_PROOF_HARNESSES))
    p_el.add_argument("--stage", help="Experience Tree stage filter/boost")
    p_el.add_argument("--stpa", choices=list(VALID_STPA_MODES))
    p_el.add_argument("--compact", action="store_true")
    p_el.add_argument("--local-dir")
    p_el.add_argument("--top", type=int, default=10)
    p_el.set_defaults(fn=cmd_elicit)

    p_o = sub.add_parser("oracles", help="List or route deterministic CLI oracle tools (don't use prose when a verifier exists)")
    p_o.add_argument("query", nargs="?", help="Optional goal to route to deterministic CLI tools")
    p_o.add_argument("--pillar", action="append")
    p_o.add_argument("--domain", action="append")
    p_o.add_argument("--limit", type=int, default=8)
    p_o.add_argument("--json", action="store_true")
    p_o.set_defaults(fn=cmd_oracles)

    p_a = sub.add_parser("add", help="Append a newly verified failure wall (global or project-local .negspace/local.jsonl)")
    p_a.add_argument("--domain", required=True)
    p_a.add_argument("--pillar")
    p_a.add_argument("--id")
    p_a.add_argument("--subdomain", required=True)
    p_a.add_argument("--tier", choices=["S", "A", "B"], default="A")
    p_a.add_argument("--verifiability", choices=["non_formal", "partial_sim"], default="non_formal")
    p_a.add_argument("--proof-mode", choices=list(VALID_PROOF_MODES), default="informal_only")
    p_a.add_argument("--harness", choices=list(VALID_PROOF_HARNESSES), default="")
    p_a.add_argument("--surprisal", type=int, choices=[2, 3], default=3)
    p_a.add_argument("--scope", choices=["spec", "craft"], default="spec")
    p_a.add_argument("--local", action="store_true", help="Write to ./.negspace/local.jsonl (project-specific CEGIS memory)")
    p_a.add_argument("--local-dir", help="Explicit project root for .negspace/local.jsonl")
    p_a.add_argument("--dont", required=True)
    p_a.add_argument("--when", required=True)
    p_a.add_argument("--why", required=True)
    p_a.add_argument("--proof", required=True)
    p_a.add_argument("--source-url", required=True)
    p_a.set_defaults(fn=cmd_add)

    p_st = sub.add_parser("stats", help="Show distilled corpus, epistemic split & oracle statistics")
    p_st.set_defaults(fn=cmd_stats)

    p_d = sub.add_parser("domains", help="List all 85 domains with counts")
    p_d.add_argument("--pillar", action="append")
    p_d.add_argument("--primary-only", action="store_true")
    p_d.add_argument("--min-surprisal", type=int, choices=[2, 3], default=2)
    p_d.add_argument("--scope", choices=["spec", "craft"])
    p_d.add_argument("--proof-mode", choices=list(VALID_PROOF_MODES))
    p_d.add_argument("--harness", choices=list(VALID_PROOF_HARNESSES))
    p_d.set_defaults(fn=cmd_domains)

    p_e = sub.add_parser(
        "export",
        help="Export compiled constraints to .claude/rules/*.md, .cursor/rules/*.mdc, SKILL.md, YAML, or raw JSONL",
    )
    p_e.add_argument(
        "--target",
        choices=["jsonl", "yaml", "claude-rules", "cursor-mdc", "skill", "all"],
        default="jsonl",
        help="Export target (default: jsonl; use claude-rules, cursor-mdc, skill, or all for drop-in agent packs)",
    )
    p_e.add_argument("--goal", help="Focus goal/problem to rank top walls via FTS5 (recommended for agent exports)")
    p_e.add_argument("--name", help="Custom rule/skill slug & title (auto-derived from domain/stage/goal if omitted)")
    p_e.add_argument("--pillar", action="append")
    p_e.add_argument("--domain", action="append")
    p_e.add_argument("--tier", choices=["S", "A", "B"])
    p_e.add_argument("--primary-only", action="store_true")
    p_e.add_argument("--min-surprisal", type=int, choices=[2, 3], default=2)
    p_e.add_argument("--scope", choices=["spec", "craft"])
    p_e.add_argument("--proof-mode", choices=list(VALID_PROOF_MODES))
    p_e.add_argument("--harness", choices=list(VALID_PROOF_HARNESSES))
    p_e.add_argument("--stage", help="Experience Tree stage filter/boost (e.g. pricing, zk_circuits, outbound)")
    p_e.add_argument("--stpa", choices=list(VALID_STPA_MODES))
    p_e.add_argument("--top", type=int, help="Max walls to export (defaults to 12 for yaml/claude-rules/cursor-mdc/skill/all; unlimited for jsonl)")
    p_e.add_argument("--paths", action="append", help="YAML paths: globs for .claude/rules/*.md (comma-separated or repeated)")
    p_e.add_argument("--globs", action="append", help="YAML globs: pattern for .cursor/rules/*.mdc (comma-separated or repeated)")
    p_e.add_argument("--always-apply", action="store_true", help="Set alwaysApply: true in Cursor .mdc (default: false for progressive disclosure)")
    p_e.add_argument("--full", action="store_true", help="Include full proof/src lines in YAML/agent exports (default: compact to stay <200 lines)")
    p_e.add_argument("--no-wrap", action="store_true", help="Omit <constraints> wrapper for --target yaml")
    p_e.add_argument("--no-oracles", action="store_true", help="Suppress Layer-0 CLI oracle suggestions")
    p_e.add_argument("--local-dir", help="Include project-local .negspace/local.jsonl scars")
    p_e.add_argument("--out", help="Write single-target export to exact file path (stdout if omitted)")
    p_e.add_argument("--out-dir", help="Project root to write .claude/rules/, .cursor/rules/, or .claude/skills/ into")
    p_e.set_defaults(fn=cmd_export)

    args = ap.parse_args(argv)
    args.fn(args)


if __name__ == "__main__":
    main()
