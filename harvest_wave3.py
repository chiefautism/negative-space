#!/usr/bin/env python3
"""Wave 3 Mega-Archive Harvester: 16 brand-new domains + deep vacuum of DeFiHackLabs, arXiv, SEC, FDA, ClinicalTrials, StackExchange, Wikipedia, HN."""
import concurrent.futures
import gzip
import html
import json
import re
import subprocess
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

RAW = Path("/Users/adaboost/gershuni/negative-space/raw")
RAW.mkdir(parents=True, exist_ok=True)
HDR = {"User-Agent": "NegativeSpaceArchiveVacuum/3.0 (https://chiefofautism.com; mailto:research@chiefofautism.com)"}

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
    """Ultra-fast polite MediaWiki batcher: 18 titles per HTTP call with exintro=1."""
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

def se_pack_fast(site, tags, top_n=18):
    """Ultra-frugal SE vacuum: 1 call per tag (2-3 tags) + 1 batched answer call."""
    qs_all = {}
    for tag in tags:
        try:
            u = f"https://api.stackexchange.com/2.3/questions?order=desc&sort=votes&tagged={urllib.parse.quote(tag)}&site={site}&pagesize=10&filter=withbody"
            d = fetch_json(u)
            if d.get("quota_remaining", 99) < 10:
                print(f"  [SE QUOTA LOW: {d.get('quota_remaining')}] stopping SE for {site}")
                break
            for q in d.get("items", []):
                qs_all[q["question_id"]] = (tag, q)
            if d.get("backoff"):
                time.sleep(min(int(d["backoff"]), 4))
        except Exception as e:
            print(f"  se err {site}/{tag}: {e}")
            break
    if not qs_all:
        return []
    top_qs = sorted(qs_all.values(), key=lambda x: x[1].get("score", 0), reverse=True)[:top_n]
    qmap = {q["question_id"]: (tag, q) for tag, q in top_qs}
    qids = ";".join(str(q["question_id"]) for _, q in top_qs)
    items = []
    try:
        d = fetch_json(
            f"https://api.stackexchange.com/2.3/questions/{qids}/answers?order=desc&sort=votes&site={site}&pagesize=40&filter=withbody"
        )
        best = {}
        for a in d.get("items", []):
            qid = a["question_id"]
            if qid not in best or a.get("score", 0) > best[qid].get("score", 0):
                best[qid] = a
        host = f"{site}.stackexchange.com"
        for qid, a in best.items():
            tag, qobj = qmap[qid]
            body = strip_html(a.get("body", ""))
            if len(body) < 150:
                continue
            items.append({
                "source": f"stackexchange:{site}:{tag}",
                "title": html.unescape(qobj.get("title", "")),
                "url": f"https://{host}/a/{a['answer_id']}",
                "score": a.get("score", 0),
                "text": f"Q [{tag}]: {strip_html(qobj.get('body',''))[:550]}\nTOP ANSWER [{a.get('score',0)}↑]: {body[:1900]}",
            })
    except Exception as e:
        print(f"  se ans err {site}: {e}")
    return items

def arxiv_vacuum(query, max_results=20):
    """Fetch arXiv papers exposing attacks, failures, pitfalls, counterexamples, paradoxes."""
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
            items.append({
                "source": "arxiv",
                "title": title,
                "url": aid,
                "text": summ[:2600],
            })
    except Exception as e:
        print(f"  arxiv err {query[:40]}: {e}")
    return items

def hn_strict(queries, must_contain, min_pts=50, per_q=6):
    items = []
    seen = set()
    kws = [k.lower() for k in must_contain]
    for q in queries:
        try:
            u = f"https://hn.algolia.com/api/v1/search?query={urllib.parse.quote(q)}&tags=story&numericFilters=points>{min_pts}&hitsPerPage={per_q}"
            for h in fetch_json(u).get("hits", []):
                oid = h.get("objectID")
                title = h.get("title") or ""
                if not oid or oid in seen:
                    continue
                if kws and not any(k in title.lower() for k in kws):
                    continue
                seen.add(oid)
                it = fetch_json(f"https://hn.algolia.com/api/v1/items/{oid}")
                kids = sorted([c for c in it.get("children", []) if len(c.get("text") or "") > 220],
                              key=lambda c: len(c.get("text") or ""), reverse=True)[:5]
                if not kids:
                    continue
                items.append({
                    "source": "hackernews",
                    "title": title,
                    "url": f"https://news.ycombinator.com/item?id={oid}",
                    "text": "\n---\n".join(f"[{c.get('author')}]: {strip_html(c.get('text',''))[:850]}" for c in kids),
                })
        except Exception as e:
            print(f"  hn err {q}: {e}")
    return items

