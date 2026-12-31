#!/usr/bin/env python3
"""Wave 2 Harvester: 12 brand-new domains + deep expansion of core domains (polite SE quota batching)."""
import concurrent.futures
import gzip
import html
import json
import re
import subprocess
import time
import urllib.parse
import urllib.request
from pathlib import Path

RAW = Path("/Users/adaboost/gershuni/negative-space/raw")
RAW.mkdir(parents=True, exist_ok=True)

HDR = {"User-Agent": "NegativeSpaceMiner/2.0 (https://chiefofautism.com; research@chiefofautism.com)"}

def fetch(url, headers=None, timeout=18):
    h = dict(HDR)
    if headers:
        h.update(headers)
    req = urllib.request.Request(url, headers=h)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        data = r.read()
        if r.headers.get("Content-Encoding") == "gzip" or data[:2] == b"\x1f\x8b":
            data = gzip.decompress(data)
        return data.decode("utf-8", errors="replace")

def fetch_json(url, headers=None, timeout=18):
    return json.loads(fetch(url, headers=headers, timeout=timeout))

def strip_html(s):
    s = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", s or "", flags=re.S | re.I)
    s = re.sub(r"<[^>]+>", " ", s)
    return " ".join(html.unescape(s).split())

def wiki_batch(titles):
    """Batch Wikipedia extracts cleanly (10 titles per HTTP call!)."""
    items = []
    for i in range(0, len(titles), 10):
        chunk = titles[i:i+10]
        try:
            q = urllib.parse.urlencode({
                "action": "query",
                "prop": "extracts",
                "explaintext": "1",
                "exchars": "3400",
                "exlimit": "max",
                "redirects": "1",
                "titles": "|".join(chunk),
                "format": "json",
            })
            d = fetch_json(f"https://en.wikipedia.org/w/api.php?{q}")
            for pid, p in d.get("query", {}).get("pages", {}).items():
                if int(pid) > 0 and p.get("extract") and len(p["extract"]) > 200:
                    t = p["title"]
                    items.append({
                        "source": "wikipedia",
                        "title": t,
                        "url": f"https://en.wikipedia.org/wiki/{urllib.parse.quote(t.replace(' ', '_'))}",
                        "text": p["extract"][:3400],
                    })
        except Exception as e:
            print(f"  wiki err batch {chunk[:2]}: {e}")
    return items

def se_site_pack(site, tag_list, pagesize=12):
    """Ultra-efficient SE harvester: 1 call per tag + 1 batched answer call per site!"""
    qs_all = {}
    for tag in tag_list:
        try:
            u = f"https://api.stackexchange.com/2.3/questions?order=desc&sort=votes&tagged={urllib.parse.quote(tag)}&site={site}&pagesize={pagesize}&filter=withbody"
            d = fetch_json(u)
            for q in d.get("items", []):
                qs_all[q["question_id"]] = (tag, q)
            if d.get("backoff"):
                time.sleep(min(int(d["backoff"]), 5))
        except Exception as e:
            print(f"  se q err {site}/{tag}: {e}")
    if not qs_all:
        return []
    # Pick top 20 questions by score and fetch their answers in ONE batched request
    top_qs = sorted(qs_all.values(), key=lambda x: x[1].get("score", 0), reverse=True)[:20]
    qmap = {q["question_id"]: (tag, q) for tag, q in top_qs}
    qids = ";".join(str(q["question_id"]) for _, q in top_qs)
    items = []
    try:
        ans = fetch_json(
            f"https://api.stackexchange.com/2.3/questions/{qids}/answers?order=desc&sort=votes&site={site}&pagesize=40&filter=withbody"
        ).get("items", [])
        best = {}
        for a in ans:
            qid = a["question_id"]
            if qid not in best or a.get("score", 0) > best[qid].get("score", 0):
                best[qid] = a
        host = (
            "mathoverflow.net" if site == "mathoverflow" else
            f"{site}.com" if site in ("stackoverflow", "serverfault", "superuser", "askubuntu") else
            f"{site}.stackexchange.com"
        )
        for qid, a in best.items():
            tag, qobj = qmap[qid]
            body = strip_html(a.get("body", ""))
            if len(body) < 160:
                continue
            items.append({
                "source": f"stackexchange:{site}:{tag}",
                "title": html.unescape(qobj.get("title", "")),
                "url": f"https://{host}/a/{a['answer_id']}",
                "score": a.get("score", 0),
                "text": f"Q [{tag}]: {strip_html(qobj.get('body',''))[:600]}\nTOP ANSWER [{a.get('score',0)}↑]: {body[:2000]}",
            })
    except Exception as e:
        print(f"  se ans err {site}: {e}")
    return items

