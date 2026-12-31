#!/usr/bin/env python3
"""Wave 5B Harvester: 25 YouTube long-form talks + openFDA Food Recalls + GitHub Revert/Outage issues + arXiv Wave 5."""
import gzip, html, json, re, shutil, subprocess, tempfile, time, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

RAW = Path("/Users/adaboost/gershuni/negative-space/raw")
HDR = {"User-Agent": "NegativeSpaceArchiveVacuum/5.1 (https://chiefofautism.com; mailto:research@chiefofautism.com)"}

def fetch(url, timeout=20):
    req = urllib.request.Request(url, headers=HDR)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        data = r.read()
        if r.headers.get("Content-Encoding") == "gzip" or data[:2] == b"\x1f\x8b":
            data = gzip.decompress(data)
        return data.decode("utf-8", errors="replace")

# 1. 22 Legendary Long-Form YouTube Talks & Safety Videos via yt-dlp --no-simulate!
YT_SEARCHES = [
    ("CSB_Caribbean", "USCSB Caribbean Petroleum tank explosion safety video"),
    ("CSB_DuPont", "USCSB DuPont La Porte toxic chemical release video"),
    ("CSB_Tesoro", "USCSB Tesoro Anacortes refinery fatal explosion"),
    ("CSB_Dust", "USCSB combustible dust explosion hazard investigation"),
    ("YC_Cofounder", "Y Combinator cofounder mistakes conflict breakup"),
    ("YC_Pricing", "Y Combinator startup pricing mistakes Kevin Hale"),
    ("YC_Hiring", "Y Combinator hiring first engineers mistakes"),
    ("YC_Fundraising", "Y Combinator fundraising mistakes term sheets SAFE"),
    ("YC_Retention", "Y Combinator why startups fail retention churn"),
    ("Taleb_Fragility", "Nassim Taleb black swan antifragile risk mistakes"),
    ("Howard_Marks", "Howard Marks investing mistakes risk cycles"),
    ("Annie_Duke", "Annie Duke Thinking in Bets resulting decision mistakes"),
    ("Cialdini", "Robert Cialdini persuasion influence mistakes"),
    ("Esther_Perel", "Esther Perel relationship mistakes attraction intimacy"),
    ("Attachment_Trap", "anxious avoidant attachment trap relationship psychology"),
    ("Sales_Objections", "enterprise B2B sales deal killing mistakes cold call"),
    ("CppCon_UB", "CppCon undefined behavior compiler optimizations bugs"),
    ("Postgres_Mistakes", "PostgreSQL worst mistakes production outage talk"),
    ("Kubernetes_Outage", "Kubernetes production outage disaster postmortem KubeCon"),
    ("Dating_Texting", "first date communication mistakes attraction psychology"),
    ("Negotiation_Anchoring", "salary job offer negotiation mistakes anchoring"),
    ("Crypto_Hacks", "smart contract DeFi hack postmortem flash loan reentrancy"),
]

yt_items = []
tmpdir = Path(tempfile.mkdtemp(prefix="ns_yt5_"))
for tag, q in YT_SEARCHES:
    try:
        out_tpl = str(tmpdir / f"{tag}.%(id)s.%(ext)s")
        cmd = [
            "yt-dlp", "--no-simulate", "--skip-download",
            "--write-auto-sub", "--write-sub", "--sub-lang", "en", "--sub-format", "vtt",
            "--print", "%(id)s\t%(title)s\t%(webpage_url)s",
            "-o", out_tpl, f"ytsearch1:{q}"
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=22)
        lines = [l for l in res.stdout.splitlines() if "\t" in l]
        if not lines:
            continue
        vid, title, url = lines[0].split("\t", 2)
        vtts = list(tmpdir.glob(f"{tag}.{vid}*.vtt"))
        if not vtts:
            continue
        raw_vtt = vtts[0].read_text(errors="replace")
        clean_lines, prev = [], ""
        for ln in raw_vtt.splitlines():
            ln = re.sub(r"<[^>]+>", "", ln).strip()
            if not ln or ln.startswith("WEBVTT") or "-->" in ln or ln.startswith("Kind:") or ln.startswith("Language:"):
                continue
            if ln != prev:
                clean_lines.append(ln)
                prev = ln
        txt = " ".join(clean_lines)
        if len(txt) > 650:
            for idx, start in enumerate([350, 3900, 7600]):
                if start < len(txt) - 450:
                    yt_items.append({
                        "source": f"youtube:{tag}",
                        "title": f"YouTube: {title} (Part {idx+1})",
                        "url": url,
                        "text": txt[start:start+3400],
                    })
            print(f"  YT [{tag:20s}]: {title[:55]} ({len(txt)} chars)")
    except Exception as e:
        print(f"  YT err [{tag}]: {e}")
