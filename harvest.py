#!/usr/bin/env python3
"""Harvest real primary friction & failure datasets across 12 economic & social domains."""
import concurrent.futures
import gzip
import html
import json
import re
import subprocess
import urllib.parse
import urllib.request
from pathlib import Path

RAW = Path("/Users/adaboost/gershuni/negative-space/raw")
RAW.mkdir(parents=True, exist_ok=True)

HDR_DEFAULT = {"User-Agent": "NegativeSpaceMiner/1.0 (https://chiefofautism.com; research@chiefofautism.com)"}

def fetch(url, headers=None, timeout=18):
    h = dict(HDR_DEFAULT)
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
    """Fetch plain-text extracts for Wikipedia pages via MediaWiki API."""
    items = []
    # MediaWiki allows up to 20 titles per request, exintro=false gives full extract (truncated nicely)
    for title in titles:
        try:
            q = urllib.parse.urlencode({
                "action": "query",
                "prop": "extracts",
                "explaintext": "1",
                "exchars": "3800",
                "redirects": "1",
                "titles": title,
                "format": "json",
            })
            d = fetch_json(f"https://en.wikipedia.org/w/api.php?{q}")
            pages = d.get("query", {}).get("pages", {})
            for pid, p in pages.items():
                if int(pid) > 0 and p.get("extract"):
                    t = p["title"]
                    items.append({
                        "source": "wikipedia",
                        "title": t,
                        "url": f"https://en.wikipedia.org/wiki/{urllib.parse.quote(t.replace(' ', '_'))}",
                        "text": p["extract"][:3500],
                    })
        except Exception as e:
            print(f"  wiki err {title}: {e}")
    return items

def se_harvest(site, tag=None, q=None, max_q=10):
    """Fetch top-voted StackExchange Q&As with full answer bodies."""
    items = []
    try:
        if tag:
            url = f"https://api.stackexchange.com/2.3/questions?order=desc&sort=votes&tagged={urllib.parse.quote(tag)}&site={site}&pagesize={max_q}&filter=withbody"
        else:
            url = f"https://api.stackexchange.com/2.3/search/advanced?order=desc&sort=votes&q={urllib.parse.quote(q)}&site={site}&pagesize={max_q}&filter=withbody"
        qs = fetch_json(url).get("items", [])
        if not qs:
            return items
        qmap = {x["question_id"]: x for x in qs}
        qids = ";".join(str(x["question_id"]) for x in qs[:8])
        ans = fetch_json(
            f"https://api.stackexchange.com/2.3/questions/{qids}/answers?order=desc&sort=votes&site={site}&pagesize=24&filter=withbody"
        ).get("items", [])
        for a in ans:
            qobj = qmap.get(a["question_id"], {})
            body = strip_html(a.get("body", ""))
            if len(body) < 120:
                continue
            domain_host = f"{site}.stackexchange.com" if site not in ("mathoverflow", "stackoverflow", "serverfault", "superuser") else (
                "mathoverflow.net" if site == "mathoverflow" else f"{site}.com"
            )
            items.append({
                "source": f"stackexchange:{site}",
                "title": html.unescape(qobj.get("title", "")),
                "url": f"https://{domain_host}/a/{a['answer_id']}",
                "score": a.get("score", 0),
                "text": f"Q: {strip_html(qobj.get('body',''))[:500]}\nA [{a.get('score',0)} votes]: {body[:2200]}",
            })
    except Exception as e:
        print(f"  se err {site}/{tag or q}: {e}")
    return items