def hn_search_strict(queries, required_keywords, min_pts=60, per_q=5):
    """HN harvester with strict title/topic keyword guard to prevent cross-domain leaks."""
    items = []
    seen = set()
    req_kw = [k.lower() for k in required_keywords]
    for q in queries:
        try:
            u = f"https://hn.algolia.com/api/v1/search?query={urllib.parse.quote(q)}&tags=story&numericFilters=points>{min_pts}&hitsPerPage={per_q}"
            for h in fetch_json(u).get("hits", []):
                oid = h.get("objectID")
                title = (h.get("title") or "")
                if not oid or oid in seen:
                    continue
                if req_kw and not any(k in title.lower() for k in req_kw):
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

def save_or_append(name, new_items, mode="new"):
    p = RAW / f"{name}.json"
    if mode == "append" and p.exists():
        cur = json.loads(p.read_text())
        urls = {x.get("url") for x in cur}
        added_items = [x for x in new_items if x.get("url") not in urls]
        # save wave2 delta separately so swarm only mines NEW artifacts without duplicating wave 1!
        (RAW / f"{name}_w2.json").write_text(json.dumps(added_items, indent=2, ensure_ascii=False))
        cur.extend(added_items)
        p.write_text(json.dumps(cur, indent=2, ensure_ascii=False))
        return name, len(added_items), len(cur)
    else:
        seen = set()
        dedup = []
        for x in new_items:
            if x.get("url") not in seen:
                seen.add(x.get("url"))
                dedup.append(x)
        p.write_text(json.dumps(dedup, indent=2, ensure_ascii=False))
        return name, len(dedup), len(dedup)

# === 12 BRAND-NEW DOMAINS ===

def h_security_opsec():
    return (
        se_site_pack("security", ["cryptography", "passwords", "authentication", "sql-injection"], pagesize=8)
        + se_site_pack("crypto", ["padding-oracle", "nonce", "rsa", "side-channel-attack"], pagesize=8)
        + wiki_batch([
            "Padding oracle attack", "Heartbleed", "Log4Shell", "SolarWinds",
            "2017 Equifax data breach", "Stuxnet", "Spectre (security vulnerability)",
            "Row hammer", "Timing attack", "Length extension attack", "Dual_EC_DRBG",
            "PlayStation 3 jailbreak", "Downgrade attack", "BEAST (computer security)",
            "Replay attack", "Cross-site request forgery", "Server-side request forgery",
            "Supply chain attack", "Pass the hash", "Kerberoasting",
        ])
    )

def h_real_estate_construction():
    return (
        se_site_pack("diy", ["electrical", "plumbing", "structural", "mold"], pagesize=8)
        + wiki_batch([
            "Evergrande liquidity crisis", "Surfside condominium collapse", "Chinese drywall",
            "Polybutylene", "Leaky condo crisis", "Millennium Tower (San Francisco)",
            "Pruitt–Igoe", "Big Dig", "Berlin Brandenburg Airport", "Subprime mortgage crisis",
            "Adverse possession", "Mechanic's lien", "Exterior insulation finishing system",
            "Grenfell Tower fire", "Ronan Point", "Rana Plaza collapse", "Korsholm",
            "Sick building syndrome", "Concrete cancer", "Expansive clay",
        ])
    )

def h_negotiation_game_theory():
    return (
        wiki_batch([
            "Dollar auction", "Chicken (game)", "Tragedy of the commons", "Security dilemma",
            "Escalation of commitment", "Brinkmanship", "Pyrrhic victory", "Schelling point",
            "Moral hazard", "Adverse selection", "Hold-up problem", "Free-rider problem",
            "War of attrition (game)", "Arrow's impossibility theorem", "Condorcet paradox",
            "Prisoner's dilemma", "Volunteer's dilemma", "Stag hunt", "Centipede game",
            "ultimatum game", "El Farol Bar problem", "Public goods game", "Dictator game",
            "Information cascade", "Coordination failure (economics)", "Samaritan's dilemma",
            "Ratchet effect", "Shirking", "Signaling (economics)", "Cheap talk",
        ])
    )

def h_ai_ml_data():
    return (
        se_site_pack("stats", ["overfitting", "cross-validation", "causality", "time-series"], pagesize=8)
        + se_site_pack("datascience", ["data-leakage", "imbalanced-data", "evaluation"], pagesize=8)
        + wiki_batch([
            "Leakage (machine learning)", "Clever Hans", "Overfitting", "Model collapse",
            "Adversarial machine learning", "Catastrophic interference", "Specification gaming",
            "Spurious relationship", "Look-ahead bias", "Survivorship bias", "Selection bias",
            "Ecological fallacy", "Texas sharpshooter fallacy", "Data dredging",
            "Concept drift", "Algorithmic bias", "Sampling bias", "Regression toward the mean",
            "Multiple comparisons problem", "Anscombe's quartet",
        ])
    )