def save_raw(name, items, suffix=""):
    p = RAW / f"{name}{suffix}.json"
    seen = set()
    dedup = []
    for x in items:
        u = x.get("url")
        if u and u not in seen:
            seen.add(u)
            dedup.append(x)
    p.write_text(json.dumps(dedup, indent=2, ensure_ascii=False))
    # Also ensure main <name>.json includes URLs for URL-audit
    if suffix:
        main_p = RAW / f"{name}.json"
        cur = json.loads(main_p.read_text()) if main_p.exists() else []
        cur_urls = {x.get("url") for x in cur}
        cur.extend([x for x in dedup if x.get("url") not in cur_urls])
        main_p.write_text(json.dumps(cur, indent=2, ensure_ascii=False))
    return name + suffix, len(dedup)

# === 16 BRAND-NEW DOMAINS (Domains #25 - #40) ===

def d25_defi_web3():
    items = wiki_pack([
        "The DAO", "Ronin Network", "Wormhole (blockchain)", "Poly Network",
        "Decentralized finance", "Smart contract", "Ethereum Classic",
        "Cryptocurrency tumbler", "Stablecoin", "Terra (blockchain)",
        "Slippage (finance)", "Front running", "Arbitrage", "Double-spending",
        "Sybil attack", "Eclipse attack", "51% attack", "Rug pull",
        "Automated market maker", "Liquidity pool",
    ])
    # Real DeFi blood from GitHub: d-xo/weird-erc20 + SunWeb3Sec/DeFiHackLabs README + crytic/not-so-smart-contracts!
    try:
        we = fetch("https://raw.githubusercontent.com/d-xo/weird-erc20/master/README.md")
        sections = re.split(r"\n(?=## )", we)
        for idx, sec in enumerate(sections[1:22], 1):
            t = sec.splitlines()[0].lstrip("# ").strip()
            items.append({
                "source": "github:d-xo/weird-erc20",
                "title": f"Weird ERC20 Trap: {t}",
                "url": "https://github.com/d-xo/weird-erc20",
                "text": sec[:2600],
            })
    except Exception as e:
        print("  weird-erc20 err:", e)
    try:
        dhl = fetch("https://raw.githubusercontent.com/SunWeb3Sec/DeFiHackLabs/main/README.md")
        # Extract incident bullets with dollar losses & root causes
        inc_lines = [l for l in dhl.splitlines() if "### 202" in l or "Lost" in l or "Root" in l or "Attack" in l or "Reentrancy" in l or "Price" in l or "Flashloan" in l or "Oracle" in l]
        for i in range(0, min(len(inc_lines), 160), 20):
            items.append({
                "source": "github:SunWeb3Sec/DeFiHackLabs",
                "title": f"DeFiHackLabs Real Exploits Archive batch {i//20 + 1}",
                "url": "https://github.com/SunWeb3Sec/DeFiHackLabs",
                "text": "\n".join(inc_lines[i:i+20])[:3200],
            })
    except Exception as e:
        print("  DeFiHackLabs err:", e)
    items += arxiv_vacuum('all:("smart contract" OR "DeFi") AND ("exploit" OR "reentrancy" OR "oracle manipulation" OR "MEV" OR "vulnerability")', max_results=12)
    return items

def d26_robotics_control():
    items = wiki_pack([
        "Integral windup", "Gimbal lock", "Nyquist stability criterion",
        "PID controller", "Kalman filter", "Dead reckoning", "Backlash (engineering)",
        "Aliasing", "Nyquist–Shannon sampling theorem", "Resonance",
        "Control theory", "Death of Elaine Herzberg", "Cruise (autonomous vehicle)",
        "Pilot-induced oscillation", "Feedback", "Hysteresis",
        "Overfitting", "Bode plot", "Gain scheduling", "Bang–bang control",
        "Sensor fusion", "Simultaneous localization and mapping",
    ])
    items += se_pack_fast("robotics", ["pid", "kalman-filter", "kinematics"])
    items += arxiv_vacuum('all:("sim-to-real" OR "robot manipulation" OR "quadrotor") AND ("failure" OR "pitfall" OR "instability" OR "safety")', max_results=10)
    return items

