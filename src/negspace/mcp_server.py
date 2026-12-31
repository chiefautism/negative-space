"""Zero-dependency Model Context Protocol (MCP) stdio server for negative-space.

Exposes high-surprisal non-formal Constraint Cage compilation, deterministic CLI oracle routing,
Adversarial Prosecutor prompt packs, and project-local CEGIS scar writeback over JSON-RPC 2.0.
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path
from typing import Any

from .corpus import (
    append_constraint,
    format_cage,
    load_constraints,
    load_oracle_routes,
    query_cage,
)

SERVER_INFO = {"name": "negative-space", "version": "1.0.0"}
PROTOCOL_VERSION = "2024-11-05"

TOOLS = [
    {
        "name": "compile_cage",
        "description": (
            "Compile a high-surprisal, non-formal Constraint Cage for any specification, architecture, "
            "deal, legal, economic, physical, or operational goal. Also routes machine-checkable invariants "
            "to exact deterministic CLI verifiers (slither, semgrep, shellcheck, squawk, ubsan, miri, lean4, etc.) "
            "so agents run real tools instead of relying on prose."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "goal": {"type": "string", "description": "Problem, architecture, contract, deal, or plan to constrain."},
                "top": {"type": "integer", "default": 12, "minimum": 1, "maximum": 40},
                "domains": {"type": "array", "items": {"type": "string"}, "description": "Optional domain slugs to restrict search."},
                "scope": {"type": "string", "enum": ["spec", "craft"], "description": "Filter to high-leverage 'spec' walls or hands-on 'craft'."},
                "min_surprisal": {"type": "integer", "enum": [2, 3], "default": 2, "description": "2 = all non-obvious walls; 3 = counter-intuitive diamond walls only."},
                "include_encyclopedia": {"type": "boolean", "default": False, "description": "Include legacy Wikipedia entries (default false = primary blood only)."},
                "local_dir": {"type": "string", "description": "Optional project directory to also load .negspace/local.jsonl CEGIS scars."},
            },
            "required": ["goal"],
        },
    },
    {
        "name": "prosecute_pack",
        "description": (
            "Generate a structured Adversarial Prosecutor review pack for a candidate plan, architecture, "
            "spec, or contract against the compiled Constraint Cage + deterministic oracle checklist."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "goal": {"type": "string"},
                "candidate": {"type": "string", "description": "Candidate design, spec, deal terms, or plan to prosecute."},
                "top": {"type": "integer", "default": 12, "minimum": 1, "maximum": 30},
                "domains": {"type": "array", "items": {"type": "string"}},
                "scope": {"type": "string", "enum": ["spec", "craft"]},
                "local_dir": {"type": "string"},
            },
            "required": ["goal", "candidate"],
        },
    },
    {
        "name": "record_scar",
        "description": (
            "CEGIS writeback: record a newly discovered, non-obvious failure wall into project-local "
            ".negspace/local.jsonl (recommended) or the global corpus so future sessions never repeat the mistake."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "domain": {"type": "string", "description": "Canonical domain slug (see list_domains)."},
                "subdomain": {"type": "string"},
                "dont": {"type": "string", "description": "Concrete prohibition (NEVER / DO NOT ...)."},
                "when": {"type": "string", "description": "Exact regime/precondition where this wall applies."},
                "why_it_breaks": {"type": "string", "description": "Causal failure mechanism."},
                "proof": {"type": "string", "description": "Incident, postmortem, court ruling, or concrete reproduction."},
                "source_url": {"type": "string", "description": "http(s):// URL or local://incident-id"},
                "signal_tier": {"type": "string", "enum": ["S", "A", "B"], "default": "A"},
                "surprisal": {"type": "integer", "enum": [2, 3], "default": 3},
                "scope": {"type": "string", "enum": ["spec", "craft"], "default": "spec"},
                "local_dir": {"type": "string", "description": "Project root where .negspace/local.jsonl will be written. Defaults to current working directory."},
            },
            "required": ["domain", "subdomain", "dont", "when", "why_it_breaks", "proof", "source_url"],
        },
    },
    {
        "name": "list_domains",
        "description": "List all 85 negative-space domains with wall counts, primary-blood share, and counter-intuitive diamond (surprisal=3) counts.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "pillar": {"type": "string", "description": "Optional pillar slug filter."},
            },
        },
    },
    {
        "name": "corpus_stats",
        "description": "Return high-level counts of distilled walls, primary-blood share, surprisal tiers, scopes, and deterministic oracle routes.",
        "inputSchema": {"type": "object", "properties": {}},
    },
]


def _handle_tool(name: str, args: dict[str, Any]) -> dict[str, Any]:
    if name == "compile_cage":
        res = query_cage(
            goal=args["goal"],
            top_k=int(args.get("top", 12)),
            domains=args.get("domains") or None,
            primary_only=not bool(args.get("include_encyclopedia", False)),
            min_surprisal=int(args.get("min_surprisal", 2)),
            scope=args.get("scope") or None,
            local_dir=Path(args["local_dir"]) if args.get("local_dir") else Path.cwd(),
            include_oracles=True,
        )
        text = format_cage(res["walls"], res["deterministic_oracles"])
        return {
            "content": [{"type": "text", "text": text or "No matching constraints found."}],
            "structuredContent": res,
        }

    if name == "prosecute_pack":
        res = query_cage(
            goal=args["goal"],
            top_k=int(args.get("top", 12)),
            domains=args.get("domains") or None,
            primary_only=True,
            min_surprisal=2,
            scope=args.get("scope") or None,
            local_dir=Path(args["local_dir"]) if args.get("local_dir") else Path.cwd(),
            include_oracles=True,
        )
        cage_text = format_cage(res["walls"], res["deterministic_oracles"])
        pack = (
            "HYBRID ADVERSARIAL PROSECUTOR BRIEF\n"
            "1) Run a COMPLETE, UNCONSTRAINED adversarial audit of the candidate below (general architecture, "
            "legal, security, economic, statistical, coherence, and deployability flaws).\n"
            "2) IN ADDITION, treat the empirical failure scars below as an ADDITIVE blind-spot detector: "
            "ONLY flag a scar when its WHEN regime genuinely triggers on this candidate AND the fix is practically "
            "deployable. Ignore inapplicable scars; never drop core fundamentals to chase niche walls.\n"
            "3) If deterministic CLI oracles are listed, require running those tools instead of hand-checking code.\n\n"
            f"GOAL:\n{args['goal']}\n\n"
            f"CANDIDATE TO PROSECUTE:\n{args['candidate']}\n\n"
            f"EMPIRICAL FAILURE SCARS & DETERMINISTIC ORACLES:\n{cage_text}\n\n"
            'Emit strict JSON: {"killed": true|false, "run_oracles_first": [...], '
            '"violations": [{"wall_id": "OPEN_AUDIT or WALL-ID", "how_it_dies": "...", "required_structural_fix": "..."}], '
            '"discovered_walls": [{"dont": "...", "when": "...", "why_it_breaks": "..."}], "verdict_summary": "..."}'
        )
        return {"content": [{"type": "text", "text": pack}]}

    if name == "record_scar":
        docs = load_constraints()
        domain = args["domain"]
        pillar = next((d["pillar"] for d in docs if d["domain"] == domain), "01-computing-and-math")
        local_dir = Path(args["local_dir"]) if args.get("local_dir") else Path.cwd()
        local_file = local_dir / ".negspace" / "local.jsonl"
        existing_local = [json.loads(l) for l in local_file.read_text(encoding="utf-8").splitlines() if l.strip()] if local_file.exists() else []
        cid = f"LOCAL-{len(existing_local) + 1:03d}"
        saved = append_constraint(
            {
                "id": cid,
                "pillar": pillar,
                "domain": domain,
                "subdomain": args["subdomain"],
                "signal_tier": args.get("signal_tier", "A"),
                "surprisal": int(args.get("surprisal", 3)),
                "scope": args.get("scope", "spec"),
                "verifiability": "non_formal",
                "dont": args["dont"],
                "when": args["when"],
                "why_it_breaks": args["why_it_breaks"],
                "proof": args["proof"],
                "source_url": args["source_url"],
            },
            local_dir=local_dir,
        )
        return {"content": [{"type": "text", "text": f"Recorded CEGIS scar {saved['id']} in {local_file}"}]}

    if name == "list_domains":
        docs = load_constraints()
        pillar_filter = args.get("pillar")
        by_dom: dict[tuple[str, str], list[dict[str, Any]]] = {}
        for d in docs:
            if pillar_filter and d["pillar"] != pillar_filter:
                continue
            by_dom.setdefault((d["pillar"], d["domain"]), []).append(d)
        lines = []
        for (p, dom), items in sorted(by_dom.items()):
            pb = sum(1 for x in items if x["source_kind"] == "primary_blood")
            s3 = sum(1 for x in items if x.get("surprisal", 2) >= 3)
            lines.append(f"{p:30s} {dom:42s} total={len(items):4d} primary={pb:4d} diamond_s3={s3:3d}")
        return {"content": [{"type": "text", "text": "\n".join(lines)}]}

    if name == "corpus_stats":
        docs = load_constraints()
        oracles = load_oracle_routes()
        pb = sum(1 for d in docs if d["source_kind"] == "primary_blood")
        s3 = sum(1 for d in docs if d.get("surprisal", 2) >= 3)
        spec = sum(1 for d in docs if d.get("scope") == "spec")
        tools = Counter(o["oracle_tool"] for o in oracles)
        summary = {
            "distilled_walls": len(docs),
            "primary_blood": pb,
            "primary_blood_pct": round(100.0 * pb / max(len(docs), 1), 1),
            "diamond_surprisal_3": s3,
            "spec_scope": spec,
            "craft_scope": len(docs) - spec,
            "domains": len({d["domain"] for d in docs}),
            "deterministic_oracle_routes": len(oracles),
            "oracle_tools": len(tools),
            "top_oracle_tools": tools.most_common(12),
        }
        return {"content": [{"type": "text", "text": json.dumps(summary, indent=2)}]}

    raise ValueError(f"Unknown tool: {name}")


def _reply(req_id: Any, result: dict[str, Any] | None = None, error: dict[str, Any] | None = None) -> None:
    msg: dict[str, Any] = {"jsonrpc": "2.0", "id": req_id}
    if error is not None:
        msg["error"] = error
    else:
        msg["result"] = result or {}
    try:
        sys.stdout.write(json.dumps(msg, ensure_ascii=False) + "\n")
        sys.stdout.flush()
    except BrokenPipeError:
        sys.exit(0)


def run_mcp_stdio() -> None:
    """Run newline-delimited JSON-RPC 2.0 MCP loop on stdin/stdout."""
    for raw in sys.stdin:
        line = raw.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except json.JSONDecodeError as exc:
            _reply(None, error={"code": -32700, "message": f"Parse error: {exc}"})
            continue

        method = req.get("method", "")
        req_id = req.get("id")
        params = req.get("params") or {}

        # Notifications have no id -> do not reply
        if req_id is None:
            continue

        try:
            if method == "initialize":
                _reply(
                    req_id,
                    {
                        "protocolVersion": PROTOCOL_VERSION,
                        "capabilities": {"tools": {}},
                        "serverInfo": SERVER_INFO,
                    },
                )
            elif method == "ping":
                _reply(req_id, {})
            elif method == "tools/list":
                _reply(req_id, {"tools": TOOLS})
            elif method == "tools/call":
                res = _handle_tool(params["name"], params.get("arguments") or {})
                _reply(req_id, res)
            else:
                _reply(req_id, error={"code": -32601, "message": f"Method not found: {method}"})
        except Exception as exc:
            _reply(req_id, error={"code": -32000, "message": str(exc)})