def hn_harvest(queries, min_points=80, max_stories=8):
    """Fetch HN stories + top substantive comments via Algolia API."""
    items = []
    seen = set()
    for q in queries:
        try:
            u = f"https://hn.algolia.com/api/v1/search?query={urllib.parse.quote(q)}&tags=story&numericFilters=points>{min_points}&hitsPerPage={max_stories}"
            hits = fetch_json(u).get("hits", [])
            for h in hits:
                oid = h.get("objectID")
                if not oid or oid in seen:
                    continue
                seen.add(oid)
                it = fetch_json(f"https://hn.algolia.com/api/v1/items/{oid}")
                kids = [c for c in it.get("children", []) if len(c.get("text") or "") > 220]
                kids = sorted(kids, key=lambda c: len(c.get("text") or ""), reverse=True)[:5]
                if not kids:
                    continue
                items.append({
                    "source": "hackernews",
                    "title": it.get("title", ""),
                    "url": f"https://news.ycombinator.com/item?id={oid}",
                    "linked_url": it.get("url"),
                    "text": "\n---\n".join(f"[{c.get('author')}]: {strip_html(c.get('text',''))[:900]}" for c in kids),
                })
        except Exception as e:
            print(f"  hn err {q}: {e}")
    return items

def reddit_harvest(subreddits, queries, limit=8):
    """Fetch top Reddit failure/mistake posts + top comments via public JSON."""
    items = []
    seen = set()
    hdr = {"User-Agent": "python:negative-space-research:v0.1 (by /u/chiefautism_research)"}
    for sub in subreddits:
        for q in queries:
            try:
                u = f"https://www.reddit.com/r/{sub}/search.json?q={urllib.parse.quote(q)}&restrict_sr=1&sort=top&t=all&limit={limit}"
                d = fetch_json(u, headers=hdr)
                for ch in d.get("data", {}).get("children", []):
                    p = ch.get("data", {})
                    pid = p.get("id")
                    if not pid or pid in seen or p.get("score", 0) < 30:
                        continue
                    seen.add(pid)
                    body = (p.get("selftext") or "")[:1800]
                    # grab top comments
                    c_texts = []
                    try:
                        cd = fetch_json(f"https://www.reddit.com{p['permalink']}.json?limit=6&sort=top", headers=hdr)
                        if isinstance(cd, list) and len(cd) > 1:
                            for cc in cd[1]["data"]["children"][:5]:
                                cb = cc.get("data", {}).get("body", "")
                                if cb and cb not in ("[deleted]", "[removed]") and len(cb) > 120:
                                    c_texts.append(cb[:800])
                    except Exception:
                        pass
                    if len(body) + sum(len(x) for x in c_texts) < 200:
                        continue
                    items.append({
                        "source": f"reddit:r/{sub}",
                        "title": p.get("title", ""),
                        "url": f"https://www.reddit.com{p['permalink']}",
                        "score": p.get("score", 0),
                        "text": f"POST [{p.get('score')}↑]: {body}\nCOMMENTS:\n" + "\n---\n".join(c_texts),
                    })
            except Exception as e:
                print(f"  reddit err r/{sub} ({q}): {e}")
    return items

# === DOMAIN HARVESTERS ===

def harvest_math():
    items = []
    items += se_harvest("mathoverflow", tag="counterexamples", max_q=14)
    items += se_harvest("math", tag="counterexamples", max_q=12)
    items += se_harvest("stats", q="common mistake OR pitfall OR paradox", max_q=10)
    items += wiki_batch([
        "Mathematical fallacy",
        "Simpson's paradox",
        "Berkson's paradox",
        "Braess's paradox",
        "Gibbs phenomenon",
        "Runge's phenomenon",
        "Wilkinson's polynomial",
        "Banach–Tarski paradox",
        "No free lunch theorem",
        "St. Petersburg paradox",
        "Stein's example",
        "Borel–Kolmogorov paradox",
        "Curse of dimensionality",
    ])
    return items

