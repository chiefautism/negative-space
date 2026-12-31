#!/usr/bin/env python3
"""Wave 6B Harvester: 25+ YouTube talks + GitHub reverts/postmortems + arXiv Wave 6 + NHTSA EV/ADAS recalls."""
import gzip, json, re, shutil, subprocess, tempfile, time, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

RAW = Path("/Users/adaboost/gershuni/negative-space/raw")
HDR = {"User-Agent": "NegativeSpaceArchiveVacuum/6.1 (https://chiefofautism.com; mailto:research@chiefofautism.com)"}

def fetch(url, timeout=20):
    req = urllib.request.Request(url, headers=HDR)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        data = r.read()
        if r.headers.get("Content-Encoding") == "gzip" or data[:2] == b"\x1f\x8b":
            data = gzip.decompress(data)
        return data.decode("utf-8", errors="replace")

# 1. 25+ High-Signal YouTube Talks & Engineering/Safety Investigations!
YT_W6 = [
    ("CSB_Arkema", "USCSB Arkema Crosby chemical fire organic peroxide"),
    ("CSB_Chevron", "USCSB Chevron Richmond refinery pipe corrosion fire"),
    ("CSB_Macondo", "USCSB Deepwater Horizon Macondo blowout preventer"),
    ("CSB_BP", "USCSB BP Texas City refinery explosion"),
    ("PracticalEng_Dam", "Practical Engineering dam failure spillway erosion"),
    ("PracticalEng_WaterHammer", "Practical Engineering water hammer pipe burst"),
    ("PracticalEng_Soil", "Practical Engineering soil liquefaction foundation failure"),
    ("Aviation_Crash", "Mentour Pilot aviation accident investigation mistake"),
    ("Hormozi_Offers", "Alex Hormozi pricing offer mistakes business"),
    ("April_Dunford", "April Dunford positioning mistakes B2B SaaS"),
    ("Rory_Sutherland", "Rory Sutherland behavioral economics marketing mistakes"),
    ("Huberman_Dopamine", "Andrew Huberman dopamine addiction burnout mistakes"),
    ("Walker_Sleep", "Matthew Walker sleep deprivation performance health"),
    ("Cantrill_Systems", "Bryan Cantrill debugging systems production failure talk"),
    ("Kleppmann_Dist", "Martin Kleppmann distributed systems traps consensus"),
    ("TrailOfBits_Smart", "Trail of Bits smart contract audit vulnerabilities Solidity"),
    ("Quant_Backtest", "Marcos Lopez de Prado backtest overfitting quantitative finance"),
    ("Dalton_YC", "YC Dalton Caldwell startup mistakes pivot tarpit ideas"),
    ("PG_Startups", "Paul Graham startup mistakes why startups die"),
    ("Dating_Charisma", "conversation mistakes social awkwardness dating charisma"),
    ("Surgery_Checklist", "Atul Gawande surgical checklist medical error mistakes"),
    ("Welding_Metal", "welding defects cracking stainless steel metallurgy mistakes"),
    ("Audio_Mixing", "audio mixing mastering phase cancellation loudness mistakes"),
    ("Tax_Expat", "US expat tax mistakes PFIC FEIE offshore"),
    ("RealEstate_Mistakes", "real estate investing biggest mistakes leverage cashflow"),
]

yt_items = []
tmpdir = Path(tempfile.mkdtemp(prefix="ns_yt6_"))
for tag, q in YT_W6:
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
                        "source": f"youtube_w6:{tag}",
                        "title": f"YouTube: {title} (Part {idx+1})",
                        "url": url,
                        "text": txt[start:start+3400],
                    })
            print(f"  YT [{tag:22s}]: {title[:52]} ({len(txt)} chars)")
    except Exception as e:
        print(f"  YT err [{tag}]: {e}")
shutil.rmtree(tmpdir, ignore_errors=True)
(RAW / "archive_w6_youtube.json").write_text(json.dumps(yt_items, indent=2, ensure_ascii=False))
print(f"[ARCHIVE] youtube_w6: {len(yt_items)} chunks")