def h_product_ux_design():
    return (
        se_site_pack("ux", ["dark-patterns", "forms", "navigation", "error-handling", "onboarding"], pagesize=8)
        + wiki_batch([
            "Dark pattern", "Feature creep", "Second-system effect", "Hick's law",
            "Fitts's law", "Banner blindness", "Change blindness", "Overchoice",
            "Microsoft Bob", "Windows 8", "Google Glass", "Google+", "Office Assistant",
            "Uncanny valley", "Automation bias", "Alarm fatigue", "Mode error",
            "Affordance", "Poka-yoke", "Norman door",
        ])
    )

def h_supply_chain_logistics():
    return (
        se_site_pack("aviation", ["safety", "human-factors", "accidents", "icing"], pagesize=8)
        + wiki_batch([
            "2021 Suez Canal obstruction", "2020–2023 global chip shortage",
            "Tenerife airport disaster", "Air France Flight 447", "Gimli Glider",
            "Swissair Flight 111", "Costa Concordia disaster", "Exxon Valdez oil spill",
            "SS El Faro", "2022 Southwest Airlines scheduling crisis", "Target Canada",
            "Single point of failure", "Cascading failure", "Just-in-time manufacturing",
            "Swiss cheese model", "Crew resource management", "Spatial disorientation",
            "Controlled flight into terrain", "Get-there-itis", "Deadheading (aviation)",
        ])
    )

def h_energy_hardware_ee():
    return (
        se_site_pack("electronics", ["pcb-design", "thermal", "esd", "grounding", "mosfet"], pagesize=8)
        + wiki_batch([
            "Thermal runaway", "Ground loop (electricity)", "Electrostatic discharge",
            "Electromigration", "Latch-up", "Metastability (electronics)", "Skin effect",
            "Crosstalk", "2021 Texas power crisis", "2003 Italy blackout",
            "Galvanic corrosion", "Hydrogen embrittlement", "Fatigue (material)",
            "Cavitation", "Creep (deformation)", "Stress corrosion cracking",
            "Thermal shock", "Inrush current", "Flyback diode", "Parasitic oscillation",
        ])
    )

def h_economics_macro_policy():
    return (
        se_site_pack("economics", ["price-controls", "inflation", "taxation", "monetary-policy"], pagesize=8)
        + wiki_batch([
            "Rent regulation", "Price ceiling", "Hyperinflation in Zimbabwe",
            "Hyperinflation in the Weimar Republic", "Smoot–Hawley Tariff Act",
            "Dutch disease", "Resource curse", "Jevons paradox", "Laffer curve",
            "Lucas critique", "Impossible trinity", "Triffin dilemma", "Gresham's law",
            "Peltzman effect", "Bootleggers and Baptists", "Regulatory capture",
            "Unintended consequences", "Prohibition in the United States",
            "Broken window fallacy", "Cantillon effect",
        ])
    )

def h_agriculture_food_ecology():
    return (
        se_site_pack("cooking", ["food-safety", "fermentation", "botulism", "oil"], pagesize=8)
        + wiki_batch([
            "Four Pests campaign", "Dust Bowl", "Aral Sea", "Great Famine (Ireland)",
            "Panama disease", "Cane toads in Australia", "Kudzu in the United States",
            "Botulism", "Danger zone (food safety)", "Eutrophication",
            "Collapse of the Atlantic northwest cod fishery", "Monoculture",
            "Soil salinization", "Overgrazing", "Antibiotic resistance",
            "Invasive species", "Trophic cascade", "Slash-and-burn", "Mycotoxin",
            "Acrylamide",
        ])
    )

def h_personal_finance_career():
    return (
        se_site_pack("freelancing", ["contracts", "non-payment", "scope-creep", "pricing"], pagesize=8)
        + se_site_pack("money", ["credit-card", "debt", "insurance", "scams"], pagesize=8)
        + wiki_batch([
            "Payday loan", "Predatory lending", "Advance-fee scam", "Ponzi scheme",
            "Pyramid scheme", "Pig butchering scam", "Lifestyle creep", "Inflation",
            "Sequence of returns risk", "Whole life insurance", "Timeshare",
            "Co-signing", "Reverse mortgage", "Variable-rate mortgage",
        ])
    )