def d27_chemistry_lab_safety():
    return wiki_pack([
        "Texas City Refinery explosion", "West Fertilizer Company explosion",
        "2020 Beirut explosion", "Flixborough disaster", "Seveso disaster",
        "Buncefield fire", "2008 Georgia sugar refinery explosion",
        "T2 Laboratories explosion and fire", "Karen Wetterhahn", "Sheri Sangji",
        "Dust explosion", "Boiling liquid expanding vapor explosion",
        "Pyrophoricity", "Hypergolic propellant", "Hydrofluoric acid",
        "Organic peroxide", "Inert gas asphyxiation", "Exothermic reaction",
        "Halifax Explosion", "PEPCON disaster", "AZF (factory)",
        "Piper Alpha", "Love Canal", "Minamata disease", "Methyl isocyanate",
        "Phosgene", "Chlorine gas", "Sodium azide", "Picric acid", "Piranha solution",
    ])

def d28_fundraising_vc_ma():
    items = wiki_pack([
        "AOL", "Autonomy Corporation", "DaimlerChrysler", "Snapple",
        "Liquidation preference", "Anti-dilution", "Drag-along right",
        "Shareholder rights plan", "Earnout", "Bridge loan", "Venture debt",
        "Leveraged buyout", "Hostile takeover", "Down round", "Cap table",
        "Simple agreement for future equity", "Convertible note", "Due diligence",
        "Fiduciary", "Preferred stock", "Cram down", "Corporate raid",
    ])
    items += hn_strict(
        ["SAFE dilution startup", "term sheet trap VC", "liquidation preference", "earnout acquisition", "board fired founder"],
        ["vc", "safe", "term", "fund", "startup", "founder", "acquisition", "equity", "dilution", "investor", "board", "acqui"],
        min_pts=40, per_q=6
    )
    return items

def d29_gamedev_media_creator():
    items = wiki_pack([
        "Cyberpunk 2077", "E.T. the Extra-Terrestrial (video game)",
        "Duke Nukem Forever", "Anthem (video game)", "Concord (video game)",
        "Corrupted Blood incident", "Heaven's Gate (film)", "Waterworld",
        "John Carter (film)", "Development hell", "Crunch (video games)",
        "Client-side prediction", "Lag compensation", "Virtual economy",
        "Video game monetization", "Loot box", "Free-to-play",
        "No Man's Sky", "Diablo III", "SimCity (2013 video game)",
        "Daikatana", "Quibi", "Hollywood accounting",
    ])
    items += se_pack_fast("gamedev", ["multiplayer", "networking", "game-design"])
    return items

def d30_poker_betting_risk():
    return wiki_pack([
        "Tilt (poker)", "Pot odds", "Expected value", "Martingale (betting system)",
        "Outcome bias", "Gambler's fallacy", "Hot hand", "Vigorish",
        "Arbitrage betting", "Kelly criterion", "Risk of ruin",
        "Ergodicity economics", "Black swan theory", "Fat-tailed distribution",
        "Ellsberg paradox", "Allais paradox", "House edge", "Law of large numbers",
        "Gambler's ruin", "Parrondo's paradox", "Newcomb's paradox",
        "Dutch book", "Adverse selection", "Implied odds", "Card counting",
        "Overfitting", "Base rate fallacy", "Probability matching",
    ])

def d31_hospitality_retail():
    return wiki_pack([
        "Planet Hollywood", "Quiznos", "Subway (restaurant)", "Red Lobster",
        "Starbucks", "Walmart", "The Home Depot", "Target Canada",
        "Toys \"R\" Us", "Sears", "RadioShack", "Circuit City",
        "Borders Group", "Kmart", "Tower Records", "Payless ShoeSource",
        "Forever 21", "J.Crew", "Neiman Marcus", "Dead mall",
        "Shrinkage (accounting)", "Franchising", "Loss leader", "Ghost kitchen",
        "Retail apocalypse", "Overexpansion", "Inventory turnover",
    ])

def d32_urban_planning_transport():
    return wiki_pack([
        "Induced demand", "Braess's paradox", "Robert Moses", "Pruitt–Igoe",
        "Stroad", "Urban sprawl", "Urban heat island", "Parking minimums",
        "California High-Speed Rail", "High Speed 2", "Berlin Brandenburg Airport",
        "Montréal–Mirabel International Airport", "Big Dig", "Bus bunching",
        "Downs–Thomson paradox", "Tragedy of the anticommons", "NIMBY",
        "Hostile architecture", "Traffic wave", "Gridlock",
        "Marchetti's constant", "Transit-oriented development", "Food desert",
        "Monorail", "White elephant", "Broken windows theory",
    ])

