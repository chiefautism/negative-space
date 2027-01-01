# Primary-Blood Negative-Space Sources & Prior Art

> A verified, live-tested open registry of humanity's machine-readable failure archives — court rulings, formal counterexamples, safety recalls, pilot confessions, smart-contract exploits, accounting fraud filings, retracted science, and engineering postmortems — powering `chiefautism/negative-space`.

---

## Theoretical & AI-Agent Prior Art

`negative-space` sits at the intersection of five independent lineages:

1. **Negative Knowledge (*Negatives Wissen*)** — Fritz Oser & Martin Gartmeier (2008): cognitive-science formalization of expert knowledge about *what does not work, what went wrong, and what to avoid in specific regimes* (delivering behavioral certainty, search-tree pruning, and structural rethinking).
2. **Via Negativa** — Nassim Nicholas Taleb: knowledge grows more reliably by subtracting proven fragility and falsehoods than by adding speculative positive prescriptions.
3. **CEGIS (Counterexample-Guided Inductive Synthesis)** — Formal synthesis architecture where an untrusted generator proposes candidates and a verifier returns explicit counterexamples that shrink the valid search space.
4. **TRIZ & FMEA** — Altshuller's 39×39 Engineering Contradiction Matrix and industrial Failure Mode and Effects Analysis tables.
5. **Failure-Informed Agent Memory (2024–2026)** — **ReasoningBank** (Google Research, late 2025: distilling failed trajectories into explicit causal anti-patterns/guardrails), **ExpeL** (experiential pools with `ADD/UPVOTE/DOWNVOTE/EDIT`), and **Reflexion** (verbal reinforcement learning over failures).

---

## Open Primary-Blood Failure Registries (Live Verified)

### 1. Computing, Math & Security

