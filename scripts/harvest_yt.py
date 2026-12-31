#!/usr/bin/env python3
"""
Batch YouTube Practitioner Transcript Harvester (`yt-dlp` + Proxy Pool + Dedup).

Features:
- Supports direct mode, single `--proxy URL`, or rotating `--proxy-file proxies.txt`
  (automatically rotates proxies across workers, backs off & quarantines failing proxies).
- Global deduplication against existing `data/constraints.jsonl` YouTube IDs and any
  already-harvested buckets in `--out-dir` (safe resume).
- Subtitle-only (`--no-simulate --skip-download --write-auto-sub --write-sub`),
  clean VTT deduplication, sliding-window chunking for long talks.
- Accepts either a JSON manifest (`[{"bucket": "...", "domain": "...", "query": "ytsearch5:..."}]`)
  or single ad-hoc `--bucket`, `--domain`, `--query`.

Examples:
  python3 scripts/harvest_yt.py --manifest jobs.json --out-dir raw/wave17 --workers 8
  python3 scripts/harvest_yt.py --manifest jobs.json --out-dir raw/wave17 --proxy-file proxies.txt --workers 12
  python3 scripts/harvest_yt.py --bucket pro_plumber --domain architecture_acoustics_hvac --query "ytsearch6:Roger Wakefield plumbing mistakes" --proxy socks5://127.0.0.1:1080
"""
from __future__ import annotations

import argparse
import itertools
import json
import os
import random
import re
import subprocess
import sys
import tempfile
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class ProxyPool:
    """Thread-safe rotating proxy pool with failure quarantine."""

    def __init__(self, proxies: list[str] | None = None) -> None:
        self._proxies = [p.strip() for p in (proxies or []) if p.strip() and not p.strip().startswith("#")]
        self._lock = threading.Lock()
        self._idx = 0
        self._fails: dict[str, int] = {}

    @property
    def enabled(self) -> bool:
        return bool(self._proxies)

    def count(self) -> int:
        return len(self._proxies)

    def acquire(self) -> str | None:
        if not self._proxies:
            return None
        with self._lock:
            n = len(self._proxies)
            for _ in range(n):
                p = self._proxies[self._idx % n]
                self._idx += 1
                if self._fails.get(p, 0) < 3:
                    return p
            # If every proxy hit 3 failures, reset counters and keep trying
            self._fails.clear()
            p = self._proxies[self._idx % n]
            self._idx += 1
            return p

    def report_failure(self, proxy: str | None) -> None:
        if not proxy:
            return
        with self._lock:
            self._fails[proxy] = self._fails.get(proxy, 0) + 1

    def report_success(self, proxy: str | None) -> None:
        if not proxy:
            return
        with self._lock:
            if proxy in self._fails:
                self._fails[proxy] = max(0, self._fails[proxy] - 1)


def load_known_video_ids(extra_dirs: list[Path]) -> set[str]:
    """Collect YouTube video IDs already mined in constraints.jsonl or existing raw dirs."""
    ids: set[str] = set()
    vid_re = re.compile(r"(?:v=|youtu\.be/)([A-Za-z0-9_-]{11})")
    jsonl = ROOT / "data" / "constraints.jsonl"
    if jsonl.exists():
        for m in vid_re.finditer(jsonl.read_text(encoding="utf-8", errors="ignore")):
            ids.add(m.group(1))
    for d in extra_dirs:
        if not d.exists():
            continue
        for f in d.glob("*.json"):
            try:
                for m in vid_re.finditer(f.read_text(encoding="utf-8", errors="ignore")):
                    ids.add(m.group(1))
            except Exception:
                pass
    return ids


def clean_vtt(vtt_text: str) -> str:
    """Strip WebVTT timestamps, tags, and YouTube rolling-caption duplicate lines."""
    lines: list[str] = []
    recent: list[str] = []
    for raw_ln in vtt_text.splitlines():
        s = re.sub(r"<[^>]+>", "", raw_ln.strip())
        s = re.sub(r"&nbsp;|&amp;|&gt;|&lt;", " ", s).strip()
        if not s or s.startswith(("WEBVTT", "Kind:", "Language:", "NOTE", "STYLE")) or "-->" in s or s.isdigit():
            continue
        if s in recent:
            continue
        recent.append(s)
        if len(recent) > 8:
            recent.pop(0)
        lines.append(s)
    return re.sub(r"\s+", " ", " ".join(lines)).strip()


