#!/usr/bin/env python3
"""Strict CI integrity verifier for negative-space (pure-YAML data repo + anti-injection hygiene)."""
from __future__ import annotations

import re
import sys
from collections import Counter
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DOMAINS_DIR = DATA / "domains"
ORACLES_YAML = DATA / "oracles.yaml"
ROLES_YAML = DATA / "roles.yaml"
INDEX_YAML = DATA / "index.yaml"
TREES_DIR = ROOT / "trees"
README = ROOT / "README.md"
LLMS = ROOT / "llms.txt"
EPISTEMIC_AUDIT = ROOT / "EPISTEMIC_AUDIT.md"

REQUIRED_WALL_KEYS = {
    "id",
    "subdomain",
    "tier",
    "surprisal",
    "scope",
    "proof_mode",
    "if",
    "forbid",
    "why",
    "proof",
    "src",
}

VALID_HARNESSES = {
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
}

VALID_STPA = {"omitted", "wrong_regime", "bad_timing", "overdone"}
VALID_ENVS = {"kind", "hybrid", "wicked"}

# Anti-AI-Hulud security gate: reject hidden Unicode tags, BiDi overrides, zero-width smuggling, and HTML comments
FORBIDDEN_INJECTION_RE = re.compile(
    r"[\u200B-\u200F\u202A-\u202E\u2066-\u2069\uFEFF\U000E0000-\U000E007F]|<!--"
)


def load_yaml(path: Path) -> dict:
    loader = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
    return yaml.load(path.read_text(encoding="utf-8"), Loader=loader)