| Archive | Endpoint / Repo | What It Contains |
| --- | --- | --- |
| **Lean 4 Mathlib4 Counterexamples** | `github.com/leanprover-community/mathlib4` (`Counterexamples/`) | Machine-verified Lean 4 mathematical counterexamples |
| **pi-Base (Topology Counterexamples)** | `github.com/pi-base/data` (`topology.pi-base.org`) | Machine-readable *Counterexamples in Topology* (spaces, properties, disproved implications) |
| **COUNTERMATH** | `github.com/THUKElab/COUNTERMATH` | University-level mathematical disproofs by counterexample |
| **MITRE CWE Latest XML** | `cwe.mitre.org/data/xml/cwec_latest.xml.zip` | ~940 formal software, crypto, concurrency & hardware silicon weakness classes with real CVEs |
| **Cyfrin / Solodit Audit Checklist** | `github.com/Cyfrin/audit-checklist` (`checklist.json`) | Aggregated real smart-contract audit vulnerability taxonomy |
| **DeFiHackLabs & DeFi-Hack-Chronicle** | `github.com/SunWeb3Sec/DeFiHackLabs` · `github.com/DeFiHackLabs/DeFi-Hack-Chronicle` | Executable PoCs & structured postmortems of multi-million DeFi exploits |
| **SWC Registry** | `github.com/SmartContractSecurity/SWC-registry` | Smart Contract Weakness Classification entries |
| **d-xo/weird-erc20 & Crytic** | `github.com/d-xo/weird-erc20` · `github.com/crytic/not-so-smart-contracts` | Non-standard ERC-20 behaviors & Solidity vulnerability patterns |
| **PostgreSQL Don't Do This & Squawk** | `wiki.postgresql.org/wiki/Don't_Do_This` · `github.com/sbdchd/squawk` | Production Postgres anti-patterns & zero-downtime migration lock walls |
| **OWASP Cheat Sheet Series** | `github.com/OWASP/CheatSheetSeries` | Hard AppSec, Auth, Crypto, SSRF & Injection walls |
| **Rustonomicon UB & C++ FQA** | `doc.rust-lang.org/nomicon/` · `yosefk.com/c++fqa/` | Memory safety UB, aliasing, lifetimes, and C++ language traps |
| **BashPitfalls, ShellCheck, wtfpython, wtfjs** | `mywiki.wooledge.org/BashPitfalls` · `koalaman/shellcheck` · `satwikkansal/wtfpython` · `denysdovhan/wtfjs` | Battle-tested shell, Python, and JavaScript footguns |
| **OpenBMC Anti-Patterns** | `github.com/openbmc/docs/blob/master/anti-patterns.md` | Production embedded Linux & BMC firmware failure patterns |
| **Quartz Bad Data Guide** | `github.com/Quartz/bad-data-guide` | Real-world data engineering & statistical anomalies |
| **AI Incident Database & HF Library** | `github.com/responsible-ai-collaborative/aiid` · `HF: saffronandindia/ai-incident-library` | Real-world production AI deployment failures modeled on NASA ASRS |
| **Equinor & LMU ML Pitfalls** | `github.com/equinor/ml-pitfalls` · `github.com/slds-lmu/code_pitfalls_iml` | Industrial ML leakage, drift, and interpretability traps |
| **Production Postmortem Compendia** | `danluu/post-mortems` · `danluu/debugging-stories` · `hjacobs/kubernetes-failure-stories` · `kdeldycke/awesome-falsehood` | Outages, Kubernetes clusters blown up, and programmer falsehoods |

### 2. Engineering, Aviation, Rail, Construction & Physical Safety

| Archive | Endpoint / Repo | What It Contains |
| --- | --- | --- |
| **NASA ASRS (Aviation Safety Reporting)** | `HF: elihoole/asrs-aviation-reports` | 110,000+ anonymous pilot & ATC incident confessions |
| **NTSB Aviation Accident Database** | `github.com/doublegate/NTSB-Dataset_Analysis` | 60+ years of U.S. aviation accident investigations (1962–present) |
| **FRA Railroad Accidents (Form 54)** | `data.transportation.gov/resource/85tf-25kj.json` | Official U.S. train derailments, collisions, track-buckle & signal failures since 1975 |
| **NHTSA Federal Automotive Recalls** | `api.nhtsa.gov/recalls/` | Live federal vehicle, EV battery, braking & steering recall records |
| **CPSC SaferProducts Recalls API** | `saferproducts.gov/RestWebServices/Recall?format=json` | Federal consumer product fires, lithium battery thermal runaway, entrapment & structural recalls |
| **OSHA Construction Causal Trees** | `HF: lab-flair/constructcie` | 2011–2023 OSHA construction fatality/injury investigations with causal trees |
| **US CSB & NRC Human Factors Ontology** | `github.com/priyatham9/ehs-human-factors-ontology` · US CSB Investigation Videos | Chemical Safety Board explosions & Nuclear Regulatory Commission HRA factors |
| **IBM FailureSensorIQ & FMEA Corpora** | `HF: ibm-research/FailureSensorIQ` · `github.com/nlp-tlp/Paper_Archive_Hybrid_RAG_FMEA` | Industrial equipment FMEA failure modes, causes, and sensor diagnostics |
| **TRIZ 39×39 Contradiction Matrix** | `github.com/NickScherbakov/Heinrich-The-Inventing-Machine` | Systematic engineering contradiction & physical tradeoff patterns |

### 3. Business, Law, Corporate Fraud, Finance & UX

| Archive | Endpoint / Repo | What It Contains |
| --- | --- | --- |
| **Harvard COLD Cases (Free Law Project)** | `HF: harvard-lil/cold-cases` | 8M+ U.S. federal & state court opinions (bankruptcy, veil piercing, IP invalidation, fraud, employment, malpractice, maritime, antitrust) |
| **CUAD (Contract Understanding Atticus)** | `HF: theatticusproject/cuad` | 41 lawyer-annotated commercial contract trap clause categories |
| **SEC EDGAR EFTS (8-K 1.03 & 4.02)** | `efts.sec.gov/LATEST/search-index` | Chapter 11 bankruptcy filings & accounting non-reliance restatements |
| **SEC AAER Accounting Fraud** | `github.com/JarFraud/FraudDetection` · `HF: WaguyMZ/Financial_statements_fraud_dataset` | SEC Accounting & Auditing Enforcement Releases (revenue inflation, channel stuffing, audit failures) |
| **Startup & Product Graveyards** | `github.com/semanser/awesome-startup-postmortems` · `github.com/codyogden/killedbygoogle` | Founder-written startup autopsies & 290+ killed Google products |
| **E-Commerce Dark Patterns** | `github.com/yamanalab/ec-darkpattern` | Real deceptive UX/checkout anti-pattern specimens |

### 4. Science, Medicine, Pharma & Human Trenches

| Archive | Endpoint / Repo | What It Contains |
| --- | --- | --- |
| **Retraction Watch Database (Crossref)** | `gitlab.com/crossref/retraction-watch-data` | 50,000+ retracted scientific papers with exact failure reasons (paper mills, cell-line contamination, p-hacking, image duplication, ethics failures) |
| **FDA MAUDE (Device Adverse Events)** | `api.fda.gov/device/event.json` | Clinical medical device deaths & malfunctions (surgical, anesthesia, implants, infusion pumps) |
| **FDA FAERS (Drug Adverse Events)** | `api.fda.gov/drug/event.json` | Real fatal drug-drug interactions, contraindications & dosing failures |
| **openFDA Recalls & ClinicalTrials.gov** | `api.fda.gov/*/enforcement.json` · `clinicaltrials.gov/api/v2/studies` | Drug/device/food recalls & terminated Phase 3 clinical trials |
| **Domain Practitioner Trenches & Operator Channels** | StackExchange (30+ vertical sites: MathOverflow, Quant, Chess, Poker, Sound, Photo, Pets, Cooking, Aviation, Law, Money, Workplace, Outdoors, Expatriates, DIY, Mechanics, Fitness, Psychology, History, Economics, Chemistry, MedicalSciences, Academia, Writing), Hacker News postmortem dissections, arXiv failure-mode literature, and verified practitioner YouTube/podcast archives (trade/MEP masters, boring-business operators, agency CFOs, aviation/maritime/auto/EE investigators, first-time founder postmortems) | Non-textbook war stories, master-to-apprentice trade craft, regional daily-ops norms, early warning cues, and quantitative counterexamples |

---

## Source Verification & Hygiene Policy

Every record in `data/domains/*.yaml` is strictly **100% primary-blood** and passes CI checks (`scripts/verify.py`):
- **Primary-blood sources only:** Mined directly from formal proofs, CVEs/CWEs, court rulings, SEC/FDA/CPSC/FRA/NHTSA/OSHA/ASRS filings, Retraction Watch, audit registries, arXiv, StackExchange, HN, and verified practitioner talks/operator channels (with live HTTP-verified `src:` URLs).
- **Zero Wikipedia / encyclopedia filler:** All encyclopedia-sourced rows (`1,392` legacy records) and obvious textbook filler (`6,074` records) were purged and are permanently rejected by CI (`verify.py` fails on any `wikipedia.org` URL).
- **Practitioner craft over academic theory:** Simple, high-impact fundamentals (`surprisal: 1`) from real practitioners are deliberately preserved alongside `surprisal: 2` and counter-intuitive Diamond `surprisal: 3` walls, sorted `S3 -> S2 -> S1` inside every domain YAML file.