def h_education_performance():
    return (
        se_site_pack("fitness", ["injury", "overtraining", "form", "recovery"], pagesize=8)
        + se_site_pack("academia", ["advisor", "publishing", "peer-review", "burnout"], pagesize=8)
        + wiki_batch([
            "Dunning–Kruger effect", "Overtraining", "Rhabdomyolysis", "Sleep deprivation",
            "Planning fallacy", "Optimism bias", "Hindsight bias", "Einstellung effect",
            "Expertise reversal effect", "Forgetting curve", "Yerkes–Dodson law",
            "Illusion of competence", "Testing effect", "Interleaving (psychology)",
            "Decision fatigue", "Ego depletion", "Choking (sports)",
        ])
    )

def h_military_geopolitics():
    return (
        wiki_batch([
            "Maginot Line", "Operation Barbarossa", "Gallipoli campaign",
            "Charge of the Light Brigade", "Battle of Cannae", "Battle of Midway",
            "Bay of Pigs Invasion", "Battle of Dien Bien Phu",
            "Battle of the Teutoburg Forest", "Victory disease", "Mission creep",
            "Fog of war", "Curveball (informant)", "Battle of Adwa",
            "Battle of Carrhae", "Battle of Agincourt", "Spanish Armada",
            "French invasion of Russia", "Battle of Singapore", "Operation Market Garden",
            "South Sea Company", "Tulip mania", "Darien scheme", "Mississippi Company",
        ])
    )

# === WAVE 2 DEEPENING OF 6 CORE DOMAINS ===

def w2_math():
    return (
        se_site_pack("math", ["common-mistakes", "fallacy", "paradox"], pagesize=8)
        + wiki_batch([
            "Weierstrass function", "Cantor function", "Gabriel's Horn",
            "Monty Hall problem", "Two envelopes problem", "Bertrand paradox (probability)",
            "Lindley's paradox", "Courant–Friedrichs–Lewy condition", "Stiff equation",
            "Ill-posed problem", "Benford's law", "Gambler's fallacy",
            "Prosecutor's fallacy", "Condorcet's jury theorem", "Arrow's impossibility theorem",
            "Divergent series", "Riemann series theorem", "Pathological (mathematics)",
            "Borsuk's conjecture", "Mertens conjecture", "Pólya conjecture",
            "Skewes's number", "Strong law of small numbers",
        ])
    )

def w2_dating_social():
    return (
        se_site_pack("interpersonal", ["communication", "breakup", "apologies", "conflict-resolution", "friendship"], pagesize=8)
        + wiki_batch([
            "Gaslighting", "Triangulation (psychology)", "Codependency",
            "Illusion of transparency", "Curse of knowledge", "Naive realism (psychology)",
            "Hostile attribution bias", "False consensus effect", "Bystander effect",
            "Social loafing", "Emotional contagion", "Scarcity (social psychology)",
            "Passive-aggressive behavior", "Silent treatment", "Traumatic bonding",
            "Defensive communication", "Invalidation", "Confirmation bias",
            "Status quo bias", "Reactance (psychology)", "Jealousy", "Infidelity",
        ])
    )

def w2_programming():
    items = (
        se_site_pack("dba", ["deadlock", "postgresql", "indexing", "transactions"], pagesize=8)
        + se_site_pack("softwareengineering", ["anti-patterns", "distributed-systems", "caching", "microservices"], pagesize=8)
        + wiki_batch([
            "Year 2038 problem", "Race condition", "Priority inversion", "Deadlock",
            "Livelock", "ABA problem", "Thundering herd problem", "Cache stampede",
            "Split-brain (computing)", "Byzantine fault", "Heisenbug", "SQL injection",
            "Integer overflow", "Floating-point arithmetic", "Buffer overflow",
            "Use after free", "Time-of-check to time-of-use", "Dependency hell",
            "DLL hell", "Not invented here",
        ])
    )
    # Grab Kubernetes failure stories from Codeberg (hjacobs/kubernetes-failure-stories)
    try:
        k8s = fetch("https://codeberg.org/hjacobs/kubernetes-failure-stories/raw/branch/main/README.md")
        lines = [l for l in k8s.splitlines() if l.strip().startswith("-") or l.strip().startswith("*")]
        for i in range(0, min(len(lines), 80), 20):
            items.append({
                "source": "codeberg:kubernetes-failure-stories",
                "title": f"Kubernetes Failure Stories batch {i//20 + 1}",
                "url": "https://codeberg.org/hjacobs/kubernetes-failure-stories",
                "text": "\n".join(lines[i:i+20])[:3200],
            })
    except Exception as e:
        print("  k8s-af err:", e)
    return items

