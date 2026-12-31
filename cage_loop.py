#!/usr/bin/env python3
"""
cage_loop.py — Turn Negative-Space Constraints into an Adversarial Optimization Cage.

Modes:
  --mode prompt  : Emit a complete Constraint Cage + Adversarial Prosecutor prompt pack
                   ready to paste into Claude Code, Codex, Antigravity, or any LLM loop.
  --mode claude  : Execute an automated iterative Synthesizer <-> Adversarial Prosecutor loop
                   using headless `claude -p` until `violations == []` or `--max-rounds` is hit.

Usage:
  python3 cage_loop.py --goal "Design an FHE cloud inference service" --top 15 --mode prompt
  python3 cage_loop.py --goal "B2B SaaS pricing + enterprise sales motion" --domain sales --top 15 --mode claude
"""
import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

from query import bm25_rank, load_all


def format_cage_block(walls):
    lines = []
    for w in walls:
        lines.append(
            f"- [{w['id']}] ({w['domain']} / {w['subdomain']} | Tier {w['signal_tier']})\n"
            f"  DON'T: {w['dont']}\n"
            f"  WHEN:  {w['when']}\n"
            f"  WHY:   {w['why_it_breaks']}\n"
            f"  PROOF: {w['proof']} ({w['source_url']})"
        )
    return "\n".join(lines)


def build_synthesizer_prompt(goal, cage_text, prior_solution=None, prior_kills=None):
    base = f"""You are solving the following problem under a HARD CONSTRAINT CAGE mined from real historical failures, exploits, bankruptcies, counterexamples, and recalls.

GOAL:
{goal}

HARD CONSTRAINT CAGE (EVERY APPLICABLE WALL MUST BE STRUCTURALLY SATISFIED — ZERO HANDWAVING):
{cage_text}
"""
    if prior_solution and prior_kills:
        base += f"""
YOUR PREVIOUS CANDIDATE SOLUTION WAS KILLED BY THE ADVERSARIAL PROSECUTOR:
{prior_solution}

EXACT PROSECUTOR KILLS & CONTRADICTIONS TO FIX STRUCTURALLY:
{prior_kills}

Re-architect the solution so EVERY kill above is mathematically, legally, physically, or economically neutralized without breaking any other wall. Do NOT paper over contradictions with prose — change the structure or numbers until every wall holds simultaneously.
"""
    else:
        base += """
All cheap shortcuts and clichés are wall-blocked. Because you are cornered inside these walls, find a genuinely structural, non-obvious design that achieves the GOAL while surviving every applicable wall. Explicitly cite which `[ID]` wall each structural decision neutralizes.
"""
    return base


def build_prosecutor_prompt(goal, cage_text, candidate):
    return f"""You are a ruthless Adversarial Prosecutor. Your ONLY job is to try to KILL the candidate solution below by proving either:
(a) it violates or handwaves an applicable mined wall from the Constraint Cage, OR
(b) two of its own guards/numbers/legal terms contradict each other mathematically, physically, or legally.

Do NOT invent fake kills for walls whose `WHEN` regime genuinely does not overlap with the candidate. Be brutally honest and rigorous.

GOAL:
{goal}

MINED CONSTRAINT CAGE:
{cage_text}

CANDIDATE SOLUTION TO PROSECUTE:
{candidate}

Respond strictly in valid JSON with this exact schema:
{{
  "killed": true or false,
  "violations": [
    {{
      "wall_id": "ID or CROSS_WALL_CONTRADICTION",
      "how_it_dies": "Exact causal/mathematical/legal/physical proof of failure",
      "required_structural_fix": "Concrete structural change required"
    }}
  ],
  "verdict_summary": "1-3 sentence ruthless assessment"
}}
"""


def run_claude(prompt):
    res = subprocess.run(
        ["claude", "-p", prompt],
        capture_output=True,
        text=True,
    )
    if res.returncode != 0:
        raise RuntimeError(f"claude CLI failed ({res.returncode}): {res.stderr.strip()}")
    return res.stdout.strip()