def harvest_job(
    job: dict,
    out_dir: Path,
    pool: ProxyPool,
    known_ids: set[str],
    known_lock: threading.Lock,
    max_chunks_per_video: int = 5,
    chunk_chars: int = 3800,
    min_dur: int = 240,
    max_dur: int = 7200,
    retries: int = 2,
    sleep_req: float = 0.4,
    cookies_browser: str | None = None,
    resume: bool = True,
) -> tuple[str, int, int]:
    bname = job["bucket"]
    domain = job["domain"]
    query = job["query"]
    out_file = out_dir / f"{bname}.json"
    if resume and out_file.exists():
        try:
            old = json.loads(out_file.read_text(encoding="utf-8"))
            if old.get("count", 0) > 0:
                return bname, old["count"], 0
        except Exception:
            pass

    items: list[dict] = []
    new_vids = 0

    for attempt in range(retries + 1):
        proxy = pool.acquire()
        with tempfile.TemporaryDirectory() as td:
            cmd = [
                "yt-dlp",
                "--no-simulate",
                "--skip-download",
                "--write-auto-sub",
                "--write-sub",
                "--sub-lang", "en,en-US,en-GB",
                "--sub-format", "vtt",
                "--match-filter", f"duration >= {min_dur} & duration <= {max_dur}",
                "--no-playlist",
                "--ignore-errors",
                "--sleep-requests", str(sleep_req),
                "--retries", "2",
                "--socket-timeout", "15",
                "-o", f"{td}/%(id)s.%(ext)s",
                "--print", "%(id)s\t%(title)s\t%(channel)s\t%(duration)s",
            ]
            if proxy:
                cmd += ["--proxy", proxy]
            if cookies_browser:
                cmd += ["--cookies-from-browser", cookies_browser]
            cmd.append(query)

            try:
                proc = subprocess.run(cmd, capture_output=True, text=True, timeout=75)
                stderr_low = (proc.stderr or "").lower()
                rate_limited = any(w in stderr_low for w in ("429", "too many requests", "sign in to confirm", "proxyerror", "timed out"))

                meta: dict[str, tuple[str, str, str]] = {}
                for line in (proc.stdout or "").splitlines():
                    ps = line.split("\t")
                    if len(ps) >= 2:
                        meta[ps[0].strip()] = (
                            ps[1].strip(),
                            ps[2].strip() if len(ps) > 2 else "Practitioner",
                            ps[3].strip() if len(ps) > 3 else "",
                        )

                vtts = sorted(Path(td).glob("*.vtt"))
                if not vtts and rate_limited and attempt < retries:
                    pool.report_failure(proxy)
                    time.sleep(1.5 * (attempt + 1) + random.uniform(0.2, 1.0))
                    continue

                if vtts:
                    pool.report_success(proxy)

                seen_local: set[str] = set()
                for vtt in vtts:
                    vid = vtt.name.split(".")[0]
                    if vid in seen_local:
                        continue
                    seen_local.add(vid)
                    with known_lock:
                        if vid in known_ids:
                            continue
                        known_ids.add(vid)
                    txt = clean_vtt(vtt.read_text(encoding="utf-8", errors="replace"))
                    if len(txt) < 550:
                        continue
                    title, chan, dur = meta.get(vid, (vid, "Practitioner", ""))
                    new_vids += 1
                    stride = chunk_chars - 200
                    for ci in range(max_chunks_per_video):
                        start = ci * stride
                        seg = txt[start : start + chunk_chars]
                        if len(seg) < 450:
                            break
                        items.append({
                            "title": f"Practitioner ({chan}): {title} [part {ci + 1}]",
                            "url": f"https://www.youtube.com/watch?v={vid}",
                            "source_type": "practitioner_youtube_batch",
                            "text": f"Practitioner/Channel: {chan} | Video: {title} (dur={dur}s, part {ci + 1})\nTranscript:\n{seg}",
                        })
                break
            except subprocess.TimeoutExpired:
                pool.report_failure(proxy)
                if attempt < retries:
                    time.sleep(1.0 + random.uniform(0.2, 0.8))
            except Exception as e:
                pool.report_failure(proxy)
                print(f"[WARN] {bname} attempt {attempt}: {e}", file=sys.stderr, flush=True)
                if attempt < retries:
                    time.sleep(1.0)

    if items:
        out_file.write_text(
            json.dumps(
                {"bucket": bname, "domain": domain, "query": query, "videos": new_vids, "count": len(items), "items": items},
                indent=2,
                ensure_ascii=False,
            ),
            encoding="utf-8",
        )
    return bname, len(items), new_vids