def harvest_programming():
    items = []
    # danluu/post-mortems + kdeldycke/awesome-falsehood + hjacobs/k8s-af + GitHub real FHE/DB/Systems issues
    try:
        pm = fetch("https://raw.githubusercontent.com/danluu/post-mortems/master/README.md")
        # take substantive chunks
        lines = [l for l in pm.splitlines() if l.strip().startswith("*") or l.strip().startswith("-")]
        for i in range(0, min(len(lines), 120), 20):
            items.append({
                "source": "github:danluu/post-mortems",
                "title": f"danluu/post-mortems batch {i//20 + 1}",
                "url": "https://github.com/danluu/post-mortems",
                "text": "\n".join(lines[i:i+20])[:3500],
            })
    except Exception as e:
        print("  danluu err:", e)
    try:
        af = fetch("https://raw.githubusercontent.com/kdeldycke/awesome-falsehood/main/readme.md")
        items.append({
            "source": "github:awesome-falsehood",
            "title": "Awesome Falsehoods Programmers Believe",
            "url": "https://github.com/kdeldycke/awesome-falsehood",
            "text": af[:6000],
        })
    except Exception as e:
        print("  awesome-falsehood err:", e)
    # Real high-friction GitHub issues across Postgres/Rust/Crypto/Distributed Systems
    gh_queries = [
        "repo:zama-ai/tfhe-rs overflow OR carry OR soundness is:issue",
        "repo:openfheorg/openfhe-development overflow OR precision OR security is:issue",
        "repo:tikv/tikv data loss OR corruption OR deadlock is:issue",
        "repo:cockroachdb/cockroach data corruption OR deadlock OR split brain is:issue",
        "repo:tokio-rs/tokio deadlock OR starvation OR cancel safety is:issue",
    ]
    for q in gh_queries:
        try:
            out = subprocess.check_output(
                ["gh", "api", "-X", "GET", "search/issues", "-f", f"q={q}", "-f", "sort=comments", "-f", "per_page=4"],
                text=True
            )
            for it in json.loads(out).get("items", []):
                items.append({
                    "source": "github:issue",
                    "title": it["title"],
                    "url": it["html_url"],
                    "text": (it.get("body") or "")[:2000],
                })
        except Exception as e:
            print("  gh err:", e)
    items += hn_harvest(["postmortem outage", "data loss bug postmortem"], min_points=250, max_stories=5)
    return items

def harvest_physics_engineering():
    return wiki_batch([
        "Therac-25",
        "Ariane flight V88",
        "Mars Climate Orbiter",
        "Hyatt Regency walkway collapse",
        "Tacoma Narrows Bridge (1940)",
        "Citicorp Center engineering crisis",
        "Millennium Bridge, London",
        "Space Shuttle Challenger disaster",
        "Space Shuttle Columbia disaster",
        "Boeing 737 MAX groundings",
        "Deepwater Horizon explosion",
        "Bhopal disaster",
        "Chernobyl disaster",
        "Quebec Bridge",
        "Sampoong Department Store collapse",
        "de Havilland Comet",
        "Patriot missile",
        "Northeast blackout of 2003",
        "Fukushima nuclear accident",
        "Titan submersible implosion",
    ])

def harvest_manufacturing():
    items = []
    # Live openFDA Device Recalls (physical/material/process/software-in-hardware)
    try:
        fda = fetch_json("https://api.fda.gov/device/recall.json?limit=35&sort=event_date_initiated:desc")
        seen = set()
        for r in fda.get("results", []):
            reason = str(r.get("reason_for_recall", ""))
            rc = str(r.get("root_cause_description", ""))
            if len(reason) < 50 or reason[:70] in seen or "Under Investigation" in rc:
                continue
            seen.add(reason[:70])
            items.append({
                "source": "openfda:device_recall",
                "title": f"FDA Recall {r.get('product_res_number')} ({rc})",
                "url": f"https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfres/res.cfm?id={r.get('cfres_id','')}",
                "text": f"Product: {r.get('product_description','')[:250]} | RootCause: {rc} | Reason: {reason[:1200]}",
            })
    except Exception as e:
        print("  fda err:", e)
    items += wiki_batch([
        "Samsung Galaxy Note 7",
        "Takata Corporation",
        "Tin whisker",
        "Capacitor plague",
        "Xbox 360 technical problems",
        "Juicero",
        "Katerra",
        "Zume",
        "Lordstown Motors",
        "Arrival (company)",
        "Proterra",
        "Bullwhip effect",
    ])
    items += hn_harvest(["hardware startup failed", "manufacturing mistake DFM"], min_points=80, max_stories=5)
    return items

