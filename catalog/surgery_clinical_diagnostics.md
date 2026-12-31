# Surgery, Anesthesia & Clinical Diagnostics — Negative-Space Constraints (`39` verified)

> Wrong-site surgery, intrathecal vincristine fatality, malignant hyperthermia, sepsis & ABO mismatch  
> **Compressed constraints:** `39` | **Back to:** [README.md](../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (17)

### `SURG-001` — anesthesiology
- **DON'T:** NEVER administer triggering volatile anesthetic agents or succinylcholine to patients susceptible to malignant hyperthermia.
- **WHEN (Context/Regime):** During general anesthesia in individuals with MH susceptibility (at least six known genetic mutations—most commonly autosomal dominant RYR1—new mutations, or associated inherited myopathies such as central core disease).
- **WHY IT BREAKS:** Triggering volatile anesthetics or succinylcholine induce massive release of stored calcium ions inside muscle cells, causing sustained muscle fiber contraction, excessive heat generation, metabolic acidosis, muscle breakdown, and life-threatening hyperkalemia.
- **PROOF:** Malignant hyperthermia (MH) hypermetabolic crisis (RYR1-mediated intracellular calcium release, ~75% mortality if untreated). ([source](https://en.wikipedia.org/wiki/Malignant_hyperthermia))

### `SURG-002` — anesthesiology
- **DON'T:** NEVER withhold dantrolene and rapid cooling once malignant hyperthermia (muscle rigidity, fever, tachycardia) develops under anesthesia.
- **WHEN (Context/Regime):** Intraoperative onset of muscle rigidity, fever, and tachycardia following exposure to volatile anesthetic agents or succinylcholine.
- **WHY IT BREAKS:** Unchecked intracellular calcium release sustains hypermetabolic muscle contraction, hyperthermia, metabolic acidosis, rhabdomyolysis, and high blood potassium, raising mortality from ~5% with prompt dantrolene and cooling to ~75% without treatment.
- **PROOF:** Lethal progression of untreated malignant hyperthermia (~75% mortality without proper treatment vs ~5% with dantrolene and rapid cooling). ([source](https://en.wikipedia.org/wiki/Malignant_hyperthermia))

### `SURG-003` — clinical_protocol_implementation
- **DON'T:** Do NOT assume strong clinical trial evidence alone will cause hospitals to adopt a surgical checklist into routine operating-room care.
- **WHEN (Context/Regime):** Deploying a proven clinical safety intervention like the WHO Surgical Safety Checklist across multiple hospitals or a state health system.
- **WHY IT BREAKS:** Demonstrated mortality reductions do not automatically translate into bedside compliance; without structured organizational meetings, a guided multi-week (8-week) implementation program, and continuous outcome monitoring, hospitals fail to embed the protocol into routine care.
- **PROOF:** Dr. Atul Gawande describing the South Carolina Hospital Association rollout of the WHO checklist, explaining that evidence alone doesn't drive adoption and requiring statewide infection/death monitoring, organizational kickoff meetings, and a structured 8-week implementation program. ([source](https://www.youtube.com/watch?v=CGwOMM896Po))

### `SURG-004` — critical_care_and_emergency_medicine
- **DON'T:** DO NOT rely solely on intravenous fluid replacement to correct hypotension once sepsis enters septic shock.
- **WHEN (Context/Regime):** In sepsis complicated by persistent low blood pressure that fails to improve after fluid replacement.
- **WHY IT BREAKS:** Septic shock is characterized by circulatory hypotension unresponsive to fluid replacement alone, requiring vasoactive medications to raise blood pressure and restore organ perfusion.
- **PROOF:** Fluid-refractory hypotension defining septic shock. ([source](https://en.wikipedia.org/wiki/Sepsis))

### `SURG-005` — emergency_and_vascular_medicine
- **DON'T:** DO NOT treat pulmonary embolism with low-molecular-weight heparin in patients with renal failure or a high risk of bleeding.
- **WHEN (Context/Regime):** Selecting anticoagulation for confirmed or suspected pulmonary embolism in patients with concurrent renal failure or high bleeding risk.
- **WHY IT BREAKS:** Low-molecular-weight heparin is unsafe and not recommended in renal failure or high-bleeding-risk states, requiring alternative safe anticoagulants or mechanical protection such as a temporary vena cava filter when blood thinners are inappropriate.
- **PROOF:** Low-molecular-weight heparin (LMWH) contraindication in pulmonary embolism (PE) with renal failure or high bleeding risk. ([source](https://en.wikipedia.org/wiki/Pulmonary_embolism))

### `SURG-006` — emergency_thoracic_medicine
- **DON'T:** NEVER delay emergency reversal or expect spontaneous resolution in a pneumothorax exhibiting progressive hypoxia and falling blood pressure.
- **WHEN (Context/Regime):** Sudden sharp unilateral chest pain and dyspnea evolving into steadily worsening oxygen shortage and hypotension (tension pneumothorax physiology).
- **WHY IT BREAKS:** Damaged pleural or lung tissue forms a one-way valve that traps air and drives pleural pressure above surrounding levels, progressively collapsing cardiopulmonary function into fatal obstructive shock unless reversed.
- **PROOF:** Tension pneumothorax progressing to fatal obstructive shock. ([source](https://en.wikipedia.org/wiki/Pneumothorax))

### `SURG-007` — hematology_and_vascular_medicine
- **DON'T:** NEVER continue administering any form of heparin when a patient develops falling platelet counts or new/worsening thrombosis on heparin therapy.
- **WHEN (Context/Regime):** In any patient receiving any form of heparin who exhibits thrombocytopenia or new/worsening blood clots.
- **WHY IT BREAKS:** Heparin triggers abnormal antibodies that activate platelets, causing them to release microparticles that activate thrombin and paradoxically drive severe intravascular thrombosis despite falling platelet counts.
- **PROOF:** Heparin-induced thrombocytopenia and thrombosis (HITT). ([source](https://en.wikipedia.org/wiki/Heparin-induced_thrombocytopenia))

### `SURG-008` — hematology_and_vascular_medicine
- **DON'T:** DO NOT merely stop heparin without initiating a non-platelet-depleting alternative anticoagulant (danaparoid, fondaparinux, argatroban, or bivalirudin) in suspected or confirmed HIT.
- **WHEN (Context/Regime):** Managing heparin-induced thrombocytopenia (HIT) immediately after discontinuing heparin.
- **WHY IT BREAKS:** Antibody-mediated platelet activation and microparticle-driven thrombin generation maintain a high thrombotic risk after heparin cessation; the patient requires both thrombosis protection and an agent that will not reduce platelet counts further.
- **PROOF:** Progressive thrombosis in heparin-induced thrombocytopenia and thrombosis (HITT) when heparin is withdrawn without alternative anticoagulation. ([source](https://en.wikipedia.org/wiki/Heparin-induced_thrombocytopenia))

### `SURG-009` — hyperbaric_and_vascular_medicine
- **DON'T:** DO NOT assume pulmonary alveolar capillaries will trap gas bubbles introduced into the lungs during pulmonary barotrauma or lung over-expansion injury.
- **WHEN (Context/Regime):** Following lung over-expansion injury or pulmonary barotrauma (such as during diving ascent) where gas enters the pulmonary venous system.
- **WHY IT BREAKS:** Unlike systemic venous inert gas bubbles that lodge harmlessly in lung capillaries, gas entering the pulmonary venous system bypasses alveolar capillary filtration and enters the systemic arterial circulation directly, creating a high risk of arterial embolism.
- **PROOF:** Arterial gas embolism (AGE) secondary to pulmonary barotrauma in divers. ([source](https://en.wikipedia.org/wiki/Air_embolism))

### `SURG-010` — hyperbaric_and_vascular_medicine
- **DON'T:** NEVER dismiss systemic venous decompression gas bubbles as self-limiting in an individual with a patent foramen ovale (PFO).
- **WHEN (Context/Regime):** During decompression when inert gas bubbles form in the systemic venous circulation of a patient with a patent foramen ovale.
- **WHY IT BREAKS:** Venous bubbles normally filtered by pulmonary capillaries shunt through the patent foramen ovale into the systemic arterial circulation, lodging in cerebral vessels (causing embolic stroke) or coronary capillaries (causing myocardial ischaemia).
- **PROOF:** Paradoxical arterial gas embolism causing embolic stroke or myocardial ischaemia across a patent foramen ovale. ([source](https://en.wikipedia.org/wiki/Air_embolism))

### `SURG-011` — oncology_medication_safety
- **DON'T:** NEVER administer vincristine intrathecally; deliver strictly via the intravenous route.
- **WHEN (Context/Regime):** Chemotherapy administration for acute lymphocytic leukemia, acute myeloid leukemia, Hodgkin lymphoma, neuroblastoma, or small cell lung cancer, especially alongside intrathecal regimens.
- **WHY IT BREAKS:** Vincristine (leurocristine) is a mitotic-inhibiting vinca alkaloid formulated exclusively for intravenous infusion; accidental intrathecal injection into the cerebrospinal fluid causes lethal central neurotoxicity and kills the patient.
- **PROOF:** Fatal intrathecal vincristine administration (lethal vinca alkaloid route error). ([source](https://en.wikipedia.org/wiki/Vincristine))

### `SURG-012` — oncology_pharmacology
- **DON'T:** DO NOT administer vincristine during pregnancy without accounting for teratogenic fetal harm.
- **WHEN (Context/Regime):** Systemic intravenous vincristine therapy in pregnant patients with hematologic malignancies or solid tumors.
- **WHY IT BREAKS:** Vincristine arrests proper cell division, disrupting rapidly dividing fetal tissues and risking severe birth defects.
- **PROOF:** Vincristine-associated birth defects from mitotic inhibition during gestation. ([source](https://en.wikipedia.org/wiki/Vincristine))

### `SURG-013` — operative_safety
- **DON'T:** NEVER close a surgical incision or conclude an invasive procedure without completing formal surgical counts covering swabs, gauze sponges, needles, whole instruments, and intact instrument fragments—augmented by team communication and supplementary detection when indicated.
- **WHEN (Context/Regime):** Closure of any surgical cavity or invasive operative field involving countable sponges, swabs, needles, medical devices, or multi-part instruments.
- **WHY IT BREAKS:** Failure to account for both whole items and broken instrument fragments leaves foreign bodies inside tissues, causing postoperative infection, chronic pain, organ damage, and reoperation.
- **PROOF:** Retained Surgical Item (RSI) / Unintentionally Retained Foreign Object (URFO) surgical never event. ([source](https://en.wikipedia.org/wiki/Retained_surgical_items))

### `SURG-014` — orthopedic_and_trauma_surgery
- **DON'T:** NEVER delay surgical fasciotomy (opening the compartment) beyond six hours when acute compartment syndrome is present.
- **WHEN (Context/Regime):** Acute compartment syndrome following bone fracture (including 1–10% of tibial shaft fractures), crush injury, or post-ischemic reperfusion, with intracompartmental pressure elevated above the normal 12–18 mmHg.
- **WHY IT BREAKS:** Elevated intracompartmental pressure compromises capillary blood flow and tissue perfusion; exceeding six hours without surgical decompression causes irreversible muscle death, permanent nerve damage, Volkmann's contracture, and potential limb loss.
- **PROOF:** Volkmann's contracture, irreversible muscle/nerve necrosis, and limb loss from delayed decompression of acute compartment syndrome (>6 hours). ([source](https://en.wikipedia.org/wiki/Compartment_syndrome))

### `SURG-015` — surgical_asepsis
- **DON'T:** NEVER reuse reusable surgical instruments or medical devices on another patient without full sterile processing reprocessing prior to reuse.
- **WHEN (Context/Regime):** Turnover between surgical or invasive procedures using reusable instruments that contact incised skin or subcutaneous tissue.
- **WHY IT BREAKS:** Bacteria adhering to inadequately reprocessed instruments directly infiltrate open surgical incisions, seeding superficial incisional or deeper surgical site infections during or after the procedure.
- **PROOF:** Instrument-borne Surgical Site Infection (SSI), where superficial incisional SSIs constitute >50% of reported cases. ([source](https://en.wikipedia.org/wiki/Surgical_site_infection))

### `SURG-016` — surgical_safety_checklists
- **DON'T:** Do NOT rely on surgical teams' unaided memory instead of executing a standardized pre-surgical verification checklist in the operating room.
- **WHEN (Context/Regime):** Conducting surgical procedures in hospital operating rooms (or ICU central-line procedures).
- **WHY IT BREAKS:** Without a mandatory, standardized ~19-item, 2-minute checklist, routine critical safety steps are omitted under clinical complexity, causing substantially higher preventable surgical complications and patient mortality.
- **PROOF:** Dr. Atul Gawande (AHA Leadership Summit interview on the WHO Surgical Safety Checklist), citing a 19-item, 2-minute checklist cutting complications and deaths by over one-third in 8 hospitals, cutting death rates 47% in the Netherlands, and cutting death rates 18% across 74 VA hospitals vs. controls. ([source](https://www.youtube.com/watch?v=CGwOMM896Po))

### `SURG-017` — transfusion_medicine
- **DON'T:** NEVER transfuse ABO-incompatible donor red blood cells—most critically type A donor blood into a type O recipient—even in volumes of only a few milliliters.
- **WHEN (Context/Regime):** During blood transfusion in a recipient carrying anti-donor ABO antibodies (especially a type O recipient), within the first 24 hours of exposure.
- **WHY IT BREAKS:** Host antibodies rapidly bind and destroy donor red blood cells upon contact, triggering a life-threatening acute hemolytic reaction from as little as a few milliliters of incompatible blood.
- **PROOF:** Acute hemolytic transfusion reaction (AHTR), presenting within 24 hours with maximum severity in type A-to-type O incompatibility. ([source](https://en.wikipedia.org/wiki/Acute_hemolytic_transfusion_reaction))

## Tier A — Repeated Empirical Failure Modes & Postmortems (9)

### `SURG-018` — airway_and_critical_care
- **DON'T:** DO NOT leave enteral tube feeding or oral intake unprotected in patients with decreased consciousness, dysphagia, alcoholism, or poor oral health.
- **WHEN (Context/Regime):** Patients with impaired consciousness, swallowing disorders, alcoholism, poor oral hygiene, or active tube feeding, particularly in elderly or nursing-home populations.
- **WHY IT BREAKS:** Impaired airway protection permits large-volume entry of oral bacteria or acidic stomach contents into the lower respiratory tract, rapidly progressing to pneumonia, lung abscess, empyema, parapneumonic effusion, or ARDS.
- **PROOF:** Aspiration pneumonia complicated by lung abscess, empyema, parapneumonic effusion, and acute respiratory distress syndrome (ARDS). ([source](https://en.wikipedia.org/wiki/Aspiration_pneumonia))

### `SURG-019` — anesthesiology
- **DON'T:** DO NOT administer complete neuromuscular blockade (muscle paralysis) when avoidable in high-risk general anesthesia cases without ensuring adequate anesthetic agent delivery.
- **WHEN (Context/Regime):** During general anesthesia in high-risk surgeries or patients (cardiac surgery, trauma/emergency, Caesarean section, reduced cardiovascular reserve, substance use history, or prior intraoperative awareness).
- **WHY IT BREAKS:** Complete paralysis immobilizes the patient and masks motor signs of consciousness while inadequate anesthetic delivery leaves the patient awake and feeling surgical pain, resulting in explicit recall and severe post-traumatic stress disorder.
- **PROOF:** Accidental awareness during general anesthesia (AAGA) with explicit recall leading to post-traumatic stress disorder (0.1–0.2% incidence). ([source](https://en.wikipedia.org/wiki/Anesthesia_awareness))

### `SURG-020` — anesthesiology
- **DON'T:** DO NOT use routine anesthetic delivery without heightened dosing vigilance and pre-medication strategies in patients with substance use history, prior awareness, or restricted cardiovascular reserve during high-risk procedures.
- **WHEN (Context/Regime):** Administering general anesthesia (especially intravenous anesthetics) during cardiac surgery, trauma/emergency, or Caesarean section, or in patients with reduced cardiovascular reserve, substance use history, or prior awareness.
- **WHY IT BREAKS:** Delivery of inadequate anesthetic agents relative to the patient's physiological requirements—whether from heightened tolerance, technical/mechanical errors, or constrained dosing in low cardiovascular reserve—permits intraoperative consciousness and explicit recall.
- **PROOF:** Intraoperative awareness with explicit recall driven by anesthetic, surgical, and patient-specific risk factors in AAGA. ([source](https://en.wikipedia.org/wiki/Anesthesia_awareness))

### `SURG-021` — emergency_and_vascular_medicine
- **DON'T:** DO NOT discontinue anticoagulant therapy earlier than three months following a pulmonary embolism.
- **WHEN (Context/Regime):** Outpatient or inpatient maintenance anticoagulation (heparin, warfarin, or DOACs) after acute pulmonary embolism.
- **WHY IT BREAKS:** Anticoagulants are recommended for at least three months to prevent recurrent deep vein thrombosis and pulmonary arterial embolization leading to obstructive shock and sudden death.
- **PROOF:** Minimum three-month anticoagulation standard for venous thromboembolism (VTE) / pulmonary embolism (PE). ([source](https://en.wikipedia.org/wiki/Pulmonary_embolism))

### `SURG-022` — orthopedic_and_trauma_surgery
- **DON'T:** DO NOT discontinue surveillance for acute compartment syndrome once blood flow is restored to a previously ischemic limb.
- **WHEN (Context/Regime):** Immediately after arterial or collateral blood flow returns to a limb following a period of poor circulation.
- **WHY IT BREAKS:** Reperfusion after poor circulation drives acute pressure elevation within the closed fascial compartment above 12–18 mmHg, compromising local perfusion and causing secondary muscle and nerve death unless urgently decompressed.
- **PROOF:** Reperfusion-induced acute compartment syndrome (ACS) following restoration of circulation after poor perfusion. ([source](https://en.wikipedia.org/wiki/Compartment_syndrome))

### `SURG-023` — surgical_safety_operations
- **DON'T:** Do not deploy a surgical safety checklist across a hospital or surgical system without executive CEO-level sponsorship and a joint leadership triad of surgeon, anesthesiologist, and nurse leaders.
- **WHEN (Context/Regime):** Implementing a surgical checklist across a surgical system performing 3,000 to 30,000 operations per year.
- **WHY IT BREAKS:** Checklists depend on cross-role pre-case planning (e.g., verifying blood readiness at the start of the day), humility, and procedural discipline; without CEO-level authority clearing institutional hurdles and teaching surgeons, anesthesiologists, and nurses together with ongoing auditing, cultural resistance blocks adoption and forfeits reductions in mandatory nursing overtime and nurse turnover.
- **PROOF:** Atul Gawande, "The Power of Checklists (Part 2)" (AHA Health Forum Leadership Summit), citing Kaiser system adoption outcomes. ([source](https://www.youtube.com/watch?v=CGwOMM896Po))

### `SURG-024` — surgical_systems_safety
- **DON'T:** DO NOT bypass or omit pre- and post-procedure WHO Surgical Safety Checklist execution to accommodate local customs or surgical staff reluctance.
- **WHEN (Context/Regime):** Before and after surgical procedures in any operating room, including low- and middle-income settings or teams with entrenched local habits.
- **WHY IT BREAKS:** Skipping structured team verification forfeits up to a one-third reduction in surgical deaths and complications, directly increasing preventable surgical site infections and retained surgical instruments.
- **PROOF:** WHO Surgical Safety Checklist mortality and complication reduction (up to one-third reduction across studied centers). ([source](https://en.wikipedia.org/wiki/WHO_Surgical_Safety_Checklist))

### `SURG-025` — trauma_emergency_medicine
- **DON'T:** NEVER use a makeshift or improvised tourniquet (such as a stick and cloth) as the primary hemorrhage control intervention for life-threatening limb bleeding when a commercially manufactured tourniquet is available.
- **WHEN (Context/Regime):** Emergency or prehospital management of life-threatening extremity hemorrhage where commercial tourniquets can be deployed.
- **WHY IT BREAKS:** Makeshift stick-and-cloth tourniquets are empirically less effective at occluding arterial blood flow than commercial professional devices and inflict preventable soft tissue damage and nerve damage.
- **PROOF:** Improvised tourniquet ineffectiveness and iatrogenic soft-tissue and nerve damage under first-aid hemorrhage guidelines. ([source](https://en.wikipedia.org/wiki/Tourniquet))

### `SURG-026` — vascular_access_critical_care
- **DON'T:** DO NOT infuse peripheral-vein-damaging medications/fluids or attempt large-volume resuscitation via a small peripheral vein when central venous catheter (CVC or PICC) access is indicated.
- **WHEN (Context/Regime):** Critically ill patients or patients needing prolonged IV therapy, irritant/vesicant infusions, large-volume fluid/blood resuscitation, central venous pressure measurement, or central venous oxygen saturation sampling.
- **WHY IT BREAKS:** Small peripheral veins suffer direct chemical/physical harm from high-risk infusions and lack the caliber and central flow needed for large-volume resuscitation or accurate central venous pressure and central venous oxygen saturation measurement, necessitating 15–30 cm central catheters (internal jugular, subclavian, axillary, femoral, or PICC).
- **PROOF:** Peripheral vascular injury and resuscitation/monitoring failure requiring 15–30 cm central venous catheters in central veins. ([source](https://en.wikipedia.org/wiki/Central_venous_catheter))

## Tier B — Behavioral, Cognitive & Social Failure Mechanics (13)

### `SURG-027` — anesthesiology
- **DON'T:** DO NOT rely on bispectral index (BIS) monitoring as proven protection against accidental awareness during general anesthesia.
- **WHEN (Context/Regime):** Monitoring anesthetic depth intraoperatively with a BIS monitor in patients at risk for AAGA.
- **WHY IT BREAKS:** Although BIS or end-tidal anesthetic concentration (ETAC) monitoring may aid depth tracking, clinical trials have not yet demonstrated a decreased incidence of AAGA with BIS monitoring, creating false reassurance if inadequate anesthetic delivery goes uncorrected.
- **PROOF:** Clinical trial failure of bispectral index (BIS) monitoring to demonstrate a reduced incidence of accidental awareness during general anesthesia (AAGA). ([source](https://en.wikipedia.org/wiki/Anesthesia_awareness))

### `SURG-028` — anesthesiology
- **DON'T:** DO NOT assume normal baseline neuromuscular function rules out malignant hyperthermia susceptibility prior to anesthetic exposure.
- **WHEN (Context/Regime):** Preoperative screening of asymptomatic patients, especially those with a family history of MH or inherited muscle disorders such as central core disease.
- **WHY IT BREAKS:** Most MH-susceptible individuals remain clinically unaffected until exposed to triggering volatile anesthetics or succinylcholine, requiring proactive avoidance and family genetic or muscle biopsy screening rather than relying on baseline clinical appearance.
- **PROOF:** Latent malignant hyperthermia (MH) susceptibility unmasked during general anesthesia (1 in 5,000 to 50,000 anesthetic gas exposures). ([source](https://en.wikipedia.org/wiki/Malignant_hyperthermia))

### `SURG-029` — clinical_diagnostics
- **DON'T:** DO NOT interpret the lay or clinical phrase "collapsed lung" as uniquely denoting pneumothorax when triaging respiratory symptoms.
- **WHEN (Context/Regime):** Patient history intake or bedside handoff where a "collapsed lung" is reported without distinguishing pleural air from parenchymal collapse.
- **WHY IT BREAKS:** "Collapsed lung" refers both to pneumothorax (air in the pleural space between lung and chest wall, capable of tension shock) and to atelectasis; conflating the two leads to wrong diagnostic assumptions and mistargeted interventions.
- **PROOF:** Terminological ambiguity of "collapsed lung" encompassing both pneumothorax and atelectasis. ([source](https://en.wikipedia.org/wiki/Pneumothorax))

### `SURG-030` — clinical_epidemiology
- **DON'T:** DO NOT exclude a hospital-acquired (nosocomial) infection classification simply because the isolated microorganism originated from the patient's own skin microbiota.
- **WHEN (Context/Regime):** Post-admission infection following surgery or invasive procedures that breach the skin barrier or compromise host immunity.
- **WHY IT BREAKS:** Surgical incisions and invasive healthcare procedures compromise the protective skin barrier and immune defenses, turning commensal skin flora into opportunistic pathogens; because the infection develops in the healthcare setting, it remains nosocomial despite endogenous origin.
- **PROOF:** Endogenous opportunistic nosocomial infection following surgical or procedural skin-barrier breach. ([source](https://en.wikipedia.org/wiki/Hospital-acquired_infection))

### `SURG-031` — critical_care_and_emergency_medicine
- **DON'T:** DO NOT rule out sepsis based on normal/low body temperature or the absence of site-specific infection symptoms in infants, elderly, or immunocompromised patients.
- **WHEN (Context/Regime):** Evaluating very young, elderly, or immunocompromised patients (e.g., cancer or diabetes) for suspected infection or acute deterioration.
- **WHY IT BREAKS:** These populations frequently exhibit normal or low body temperature instead of fever and lack localized symptoms (such as cough or dysuria), allowing dysregulated host immune injury and organ hypoperfusion to progress unrecognized into septic shock.
- **PROOF:** Afebrile/hypothermic and non-focal occult sepsis presentation in very young, elderly, and immunocompromised hosts. ([source](https://en.wikipedia.org/wiki/Sepsis))

### `SURG-032` — critical_care_and_emergency_medicine
- **DON'T:** DO NOT require blood infection (bacteremia) or an identified pathogen to establish a clinical diagnosis of sepsis.
- **WHEN (Context/Regime):** Diagnostic workup of suspected sepsis with organ dysfunction, elevated lactate, low urine output, or qSOFA >= 2 (increased breathing rate, altered consciousness, low blood pressure).
- **WHY IT BREAKS:** An infectious pathogen is identified in only 60–70% of sepsis cases and blood infection is not required for diagnosis; waiting for positive blood cultures delays recognition of life-threatening dysregulated tissue and organ injury.
- **PROOF:** Culture-negative sepsis diagnostic trap (30–40% of sepsis cases yield no identified infectious pathogen). ([source](https://en.wikipedia.org/wiki/Sepsis))

### `SURG-033` — diagnostic_medicine
- **DON'T:** DO NOT rely on chest X-ray and sputum culture alone without presenting aspiration risk history to rule out aspiration pneumonia.
- **WHEN (Context/Regime):** Workup of hospitalized pneumonia patients—especially older adults and nursing-home residents—whose imaging and sputum cultures resemble non-aspiration pneumonia.
- **WHY IT BREAKS:** Aspiration pneumonia is difficult to differentiate from other pneumonias on clinical and radiographic grounds alone despite causing roughly 10% of hospitalized pneumonia cases; omitting history of swallowing dysfunction or consciousness impairment misses the diagnosis.
- **PROOF:** Diagnostic mimicry of aspiration pneumonia (~10% of hospitalized pneumonia cases). ([source](https://en.wikipedia.org/wiki/Aspiration_pneumonia))

### `SURG-034` — emergency_and_vascular_medicine
- **DON'T:** DO NOT use a D-dimer blood test to rule out pulmonary embolism when clinical pretest risk is not low.
- **WHEN (Context/Regime):** Evaluating suspected pulmonary embolism in patients with elevated risk (e.g., cancer, recent surgery, trauma/bone fracture, prolonged immobilization, >4h travel, stroke, estrogen therapy, pregnancy, or obesity).
- **WHY IT BREAKS:** D-dimer is only valid to rule out PE when clinical risk is low; non-low-risk patients require definitive imaging (CT pulmonary angiography, lung ventilation/perfusion scan, or leg ultrasound) to avoid missing an obstructive clot that can cause shock and sudden death.
- **PROOF:** Missed pulmonary embolism (PE) from inappropriate D-dimer rule-out outside low-risk stratification. ([source](https://en.wikipedia.org/wiki/Pulmonary_embolism))

### `SURG-035` — emergency_diagnostics
- **DON'T:** DO NOT rule out bilateral pneumothorax solely because pneumothorax classically presents with one-sided chest pain.
- **WHEN (Context/Regime):** Severe unexplained hypoxia or hemodynamic instability where unilateral pain or asymmetrical exam cues focus attention on a single hemithorax.
- **WHY IT BREAKS:** Although pneumothorax typically produces sharp one-sided chest pain, both pleural spaces can rarely be affected simultaneously; anchoring on unilaterality delays recognition of contralateral lung collapse.
- **PROOF:** Simultaneous bilateral pneumothorax presentation. ([source](https://en.wikipedia.org/wiki/Pneumothorax))

### `SURG-036` — infection_control
- **DON'T:** DO NOT assume an infection is non-nosocomial solely because it occurred in an outpatient clinic, nursing home, rehabilitation facility, or diagnostic laboratory—or without documented evidence it was present at admission.
- **WHEN (Context/Regime):** Diagnostic attribution of infections emerging after entry into hospitals, nursing homes, rehabilitation centers, outpatient clinics, or diagnostic laboratories.
- **WHY IT BREAKS:** Nosocomial/healthcare-associated criteria apply whenever evidence is lacking that the infection existed upon entry; contaminated staff, equipment, bed linens, or air droplets transmit pathogens across all clinical facility types.
- **PROOF:** Healthcare-associated infection (HAI) / nosocomial attribution criterion across inpatient and outpatient clinical environments. ([source](https://en.wikipedia.org/wiki/Hospital-acquired_infection))

### `SURG-037` — orthopedic_and_trauma_surgery
- **DON'T:** DO NOT wait for a definitive laboratory or specific diagnostic test to diagnose acute compartment syndrome when classic clinical signs are present.
- **WHEN (Context/Regime):** Evaluating a limb after fracture (up to 75% of ACS cases), crush injury, or restored circulation presenting with severe pain out of proportion to injury, pain on passive muscle stretching, numbness, pallor, or decreased movement.
- **WHY IT BREAKS:** ACS is a clinical diagnosis rather than a test-defined condition (intracompartmental pressure measurement above 12–18 mmHg is supportive only); waiting for a specific confirmatory test wastes the critical 6-hour surgical window before permanent neuromuscular necrosis occurs.
- **PROOF:** Diagnostic delay trap in acute compartment syndrome (ACS) leading to Volkmann's contracture. ([source](https://en.wikipedia.org/wiki/Compartment_syndrome))

### `SURG-038` — pulmonary_critical_care
- **DON'T:** DO NOT routinely initiate broad-spectrum aspiration antibiotics (such as clindamycin, meropenem, ampicillin/sulbactam, or moxifloxacin) when lung injury is isolated chemical pneumonitis rather than bacterial infection.
- **WHEN (Context/Regime):** Acute post-aspiration lung inflammation caused by acidic, non-infectious gastric contents without evidence of bacterial pneumonia.
- **WHY IT BREAKS:** Pure chemical pneumonitis is driven by sterile acid-mediated inflammation of lung parenchyma rather than bacterial proliferation; antibiotics are not typically required and are misapplied when clinical overlap masks non-infectious etiology.
- **PROOF:** Acid-induced non-infectious chemical pneumonitis subtype of aspiration lung injury. ([source](https://en.wikipedia.org/wiki/Aspiration_pneumonia))

### `SURG-039` — surgical_infectious_disease
- **DON'T:** DO NOT rule out a Surgical Site Infection (SSI) merely because wound symptoms appear after day 30 postoperatively when an implant was placed.
- **WHEN (Context/Regime):** Postoperative surgical site evaluation between day 31 and day 90 following any procedure involving an implanted device.
- **WHY IT BREAKS:** Standard non-implant SSI surveillance ends at 30 days, but implant-involved procedures extend the SSI window to 90 days; applying the 30-day cutoff to implant cases misclassifies late surgical contamination as unrelated to the operation.
- **PROOF:** SSI diagnostic time-window rule (30-day standard threshold vs. 90-day implant threshold) in surgical infection surveillance. ([source](https://en.wikipedia.org/wiki/Surgical_site_infection))
