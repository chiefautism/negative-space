"""Core FTS5-indexed retrieval engine, 3-layer epistemic router, Spatio-Temporal YAML compiler, and agent exporter (stdlib only)."""
from __future__ import annotations

import json
import os
import re
import sqlite3
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

VALID_PROOF_MODES = ("code_provable", "informal_only")
VALID_STPA_MODES = ("omitted", "wrong_regime", "bad_timing", "overdone")

VALID_PROOF_HARNESSES = (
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
)

# Sensible default file-path globs for coding domains when exporting .claude/rules or .cursor/rules
DEFAULT_DOMAIN_PATHS: dict[str, list[str]] = {
    "defi_web3_smart_contracts": ["**/*.sol", "**/*.vy"],
    "databases_storage_internals": ["**/*.sql", "**/migrations/**"],
    "cryptography_math_protocols": ["**/*.circom", "**/*.rs", "**/crypto/**"],
    "compilers_pl_formal_verification": ["**/*.rs", "**/*.c", "**/*.cpp", "**/*.h", "**/*.lean"],
    "gpu_hpc_distributed_ml_infra": ["**/*.cu", "**/*.cuh", "**/*.py", "**/kernels/**"],
    "ai_ml_data": ["**/*.py", "**/*.ipynb"],
    "security_opsec": ["**/auth/**", "**/api/**", "**/*.py", "**/*.ts", "**/*.go", "**/*.rs"],
    "cloud_devops_sre_incidents": ["**/*.tf", "**/k8s/**", "**/.github/workflows/**", "**/Dockerfile*"],
    "hardware_embedded_firmware": ["**/*.c", "**/*.h", "**/*.cpp", "**/firmware/**"],
    "semiconductors_vlsi_asic": ["**/*.v", "**/*.sv", "**/*.vhd"],
    "telecommunications_networking_rf": ["**/*.go", "**/*.rs", "**/*.c", "**/net/**"],
    "programming": ["**/*.py", "**/*.ts", "**/*.go", "**/*.rs", "**/*.java"],
    "robotics_control_drones": ["**/*.py", "**/*.cpp", "**/*.xml", "**/*.urdf"],
    "math": ["**/*.py", "**/*.lean", "**/*.jl"],
}

_TREE_MAP_CACHE: dict[str, dict[str, dict[str, str]]] = {}


def load_tree_maps(root: Path | None = None) -> dict[str, dict[str, str]]:
    """Load data/tree_maps.json mapping wall ID -> {node, stpa}."""
    r = root or repo_root()
    key = str(r)
    if key in _TREE_MAP_CACHE:
        return _TREE_MAP_CACHE[key]
    p = r / "data" / "tree_maps.json"
    data = json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}
    _TREE_MAP_CACHE[key] = data
    return data


def repo_root() -> Path:
    """Locate repository root containing data/constraints.jsonl."""
    here = Path(__file__).resolve()
    for p in (here.parents[2], Path.cwd()):
        if (p / "data" / "constraints.jsonl").exists():
            return p
    raise FileNotFoundError("Could not locate data/constraints.jsonl from package or working directory.")


def classify_source_kind(source_url: str) -> str:
    return "encyclopedia" if "wikipedia.org" in (source_url or "").lower() else "primary_blood"


def _normalize_record(rec: dict[str, Any], is_local: bool = False) -> dict[str, Any]:
    if "source_kind" not in rec:
        rec["source_kind"] = classify_source_kind(rec.get("source_url", ""))
    rec.setdefault("verifiability", "non_formal")
    rec.setdefault("proof_mode", "informal_only")
    rec.setdefault("proof_harness", "")
    rec.setdefault("surprisal", 2)
    rec.setdefault("scope", "spec")
    if is_local:
        rec["_local"] = True
    return rec


def load_constraints(path: Path | None = None, local_dir: Path | None = None) -> list[dict[str, Any]]:
    data_path = path or (repo_root() / "data" / "constraints.jsonl")
    out: list[dict[str, Any]] = []
    for line in data_path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        out.append(_normalize_record(json.loads(line), is_local=False))
    if local_dir is not None:
        local_file = Path(local_dir) / ".negspace" / "local.jsonl"
        if local_file.exists():
            for line in local_file.read_text(encoding="utf-8").splitlines():
                if not line.strip():
                    continue
                out.append(_normalize_record(json.loads(line), is_local=True))
    return out


def load_oracle_routes(path: Path | None = None) -> list[dict[str, Any]]:
    oracle_path = path or (repo_root() / "data" / "oracle_routes.jsonl")
    if not oracle_path.exists():
        return []
    return [json.loads(line) for line in oracle_path.read_text(encoding="utf-8").splitlines() if line.strip()]


