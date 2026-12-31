#!/usr/bin/env python3
"""Wave 4 Harvester: 10 new domains (41-50) + NHTSA Recalls + OWASP/Rustonomicon/C++ UB + YouTube transcripts + arXiv + SEC + HN."""
import base64
import concurrent.futures
import gzip
import html
import json
import re
import shutil
import subprocess
import tempfile
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

RAW = Path("/Users/adaboost/gershuni/negative-space/raw")
RAW.mkdir(parents=True, exist_ok=True)
HDR = {"User-Agent": "NegativeSpaceArchiveVacuum/4.0 (https://chiefofautism.com; mailto:research@chiefofautism.com)"}

def fetch(url, headers=None, timeout=20):
    h = dict(HDR)
    if headers:
        h.update(headers)
    req = urllib.request.Request(url, headers=h)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        data = r.read()
        if r.headers.get("Content-Encoding") == "gzip" or data[:2] == b"\x1f\x8b":
            data = gzip.decompress(data)
        return data.decode("utf-8", errors="replace")

def fetch_json(url, headers=None, timeout=20):
    return json.loads(fetch(url, headers=headers, timeout=timeout))

def strip_html(s):
    s = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", s or "", flags=re.S | re.I)
    s = re.sub(r"<[^>]+>", " ", s)
    return " ".join(html.unescape(s).split())

def wiki_pack(titles):
    items = []
    seen = set()
    for i in range(0, len(titles), 18):
        chunk = titles[i:i+18]
        q = urllib.parse.urlencode({
            "action": "query", "prop": "extracts", "exintro": "1",
            "explaintext": "1", "exlimit": "max", "redirects": "1",
            "titles": "|".join(chunk), "format": "json"
        })
        try:
            d = fetch_json(f"https://en.wikipedia.org/w/api.php?{q}")
            for pid, p in d.get("query", {}).get("pages", {}).items():
                if int(pid) > 0 and p.get("extract") and len(p["extract"]) > 160:
                    t = p["title"]
                    u = f"https://en.wikipedia.org/wiki/{urllib.parse.quote(t.replace(' ', '_'))}"
                    if u not in seen:
                        seen.add(u)
                        items.append({
                            "source": "wikipedia",
                            "title": t,
                            "url": u,
                            "text": p["extract"][:3400],
                        })
        except Exception as e:
            print(f"  wiki err: {e}")
        time.sleep(0.2)
    return items

def arxiv_vacuum(query, max_results=20):
    items = []
    try:
        u = f"http://export.arxiv.org/api/query?search_query={urllib.parse.quote(query)}&start=0&max_results={max_results}&sortBy=relevance"
        root = ET.fromstring(fetch(u))
        ns = {"a": "http://www.w3.org/2005/Atom"}
        for e in root.findall("a:entry", ns):
            aid = e.find("a:id", ns).text.strip()
            title = " ".join(e.find("a:title", ns).text.split())
            summ = " ".join(e.find("a:summary", ns).text.split())
            if len(summ) < 150:
                continue
            items.append({"source": "arxiv", "title": title, "url": aid, "text": summ[:2600]})
    except Exception as e:
        print(f"  arxiv err {query[:35]}: {e}")
    return items

def gh_file(repo, path):
    meta = json.loads(subprocess.check_output(["gh", "api", f"repos/{repo}/contents/{path}"], text=True))
    txt = base64.b64decode(meta["content"]).decode("utf-8", errors="replace")
    return txt, meta.get("html_url", f"https://github.com/{repo}/blob/master/{path}")

def save_raw(name, items):
    p = RAW / f"{name}.json"
    seen = set()
    dedup = []
    for x in items:
        u = x.get("url")
        if u and u not in seen:
            seen.add(u)
            dedup.append(x)
    p.write_text(json.dumps(dedup, indent=2, ensure_ascii=False))
    return name, len(dedup)

# === 10 BRAND-NEW DOMAINS (41 - 50) ===

