#!/usr/bin/env python3
"""Wave 5A Harvester: 15 brand-new domains (Domains 51 - 65) via polite batched Wikipedia API."""
import gzip, json, time, urllib.parse, urllib.request
from pathlib import Path

RAW = Path("/Users/adaboost/gershuni/negative-space/raw")
RAW.mkdir(parents=True, exist_ok=True)
HDR = {"User-Agent": "NegativeSpaceArchiveVacuum/5.0 (https://chiefofautism.com; mailto:research@chiefofautism.com)"}

def wiki_pack(titles):
    items, seen = [], set()
    for i in range(0, len(titles), 18):
        chunk = titles[i:i+18]
        q = urllib.parse.urlencode({
            "action": "query", "prop": "extracts", "exintro": "1",
            "explaintext": "1", "exlimit": "max", "redirects": "1",
            "titles": "|".join(chunk), "format": "json"
        })
        try:
            req = urllib.request.Request(f"https://en.wikipedia.org/w/api.php?{q}", headers=HDR)
            with urllib.request.urlopen(req, timeout=20) as r:
                data = r.read()
                if r.headers.get("Content-Encoding") == "gzip" or data[:2] == b"\x1f\x8b":
                    data = gzip.decompress(data)
                d = json.loads(data.decode("utf-8", errors="replace"))
            for pid, p in d.get("query", {}).get("pages", {}).items():
                if int(pid) > 0 and p.get("extract") and len(p["extract"]) > 160:
                    t = p["title"]
                    u = f"https://en.wikipedia.org/wiki/{urllib.parse.quote(t.replace(' ', '_'))}"
                    if u not in seen:
                        seen.add(u)
                        items.append({"source": "wikipedia", "title": t, "url": u, "text": p["extract"][:3400]})
        except Exception as e:
            print(f"  wiki err: {e}")
        time.sleep(0.22)
    return items