def extract_json_obj(text):
    start = text.find("{")
    end = text.rfind("}")
    if start == -1 or end == -1 or end <= start:
        return {"killed": True, "violations": [{"wall_id": "PARSE_ERR", "how_it_dies": text[:500], "required_structural_fix": "Return strict JSON"}], "verdict_summary": "Non-JSON prosecutor output"}
    try:
        return json.loads(text[start : end + 1])
    except json.JSONDecodeError:
        return {"killed": True, "violations": [{"wall_id": "PARSE_ERR", "how_it_dies": text[:500], "required_structural_fix": "Return strict JSON"}], "verdict_summary": "Invalid JSON prosecutor output"}


def main():
    ap = argparse.ArgumentParser(description="Compile a Constraint Cage or run an iterative Synthesizer <-> Prosecutor loop.")
    ap.add_argument("--goal", required=True, help="Target problem, optimization goal, architecture, deal, or plan")
    ap.add_argument("--domain", action="append", help="Optional domain filter (repeatable)")
    ap.add_argument("--tier", choices=["S", "A", "B"], help="Optional minimum/exact signal tier filter")
    ap.add_argument("--top", type=int, default=15, help="Number of BM25-matched walls in the cage (default 15)")
    ap.add_argument("--mode", choices=["prompt", "claude"], default="prompt", help="'prompt' prints ready-to-use cage prompts; 'claude' runs live loop via headless claude CLI")
    ap.add_argument("--max-rounds", type=int, default=4, help="Max Synthesizer <-> Prosecutor iterations in --mode claude")
    ap.add_argument("--out", help="Optional path to save full JSON transcript of the loop")
    args = ap.parse_args()

    docs = load_all()
    if args.domain:
        allowed = set(args.domain)
        docs = [d for d in docs if d["domain"] in allowed]
    if args.tier:
        docs = [d for d in docs if d["signal_tier"] == args.tier]

    walls = bm25_rank(docs, args.goal, top_k=args.top)
    if not walls:
        sys.exit("No matching constraints found for that goal/filter. Try broadening --domain or --goal keywords.")

    cage_text = format_cage_block(walls)

    if args.mode == "prompt":
        print("=" * 78)
        print("SYNTHESIZER PROMPT (PASTE INTO ANY FRONTIER MODEL / AGENT)")
        print("=" * 78)
        print(build_synthesizer_prompt(args.goal, cage_text))
        print("\n" + "=" * 78)
        print("ADVERSARIAL PROSECUTOR PROMPT (RUN AGAINST CANDIDATE OUTPUT)")
        print("=" * 78)
        print(build_prosecutor_prompt(args.goal, cage_text, "<PASTE CANDIDATE SOLUTION HERE>"))
        return

    if not shutil.which("claude"):
        sys.exit("`claude` CLI not found on PATH. Use --mode prompt or install Claude Code CLI.")

    history = []
    candidate = None
    kills = None

    for r in range(1, args.max_rounds + 1):
        print(f"\n[ROUND {r}/{args.max_rounds}] Synthesizing inside {len(walls)}-wall cage...", file=sys.stderr)
        s_prompt = build_synthesizer_prompt(args.goal, cage_text, candidate, kills)
        candidate = run_claude(s_prompt)

        print(f"[ROUND {r}/{args.max_rounds}] Prosecuting candidate against {len(walls)} walls...", file=sys.stderr)
        p_prompt = build_prosecutor_prompt(args.goal, cage_text, candidate)
        p_raw = run_claude(p_prompt)
        verdict = extract_json_obj(p_raw)

        v_count = len(verdict.get("violations") or [])
        killed = bool(verdict.get("killed", v_count > 0))
        print(f"[ROUND {r}/{args.max_rounds}] Verdict: killed={killed} ({v_count} violations) — {verdict.get('verdict_summary','')}", file=sys.stderr)

        history.append({"round": r, "candidate": candidate, "prosecution": verdict})
        if not killed and v_count == 0:
            print(f"\nCONVERGED TO 0 KILLS ON ROUND {r}!", file=sys.stderr)
            break
        kills = json.dumps(verdict, indent=2)

    if args.out:
        Path(args.out).write_text(json.dumps({"goal": args.goal, "walls": walls, "history": history}, indent=2, ensure_ascii=False))
        print(f"Saved full cage loop trace -> {args.out}", file=sys.stderr)

    print(candidate)


if __name__ == "__main__":
    main()