# 2. GitHub Real Production Bugs & Reverts across Rust, Go, K8s, Kafka, Envoy, OpenSSL, Node, Django
gh_w6 = []
gh_qs = [
    "repo:rust-lang/rust unsound OR miscompilation OR UB is:issue",
    "repo:golang/go race OR deadlock OR memory leak OR corruption is:issue",
    "repo:kubernetes/kubernetes data loss OR outage OR deadlock OR OOM is:issue",
    "repo:apache/kafka data loss OR corruption OR split brain is:issue",
    "repo:envoyproxy/envoy memory leak OR crash OR outage OR deadlock is:issue",
    "repo:openssl/openssl CVE OR side-channel OR timing OR overflow is:issue",
    "repo:nodejs/node memory leak OR event loop OR security OR DoS is:issue",
    "repo:django/django security OR migration OR data loss OR deadlock is:issue",
]
for q in gh_qs:
    try:
        out = subprocess.check_output(
            ["gh", "api", "-X", "GET", "search/issues", "-f", f"q={q}", "-f", "sort=comments", "-f", "per_page=4"],
            text=True
        )
        for it in json.loads(out).get("items", []):
            body = (it.get("body") or "")[:1900]
            if len(body) > 180:
                gh_w6.append({
                    "source": "github:w6_prod_bug",
                    "title": it["title"],
                    "url": it["html_url"],
                    "text": body,
                })
    except Exception as e:
        print(f"  gh err: {e}")
(RAW / "archive_w6_github.json").write_text(json.dumps(gh_w6, indent=2, ensure_ascii=False))
print(f"[ARCHIVE] github_w6: {len(gh_w6)} issues")

# 3. arXiv Wave 6: VLSI/Hardware Side-Channels, GPU/HPC Distributed Training, Clinical AI Diagnostics, Power Grid Blackouts, SMT/Formal Soundness, Causal Inference
arxiv_w6 = []
for q in [
    'all:("GPU" OR "CUDA" OR "distributed training") AND ("silent data corruption" OR "deadlock" OR "bug" OR "straggler" OR "divergence")',
    'all:("hardware" OR "microarchitectural" OR "CPU" OR "FPGA") AND ("side-channel" OR "transient execution" OR "fault injection" OR "rowhammer")',
    'all:("medical AI" OR "clinical" OR "radiology") AND ("shortcut learning" OR "bias" OR "failure" OR "distribution shift")',
    'all:("power grid" OR "smart grid") AND ("cascading failure" OR "blackout" OR "instability" OR "cyberattack")',
    'all:("SMT solver" OR "formal verification" OR "proof assistant") AND ("soundness bug" OR "unsound" OR "fuzzing")',
    'all:("causal inference" OR "econometrics" OR "difference-in-differences") AND ("pitfall" OR "bias" OR "failure" OR "spurious")',
]:
    try:
        u = f"http://export.arxiv.org/api/query?search_query={urllib.parse.quote(q)}&start=0&max_results=11&sortBy=relevance"
        root = ET.fromstring(fetch(u))
        ns = {"a": "http://www.w3.org/2005/Atom"}
        for e in root.findall("a:entry", ns):
            aid = e.find("a:id", ns).text.strip()
            title = " ".join(e.find("a:title", ns).text.split())
            summ = " ".join(e.find("a:summary", ns).text.split())
            if len(summ) > 150:
                arxiv_w6.append({"source": "arxiv_w6", "title": title, "url": aid, "text": summ[:2400]})
    except Exception as e:
        print(f"  arxiv w6 err: {e}")
    time.sleep(0.45)
(RAW / "archive_w6_arxiv.json").write_text(json.dumps(arxiv_w6, indent=2, ensure_ascii=False))
print(f"[ARCHIVE] arxiv_w6: {len(arxiv_w6)} papers")

# 4. NHTSA More Federal Recalls (2024 EV/ADAS/Software/Brakes/Battery)
nhtsa = []
for make, model, year in [
    ("tesla", "model y", 2024), ("tesla", "cybertruck", 2024), ("ford", "bronco", 2024),
    ("kia", "ev6", 2023), ("lucid", "air", 2023), ("porsche", "taycan", 2023),
    ("volvo", "xc90", 2024), ("subaru", "outback", 2024),
]:
    try:
        u = f"https://api.nhtsa.gov/recalls/recallsByVehicle?make={urllib.parse.quote(make)}&model={urllib.parse.quote(model)}&modelYear={year}"
        d = json.loads(fetch(u))
        for r in d.get("results", [])[:4]:
            cid = r.get("NHTSACampaignNumber", "")
            summ = r.get("Summary", "")
            if len(summ) > 60:
                nhtsa.append({
                    "source": "nhtsa:w6_recall",
                    "title": f"NHTSA {cid}: {make.upper()} {model} ({year}) — {r.get('Component','')[:70]}",
                    "url": f"https://www.nhtsa.gov/recalls?nhtsaId={cid}",
                    "text": f"Component: {r.get('Component')} | Summary: {summ} | Consequence: {r.get('Consequence','')} | Remedy: {r.get('Remedy','')}"[:2200],
                })
    except Exception:
        pass
(RAW / "archive_w6_nhtsa.json").write_text(json.dumps(nhtsa, indent=2, ensure_ascii=False))
print(f"[ARCHIVE] nhtsa_w6: {len(nhtsa)} recalls")
print("\nWAVE 6B ARCHIVES HARVEST COMPLETE!")