STOPWORDS = {
    "the", "and", "for", "with", "that", "this", "from", "into", "your", "have",
    "will", "what", "when", "where", "which", "while", "should", "could", "would",
    "about", "using", "based", "over", "under", "after", "before", "between",
    "design", "build", "make", "system", "plan", "create", "avoid", "never",
    "not", "dont", "how", "are", "was", "were", "been", "being", "than", "then",
    "also", "more", "most", "some", "such", "only", "very", "just", "like", "any",
}


def query_terms(query: str) -> list[str]:
    raw = re.findall(r"[a-z0-9_]+", (query or "").lower())
    seen: list[str] = []
    for w in raw:
        if len(w) < 2:
            continue
        if w in STOPWORDS and len(raw) > 2:
            continue
        if w not in seen:
            seen.append(w)
    if not seen:
        seen = [w for w in raw if len(w) >= 2]
    return seen


def _fts_match_expr(terms: list[str]) -> str:
    # Quote each token safely for FTS5 OR matching; prefix-match tokens >= 5 chars
    parts = []
    for t in terms[:24]:
        clean = re.sub(r"[^a-z0-9_]", "", t)
        if not clean:
            continue
        if len(clean) >= 5:
            parts.append(f'"{clean}"*')
        else:
            parts.append(f'"{clean}"')
    return " OR ".join(parts)


def _corpus_fingerprint(root: Path) -> str:
    parts = ["schema:v3"]
    for rel in ("data/constraints.jsonl", "data/oracle_routes.jsonl"):
        p = root / rel
        if p.exists():
            st = p.stat()
            parts.append(f"{rel}:{st.st_size}:{int(st.st_mtime_ns)}")
    return "|".join(parts)


def _cache_db_path(root: Path) -> Path:
    cache_dir = root / ".negspace_cache"
    try:
        cache_dir.mkdir(parents=True, exist_ok=True)
        test_path = cache_dir / "index.sqlite"
        if os.access(cache_dir, os.W_OK):
            return test_path
    except OSError:
        pass
    fallback = Path.home() / ".cache" / "negspace"
    fallback.mkdir(parents=True, exist_ok=True)
    return fallback / "index.sqlite"


def ensure_fts_index(root: Path | None = None) -> sqlite3.Connection:
    """Return a read-ready SQLite FTS5 connection, rebuilding automatically if JSONL files changed."""
    r = root or repo_root()
    db_path = _cache_db_path(r)
    fp = _corpus_fingerprint(r)

    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    try:
        cur = conn.execute("SELECT val FROM meta WHERE key = 'fingerprint'")
        row = cur.fetchone()
        if row and row["val"] == fp:
            return conn
    except sqlite3.OperationalError:
        pass

    # Rebuild atomically inside transaction
    walls = load_constraints(r / "data" / "constraints.jsonl")
    oracles = load_oracle_routes(r / "data" / "oracle_routes.jsonl")

    with conn:
        conn.executescript(
            """
            DROP TABLE IF EXISTS meta;
            DROP TABLE IF EXISTS walls;
            DROP TABLE IF EXISTS walls_fts;
            DROP TABLE IF EXISTS oracles;
            DROP TABLE IF EXISTS oracles_fts;

            CREATE TABLE meta (key TEXT PRIMARY KEY, val TEXT);

            CREATE TABLE walls (
                rowid INTEGER PRIMARY KEY,
                id TEXT UNIQUE,
                pillar TEXT,
                domain TEXT,
                subdomain TEXT,
                signal_tier TEXT,
                source_kind TEXT,
                verifiability TEXT,
                proof_mode TEXT,
                proof_harness TEXT,
                surprisal INTEGER,
                scope TEXT,
                payload TEXT
            );

            CREATE VIRTUAL TABLE walls_fts USING fts5(
                id UNINDEXED,
                pillar,
                domain,
                subdomain,
                dont,
                when_txt,
                why_txt,
                proof,
                tokenize='porter unicode61'
            );

            CREATE TABLE oracles (
                rowid INTEGER PRIMARY KEY,
                id TEXT UNIQUE,
                pillar TEXT,
                domain TEXT,
                subdomain TEXT,
                oracle_tool TEXT,
                surprisal INTEGER,
                scope TEXT,
                payload TEXT
            );

            CREATE VIRTUAL TABLE oracles_fts USING fts5(
                id UNINDEXED,
                domain,
                subdomain,
                oracle_tool,
                dont,
                when_txt,
                why_txt,
                tokenize='porter unicode61'
            );
            """
        )

        conn.executemany(
            "INSERT INTO walls (rowid, id, pillar, domain, subdomain, signal_tier, source_kind, verifiability, proof_mode, proof_harness, surprisal, scope, payload) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)",
            [
                (
                    i,
                    w["id"],
                    w["pillar"],
                    w["domain"],
                    w["subdomain"],
                    w["signal_tier"],
                    w["source_kind"],
                    w["verifiability"],
                    w.get("proof_mode", "informal_only"),
                    w.get("proof_harness", ""),
                    int(w["surprisal"]),
                    w["scope"],
                    json.dumps(w, ensure_ascii=False),
                )
                for i, w in enumerate(walls, 1)
            ],
        )
        conn.executemany(
            "INSERT INTO walls_fts (rowid, id, pillar, domain, subdomain, dont, when_txt, why_txt, proof) VALUES (?,?,?,?,?,?,?,?,?)",
            [
                (
                    i,
                    w["id"],
                    w["pillar"],
                    w["domain"].replace("_", " "),
                    w["subdomain"].replace("_", " "),
                    w["dont"],
                    w["when"],
                    w["why_it_breaks"],
                    w["proof"],
                )
                for i, w in enumerate(walls, 1)
            ],
        )

        conn.executemany(
            "INSERT INTO oracles (rowid, id, pillar, domain, subdomain, oracle_tool, surprisal, scope, payload) VALUES (?,?,?,?,?,?,?,?,?)",
            [
                (
                    i,
                    o["id"],
                    o["pillar"],
                    o["domain"],
                    o["subdomain"],
                    o["oracle_tool"],
                    int(o.get("surprisal", 2)),
                    o.get("scope", "spec"),
                    json.dumps(o, ensure_ascii=False),
                )
                for i, o in enumerate(oracles, 1)
            ],
        )
        conn.executemany(
            "INSERT INTO oracles_fts (rowid, id, domain, subdomain, oracle_tool, dont, when_txt, why_txt) VALUES (?,?,?,?,?,?,?,?)",
            [
                (
                    i,
                    o["id"],
                    o["domain"].replace("_", " "),
                    o["subdomain"].replace("_", " "),
                    o["oracle_tool"],
                    o["dont"],
                    o["when"],
                    o["why_it_breaks"],
                )
                for i, o in enumerate(oracles, 1)
            ],
        )
        conn.execute("INSERT INTO meta (key, val) VALUES ('fingerprint', ?)", (fp,))

    return conn