def d33_travel_survival_expeditions():
    items = wiki_pack([
        "1996 Mount Everest disaster", "2008 K2 disaster", "Summit fever",
        "Hypothermia", "High-altitude cerebral edema", "High-altitude pulmonary edema",
        "Avalanche", "Rip current", "Cold shock response", "Decompression sickness",
        "Nitrogen narcosis", "Shallow-water blackout", "Carbon monoxide poisoning",
        "Exercise-associated hyponatremia", "Donner Party", "Franklin's lost expedition",
        "Terra Nova Expedition", "Heat stroke", "Trench foot", "Frostbite",
        "Giardiasis", "Flash flood", "Lightning strike", "Hyperthermia",
    ])
    items += se_pack_fast("outdoors", ["safety", "hypothermia", "navigation"])
    return items

def d34_parenting_pedagogy():
    items = wiki_pack([
        "Helicopter parent", "Tiger parenting", "Learned helplessness",
        "Pygmalion effect", "Golem effect", "Teaching to the test",
        "Grade inflation", "Whole language", "Phonics", "Shaken baby syndrome",
        "Sudden infant death syndrome", "Parentification", "Attachment parenting",
        "Authoritarian parenting", "Permissive parenting", "Mindset",
        "Self-handicapping", "Stereotype threat", "Hypercorrection effect",
        "Desirable difficulty", "Spaced repetition", "Mastery learning",
    ])
    items += se_pack_fast("parenting", ["discipline", "sleep", "communication"])
    return items

def d35_pr_crisis_media():
    return wiki_pack([
        "United Express Flight 3411", "Gerald Ratner", "Jayson Blair",
        "Stephen Glass", "A Rape on Campus", "Strategic lawsuit against public participation",
        "Defamation", "Astroturfing", "Gell-Mann amnesia effect", "False balance",
        "Non-apology apology", "Sony Pictures hack", "Facebook–Cambridge Analytica data scandal",
        "Fyre Festival", "Deepwater Horizon oil spill", "Chicago Tylenol murders",
        "Volkswagen emissions scandal", "Boeing 737 MAX groundings",
        "Wells Fargo cross-selling scandal", "Barbra Streisand",
        "Cancel culture", "Crisis management", "Spin (propaganda)", "Gaslighting",
    ])

def d36_immigration_global_tax():
    items = wiki_pack([
        "Substantial presence test", "Foreign Account Tax Compliance Act",
        "Expatriation tax", "Double taxation", "Controlled foreign corporation",
        "Permanent establishment", "Visa Waiver Program", "Statelessness",
        "Apostille Convention", "Schengen Area", "Accidental American",
        "Passive foreign investment company", "Tax residence", "Tax treaty",
        "Overstaying", "Deportation", "H-1B visa", "Golden visa",
        "Common Reporting Standard", "Transfer pricing",
    ])
    items += se_pack_fast("expatriates", ["taxes", "visas", "us-citizens"])
    items += se_pack_fast("travel", ["visas", "customs", "schengen"])
    return items

def d37_oss_community_governance():
    items = wiki_pack([
        "npm left-pad incident", "XZ Utils backdoor", "Eternal September",
        "Benevolent dictator for life", "Fork (software development)",
        "Design by committee", "Law of triviality", "Bus factor",
        "Embrace, extend, and extinguish", "Open-core model", "Source-available software",
        "Moderation", "Trolling", "Sock puppet account", "Brigading",
        "Dead Internet theory", "Enshittification", "Platform decay",
        "Network effect", "Vendor lock-in",
    ])
    items += hn_strict(
        ["open source license change", "maintainer burnout", "XZ backdoor", "community died forum", "enshittification"],
        ["open source", "oss", "license", "maintainer", "xz", "community", "fork", "redis", "hashicorp", "elastic", "enshittification"],
        min_pts=100, per_q=6
    )
    return items

def d38_hardware_embedded_firmware():
    return wiki_pack([
        "Mars Pathfinder", "Watchdog timer", "Brownout (electricity)",
        "Wear leveling", "Contact bounce", "Direct memory access",
        "Cache coherence", "Clock drift", "Mirai (malware)", "JTAG",
        "Over-the-air update", "Brick (electronics)", "Interrupt latency",
        "Stack overflow", "Bit rot", "Single-event upset", "Cosmic ray",
        "Electromagnetic interference", "Ground bounce", "Signal integrity",
        "Power-on reset", "Flash memory", "Real-time operating system",
    ])