def harvest_business_bankruptcy():
    items = []
    # SEC EDGAR 8-K Item 1.03 Bankruptcy filings
    try:
        sec = fetch_json(
            "https://efts.sec.gov/LATEST/search-index?q=%22Item+1.03%22+%22Chapter+11%22+%22liquidity%22&forms=8-K",
            headers={"Accept": "application/json"}
        )
        seen_co = set()
        for h in sec.get("hits", {}).get("hits", []):
            if len(seen_co) >= 10:
                break
            src = h.get("_source", {})
            co = (src.get("display_names") or ["Unknown"])[0]
            if co in seen_co or ":" not in h.get("_id", "") or not src.get("ciks"):
                continue
            seen_co.add(co)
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
                    "source": "sec_edgar:8-K_item_1_03",
                    "title": f"Chapter 11 8-K: {co} ({src.get('file_date')})",
                    "url": furl,
                    "text": snip,
                })
            except Exception:
                pass
    except Exception as e:
        print("  sec err:", e)
    items += wiki_batch([
        "WeWork",
        "Quibi",
        "Fast (company)",
        "Convoy (company)",
        "MoviePass",
        "Theranos",
        "Pets.com",
        "Webvan",
        "Homejoy",
        "Munchery",
    ])
    items += hn_harvest(["shutting down startup", "startup postmortem why failed"], min_points=100, max_stories=8)
    return items

def harvest_sales():
    items = []
    items += hn_harvest([
        "enterprise sales mistake",
        "B2B sales lessons failed",
        "why deals die sales",
        "cold email sales mistake",
        "pricing SaaS mistake",
    ], min_points=50, max_stories=6)
    items += reddit_harvest(["sales", "startups"], ["biggest mistake lost deal", "never do in sales", "killed the deal"], limit=6)
    items += wiki_batch([
        "Cobra effect",
        "Winner's curse",
        "Principal–agent problem",
        "Loss aversion",
        "Anchoring effect",
        "Sunk cost",
        "Wells Fargo cross-selling scandal",
    ])
    return items

def harvest_marketing():
    items = []
    items += wiki_batch([
        "New Coke",
        "Tropicana Products",
        "Hoover free flights promotion",
        "Pepsi Number Fever",
        "J. C. Penney",
        "Gap Inc.",
        "Bud Light boycott",
        "Kendall Jenner Pepsi commercial",
        "Crystal Pepsi",
        "McDLT",
        "Arch Deluxe",
        "Osborne effect",
        "Streisand effect",
        "Goodhart's law",
        "Attribution (marketing)",
    ])
    items += hn_harvest(["marketing mistake startup", "rebrand disaster", "paid ads CAC failed"], min_points=60, max_stories=6)
    items += reddit_harvest(["marketing", "PPC"], ["biggest mistake wasted budget", "never do in ads"], limit=5)
    return items

def harvest_hiring_management():
    items = []
    items += se_harvest("workplace", q="mistake OR fired OR toxic OR resign OR micromanage", max_q=12)
    items += hn_harvest([
        "hiring mistake startup",
        "why engineers quit management",
        "stack ranking performance review",
        "Ask HN worst hiring mistake",
    ], min_points=80, max_stories=6)
    items += wiki_batch([
        "Brooks's law",
        "Conway's law",
        "Peter principle",
        "Parkinson's law",
        "Vitality curve",
        "Bike-shedding",
        "Abilene paradox",
        "Groupthink",
        "Campbell's law",
        "Normalization of deviance",
    ])
    return items

def harvest_law_contracts():
    items = []
    items += se_harvest("law", q="contract void OR unenforceable OR mistake OR liability OR breach", max_q=12)
    items += hn_harvest([
        "83(b) election startup",
        "co-founder vesting lawsuit",
        "IP assignment startup mistake",
        "Delaware Chancery startup",
        "liquidation preference wipeout",
    ], min_points=60, max_stories=6)
    items += wiki_batch([
        "Section 83(b) election",
        "Revlon, Inc. v. MacAndrews & Forbes Holdings, Inc.",
        "Dodge v. Ford Motor Co.",
        "Hadley v Baxendale",
        "Carlill v Carbolic Smoke Ball Co",
        "Piercing the corporate veil",
        "Liquidated damages",
        "Non-compete clause",
        "Promissory estoppel",
    ])
    return items