def d41_automotive():
    items = wiki_pack([
        "Ford Pinto", "Firestone and Ford tire controversy", "2009–2011 Toyota vehicle recalls",
        "General Motors ignition switch recalls", "Chevrolet Corvair", "Dieselgate",
        "Hydroplaning (tires)", "Brake fade", "Vapor lock", "Engine knocking",
        "Hydrolock", "Thermal runaway", "Oversteer", "Understeer", "Speed wobble",
        "Lift-off oversteer", "Death wobble", "Aquaplaning", "Timing belt",
        "Carbon monoxide poisoning", "Catalytic converter", "Differential (mechanical device)",
        "Lithium-ion battery", "Airbag",
    ])
    # Live NHTSA Recalls API (real US federal automotive recall defect mechanisms!)
    for make, model, year in [
        ("tesla", "model 3", 2023), ("ford", "f-150", 2023), ("toyota", "tundra", 2023),
        ("honda", "cr-v", 2023), ("chevrolet", "bolt ev", 2022), ("hyundai", "ioniq 5", 2023),
        ("bmw", "x5", 2023), ("rivian", "r1s", 2023),
    ]:
        try:
            u = f"https://api.nhtsa.gov/recalls/recallsByVehicle?make={urllib.parse.quote(make)}&model={urllib.parse.quote(model)}&modelYear={year}"
            d = fetch_json(u)
            for r in d.get("results", [])[:4]:
                cid = r.get("NHTSACampaignNumber", "")
                summ = r.get("Summary", "")
                cons = r.get("Consequence", "")
                rem = r.get("Remedy", "")
                if len(summ) > 60:
                    items.append({
                        "source": "nhtsa:recall_api",
                        "title": f"NHTSA Recall {cid}: {make.upper()} {model} ({year}) — {r.get('Component','')[:80]}",
                        "url": f"https://www.nhtsa.gov/recalls?nhtsaId={cid}",
                        "text": f"Component: {r.get('Component')} | Summary: {summ} | Consequence: {cons} | Remedy: {rem}"[:2400],
                    })
        except Exception as e:
            print(f"  nhtsa err {make}/{model}: {e}")
    return items

def d42_sports_biomechanics():
    return wiki_pack([
        "Overtraining", "Rhabdomyolysis", "Anterior cruciate ligament injury",
        "Achilles tendon rupture", "Rotator cuff tear", "Stress fracture",
        "Concussion", "Second-impact syndrome", "Chronic traumatic encephalopathy",
        "Weight cutting", "Relative energy deficiency in sport", "Exercise-associated hyponatremia",
        "Heat stroke", "Compartment syndrome", "Tennis elbow", "Shin splints",
        "Patellofemoral pain syndrome", "Herniated disc", "Valsalva maneuver",
        "DOMS", "Periodization", "Tapering (sports)", "Choking (sports)",
        "Yips", "Supercompensation", "Steroid abuse", "Blood doping", "Torn meniscus",
    ])

def d43_chess_esports_strategy():
    return wiki_pack([
        "Blunder (chess)", "Zugzwang", "Zwischenzug", "Back-rank checkmate",
        "Smothered mate", "Poisoned pawn", "Overloading (chess)", "Deflection (chess)",
        "Pin (chess)", "Fork (chess)", "Skewer (chess)", "Discovered attack",
        "Tempo (chess)", "Time trouble", "Hope chess", "Fool's mate",
        "Scholar's mate", "Opposition (chess)", "Triangulation (chess)",
        "Metagame", "Power creep", "Snowball effect", "Tilt (poker)",
        "Fog of war", "Opening trap", "Endgame study", "Draw by repetition",
        "Stalemate", "Prophylaxis (chess)", "Exchange sacrifice",
    ])

