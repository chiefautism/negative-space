#!/usr/bin/env python3
"""Wave 6A Harvester: 20 brand-new domains (Domains 66 - 85) via polite batched Wikipedia API."""
import gzip, json, time, urllib.parse, urllib.request
from pathlib import Path

RAW = Path("/Users/adaboost/gershuni/negative-space/raw")
RAW.mkdir(parents=True, exist_ok=True)
HDR = {"User-Agent": "NegativeSpaceArchiveVacuum/6.0 (https://chiefofautism.com; mailto:research@chiefofautism.com)"}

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

DOMAINS_66_85 = {
    "surgery_clinical_diagnostics": [
        "Wrong-site surgery", "Retained surgical instruments", "Malignant hyperthermia",
        "Medical error", "Sepsis", "Pulmonary embolism", "Acute hemolytic transfusion reaction",
        "Vincristine", "Heparin-induced thrombocytopenia", "Nosocomial infection",
        "Surgical site infection", "Anesthesia awareness", "Air embolism",
        "Compartment syndrome", "Diagnostic error", "Iatrogenesis",
        "Polypharmacy", "Medication error", "Central line-associated bloodstream infection",
        "Pneumothorax", "Perforation", "Tourniquet", "Aspiration pneumonia",
        "WHO Surgical Safety Checklist", "Never event",
    ],
    "dentistry_ophthalmology_derm": [
        "Medication-related osteonecrosis of the jaw", "Acanthamoeba keratitis",
        "Topical steroid withdrawal", "Isotretinoin", "Corneal ulcer",
        "Retinal detachment", "Glaucoma", "Dry socket", "Dental fluorosis",
        "Root canal treatment", "Sodium hypochlorite", "Stevens–Johnson syndrome",
        "Melanoma", "Sunburn", "Contact dermatitis", "Phototoxicity",
        "LASIK", "Cataract surgery", "Endophthalmitis", "Chemical peel",
        "Phenol", "Botulinum toxin", "Dermal filler", "Hydroquinone",
    ],
    "veterinary_animal_husbandry": [
        "Xylitol", "Gastric dilatation volvulus", "Laminitis", "Ruminal tympany",
        "Copper toxicity", "Avian influenza", "Foot-and-mouth disease",
        "African swine fever", "Bovine spongiform encephalopathy", "Biosecurity",
        "Permethrin", "Grape and raisin toxicity in dogs", "Theobromine poisoning",
        "Lilium", "Heartworm", "Parvovirus", "Rabies", "Zoonosis",
        "Aquaculture", "Hypoxia (environmental)", "Ammonia poisoning",
        "Antibiotic use in livestock", "Inbreeding depression", "Mastitis",
    ],
    "metallurgy_welding_machining_cnc": [
        "Galling", "Work hardening", "Intergranular corrosion", "Hydrogen embrittlement",
        "Hot cracking", "Cold cracking", "Quench cracking", "Temper embrittlement",
        "Porosity", "Residual stress", "Stress concentration", "Fretting",
        "Crevice corrosion", "Pitting corrosion", "Galvanic corrosion",
        "Bimetallic corrosion", "Chatter (machining)", "Backlash (engineering)",
        "Thermal expansion", "Tool wear", "Built-up edge", "Decarburization",
        "Weld porosity", "Slag inclusion", "Undercutting (welding)", "Sensitization",
    ],
    "optics_lasers_photonics": [
        "Laser safety", "Optical isolator", "Thermal lensing", "Speckle pattern",
        "Spherical aberration", "Chromatic aberration", "Diffraction-limited system",
        "Coma (optics)", "Astigmatism (optical systems)", "Stray light",
        "Brewster's angle", "Total internal reflection", "Optical fiber",
        "Fiber fuse", "Nonlinear optics", "Stimulated Brillouin scattering",
        "Photobleaching", "Phototoxicity", "Vignetting", "Lens flare",
        "Anti-reflective coating", "Laser-induced damage threshold", "Beam divergence",
        "Birefringence", "Polarization mode dispersion",
    ],
    "semiconductors_vlsi_asic": [
        "Clock domain crossing", "Metastability (electronics)", "Electromigration",
        "Latch-up", "Antenna effect", "Static timing analysis", "Clock skew",
        "Clock jitter", "Cross-talk", "Ground bounce", "Power integrity",
        "Signal integrity", "Optical proximity correction", "Hot-carrier injection",
        "Negative-bias temperature instability", "Time-dependent dielectric breakdown",
        "Single-event upset", "Row hammer", "Spectre (security vulnerability)",
        "Design for testing", "Yield (semiconductor)", "Electrostatic discharge",
        "Thermal design power", "Dark silicon", "Flip chip", "Wire bonding",
    ],
    "gpu_hpc_distributed_ml_infra": [
        "False sharing", "Non-uniform memory access", "Memory bandwidth",
        "Amdahl's law", "Gustafson's law", "Roofline model", "Thrashing (computer science)",
        "Page fault", "Cache miss", "Branch misprediction", "SIMD",
        "Vanishing gradient problem", "Exploding gradient problem",
        "Floating-point arithmetic", "Half-precision floating-point format",
        "Mixed-precision arithmetic", "Silent data corruption", "ECC memory",
        "All-reduce", "Straggler (computing)", "Load balancing (computing)",
        "Checkpointing", "Deadlock", "Out of memory", "Memory fragmentation",
    ],
    "aviation_piloting_atc": [
        "Spatial disorientation", "Graveyard spiral", "VFR into IMC",
        "Density altitude", "Carburetor icing", "Wake turbulence",
        "Runway incursion", "Coffin corner (aerodynamics)", "Mach tuck",
        "Wind shear", "Microburst", "Pitot-static system", "Icing conditions",
        "Stall (fluid dynamics)", "Spin (aerodynamics)", "Dutch roll",
        "Compressor stall", "Bird strike", "Tailstrike", "Hydroplaning (tires)",
        "Hypoxia (medical)", "Carbon monoxide", "Fuel exhaustion",
        "Controlled flight into terrain", "Mode confusion", "Pilot error",
    ],
    "rail_transit_high_speed": [
        "Sun kink", "Hatfield rail crash", "Santiago de Compostela derailment",
        "Amagasaki derailment", "Lac-Mégantic rail disaster", "East Palestine, Ohio, train derailment",
        "Signal passed at danger", "Hot box", "Hunting oscillation",
        "Wheel flat", "Rolling contact fatigue", "Level crossing",
        "Pantograph (transport)", "Derailment", "Runaway train",
        "Eschede train disaster", "Wenzhou train collision", "Positive train control",
        "Track gauge", "Ballast", "Railway air brake", "Third rail",
        "Rail adhesion", "Leaves on the line",
    ],
    "oil_gas_offshore_pipelines": [
        "Well blowout", "Hydrogen sulfide", "Corrosion under insulation",
        "Liberty ship", "Clathrate hydrate", "Water hammer",
        "Vapor cloud explosion", "Sulfide stress cracking", "Flashback (welding)",
        "Flare stack", "Blowout preventer", "Piper Alpha",
        "Alexander L. Kielland (platform)", "Ocean Ranger", "Deepwater Horizon",
        "Exxon Valdez", "San Bruno pipeline explosion", "Ufa train disaster",
        "Sour gas", "Pigging", "Cathodic protection", "Stress corrosion cracking",
        "Slugging", "Boilover", "Static electricity",
    ],
    "forestry_wildfire_water_resources": [
        "Fire suppression", "Wildland–urban interface", "Crown fire",
        "Fire whirl", "Mann Gulch fire", "Yarnell Hill Fire",
        "Levee", "Flint water crisis", "Groundwater depletion",
        "Land subsidence", "Siltation", "Combined sewer",
        "Bark beetle", "Deforestation", "Desertification", "Saltwater intrusion",
        "Algal bloom", "Dead zone (ecology)", "Flash flood", "Dam failure",
        "Backburning", "Prescribed burn", "Permafrost", "Peat fire",
    ],
    "accounting_audit_forensics_tax": [
        "Creative accounting", "Channel stuffing", "Cookie jar accounting",
        "Bill-and-hold", "Off-balance-sheet", "Goodwill (accounting)",
        "Mark-to-market accounting", "Benford's law", "Trust Fund Recovery Penalty",
        "Misclassification of employees as independent contractors",
        "South Dakota v. Wayfair, Inc.", "Transfer pricing", "Tax evasion",
        "Audit risk", "Material weakness", "Sarbanes–Oxley Act",
        "WorldCom scandal", "Enron scandal", "Lehman Brothers", "Repo 105",
        "Satyam scandal", "Luckin Coffee", "Parmalat", "Wirecard scandal",
        "Revenue recognition", "EBITDA", "Depreciation",
    ],
    "antitrust_ip_patents_licensing": [
        "Prior art", "Generic trademark", "Naked licensing", "Clean room design",
        "Copyleft", "Patent thicket", "Submarine patent", "Patent troll",
        "Essential patent", "FRAND", "Price fixing", "Bid rigging",
        "Gun jumping", "Hart–Scott–Rodino Antitrust Improvements Act",
        "Sherman Antitrust Act", "Predatory pricing", "Tying (commerce)",
        "Resale price maintenance", "Trade dress", "Fair use",
        "Trademark dilution", "Inequitable conduct", "Double patenting",
        "Evergreening", "Open-source license",
    ],
    "real_world_ops_events_venues": [
        "Fyre Festival", "Woodstock '99", "Love Parade disaster",
        "Indiana State Fair stage collapse", "Pukkelpop", "Hillsborough disaster",
        "Astroworld Festival crowd crush", "Station nightclub fire",
        "The Who concert disaster", "Roskilde Festival", "Crowd control",
        "Ticket resale", "Queueing theory", "Bottleneck (production)",
        "Power outage", "Noise pollution", "Liquor liability",
        "Event management", "Weather forecasting", "Lightning",
        "Heat exhaustion", "Sanitation", "Emergency exit",
    ],
    "publishing_journalism_academic_research": [
        "HARKing", "Data dredging", "Predatory publishing", "Retraction in academic publishing",
        "Replication crisis", "Publication bias", "Salami slicing",
        "Institutional review board", "Scientific misconduct", "Plagiarism",
        "Peer review", "Impact factor", "Goodhart's law", "Statistical power",
        "Multiple comparisons problem", "File drawer problem", "Ghostwriting",
        "Gift authorship", "Paper mill (academic)", "Citation cartel",
        "Conflicts of interest in academic publishing", "Data fabrication",
        "Confirmation bias", "Base rate fallacy",
    ],
    "archaeology_museums_archival_preservation": [
        "Acidic paper", "Vinegar syndrome", "Nitrocellulose", "Sticky-shed syndrome",
        "Digital obsolescence", "Data degradation", "National Museum of Brazil fire",
        "2008 Universal Studios fire", "Library of Alexandria", "Ecce Homo (García Martínez and Giménez)",
        "Photodegradation", "Relative humidity", "Mold", "Pests",
        "Cultural heritage", "Art forgery", "Provenance", "Looting",
        "Conservation and restoration of cultural property", "Microfilm",
        "Magnetic tape", "Optical disc", "3-2-1 backup", "Format rot",
    ],
    "fashion_textiles_apparel_consumer": [
        "Fast fashion", "Vanity sizing", "Crocking", "Hydrolysis",
        "Shrinkage (fabric)", "Pilling (textile)", "Flammability",
        "Consumer Product Safety Improvement Act", "Phthalate",
        "Lead paint", "Gray market", "Counterfeit consumer goods",
        "Rana Plaza collapse", "Sweatshop", "Greenwashing",
        "Minimum order quantity", "Dead stock", "Markdown",
        "Return fraud", "Wardrobing", "Inventory turnover",
        "Supply chain", "Colorfastness", "Textile",
    ],
    "public_speaking_persuasion_debate": [
        "Gish gallop", "Framing effect (psychology)", "Straw man",
        "Red herring", "Whataboutism", "Tu quoque", "Appeal to emotion",
        "False equivalence", "Burden of proof (philosophy)", "Loaded question",
        "Curse of knowledge", "Edward Tufte", "PowerPoint",
        "Cognitive load", "Split-attention effect", "Serial-position effect",
        "Primacy effect", "Recency effect", "Rhetoric", "Ethos",
        "Pathos", "Logos", "Stage fright", "Dead air",
        "Sound bite", "Elevator pitch",
    ],
    "intelligence_osint_counterintel": [
        "Mirror imaging", "Stovepiping", "Circular reporting", "Confirmation bias",
        "James Jesus Angleton", "Enigma machine", "Venona project",
        "One-time pad", "Traffic analysis", "Metadata", "Open-source intelligence",
        "Honey trapping", "Double agent", "False flag", "Disinformation",
        "Active measures", "Kompromat", "Dead drop", "Numbers station",
        "Signals intelligence", "OPSEC", "Need to know", "Compartmentalization (information security)",
        "Intelligence assessment", "Curveball (informant)", "Aldrich Ames", "Robert Hanssen",
    ],
    "philanthropy_nonprofits_effective_aid": [
        "PlayPump", "Scared Straight!", "Cobra effect", "Samaritan's dilemma",
        "Aid effectiveness", "Dutch disease", "Charity", "Overhead (business)",
        "White savior", "Voluntourism", "Microfinance", "Dependency theory",
        "Unintended consequences", "Goodhart's law", "Campbell's law",
        "Effective altruism", "Randomized controlled trial", "Impact evaluation",
        "Mission drift", "Donor fatigue", "Grant", "Nonprofit organization",
        "Dumping (pricing policy)", "Food aid", "Disaster relief",
    ],
}

total = 0
for dom, titles in DOMAINS_66_85.items():
    items = wiki_pack(titles)
    (RAW / f"{dom}.json").write_text(json.dumps(items, indent=2, ensure_ascii=False))
    total += len(items)
    print(f"[NEW-20 ] {dom:42s}: {len(items):3d} primary artifacts")
print(f"\nWAVE 6A HARVEST DONE: {total} primary artifacts across 20 new domains (66-85)!")