def main() -> None:
    ap = argparse.ArgumentParser(description="Batch YouTube practitioner transcript harvester with proxy pool & dedup.")
    ap.add_argument("--manifest", help="JSON file of [{bucket, domain, query}] jobs")
    ap.add_argument("--bucket", help="Single-job bucket name")
    ap.add_argument("--domain", help="Single-job canonical domain slug")
    ap.add_argument("--query", help="Single-job yt-dlp query or URL (e.g. 'ytsearch5:...')")
    ap.add_argument("--out-dir", required=True, help="Output directory for raw bucket JSONs")
    ap.add_argument("--proxy", action="append", help="Proxy URL (http://, https://, socks5://); repeatable")
    ap.add_argument("--proxy-file", help="Path to newline-delimited proxy list file")
    ap.add_argument("--workers", type=int, default=8, help="Concurrent yt-dlp workers")
    ap.add_argument("--max-chunks", type=int, default=4, help="Max transcript slices per video")
    ap.add_argument("--sleep-requests", type=float, default=0.35)
    ap.add_argument("--cookies-from-browser", help="Optional browser name for yt-dlp cookies (e.g. chrome, firefox)")
    ap.add_argument("--no-dedup", action="store_true", help="Disable global video-ID dedup")
    ap.add_argument("--no-resume", action="store_true", help="Overwrite existing bucket JSONs")
    args = ap.parse_args()

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    proxies: list[str] = list(args.proxy or [])
    if args.proxy_file:
        proxies.extend(Path(args.proxy_file).read_text(encoding="utf-8").splitlines())
    if not proxies:
        for env_k in ("HTTPS_PROXY", "HTTP_PROXY", "ALL_PROXY", "YT_PROXY"):
            val = os.environ.get(env_k)
            if val:
                proxies.append(val)
    pool = ProxyPool(proxies)

    jobs: list[dict] = []
    if args.manifest:
        jobs = json.loads(Path(args.manifest).read_text(encoding="utf-8"))
    elif args.bucket and args.domain and args.query:
        jobs = [{"bucket": args.bucket, "domain": args.domain, "query": args.query}]
    else:
        sys.exit("Provide --manifest <path> OR (--bucket, --domain, --query).")

    extra_raw_dirs = [out_dir]
    raw_root = ROOT / "raw"
    if raw_root.exists():
        extra_raw_dirs.extend([p for p in raw_root.iterdir() if p.is_dir()])
    known_ids = set() if args.no_dedup else load_known_video_ids(extra_raw_dirs)
    known_lock = threading.Lock()

    mode_str = f"proxy-pool({pool.count()})" if pool.enabled else "direct"
    print(f"Starting harvest_yt: {len(jobs)} jobs | workers={args.workers} | mode={mode_str} | known_vids_dedup={len(known_ids)}", flush=True)

    tot_chunks = 0
    tot_vids = 0
    ok_buckets = 0
    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        futs = [
            ex.submit(
                harvest_job,
                j,
                out_dir,
                pool,
                known_ids,
                known_lock,
                args.max_chunks,
                3800,
                240,
                7200,
                2,
                args.sleep_requests,
                args.cookies_from_browser,
                not args.no_resume,
            )
            for j in jobs
        ]
        for f in as_completed(futs):
            b, cnt, nv = f.result()
            if cnt > 0:
                ok_buckets += 1
                tot_chunks += cnt
                tot_vids += nv
                print(f"[YT OK] {b:38s} : {nv:2d} new vids -> {cnt:3d} chunks", flush=True)
            else:
                print(f"[YT 0 ] {b:38s}", flush=True)

    print(f"\nHARVEST_YT DONE: {ok_buckets}/{len(jobs)} buckets | {tot_vids} new videos | {tot_chunks:,} transcript chunks -> {out_dir}")


if __name__ == "__main__":
    main()