def _term_coverage(doc: dict[str, Any], terms: list[str]) -> float:
    if not terms:
        return 1.0
    hay = " ".join(
        [
            doc.get("domain", "").replace("_", " "),
            doc.get("subdomain", "").replace("_", " "),
            doc.get("dont", ""),
            doc.get("when", ""),
            doc.get("why_it_breaks", ""),
            doc.get("proof", ""),
        ]
    ).lower()
    matched = sum(1 for t in terms if (t[:5] if len(t) >= 5 else t) in hay)
    return matched / len(terms)


def _score_local_scars(local_dir: Path | None, terms: list[str], filters: dict[str, Any]) -> list[tuple[float, dict[str, Any]]]:
    if not local_dir:
        return []
    local_file = Path(local_dir) / ".negspace" / "local.jsonl"
    if not local_file.exists():
        return []
    out: list[tuple[float, dict[str, Any]]] = []
    for line in local_file.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        rec = _normalize_record(json.loads(line), is_local=True)
        if filters.get("pillars") and rec["pillar"] not in filters["pillars"]:
            continue
        if filters.get("domains") and rec["domain"] not in filters["domains"]:
            continue
        if filters.get("proof_mode") and rec.get("proof_mode") != filters["proof_mode"]:
            continue
        if filters.get("proof_harness") and rec.get("proof_harness") != filters["proof_harness"]:
            continue
        cov = _term_coverage(rec, terms)
        if cov > 0:
            # High priority boost so project-specific CEGIS scars surface strongly
            out.append((25.0 * cov * (1.25 if rec.get("surprisal", 2) >= 3 else 1.0), rec))
    return out