def harvest_investing_trading():
    items = []
    items += se_harvest("money", q="mistake OR lost money OR margin call OR options", max_q=10)
    items += wiki_batch([
        "Long-Term Capital Management",
        "Archegos Capital Management",
        "Knight Capital Group",
        "Amaranth Advisors",
        "Collapse of Silicon Valley Bank",
        "Bankruptcy of FTX",
        "Three Arrows Capital",
        "Terra (blockchain)",
        "Barings Bank",
        "2008 Société Générale trading loss",
        "2012 JPMorgan Chase trading loss",
        "Metallgesellschaft",
        "Kelly criterion",
        "Gambler's ruin",
        "Disposition effect",
    ])
    return items

def harvest_bio_medicine():
    items = []
    try:
        ct = fetch_json(
            "https://clinicaltrials.gov/api/v2/studies?filter.overallStatus=TERMINATED&query.term=AREA[Phase]PHASE3&pageSize=35&fields=NCTId,BriefTitle,Condition,InterventionName,WhyStopped,LeadSponsorName"
        )
        for s in ct.get("studies", []):
            ps = s.get("protocolSection", {})
            why = ps.get("statusModule", {}).get("whyStopped", "")
            if len(why) > 35:
                idm = ps.get("identificationModule", {})
                items.append({
                    "source": "clinicaltrials:phase3_terminated",
                    "title": f"{idm.get('nctId')}: {idm.get('briefTitle','')}",
                    "url": f"https://clinicaltrials.gov/study/{idm.get('nctId')}",
                    "text": f"WhyStopped: {why} | Sponsor: {ps.get('sponsorCollaboratorsModule',{}).get('leadSponsor',{}).get('name')} | Conditions: {ps.get('conditionsModule',{}).get('conditions')}",
                })
    except Exception as e:
        print("  ct err:", e)
    items += wiki_batch([
        "Thalidomide scandal",
        "Theralizumab",
        "Rofecoxib",
        "Reproducibility crisis",
        "P-hacking",
        "Publication bias",
        "Surrogate endpoint",
        "Immortal time bias",
        "Lead time bias",
        "Base rate fallacy",
        "Semmelweis reflex",
    ])
    return items

def harvest_dating_social():
    items = []
    # Real behavioral psychology + empirical relationship failure research (Gottman, attachment, reactance, social calibration) + Reddit/SE interpersonal failure postmortems!
    items += se_harvest("interpersonal", q="mistake OR ruined OR rejection OR boundary OR creep OR awkward", max_q=14)
    items += reddit_harvest(
        ["dating_advice", "AskWomen", "socialskills", "relationships"],
        ["instant turn off", "biggest mistake first date", "ruined attraction", "what not to do texting"],
        limit=5
    )
    items += wiki_batch([
        "John Gottman",
        "Reactance (psychology)",
        "Attachment theory",
        "Demand/withdraw pattern",
        "Love bombing",
        "Spotlight effect",
        "Fundamental attribution error",
        "Mere-exposure effect",
        "Social proof",
        "Ben Franklin effect",
        "Pratfall effect",
        "Halo effect",
        "Intermittent reinforcement",
        "Stonewalling",
    ])
    return items

DOMAINS = {
    "math": harvest_math,
    "programming": harvest_programming,
    "physics_engineering": harvest_physics_engineering,
    "manufacturing": harvest_manufacturing,
    "business_bankruptcy": harvest_business_bankruptcy,
    "sales": harvest_sales,
    "marketing": harvest_marketing,
    "hiring_management": harvest_hiring_management,
    "law_contracts": harvest_law_contracts,
    "investing_trading": harvest_investing_trading,
    "bio_medicine": harvest_bio_medicine,
    "dating_social": harvest_dating_social,
}

def run_one(kv):
    name, fn = kv
    data = fn()
    (RAW / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
    return name, len(data)

if __name__ == "__main__":
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        for name, cnt in ex.map(run_one, DOMAINS.items()):
            print(f"[HARVESTED] {name:22s}: {cnt:3d} primary artifacts")