def d44_architecture_acoustics_hvac():
    return wiki_pack([
        "Thermal bridge", "Dew point", "Vapor barrier", "Stack effect",
        "Legionnaires' disease", "Sick building syndrome", "Indoor air quality",
        "Comb filtering", "Flutter echo", "Standing wave", "Room modes",
        "Reverberation", "Soundproofing", "Acoustic feedback",
        "20 Fenchurch Street", "Vdara", "John Hancock Tower", "Walt Disney Concert Hall",
        "Tacoma Narrows Bridge (1940)", "Grenfell Tower fire", "Station nightclub fire",
        "Cocoanut Grove fire", "Passive house", "Glazing (window)",
        "Differential settlement", "Frost heaving", "Hydrostatic pressure",
        "Efflorescence", "Spalling",
    ])

def d45_telecom_networking_rf():
    return wiki_pack([
        "BGP hijacking", "Route leak", "Bufferbloat", "TCP congestion control",
        "Congestion collapse", "Broadcast storm", "Routing loop", "Split horizon route advertisement",
        "DNS cache poisoning", "DNS amplification attack", "SYN flood", "ARP spoofing",
        "Multipath propagation", "Fading", "Fresnel zone", "Co-channel interference",
        "Adjacent-channel interference", "Intermodulation", "Impedance matching",
        "Standing wave ratio", "Hidden node problem", "Exposed node problem",
        "Head-of-line blocking", "Silly window syndrome", "Nagle's algorithm",
        "Path MTU Discovery", "Asymmetric routing", "Anycast",
        "2021 Facebook outage", "2020 CenturyLink outage", "2008 Pakistan YouTube BGP hijack",
    ])

def d46_compilers_pl_formal():
    items = wiki_pack([
        "Undefined behavior", "Strict aliasing", "Signed number representations",
        "Pointer provenance", "Memory ordering", "False sharing", "Data race",
        "Garbage collection (computer science)", "Stop-the-world", "Memory leak",
        "Dangling pointer", "Double free", "Format string attack", "Integer overflow",
        "Floating-point error mitigation", "Catastrophic cancellation", "Denormal number",
        "Halting problem", "Rice's theorem", "Gödel's incompleteness theorems",
        "Unsoundness", "Formal verification", "Pentium FDIV bug", "Timsort",
        "Binary search", "Spectre (security vulnerability)", "Meltdown (security vulnerability)",
        "Heartbleed", "goto fail",
    ])
    # Live Rustonomicon UB & aliasing chapters from GitHub rust-lang/nomicon!
    for fname in ["src/what-unsafe-does.md", "src/aliasing.md", "src/races.md", "src/dropck.md", "src/exception-safety.md", "src/uninitialized.md", "src/casts.md"]:
        try:
            txt, url = gh_file("rust-lang/nomicon", fname)
            items.append({
                "source": "github:rust-lang/nomicon",
                "title": f"Rustonomicon UB Trap: {fname}",
                "url": url,
                "text": txt[:3200],
            })
        except Exception:
            pass
    return items

def d47_music_audio_production():
    return wiki_pack([
        "Loudness war", "Phase cancellation", "Comb filter", "Clipping (audio)",
        "Aliasing", "Quantization error", "Dither", "Dynamic range compression",
        "Proximity effect (audio)", "Audio feedback", "Ground loop (electricity)",
        "Acoustic resonance", "Room modes", "Ear fatigue", "Noise-induced hearing loss",
        "Tinnitus", "360 deal", "Master recording", "Music publishing",
        "Payola", "Sample clearance", "Sampling (music)", "Auto-Tune",
        "Brickwall limiter", "Inter-sample peak", "Vinyl mastering", "Rumble (noise)",
    ])