def w2_business_bankruptcy():
    items = wiki_batch([
        "Kodak", "Blockbuster LLC", "Toys \"R\" Us", "Sears", "Nortel",
        "BlackBerry Limited", "Solyndra", "Fisker Automotive", "Bed Bath & Beyond",
        "First Republic Bank", "Signature Bank", "Rite Aid", "Red Lobster",
        "Spirit Airlines", "WorldCom scandal", "Lehman Brothers", "Bear Stearns",
        "Pan American World Airways", "DeLorean Motor Company", "Nokia",
    ])
    # 10 MORE diverse SEC EDGAR 8-K Chapter 11 filings (offset 15..45)
    try:
        sec = fetch_json(
            "https://efts.sec.gov/LATEST/search-index?q=%22Item+1.03%22+%22Chapter+11%22+%22covenant%22&forms=8-K",
            headers={"Accept": "application/json"}
        )
        seen = set()
        for h in sec.get("hits", {}).get("hits", []):
            if len(seen) >= 10:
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
                    idx = txt.lower().find("chapter 11")
                snip = txt[max(0, idx-150):idx+2400] if idx != -1 else txt[:2400]
                items.append({
                    "source": "sec_edgar:8-K_item_1_03_covenant",
                    "title": f"Chapter 11 Covenant 8-K: {co} ({src.get('file_date')})",
                    "url": furl,
                    "text": snip,
                })
            except Exception:
                pass
    except Exception as e:
        print("  sec w2 err:", e)
    return items

def w2_sales_marketing():
    sales_extra = wiki_batch([
        "Freemium", "Loss leader", "Race to the bottom", "Commoditization",
        "First-mover advantage", "Disruptive innovation", "Crossing the Chasm",
        "Churn rate", "Predatory pricing", "Price war", "Dumping (pricing policy)",
        "Shrinkflation", "Dynamic pricing", "Drip pricing",
    ])
    mkt_extra = wiki_batch([
        "Click fraud", "Ad fraud", "Brand dilution", "Cannibalization (marketing)",
        "Diderot effect", "Veblen good", "Giffen good", "Post-purchase rationalization",
        "Choice-supportive bias", "Greenwashing", "Astroturfing", "Viral marketing",
        "Banner blindness", "Net promoter score", "Vanity metric",
    ])
    return sales_extra, mkt_extra

NEW_TASKS = {
    "security_opsec": h_security_opsec,
    "real_estate_construction": h_real_estate_construction,
    "negotiation_game_theory": h_negotiation_game_theory,
    "ai_ml_data": h_ai_ml_data,
    "product_ux_design": h_product_ux_design,
    "supply_chain_logistics": h_supply_chain_logistics,
    "energy_hardware_ee": h_energy_hardware_ee,
    "economics_macro_policy": h_economics_macro_policy,
    "agriculture_food_ecology": h_agriculture_food_ecology,
    "personal_finance_career": h_personal_finance_career,
    "education_performance": h_education_performance,
    "military_geopolitics": h_military_geopolitics,
}

APPEND_TASKS = {
    "math": w2_math,
    "dating_social": w2_dating_social,
    "programming": w2_programming,
    "business_bankruptcy": w2_business_bankruptcy,
}

if __name__ == "__main__":
    # Run with max_workers=4 so SE/Wikipedia stay polite and zero throttling occurs
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
        futs = {ex.submit(fn): (name, "new") for name, fn in NEW_TASKS.items()}
        for name, fn in APPEND_TASKS.items():
            futs[ex.submit(fn)] = (name, "append")
        for f in concurrent.futures.as_completed(futs):
            name, mode = futs[f]
            try:
                data = f.result()
                _, added, total = save_or_append(name, data, mode=mode)
                print(f"[{mode.upper():6s}] {name:26s}: +{added:3d} (total {total:3d})")
            except Exception as e:
                print(f"[ERR   ] {name:26s}: {e}")
    s_ex, m_ex = w2_sales_marketing()
    _, a1, t1 = save_or_append("sales", s_ex, mode="append")
    _, a2, t2 = save_or_append("marketing", m_ex, mode="append")
    print(f"[APPEND] {'sales':26s}: +{a1:3d} (total {t1:3d})")
    print(f"[APPEND] {'marketing':26s}: +{a2:3d} (total {t2:3d})")
    tot = sum(len(json.loads(p.read_text())) for p in RAW.glob("*.json") if not p.stem.endswith("_w2"))
    print(f"\nWAVE 2 COMPLETE! GRAND TOTAL PRIMARY ARTIFACTS ACROSS 24 DOMAINS: {tot}")