shutil.rmtree(tmpdir, ignore_errors=True)
(RAW / "archive_w5_youtube.json").write_text(json.dumps(yt_items, indent=2, ensure_ascii=False))
print(f"[ARCHIVE] youtube_w5: {len(yt_items)} chunks")

# 2. Live openFDA FOOD Recalls (allergens, Listeria, Botulism, foreign matter, cold chain)
food = []
try:
    d = json.loads(fetch("https://api.fda.gov/food/enforcement.json?limit=50&sort=report_date:desc"))
    seen = set()
    for r in d.get("results", []):
        rsn = str(r.get("reason_for_recall", ""))
        if len(rsn) < 40 or rsn[:60] in seen:
            continue
        seen.add(rsn[:60])
        food.append({
            "source": "openfda:food_enforcement",
            "title": f"FDA Food Recall {r.get('recall_number')} ({r.get('classification')})",
            "url": f"https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product={r.get('recall_number','')}",
            "text": f"Firm: {r.get('recalling_firm')} | Product: {str(r.get('product_description',''))[:250]} | Reason: {rsn[:1000]}",
        })
except Exception as e:
    print("  fda food err:", e)
(RAW / "archive_w5_fda_food.json").write_text(json.dumps(food, indent=2, ensure_ascii=False))
print(f"[ARCHIVE] fda_food: {len(food)} recalls")

# 3. GitHub Real Production Bugs & Reverts across ClickHouse, Redis, PyTorch, vLLM, DuckDB, etcd, Postgres-related repos
gh_bugs = []
gh_qs = [
    "repo:ClickHouse/ClickHouse data loss OR corruption OR OOM OR deadlock is:issue",
    "repo:vllm-project/vllm OOM OR deadlock OR corruption OR silent wrong is:issue",
    "repo:duckdb/duckdb wrong result OR corruption OR overflow is:issue",
    "repo:etcd-io/etcd data loss OR split brain OR corruption is:issue",
    "repo:pytorch/pytorch silent wrong OR nan OR memory leak OR deadlock is:issue",
    "repo:redis/redis data loss OR corruption OR deadlock OR replication is:issue",
]
for q in gh_qs:
    try:
        out = subprocess.check_output(
            ["gh", "api", "-X", "GET", "search/issues", "-f", f"q={q}", "-f", "sort=comments", "-f", "per_page=5"],
            text=True
        )
        for it in json.loads(out).get("items", []):
            body = (it.get("body") or "")[:1900]
            if len(body) > 180:
                gh_bugs.append({
                    "source": "github:production_bug",
                    "title": it["title"],
                    "url": it["html_url"],
                    "text": body,
                })
    except Exception as e:
        print(f"  gh err: {e}")
(RAW / "archive_w5_github_bugs.json").write_text(json.dumps(gh_bugs, indent=2, ensure_ascii=False))
print(f"[ARCHIVE] github_bugs: {len(gh_bugs)} high-friction issues")

# 4. arXiv Wave 5: Space/Aerospace, Robotics/RL Sim2Real, Databases/Storage, Mechanism Design/Auctions, Privacy/DP, Cryptography/ZK
arxiv_w5 = []
for q in [
    'all:("differential privacy" OR "federated learning") AND ("attack" OR "leakage" OR "pitfall" OR "bug")',
    'all:("database" OR "LSM" OR "storage" OR "filesystem") AND ("crash consistency" OR "data loss" OR "corruption" OR "bug")',
    'all:("auction" OR "mechanism design" OR "game theory") AND ("manipulation" OR "paradox" OR "failure" OR "impossibility")',
    'all:("spacecraft" OR "satellite" OR "aerospace") AND ("anomaly" OR "failure" OR "software bug" OR "radiation")',
    'all:("reinforcement learning" OR "LLM agent") AND ("specification gaming" OR "reward hacking" OR "jailbreak" OR "failure")',
]:
    try:
        u = f"http://export.arxiv.org/api/query?search_query={urllib.parse.quote(q)}&start=0&max_results=12&sortBy=relevance"
        root = ET.fromstring(fetch(u))
        ns = {"a": "http://www.w3.org/2005/Atom"}
        for e in root.findall("a:entry", ns):
            aid = e.find("a:id", ns).text.strip()
            title = " ".join(e.find("a:title", ns).text.split())
            summ = " ".join(e.find("a:summary", ns).text.split())
            if len(summ) > 150:
                arxiv_w5.append({"source": "arxiv_w5", "title": title, "url": aid, "text": summ[:2400]})
    except Exception as e:
        print(f"  arxiv w5 err: {e}")
    time.sleep(0.5)
(RAW / "archive_w5_arxiv.json").write_text(json.dumps(arxiv_w5, indent=2, ensure_ascii=False))
print(f"[ARCHIVE] arxiv_w5: {len(arxiv_w5)} papers")
print("\nWAVE 5B ARCHIVES HARVEST COMPLETE!")