def route_oracles(
    query: str,
    domains: list[str] | None = None,
    pillars: list[str] | None = None,
    max_tools: int = 5,
    root: Path | None = None,
) -> list[dict[str, Any]]:
    """Identify deterministic CLI tools/verifiers that should be run instead of relying on prose walls."""
    terms = query_terms(query)
    expr = _fts_match_expr(terms)
    if not expr:
        return []

    conn = ensure_fts_index(root)
    where = ["oracles_fts MATCH ?"]
    params: list[Any] = [expr]
    if pillars:
        ph = ",".join("?" for _ in pillars)
        where.append(f"o.pillar IN ({ph})")
        params.extend(pillars)
    if domains:
        ph = ",".join("?" for _ in domains)
        where.append(f"o.domain IN ({ph})")
        params.extend(domains)

    # Column weights: id(0), domain(2.0), subdomain(3.0), oracle_tool(3.5), dont(2.5), when(2.8), why(1.2)
    sql = f"""
        SELECT o.payload, (-bm25(oracles_fts, 0.0, 2.0, 3.0, 3.5, 2.5, 2.8, 1.2)) AS rank
        FROM oracles_fts
        JOIN oracles o ON o.rowid = oracles_fts.rowid
        WHERE {' AND '.join(where)}
        ORDER BY rank DESC
        LIMIT 40
    """
    try:
        rows = conn.execute(sql, params).fetchall()
    except sqlite3.OperationalError:
        return []

    by_tool: dict[str, list[tuple[float, dict[str, Any]]]] = defaultdict(list)
    for row in rows:
        rec = json.loads(row["payload"])
        cov = _term_coverage(rec, terms)
        matched = round(cov * len(terms)) if terms else 0
        # Trigger when >=2 distinct query concepts hit (supports multi-topic queries) or >=50% on short queries
        if len(terms) <= 2:
            if cov < 0.50:
                continue
        else:
            if matched < 2 and cov < 0.34:
                continue
        score = float(row["rank"]) * (0.30 + 0.70 * max(cov, min(matched / 3.0, 1.0)))
        if score < 11.5:
            continue
        by_tool[rec["oracle_tool"]].append((score, rec))

    ranked_tools: list[dict[str, Any]] = []
    for tool, hits in by_tool.items():
        hits.sort(key=lambda x: x[0], reverse=True)
        top_score = hits[0][0] + 0.25 * sum(s for s, _ in hits[1:4])
        ranked_tools.append(
            {
                "tool": tool,
                "score": round(top_score, 2),
                "matched_rules": len(hits),
                "examples": [
                    {"id": h["id"], "domain": h["domain"], "dont": h["dont"], "when": h["when"]}
                    for _, h in hits[:2]
                ],
            }
        )
    ranked_tools.sort(key=lambda x: x["score"], reverse=True)
    return ranked_tools[:max_tools]