def d39_insurance_actuarial():
    return wiki_pack([
        "Death spiral (insurance)", "American International Group",
        "Lloyd's of London", "Underinsurance", "Coinsurance", "Subrogation",
        "Force majeure", "Catastrophe modeling", "Reinsurance",
        "Social inflation", "Actuarial science", "Risk pooling",
        "Moral hazard", "Adverse selection", "Self-insurance",
        "Parametric insurance", "Directors and officers liability insurance",
        "Cyber insurance", "Flood insurance", "Title insurance",
        "Credit default swap", "Monoline insurer",
    ])

def d40_art_writing_craft():
    items = wiki_pack([
        "Mary Sue", "Deus ex machina", "Chekhov's gun", "Idiot plot",
        "Exposition (narrative)", "Show, don't tell", "Purple prose",
        "Jumping the shark", "Flanderization", "Plot hole", "Retroactive continuity",
        "Loudness war", "Writer's block", "Perfectionism (psychology)",
        "Design by committee", "Uncanny valley", "Kitsch", "Cliché",
        "Unreliable narrator", "MacGuffin", "Deus ex machina",
    ])
    items += se_pack_fast("writing", ["plot", "characters", "dialogue"])
    return items

# === DEEP ARCHIVE VACUUM (Live bulk SEC, FDA Drug/Device, ClinicalTrials, arXiv across core domains!) ===

def deep_archives_vacuum():
    out = {}
    # 1. arXiv deep vacuum: Crypto/FHE + ML Safety + Distributed Systems + Quant Finance
    out["arxiv_crypto_systems"] = (
        arxiv_vacuum('all:("zero-knowledge" OR "homomorphic encryption" OR "MPC") AND ("vulnerability" OR "soundness" OR "attack" OR "bug")', max_results=16)
        + arxiv_vacuum('all:("distributed system" OR "consensus" OR "database") AND ("bug" OR "failure" OR "corruption" OR "outage")', max_results=14)
    )
    out["arxiv_ml_quant"] = (
        arxiv_vacuum('all:("machine learning" OR "LLM" OR "reinforcement learning") AND ("failure mode" OR "reward hacking" OR "data leakage" OR "pitfall")', max_results=16)
        + arxiv_vacuum('all:("quantitative finance" OR "backtesting" OR "algorithmic trading") AND ("overfitting" OR "pitfall" OR "bias" OR "crash")', max_results=14)
    )
    # 2. Live openFDA DRUG Recalls (different endpoint from device recalls!)
    drug_recalls = []
    try:
        d = fetch_json("https://api.fda.gov/drug/enforcement.json?limit=40&sort=report_date:desc")
        seen = set()
        for r in d.get("results", []):
            rsn = str(r.get("reason_for_recall", ""))
            if len(rsn) < 45 or rsn[:65] in seen:
                continue
            seen.add(rsn[:65])
            drug_recalls.append({
                "source": "openfda:drug_enforcement",
                "title": f"FDA Drug Recall {r.get('recall_number')} ({r.get('classification')})",
                "url": f"https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product={r.get('recall_number','')}",
                "text": f"Firm: {r.get('recalling_firm')} | Product: {str(r.get('product_description',''))[:250]} | Reason: {rsn[:1000]}",
            })
    except Exception as e:
        print("  fda drug err:", e)
    out["fda_drug_recalls"] = drug_recalls

    # 3. Live ClinicalTrials.gov Phase 2 & 3 TERMINATED for SAFETY / TOXICITY / FUTILITY
    ct_safety = []
    try:
        ct = fetch_json(
            "https://clinicaltrials.gov/api/v2/studies?filter.overallStatus=TERMINATED&query.term=AREA[WhyStopped](toxicity+OR+adverse+OR+safety+OR+mortality+OR+futility)&pageSize=40&fields=NCTId,BriefTitle,Condition,InterventionName,WhyStopped,LeadSponsorName"
        )
        for s in ct.get("studies", []):
            ps = s.get("protocolSection", {})
            why = ps.get("statusModule", {}).get("whyStopped", "")
            if len(why) > 45:
                idm = ps.get("identificationModule", {})
                ct_safety.append({
                    "source": "clinicaltrials:safety_terminated",
                    "title": f"{idm.get('nctId')}: {idm.get('briefTitle','')}",
                    "url": f"https://clinicaltrials.gov/study/{idm.get('nctId')}",
                    "text": f"WhyStopped: {why} | Sponsor: {ps.get('sponsorCollaboratorsModule',{}).get('leadSponsor',{}).get('name')} | Conditions: {ps.get('conditionsModule',{}).get('conditions')}",
                })
    except Exception as e:
        print("  ct safety err:", e)
    out["clinicaltrials_safety"] = ct_safety

    # 4. Live SEC EDGAR 8-K Item 1.03 Bankruptcy filings (default / acceleration / delisting / restructuring)
    sec_more = []
    try:
        sec = fetch_json(
            "https://efts.sec.gov/LATEST/search-index?q=%22Item+1.03%22+%22Chapter+11%22+%22Event+of+Default%22&forms=8-K",
            headers={"Accept": "application/json"}
        )
        seen = set()
        for h in sec.get("hits", {}).get("hits", []):
            if len(seen) >= 16:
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
                idx = txt.lower().find("item 1.03")
                if idx == -1:
                    idx = txt.lower().find("event of default")
                snip = txt[max(0, idx-150):idx+2200] if idx != -1 else txt[:2200]
                sec_more.append({
                    "source": "sec_edgar:8-K_default_bankruptcy",
                    "title": f"SEC 8-K Event of Default & Ch.11: {co} ({src.get('file_date')})",
                    "url": furl,
                    "text": snip,
                })
            except Exception:
                pass
    except Exception as e:
        print("  sec more err:", e)
    out["sec_edgar_defaults"] = sec_more

    # 5. Live HN War Stories Archive (Ask HN: biggest mistake / worst failure / lessons learned)
    out["hn_war_stories"] = hn_strict(
        [
            "Ask HN worst mistake",
            "Ask HN biggest mistake",
            "Ask HN lessons learned",
            "Ask HN postmortem",
            "Ask HN failed startup",
            "Ask HN career mistake",
            "Ask HN production outage",
        ],
        ["mistake", "fail", "lesson", "postmortem", "outage", "regret", "wrong", "disaster", "broke"],
        min_pts=70, per_q=6
    )
    return out