def d48_energy_grid_dams():
    return wiki_pack([
        "Duck curve", "Black start", "Frequency deviation", "2021 Texas power crisis",
        "Northeast blackout of 2003", "2003 Italy blackout", "2016 South Australian blackout",
        "1975 Banqiao Dam failure", "Vajont Dam", "Oroville Dam crisis",
        "Teton Dam", "St. Francis Dam", "Sayano-Shushenskaya power station accident",
        "Deepwater Horizon oil spill", "Piper Alpha", "Exxon Valdez oil spill",
        "Three Mile Island accident", "Fukushima nuclear accident", "Chernobyl disaster",
        "Solar flare", "Geomagnetic storm", "March 1989 geomagnetic storm",
        "Curtailment (electricity)", "Stranded asset", "Subsynchronous resonance",
        "Arc flash", "Transformer oil", "Pipeline corrosion",
    ])

def d49_pharma_wetlab_bioprocess():
    return wiki_pack([
        "Ritonavir", "HeLa", "Mycoplasma", "Cell line cross-contamination",
        "Thalidomide", "Theralizumab", "Rofecoxib", "Cutter incident",
        "Sulfanilamide disaster", "Cold chain", "Polymorphism (materials science)",
        "Lyophilization", "Endotoxin", "Pyrogen", "Good manufacturing practice",
        "Bioreactor", "Shear stress", "Biofilm", "Antibiotic resistance",
        "Nitrosamine", "Ranitidine", "Valsartan", "Batch record",
        "Out-of-specification", "Stability testing", "Photodegradation",
        "Chirality (chemistry)", "Enantiomer", "First pass effect", "Therapeutic index",
    ])

def d50_diplomacy_governance():
    return wiki_pack([
        "Weimar Republic", "Enabling Act of 1933", "Hyperinflation in the Weimar Republic",
        "Treaty of Versailles", "Munich Agreement", "Appeasement", "League of Nations",
        "Iron law of oligarchy", "Regulatory capture", "State capture", "Kleptocracy",
        "Resource curse", "Coup d'état", "Gerrymandering", "Spoiler effect",
        "Duverger's law", "Vote splitting", "Tyranny of the majority",
        "Constitutional crisis", "Emergency powers", "Central bank independence",
        "Monetary financing", "Sovereign default", "Argentine great depression",
        "Greek government-debt crisis", "Bretton Woods system", "Nixon shock",
        "Plaza Accord", "Sanctions", "Security dilemma",
    ])

# === WAVE 4B: ULTRA-DENSE ARCHIVES (OWASP CheatSheets + YouTube Transcripts + arXiv + SEC + HN) ===

def harvest_owasp_cheatsheets():
    items = []
    sheets = [
        "Authentication_Cheat_Sheet.md",
        "Cryptographic_Storage_Cheat_Sheet.md",
        "SQL_Injection_Prevention_Cheat_Sheet.md",
        "Cross_Site_Scripting_Prevention_Cheat_Sheet.md",
        "Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.md",
        "Server_Side_Request_Forgery_Prevention_Cheat_Sheet.md",
        "JSON_Web_Token_for_Java_Cheat_Sheet.md",
        "Session_Management_Cheat_Sheet.md",
        "Deserialization_Cheat_Sheet.md",
        "Password_Storage_Cheat_Sheet.md",
        "File_Upload_Cheat_Sheet.md",
        "Authorization_Cheat_Sheet.md",
        "Input_Validation_Cheat_Sheet.md",
        "Logging_Cheat_Sheet.md",
        "GraphQL_Cheat_Sheet.md",
        "Mass_Assignment_Cheat_Sheet.md",
    ]
    for s in sheets:
        try:
            txt, url = gh_file("OWASP/CheatSheetSeries", f"cheatsheets/{s}")
            items.append({
                "source": "github:OWASP/CheatSheetSeries",
                "title": f"OWASP: {s.replace('_', ' ').replace('.md', '')}",
                "url": url,
                "text": txt[:3200],
            })
        except Exception:
            pass
    return items