def query_cage(
    goal: str,
    top_k: int = 12,
    pillars: list[str] | None = None,
    domains: list[str] | None = None,
    tier: str | None = None,
    primary_only: bool = True,
    min_surprisal: int = 2,
    scope: str | None = None,
    verifiability: str | None = None,
    proof_mode: str | None = None,
    proof_harness: str | None = None,
    stage: str | None = None,
    stpa: str | None = None,
    local_dir: Path | None = None,
    include_oracles: bool = True,
    root: Path | None = None,
) -> dict[str, Any]:
    """Compile a Spatio-Temporal Constraint Cage + deterministic oracle routing using SQLite FTS5."""
    terms = query_terms(goal)
    expr = _fts_match_expr(terms)
    conn = ensure_fts_index(root)
    tree_maps = load_tree_maps(root)

    where: list[str] = []
    params: list[Any] = []
    if expr:
        where.append("walls_fts MATCH ?")
        params.append(expr)
    if pillars:
        ph = ",".join("?" for _ in pillars)
        where.append(f"w.pillar IN ({ph})")
        params.extend(pillars)
    if domains:
        ph = ",".join("?" for _ in domains)
        where.append(f"w.domain IN ({ph})")
        params.extend(domains)
    if tier:
        where.append("w.signal_tier = ?")
        params.append(tier)
    if primary_only:
        where.append("w.source_kind = 'primary_blood'")
    if min_surprisal > 1:
        where.append("w.surprisal >= ?")
        params.append(min_surprisal)
    if scope:
        where.append("w.scope = ?")
        params.append(scope)
    if verifiability:
        where.append("w.verifiability = ?")
        params.append(verifiability)
    if proof_mode:
        where.append("w.proof_mode = ?")
        params.append(proof_mode)
    if proof_harness:
        where.append("w.proof_harness = ?")
        params.append(proof_harness)

    # Spatio-temporal filter via Experience Tree maps (or subdomain match fallback for non-tree domains)
    stage_q = (stage or "").strip().lower()
    stpa_q = (stpa or "").strip().lower()
    fetch_limit = 600 if (stage_q or stpa_q) else 250

    where_sql = ("WHERE " + " AND ".join(where)) if where else ""
    if expr:
        # Weights: id(0), pillar(0.8), domain(2.0), subdomain(3.0), dont(2.6), when(3.0), why(1.4), proof(0.9)
        sql = f"""
            SELECT w.payload, (-bm25(walls_fts, 0.0, 0.8, 2.0, 3.0, 2.6, 3.0, 1.4, 0.9)) AS rank
            FROM walls_fts
            JOIN walls w ON w.rowid = walls_fts.rowid
            {where_sql}
            ORDER BY rank DESC
            LIMIT {fetch_limit}
        """
    else:
        sql = f"""
            SELECT w.payload, (w.surprisal * 2.0) AS rank
            FROM walls w
            {where_sql}
            ORDER BY w.surprisal DESC, w.signal_tier ASC
            LIMIT {fetch_limit if (stage_q or stpa_q) else int(top_k)}
        """

    rows = conn.execute(sql, params).fetchall()
    scored: list[tuple[float, dict[str, Any]]] = []
    for row in rows:
        rec = json.loads(row["payload"])
        tm = tree_maps.get(rec["id"])
        if tm:
            rec["_stage"] = tm.get("node", "")
            rec["_stpa"] = tm.get("stpa", "")
        if stpa_q and rec.get("_stpa", "").lower() != stpa_q:
            continue
        if stage_q:
            node_l = rec.get("_stage", "").lower()
            sub_l = rec.get("subdomain", "").lower()
            when_l = rec.get("when", "").lower()
            if stage_q not in node_l and stage_q not in sub_l and stage_q not in when_l:
                continue
        base = max(float(row["rank"]), 0.01)
        cov = _term_coverage(rec, terms) if expr else 1.0
        # Multi-term coordination factor defeats single-word homonym traps
        score = base * (0.15 + 0.85 * cov)
        # Spatio-temporal boost when an exact Experience Tree stage matches
        if stage_q and stage_q in rec.get("_stage", "").lower():
            score *= 1.45
        # Surprisal & structural leverage multipliers
        if rec.get("surprisal", 2) >= 3:
            score *= 1.38
        if rec.get("scope") == "spec":
            score *= 1.18
        if rec.get("signal_tier") == "S":
            score *= 1.12
        score *= 1.25 if rec.get("source_kind") == "primary_blood" else 0.70
        scored.append((score, rec))

    # Merge any project-local CEGIS scars
    scored.extend(
        _score_local_scars(
            local_dir,
            terms,
            {
                "pillars": set(pillars) if pillars else None,
                "domains": set(domains) if domains else None,
                "proof_mode": proof_mode,
                "proof_harness": proof_harness,
            },
        )
    )

    scored.sort(key=lambda x: x[0], reverse=True)

    # Diversity guard: avoid >3 walls from identical subdomain flooding one cage
    chosen: list[dict[str, Any]] = []
    sub_counts: Counter[str] = Counter()
    for _, rec in scored:
        key = f"{rec['domain']}:{rec['subdomain']}"
        if sub_counts[key] >= 3 and len(scored) > top_k * 2:
            continue
        sub_counts[key] += 1
        chosen.append(rec)
        if len(chosen) >= top_k:
            break

    oracles = route_oracles(goal, domains=domains, pillars=pillars, root=root) if (include_oracles and goal) else []
    return {
        "goal": goal,
        "stage": stage_q or None,
        "stpa": stpa_q or None,
        "deterministic_oracles": oracles,
        "walls": chosen,
    }


def bm25_rank(
    docs: list[dict[str, Any]],
    query: str,
    top_k: int = 15,
    primary_only: bool = True,
) -> list[dict[str, Any]]:
    """Backward-compatible helper delegating to the FTS5 cage engine."""
    domains = list({d["domain"] for d in docs}) if docs and len({d["domain"] for d in docs}) < 85 else None
    res = query_cage(goal=query, top_k=top_k, domains=domains, primary_only=primary_only, include_oracles=False)
    return res["walls"]