def main() -> None:
    errors: list[str] = []

    for forbidden in ("domains", "src", "pyproject.toml"):
        if (ROOT / forbidden).exists():
            errors.append(f"Pure-YAML data invariant violated: `{forbidden}` must not exist.")

    stray_jsonl = sorted(p.name for p in DATA.glob("*.jsonl"))
    if stray_jsonl:
        errors.append(f"Legacy JSONL files still in data/: {stray_jsonl}")

    for req in (DOMAINS_DIR, ORACLES_YAML, ROLES_YAML, INDEX_YAML, TREES_DIR / "README.md", ROOT / "skill" / "SKILL.md"):
        if not req.exists():
            sys.exit(f"Missing required artifact: {req}")

    domain_files = sorted(DOMAINS_DIR.glob("*.yaml"))
    if not domain_files:
        sys.exit("No domain YAML files found in data/domains/")

    seen_ids: set[str] = set()
    by_dom: Counter[str] = Counter()
    dom_envs: dict[str, str] = {}
    role_counts: Counter[str] = Counter()
    geo_counts: Counter[str] = Counter()
    total_cp = 0
    total_inf = 0
    total_s3 = 0
    total_cue = 0

    for p in domain_files:
        raw_txt = p.read_text(encoding="utf-8")
        m = FORBIDDEN_INJECTION_RE.search(raw_txt)
        if m:
            errors.append(f"{p.name}: forbidden hidden Unicode/HTML token {m.group(0)!r}")
        try:
            doc = load_yaml(p)
        except Exception as exc:
            errors.append(f"{p.name}: invalid YAML ({exc})")
            continue
        dom = doc.get("domain")
        if dom != p.stem:
            errors.append(f"{p.name}: domain header `{dom}` != filename stem `{p.stem}`")
        env_val = doc.get("env")
        if env_val not in VALID_ENVS:
            errors.append(f"{p.name}: invalid or missing env {env_val!r}")
        else:
            dom_envs[dom] = env_val
        walls = doc.get("walls")
        if not isinstance(walls, list) or not walls:
            errors.append(f"{p.name}: empty or non-list walls")
            continue

        d_cp = d_inf = d_s3 = 0
        for w in walls:
            missing = REQUIRED_WALL_KEYS - set(w.keys())
            if missing:
                errors.append(f"{p.name}: wall {w.get('id', '?')} missing keys {missing}")
                continue
            cid = str(w["id"])
            if cid in seen_ids:
                errors.append(f"Duplicate wall ID: {cid}")
            seen_ids.add(cid)
            if w["tier"] not in ("S", "A", "B"):
                errors.append(f"{cid}: invalid tier {w['tier']}")
            if w["surprisal"] not in (1, 2, 3):
                errors.append(f"{cid}: invalid surprisal={w['surprisal']}")
            if w["scope"] not in ("spec", "craft"):
                errors.append(f"{cid}: invalid scope {w['scope']}")
            pm = w["proof_mode"]
            if pm == "code_provable":
                d_cp += 1
                if w.get("harness") not in VALID_HARNESSES:
                    errors.append(f"{cid}: code_provable missing valid harness {w.get('harness')!r}")
            elif pm == "informal_only":
                d_inf += 1
                if w.get("harness"):
                    errors.append(f"{cid}: informal_only must not declare harness {w.get('harness')!r}")
            else:
                errors.append(f"{cid}: invalid proof_mode {pm}")
            if "stpa" in w and w["stpa"] not in VALID_STPA:
                errors.append(f"{cid}: invalid stpa {w['stpa']}")
            if "geo" in w:
                if not isinstance(w["geo"], str) or not w["geo"].strip():
                    errors.append(f"{cid}: invalid geo {w['geo']!r}")
                else:
                    geo_counts[w["geo"].strip()] += 1
            if "role" in w:
                if not isinstance(w["role"], str) or not w["role"].strip():
                    errors.append(f"{cid}: invalid role {w['role']!r}")
                else:
                    role_counts[w["role"].strip()] += 1
            if "cue" in w:
                if not isinstance(w["cue"], str) or len(w["cue"].strip()) < 15:
                    errors.append(f"{cid}: invalid or shallow cue {w['cue']!r}")
                else:
                    total_cue += 1
            if int(w["surprisal"]) == 3:
                d_s3 += 1
            src = str(w["src"])
            if not src.startswith(("http://", "https://")) or "wikipedia.org" in src.lower():
                errors.append(f"{cid}: invalid or Wikipedia src {src}")
            for eu in w.get("extra_src") or []:
                if not str(eu).startswith(("http://", "https://")) or "wikipedia.org" in str(eu).lower():
                    errors.append(f"{cid}: invalid or Wikipedia extra_src {eu}")
            if len(str(w["forbid"])) < 20 or len(str(w["if"])) < 15 or len(str(w["why"])) < 30:
                errors.append(f"{cid}: shallow text")
            by_dom[dom] += 1

        st = doc.get("stats", {})
        if st.get("total") != len(walls) or st.get("code_provable") != d_cp or st.get("informal_only") != d_inf or st.get("diamond_s3") != d_s3:
            errors.append(f"{p.name}: header stats mismatch")
        total_cp += d_cp
        total_inf += d_inf
        total_s3 += d_s3

    o_raw = ORACLES_YAML.read_text(encoding="utf-8")
    if FORBIDDEN_INJECTION_RE.search(o_raw):
        errors.append("data/oracles.yaml contains forbidden hidden Unicode/HTML token")
    oracle_doc = load_yaml(ORACLES_YAML)
    seen_oids: set[str] = set()
    oracle_total = 0
    for t in oracle_doc.get("tools", []):
        if not t.get("tool") or not isinstance(t.get("rules"), list):
            errors.append(f"Invalid oracle tool block: {t.get('tool')}")
            continue
        for r in t["rules"]:
            oid = str(r.get("id", ""))
            if not oid or oid in seen_oids or oid in seen_ids:
                errors.append(f"Invalid or duplicate oracle ID: {oid}")
            seen_oids.add(oid)
            oracle_total += 1
    if oracle_total != oracle_doc.get("total_rules"):
        errors.append(f"oracles.yaml total_rules ({oracle_doc.get('total_rules')}) != actual ({oracle_total})")

    idx_raw = INDEX_YAML.read_text(encoding="utf-8")
    idx_lines = len(idx_raw.splitlines())
    if idx_lines > 200:
        errors.append(f"data/index.yaml exceeds Anthropic 200-line budget ({idx_lines} lines)")
    idx_doc = load_yaml(INDEX_YAML)
    total_walls = total_cp + total_inf
    if idx_doc.get("stats", {}).get("total_walls") != total_walls:
        errors.append(f"index.yaml total_walls ({idx_doc.get('stats', {}).get('total_walls')}) != actual ({total_walls})")
    if idx_doc.get("roles") != "data/roles.yaml":
        errors.append("index.yaml missing `roles: data/roles.yaml` pointer")
    for p_slug, p_doms in (idx_doc.get("pillars") or {}).items():
        for d_slug, d_meta in (p_doms or {}).items():
            d_env = (d_meta or {}).get("env")
            if d_env not in VALID_ENVS or d_env != dom_envs.get(d_slug):
                errors.append(f"index.yaml env mismatch on {d_slug}: {d_env!r} vs {dom_envs.get(d_slug)!r}")

    roles_raw = ROLES_YAML.read_text(encoding="utf-8")
    if FORBIDDEN_INJECTION_RE.search(roles_raw):
        errors.append("data/roles.yaml contains forbidden hidden Unicode/HTML token")
    roles_doc = load_yaml(ROLES_YAML)
    r_stats = roles_doc.get("stats", {})
    if r_stats.get("total_role_walls") != sum(role_counts.values()) or r_stats.get("unique_roles") != len(role_counts):
        errors.append("data/roles.yaml role stats mismatch")
    if r_stats.get("total_geo_walls") != sum(geo_counts.values()) or r_stats.get("unique_geos") != len(geo_counts):
        errors.append("data/roles.yaml geo stats mismatch")
    if set((roles_doc.get("roles") or {}).keys()) != set(role_counts.keys()):
        errors.append("data/roles.yaml role keys mismatch")
    if set((roles_doc.get("geos") or {}).keys()) != set(geo_counts.keys()):
        errors.append("data/roles.yaml geo keys mismatch")

    tree_files = sorted(TREES_DIR.glob("*.yaml"))
    if len(tree_files) < 4:
        errors.append(f"Expected >=4 native YAML Experience Trees in trees/, found {len(tree_files)}")
    for tf in tree_files:
        tdoc = load_yaml(tf)
        t_count = sum(len(s.get("walls", [])) for s in tdoc.get("stages", []))
        if t_count != by_dom[tdoc.get("domain", "")]:
            errors.append(f"{tf.name}: tree wall count ({t_count}) != domain count ({by_dom[tdoc.get('domain', '')]})")

    skill_raw = (ROOT / "skill" / "SKILL.md").read_text(encoding="utf-8")
    if FORBIDDEN_INJECTION_RE.search(skill_raw):
        errors.append("skill/SKILL.md contains forbidden hidden Unicode/HTML token")
    fm_parts = skill_raw.split("---\n", 2)
    if len(fm_parts) < 3 or not isinstance(yaml.load(fm_parts[1], Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader)), dict):
        errors.append("skill/SKILL.md has invalid YAML frontmatter")

    rtxt = README.read_text(encoding="utf-8")
    ltxt = LLMS.read_text(encoding="utf-8")
    etx = EPISTEMIC_AUDIT.read_text(encoding="utf-8")
    for dom in by_dom:
        rel = f"data/domains/{dom}.yaml"
        if rel not in rtxt:
            errors.append(f"README.md missing link to {rel}")
        if rel not in ltxt:
            errors.append(f"llms.txt missing link to {rel}")
        if rel not in etx:
            errors.append(f"EPISTEMIC_AUDIT.md missing link to {rel}")

    for required_doc in ("THESIS.md", "SOURCES.md", "BENCHMARK.md", "EPISTEMIC_AUDIT.md", "trees/README.md", "skill/SKILL.md"):
        doc_path = ROOT / required_doc
        if not doc_path.exists():
            errors.append(f"Missing {required_doc}")
        else:
            dtxt = doc_path.read_text(encoding="utf-8")
            if ".jsonl" in dtxt:
                errors.append(f"{required_doc}: stale .jsonl reference found")

    stray_root_py = sorted(p.name for p in ROOT.glob("*.py"))
    if stray_root_py:
        errors.append(f"Stray root .py scripts detected: {stray_root_py}")

    if errors:
        print(f"FAILED with {len(errors)} error(s):")
        for e in errors[:30]:
            print(" -", e)
        sys.exit(1)

    print(
        f"ALL CHECKS PASSED (PURE YAML): {total_walls:,} 100% primary-blood walls across {len(domain_files)} YAML files "
        f"({total_cp:,} code_provable + {total_inf:,} informal_only | {total_s3:,} Diamond S3 | cue:{total_cue:,}) + "
        f"{oracle_total:,} Layer-0 oracles in data/oracles.yaml + {len(role_counts)} roles/{len(geo_counts)} geos in data/roles.yaml + "
        f"{len(tree_files)} native YAML trees + data/index.yaml ({idx_lines} lines) + zero JSONL/CLI bloat + anti-injection verified."
    )


if __name__ == "__main__":
    main()