def harvest_youtube_transcripts():
    """Pull real YouTube captions via yt-dlp if installed (US CSB, Munger, YC mistakes, engineering postmortems, sales/negotiation)."""
    if not shutil.which("yt-dlp"):
        print("  yt-dlp not installed; skipping YouTube captions")
        return []
    # Curated legendary high-signal talks & CSB safety videos (search via ytsearch1 so zero stale video IDs!)
    searches = [
        ("USCSB", "USCSB chemical safety board explosion animation full"),
        ("USCSB_2", "USCSB runaway reaction explosion investigation"),
        ("Munger_Misjudgment", "Charlie Munger Psychology of Human Misjudgment speech"),
        ("YC_Mistakes", "Y Combinator mistakes that kill startups Michael Seibel"),
        ("YC_Sales", "Y Combinator B2B sales mistakes founders make"),
        ("Chris_Voss", "Chris Voss negotiation mistakes FBI hostage"),
        ("Engineering_Postmortem", "engineering postmortem outage disaster talk conference"),
        ("Dating_Gottman", "John Gottman Four Horsemen relationship mistakes"),
    ]
    items = []
    tmpdir = Path(tempfile.mkdtemp(prefix="ns_yt_"))
    for tag, q in searches:
        try:
            out_tpl = str(tmpdir / f"{tag}.%(id)s.%(ext)s")
            cmd = [
                "yt-dlp", "--skip-download", "--write-auto-sub", "--write-sub",
                "--sub-lang", "en", "--sub-format", "vtt",
                "--print", "%(id)s\t%(title)s\t%(webpage_url)s",
                "-o", out_tpl, f"ytsearch1:{q}"
            ]
            res = subprocess.run(cmd, capture_output=True, text=True, timeout=25)
            lines = [l for l in res.stdout.splitlines() if "\t" in l]
            if not lines:
                continue
            vid, title, url = lines[0].split("\t", 2)
            vtts = list(tmpdir.glob(f"{tag}.{vid}*.vtt"))
            if not vtts:
                continue
            raw_vtt = vtts[0].read_text(errors="replace")
            # Strip VTT timestamps & duplicate cues
            clean_lines = []
            prev = ""
            for ln in raw_vtt.splitlines():
                ln = re.sub(r"<[^>]+>", "", ln).strip()
                if not ln or ln.startswith("WEBVTT") or "-->" in ln or ln.startswith("Kind:") or ln.startswith("Language:"):
                    continue
                if ln != prev:
                    clean_lines.append(ln)
                    prev = ln
            txt = " ".join(clean_lines)
            if len(txt) > 600:
                # Split long talks into 2 chunks of 3200 chars (skipping intro fluff)
                for idx, start in enumerate([400, 3800]):
                    if start < len(txt) - 400:
                        items.append({
                            "source": f"youtube:{tag}",
                            "title": f"YouTube Talk: {title} (Part {idx+1})",
                            "url": url,
                            "text": txt[start:start+3400],
                        })
                print(f"  YT OK [{tag}]: {title[:65]} ({len(txt)} chars)")
        except Exception as e:
            print(f"  YT err [{tag}]: {e}")
    shutil.rmtree(tmpdir, ignore_errors=True)
    return items

def harvest_arxiv_wave4():
    items = []
    queries = [
        'all:("numerical" OR "PDE" OR "finite element" OR "optimization") AND ("instability" OR "pitfall" OR "counterexample" OR "failure")',
        'all:("compiler" OR "undefined behavior" OR "memory model" OR "concurrency") AND ("miscompilation" OR "bug" OR "unsound")',
        'all:("BGP" OR "DNS" OR "TCP" OR "TLS") AND ("attack" OR "hijack" OR "outage" OR "vulnerability")',
        'all:("LLM" OR "agent" OR "benchmark") AND ("contamination" OR "Goodhart" OR "failure mode" OR "hallucination" OR "shortcut")',
        'all:("clinical trial" OR "biostatistics" OR "epidemiology") AND ("bias" OR "pitfall" OR "retraction" OR "false positive")',
    ]
    for q in queries:
        items += arxiv_vacuum(q, max_results=12)
        time.sleep(0.5)
    return items