def append_constraint(record: dict[str, Any], path: Path | None = None, local_dir: Path | None = None) -> dict[str, Any]:
    """Validate and append a newly discovered CEGIS/failure wall to local .negspace/local.jsonl or global corpus."""
    if local_dir is not None:
        data_path = Path(local_dir) / ".negspace" / "local.jsonl"
        data_path.parent.mkdir(parents=True, exist_ok=True)
    else:
        data_path = path or (repo_root() / "data" / "constraints.jsonl")

    required = ("id", "pillar", "domain", "subdomain", "signal_tier", "dont", "when", "why_it_breaks", "proof", "source_url")
    missing = [k for k in required if not str(record.get(k, "")).strip()]
    if missing:
        raise ValueError(f"Missing required constraint fields: {missing}")
    if record["signal_tier"] not in ("S", "A", "B"):
        raise ValueError("signal_tier must be one of S, A, B")
    if not str(record["source_url"]).startswith(("http://", "https://", "local://")):
        raise ValueError("source_url must start with http://, https://, or local://")

    pm = str(record.get("proof_mode", "informal_only")).strip()
    if pm not in VALID_PROOF_MODES:
        raise ValueError(f"proof_mode must be one of {VALID_PROOF_MODES} (static-analyzer rules belong in oracle_routes.jsonl)")
    ph = str(record.get("proof_harness", "")).strip()
    if pm == "code_provable":
        if ph not in VALID_PROOF_HARNESSES:
            raise ValueError(f"proof_harness must be one of {VALID_PROOF_HARNESSES} when proof_mode == 'code_provable'")
    else:
        ph = ""

    ver = str(record.get("verifiability", "partial_sim" if pm == "code_provable" else "non_formal")).strip()
    if ver not in ("non_formal", "partial_sim"):
        raise ValueError("verifiability must be non_formal or partial_sim (machine-checkable bugs belong in oracle_routes.jsonl)")
    surp = int(record.get("surprisal", 3))
    if surp not in (2, 3):
        raise ValueError("surprisal must be 2 or 3 (obvious surprisal=1 noise is rejected)")
    sc = str(record.get("scope", "spec")).strip()
    if sc not in ("spec", "craft"):
        raise ValueError("scope must be spec or craft")

    if data_path.exists():
        existing = [json.loads(l) for l in data_path.read_text(encoding="utf-8").splitlines() if l.strip()]
        if any(r["id"] == record["id"] for r in existing):
            raise ValueError(f"Duplicate constraint id: {record['id']}")

    clean = {
        "id": record["id"].strip(),
        "pillar": record["pillar"].strip(),
        "domain": record["domain"].strip(),
        "subdomain": record["subdomain"].strip(),
        "signal_tier": record["signal_tier"].strip(),
        "source_kind": record.get("source_kind") or classify_source_kind(record["source_url"]),
        "verifiability": ver,
        "proof_mode": pm,
        "proof_harness": ph,
        "surprisal": surp,
        "scope": sc,
        "dont": record["dont"].strip(),
        "when": record["when"].strip(),
        "why_it_breaks": record["why_it_breaks"].strip(),
        "proof": record["proof"].strip(),
        "source_url": record["source_url"].strip(),
    }
    with data_path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(clean, ensure_ascii=False) + "\n")
    return clean


def format_oracles(oracles: list[dict[str, Any]]) -> str:
    if not oracles:
        return ""
    lines = [
        "DETERMINISTIC ORACLES TO RUN FIRST (do NOT rely on prose for machine-checkable invariants — run these tools):"
    ]
    for o in oracles:
        ex = o["examples"][0] if o.get("examples") else {}
        hint = f" — e.g. [{ex.get('id', '')}] {ex.get('dont', '')[:110]}" if ex else ""
        lines.append(f"  - `{o['tool']}` ({o['matched_rules']} routed rules){hint}")
    return "\n".join(lines)


def format_wall(w: dict[str, Any]) -> str:
    kind = "LOCAL-SCAR" if w.get("_local") else ("PRIMARY" if w.get("source_kind", "primary_blood") == "primary_blood" else "ENCYC")
    surp = w.get("surprisal", 2)
    surp_tag = "DIAMOND-S3" if surp >= 3 else "SCAR-S2"
    sc_tag = str(w.get("scope", "spec")).upper()
    pm = w.get("proof_mode", "informal_only")
    ph = w.get("proof_harness", "")
    epistemic_tag = f"CODE-PROVABLE:{ph}" if pm == "code_provable" and ph else "INFORMAL-ONLY"
    return (
        f"[{w['id']}] ({w['domain']} / {w['subdomain']} | Tier {w['signal_tier']} | {surp_tag} | {sc_tag} | {epistemic_tag} | {kind})\n"
        f"  DON'T: {w['dont']}\n"
        f"  WHEN:  {w['when']}\n"
        f"  WHY:   {w['why_it_breaks']}\n"
        f"  PROOF: {w['proof']} ({w['source_url']})"
    )


def format_cage(walls: list[dict[str, Any]], oracles: list[dict[str, Any]] | None = None) -> str:
    parts: list[str] = []
    if oracles:
        parts.append(format_oracles(oracles))
    if walls:
        parts.append("\n\n".join(format_wall(w) for w in walls))
    return "\n\n".join(parts)


_YAML_RESERVED = {
    "true", "false", "yes", "no", "on", "off", "null", "none", "~", "y", "n",
}
_YAML_NUM_RE = re.compile(r"^[+-]?(\d+(\.\d*)?|\.\d+)([eE][+-]?\d+)?$|^0x[0-9a-fA-F]+$|^0o[0-7]+$")
_YAML_UNSAFE_SUBSTRS = (": ", " #", "\t", "\n", "\r", "\\", '"', "'", "{", "}", "[", "]", "<!--")
_YAML_UNSAFE_START = ("-", "?", ":", ",", "&", "*", "!", "|", ">", "%", "@", "`", "#", " ")