DOMAINS_51_65 = {
    "space_aerospace_orbital": [
        "Kessler syndrome", "Apollo 1", "Apollo 13", "Soyuz 1", "Soyuz 11",
        "Mars Polar Lander", "Beagle 2", "Fobos-Grunt", "Schiaparelli EDM",
        "Hubble Space Telescope", "Genesis (spacecraft)", "NOAA-19",
        "Boeing Starliner", "Vanguard TV3", "Intelsat 708", "Pogo oscillation",
        "Van Allen radiation belt", "Spacecraft charging", "Reaction wheel",
        "Atmospheric entry", "Cryogenic fuel", "Space debris",
        "N1 (rocket)", "Nedelin catastrophe", "STS-51-L", "Orbital decay",
    ],
    "maritime_naval_shipping": [
        "RMS Titanic", "MS Estonia", "MS Herald of Free Enterprise", "Vasa (ship)",
        "USS Thresher (SSN-593)", "Kursk submarine disaster", "Sinking of MV Sewol",
        "SS Andrea Doria", "Free surface effect", "Parametric rolling",
        "Rogue wave", "Biofouling", "Squat effect", "Metacentric height",
        "Ship stability", "Waterline", "Ballast water discharge and the environment",
        "Containerization", "Torrey Canyon oil spill", "Amoco Cadiz",
        "MV Wakashio oil spill", "MV Rena", "MV Tricolor", "Deadweight tonnage",
        "RMS Lusitania", "MV Doña Paz", "Capsizing",
    ],
    "mining_geology_tunneling": [
        "Brumadinho dam disaster", "Mariana dam disaster", "Mount Polley mine disaster",
        "Aberfan disaster", "Sago Mine disaster", "Upper Big Branch Mine disaster",
        "Pike River Mine disaster", "Sidoarjo mud flow", "Lake Peigneur",
        "Centralia mine fire", "Darvaza gas crater", "Soil liquefaction",
        "Slope stability", "Subsidence", "Sinkhole", "Firedamp",
        "Coal dust explosion", "Acid mine drainage", "Tailings dam",
        "Induced seismicity", "Rock burst", "Mine flooding", "Cave-in",
        "Black lung disease", "Silicosis", "Bingham Canyon Mine",
    ],
    "cryptography_math_protocols": [
        "Bleichenbacher's attack", "CRIME", "BREACH", "POODLE", "DROWN attack",
        "FREAK", "Logjam (computer security)", "Sweet32", "Birthday attack",
        "Rainbow table", "Differential power analysis", "Fault injection",
        "Cold boot attack", "Tempest (codename)", "Lenstra–Lenstra–Lovász lattice basis reduction algorithm",
        "Small subgroup confinement attack", "Invalid-curve attack", "Fiat–Shamir heuristic",
        "Chosen-ciphertext attack", "Malleability (cryptography)", "Weak key",
        "Random number generator attack", "Known-plaintext attack", "Man-in-the-middle attack",
        "Hash collision", "Key stretching", "Forward secrecy", "Block cipher mode of operation",
    ],
    "databases_storage_internals": [
        "Write amplification", "Write-ahead logging", "RAID", "Clock skew",
        "Leap second", "Isolation (database systems)", "Snapshot isolation",
        "Two-phase commit protocol", "Paxos (computer science)", "Raft (algorithm)",
        "Log-structured merge-tree", "B-tree", "Multiversion concurrency control",
        "CAP theorem", "PACELC theorem", "Eventual consistency", "Linearizability",
        "Data corruption", "Silent data corruption", "Data degradation",
        "Query optimizer", "Database index", "Connection pool", "Sharding",
        "Foreign key", "Database normalization", "Denormalization", "ACID",
    ],
    "cloud_devops_sre_incidents": [
        "2024 CrowdStrike-related IT outages", "Fastly", "Amazon S3",
        "Cascading failure", "Circuit breaker design pattern", "Backpressure",
        "Load shedding", "Chaos engineering", "Configuration drift",
        "Thundering herd problem", "Public key certificate", "Autoscaling",
        "Canary release", "Blue-green deployment", "Infrastructure as code",
        "Observability", "Site reliability engineering", "Service-level agreement",
        "Error budget", "Mean time to recovery", "Single point of failure",
        "Distributed denial-of-service attack", "Content delivery network",
        "Rate limiting", "Exponential backoff", "Idempotence",
    ],
    "cyber_social_engineering_fraud": [
        "Business email compromise", "SIM swap scam", "Phishing", "Spear phishing",
        "Pretexting", "Watering hole attack", "Typosquatting", "IDN homograph attack",
        "Clickjacking", "Technical support scam", "Romance scam", "Check kiting",
        "Pump and dump", "Wash trade", "Spoofing (finance)", "Affinity fraud",
        "Boiler room (business)", "Wirecard scandal", "Madoff investment scandal",
        "Enron scandal", "Bernie Ebbers", "Frank Abagnale", "Social engineering (security)",
        "Identity theft", "Credential stuffing", "Ransomware", "Cryptojacking",
    ],
    "supply_procurement_vendor_mgmt": [
        "Boeing 787 Dreamliner", "Outsourcing", "Offshoring", "Vendor lock-in",
        "Hold-up problem", "Scope creep", "Shadow IT", "Kickback (bribery)",
        "Bid rigging", "Collusion", "Incoterms", "Letter of credit",
        "Force majeure", "Principal–agent problem", "Service-level agreement",
        "Request for proposal", "Total cost of ownership", "Single-source procurement",
        "Strategic sourcing", "Counterfeit electronic component", "Gray market",
        "Subcontractor", "Change order", "Fixed-price contract", "Cost-plus contract",
    ],
    "ecommerce_marketplaces_networks": [
        "Disintermediation", "Multihoming", "Chargeback", "Friendly fraud",
        "Return fraud", "Drop shipping", "Shill", "Auction sniping",
        "Review bomb", "Fake news", "Search engine spam", "Abandonment rate",
        "Last mile (transportation)", "Dynamic pricing", "Network effect",
        "Two-sided market", "Chicken or the egg", "Cold start (recommender systems)",
        "Counterfeit consumer goods", "Arbitrage", "Flash sale", "Scalping (ticket)",
        "Marketplace", "Subscription business model", "Dark pattern", "Churn rate",
    ],
    "mental_health_burnout_habits": [
        "Occupational burnout", "Circadian rhythm sleep disorder", "Chronic stress",
        "Allostatic load", "Hedonic treadmill", "Hyperbolic discounting", "Akrasia",
        "Analysis paralysis", "Compassion fatigue", "Impostor syndrome",
        "Rumination (psychology)", "Catastrophizing", "Social isolation",
        "Doomscrolling", "Cognitive load", "Procrastination", "Learned helplessness",
        "Substance dependence", "Drug tolerance", "Drug withdrawal",
        "Behavioral addiction", "Operant conditioning", "Habituation", "Sensitization",
        "Willpower", "Choice overload",
    ],
    "nutrition_metabolism_longevity": [
        "Refeeding syndrome", "Water intoxication", "Hypervitaminosis A",
        "Hypervitaminosis D", "Grapefruit–drug interactions", "Serotonin syndrome",
        "Paracetamol poisoning", "Trans fat", "Yo-yo effect", "Sarcopenia",
        "Iron overload", "Alcohol withdrawal syndrome", "Benzodiazepine withdrawal syndrome",
        "Lead poisoning", "Mercury poisoning", "Asbestosis", "Clostridioides difficile infection",
        "Glycemic index", "Insulin resistance", "Non-alcoholic fatty liver disease",
        "Electrolyte imbalance", "Hypokalemia", "Hyperkalemia", "Osteoporosis",
        "Vitamin B12 deficiency", "Scurvy", "Ketoacidosis",
    ],
    "photography_film_visual_design": [
        "180-degree rule", "Jump cut", "Moiré pattern", "Chromatic aberration",
        "Rolling shutter", "Clipping (photography)", "Metamerism (color)",
        "Color blindness", "Gamut", "Kerning", "Chartjunk", "Misleading graph",
        "Virtual reality sickness", "Flicker fusion threshold", "Continuity (fiction)",
        "Color banding", "Compression artifact", "Lens flare", "Vignetting",
        "Depth of field", "Motion blur", "Color temperature", "White balance",
        "Aspect ratio (image)", "Anamorphic format", "Overexposure",
    ],
    "linguistics_translation_cross_culture": [
        "False friend", "Untranslatability", "Bidirectional text", "Mojibake",
        "Dotted and dotless I in computing", "Date and time notation",
        "Decimal separator", "High-context and low-context cultures",
        "Face (sociological concept)", "Hofstede's cultural dimensions theory",
        "Linguistic relativity", "Jargon", "Ambiguity", "Euphemism",
        "Color symbolism", "Internationalization and localization",
        "Character encoding", "UTF-8", "Collation", "Unicode equivalence",
        "Machine translation", "Code-switching", "Register (sociolinguistics)",
        "Shibboleth", "Idiom", "Back-translation",
    ],
    "crisis_emergency_disaster_response": [
        "Crowd collapses and crushes", "Hillsborough disaster", "Seoul Halloween crowd crush",
        "Love Parade disaster", "Astroworld Festival crowd crush", "Station nightclub fire",
        "Cocoanut Grove fire", "Normalcy bias", "Flashover", "Backdraft",
        "Class B fire", "Triage", "Incident Command System", "Hurricane Katrina",
        "2004 Indian Ocean earthquake and tsunami", "2011 Tōhoku earthquake and tsunami",
        "Bystander effect", "Smoke inhalation", "Panic", "Emergency evacuation",
        "Fire door", "Sprinkler system", "Tourniquet", "Crush syndrome",
        "Carbon monoxide detector", "Disaster response",
    ],
    "philosophy_epistemology_reasoning": [
        "Motte-and-bailey fallacy", "Straw man", "Ad hominem", "Argument from authority",
        "Begging the question", "Affirming the consequent", "Denying the antecedent",
        "Post hoc ergo propter hoc", "Correlation does not imply causation",
        "Conjunction fallacy", "No true Scotsman", "False dilemma", "Slippery slope",
        "Moving the goalposts", "Cherry picking", "Fallacy of composition",
        "Fallacy of division", "Equivocation", "Map–territory relation",
        "Chesterton's fence", "Is–ought problem", "Problem of induction",
        "Falsifiability", "Occam's razor", "Hanlon's razor", "Streetlight effect",
        "McNamara fallacy", "Nirvana fallacy", "Sunk cost", "Survivorship bias",
    ],
}

total = 0
for dom, titles in DOMAINS_51_65.items():
    items = wiki_pack(titles)
    (RAW / f"{dom}.json").write_text(json.dumps(items, indent=2, ensure_ascii=False))
    total += len(items)
    print(f"[NEW-15 ] {dom:38s}: {len(items):3d} primary artifacts")
print(f"\nWAVE 5A HARVEST DONE: {total} primary artifacts across 15 new domains (51-65)!")