NEW_16 = {
    "defi_web3_smart_contracts": d25_defi_web3,
    "robotics_control_drones": d26_robotics_control,
    "chemistry_lab_industrial_safety": d27_chemistry_lab_safety,
    "fundraising_vc_ma": d28_fundraising_vc_ma,
    "gamedev_media_creator": d29_gamedev_media_creator,
    "poker_betting_decision_under_risk": d30_poker_betting_risk,
    "hospitality_retail_restaurants": d31_hospitality_retail,
    "urban_planning_transport": d32_urban_planning_transport,
    "travel_survival_expeditions": d33_travel_survival_expeditions,
    "parenting_pedagogy_child_dev": d34_parenting_pedagogy,
    "pr_crisis_journalism_reputation": d35_pr_crisis_media,
    "immigration_global_tax_mobility": d36_immigration_global_tax,
    "open_source_communities_governance": d37_oss_community_governance,
    "hardware_embedded_firmware": d38_hardware_embedded_firmware,
    "insurance_actuarial_underwriting": d39_insurance_actuarial,
    "art_writing_craft_creativity": d40_art_writing_craft,
}

if __name__ == "__main__":
    # Run 16 new domains with polite concurrency (4 workers)
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
        futs = {ex.submit(fn): name for name, fn in NEW_16.items()}
        for f in concurrent.futures.as_completed(futs):
            name = futs[f]
            try:
                data = f.result()
                _, cnt = save_raw(name, data)
                print(f"[NEW-16 ] {name:35s}: {cnt:3d} primary artifacts")
            except Exception as e:
                print(f"[ERR    ] {name:35s}: {e}")

    print("\n--- Vacuuming Deep Real-World Archives (arXiv, FDA Drug, ClinicalTrials Safety, SEC Defaults, HN War Stories) ---")
    arch = deep_archives_vacuum()
    # Map archive files cleanly into raw/archive_*.json AND register their URLs
    for k, items in arch.items():
        _, cnt = save_raw(f"archive_{k}", items)
        print(f"[ARCHIVE] {k:35s}: {cnt:3d} primary artifacts")

    all_files = [p for p in RAW.glob("*.json") if not p.stem.endswith("_w2")]
    grand = sum(len(json.loads(p.read_text())) for p in all_files)
    print(f"\nWAVE 3 HARVEST DONE! TOTAL RAW ARTIFACTS ON DISK: {grand} across {len(all_files)} files")