def harvest_sec_litigation_and_10k():
    """Harvest SEC 8-K Material Impairments / Restatements (Item 4.02 Non-Reliance on Previously Issued Financial Statements!!)."""
    items = []
    try:
        # Item 4.02 = Accounting restatements / financial statement failures! Pure gold!
        sec = fetch_json(
            "https://efts.sec.gov/LATEST/search-index?q=%22Item+4.02%22+%22Non-Reliance%22+%22material+weakness%22&forms=8-K",
            headers={"Accept": "application/json"}
        )
        seen = set()
        for h in sec.get("hits", {}).get("hits", []):
            if len(seen) >= 18:
                break
            src = h.get("_source", {})
            co = (src.get("display_names") or ["Unknown"])[0]
            if co in seen or ":" not in h.get("_id", "") or not src.get("ciks"):
                continue
            seen.add(co)
            adsh, doc = h["_id"].split(":", 1)
            cik = str(int(src["ciks"][0]))
            furl = f"https://www.sec.gov/Archives/edgar/data/{cik}/{adsh.replace('-','')}/{doc}"
            try:
                txt = strip_html(fetch(furl))
                idx = txt.lower().find("item 4.02")
                if idx == -1:
                    idx = txt.lower().find("non-reliance")
                snip = txt[max(0, idx-150):idx+2400] if idx != -1 else txt[:2400]
                items.append({
                    "source": "sec_edgar:8-K_item_4_02_restatement",
                    "title": f"SEC 8-K Item 4.02 Accounting Restatement: {co} ({src.get('file_date')})",
                    "url": furl,
                    "text": snip,
                })
            except Exception:
                pass
    except Exception as e:
        print("  sec 4.02 err:", e)
    return items

NEW_10 = {
    "automotive_mechanics_transport": d41_automotive,
    "sports_athletics_biomechanics": d42_sports_biomechanics,
    "chess_esports_competitive_strategy": d43_chess_esports_strategy,
    "architecture_acoustics_hvac": d44_architecture_acoustics_hvac,
    "telecommunications_networking_rf": d45_telecom_networking_rf,
    "compilers_pl_formal_verification": d46_compilers_pl_formal,
    "music_audio_production": d47_music_audio_production,
    "energy_grid_oil_renewables": d48_energy_grid_dams,
    "pharma_wetlab_bioprocessing": d49_pharma_wetlab_bioprocess,
    "diplomacy_governance_institutions": d50_diplomacy_governance,
}

if __name__ == "__main__":
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
        futs = {ex.submit(fn): name for name, fn in NEW_10.items()}
        for f in concurrent.futures.as_completed(futs):
            name = futs[f]
            try:
                data = f.result()
                _, cnt = save_raw(name, data)
                print(f"[NEW-10 ] {name:36s}: {cnt:3d} primary artifacts")
            except Exception as e:
                print(f"[ERR    ] {name:36s}: {e}")

    print("\n--- Vacuuming Wave 4B Archives (OWASP, YouTube, arXiv Wave 4, SEC 4.02 Restatements) ---")
    for name, fn in [
        ("archive_w4_owasp", harvest_owasp_cheatsheets),
        ("archive_w4_youtube", harvest_youtube_transcripts),
        ("archive_w4_arxiv", harvest_arxiv_wave4),
        ("archive_w4_sec_restatements", harvest_sec_litigation_and_10k),
    ]:
        try:
            data = fn()
            _, cnt = save_raw(name, data)
            print(f"[ARCH-W4] {name:36s}: {cnt:3d} primary artifacts")
        except Exception as e:
            print(f"[ERR    ] {name:36s}: {e}")

    all_files = [p for p in RAW.glob("*.json") if not p.stem.endswith("_w2")]
    grand = sum(len(json.loads(p.read_text())) for p in all_files)
    print(f"\nWAVE 4 HARVEST DONE! GRAND TOTAL RAW ARTIFACTS ON DISK: {grand} across {len(all_files)} files")