def yaml_scalar(value: Any) -> str:
    """Serialize a scalar to valid, compact YAML 1.2 without external dependencies."""
    s = " ".join(str(value or "").split())
    if not s:
        return '""'
    low = s.lower()
    if (
        low in _YAML_RESERVED
        or _YAML_NUM_RE.match(s)
        or s.endswith(":")
        or s.startswith(_YAML_UNSAFE_START)
        or any(tok in s for tok in _YAML_UNSAFE_SUBSTRS)
    ):
        return json.dumps(s, ensure_ascii=False)
    return s


def _xml_attr(value: str) -> str:
    return (
        " ".join(str(value or "").split())
        .replace("&", "&amp;")
        .replace('"', "&quot;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )


def format_wall_yaml(w: dict[str, Any], compact: bool = False) -> str:
    """Format a single constraint wall as a compact YAML list item."""
    pm = w.get("proof_mode", "informal_only")
    ph = w.get("proof_harness", "")
    mode = f"code_provable:{ph}" if (pm == "code_provable" and ph) else "informal_only"
    meta_parts = [f"T:{w.get('signal_tier', 'A')}", f"S{w.get('surprisal', 2)}", mode]
    if w.get("_stage"):
        meta_parts.append(f"stage:{w['_stage']}")
    if w.get("_stpa"):
        meta_parts.append(f"stpa:{w['_stpa']}")
    if w.get("_local"):
        meta_parts.append("local")

    lines = [
        f"  - id: {yaml_scalar(w['id'])}  # {' | '.join(meta_parts)}",
        f"    domain: {yaml_scalar(w.get('domain', ''))}",
        f"    if: {yaml_scalar(w.get('when', ''))}",
        f"    forbid: {yaml_scalar(w.get('dont', ''))}",
        f"    why: {yaml_scalar(w.get('why_it_breaks', ''))}",
    ]
    if not compact:
        lines.append(f"    proof: {yaml_scalar(w.get('proof', ''))}")
        lines.append(f"    src: {yaml_scalar(w.get('source_url', ''))}")
    return "\n".join(lines)


def format_cage_yaml(
    walls: list[dict[str, Any]],
    oracles: list[dict[str, Any]] | None = None,
    *,
    goal: str = "",
    stage: str | None = None,
    stpa: str | None = None,
    compact: bool = False,
    wrapped: bool = True,
) -> str:
    """Render a Spatio-Temporal Constraint Cage in compact YAML, optionally wrapped in <constraints>...</constraints>."""
    body: list[str] = []
    if oracles:
        body.append("run_oracles_first:")
        for o in oracles:
            ex = o["examples"][0] if o.get("examples") else {}
            body.append(f"  - tool: {yaml_scalar(o['tool'])}")
            body.append(f"    routed_rules: {int(o.get('matched_rules', 1))}")
            if ex:
                body.append(f"    example: {yaml_scalar(ex.get('dont', '')[:120])}")
    else:
        body.append("run_oracles_first: []")

    if walls:
        body.append("walls:")
        for w in walls:
            body.append(format_wall_yaml(w, compact=compact))
    else:
        body.append("walls: []")

    yaml_text = "\n".join(body)
    if not wrapped:
        return yaml_text

    attrs = [f'count="{len(walls)}"', 'format="yaml"']
    if goal:
        attrs.insert(0, f'goal="{_xml_attr(goal)}"')
    if stage:
        attrs.append(f'stage="{_xml_attr(stage)}"')
    if stpa:
        attrs.append(f'stpa="{_xml_attr(stpa)}"')
    return f"<constraints {' '.join(attrs)}>\n{yaml_text}\n</constraints>"


def resolve_default_paths(domains: list[str] | None, explicit_paths: list[str] | None) -> list[str]:
    if explicit_paths:
        out: list[str] = []
        for item in explicit_paths:
            for part in str(item).split(","):
                p = part.strip()
                if p and p not in out:
                    out.append(p)
        return out
    if not domains:
        return []
    out = []
    for d in domains:
        for p in DEFAULT_DOMAIN_PATHS.get(d, []):
            if p not in out:
                out.append(p)
    return out


def slugify_name(name: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", (name or "custom").lower()).strip("-")
    return s[:48] or "custom"


def render_claude_rule(
    walls: list[dict[str, Any]],
    oracles: list[dict[str, Any]],
    *,
    title: str,
    goal: str = "",
    stage: str | None = None,
    stpa: str | None = None,
    paths: list[str] | None = None,
    compact: bool = True,
) -> str:
    """Render a Claude Code path-scoped rule file (.claude/rules/*.md) with YAML frontmatter."""
    fm_lines: list[str] = []
    if paths:
        fm_lines.append("---")
        fm_lines.append("paths:")
        for p in paths:
            fm_lines.append(f"  - {yaml_scalar(p)}")
        fm_lines.append("---")
        fm_lines.append("")

    cage = format_cage_yaml(walls, oracles, goal=goal or title, stage=stage, stpa=stpa, compact=compact, wrapped=True)
    lines = fm_lines + [
        f"# Negative Space Rules: {title}",
        "",
        "Apply these verified failure walls ONLY when their `if` regime triggers. Run any `run_oracles_first` CLI tools before editing; for `code_provable:*` walls, write and run a minimal reproducer instead of debating in prose.",
        "",
        cage,
        "",
        "> Drill down on full proof/URL via `rg \"<WALL_ID>\" data/constraints.jsonl` or recompile live via `negspace cage \"<goal>\" --format yaml`.",
        "",
    ]
    return "\n".join(lines)


def render_cursor_mdc(
    walls: list[dict[str, Any]],
    oracles: list[dict[str, Any]],
    *,
    title: str,
    goal: str = "",
    stage: str | None = None,
    stpa: str | None = None,
    globs: list[str] | None = None,
    always_apply: bool = False,
    compact: bool = True,
) -> str:
    """Render a Cursor scoped rule file (.cursor/rules/*.mdc) with YAML frontmatter."""
    desc = f"Verified negative-space failure walls and deterministic CLI oracles for {goal or title}. Apply when designing, reviewing, or debugging in this scope."
    fm = [
        "---",
        f"description: {yaml_scalar(desc)}",
    ]
    if globs:
        fm.append(f"globs: {yaml_scalar(', '.join(globs))}")
    fm.append(f"alwaysApply: {'true' if always_apply else 'false'}")
    fm.append("---")
    fm.append("")

    cage = format_cage_yaml(walls, oracles, goal=goal or title, stage=stage, stpa=stpa, compact=compact, wrapped=True)
    lines = fm + [
        f"# Negative Space Rules: {title}",
        "",
        "Apply only walls whose `if` regime genuinely triggers. Run `run_oracles_first` CLI verifiers before hand-checking.",
        "",
        cage,
        "",
        "> Level-3 drill-down: `rg \"<WALL_ID>\" data/constraints.jsonl` or `negspace cage \"<goal>\" --format yaml`.",
        "",
    ]
    return "\n".join(lines)


def render_skill_md(
    walls: list[dict[str, Any]],
    oracles: list[dict[str, Any]],
    *,
    skill_name: str,
    title: str,
    goal: str = "",
    domains: list[str] | None = None,
    stage: str | None = None,
    stpa: str | None = None,
    compact: bool = True,
) -> str:
    """Render an AAIF progressive-disclosure Agent Skill (SKILL.md) with YAML frontmatter."""
    desc = (
        f"Negative-space failure audit and deterministic oracle routing for {goal or title}. "
        "Use before finalizing architectures, contracts, deals, or code in this scope to catch non-obvious empirical failure walls."
    )
    dom_flag = " ".join(f"--domain {d}" for d in (domains or []))
    stage_flag = f" --stage {stage}" if stage else ""
    cage = format_cage_yaml(walls, oracles, goal=goal or title, stage=stage, stpa=stpa, compact=compact, wrapped=True)
    lines = [
        "---",
        f"name: {slugify_name(skill_name)}",
        f"description: {yaml_scalar(desc)}",
        "---",
        "",
        f"# Negative Space Skill — {title}",
        "",
        "## Protocol (Draft -> Hybrid Prosecutor -> Repair)",
        "1. **Draft complete core solution first** (never obsess over narrow walls before establishing sound baseline fundamentals).",
        "2. **Run Layer-0 CLI oracles first** (`run_oracles_first` below) whenever a deterministic checker exists.",
        "3. **Prove `code_provable:*` walls in code** (minimal PoC / simulation / SMT / SQL repro) instead of debating in prose.",
        "4. **Prosecute against triggered walls below** (only fire when `if` genuinely matches; ignore inapplicable walls) alongside a full open adversarial audit.",
        "5. **Repair structurally** without breaking baseline coherence.",
        "",
        cage,
        "",
        "## Level-3 Drill-Down (Full Corpus Without Context Bloat)",
        "```bash",
        f'negspace cage "<specific sub-problem>" {dom_flag}{stage_flag} --format yaml --top 12'.replace("  ", " "),
        'rg -i "<WALL_ID or keyword>" data/constraints.jsonl',
        "```",
        "",
    ]
    return "\n".join(lines)
