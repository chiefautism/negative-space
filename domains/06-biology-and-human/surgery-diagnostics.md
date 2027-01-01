# Surgery, Anesthesia & Diagnostics (`220` walls · `2` code-provable [0.9%] · `218` informal-only · `31` Diamond S3)

> Wrong-site surgery, intrathecal vincristine, malignant hyperthermia & sepsis  
> Pillar: [Biology, Medicine & Human Dynamics](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (176)

### `SURG-257` — radiotherapy_treatment_planning (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER allow treatment planning geometry engines to silently accept self-intersecting or overlapping shielding-block polygon contours instead of rejecting non-simple polygons.
- **WHEN:** When implementing or validating 2D/3D radiation therapy treatment planning software (TPS) digitizing custom shielding blocks for dose and monitor-unit calculation.
- **WHY:** Physicists bypassing a hard limit on total block count entered multiple shielding blocks as a single crossed "double-loop" contour; the TPS polygon algorithm misinterpreted the intersecting boundaries, corrupted effective field area and scatter integration, and output drastically inflated monitor units (beam-on times).
- **PROOF:** IAEA Investigation of an Accidental Exposure of Radiotherapy Patients in Panama (2000-2001): Multidata Systems International RTP/2 v2.1.1 accepted overlapping "double-loop" shielding-block contours on Theratron 780-C Co-60 treatments, delivering 20% to 100% overprescribed doses to 28 cancer patients with multiple fatalities. ([source](https://www-pub.iaea.org/MTCD/Publications/PDF/Pub1114_scr.pdf))

### `SURG-051` — defense_expert_consent_cross_exam (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT call a defense expert witness in an oral-surgery trial assuming they are insulated from proving the plaintiff's qualitative informed-consent disclosure standard.
- **WHEN:** Litigating an oral-surgery informed-consent claim where plaintiff rested without an affirmative consent expert and the defense puts its own clinical expert on the stand.
- **WHY:** Plaintiff's counsel can cross-examine the defense's retained expert on what qualitative risk information should have been disclosed prior to surgery, supplying the very expert testimony needed to sustain the plaintiff's informed-consent verdict.
- **PROOF:** Carrasquillo v. Rothschild (1981-09-02): During defendants' case-in-chief, plaintiff's counsel questioned defendants' own retained expert about the qualitative information required prior to surgical extraction of an impacted molar, satisfying any expert-testimony requirement over defense objection. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SURG-143` — anaphylaxis_contrast_shock (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rule out anaphylactic shock or withhold epinephrine solely because a hypotensive patient has no skin rash, particularly after IV contrast.
- **WHEN:** When a patient develops acute, unexplained hypotension approximately one hour after receiving intravenous contrast for a CT scan.
- **WHY:** Approximately 10–15% of anaphylaxis cases present without a rash; focusing only on chest/abdominal ultrasound and running norepinephrine misses the anaphylactic etiology, leaving the patient refractory until epinephrine reverses the distributive collapse.
- **PROOF:** Amal Mattu (Hippo EM, '5 Common Errors in Shock') recounted an ED patient who became hypotensive roughly one hour after a CT scan with contrast without any rash, failed ultrasound workup and norepinephrine, and recovered immediately after an EpiPen dose. ([source](https://www.youtube.com/watch?v=4U0K1qVcLlA))

### `SURG-147` — massive_pe_fluid_resuscitation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER give additional IV fluid boluses to a hypotensive patient with suspected massive pulmonary embolism or whose blood pressure drops after a 500 cc bolus.
- **WHEN:** When resuscitating a hypotensive patient with right ventricular strain from massive pulmonary embolism or worsening hypotension following an initial 500 cc fluid challenge.
- **WHY:** A 500 cc fluid bolus flows into the already distended right ventricle, pushing the interventricular septum further into the left ventricle, reducing LV cavity filling and cardiac output and driving blood pressure even lower.
- **PROOF:** Amal Mattu (Hippo EM, '5 Common Errors in Shock') demonstrated septal shift from right ventricular overload and warned that a blood pressure drop after a 500 cc bolus points to PE requiring immediate vasopressors instead of fluids. ([source](https://www.youtube.com/watch?v=4U0K1qVcLlA))

### `SURG-157` — cardiac_arrest_mechanical_cpr (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT deploy a mechanical CPR device expecting higher neurologically intact survival than high-quality manual chest compressions.
- **WHEN:** Deciding whether to apply a mechanical compression device during active cardiac arrest resuscitation.
- **WHY:** Three trials including a JAMA publication show mechanical CPR fails to improve neurologically intact hospital discharge over good manual CPR; its real operational advantage is eliminating the 7-person compressor queue and enabling rhythm checks, shocks, and transport during ongoing compressions.
- **PROOF:** EMCrit ('The New Intra-Arrest from SMACCgold') citing three trials including a JAMA study showing mechanical CPR devices do not increase hospital discharge or neurologically intact survival over good manual CPR. ([source](https://www.youtube.com/watch?v=jKNFAfC7tB8))

### `SURG-159` — cardiac_arrest_vasopressor_pharmacology (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT administer ACLS epinephrine monotherapy during cardiac arrest without adding vasopressin and corticosteroids (Solu-Medrol).
- **WHEN:** Choosing to administer vasopressor medications during ACLS cardiac arrest resuscitation rather than taking a drug-nihilist approach.
- **WHY:** Epinephrine supports coronary back-perfusion for ROSC but does not adequately preserve cerebral perfusion; two randomized controlled trials demonstrate higher neurologically intact survival when combining epinephrine with vasopressin (for cerebral perfusion) and synergistic steroids.
- **PROOF:** EMCrit ('The New Intra-Arrest from SMACCgold') citing two RCTs showing higher neurologically intact survival when adding vasopressin and Solu-Medrol to epinephrine, plus Dan Davis's San Diego physiological findings. ([source](https://www.youtube.com/watch?v=jKNFAfC7tB8))

### `SURG-164` — septic_shock_fluid_responsiveness (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT keep giving fluid boluses beyond 2 to 3 liters in septic shock simply because stroke-volume fluid-responsiveness testing shows a bump.
- **WHEN:** Managing presumed pneumonia-induced septic shock after 2 to 3 liters of fluid when the patient remains cold/clammy, altered, tachycardic, tachypneic, or has non-clearing lactate.
- **WHY:** A transient rise in stroke volume after a fluid bolus ignores where that fluid sits an hour later; chasing fluid responsiveness past 2 to 3 liters drives tissue edema and ICU fluid overload instead of restoring tone with first-line norepinephrine.
- **PROOF:** Dr. Chris Nixon (intensivist) on EM Cases Episode 83 ('5 Critical Care Controversies from SMACC Dublin'), analyzing a 75-year-old with lobar pneumonia and septic shock (HR 130, BP 100/40, SpO2 90%). ([source](https://www.youtube.com/watch?v=uDOsrjSExFY))

### `SURG-176` — hypoxemic_respiratory_failure_niv (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat severe hypoxemia alone (such as SpO2 74% in hypertensive acute pulmonary edema or COPD) as an indication for immediate RSI before trialing non-invasive ventilation to maximize saturation.
- **WHEN:** Managing an awake patient with acute pulmonary edema (with severe hypertension) or COPD exacerbation presenting with SpO2 in the 70s.
- **WHY:** Pushing RSI induction and paralytics at 74% SpO2 removes intrinsic respiratory drive and positive airway pressure when the patient has zero oxygen reserve, causing immediate peri-intubation cardiac arrest, whereas non-invasive ventilation frequently resolves the crisis without intubation or raises SpO2 to a safe threshold first.
- **PROOF:** Dr. Scott Weingart (Coda Change, 'Emergent Intubation Resequenced') explains that patients presenting at SpO2 74% with sky-high blood pressure and acute pulmonary edema or hypoxic COPD are now placed on NIV first, avoiding intubation entirely or intubating safely after saturation recovers. ([source](https://www.youtube.com/watch?v=yDfw95e2Qkc))

### `SURG-186` — preoperative_cardiac_risk_stratification (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER classify an asymptomatic patient with structural heart disease or reduced ejection fraction (such as dilated cardiomyopathy with EF 45%) as normal general-population risk based on the ACS Surgical Risk Calculator.
- **WHEN:** When performing preoperative risk stratification for elective noncardiac surgery on patients with known cardiomyopathy or prior systolic dysfunction.
- **WHY:** The ACS Surgical Risk Calculator defines congestive heart failure strictly as newly diagnosed CHF or active signs/symptoms within 30 days prior to surgery, scoring an asymptomatic patient with abnormal heart structure and EF 45% identically to a cardiac-healthy control.
- **PROOF:** Ben Lerman (Stanford Surgery, 'Heart failure and postoperative mortality in elective noncardiac surgery') contrasting his own asymptomatic dilated cardiomyopathy (age 27, EF 45%) against the ACS risk calculator definition. ([source](https://www.youtube.com/watch?v=cI1SyxA_Toc))

### `SURG-203` — obstetric_trauma_respiratory_assessment (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT reassure yourself or withhold ventilatory support when a pregnant trauma patient presents with a "normal" PaCO2 level.
- **WHEN:** When interpreting arterial blood gas results during the primary or secondary respiratory assessment of a pregnant trauma patient.
- **WHY:** Physiologic hyperventilation in pregnancy keeps baseline PaCO2 hypocapnic, so a PaCO2 reading in the non-pregnant normal range actually reflects hypoventilation, rising CO2 retention, and impending maternal respiratory failure that threatens both mother and fetus.
- **PROOF:** Dr. Atef Ahmed (No1doctor) S2 Ep15 ATLS trauma review warning that pregnant trauma patients should be hypocapnic and a normal PaCO2 signals impending respiratory failure. ([source](https://www.youtube.com/watch?v=zEWcNaKz5gg))

### `SURG-239` — iv_fluid_hyperkalemia_resuscitation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT withhold Lactated Ringer's in favor of 0.9% Normal Saline out of fear of LR's small potassium content in hyperkalemic patients.
- **WHEN:** When choosing an isotonic resuscitation crystalloid for a patient presenting with hyperkalemia or high risk for elevated potassium.
- **WHY:** 0.9% Normal Saline has an acidic pH and induces hyperchloremic non-anion-gap metabolic acidosis; excess extracellular H+ ions shift into cells in exchange for intracellular K+, driving serum potassium higher than balanced Lactated Ringer's.
- **PROOF:** Conan Liu, M.D. (Guide To IV Fluids) showing that Normal Saline's lower pH causes hyperchloremic acidosis and extracellular H+ exchange for intracellular K+, raising serum potassium more than Lactated Ringer's. ([source](https://www.youtube.com/watch?v=nAg3bdadiHk))

### `SURG-264` — medical_gas_delivery (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely solely on mechanical hypoxic-guard proportioning links (e.g., Link-25) without an independent continuous inspired FiO2 analyzer downstream in the breathing circuit.
- **WHEN:** Following hospital medical-gas pipeline maintenance, construction, or anesthesia workstation commissioning.
- **WHY:** Mechanical proportioning guards enforce flow-ratio limits assuming the O2 wall supply actually contains 100% oxygen; if a pipeline cross-connection swaps nitrous oxide into the oxygen outlet, the guard happily delivers a 100% hypoxic gas mixture at normal flow ratios, causing silent fatal hypoxia unless caught by an FiO2 sensor.
- **PROOF:** APSF & NIH anesthesia workstation safety literature: mechanical hypoxic guard systems (Link-25) enforce flow-ratio limits (~25% O2) but cannot detect upstream O2/N2O pipeline cross-connections, making continuous FiO2 monitoring with low-limit alarms mandatory to prevent fatal hypoxic brain injury. ([source](https://www.ncbi.nlm.nih.gov/books/NBK615871/))

### `SURG-285` — retained_surgical_items (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on a formally declared 'correct' manual sponge or instrument count as proof that no surgical item remains inside the body cavity.
- **WHEN:** Closing a surgical cavity after emergency procedures, unplanned intraoperative changes, shift handovers, or high-bleed operations.
- **WHY:** Manual counting breaks down precisely under cognitive load—rapid pack insertion during hemorrhage, shift changes mid-case, or undocumented additions—creating paired arithmetic or recording errors that cancel out and produce a false-reassuring 'correct' count. Treating that verbal declaration as closure clearance halts methodical wound exploration and prevents deploying adjunct radiofrequency/barcode tracking or intraoperative radiographs.
- **PROOF:** Atul Gawande et al. NEJM study (2003) and The Joint Commission Sentinel Event Alert Issue 51 (2013): Gawande's review found roughly 88% of retained sponge cases had a formally declared 'correct count' at closure, while Joint Commission data logged 772 retained foreign object events (2005-2012) resulting in 16 deaths and roughly 95% requiring extended hospitalization. ([source](https://www.ncbi.nlm.nih.gov/books/NBK143227/))

### `SURG-293` — just_culture_and_incident_reporting (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER impose outcome-based criminal or 'three-strikes' punitive sanctions on clinicians who transparently self-report non-reckless at-risk workarounds after an adverse event.
- **WHEN:** An investigation into a severe patient-harm event uncovers routine protocol drift (such as normalized ADC overrides) that the clinician truthfully disclosed to aid mitigation and root-cause analysis.
- **WHY:** Retributive deterrence assumes fear prevents slips, yet human errors lack conscious disregard of perceived risk; weaponizing candid disclosures into criminal evidence destroys Just Culture, hides normalized override traps on other units, and diverts clinician cognitive bandwidth from care toward self-protective cover-ups.
- **PROOF:** ISMP April 7, 2022 Special Issue Vol. 27 Issue 7 (State of Tennessee v. RaDonda Vaught, Case 2019-A-76, March 25, 2022 guilty verdict carrying 3–6 yrs felony neglect + 1–2 yrs negligent homicide): prosecutors repeatedly used Vaught's candid internal and Board of Nursing self-disclosures as admissions of guilt, prompting ISMP, ANA, AHA, ASHP, and IHI warnings that criminalizing human error drives reporting underground. ([source](https://www.ismp.org/sites/default/files/attachments/2022-04/20220407_0.pdf))

### `SURG-296` — emergency_diagnostic_decision_making (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER mandate an aggressive rule-out-aortic-dissection-before-anticoagulation policy for all undifferentiated emergency chest-pain patients based on 'rule out the worst-case killer first' heuristics.
- **WHEN:** A chest-pain patient presents with an acute coronary syndrome (ACS) pretest probability far exceeding aortic dissection (AD) and waiting for gated aortic imaging would delay empiric anticoagulation.
- **WHY:** Because AD and ACS have competing therapies (anticoagulation helps ACS but accelerates fatal rupture/tamponade in AD) and starkly asymmetric prevalence, delaying ACS treatment across low-suspicion chest-pain cohorts inflicts aggregate ischemic mortality exceeding the lives saved by catching rare atypical dissections.
- **PROOF:** McNutt RA, Abrams RI, Hasler S (AHRQ WebM&M, May 2005, 'Diagnosing Diagnostic Mistakes'): decision-threshold analysis assuming AD:ACS <= 1:250, 100% survival gain from immediate AD detection, and just a 1% increase in death/MI from delaying ACS anticoagulation demonstrates that a blanket AD-first delay kills or causes MI in 2–3 ACS patients for every 1 AD patient saved. ([source](https://psnet.ahrq.gov/web-mm/diagnosing-diagnostic-mistakes))

### `SURG-307` — emergency_surgical_airway (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on narrow-bore (<=2 mm ID) cannula cricothyroidotomy as the primary rescue over open surgical front-of-neck airway access in CICV
- **WHEN:** When executing Plan D emergency front-of-neck access during Can't Intubate, Can't Ventilate hypoxia in theatre, ICU, or ED
- **WHY:** Narrow-bore <=2 mm cannulae kink, fracture, detach from the hub, misplace extratracheally, and cause barotrauma during jet ventilation, whereas surgical cricothyroidotomy or tracheostomy enables immediate low-resistance ventilation and waveform capnography.
- **PROOF:** 2011 RCoA/DAS NAP4 Full Report (Chapters 6 & 13, pp. 45, 109–110): narrow-bore cannula cricothyroidotomy failed in 12 of 19 anaesthesia cases (63%), wide-bore failed in 3 of 7 (43%), and 6 of 8 needle attempts failed in ICU/ED (75%; 4/4 ED cannula attempts failed vs 6/6 surgical successes). ([source](https://www.nationalauditprojects.org.uk/downloads/NAP4%20Full%20Report.pdf))

### `SURG-311` — peri_arrest_capnography_interpretation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER attribute a completely flat capnograph trace to "cardiac arrest," "anaphylaxis," or "equipment fault" without immediately re-checking and removing the tracheal tube
- **WHEN:** When a newly intubated or peri-arrest patient undergoing CPR displays a zero/flat EtCO2 waveform and high inflation pressures
- **WHY:** Effective chest compressions during cardiac arrest still deliver pulmonary perfusion that generates an attenuated, visible—never flat—exhaled CO2 trace; blaming absent cardiac output or severe bronchospasm leaves esophageal placement or total ETT obstruction uncorrected until anoxic brain death.
- **PROOF:** 2011 RCoA/DAS NAP4 Full Report (Ch. 6 p. 45, Ch. 12 Case 4 p. 99): 9 unrecognized esophageal intubations caused 6 deaths and 1 persistent vegetative state; in Ch. 12 Case 4, a flat capnograph during CPR was dismissed as absent cardiac output and anaphylaxis for 20 minutes (SpO2 <70%), leaving the patient in a persistent vegetative state. ([source](https://www.nationalauditprojects.org.uk/downloads/NAP4%20Full%20Report.pdf))

### `SURG-319` — head_neck_obstructed_airway (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on inhalational induction to preserve spontaneous breathing in stridor/airway tumors or assume surgical evacuation of a neck hematoma restores normal laryngoscopy
- **WHEN:** When inducing anaesthesia in patients with stridor, obstructing laryngeal/pharyngeal tumors, or post-thyroidectomy/carotid neck hematomas
- **WHY:** Volatile deepening abolishes pharyngeal muscle tone, converting partial dynamic obstruction into complete collapse without rapid awakening, while post-operative neck hematomas impair venous/lymphatic drainage so severe laryngeal edema persists even after surgical wound decompression.
- **PROOF:** 2011 RCoA/DAS NAP4 Full Report (Ch. 18 pp. 148–151): across 72 head-and-neck airway events (17 deaths), inhalational induction caused complete loss of spontaneous ventilation in 11 patients and compromise in 12; re-operation for post-op neck bleeding repeatedly showed obliterated edematous glottic views despite wound opening. ([source](https://www.nationalauditprojects.org.uk/downloads/NAP4%20Full%20Report.pdf))

### `SURG-323` — mri_device_labeling_and_rf_heating (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume devices cleared under pre-2005 "MR safe" labels or 1.5 Tesla "MR Conditional" specs remain safe inside 3.0 Tesla scanners or leave non-MR infusion pumps functioning inside the fringe field.
- **WHEN:** When bringing legacy infusion pumps, patient monitors, ECG leads, or ASTM F2503-05 MR Conditional accessories into an MRI suite, especially after a 1.5T-to-3.0T scanner upgrade.
- **WHY:** Static magnetic fields can silently invert infusion-pump motor/valve behavior while displaying normal screens, 3T upgrades exceed 1.5T torque/translational limits, and conductive ECG/SpO2 leads or crossed-limb body loops induce full-thickness RF thermal burns.
- **PROOF:** VA NCPS MR Hazard Summary documents a PCA pump and an insulin pump reversing flow while showing normal displays inside an MR field, full-thickness burns from ECG/SpO2 loops and skin-to-skin contact, and hazardous 1997 "MR safe" vs ASTM F2503-05 1.5T-to-3T extrapolation. ([source](https://www.patientsafety.va.gov/docs/joe/mr_summary_haz_v2.docx))

### `SURG-327` — immunohematology_lab (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER resolve an inter-laboratory Group B versus Group AB discrepancy in a deceased organ donor by defaulting to Group B without molecular ABO genotyping.
- **WHEN:** When separate donor draw times yield discordant B vs AB results or weak 1+ forward anti-A agglutination with anti-A1 on reverse typing.
- **WHY:** Weak A subgroups such as AwB carry ABO glycosyltransferase substitutions that reduce A-antigen density below STAT serologic detection on some draws; allocating the donor as Group B to a Group B recipient risks ABO-incompatible rejection against cryptic A antigen.
- **PROOF:** A 2025 OPTN laboratory case report (PMC13158325) details a 58-year-old female organ donor typed as AB RhD+ in Lab 1 (1+ to 2+ anti-A, anti-A1) and B RhD+ across four draws in Lab 2; RT-PCR confirmed an AwB genotype/phenotype, requiring AB allocation (OPO discrepancy rate 0.04% over 3 years). ([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC13158325/))

### `SURG-088` — circular_anastomosis_donut_false_reassurance (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER accept complete tissue donuts and a visible Mylar-ring cut as proof of staple integrity after a high-force or silent circular stapler firing.
- **WHEN:** During laparoscopic sigmoidectomy after firing a circular stapler that required excessive handle force, failed to close the firing handle completely, or lacked audible feedback.
- **WHY:** The circular blade can still sever the Mylar ring and produce two intact tissue donuts even when incomplete handle stroke leaves staples only half-closed instead of proper B-shapes, creating a false-normal visual check that leaks on air-testing and forces open conversion.
- **PROOF:** FDA MAUDE 1219930-2008-00170: In a laparoscopic sigmoidectomy with excessive firing force, incomplete handle closure, and no audible feedback, Mylar-ring cut and donuts were complete, yet air-leak testing bubbled from half-closed non-B-shaped staples, forcing open conversion. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1002013))

### `SURG-153` — cardiac_arrest_ventilator_pressure_limit (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER place an arresting patient on a mechanical ventilator during chest compressions without raising the ventilator's peak pressure limit.
- **WHEN:** When connecting an intubated cardiac arrest patient to a mechanical ventilator during active CPR.
- **WHY:** Chest compressions spike airway pressures above standard ventilator peak pressure limits, preventing the machine from delivering breaths during the downstroke and recreating the upstroke-only ventilation defect that blocks venous return.
- **PROOF:** Scott Weingart (EMCrit, 'The New Intra-Arrest from SMACCgold') warned that failing to set peak pressure limits high on the ventilator during CPR prevents breath delivery during chest compressions. ([source](https://www.youtube.com/watch?v=jKNFAfC7tB8))

### `SURG-178` — bvm_pulse_oximeter_lag_trap (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT bag harder and faster with a BVM during peri-intubation apnea simply because the pulse oximeter stays stuck at ~80% after starting breaths.
- **WHEN:** Delivering BVM rescue breaths during peri-intubation apnea to a critically ill or low-cardiac-output patient whose SpO2 display has not yet risen.
- **WHY:** The pulse oximeter displays saturation from 30 seconds ago—and up to 2–3 minutes in the past during poor cardiac output—so escalating BVM rate and pressure in response to a flat reading exceeds esophageal sphincter opening pressure, causing gastric inflation, vomiting, and passive regurgitation/aspiration.
- **PROOF:** Dr. Scott Weingart (Coda Change, 'Emergent Intubation Resequenced') warns that pulse oximetry lags 30 seconds (and 2–3 minutes in low cardiac output), tempting clinicians' 'monkey brain' to over-bag and induce gastric insufflation and passive regurgitation. ([source](https://www.youtube.com/watch?v=yDfw95e2Qkc))

### `SURG-253` — icu_inotrope_hemodynamics (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT start dobutamine expecting it to elevate systemic arterial blood pressure, or treat a slight BP drop after starting it as cardiac output failure.
- **WHEN:** When managing hypotensive ICU patients needing blood pressure elevation or evaluating early hemodynamics after starting a weight-based dobutamine infusion.
- **WHY:** Dobutamine combines strong beta-1 cardiac stimulation with modest beta-2 smooth-muscle relaxation and negligible alpha-1 constriction; the resulting peripheral vasodilation lowers vascular resistance and can cause blood pressure to dip slightly even while cardiac output rises markedly.
- **PROOF:** MedCram - Medical Lectures Explained CLEARLY ("Vasopressors Explained Clearly...") explains that dobutamine strongly stimulates beta-1 receptors while adding modest beta-2 vasodilation and minimal alpha-1 constriction, warning that systemic blood pressure may actually go down slightly even as cardiac output increases tremendously. ([source](https://www.youtube.com/watch?v=zf28Rjbu3VM))

### `SURG-260` — laparoscopic_electrosurgery (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER pair a conductive metal laparoscopic cannula with a non-conductive plastic anchoring sleeve or fascial plug when activating monopolar electrosurgery.
- **WHEN:** When assembling trocar/cannula access ports for laparoscopic monopolar electrosurgical dissection.
- **WHY:** High-frequency AC from the active electrode couples capacitively across intact insulation into the surrounding metal cannula; when a plastic anchor insulates that metal sleeve from the abdominal wall, RF charge accumulates on the cannula and discharges at a single off-screen contact point on bowel, causing delayed perforation.
- **PROOF:** FDA / SAGES laparoscopic stray-energy findings: hybrid plastic-anchored metal trocars isolate capacitively coupled RF energy from the dispersive abdominal wall, producing off-screen thermal bowel necrosis that presents 4 to 10 days postoperatively as peritonitis and sepsis. ([source](https://www.laparoscopyhospital.com/v32.htm))

### `SURG-269` — cardiac_implantable_electronic_devices (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER leave high-voltage therapy pathways programmed as AX>B or perform prophylactic generator explant on post-2017 Medtronic glassed-feedthrough ICDs/CRT-Ds.
- **WHEN:** Managing or interrogating Medtronic ICDs and CRT-Ds manufactured after October 2017 with glassed feedthroughs
- **WHY:** Devices configured with AX>B high-voltage delivery pathways inappropriately trigger internal Short Circuit Protection (SCP) during defibrillation, delivering reduced-energy or zero-energy shocks during fatal arrhythmias; a persistent ~50% drop in RA/RV/LV pacing impedance precedes failure, while prophylactic explant adds unnecessary surgical mortality risk.
- **PROOF:** FDA Class I Recall (May 10, 2023 initiation): 348,616 U.S. devices (Cobalt, Crome, Claria/Amplia/Compia MRI, Viva, Brava, Visia AF, Evera, Primo, Mirro); 28 incidents and 22 injuries reported; FDA/Medtronic mandate B>AX reprogramming and monitoring for ~50% pacing impedance drops. ([source](https://www.fda.gov/medical-devices/medical-device-recalls-and-early-alerts/medtronic-recalls-implantable-cardioverter-defibrillators-icds-and-cardiac-resynchronization-therapy))

### `SURG-308` — transtracheal_jet_ventilation (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER connect a low-pressure anaesthesia circuit to a <=2 mm cannula cricothyroidotomy or fire a high-pressure Manujet without verified tracheal placement and egress
- **WHEN:** Immediately after placing a narrow-bore transtracheal cannula or airway exchange device during emergency airway rescue
- **WHY:** Poiseuille resistance across a <=2 mm lumen blocks low-pressure tidal ventilation causing hypoxic arrest, whereas high-pressure jet insufflation through a misplaced cannula or occluded upper airway dissects gas into tissue planes, causing bilateral tension pneumothoraces and obliterating neck landmarks.
- **PROOF:** 2011 RCoA/DAS NAP4 Full Report (Ch. 13 p. 109, Ch. 15 p. 123): connecting a low-pressure anaesthetic circuit to an IV cricothyroidotomy cannula precipitated cardiac arrest, while Manujet ventilation caused massive facial/neck surgical emphysema in 3 of 7 failed cannula rescues and bilateral tension pneumothoraces in Ch. 15 Case 1. ([source](https://www.nationalauditprojects.org.uk/downloads/NAP4%20Full%20Report.pdf))

### `SURG-309` — airway_exchange_catheter_barotrauma (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER advance an airway exchange catheter beyond 26 cm at the lips or deliver high-pressure jet ventilation through an AEC when expiratory egress is uncertain
- **WHEN:** When exchanging a tracheal tube or conducting a staged high-risk extubation over an airway exchange catheter (AEC)
- **WHY:** Inserting a stiff AEC past the carina into distal bronchi causes direct parenchymal perforation, and delivering high-pressure gas through a narrow lumen below an obstructed glottis traps volume without egress, causing explosive bilateral tension pneumothoraces.
- **PROOF:** 2010 Fatal Accident Inquiry 15 (Sheriff Linda M. Ruxton into death of Mr X / Gordon Ewing, NAP4 p. 6 & Ch. 12 pp. 100–101): failure to follow AEC depth/ventilation instructions caused right lung perforation and fatal barotrauma; NAP4 Ch. 12 also documented bilateral tension pneumothoraces after a single Manujet test breath via an AEC. ([source](https://www.nationalauditprojects.org.uk/downloads/NAP4%20Full%20Report.pdf))

### `SURG-310` — esophageal_intubation_capnography (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT accept 2–3 transient EtCO2 deflections, chest rise, breath sounds, or tube fogging as tracheal confirmation when sustained waveform capnography is absent
- **WHEN:** Immediately after tracheal intubation—especially if the ETT caught on laryngeal cartilage requiring rotation over a bougie or gastric fluid appears in the tube
- **WHY:** Gastric CO2 from bag-mask insufflation can yield 2–3 diminishing waveforms from an esophageal tube before flattening, and rotating a caught tube over a bougie can deflect it into the esophagus while anchoring on unreliable auscultation or misting delays tube removal.
- **PROOF:** 2024 UK Coroner Regulation 28 PFD Report 2024-0389 (Joseph Parker, Avon Coroner M.E. Voisin): after video laryngoscopy and rotating a caught ETT over a bougie at 9:37 AM, clinicians noted 2–3 EtCO2 traces plus chest movement, breath sounds, and fogging while discounting large-volume vomit from the tube; cardiac arrest at 9:41 AM caused fatal hypoxic encephalopathy (died 16 April 2022). ([source](https://www.judiciary.uk/prevention-of-future-death-reports/joseph-parker-prevention-of-future-deaths-report/))

### `SURG-318` — post_extubation_airway_clot (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER misdiagnose post-extubation impossible ventilation and a flat capnograph after oral, dental, or ENT surgery as "bronchospasm" without immediately suctioning for a tracheal blood clot
- **WHEN:** When a patient develops acute cyanosis, impossible ventilation, or flat EtCO2 after extubation or re-intubation following intra-oral, dental, or ENT surgery
- **WHY:** Blood clots pooled at or below the glottis form a complete ball-valve obstruction inside or distal to the re-inserted ETT; treating the flat capnograph and high airway pressures as bronchospasm delays tracheal suctioning until hypoxic cardiac arrest occurs.
- **PROOF:** 2011 RCoA/DAS NAP4 Full Report (Ch. 8 p. 64 & Ch. 19 p. 160): two nearly identical post-extubation clot events—a child post-tonsillectomy who suffered hypoxic cardiac arrest and death after impossible ventilation was misattributed to bronchospasm, and Ch. 8 Case 1 (dental surgery) requiring 10 min CPR with flat capnography before tracheal suction extracted massive clots. ([source](https://www.nationalauditprojects.org.uk/downloads/NAP4%20Full%20Report.pdf))

### `SURG-256` — radiotherapy_control_software (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER represent safety-interlock readiness flags as incrementing finite-width integer counters where zero means "no check needed" alongside asynchronous operator-edit tasks.
- **WHEN:** When designing real-time medical linear accelerator control software with concurrent operator-UI and beam-interlock tasks.
- **WHY:** Every 256th increment overflows an 8-bit counter back to 0, causing the interlock check to silently evaluate as satisfied; combined with an 8-second parameter-setting race window when operators rapidly edit prescriptions and clear cryptic faults like Malfunction 54, the unattenuated high-energy electron beam fires without the target flattener/scatterer in place.
- **PROOF:** Leveson & Turner, IEEE Computer Vol. 26 No. 7 (1993) and MIT Therac-25 forensic analysis: six patients received massive overdoses (1985-1987) when the Class3 8-bit counter overflowed mod 256 to 0 during an 8-second concurrent parameter-setting edit race, clearing Malfunction 54 without mechanical interlocks. ([source](https://web.mit.edu/saltzer/www/publications/recguides/Therac.html))

### `SURG-003` — clinical_protocol_implementation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT assume strong clinical trial evidence alone will cause hospitals to adopt a surgical checklist into routine operating-room care.
- **WHEN:** Deploying a proven clinical safety intervention like the WHO Surgical Safety Checklist across multiple hospitals or a state health system.
- **WHY:** Demonstrated mortality reductions do not automatically translate into bedside compliance; without structured organizational meetings, a guided multi-week (8-week) implementation program, and continuous outcome monitoring, hospitals fail to embed the protocol into routine care.
- **PROOF:** Dr. Atul Gawande describing the South Carolina Hospital Association rollout of the WHO checklist, explaining that evidence alone doesn't drive adoption and requiring statewide infection/death monitoring, organizational kickoff meetings, and a structured 8-week implementation program. ([source](https://www.youtube.com/watch?v=CGwOMM896Po))

### `SURG-046` — clinical_chart_disaster_spoliation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on subsequent facility flood or disaster damage to excuse a missing signed consent form when an earlier certified medical record copy already lacked it.
- **WHEN:** In malpractice discovery following catastrophic record damage (such as Hurricane Katrina flooding) when a full certified chart was produced pre-disaster.
- **WHY:** Courts reasonably presume that files lost in a later flood were identical to the full certified medical record produced prior to the disaster; if the pre-disaster copy lacked a signed consent form, claiming flood destruction fails to defeat summary judgment.
- **PROOF:** Jordan v. State ex rel. Board of Administrators (La. Ct. App. 2010) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SURG-048` — elective_surgery_assumption_of_risk (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume that a patient's election of an affordable plastic surgery over a costlier recommended procedure or signing off on risks bars malpractice liability.
- **WHEN:** When a high-risk patient declines a recommended surgery (breast reduction for chronic back pain) due to cost and elects an alternative procedure (abdominoplasty).
- **WHY:** A patient's cost-driven choice of an elective procedure does not insulate the plastic surgeon from malpractice liability for severe post-operative wound and respiratory complications; appellate courts affirm plaintiff verdicts even where assumption-of-risk instructions are omitted alongside contributory negligence.
- **PROOF:** Dennis v. Jones, 928 A.2d 672 (D.C. 2007) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SURG-049` — ent_informed_consent_expert_specialty (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on a non-surgical pulmonologist's expert affidavit to establish an otolaryngologist's surgical informed-consent standard of care in obstructive sleep apnea surgery.
- **WHEN:** During pre-suit or summary-judgment expert review of post-operative lung bleeding, respiratory distress, and coma after ENT sleep apnea surgery under OCGA § 24-9-67.1(c).
- **WHY:** Even when an obstructive sleep apnea patient suffers immediate post-operative pulmonary bleeding, respiratory distress, and coma, statutory specialty-matching rules under OCGA § 24-9-67.1(c) disqualify a pulmonologist from opining on an ENT surgeon's informed-consent duty, resulting in summary judgment dismissal.
- **PROOF:** Nathans v. Diamond, 654 S.E.2d 121 (Ga. 2007) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SURG-050` — oral_surgery_cplr_4401a_dismissal (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER move to dismiss an oral-surgery lack-of-informed-consent action under NY CPLR 4401-a solely because the plaintiff failed to call a consent expert on direct examination.
- **WHEN:** Defending a dental or oral-surgery malpractice suit (such as impacted molar extraction) where both negligence and lack of informed consent are pleaded in New York.
- **WHY:** CPLR 4401-a mandates dismissal for lack of plaintiff expert testimony only in medical malpractice actions founded solely on lack of informed consent; dental claims and mixed negligence-plus-consent complaints bypass the statutory bar and proceed to the jury.
- **PROOF:** Carrasquillo v. Rothschild (1981-09-02): NY trial court denied defense motion to dismiss after jury verdict for oral-surgery patient following impacted molar extraction, holding CPLR 4401-a applies only to medical—not dental—malpractice and only to actions based solely on lack of informed consent, not combined negligence and consent complaints. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SURG-053` — neurosurgery_res_judicata_informed_consent (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume res judicata barring negligence claims extinguishes a patient's lack-of-informed-consent action or that a brief ER procedural overview suffices as a matter of law.
- **WHEN:** Obtaining surgical consent for high-risk neurosurgery (such as suboccipital craniectomy for refractory tic douloureux) during a brief emergency-room encounter, or defending a suit where negligence counts are barred by res judicata.
- **WHY:** Lack of informed consent is an independent cause of action that survives res judicata dismissal of negligence counts; summarizing only incision site, nerve deadening, general anesthesia, hospital stay, and expected pain relief does not defeat a prima facie informed-consent claim supported by expert testimony.
- **PROOF:** Brown v. Capanna (1989-11-27), 782 P.2d 1299: Although negligence counts were barred by res judicata, the Supreme Court of Nevada reversed a directed verdict for neurosurgeon Dr. Capanna after the trial court excluded plaintiffs' expert testimony on failure to acquire informed consent for a suboccipital craniectomy. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SURG-054` — prosthesis_insertion_fraudulent_concealment (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER omit disclosing to a surgical patient the actual manner in which an implantable prosthesis was inserted during the operation.
- **WHEN:** Counseling or following up with a patient after surgical implantation of a permanent medical prosthesis (such as an Angelchik anti-reflux device) where statutory repose periods would otherwise bar late claims.
- **WHY:** Withholding how a prosthetic device was surgically placed can constitute fraudulent concealment under Tennessee law, tolling the statute of repose beyond three years and keeping malpractice liability open until one year after the patient discovers the injury.
- **PROOF:** Green v. Sacks (2001-03-15), 56 S.W.3d 513: Tennessee Court of Appeals reversed summary judgment for a surgeon nearly five years after implanting an Angelchik anti-reflux prosthesis, holding that failing to inform the patient of the manner of insertion raised a triable issue of fraudulent concealment tolling Tenn. Code Ann. § 29-26-116(a)(3). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SURG-055` — sterilization_equipment_malpractice_scope (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT classify post-operative injuries from a hospital's failure to maintain or service surgical instrument sterilization equipment as ordinary non-medical negligence.
- **WHEN:** Litigating or defending post-operative injury claims tied to hospital maintenance and servicing of surgical instrument sterilization equipment in jurisdictions with statutory medical malpractice pre-suit screening (such as Louisiana).
- **WHY:** Because instrument sterilization is integral to surgical care, maintenance and servicing failures of sterilization equipment are governed by the Medical Malpractice Act rather than general tort law, subjecting non-compliant suits to mandatory dismissal on an exception of prematurity.
- **PROOF:** Dupuy v. NMC Operating Company, L.L.C. (2016-03-15), No. 2015-CC-1754: Supreme Court of Louisiana reversed partial denial of the hospital's second exception of prematurity, holding that post-operative injuries from alleged failure to maintain and service surgical instrument sterilization equipment fall entirely within the Louisiana Medical Malpractice Act. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SURG-056` — unopened_clinic_material_risk_disclosure (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER examine or treat a patient in an office undergoing renovations without explicitly disclosing that the practice is not yet officially open for business.
- **WHEN:** Seeing clinical or dental patients in a newly acquired practice undergoing active physical renovations prior to its official opening date.
- **WHY:** Telling a patient that renovations will be completed next week does not cure concealing that the facility is not yet officially open for business; facility un-readiness and unopened operational status constitute a material risk whose omission supports a jury verdict for lack of informed consent.
- **PROOF:** DeGennaro v. Tandon (2005-05-24), 873 A.2d 191, 89 Conn. App. 183: Connecticut Appellate Court affirmed a lack-of-informed-consent verdict where a dentist saw a toothache patient in a chaotic, renovating office, promised renovations would finish next week, prescribed antibiotics, and withheld that the office was not yet officially open for business. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SURG-057` — facility_disarray_expert_testimony_exception (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on the plaintiff lacking expert testimony on the standard of care to defeat a clinical negligence claim when care was delivered in an unopened office in physical disarray.
- **WHEN:** Moving for a directed verdict or JNOV in a clinical or dental negligence trial where treatment occurred while the clinic was in physical disarray and not officially open for business.
- **WHY:** Delivering care inside an unprepared, renovating, officially unopened facility allows a factfinder to infer negligence without expert standard-of-care testimony from the plaintiff, defeating defense motions for directed verdict or judgment notwithstanding the verdict.
- **PROOF:** DeGennaro v. Tandon (2005-05-24), 873 A.2d 191, 89 Conn. App. 183: Appellate Court affirmed denial of directed verdict and JNOV on dental negligence despite the plaintiff presenting no expert testimony on the standard of care, given the office's state of disarray and unopened status during treatment. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SURG-069` — rescue_pci_anticoagulant_stacking_retroperitoneal_bleed (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER stack Angiomax onto prior procedural heparin during prolonged rescue PCI for acute stent thrombosis and treat immediate post-procedure stability as exclusion of occult hemorrhage.
- **WHEN:** When an acute STEMI patient treated with intraprocedural heparin undergoes same-day rescue PCI with Angiomax and repeated balloon dilatations.
- **WHY:** Overlapping parenteral anticoagulants (heparin plus Angiomax) combined with prolonged repeat arterial instrumentation drive silent, high-volume retroperitoneal bleeding that proves fatal hours later despite initially stable post-procedure status.
- **PROOF:** FDA MAUDE Death Report 2134265-2008-00489 (Boston Scientific Taxus Express2 Stent): after STEMI PCI with heparin, same-day rescue PCI administered Angiomax with serial Maverick/Quantum Maverick dilatations; patient exited critical but stable and died later that day from retroperitoneal bleed. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1000420))

### `SURG-071` — lvad_va_ecmo_premature_explant (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT explant VA-ECMO support while leaving the chest open in a post-LVAD patient with right ventricular failure before confirming sustained RV recovery.
- **WHEN:** Post-operative HeartMate 3 LVAD patients complicated by RV dysfunction, coagulopathy, and vasoplegia requiring VA-ECMO and surgical bleeding exploration.
- **WHY:** Decannulating VA-ECMO prematurely leaves the failing right ventricle unsupported, triggering progressive metabolic acidosis and narrowing pulmonary artery pressures that force delayed rescue RVAD implantation after irreversible multi-organ failure requiring CRRT sets in.
- **PROOF:** FDA MAUDE Death Report 2916596-2020-02306 (HeartMate 3 LVAS): post-op RV dysfunction/failure required VA-ECMO and OR bleeding re-exploration; after ECMO was explanted with the chest kept open, the patient developed worsening acidosis and narrowing PA pressures, required delayed RVAD implantation, progressed to CRRT-dependent multi-organ failure, and expired. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10004505))

### `SURG-072` — lvad_afterload_hypertension_low_flow (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow systemic hypertension (e.g., 180s/120s mmHg) or mean arterial pressure above 70-90 mmHg to persist in a continuous-flow LVAD patient.
- **WHEN:** During post-resuscitation or ICU care of a HeartMate 3 LVAD patient, even when pump speed (5200 RPM), power (3.9 W), and battery charge appear nominal.
- **WHY:** Continuous-flow centrifugal LVADs are acutely afterload-sensitive; elevated systemic vascular resistance at 180s/120s mmHg directly depresses pump output (low flow at 3.4 L/min) and spikes Pulsatility Index (7.7), worsening cerebral hypoperfusion toward anoxic brain injury.
- **PROOF:** FDA MAUDE Death Report 2916596-2020-02202 (HeartMate 3 LVAS): post-cardiac-arrest patient had blood pressure in the 180s/120s mmHg with persistent hypertension from 09:00 through 15:46 despite medication and increased sedation; low flows (3.4 L/min at 5200 RPM, PI 7.7) were determined to be blood-pressure related against a recommended MAP of 70-90 mmHg before death from anoxic brain injury. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10005069))

### `SURG-073` — lvad_low_flow_alarm_blindspot (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on the absence of bedside Low Flow alarms to rule out sub-threshold pump output in continuous-flow LVAD patients.
- **WHEN:** When monitoring HeartMate 3 controller status or triaging clinical deterioration without concurrent elevation in Pulsatility Index.
- **WHY:** System controller log analysis demonstrated multiple genuine low-flow events occurring silently without triggering Low Flow alarms; audible alarms only fired on subsequent episodes when Pulsatility Index became elevated, delaying recognition of hemodynamic collapse.
- **PROOF:** FDA MAUDE Death Report 2916596-2020-02202 (HeartMate 3 LVAS): manufacturer controller event log analysis revealed multiple low-flow events that did not trigger Low Flow alarms, whereas later low-flow episodes triggered alarms only when Pulsatility Index was elevated around CPR. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10005069))

### `SURG-074` — telemetry_manual_page_no_ack (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on a central monitor's manual 'page sent' confirmation (or absence of a 'PAGE FAIL' popup) as proof of caregiver alert receipt without a follow-up phone call.
- **WHEN:** Whenever dispatching manual alarm pages through one-way hospital paging systems (such as GE PatientNet SW2.0.1) to alert bedside nurses of critical events.
- **WHY:** Manual paging only confirms outbound dispatch; if the recipient pager is off, out of range, or in poor signal coverage, the page fails silently with no 'PAGE FAIL' screen alert, which left an arresting, vomiting patient unattended for 17 minutes before resuscitation.
- **PROOF:** FDA MAUDE Death Report 2124823-2008-00006 (GE Healthcare PatientNet SW2.0.1): technician clicked 'YES' on the manual page prompt with no 'PAGE FAIL' alert displayed, yet nurses never received the page; the patient vomited, arrested, was down for 17 minutes, and died despite 30 minutes of resuscitation. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1000523))

### `SURG-075` — telemetry_log_overwrite_forensics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT allow central patient monitoring consoles to remain in uninterrupted circular logging after a fatal suspected alarm-delivery failure.
- **WHEN:** Immediately post-resuscitation or death whenever central-station paging or telemetry alarm delivery timing is disputed before vendor field-service log extraction.
- **WHY:** Continued normal operation overwrites historical PatientNet event buffers before engineers arrive on site, destroying the timestamped dispatch records needed to distinguish central monitoring software faults from downstream pager-network failures.
- **PROOF:** FDA MAUDE Death Report 2124823-2008-00006 (GE Healthcare PatientNet): during the on-site root-cause investigation after a fatal 17-minute unattended arrest, GE field service printed system logs and found the logs covering the alleged missed-page event had already been overwritten. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1000523))

### `SURG-076` — post_evar_amiodarone_lung_toxicity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT attribute acute post-EVAR dyspnea and diffuse lung injury solely to procedural or cardiac causes without immediately evaluating for amiodarone pulmonary toxicity.
- **WHEN:** Within 7 to 30 days after endovascular abdominal aortic aneurysm repair in patients exposed to amiodarone who present with shortness of breath, fatigue, syncope, and diffuse lung injury.
- **WHY:** Amiodarone toxicity induces rapid interstitial lung disease and diffuse alveolar damage that progresses to irreversible interstitial fibrosis and fatal ventilator-dependent respiratory failure within 30 days if missed prior to lung biopsy.
- **PROOF:** FDA MAUDE Death Report 2953200-2008-00066 (AneuRx AAAdvantage Stent Graft System): patient returned 7 days post-EVAR with fatigue, syncope, SOB, hypotension-related ATN, and diffuse lung injury; lower-left-lobe lung biopsy revealed interstitial lung disease and patient died at 30 days from respiratory failure due to amiodarone-induced interstitial fibrosis. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1000527))

### `SURG-077` — evar_progressive_renal_stenosis_delay (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT defer intervention on progressing renal artery stenosis or asymmetric nephrogram findings during post-EVAR surveillance merely because the aneurysm sac has shrunk without endoleak.
- **WHEN:** At post-EVAR follow-up imaging (e.g., 6 months after AneurX stent-grafting) when nephrogram-phase asymmetry progresses relative to the prior angiogram despite sac regression (4.4 cm to 3.7 cm).
- **WHY:** Unaddressed progressive renal artery stenosis can advance to complete renal artery occlusion within a single month, forcing higher-risk rescue angioplasty and stenting of a totally occluded vessel followed within days by syncope, falls, and fatal intracranial hemorrhage.
- **PROOF:** FDA MAUDE Death Report 2953200-2008-00068 (AneuRx AAAdvantage Stent Graft System): at 6-month follow-up, AAA shrank from 4.4 cm to 3.7 cm with no endoleaks while nephrogram-phase asymmetry showed progressing renal artery stenosis; one month later the left renal artery was completely occluded, forcing rescue angioplasty/stenting followed within a week by syncope, a fall, and fatal left frontal-temporal hemorrhagic contusion. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1000528))

### `SURG-099` — multi_fire_anastomosis_traceability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT fire multiple stapler models and heterogeneous manufacturing lots across multi-segment colon resections without per-line device mapping and leak verification
- **WHEN:** Multi-segment colorectal resections employing multiple linear and transverse staplers (e.g., GIA 3.8 mm and TA 3.5 mm) across mixed lots and shelf ages
- **WHY:** Combining numerous staple lines from multiple devices and multi-year manufacturing lots without intraoperatively mapping and testing each line prevents post-leak root-cause localization and leaves defects across different staple heights or aged reloads undetected until re-operation.
- **PROOF:** FDA MAUDE 2647580-2008-00106 (mdrfoi__id=1004735): Following resection of the sigmoid, descending, and transverse colon using 9 staplers/SULUs across 5 lots (GIA6038L and TA6035S/L, with manufacturing dates spanning 11/2003 to 11/2007), the patient required re-operation for a staple-line leak whose originating staple line could not be identified. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1004735))

### `SURG-144` — hemodynamic_perfusion_monitoring (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on systolic blood pressure alone instead of Mean Arterial Pressure (MAP) or diastolic blood pressure to judge organ perfusion.
- **WHEN:** When assessing borderline or hypotensive acute-care patients whose systolic blood pressure appears acceptable relative to a depressed diastolic reading.
- **WHY:** Because two-thirds of the cardiac cycle is spent in diastole, MAP weights diastolic pressure twice as heavily ((SBP + DBP + DBP) / 3); a higher systolic reading with a collapsed diastolic pressure can mask dangerously low organ perfusion.
- **PROOF:** Amal Mattu (Hippo EM, '5 Common Errors in Shock') demonstrated with paired BP examples that clinicians glance at a systolic pressure of 110 and assume better perfusion while overlooking a higher-diastolic patient who actually has a higher MAP. ([source](https://www.youtube.com/watch?v=4U0K1qVcLlA))

### `SURG-145` — vasopressor_initiation_timing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER wait beyond 30 minutes for slow peripheral IV fluids to reverse hypotension before initiating norepinephrine in persistent shock.
- **WHEN:** When a shocked patient fails to reverse hypotension within the first 30 minutes of IV fluid resuscitation, or is limited to tiny access such as a 27-gauge peripheral IV.
- **WHY:** Every minute of ongoing low MAP infarcts the brain, gut, heart, and kidneys, and each hour of delay in starting norepinephrine raises mortality by 5%; waiting on slow small-bore fluids accumulates irreversible ischemia, whereas early norepinephrine improves lactate clearance and shortens total pressor duration.
- **PROOF:** Amal Mattu (Hippo EM, '5 Common Errors in Shock') cited data showing a 5% increase in mortality for every hour delay in giving norepinephrine and noted critical care experts start norepi at 30 minutes if fluids have not turned the patient around. ([source](https://www.youtube.com/watch?v=4U0K1qVcLlA))

### `SURG-146` — unstable_tachyarrhythmia_cardioversion (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER administer beta-blockers, diltiazem, procainamide, or amiodarone instead of synchronized electrical cardioversion for unstable or borderline-hypotensive ventricular tachycardia.
- **WHEN:** When a patient presents with an unstable tachyarrhythmia such as ventricular tachycardia alongside hypotension or even borderline low blood pressure.
- **WHY:** Rate-control and antiarrhythmic drugs (procainamide Class IIa, amiodarone Class IIb, beta-blockers, diltiazem) take time and worsen hemodynamic collapse; sedating and cardioverting is the fastest, safest Class I intervention to restore blood pressure immediately.
- **PROOF:** Amal Mattu (Hippo EM, '5 Common Errors in Shock') described a borderline-hypotensive V-tach patient given beta-blockers instead of sedate-and-shock who crashed and burned, noting ACC/AHA/ESC guidelines make cardioversion the sole Class I therapy. ([source](https://www.youtube.com/watch?v=4U0K1qVcLlA))

### `SURG-148` — fluid_responsiveness_assessment (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER administer blind IV fluid boluses in shock without assessing fluid responsiveness via passive leg raise or bedside IVC ultrasound when volume status is uncertain.
- **WHEN:** When managing an undifferentiated hypotensive patient in whom it is uncertain whether additional preload will raise cardiac output or worsen overload.
- **WHY:** Giving fluids to a patient whose IVC is already plump fails to augment forward flow and risks worsening ventricular distension or volume overload; a passive leg raise simulates a reversible 250–500 cc bolus while IVC imaging reveals whether the vessel can accommodate more volume.
- **PROOF:** Amal Mattu (Hippo EM, '5 Common Errors in Shock') highlighted studies showing passive leg raise paired with bedside IVC ultrasound predicts fluid responsiveness and warned against giving fluids when the IVC is already plump. ([source](https://www.youtube.com/watch?v=4U0K1qVcLlA))

### `SURG-150` — cardiac_arrest_supraglottic_airway (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER leave a supraglottic airway (LMA) in place for the duration of cardiac arrest CPR once endotracheal intubation can be performed.
- **WHEN:** When a cardiac arrest patient arrives or is initially managed with a supraglottic airway (LMA) during ongoing chest compressions.
- **WHY:** Supraglottic devices lack the sealing pressure to ventilate during the compression downstroke, forcing all breaths onto the upstroke when venous return and cardiac filling must occur; swine data also suggest supraglottic airways can occlude carotid blood flow.
- **PROOF:** Scott Weingart (EMCrit, 'The New Intra-Arrest from SMACCgold') explained why he stopped leaving LMAs in place during cardiac arrests and transitions to an endotracheal tube as soon as feasible. ([source](https://www.youtube.com/watch?v=jKNFAfC7tB8))

### `SURG-152` — cardiac_arrest_bvm_ventilation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER manually ventilate an intubated cardiac arrest patient with a bag-valve-mask (BVM) instead of placing them on a mechanical ventilator at a low respiratory rate.
- **WHEN:** When an intubated cardiac arrest patient is being resuscitated with a mechanical ventilator available.
- **WHY:** Under high adrenaline and elevated heart rate, clinicians lose time perception and cannot be trusted not to over-bag; excessive manual ventilation elevates intrathoracic pressure and impedes venous return, whereas a ventilator locks in a low rate and fixed tidal volume.
- **PROOF:** Scott Weingart (EMCrit, 'The New Intra-Arrest from SMACCgold') prohibited respiratory therapists from taking arresting patients off the ventilator onto a BVM, citing cognitive time-perception loss during high-stress resuscitation. ([source](https://www.youtube.com/watch?v=jKNFAfC7tB8))

### `SURG-154` — cardiac_arrest_perishock_pauses (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow peri-shock pauses or stop chest compressions for rhythm checks around defibrillation when see-through rhythm analysis is available.
- **WHEN:** When evaluating cardiac rhythm and preparing to deliver a defibrillation shock during active cardiac arrest CPR.
- **WHY:** The ROC Prime trial reanalysis demonstrated that pauses immediately surrounding defibrillation strongly degrade resuscitation success—even more critically than overall compression fraction—by collapsing coronary perfusion right before shock delivery.
- **PROOF:** Scott Weingart (EMCrit, 'The New Intra-Arrest from SMACCgold') cited the ROC Prime trial reanalysis showing peri-shock pauses severely worsen outcomes and adopted see-through rhythm monitoring to identify VF without pausing compressions. ([source](https://www.youtube.com/watch?v=jKNFAfC7tB8))

### `SURG-166` — septic_shock_bedside_echocardiography (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT escalate vasopressors or continue pushing fluids in presumed septic shock without performing bedside echocardiography to rule out alternative cardiac pathology.
- **WHEN:** Vasopressor requirements are escalating in presumed sepsis or the clinician has any doubt about the underlying shock diagnosis.
- **WHY:** Presumed pneumonia sepsis frequently masks unsuspected right heart failure, severe pulmonary hypertension, profound pre-existing dehydration, or septic cardiomyopathy, causing blind fluid loading or pressor escalation to worsen hemodynamic failure.
- **PROOF:** Dr. Chris Nixon and Dr. Scott Weingart on EM Cases Episode 83 ('5 Critical Care Controversies from SMACC Dublin'), highlighting unsuspected RV failure, pulmonary hypertension, and septic cardiomyopathy. ([source](https://www.youtube.com/watch?v=uDOsrjSExFY))

### `SURG-170` — rsi_pharmacology_pretreatment (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT administer routine pre-treatment medications before Rapid Sequence Intubation (RSI) to blunt intracranial pressure spikes or physiologic responses to intubation drugs.
- **WHEN:** Preparing a critically ill emergency department patient for Rapid Sequence Intubation prior to Time Zero induction and paralysis.
- **WHY:** Clinical evidence demonstrated that pre-treatment agents fail to meaningfully prevent ICP surges or adverse intubation responses, adding unnecessary drug delay and cognitive overhead to an emergent airway sequence without clinical benefit.
- **PROOF:** The Center for Medical Education ('Must Know EM - Rapid Sequence Intubation') explicitly notes that historical RSI pre-treatment regimens aimed at blunting ICP and medication responses were shown to be ineffective and are no longer performed. ([source](https://www.youtube.com/watch?v=uq7xREf9NoY))

### `SURG-172` — emergent_apnea_window_estimation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume you have the 4-minute safe apnea window shown in elective anesthesia pre-oxygenation curves when intubating emergency department patients.
- **WHEN:** Estimating how long you have to secure the airway after pushing succinylcholine or rocuronium in an acutely ill or obese ED patient.
- **WHY:** Textbook desaturation curves were measured in fasted, optimized operating room patients whose lowest desaturation time was 4 minutes; critically ill ED patients have higher metabolic demand, shunt, and incomplete denitrogenation, causing precipitous hypoxemia far sooner than 4 minutes even after strong pre-oxygenation.
- **PROOF:** The Center for Medical Education ('Must Know EM - Rapid Sequence Intubation') contrasts classic succinylcholine desaturation curves in pre-oxygenated OR anesthesia patients (where even obese adults took ~4 minutes) against acutely ill ED patients. ([source](https://www.youtube.com/watch?v=uq7xREf9NoY))

### `SURG-174` — emergent_first_pass_intubation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat emergency, ICU, or prehospital intubation like an operating room teaching case where multiple failed laryngoscopy attempts are rescued by repeated bagging.
- **WHEN:** Managing an emergency department, ICU, or prehospital airway rather than an elective fasted operating room induction.
- **WHY:** Unlike fasted OR patients with intact physiologic reserve, critically ill patients rapidly develop severe hypoxemia and hypotension after failed laryngoscopy; data from Mort and Sackles prove that failing first-attempt airway placement dramatically spikes morbidity and peri-intubation cardiac arrest.
- **PROOF:** Dr. Scott Weingart (Coda Change, 'Emergent Intubation Resequenced') cites Thomas Mort and John Sackles's research and Bill Hinckley's DASH-1A standard showing failed first-pass intubation in ED/ICU/prehospital care drives cardiac arrest. ([source](https://www.youtube.com/watch?v=yDfw95e2Qkc))

### `SURG-177` — modified_rsi_agitated_hypoxemia (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER push standard RSI induction and paralytic drugs on an agitated hypoxemic patient (e.g., SpO2 80% ripping off a non-rebreather) gambling that BVM bagging during the apneic period will raise saturation.
- **WHEN:** Managing a delirious, hypercapnic, or hypoxemic patient at ~80% SpO2 who fights pre-oxygenation and pulls off the oxygen mask.
- **WHY:** Paralyzing a patient who starts at 80% SpO2 eliminates their spontaneous ventilatory effort before denitrogenation has occurred; if physiologic shunt prevents BVM breaths from raising saturation during apnea, the patient crashes into severe hypoxemia and peri-intubation arrest while paralyzed.
- **PROOF:** Dr. Scott Weingart (Coda Change, 'Emergent Intubation Resequenced') uses the case of a 43-year-old male at SpO2 80% tearing off his NRB to warn that immediate modified RSI relies on gambling that apneic bagging will rescue saturation. ([source](https://www.youtube.com/watch?v=yDfw95e2Qkc))

### `SURG-183` — bariatric_surgery_age_stratification (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT delay bariatric surgery referral or treat patients age 45 and older as equivalent operative risk to younger adults based solely on controlling their comorbidity index.
- **WHEN:** When evaluating or counseling adults age 45 or older (45-54, 55-64, or >65) for routine laparoscopic sleeve gastrectomy or Roux-en-Y gastric bypass.
- **WHY:** Multivariate analysis of ~280,000 MBSAQIP cases proved age >= 45 independently drives major complications and mortality with a higher odds ratio than the composite comorbidity index (GERD, MI, COPD, diabetes, OSA, BMI > 50), alongside rising readmissions and non-home discharges.
- **PROOF:** SAGES - Minimally Invasive Surgery Videos ('Once a patient is older than 45 years of age, morbidity and mortality is higher') analyzing 2015-2016 MBSAQIP data (~280,000 routine LSG and LRYGB cases across 791 centers). ([source](https://www.youtube.com/watch?v=Or2aSCtE2Lk))

### `SURG-184` — bariatric_procedure_selection (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT default to laparoscopic Roux-en-Y gastric bypass over sleeve gastrectomy in older bariatric patients when both routine procedures are clinically viable.
- **WHEN:** When selecting between routine laparoscopic Roux-en-Y gastric bypass (LRYGB) and laparoscopic sleeve gastrectomy (LSG) in patients age 45 or older.
- **WHY:** In the MBSAQIP cohort (~280,000 routine cases), Roux-en-Y carried longer OR times, higher major complication rates, and slightly higher mortality, whereas sleeve gastrectomy consistently showed lower complications across every age group (45-54, 55-64, and >65).
- **PROOF:** SAGES - Minimally Invasive Surgery Videos ('Once a patient is older than 45 years of age, morbidity and mortality is higher') stratifying 2015-2016 MBSAQIP outcomes across 29% LRYGB vs. LSG cases. ([source](https://www.youtube.com/watch?v=Or2aSCtE2Lk))

### `SURG-187` — preoperative_heart_failure_assessment (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely solely on the ACS Surgical Risk Calculator's binary CHF checkbox to estimate operative mortality in symptomatic heart failure patients with severely reduced ejection fraction.
- **WHEN:** When risk-stratifying symptomatic heart failure patients (daily shortness of breath and edema, e.g., EF 25%) before elective noncardiac surgery.
- **WHY:** Because historical datasets lacked granular systolic dysfunction data, the ACS calculator provides no input for ejection fraction or symptom severity, flattening severely reduced EF (25%) into the same binary bucket as mild symptomatic disease despite EF's proven link to postoperative morbidity and mortality.
- **PROOF:** Ben Lerman (Stanford Surgery, 'Heart failure and postoperative mortality in elective noncardiac surgery') demonstrating how his 98-year-old grandmother's EF 25% and daily edema/dyspnea cannot be entered into the ACS risk calculator. ([source](https://www.youtube.com/watch?v=cI1SyxA_Toc))

### `SURG-206` — hemorrhagic_shock_resuscitation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT wait for hypotension to diagnose hemorrhagic shock or start resuscitation in trauma, especially in pediatric patients.
- **WHEN:** When evaluating vital signs during the circulation assessment of an acutely injured adult or pediatric trauma patient with normal blood pressure but elevated heart rate.
- **WHY:** Compensated shock—especially in children with strong physiologic reserve—maintains systolic blood pressure via vasoconstriction and tachycardia until massive blood volume is lost, so waiting for hypotension delays hemorrhage control until abrupt, ominous decompensation occurs.
- **PROOF:** Dr. Atef Ahmed (No1doctor) S2 Ep15 ATLS trauma review emphasizing tachycardia as the earliest sign of shock and hypotension as a late, ominous sign especially in children. ([source](https://www.youtube.com/watch?v=zEWcNaKz5gg))

### `SURG-207` — hemorrhagic_shock_resuscitation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume hemorrhage is controlled or rely solely on repeat fluid boluses when a trauma patient shows only a transient hemodynamic response to fluid resuscitation.
- **WHEN:** When an injured patient's blood pressure and heart rate briefly improve after an initial fluid bolus and then deteriorate again during trauma resuscitation.
- **WHY:** A transient response specifically indicates ongoing active blood loss exceeding resuscitation; continuing crystalloid boluses without immediate surgical/interventional hemorrhage control and blood products worsens hemodilution, coagulopathy, and lethal exsanguination.
- **PROOF:** Dr. Atef Ahmed (No1doctor) S2 Ep15 ATLS trauma review warning that a transient response to a fluid bolus means the patient is still actively bleeding. ([source](https://www.youtube.com/watch?v=zEWcNaKz5gg))

### `SURG-210` — geriatric_trauma_hemodynamics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT interpret a systolic blood pressure of 110 mmHg as normal perfusion in a geriatric trauma patient.
- **WHEN:** When triaging or monitoring vital signs in an elderly trauma patient whose baseline blood pressure is chronically hypertensive.
- **WHY:** Because older adults frequently have elevated baseline blood pressures and stiff vasculature, a systolic reading of 110 mmHg already represents relative hypotension and occult tissue hypoperfusion, causing clinicians who use young-adult cutoffs to miss early hemorrhagic shock.
- **PROOF:** Dr. Atef Ahmed (No1doctor) S2 Ep15 ATLS trauma review highlighting that SBP 110 mmHg can represent hypotension in elderly trauma patients with higher baseline pressure. ([source](https://www.youtube.com/watch?v=zEWcNaKz5gg))

### `SURG-213` — extremity_compartment_syndrome (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT wait for a lost distal pulse before diagnosing acute compartment syndrome; intervene on pain with passive muscle stretch.
- **WHEN:** When examining an injured, fractured, or reperfused extremity for evolving acute compartment syndrome.
- **WHY:** Intracompartmental pressure causes irreversible skeletal muscle and nerve ischemia long before it exceeds systolic arterial pressure to obliterate the distal pulse, so waiting for pulselessness guarantees permanent neuromuscular necrosis or limb loss.
- **PROOF:** Dr. Atef Ahmed (No1doctor) S2 Ep15 ATLS trauma review stating pain on passive muscle stretch is the most sensitive sign of compartment syndrome and warning not to wait for pulselessness. ([source](https://www.youtube.com/watch?v=zEWcNaKz5gg))

### `SURG-217` — obstetric_trauma_hemodynamics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT omit Rh immunoglobulin prophylaxis in an Rh-negative pregnant trauma patient unless the injury is clearly minor and remote from the uterus.
- **WHEN:** When managing any Rh-negative pregnant woman presenting after blunt, abdominal, or non-trivial trauma.
- **WHY:** Even clinically subtle trauma can cause occult fetomaternal hemorrhage across the placenta, exposing the Rh-negative mother to fetal Rh-positive red cells and triggering maternal alloimmunization that jeopardizes current and future pregnancies with hemolytic disease.
- **PROOF:** Dr. Atef Ahmed (No1doctor) S2 Ep15 ATLS trauma review stating all Rh-negative pregnant trauma patients should receive Rh immunoglobulin unless the injury is remote and minor. ([source](https://www.youtube.com/watch?v=zEWcNaKz5gg))

### `SURG-240` — crystalloid_acid_base_resuscitation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER default to large-volume 0.9% Normal Saline resuscitation in critically ill or acidemic ICU patients when balanced crystalloids (LR or Plasma-Lyte) are appropriate.
- **WHEN:** When resuscitating emergency department or ICU patients who are hypotensive, septic, or already acidemic.
- **WHY:** Large-volume acidic Normal Saline worsens hyperchloremic non-anion-gap metabolic acidosis, which impairs vasopressor responsiveness, exacerbates organ dysfunction, and increases acute kidney injury, dialysis requirements, and death compared to balanced crystalloids.
- **PROOF:** Conan Liu, M.D. (Guide To IV Fluids) citing the SALT-ED and SMART-MED/SURG trials showing lower renal injury, dialysis need, and mortality with LR/Plasma-Lyte versus Normal Saline, and noting acidemia blunts pressor response. ([source](https://www.youtube.com/watch?v=nAg3bdadiHk))

### `SURG-242` — hyponatremia_osmotic_correction (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT correct serum sodium faster than 6 to 8 mEq/L over 24 hours in hyponatremia lasting over 48 hours or of unknown duration.
- **WHEN:** When treating hyponatremia with 3% hypertonic saline or fluid maneuvers without confirmed acute onset under 48 hours.
- **WHY:** In chronic or unknown-duration hyponatremia, brain cells have osmotically adapted; raising serum sodium beyond 6-8 mEq/L in 24 hours rapidly dehydrates brain parenchyma and triggers irreversible osmotic demyelination syndrome (ODS).
- **PROOF:** Conan Liu, M.D. (Guide To IV Fluids) setting a strict <6-8 mEq/24h sodium correction ceiling whenever hyponatremia onset is >48 hours or unknown to prevent osmotic demyelination syndrome. ([source](https://www.youtube.com/watch?v=nAg3bdadiHk))

### `SURG-252` — icu_hemodynamic_perfusion_monitoring (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT equate a rising arterial blood pressure reading on pure vasoconstrictors (vasopressin or phenylephrine) with adequate end-organ oxygen delivery.
- **WHEN:** When titrating pure AVPR1A agonists (vasopressin 0.01–0.04 units/min) or nearly pure alpha-1 agonists (phenylephrine 20–200 mcg/min) to raise blood pressure in shock.
- **WHY:** Blood pressure is recorded upstream of the arteriolar regulatory mechanisms; intense global arteriolar constriction raises upstream back-pressure on the monitor while restricting distal blood flow and oxygen delivery to the brain, liver, and kidneys, inducing anaerobic metabolism and lactic acidosis.
- **PROOF:** MedCram - Medical Lectures Explained CLEARLY ("Vasopressors Explained Clearly...") demonstrates on its circulatory diagram that blood pressure is measured upstream of arteriolar beds and warns that pure vasoconstriction from vasopressin (AVPR1A) or pure alpha-1 agonists can elevate BP while starving end organs of oxygen, causing anaerobic metabolism and lactic acidosis. ([source](https://www.youtube.com/watch?v=zf28Rjbu3VM))

### `SURG-258` — radiotherapy_treatment_planning (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER permit a radiotherapy record-and-verify pipeline to execute an IMRT plan when Multi-Leaf Collimator (MLC) leaf trajectories are missing or defaulted to wide-open after an incomplete edit or crash.
- **WHEN:** When modifying or saving IMRT treatment plans across treatment planning computers and linear accelerator delivery consoles.
- **WHY:** If a TPS freezes or crashes during a last-minute plan modification and drops MLC aperture files while preserving high IMRT monitor-unit (MU) counts, the linear accelerator executes the modulated MU total with completely open jaws, turning modulated beamlets into an unattenuated open-field overdose.
- **PROOF:** IAEA radiotherapy safety reports on the 2005 St. Vincent's Hospital (New York) Scott Jerome-Parks incident: after a planning computer crash during a tongue-cancer plan modification omitted MLC collimator settings, ~7x the prescribed dose was delivered over three fractions, leading to fatal complications in 2007. ([source](https://gnssn.iaea.org/main/annur/Activity%20Documents%20%20Public/Regional%20Workshop%20on%20Strengthening%20%20Radiation%20Safety%20Culture%20in%20Medicine/Meeting%20Material/14%20Nov%20pm%20Case%20Study.pdf))

### `SURG-259` — radiotherapy_treatment_planning (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER deploy treatment-planning software upgrades or dynamic-wedge beam modifiers without an independent secondary monitor-unit calculation and pre-treatment physics verification.
- **WHEN:** When transitioning dynamic wedge conventions or updating TPS versions across clinical radiotherapy workflows.
- **WHY:** Misinterpreting electronic/dynamic wedge attenuation conventions or silently overwriting wedge parameters during software transitions systematically skews beam-on monitor units across entire patient cohorts without triggering machine hardware interlocks.
- **PROOF:** Epinal Radiotherapy Accident (Jean Monnet Hospital, France, 2004-2005): improper handling of dynamic wedge parameters during software updates without independent secondary MU checks caused >=20% overdoses in at least 23 prostate cancer patients, causing severe permanent injuries and fatalities. ([source](https://indico.ictp.it/event/a13209/session/5/contribution/5/material/slides/0.pdf))

### `SURG-261` — laparoscopic_electrosurgery (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on naked-eye inspection of laparoscopic monopolar shafts or activate high-voltage coagulation waveforms in Zones 2-4 without Active Electrode Monitoring (AEM) shielding.
- **WHEN:** When performing monopolar laparoscopic surgery where instrument shafts traverse Zones 2-4 outside the 1-to-2-inch camera field of view.
- **WHY:** Microscopic polymer or ceramic insulation cracks invisible to the naked eye leak full current density into adjacent viscera off-screen while the distal tip still appears to work normally; high-voltage "Coag" waveforms exponentially accelerate dielectric breakdown and arcing.
- **PROOF:** FDA Public Health Notification & SAGES laparoscopic electrosurgery studies: visual inspection cannot reliably detect micro-defects along Zone 2-4 shafts outside the 1-to-2-inch camera view, causing unrecognized visceral burns presenting 4-10 days post-op. ([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC3015308/))

### `SURG-262` — surgical_stapling_devices (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER permit a surgical stapler's cutting blade to advance independently of mechanically verified staple-line formation and washer transection across tissue-thickness limits.
- **WHEN:** When designing or deploying circular or linear endomechanical surgical staplers for gastrointestinal or vascular anastomoses.
- **WHY:** Jaw misalignment, firing-stroke tolerances, or uncut washers allow the internal blade to transect bowel or vascular tissue while failing to deploy or properly form B-shaped staples, causing immediate massive hemorrhage or delayed anastomotic leak and peritonitis.
- **PROOF:** FDA Class I surgical stapler enforcement records: across 19 historical Class I recalls in surgical-stapler product codes, 18 involved Ethicon devices due to firing-stroke defects, jaw/component misalignments, uncut washers, and staple malformations. ([source](https://meddeviceguide.com/blog/fda-surgical-stapler-recall-maude-misfire-fragmentation-analysis-2026))

### `SURG-263` — anesthesia_breathing_circuits (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER couple an anesthesia breathing circuit's waste-gas scavenging port to hospital vacuum without verified positive- and negative-pressure relief air-break valves.
- **WHEN:** When designing, commissioning, or inspecting Active Anesthetic Gas Scavenging Systems (AGSS) connected to anesthesia ventilator exhaust.
- **WHY:** If an inflow air-break safety valve blocks or raw wall vacuum reaches the breathing circuit, excessive negative pressure evacuates alveolar gas directly from the lungs, causing instantaneous circuit collapse and severe negative airway pressure; conversely, scavenging occlusion induces dangerous positive PEEP/barotrauma.
- **PROOF:** APSF anesthesia workstation engineering analyses (AGSS failure modes): blocked scavenging inflow valves or direct high-vacuum attachment transmit raw hospital suction to the patient circuit, collapsing bellows/lungs and causing severe negative airway pressure or barotrauma when occluded. ([source](https://www.apsf.org/article/anesthesia-machine-key-component-of-safety/))

### `SURG-266` — infusion_pump_hardware_firmware (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER process raw mechanical keypad scan matrices in medical infusion pumps without hardware/firmware debouncing, fluid-ingress stuck-key detection, and final string confirmation.
- **WHEN:** When designing infusion pump user-input firmware or deploying pumps exposed to clinical fluid spills.
- **WHY:** Mechanical contact bounce ("keybounce") or conductive fluid ingress turns a single intended keystroke (e.g., '2' or '0') into duplicate digits (e.g., '22' or '100'), silently multiplying programmed infusion rates by 10x or 11x before start.
- **PROOF:** FDA Class I recalls of Alaris SE / Signature Edition ("keybounce" registering single presses as multiple digits causing over-infusion) and BD Alaris PC Unit 8015 keypad assemblies (fluid ingress causing stuck/unresponsive keys). ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfres/res.cfm?id=47889))

### `SURG-268` — infusion_pump_fluid_mechanics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER design or disengage an infusion pump door/cassette latch without an automatic, fail-closed mechanical tubing occluder that engages before releasing peristaltic control.
- **WHEN:** When engineering infusion pump cassette latches or opening pump doors during bedside tubing changes on vasoactive or high-alert drips.
- **WHY:** If peristaltic fingers disengage before an upstream roller clamp or fail-closed safety clamp occludes the lumen, hydrostatic head pressure between the elevated IV bag and the lowered patient bed drives uncontrolled gravity free-flow or siphonage, dumping an entire medication bag within minutes.
- **PROOF:** FDA infusion-pump safety engineering analyses & BD Alaris free-flow protection specifications: uncontrolled gravity free-flow and hydrostatic siphonage occur whenever pump doors open without integrated fail-closed safety clamps occluding the administration set. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfres/res.cfm?id=214860))

### `SURG-278` — high_alert_medication_safety (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow Automated Dispensing Cabinet searches—especially on override—to match on fewer than 5 typed characters or default to generic-only drug name lookup.
- **WHEN:** Configuring Automated Dispensing Cabinet (ADC) search algorithms, override lists, and brand/generic formulary mappings
- **WHY:** Typing 2-letter prefixes like `VE` (for discontinued brand Versed) or `RO` (for Rocephin) in generic-only ADC search pulls vecuronium or rocuronium to the top of the override picklist; once the clinician assumes they pulled a benign drug, all downstream paralytic double-checks are bypassed.
- **PROOF:** ISMP Special Issue (April 7, 2022) and May 6, 2022 analysis of the fatal Dec 2017 Vanderbilt vecuronium/Versed error (Charlene Murphey; ~20 prior overrides on same patient) plus subsequent `RO` (Rocephin vs rocuronium) error reports, prompting 2020 ADC 5-letter override search standards. ([source](https://www.ismp.org/sites/default/files/attachments/2022-04/20220407_0.pdf))

### `SURG-279` — medication_barcode_verification (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER configure BCMA workflows to scan a pharmacy-applied secondary barcode label instead of the manufacturer barcode on look-alike bags or ophthalmic ampuls.
- **WHEN:** Implementing Barcode Medication Administration (BCMA) for premixed high-alert infusions or unit-dose containers lacking manufacturer barcodes
- **WHY:** When pharmacy staff affix a patient-specific barcode label onto the wrong look-alike bag or ampul, bedside BCMA reads the printed pharmacy label and returns a false-green match—masking lethal anticoagulation/antiplatelet swaps until the next bag change.
- **PROOF:** ISMP NurseAdviseERR (Vol. 14 Issue 8, Aug 2016) documented 3 Aggrastat (tirofiban 12.5 mg/250 mL) vs argatroban (250 mg/250 mL) premixed 250 mL bag mix-ups where BCMA passed on mislabeled pharmacy barcodes, plus Restasis vs Refresh Celluvisc ampul mislabeling under the FDA form-fill-seal barcode exemption. ([source](https://www.ismp.org/sites/default/files/attachments/2018-03/NurseAdviseERR201608.pdf))

### `SURG-281` — high_alert_medication_safety (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on a two-nurse independent double-check to catch wrong-patient NMBA orders unless EHR and smart-pump hard stops enforce patient ventilation status and unit location.
- **WHEN:** Prescribing, pharmacy-verifying, or administering neuromuscular blocking agents outside intubated OR/ICU workflows
- **WHY:** Human double-checks validate order-to-bag arithmetic rather than airway physiology; without unit-restricted smart-pump profiles and mandatory ADC/EHR ventilation hard stops, mischarted NMBA infusions pass both pharmacy verification and two-nurse checks onto unventilated medical floors.
- **PROOF:** ISMP NurseAdviseERR (Vol. 14 Issue 8, Aug 2016) documented a medical resident ordering vecuronium on a non-ventilated medical-unit patient (intended for an ICU patient with a similar name); pharmacy dispensed it and two nurses completed an independent double-check without recognizing ventilation was required. Also cites 2009 PA PSA analysis of 154 NMBA events (>80% reached patient, ~25% harm vs <1% for other wrong-drug errors). ([source](https://www.ismp.org/sites/default/files/attachments/2018-03/NurseAdviseERR201608.pdf))

### `SURG-283` — airway_crisis_human_factors (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow the clinician performing physical airway instrumentation to simultaneously act as crisis timekeeper or algorithm commander during a CICO emergency.
- **WHEN:** Managing an unanticipated 'Can't Intubate, Can't Oxygenate' airway emergency in the operating theatre with multiple senior specialists present.
- **WHY:** Task fixation during acute hypoxia destroys the operator's perception of elapsed minutes and narrows auditory attention, causing senior clinicians to filter out verbal cues from junior staff even when surgical airway equipment is physically laid out beside them. Without an independent, non-operating timekeeper enforcing hard time-to-cricothyroidotomy cutoffs, diffusion of responsibility keeps everyone trapped in failing intubation loops until irreversible brain injury occurs.
- **PROOF:** Elaine Bromiley postmortem (2005, Prof. Michael Harmer independent clinical review & UK Coroner's inquest): a healthy 37-year-old lost her airway at 08:35 AM induction; SpO2 fell to 75% by minute 2 and <=40% by minute 4, yet consultants fixated on oral intubation for 20+ minutes, ignored a nurse announcing the prepared tracheostomy tray, and Elaine died 13 days later. ([source](https://explore.psychsafety.com/n/harmer-bromiley-2005/))

### `SURG-284` — sepsis_escalation_governance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER gate intensive care escalation exclusively behind the primary ward team's judgment when a patient's family reports acute clinical deterioration.
- **WHEN:** Designing inpatient deterioration and sepsis escalation pathways for pediatric or high-risk ward patients.
- **WHY:** Primary ward teams suffer from continuity bias—normalizing gradual deterioration over hours of bedside familiarity—and organizational hierarchy friction that delays calling critical care consultants. Parents or constant caregivers detect subtle behavioral and perfusion shifts earlier than intermittent chart reviews; without an independent bypass channel directly to an outreach ICU team, primary-team gatekeeping turns diagnostic inertia into fatal failure-to-rescue.
- **PROOF:** Martha Mills inquest and Prevention of Future Deaths report (2021, King's College Hospital UK): 13-year-old with pancreatic trauma deteriorated with sepsis in August 2021 while repeated parental escalation concerns were not escalated to pediatric ICU, leading to her preventable death and the national rollout of 'Martha's Rule' for independent critical care outreach. ([source](https://www.judiciary.uk/wp-content/uploads/2022/03/Martha-Mills-Prevention-of-future-deaths-report-2022-0063_Published.pdf))

### `SURG-289` — ehr_adc_override_fatigue (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER configure Automated Dispensing Cabinets to allow routine 2-letter alphabetical overrides that bypass pharmacist order verification for non-emergent drugs.
- **WHEN:** Deploying or operating Automated Dispensing Cabinets (ADCs) during EHR transitions, pharmacy bottlenecks, or radiology/procedural sedation workflows.
- **WHY:** When EHR sluggishness forces staff to use cabinet overrides as an everyday workaround, overrides stop signaling emergencies and erode mental vigilance. Alphabetical short-prefix searches place lethal neuromuscular blockers adjacent to routine sedatives, and habituated click-through muscle memory overrides even glaring pop-up warnings and physical cues like powder-versus-liquid vials.
- **PROOF:** RaDonda Vaught / Vanderbilt University Medical Center CMS Investigation Report (2017 incident, 2022 criminal conviction): EHR transition delays normalized ADC overrides; typing 'VE' pulled vecuronium (a paralytic) instead of Versed (midazolam), and alert fatigue caused the nurse to bypass multiple pop-ups and reconstitute a powder vial before lethal administration. ([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC9720757/))

### `SURG-292` — off_unit_medication_safety (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER deploy Barcode Medication Administration (BCMA) on inpatient wards while leaving radiology, procedural holding, or off-unit transit areas without scanners and EHR terminals alongside slow pharmacy verification.
- **WHEN:** An EHR-ADC interface lag or pharmacy verification bottleneck normalizes daily ADC overrides before nurses transport patients to unequipped imaging or procedural suites.
- **WHY:** Partial automation concentrates fatal risk at unit boundaries: chronic overrides neutralize upstream pharmacist review, and arriving in a scanner-free radiology corridor removes the final bedside verification barrier precisely where post-injection patient monitoring is weakest.
- **PROOF:** ISMP & The Just Culture Company May 6, 2022 handout and ISMP April 7, 2022 Special Issue (Vanderbilt Dec 2017 incident): after a Nov 2017 EHR-ADC interface change delayed pharmacy verification, Charlene Murphey received ~20 prior medications via ADC override; Radiology lacked BCMA scanning and EHR terminals, and Ms. Murphey lay unmonitored for ~25 minutes before cardiac arrest. ([source](https://www.ismp.org/sites/default/files/attachments/2022-05/May%206%20handout.pdf))

### `SURG-294` — medical_device_connectors (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on color-coding, warning labels, or line-tracing training as primary controls to prevent enteral, neuraxial, or vascular misconnections while universal Luer fittings remain in use.
- **WHEN:** Patients have simultaneous small-bore lines (<8.5 mm inner diameter) across disparate clinical routes (enteral, IV, neuraxial, tracheostomy cuff, NIBP) in dim lighting or high-acuity care.
- **WHY:** Color-coding induces visual complacency without altering connection physics: a universal 6° Luer taper mechanically mates any two lines regardless of plastic dye or printed tags, and under 3 a.m. fatigue, colour-blindness, or headlamp glare, clinicians trust the tactile fit over visual labels.
- **PROOF:** FDA Medical Device Connectors guidance & ISO 80369 standard analysis (Joint Commission Sentinel Event Alert Issue 36, 2006; FDA 2010/2015 Guidance; MD Regulatory ISO 80369 technical review): FDA explicitly ruled color-coding and labeling alone unacceptable for 510(k) misconnection mitigation, requiring non-interconnectable geometry (e.g., NRFit 20% smaller with collar; ENFit reversed male/female orientation) verified under ISO 80369-1 Annex B load testing. ([source](https://mdregulatory.com/iso-80369/))

### `SURG-297` — morbidity_mortality_auditing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow reviewers evaluating a suspected diagnostic miss in M&M conferences or root-cause audits to interpret radiographs or charts after learning the patient's fatal outcome.
- **WHEN:** Auditing ambiguous emergency cases (e.g., pneumonia vs pulmonary edema on chest X-ray, or subtle aortic calcium signs) lacking a pre-deterioration gold-standard criterion.
- **WHY:** Hindsight bias alters visual perception itself: knowing the patient died of pulmonary edema or dissection causes peer radiologists to perceive faint infiltrates or magnified calcium signs that outcome-blinded observers miss, misclassifying irreducible clinical ambiguity as preventable diagnostic error.
- **PROOF:** McNutt RA, Abrams RI, Hasler S (AHRQ WebM&M, May 2005, citing Albaum et al. 1996 & Berlin 2001): university radiologists had only 'fair to good' interobserver reliability distinguishing pneumonia from heart failure on CXR, and in the 62-year-old AD WebM&M case the radiograph had to be magnified so readers could spot the subtle aortic calcium sign. ([source](https://psnet.ahrq.gov/web-mm/diagnosing-diagnostic-mistakes))

### `SURG-299` — health_it_human_factors (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER enforce rigid Barcode Medication Administration (BCMA) scan-rate compliance targets without fixing unreadable wristbands, dead scanner batteries, Wi-Fi dead zones, or tethered-cart ergonomics.
- **WHEN:** Nurses encounter repeated barcode read failures, wireless dropouts, or bulky cart access barriers during time-pressured inpatient medication passes.
- **WHY:** Mandating compliance metrics without removing physical friction induces systematic evasion rather than safe verification: nurses tape copied patient barcodes to carts, doorjambs, or belt rings and scan out of sequence, keeping 'BCMA compliance' dashboards green while eliminating real patient-drug matching.
- **PROOF:** Koppel R, Wetterneck T, Telles JL, Karsh BT (JAMIA 2008; PMC2442264): multi-hospital observational study documented 15 distinct classes of BCMA workarounds (including affixing surrogate patient ID barcodes to computer carts, doorjambs, and nurses' belt rings, and scanning medications out of sequence) driven by 31 root causes. ([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC2442264/))

### `SURG-303` — radiation_oncology_qa (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER restrict radiotherapy plan double-checks to input-parameter transcription verification while trusting TPS-computed treatment times without independent manual or phantom checks.
- **WHEN:** When introducing any modified TPS digitization workflow, calculation mode switch ("External Beam" vs "Dose Chart Calculator"), or multi-block plan.
- **WHY:** Chart transcription checks confirm only that numbers match computer printouts, not that the dose-integration kernel evaluated polygon geometry physically; only independent manual hand-calculation or water-phantom dosimetry catches silent 2x calculation errors before fractionated delivery destroys pelvic organs.
- **PROOF:** At ION Panama (2000-2001), two-person chart double-checks verified parameter transfer on patient charts but omitted manual recalculation of TPS-output Co-60 treatment times and omitted water-phantom measurements after adopting the August 2000 block shortcut; PAHO manual recalculation later showed 2-Gy-equivalent doses reached 53-140 Gy (vs ~50-60 Gy prescribed), killing 5+ patients from mucosal necrosis and septic shock (IAEA STI/PUB/1114, 2001). ([source](https://www-pub.iaea.org/MTCD/Publications/PDF/Pub1114_scr.pdf))

### `SURG-305` — acute_radiation_syndrome (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER diagnose clustered acute vomiting, diarrhea, and localized blistering skin burns as food allergy or tropical infection without querying unknown source exposure and ordering lymphocyte/cytogenetic counts.
- **WHEN:** When household or workplace contacts present within days with synchronized GI prodrome followed by localized thermal-like skin desquamation without heat contact.
- **WHY:** Prodromal ARS mimics common enteric or allergic illness; misdiagnosis sends internally contaminated patients home (exposing caregivers) and misses the window for Prussian Blue cesium decorporation and cytogenetic triage prior to bone-marrow aplasia and septic collapse.
- **PROOF:** In Goiânia (Sept 1987), victims W.P. and M.F.1 presenting with vomiting, diarrhea, and skin burns were misdiagnosed at São Lucas and Santa Maria Hospitals as having food allergy and tropical disease; M.F.1's nurse/mother incurred 10 MBq intake and 4.3 Gy before Dr. R.P. suspected radiation on Sept 28, after 4 casualties had already incurred fatal 4.5-6.0 Gy doses (IAEA STI/PUB/815, 1988). ([source](https://www-pub.iaea.org/mtcd/publications/pdf/pub815_web.pdf))

### `SURG-306` — airway_crisis_human_factors (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT persist beyond four laryngoscopic intubation attempts or omit a designated elapsed-time caller once mask ventilation and SAD rescue fail
- **WHEN:** When mask ventilation and supraglottic airway rescue fail after induction (Can't Intubate, Can't Ventilate) and SpO2 begins falling
- **WHY:** Acute airway crisis induces severe cognitive tunnel vision and total loss of time awareness, causing senior teams to fixate on laryngoscopy while ignoring prepared surgical airway kits and nurses' prompts until irreversible anoxic brain injury occurs.
- **PROOF:** 2005 Elaine Bromiley case (Harmer Independent Review, July 2005; Coroner Inquest): two consultant anaesthetists and a consultant ENT surgeon fixated on intubation for ~20 minutes with SpO2 <=40% while theatre staff had a tracheostomy set ready and cancelled an ICU bed after consultant pushback; Bromiley died 13 days later on 11 April 2005. ([source](https://explore.psychsafety.com/n/harmer-bromiley-2005/))

### `SURG-312` — icu_airway_monitoring (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER ventilate an intubated or tracheostomized patient in the Intensive Care Unit without continuous bedside waveform capnography monitoring
- **WHEN:** During ongoing mechanical ventilation, patient turning, sedation holds, or airway suctioning in the Intensive Care Unit
- **WHY:** Pulse oximetry lags behind airway loss by several minutes in pre-oxygenated ICU patients on high FiO2, and ventilator chest movement or pressure cues fail to detect tube dislodgement into the esophagus or pretracheal tissue until hypoxic arrest occurs.
- **PROOF:** 2011 RCoA/DAS NAP4 Full Report (Ch. 9 p. 76 & Executive Summary p. 10): omitting continuous capnography in ICU contributed to 17 deaths or brain-damage events (3 esophageal intubations and 14 inadvertent tube displacements), representing 77% of all ICU deaths reported to NAP4. ([source](https://www.nationalauditprojects.org.uk/downloads/NAP4%20Full%20Report.pdf))

### `SURG-313` — tracheostomy_displacement_obesity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT use standard-length tracheostomy tubes in obese ICU patients or force positive-pressure breaths through a displaced tracheostomy before confirming tracheal placement
- **WHEN:** When managing an obese ICU patient (BMI >30 kg/m2) with a tracheostomy—especially during bed turning, NG tube insertion, or fresh (<7-day) stomas
- **WHY:** Standard-length tubes (55–74 mm) sit too shallowly across thick pretracheal neck tissue and pull out of the trachea during routine movement; bagging a displaced tube injects pressurized gas into pretracheal fascia, creating massive surgical emphysema that collapses and obscures upper airway anatomy.
- **PROOF:** 2011 RCoA/DAS NAP4 Full Report (Ch. 15 pp. 123–126): 14 accidental ICU tracheostomy dislodgements caused 7 deaths (50%) and 4 hypoxic brain injuries; 50% of patients had BMI >30 kg/m2 (standard Portex 6.0 mm tube is 55 mm vs 135 mm adjustable-flange), two-thirds displaced on turning, and blind bagging caused surgical emphysema preventing oral intubation in Cases 6–9. ([source](https://www.nationalauditprojects.org.uk/downloads/NAP4%20Full%20Report.pdf))

### `SURG-317` — aspiration_airway_selection (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER use a first-generation laryngeal mask airway in patients with ileus, hernia incarceration, recent trauma/opioids, or obesity, or stop volatile anesthesia before transfer with a SAD in place
- **WHEN:** When selecting an airway device for urgent surgery, bowel obstruction, incarcerated hernia, trauma on opioids, obesity, or transferring from an anaesthetic room
- **WHY:** First-generation LMAs lack gastric drainage ports and have low esophageal seal pressures, while turning off anesthetic vapor during transfer produces light anesthesia that provokes coughing and regurgitation into an unprotected larynx.
- **PROOF:** 2011 RCoA/DAS NAP4 Full Report (Ch. 19 pp. 157–161): gastric aspiration caused 8 of 16 (50%) anaesthesia deaths and 10 of 19 (53%) death/brain-damage outcomes; 14 of 23 primary aspirations had a SAD intended (13 classic LMA), 72% were urgent/emergency surgeries, and Case 12 aspirated during transfer after volatile was discontinued. ([source](https://www.nationalauditprojects.org.uk/downloads/NAP4%20Full%20Report.pdf))

### `SURG-322` — clinical_hypoxemia_screening (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat SpO2 readings of 92% to 96% on standard pulse oximeters as excluding severe hypoxemia in darkly pigmented or Black patients without arterial blood gas correlation.
- **WHEN:** When triaging hypoxic respiratory patients or weaning supplemental oxygen using SpO2 thresholds near 92%-96% in emergency, ICU, or home COVID-19 care.
- **WHY:** Melanin-induced positive SpO2 bias masks true arterial desaturation below SaO2 88%, systematically delaying oxygen escalation, ICU transfer, and COVID-19 therapy eligibility in darkly pigmented patients while displaying reassuring normal saturation numbers.
- **PROOF:** Sjoding et al. (NEJM Dec 2020) found occult hypoxemia (SaO2 <88% despite SpO2 92-96%) in 11.7% vs 3.6% of Black vs White patients at U-M (10,789 pairs) and 17.0% vs 6.2% across 178 hospitals (37,308 pairs), nearly 3x higher frequency. ([source](https://rebelem.com/racial-bias-with-pulse-oximetry/))

### `SURG-325` — transfusion_haemovigilance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER issue group-specific non-O blood components for a patient lacking a historical ABO record on a single sample outside immediate life-threatening hemorrhage.
- **WHEN:** When a transfusion LIMS lacks any prior ABO history for a routine or urgent surgical candidate.
- **WHY:** Analytical serology cannot detect a Wrong-Blood-in-Tube error on an isolated specimen; without a temporally separate second sample from an independent draw, mislabeled specimens pass full crossmatch and cause fatal acute intravascular hemolysis.
- **PROOF:** FDA CBER's 20-year fatality review (Storch et al., Transfusion 2020; PMID 33064880) analyzed 80 ABO-incompatible RBC deaths (2000-2019): in 100% of WBIT fatalities, verification against a second sample or historical type had been omitted, prompting 16 of 19 (84%) reporting facilities to mandate it. ([source](https://pubmed.ncbi.nlm.nih.gov/33064880/))

### `SURG-326` — immunohematology_lab (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER apply red-cell "universal donor Group O" logic to FFP or cryoprecipitate, and NEVER deploy transfusion LIMS software with soft-overridable ABO plasma rules.
- **WHEN:** When laboratory staff manually select FFP, SD-FFP, or cryoprecipitate for Group A, B, or AB recipients in a LIMS without hard-stop ABO blocking.
- **WHY:** Plasma ABO rules are inverted relative to red cells: Group O plasma carries anti-A and anti-B isoagglutinins that hemolyze non-O recipient erythrocytes, and configurable LIMS overrides let fatigued technicians issue Group O plasma to Group A/B/AB patients.
- **PROOF:** The 2024 Annual SHOT Report notes all 3 ABOi plasma transfusions in 2024 (2 FFP, 1 SD-FFP) were lab selection errors; SHOT 2022 logged group O plasma given to a group A recipient and a SCRIPT survey showing 5/10 UK LIMS allowed ABO override rather than a hard stop. ([source](https://www.shotuk.org/wp-content/uploads/2024/10/3.-Headline-Data-Deaths-Major-Morbidity-and-ABO-Incompatible-Transfusions-2022-1.pdf))

### `SURG-328` — high_alert_iv_therapeutics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow central pharmacy to deliver an undiluted concentrated KCl vial to a bedside or code room, nor accept rate-unspecified orders like "KCl 20 mEq IV".
- **WHEN:** When a verbal order omits infusion vs push during an understaffed isolation-room code and relies on ad-hoc central-pharmacy vial delivery.
- **WHY:** Removing KCl from floor stock fails if ad-hoc bedside vial delivery is permitted; under code stress and authority-gradient trust, a multitasking pharmacist assumes intentional IV-push therapy and hands lethal undiluted KCl to an unsupervised trainee.
- **PROOF:** ISMP Medication Safety Alert (June 3, 2021) reported a fatal 70-year-old ICU code not announced overhead for isolation: pharmacy sent a 20 mEq KCl vial to the room, and the multitasking pharmacist assumed the intensivist wanted IV push and handed an undiluted syringe to an un-ACLS-trained nurse fellow, causing fatal asystole. ([source](https://www.ismp.org/sites/default/files/newsletter-issues/20210603.pdf))

### `SURG-042` — cemented_humeral_hemiarthroplasty_extrusion (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER ream a humeral canal and insert surgical cement during shoulder hemiarthroplasty without assessing for an intraoperative humeral fracture.
- **WHEN:** During humeral head replacement (hemiarthroplasty) in patients with severe rheumatoid arthritis affecting the shoulder joint.
- **WHY:** Drilling and reaming the humerus in severe rheumatoid arthritis can fracture the upper arm undetected, allowing a large volume of surgical cement to leak through the fracture defect and harden directly around the radial nerve, resulting in permanent disabling radial nerve palsy.
- **PROOF:** Boudreaux v. Parnell (La. Ct. App. 2012) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SURG-043` — postop_radial_nerve_palsy_xray_omission (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT omit immediate surgical-site X-rays when a patient exhibits post-operative finger-extension difficulty or radial nerve palsy after cemented shoulder hemiarthroplasty.
- **WHEN:** Immediately post-operatively after cemented humeral head replacement when finger-extension weakness or radial nerve palsy is documented.
- **WHY:** Skipping post-operative radiographs leaves an unrecognized intraoperative humeral fracture and extruded surgical cement undetected while the cement hardens around the radial nerve, preventing timely recognition of mechanical nerve entrapment.
- **PROOF:** Boudreaux v. Parnell (La. Ct. App. 2012) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SURG-060` — spo2_technical_alarm_triage (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER dismiss technical blue SpO2 alarms ("SPO2 NOISY SIGNAL", "SPO2 NO PULSE") as benign sensor artifacts when ECG or arrhythmia monitoring is disabled.
- **WHEN:** Whenever a centrally monitored patient lacks active ECG/arrhythmia monitoring and the SpO2 channel transitions from steady saturation readings to technical signal-loss or no-pulse alerts.
- **WHY:** Loss of arterial pulsatility during cardiac arrest directly degrades optical plethysmography signal quality, causing the monitor to emit low-priority technical blue alarms ("SPO2 NOISY SIGNAL", "SPO2 NO PULSE") rather than a physiological cardiac arrest alarm, allowing fatal arrest to go unrecognized.
- **PROOF:** FDA MAUDE Report 1218950-2020-02489 (Philips PIIC): Philips clinical specialist log analysis showed that once cardiac arrest occurred with arrhythmia monitoring switched off, absent pulse degraded SpO2 signal quality so the monitor emitted only technical blue "SPO2 NOISY SIGNAL" / "SPO2 NO PULSE" alarms. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10001003))

### `SURG-062` — defibrillator_non_oem_electrode_mismatch (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER use non-OEM defibrillation electrodes and a non-OEM adapter with an external defibrillator during high-energy resuscitation shocks.
- **WHEN:** During emergent external defibrillation at full therapeutic energy (e.g., 200 J) for a shockable rhythm after an internal automatic cardiac defibrillator (IACD) fails to convert.
- **WHY:** Electrical mismatch or excess impedance across third-party electrodes and adapters severely attenuates energy transfer—dropping a 200 J selected shock to under 40 J delivered to the patient—causing defibrillation failure even when the defibrillator hardware itself meets specification.
- **PROOF:** FDA MAUDE Report 1220908-2007-02741 (Zoll Defibrillator/Pacemaker): after an IACD failed to convert a shockable rhythm, clinicians shocked at 200 J through non-Zoll electrodes and a non-Zoll adapter; medics observed <40 J delivered, patient expired, and bench testing could not replicate a defibrillator fault. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1000161))

### `SURG-064` — stent_graft_balloon_calcified_rupture (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER expand a compliant percutaneous balloon catheter aggressively inside a vascular stent graft across heavily calcified vessel walls.
- **WHEN:** During endovascular expansion of self-expanding vascular prostheses using a compliant balloon (Reliant) in vessels with heavy calcification.
- **WHY:** Rigid calcific plaques concentrate localized puncture and shear stress on the compliant elastomeric membrane, causing intraprocedural balloon rupture and catastrophic calcified vessel or aneurysm rupture.
- **PROOF:** FDA MAUDE Death Report 9612164-2020-01693 (Medtronic Reliant Percutaneous Catheter, 600 stent-graft expansion cases): operator reported device-related balloon ruptures in vessels with heavy calcium and aneurysm ruptures in patients with calcified vessels. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10003981))

### `SURG-065` — stent_graft_balloon_dilated_aneurysm_death (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT apply compliant balloon expansion inside self-expanding stent grafts seated within very dilated aneurysms without extreme radial-force restraint.
- **WHEN:** During compliant-balloon-assisted expansion of vascular stent-graft prostheses in patients with very dilated aneurysms.
- **WHY:** Radial outward pressure transmitted through the stent graft against a severely thinned, maximally dilated aneurysmal wall exceeds wall tensile strength, precipitating acute aneurysm rupture and death.
- **PROOF:** FDA MAUDE Death Report 9612164-2020-01693 (Medtronic Reliant Percutaneous Catheter): post-market clinical follow-up survey across 600 stent-graft expansion procedures documented death events specifically occurring in patients with very dilated aneurysms. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10003981))

### `SURG-067` — endovascular_balloon_arteriosclerosis_stroke (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT perform compliant balloon expansion of vascular prostheses across heavily arteriosclerotic segments without accounting for atheroembolic stroke risk.
- **WHEN:** When using a percutaneous compliant balloon (Reliant) to expand self-expanding vascular stent grafts in patients with extensive arteriosclerosis.
- **WHY:** Balloon inflation and catheter manipulation mechanically fracture and dislodge friable atherosclerotic plaque and mural debris into the bloodstream, triggering device-related ischemic stroke.
- **PROOF:** FDA MAUDE Death Report 9612164-2020-01693 (Medtronic Reliant Percutaneous Catheter): post-market clinical follow-up survey documented device-related stroke complications specifically in patients with extensive arteriosclerosis. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10003981))

### `SURG-070` — acute_stent_thrombosis_aspiration_reformation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on repeated mechanical aspiration thrombectomy passes alone when angiography demonstrates active thrombus re-forming faster than aspiration clears the stent.
- **WHEN:** During rescue PCI for complete acute same-day thrombosis of a freshly implanted coronary drug-eluting stent (3.0x32mm Taxus Express2) where clot actively reforms during aspiration.
- **WHY:** Ongoing local prothrombotic activation regenerates thrombus faster than suction clears it, prolonging catheter instrumentation, forcing escalated antithrombotics and serial ballooning, and compounding fatal hemorrhagic collapse.
- **PROOF:** FDA MAUDE Death Report 2134265-2008-00489 (Taxus Express2 3.0x32mm DES): during same-day angiography for complete stent thrombosis, multiple aspiration passes failed as more clot was forming while clearing clot, escalating to Angiomax, serial balloon dilatations, and fatal retroperitoneal bleed. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1000420))

### `SURG-079` — circular_stapler_anvil_reopening (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT reopen the wingnut of a circular stapler to correct a bowel kink after closing to the green firing indicator.
- **WHEN:** During laparoscopic rectal anastomosis after mating the anvil to the circular stapler shaft and rotating the wingnut closed until the green mark is visible.
- **WHY:** Reversing the wingnut to open the closed stapler releases seating tension on the mated anvil head and causes the anvil to tilt prematurely inside the bowel lumen, mechanically trapping the assembly so it cannot be withdrawn without resecting the bowel segment.
- **PROOF:** FDA MAUDE 1219930-2008-00160: During a laparoscopic rectal procedure, reopening the wingnut after closing to the green mark to fix a bowel kink caused the anvil to tilt, forcing tissue resection to extract the anvil and stapler. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1001043))

### `SURG-080` — robotic_stapler_reload_verification (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume full staple-row deployment from intact cartridge appearance or completed knife transection on a robotic Stapler 45 reload.
- **WHEN:** After firing a robotic Stapler 45 reload even when no visible cartridge, knife, or pusher damage is observed during the procedure.
- **WHY:** Proximal leadscrew thread damage can prevent the shuttle from driving consecutive outer-row pushers upward, leaving multiple staples completely pristine and undeployed inside the cartridge while the rest of the staple line and knife cut proceed normally.
- **PROOF:** FDA MAUDE 2955842-2020-10440: Engineering evaluation of a Green Stapler 45 reload confirmed five outer-row pushers never moved upward (X-ray showed pristine staples) due to proximal leadscrew thread damage despite undamaged pushers, cartridge, and knife. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10016073))

### `SURG-081` — chemotherapy_tissue_stapling (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on zero stapler error alerts, intact staple shapes, or single-layer suture closure alone when firing a robotic Stapler 60 across chemotherapy-exposed gastric wall.
- **WHEN:** During the 4th or 5th firing of a robotic Stapler 60 on neoadjuvant chemotherapy-exposed stomach wall tissue without buttress reinforcement.
- **WHY:** Chemotherapy-exposed gastric wall can sustain a focal staple-line hole without generating clamping faults, stapler error alerts, or malformed staples, and simple intraoperative suturing of the visible defect fails to prevent a severe delayed postoperative anastomotic leak.
- **PROOF:** FDA MAUDE 2955842-2020-10441: On the 4th to 5th fire on chemotherapy-exposed stomach wall with no buttress, errors, or malformed staples, a staple-line hole occurred that was sutured closed yet resulted in a postoperative anastomotic leak requiring EndoVac therapy, 10 ICU days, and 3 extra weeks of hospitalization. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10016320))

### `SURG-083` — stapler_chassis_reuse_after_misfire (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT install a second loading unit onto the same surgical stapler chassis after an abnormal firing sound or open-staple misfire.
- **WHEN:** Immediately after actuating a multi-fire surgical stapler during gastrectomy or GI anastomosis produces an abnormal noise alongside open, deformed staples.
- **WHY:** Abnormal actuation noise coupled with open, deformed staples indicates a structural alignment or firing-drive fault in the reusable stapler body rather than the single cartridge, so loading a second cartridge onto the same chassis reproduces the identical misfire.
- **PROOF:** FDA MAUDE 1219930-2008-00174: During a gastrectomy, an abnormal noise preceded open, deformed staples; firing a second loading unit on the same device reproduced the exact same failure, extending surgery by 1.5 hours and forcing laparoscopic hand-sewn anastomosis. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1002008))

### `SURG-084` — thoracoscopic_overlapping_staple_fires (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER fire a third consecutive stapler load of the same reload lot across the same already-stapled lung parenchyma during VATS wedge resection.
- **WHEN:** During video-assisted thoracoscopic (VATS) lung wedge resection after two prior firings from the same reload lot on the same portion of lung tissue.
- **WHY:** Cumulative tissue thickness, prior staple interference, or lot-specific reload dysfunction prevents staple formation while the integrated knife still cleanly transects the lung parenchyma, creating an unsealed cut lung surface that forces emergent open thoracotomy.
- **PROOF:** FDA MAUDE 1219930-2008-00175: During VATS wedge resection, after two loads of the same lot on the same lung segment, the third firing cut lung tissue without forming staples, forcing emergent formal thoracotomy, linear stapler correction, and Thoracic ICU admission. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1002009))

### `SURG-090` — circular_stapler_anvil_coupling (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT reuse an already-deployed OrVil anvil with an EEAXL25 stapler after a failed coupling attempt on a standard EEA25 stapler
- **WHEN:** Laparoscopic gastric banding or upper GI anastomosis when switching from a short-shaft EEA25 to an extended-length EEAXL25 after failed anvil-to-center-rod mating
- **WHY:** Failed laparoscopic mating attempts with an undersized stapler can compromise or misalign the OrVil anvil interface, causing repeat docking failure even with an extended-reach EEAXL25 and forcing open laparotomy with full OrVil replacement and multi-hour operative delay.
- **PROOF:** FDA MAUDE 1219930-2008-00169 (mdrfoi__id=1002015): During laparoscopic gastric banding, the OrVil failed to connect to an EEA25 and then failed a second attempt with an EEAXL25 using the same OrVil, forcing laparotomy, placement of a new OrVil with a new EEAXL25, and a 3.5-hour surgical extension. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1002015))

### `SURG-093` — laparoscopic_stapler_misfire_recovery (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER blindly fire a second identical laparoscopic stapler after an initial cartridge divides non-thickened colon without forming any staples
- **WHEN:** Laparoscopic colonic transection when opening the jaws after firing reveals zero formed staples despite normal, non-thickened tissue thickness
- **WHY:** Repeating the same laparoscopic stapling approach after an unexplained zero-staple deployment exposes the patient to a second unstapled division and compounded hemorrhage, rapidly exhausting laparoscopic control and forcing emergent open laparotomy.
- **PROOF:** FDA MAUDE 1219930-2008-00164 (mdrfoi__id=1002020): During laparoscopic sigmoid transection without thickened tissue in the cartridge jaws, firing a new cartridge formed zero staples with <250 cc bleeding; a second instrument reproduced the exact zero-staple failure, forcing conversion to open laparotomy and adding 1 hour. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1002020))

### `SURG-095` — stapler_mechanical_integrity (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER close an operative field after stapler firing without inspecting the withdrawn stapler knife blade and locking mechanism for structural completeness
- **WHEN:** Any thoracic or thoracoabdominal stapling procedure prior to surgical closure, especially after high-force or awkward-angle firings
- **WHY:** Internal fracture of the stapler blade and locking mechanism can leave millimeter-to-centimeter sharp metallic components in situ undetected; delayed radiographic discovery forces a high-morbidity re-operation or permanent retention when extraction risk exceeds retention risk.
- **PROOF:** FDA MAUDE 1219930-2008-00132 (mdrfoi__id=1003848): On post-operative follow-up chest X-ray, a retained 1 cm x 7 mm x 2 mm piece of stapler blade and locking mechanism was discovered inside the patient and judged riskier to extract than to leave permanently in place. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1003848))

### `SURG-096` — circular_stapler_anvil_rescue (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER pull an intact circular stapler assembly across an anastomotic lip when the anvil hangs up during low anterior resection withdrawal
- **WHEN:** Low anterior resection when a circular stapler anvil snags on the colorectal anastomotic lip and resists standard axial withdrawal
- **WHY:** Levering or pulling the coupled anvil-shaft unit against a deep pelvic anastomotic lip concentrates shear directly on the fresh staple ring, risking disruption or leak; uncoupling the anvil in situ allows independent, atraumatic retrieval with graspers.
- **PROOF:** FDA MAUDE 1219930-2008-00180 (mdrfoi__id=1004730): During a low anterior resection, the circular stapler anvil caught on the anastomotic lip and could not be removed; detaching the anvil from the device shaft and extracting it separately with graspers prevented blood loss and staple-line leak at a cost of 40 added minutes. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1004730))

### `SURG-098` — stapler_cartridge_reload_protocol (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER reload a fresh staple cartridge into the same stapler chassis after a prior firing produces malformed non-B-shaped staples
- **WHEN:** Colectomy or GI anastomosis immediately after observing malformed staples lacking proper "B" closure and anastomotic separation on a fired load
- **WHY:** A deformed anvil pocket, misaligned firing cam, or compromised stapler jaw gap persists across reloads on the same chassis, causing a fresh SULU cartridge to replicate malformed staple geometry and fail hemostasis/anastomotic apposition again.
- **PROOF:** FDA MAUDE 2647580-2008-00107 (mdrfoi__id=1004733): During a colectomy, fired staples were malformed with no "B" formation and the anastomosis fell apart; inserting a new load produced the identical non-"B" failure, forcing use of a third load and adding 2 hours of OR time. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1004733))

### `SURG-100` — gastric_sleeve_stapling (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER continue sequential stapler firings down a gastric sleeve line using additional identical instruments after the first stapler cuts tissue without deploying staples
- **WHEN:** Sleeve gastrectomy when the initial stapler firing divides gastric tissue without staple deployment or formation
- **WHY:** Repeatedly applying additional instruments of the same configuration after an unstapled gastric division multiplies full-thickness tissue defects along the greater curvature, rendering tubular sleeve reconstruction impossible and forcing conversion to formal gastrectomy with anastomosis.
- **PROOF:** FDA MAUDE 1219930-2008-00185 (mdrfoi__id=1004739): During a sleeve gastrectomy, the stapler cut and damaged tissue without stapling; the operator repeated firings with two additional instruments that all failed identically, destroying the sleeve and forcing conversion to a gastrectomy with anastomosis. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1004739))

### `SURG-102` — eea_anastomosis_verification (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER clear an end-to-end stapled anastomosis solely on intact tissue donuts when handle squeeze resistance was abnormally high during firing.
- **WHEN:** Low anterior resection with end-to-end anastomosis using a circular disposable stapler where handle actuation feels stiff despite normal-thickness tissue.
- **WHY:** Abnormal handle resistance reflects mechanical binding or incomplete stroke delivery across the anvil-cartridge interface, which can still punch out intact-looking proximal/distal tissue donuts while leaving the distal staple line uncut and staples malformed, causing an occult anastomotic leak unless challenged with a formal leak test and direct distal inspection.
- **PROOF:** FDA MAUDE 1219930-2008-00196 (North Haven - USS Disposable Surgical Stapler): during low anterior resection, tissue was not overly thick yet handle squeeze was hard; removed donuts appeared normal, but the distal staple line remained uncut and a leak test exposed two malformed staples requiring manual suturing and a 30-minute delay. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1004925))

### `SURG-103` — stapler_tissue_thickness_compatibility (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume effortless EEA handle squeeze guarantees complete circular tissue transection when firing over a thick edge pre-stapled by a curved cutter.
- **WHEN:** Anterior resection performing an end-to-end anastomosis with an EEA stapler over a thick tissue margin previously closed by a curved cutter.
- **WHY:** A thickened, pre-stapled curved-cutter edge can exceed the effective blade-to-cut-ring shear capacity without transmitting obvious tactile resistance to the handle, allowing the operator to complete a smooth stroke that leaves an uncut tissue bridge across the lumen and forces manual division, suture repair, and fecal diversion.
- **PROOF:** FDA MAUDE 1219930-2008-00195 (North Haven - USS Disposable Surgical Stapler): during anterior resection after suturing/stapling with a curved cutter leaving a thick tissue edge, the EEA handle squeezed without difficulty yet left an uncut tissue bridge requiring manual division, oversewing, and creation of a temporary colostomy. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1004927))

### `SURG-104` — staple_height_selection (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER substitute a 4.8 mm staple-height EEA25 circular stapler where a 3.5 mm staple-height EEA2535 is required for a gastrojejunostomy.
- **WHEN:** Laparoscopic gastric bypass constructing a 25 mm circular stapled gastrojejunostomy in standard-thickness gastric-jejunal tissue.
- **WHY:** Closed 4.8 mm staples leave excessive tissue gap on wall thickness sized for 3.5 mm staples, failing to compress submucosal vessels sufficiently for hemostasis; the staple line appears intact initially but bleeds profusely postoperatively, precipitating hemorrhagic shock and cardiac arrest requiring open reoperation.
- **PROOF:** FDA MAUDE 1219930-2008-00192 (North Haven - USS Disposable Surgical Stapler): during laparoscopic gastric bypass, using an EEA25 with 4.8 mm staples instead of an EEA2535 with 3.5 mm staples caused severe postoperative gastrojejunostomy bleeding, patient code, and emergent open laparotomy to oversew the anastomosis. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1004982))

### `SURG-105` — staple_line_extrusion_failure (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely solely on focal suture oversewing to salvage a staple line after tissue visibly squeezes out of the jaws during firing.
- **WHEN:** Sigmoid resection where bowel tissue extrudes laterally or slips out of the stapler jaws during clamp closure or firing actuation.
- **WHY:** Extruded tissue cannot receive uniform B-form staple compression across the intended seromuscular purchase, leaving structurally weak or ischemic margins along the staple line; superficial suture reinforcement over a failed firing masks underlying disruption that breaks down within hours postoperatively under luminal pressure.
- **PROOF:** FDA MAUDE 1219930-2008-00187 (North Haven - USS Disposable Surgical Stapler): during sigmoid resection, tissue squeezed out during stapler firing and caused staple-line failure; despite intraoperative suturing of the staple line, the anastomosis broke down and leaked 6 hours postoperatively, requiring a 2.5-hour reoperation with 250 cc blood loss. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1004929))

### `SURG-107` — post_anastomosis_hemorrhage_screening (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat intact anastomotic donuts and a negative air leak test as ruling out delayed anastomotic hemorrhage when pre-existing bleeding or anastomotic tension occurred.
- **WHEN:** Post-anastomotic intraoperative verification after a colorectal resection complicated by pre-application bleeding or anastomotic traction.
- **WHY:** Air insufflation tests transmural pneumostatic seal and donut inspection confirms circumferential tissue capture, neither of which detects unsecured intraluminal submucosal bleeding or traction-injured staple-line vessels that can tamponade transiently under spasm and re-bleed massively 5-6 hours postoperatively in the ICU.
- **PROOF:** FDA MAUDE 1219930-2008-00191 (North Haven - USS Disposable Surgical Stapler): despite confirmed normal donuts and a negative air leak test during colon resection where prior bleeding and anastomotic pulling had occurred, the patient developed acute rectal bleeding in the ICU 5-6 hours later requiring reoperation. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1004981))

### `SURG-108` — duodenal_purse_string_tearing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER fire a purse-stringed circular anvil inside the duodenum for a hemi-double gastroduodenostomy without assessing distal duodenal wall strain.
- **WHEN:** Laparoscopy-assisted distal gastrectomy performing a hemi-double-stapled gastroduodenostomy with a purse-string and circular anvil seated on the duodenum.
- **WHY:** The thin-walled, less-compliant distal duodenum is vulnerable to radial stretching and shear around a rigid anvil shoulder and purse-string cinch during approximation and firing, causing a 5-8 mm full-thickness tear distal to the staple line that invalidates the anastomosis and forces further resection.
- **PROOF:** FDA MAUDE 1219930-2008-00190 (North Haven - USS Disposable Surgical Stapler): during laparoscopy-assisted distal gastrectomy with purse-string and anvil placed on the duodenum for hemi-double anastomosis, firing produced a 5-8 mm tear on the distal duodenum requiring additional resection, manual suturing, and 30 extra minutes of surgery. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1004932))

### `SURG-109` — double_stapled_cross_firing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER fire an EEA circular stapler across a colon stump closed with a TA linear stapler without having a backup stapler ready for simultaneous staple-and-cut failure.
- **WHEN:** Low anterior resection performing a double-stapled end-to-end anastomosis by firing a circular EEA stapler through a colon stump closed with a TA linear stapler.
- **WHY:** Crossing a pre-existing TA titanium staple line alters local tissue compression and blade load; if the EEA firing mechanism fails to overcome the resistance or jams against the linear staple row, both staple formation and circular knife transection fail simultaneously, stalling the anastomosis mid-procedure.
- **PROOF:** FDA MAUDE 1219930-2008-00188 (North Haven - USS Disposable Surgical Stapler): during low anterior resection with end-to-end anastomosis after closing the colon with a TA stapler, firing the EEA stapler resulted in neither staple formation nor tissue cutting, requiring a new instrument to complete the anastomosis. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1004930))

### `SURG-111` — retained_anvil_extraction_audit (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER close the abdomen or conclude a stapled colon resection without visually verifying the anvil remains attached to the extracted EEA shaft.
- **WHEN:** Immediately upon withdrawing a circular anastomotic stapler from the colon or rectum after firing an end-to-end anastomosis.
- **WHY:** Anvil detachment from the trocar shaft can occur silently during extraction through a tight staple ring or narrow lumen; if not detected on the instrument tray immediately, the metallic anvil can migrate or become obscured behind mucosal folds/stool where even rescue colonoscopy fails to locate it.
- **PROOF:** FDA MAUDE 1219930-2008-00189 (North Haven - USS Disposable Surgical Stapler): during colon resection, upon withdrawing the circular stapler after anastomosis, the anvil detached and remained stuck in the colon; subsequent colonoscopy failed to locate the retained anvil. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1004931))

### `SURG-113` — laparoscopic_cartridge_shearing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER pull forcefully on a laparoscopic linear stapler whose jaws closed without engaging staples; assume the cartridge can shear off the shaft in situ.
- **WHEN:** Laparoscopic appendectomy or tubular organ transection where trigger actuation closes the stapler jaws without deploying staples.
- **WHY:** A closed but un-fired cartridge may remain mechanically wedged onto tissue or jammed against the anvil channel; applying withdrawal torque can fracture the cartridge-to-shaft coupling and leave a free-floating or tissue-pinned foreign body in the abdomen unless resected en bloc with a second proximal stapler firing and verified via cavity sweep.
- **PROOF:** FDA MAUDE MW5094491 (Covidien Surgical Stapler): during laparoscopic appendectomy, pulling the trigger closed the jaws without firing staples, and attempting to remove the stapler snapped the cartridge off the shaft inside the abdomen; the surgeon had to fire a second stapler proximal to the detached cartridge to remove both the appendix and cartridge together. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10055842))

### `SURG-114` — intraoperative_blade_fracture (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat an incomplete laparoscopic stapler firing as a benign jam without checking both for a snapped internal blade and an unstapled bowel defect.
- **WHEN:** Laparoscopic gastric bypass or bowel transection when a stapler experiences abnormal firing interruption or partial cut/staple failure.
- **WHY:** Excessive load during the cutting stroke can fracture the internal knife blade while decoupling staple formation, leaving both a sharp metallic fragment inside the peritoneal/luminal space and a full-thickness unstapled enterotomy that will cause peritonitis or retained-instrument injury if not immediately retrieved and sutured.
- **PROOF:** FDA MAUDE 1219930-2008-00119 (North Haven - USS Disposable Surgical Stapler): during laparoscopic gastric bypass, firing the stapler caused the internal blade to snap off inside the patient while leaving an unstapled hole in the bowel, requiring foreign-body retrieval, suture closure, and a 15-minute OR delay (MedWatch codes for cuts/tears by device). ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1006359))

### `SURG-116` — airway_fire_oxygen_cutoff_before_extubation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER pull an ignited endotracheal tube out of a patient while 100% oxygen is still flowing through the circuit.
- **WHEN:** During an active operating room airway fire with an endotracheal tube in place under general anesthesia.
- **WHY:** Withdrawing a burning endotracheal tube while 100% oxygen is blasting through the lumen turns the tube into a flamethrower, projecting intense fire outward and worsening thermal injury.
- **PROOF:** Max Feinstein (Mount Sinai anesthesiology resident, 'Patient on fire - anesthesia emergency in the operating room [part 1]') warns that pulling an ETT with 100% oxygen blasting through it turns the tube into a flamethrower. ([source](https://www.youtube.com/watch?v=U3i-Fp9sAgE))

### `SURG-117` — airway_fire_immediate_extubation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave an endotracheal tube inside the airway during an airway fire once the oxygen flow has been turned down.
- **WHEN:** Immediately after halting surgery and turning down oxygen concentration during an intraoperative airway fire.
- **WHY:** Although extubating a patient under general anesthesia feels counterintuitive, many endotracheal tubes act as a fuel source that continues burning and can melt directly into the patient's airway, causing severe internal damage.
- **PROOF:** Max Feinstein ('Patient on fire - anesthesia emergency in the operating room [part 1]') explains that despite feeling counterintuitive under general anesthesia, the ETT must be removed right away after dropping oxygen. ([source](https://www.youtube.com/watch?v=U3i-Fp9sAgE))

### `SURG-119` — airway_fire_extinguish_sequence (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT attempt to extinguish an airway fire before turning down oxygen flow and removing the burning endotracheal tube.
- **WHEN:** When responding to an active airway fire in an intubated patient in the operating room.
- **WHY:** Trying to extinguish the fire while leaving the oxygen-fed endotracheal tube in place leaves the active fuel source inside the patient, allowing the tube to keep burning and melt into the airway tissue.
- **PROOF:** Max Feinstein ('Patient on fire - anesthesia emergency in the operating room [part 1]') specifies the exact sequence: stop surgery, turn down oxygen, remove the ETT fuel source, and then extinguish the fire on short notice. ([source](https://www.youtube.com/watch?v=U3i-Fp9sAgE))

### `SURG-131` — cardiorespiratory_sleep_diagnostics (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT diagnose nocturnal racing heart, adrenaline rushes, and daytime mood or concentration decline as purely psychiatric without ordering a sleep study to rule out occult sleep apnea.
- **WHEN:** When evaluating patients presenting with unexplained nighttime tachycardia, adrenaline surges, poor daytime concentration, and mood disturbances, especially when sleeping supine.
- **WHY:** Repeated nocturnal apnea episodes drop blood oxygen saturation and force the body into a sympathetic fight-or-flight state with adrenaline spikes and fragmented sleep, leading to misdirected psychiatric treatment while hypoxic cardiovascular strain continues undiagnosed.
- **PROOF:** HN Veteran deftnerd in 'Researchers: Medical errors now third leading cause of death in US' detailing how undiagnosed obstructive apnea during sleep drops O2 saturation and triggers fight-or-flight adrenaline surges mimicking daytime anxiety/mood issues. ([source](https://news.ycombinator.com/item?id=12772943))

### `SURG-151` — cardiac_arrest_intubation_compressions (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER pause chest compressions during cardiac arrest to perform endotracheal intubation, even if the airway operator asks you to stop.
- **WHEN:** When securing an endotracheal tube during ongoing cardiac arrest CPR using video laryngoscopy and a bougie.
- **WHY:** Stopping compressions for intubation abruptly drops perfusion pressure and compromises resuscitation, whereas modern video laryngoscopy combined with a bougie makes uninterrupted intubation feasible without pausing chest compressions.
- **PROOF:** Scott Weingart (EMCrit, 'The New Intra-Arrest from SMACCgold') trained his resuscitation team to ignore airway doctors asking to pause compressions, reserving stop-compression authority solely for the team leader while intubating via video laryngoscopy and bougie. ([source](https://www.youtube.com/watch?v=jKNFAfC7tB8))

### `SURG-168` — difficult_airway_angioedema_rsi (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT administer RSI paralytics to an angioedema patient assuming direct laryngoscopy will give a view without full pre-oxygenation and immediate cricothyrotomy readiness.
- **WHEN:** Medical therapy fails to reduce airway swelling in severe angioedema and the team decides to secure the airway via rapid sequence intubation.
- **WHY:** Paralysis eliminates all spontaneous breathing and airway reflexes; when massive edema obliterates glottic landmarks on direct laryngoscopy, the patient has zero ventilatory assistance and only prior pre-oxygenation buys the time needed for device switches and a rescue cricothyrotomy.
- **PROOF:** Dr. Jesse Werner (The Center for Medical Education, 'Must Know EM - Rapid Sequence Intubation'), recounting a resident's refractory angioedema RSI that yielded zero DL view and required a slow rescue cricothyrotomy. ([source](https://www.youtube.com/watch?v=uq7xREf9NoY))

### `SURG-169` — rapid_sequence_intubation_ventilation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT routinely perform manual bag-valve-mask ventilation after pushing RSI sedative and paralytic agents before securing the endotracheal tube unless the patient is severely hypoxic.
- **WHEN:** Managing the apneic window between pushing RSI medications and placing the endotracheal tube in non-fasting emergency patients with full stomachs or bowel pathology.
- **WHY:** Emergency patients are unfasted and often have full stomachs or bowel pathology; delivering positive-pressure BVM breaths before the airway is cuffed forces gastric contents up the esophagus and precipitates pulmonary aspiration.
- **PROOF:** Dr. Jesse Werner (The Center for Medical Education, 'Must Know EM - Rapid Sequence Intubation'), explaining the core aspiration-prevention rationale of emergency RSI. ([source](https://www.youtube.com/watch?v=uq7xREf9NoY))

### `SURG-173` — apneic_oxygenation_no_desat (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT remove the nasal cannula or leave oxygen flow capped at awake comfort levels (<= 4 L/min) once RSI sedatives and paralytics are pushed; crank wall O2 to 15 L/min throughout laryngoscopy.
- **WHEN:** Performing pre-oxygenation (even under a non-rebreather mask) and subsequent laryngoscopy in a sedated, paralyzed apneic patient.
- **WHY:** Capping flow at 4 L/min only avoids mucosal drying in awake patients; once paralyzed, failing to deliver 15 L/min nasal cannula oxygen eliminates the continuous alveolar oxygen diffusion gradient that maintains oxygenation without diaphragmatic movement, shortening safe apnea time during intubation.
- **PROOF:** The Center for Medical Education cites Rich Levitan and Scott Weingart's Annals of Emergency Medicine paper on apneic oxygenation (NO DESAT), recommending 15 L/min nasal cannula underneath pre-oxygenation masks and continuously during tube placement. ([source](https://www.youtube.com/watch?v=uq7xREf9NoY))

### `SURG-175` — crash_airway_supraglottic_rescue (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER perform an unprepared crash endotracheal intubation even on a completely apneic or peri-arrest patient; insert a crash supraglottic airway first to temporize.
- **WHEN:** Encountering a completely apneic or peri-arrest patient who arrives without prior airway preparation, optimal positioning, or equipment setup.
- **WHY:** Rushing directly to laryngoscopy without optimal positioning, pre-oxygenation, or team/equipment readiness guarantees hypoxemia, hypotension, and failed first-pass attempts, whereas a supraglottic airway immediately restores oxygenation and buys time to execute a controlled definitive intubation.
- **PROOF:** Dr. Scott Weingart (Coda Change, 'Emergent Intubation Resequenced') argues there are no true crash intubations left because even completely apneic or dead patients should receive a crash supraglottic airway while preparing definitive intubation. ([source](https://www.youtube.com/watch?v=yDfw95e2Qkc))

### `SURG-179` — physiologic_shunt_bvm_peep (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT attempt to pre-oxygenate or ventilate a patient with severe physiologic shunt (e.g., SpO2 80% refractory to a non-rebreather) using a standard BVM without a PEEP valve.
- **WHEN:** Pre-oxygenating or bagging a patient whose SpO2 remains around 80% despite high-flow oxygen via non-rebreather mask due to alveolar collapse/shunt.
- **WHY:** Without positive end-expiratory pressure from a PEEP valve on the BVM exhalation port, alveoli remain collapsed throughout the respiratory cycle and standard positive-pressure breaths fail to recruit shunted lung units, leaving SpO2 dangerously low.
- **PROOF:** Dr. Scott Weingart (Coda Change, 'Emergent Intubation Resequenced') presents George Kovacs's lung video showing a standard BVM without a PEEP valve completely fails to inflate a shunted lung, whereas adding a PEEP valve recruits and inflates it. ([source](https://www.youtube.com/watch?v=yDfw95e2Qkc))

### `SURG-181` — dsi_paralytic_sequencing_timing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT push the paralytic agent immediately after ketamine dissociation in Delayed Sequence Intubation before completing 3 minutes of denitrogenation and confirming saturation recovery.
- **WHEN:** Executing Delayed Sequence Intubation after dissociating a combative hypoxemic patient with ketamine and applying pre-oxygenation/CPAP.
- **WHY:** Pushing the paralytic immediately after dissociation defeats the entire purpose of DSI by creating apnea before nitrogen washout and alveolar recruitment have built an oxygen reservoir, exposing the patient to rapid desaturation during laryngoscopy.
- **PROOF:** Dr. Scott Weingart (Coda Change, 'Emergent Intubation Resequenced') stresses that DSI breaks the RSI sequence so the paralytic is withheld until after 3 minutes of denitrogenation and documented SpO2 improvement. ([source](https://www.youtube.com/watch?v=yDfw95e2Qkc))

### `SURG-190` — radiology_reporting_terminology (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER report an inconclusive diagnostic ultrasound-such as an appendicitis scan where the appendix was not visualized-as a 'negative' or 'normal' study.
- **WHEN:** When summarizing abdominal ultrasound or diagnostic imaging results during a surgical consult for suspected acute appendicitis.
- **WHY:** Calling a non-visualized appendix 'negative' falsely equates a non-diagnostic study with a visualized normal appendix, creating dangerous false reassurance that risks delayed surgical intervention and perforation.
- **PROOF:** Dr. Eric Pearson (citizensurgeon, 'How to Present a Patient: What Your Attending Wants to Hear') contrasting 'negative ultrasound' against 'could not visualize the appendix' vs. 'showed a normal appendix'. ([source](https://www.youtube.com/watch?v=bZru9zdh84s))

### `SURG-205` — thoracic_trauma_decompression (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT tape all four sides of an occlusive dressing over an open pneumothorax wound; tape three sides only to preserve a flutter-valve effect.
- **WHEN:** When applying an initial dressing to a sucking chest wound (open pneumothorax) in the prehospital or emergency trauma bay setting.
- **WHY:** Sealing all four edges traps air entering the pleural space from injured lung parenchyma or bronchi with no escape path, rapidly converting a manageable open pneumothorax into a life-threatening tension pneumothorax, whereas three-sided taping vents air during expiration while blocking inspiration.
- **PROOF:** Dr. Atef Ahmed (No1doctor) S2 Ep15 ATLS trauma review specifying three-sided taping for an open pneumothorax to create a flutter valve. ([source](https://www.youtube.com/watch?v=zEWcNaKz5gg))

### `SURG-208` — pelvic_trauma_stabilization (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT place a pelvic binder high over the iliac crests when stabilizing a suspected pelvic fracture; center it over the greater trochanters.
- **WHEN:** When applying a circumferential pelvic binder to control hemorrhage from an unstable open-book pelvic ring injury.
- **WHY:** Positioning the binder over the iliac crests fails to mechanically reduce the pelvic ring or close the expanded intrapelvic volume, allowing retroperitoneal venous and bony bleeding to continue unchecked instead of tamponading against a reduced pelvis.
- **PROOF:** Dr. Atef Ahmed (No1doctor) S2 Ep15 ATLS trauma review specifying pelvic binder placement over the greater trochanters rather than the iliac crests. ([source](https://www.youtube.com/watch?v=zEWcNaKz5gg))

### `SURG-209` — extremity_hemorrhage_tourniquet (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave an extremity hemorrhage tourniquet applied at a tension that fails to eliminate the distal arterial pulse.
- **WHEN:** When applying or reassessing a limb tourniquet for severe extremity hemorrhage in the field or trauma bay.
- **WHY:** An under-tightened tourniquet occludes low-pressure venous outflow while leaving higher-pressure arterial inflow intact past the constriction, which raises distal compartmental venous pressure and actively worsens venous hemorrhage rather than stopping bleeding.
- **PROOF:** Dr. Atef Ahmed (No1doctor) S2 Ep15 ATLS trauma review warning that a tourniquet that does not obliterate the distal pulse may increase venous bleeding. ([source](https://www.youtube.com/watch?v=zEWcNaKz5gg))

### `SURG-214` — thermal_burn_resuscitation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT run burn resuscitation IV fluids at a fixed formula-calculated rate without continuously titrating the infusion to urine output.
- **WHEN:** When administering crystalloid resuscitation over the first 24 hours to a patient with major thermal burns after calculating initial fluid requirements.
- **WHY:** Standard burn formulas only provide an initial rate estimate and cannot predict individual capillary leak or resuscitation needs; failing to titrate rate against hourly urine output leads either to hypovolemic shock and renal failure or to fluid overload, pulmonary edema, and compartment syndromes.
- **PROOF:** Dr. Atef Ahmed (No1doctor) S2 Ep15 ATLS trauma review emphasizing that the burn fluid formula is only a starting point and must be titrated to urine output. ([source](https://www.youtube.com/watch?v=zEWcNaKz5gg))

### `SURG-215` — thermal_burn_resuscitation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT defer surgical escharotomy when a patient has a circumferential full-thickness burn of the chest or an extremity.
- **WHEN:** When managing a patient with deep circumferential burns encircling the thoracic wall or an extremity during resuscitation.
- **WHY:** Inelastic burned eschar acts like a rigid tourniquet as resuscitation edema swells underlying tissues, mechanically restricting chest wall excursion to impair ventilation on the torso or strangulating distal arterial perfusion in a limb unless released by urgent escharotomy.
- **PROOF:** Dr. Atef Ahmed (No1doctor) S2 Ep15 ATLS trauma review classifying circumferential burns of the chest or a limb as a surgical emergency requiring escharotomy to restore ventilation or perfusion. ([source](https://www.youtube.com/watch?v=zEWcNaKz5gg))

### `SURG-216` — obstetric_trauma_hemodynamics (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT position a trauma patient in the second half of pregnancy flat supine without displacing the uterus to the left.
- **WHEN:** When positioning or resuscitating any trauma patient beyond 20 weeks of gestation (second half of pregnancy) on a spine board or trauma bed.
- **WHY:** In the supine position, the gravid uterus compresses the inferior vena cava against the spine, sharply reducing venous return to the maternal heart, dropping cardiac output and blood pressure, and compromising uteroplacental perfusion to the fetus.
- **PROOF:** Dr. Atef Ahmed (No1doctor) S2 Ep15 ATLS trauma review instructing providers to always displace the uterus to the left in the second half of pregnancy to prevent vena cava compression. ([source](https://www.youtube.com/watch?v=zEWcNaKz5gg))

### `SURG-218` — acls_adenosine_administration (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT push Adenosine slowly over more than 1-3 seconds, inject via a distal port without clamping above it, or delay the 20 mL normal saline flush.
- **WHEN:** Administering the initial 6 mg (or repeat 12 mg) rapid IV push of Adenosine for stable narrow-complex supraventricular tachycardia (SVT).
- **WHY:** Adenosine has an ultra-short half-life of roughly 10 seconds; slow injection, backflow up unclamped IV tubing, or a delayed flush causes the drug to break down in peripheral blood or tubing before reaching the AV node, resulting in failed rhythm conversion.
- **PROOF:** The Resuscitation Coach (Marius) in 'ACLS Medications | ACLS Drugs', demonstrating the two-syringe proximal port technique: clamp tubing above, push Adenosine in 1-3 s while holding plunger pressure, rapidly flush 20 mL NS, and elevate the arm. ([source](https://www.youtube.com/watch?v=LEaTwBi7hR8))

### `SURG-220` — acls_adenosine_rhythm_indications (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT administer Adenosine expecting to convert atrial fibrillation, atrial flutter, or non-outflow-tract ventricular tachycardia, and NEVER push it without a continuous rhythm strip.
- **WHEN:** Evaluating or treating tachyarrhythmias where the underlying rhythm is atrial fibrillation, atrial flutter, monomorphic VT, or undifferentiated SVT.
- **WHY:** Adenosine only terminates reentry circuits involving the AV or sinus node (and rare ventricular outflow-tract VT) and will not convert AF, flutter, or standard VT; failing to record a continuous strip loses the diagnostic window created by transient AV block.
- **PROOF:** The Resuscitation Coach (Marius) in 'ACLS Medications | ACLS Drugs' detailing Adenosine's reentry-only conversion limits and mandatory continuous rhythm strip recording before, during, and after administration. ([source](https://www.youtube.com/watch?v=LEaTwBi7hR8))

### `SURG-221` — acls_atropine_av_block_and_arrest (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on Atropine for second-degree AV block type II, third-degree heart block, or routine PEA and asystole cardiac arrest resuscitation.
- **WHEN:** Managing high-degree infranodal AV blocks (Mobitz II or complete heart block) or non-shockable PEA/asystole arrests under AHA ACLS protocols.
- **WHY:** Atropine acts at the sinus and AV nodes and is ineffective for infranodal conduction blocks (second-degree type II and third-degree), while routine administration during PEA or asystole provides no therapeutic benefit and delays effective pacing or arrest interventions.
- **PROOF:** The Resuscitation Coach (Marius) in 'ACLS Medications | ACLS Drugs' noting Atropine's failure in second-degree type II and third-degree AV blocks and its removal from routine AHA PEA/asystole arrest recommendations. ([source](https://www.youtube.com/watch?v=LEaTwBi7hR8))

### `SURG-226` — iv_therapy_blood_compatibility (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER co-administer or prime blood products with any IV solution other than 0.9% normal saline (such as D5W or Lactated Ringer's).
- **WHEN:** Infusing packed red blood cells or other blood products through an intravenous line alongside maintenance or carrier fluids.
- **WHY:** Normal saline is the sole compatible isotonic crystalloid containing only water, sodium, and chloride; using dextrose or multi-electrolyte solutions like Lactated Ringer's risks red blood cell damage or clotting interactions inside the infusion line.
- **PROOF:** RegisteredNurseRN (Sarah) in 'IV Fluid Types & Uses Nursing IV Therapy' stating explicitly that normal saline is the only IV solution used to administer with blood. ([source](https://www.youtube.com/watch?v=NmWBzezefCk))

### `SURG-227` — iv_therapy_d5w_resuscitation_trap (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER administer 5% dextrose in water (D5W) for acute intravascular fluid resuscitation or hypovolemic shock.
- **WHEN:** Treating a patient requiring rapid extracellular/intravascular plasma expansion (such as hypovolemic shock, burns, or surgical blood loss).
- **WHY:** Although D5W is isotonic in the bag, the body rapidly metabolizes the dextrose, leaving low-osmolarity free water (hypotonic) that shifts out of the intravascular space instead of expanding plasma volume, while spiking blood glucose into hyperglycemia.
- **PROOF:** RegisteredNurseRN (Sarah) in 'IV Fluid Types & Uses Nursing IV Therapy' explaining why D5W starts isotonic, metabolizes its dextrose to become hypotonic free water, fails resuscitation, and induces hyperglycemia. ([source](https://www.youtube.com/watch?v=NmWBzezefCk))

### `SURG-228` — iv_therapy_lr_contraindications (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER infuse Lactated Ringer's (LR) in patients with liver disease or active lactic acidosis, and DO NOT give it in renal insufficiency without tracking potassium.
- **WHEN:** Selecting an isotonic crystalloid for patients presenting with hepatic failure, lactic acidosis, or impaired renal potassium clearance.
- **WHY:** The liver must convert LR's lactate into bicarbonate; in liver disease or lactic acidosis, exogenous lactate cannot be cleared and compounds the existing lactic acid load, while LR's potassium content risks dangerous hyperkalemia in renal insufficiency.
- **PROOF:** RegisteredNurseRN (Sarah) in 'IV Fluid Types & Uses Nursing IV Therapy' detailing LR's contraindications in liver disease and lactic acidosis plus hyperkalemia risk in renal insufficiency. ([source](https://www.youtube.com/watch?v=NmWBzezefCk))

### `SURG-231` — anticoagulation_hit_and_occult_bleeding (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER ignore downward-trending platelets on a heparin patient's CBC, and NEVER rely solely on visible bleeding while ignoring falling hemoglobin/hematocrit trends.
- **WHEN:** Monitoring serial complete blood counts (CBCs) for hospitalized patients receiving unfractionated heparin, enoxaparin, warfarin, or rivaroxaban.
- **WHY:** A falling platelet trend on heparin signals heparin-induced thrombocytopenia (HIT), which paradoxically drives increased pathological clotting rather than bleeding, while downward-trending Hgb/Hct indicates occult internal hemorrhage even when no outward bleeding is visible.
- **PROOF:** RegisteredNurseRN (Sarah) in 'Pharmacology Cardiovascular Drugs Nursing NCLEX Review' explaining HIT's paradoxical hypercoagulability on heparin and serial Hgb/Hct trend detection for occult internal bleeding. ([source](https://www.youtube.com/watch?v=dSIJz81DnYk))

### `SURG-241` — hypernatremia_tonicity_management (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER infuse pure free water intravenously without dextrose (such as D5W) to correct hypernatremia.
- **WHEN:** When administering intravenous free water to dilute serum sodium in a hypernatremic patient.
- **WHY:** Infusing pure water with zero osmolarity into the bloodstream creates an extreme hypotonic gradient across red blood cell membranes, causing rapid intracellular water influx until erythrocytes swell and burst (acute intravascular hemolysis).
- **PROOF:** Conan Liu, M.D. (Guide To IV Fluids) explaining that pure water without dextrose creates an osmotic imbalance across cell membranes that makes cells swell and pop open, requiring D5W instead. ([source](https://www.youtube.com/watch?v=nAg3bdadiHk))

### `SURG-243` — hypertonic_saline_dosing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT administer 100 mL boluses of 3% hypertonic saline for mild headache or nausea alone, or repeat boluses without reassessing after the expected 3 to 4 mEq/L rise.
- **WHEN:** When deciding whether to initiate or repeat 3% hypertonic saline 100 mL boluses in a hyponatremic inpatient.
- **WHY:** Giving 3% hypertonic saline for trivial symptoms or stacking unmonitored boluses risks overshooting the safe correction rate (each 100 mL raises Na+ ~3-4 mEq/L), precipitating cerebral osmotic injury and osmotic demyelination syndrome.
- **PROOF:** Conan Liu, M.D. (Guide To IV Fluids) restricting 100 mL 3% saline boluses to severe neurologic symptoms (confusion, altered mental status, seizures, coma) and evaluating after each 3-4 mEq sodium bump. ([source](https://www.youtube.com/watch?v=nAg3bdadiHk))

### `SURG-248` — icu_vasopressor_renal_perfusion (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT administer low-dose dopamine in an attempt to protect the kidneys or improve renal perfusion.
- **WHEN:** When managing critically ill ICU patients with suspected renal hypoperfusion where dopamine receptor activation is considered for kidney protection.
- **WHY:** Although dopamine activates renal D receptors, established clinical evidence shows zero renal perfusion benefit from low-dose dopamine while still exposing the patient to unwanted alpha-1, beta-1, and beta-2 adrenergic stimulation.
- **PROOF:** MedCram - Medical Lectures Explained CLEARLY ("Vasopressors Explained Clearly: Norepinephrine, Epinephrine, Vasopressin, Dobutamine...") explicitly states that despite controversy over dopamine receptor activation in the kidneys, recent clinical evidence shows there is no benefit to low-dose dopamine for renal perfusion ("so don't even bother"). ([source](https://www.youtube.com/watch?v=zf28Rjbu3VM))

### `SURG-249` — icu_vasopressor_dosing_units (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT dose D-prefix vasopressors (dopamine or dobutamine) in flat micrograms per minute instead of weight-based mcg/kg/min.
- **WHEN:** When ordering, verifying, or programming ICU infusion pump rates for dopamine or dobutamine.
- **WHY:** Unlike non-D catecholamines dosed in flat mcg/min, every D-prefix pressor or inotrope requires patient body weight in the rate calculation (mcg/kg/min); omitting weight produces an immediate order-of-magnitude underdose or overdose.
- **PROOF:** MedCram - Medical Lectures Explained CLEARLY ("Vasopressors Explained Clearly...") emphasizes the bedside rule that vasopressors beginning with the letter D (dopamine and dobutamine, e.g., 2–20 mcg/kg/min) are strictly weight-based in micrograms per kilogram per minute rather than flat mcg/min. ([source](https://www.youtube.com/watch?v=zf28Rjbu3VM))

### `SURG-250` — icu_vasopressor_dosing_units (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT apply weight-based mcg/kg/min dosing to non-D catecholamine pressors—phenylephrine (20–200 mcg/min), norepinephrine (5–30 mcg/min), epinephrine (1 to >5 mcg/min), or isoproterenol (0.5–30 mcg/min).
- **WHEN:** When setting up infusion rates for non-D adrenergic pressors, especially isoproterenol which shares dobutamine's strong beta-agonist profile without its weight-based naming pattern.
- **WHY:** Multiplying a flat mcg/min vasopressor dose by patient body weight (e.g., 70 kg) delivers a catastrophic catecholamine overdose, triggering extreme alpha-1 arteriolar vasoconstriction with end-organ ischemia or severe beta-1 tachyarrhythmias.
- **PROOF:** MedCram - Medical Lectures Explained CLEARLY ("Vasopressors Explained Clearly...") highlights that non-D adrenergic infusions are all dosed in flat micrograms per minute—specifically calling out that isoproterenol (0.5–30 mcg/min) does not begin with D and therefore is not weight-based. ([source](https://www.youtube.com/watch?v=zf28Rjbu3VM))

### `SURG-251` — icu_vasopressor_dosing_units (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT dose exogenous vasopressin in micrograms per minute or mcg/kg/min; administer it strictly in units per minute (0.01–0.04 units/min).
- **WHEN:** When initiating or titrating exogenous vasopressin (ADH) in ICU shock patients alongside catecholamine infusions.
- **WHY:** Vasopressin is calibrated in units per minute rather than micrograms; applying microgram-based catecholamine infusion conventions causes severe dosing errors and unopposed pure AVPR1A vasoconstriction.
- **PROOF:** MedCram - Medical Lectures Explained CLEARLY ("Vasopressors Explained Clearly...") explicitly distinguishes vasopressin from both flat mcg/min catecholamines and weight-based mcg/kg/min D-prefix agents, specifying its typical ICU dose as 0.01 to 0.04 units per minute. ([source](https://www.youtube.com/watch?v=zf28Rjbu3VM))

### `SURG-255` — icu_vasopressor_dosing_and_selection (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT confuse epinephrine (Adrenaline, 1 to >5 mcg/min) with norepinephrine (Levophed, 5–30 mcg/min) or run them at identical microgram-per-minute ranges.
- **WHEN:** When ordering, mixing, or titrating endogenous adrenal medullary catecholamines in acute ICU shock resuscitation.
- **WHY:** Epinephrine operates at a lower typical starting infusion range (1 to >5 mcg/min vs. norepinephrine's 5–30 mcg/min) and exerts substantially stronger beta-1 cardiac stimulation and beta-2 vasodilation alongside heavy alpha-1 constriction, altering both heart rate and vascular tone.
- **PROOF:** MedCram - Medical Lectures Explained CLEARLY ("Vasopressors Explained Clearly...") explicitly warns "epinephrine not norepinephrine," contrasting norepinephrine (Levophed, 5–30 mcg/min) against epinephrine (Adrenaline, 1 to >5 mcg/min, with 5/5 alpha-1, 4/5 beta-1, and 3/5 beta-2 activity and zero dopaminergic effect). ([source](https://www.youtube.com/watch?v=zf28Rjbu3VM))

### `SURG-265` — anesthesia_vaporizers (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER mount or activate a variable-bypass anesthetic vaporizer after tilting beyond limits or without a functional physical dual-vaporizer interlock and agent-specific keyed filler.
- **WHEN:** When installing, refilling, or operating volatile anesthetic vaporizers on an anesthesia machine backbar.
- **WHY:** Tilting spills liquid volatile anesthetic from the sump into the bypass gas chamber, delivering near-saturated vapor concentrations orders of magnitude above MAC and causing cardiovascular collapse; absent interlocks allow dual-agent administration, and unkeyed fills mix incompatible vapor-pressure agents.
- **PROOF:** APSF anesthesia workstation hazard reviews: vaporizer tilting spills liquid volatile anesthetic into the bypass chamber causing lethal overdose, while absent backbar interlocks or unkeyed fillers permit simultaneous multi-agent delivery or wrong-agent filling (e.g., desflurane vs sevoflurane). ([source](https://www.apsf.org/article/modern-anesthesia-machines-offer-new-safety-features/))

### `SURG-270` — cardiac_implantable_electronic_devices (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on multi-year projected pacemaker battery longevity curves or skip pre-implant telemetry checks on Medtronic Azure, Astra, Percepta, Serena, or Solara devices.
- **WHEN:** Implanting or scheduling follow-up intervals for Medtronic Azure, Astra, Percepta, Serena, or Solara pacemakers/CRT-Ps
- **WHY:** A ceramic capacitor leakage pathway creates an internal parasitic drain that bypasses gradual voltage decay, causing sudden total battery collapse within months of implant—or even while still sealed in sterile packaging—leaving pacing-dependent patients without output between routine visits.
- **PROOF:** FDA Safety Communication / RAPS report covering 24 pacemaker/CRT-P models (12 Azure/Astra, 12 Percepta/Serena/Solara): 3 adverse event complaints including 1 death, with failures occurring pre-implant in sterile packaging and at 5 and 9 months post-implant. ([source](https://www.raps.org/resource/fda-warns-of-battery-depletion-in-medtronic-pacema.html))

### `SURG-271` — cardiac_implantable_electronic_devices (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely solely on periodic in-clinic Elective Replacement Indicator (ERI) checks for 2010-2015 St. Jude/Abbott ICDs and CRT-Ds without continuous Battery Performance Alert monitoring.
- **WHEN:** Following patients implanted with Fortify, Quadra, or Unify ICD/CRT-D generators manufactured between January 2010 and May 2015
- **WHY:** Lithium cluster formation inside the battery induces rapid internal short circuits that collapse the normal multi-month ERI-to-end-of-service buffer, exhausting therapy capacity between scheduled clinic visits unless continuous algorithmic battery monitoring and vibratory alerts are enabled.
- **PROOF:** Abbott / St. Jude Medical October 2016 Global Battery Advisory and August 2017 / April 2018 firmware updates (Fortify, Fortify Assura, Quadra Assura, Unify, Unify Assura, Unify Quadra manufactured Jan 2010-May 2015) adding automated Battery Performance Alert detection and vibratory patient notification via Merlin@home. ([source](https://www.cardiovascular.abbott/us/en/patients/cardiovascular-device-patient-services/battery-advisory.html))

### `SURG-272` — cardiac_implantable_electronic_devices (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat apparently normal or inconclusive telemetry alone as proof of battery integrity in pacemaker-dependent patients with 2015-2019 Abbott Assurity or Endurity pacemakers.
- **WHEN:** Evaluating pacing-dependent patients carrying Abbott Assurity or Endurity pacemakers distributed from April 2015 through February 2019
- **WHY:** Moisture ingress into the pacemaker header causes electrical shorts that simultaneously accelerate battery depletion—shrinking the ERI-to-EOS window—and corrupt telemetry reporting, so clinicians may receive false or missing diagnostic alerts while pacing output fails.
- **PROOF:** FDA Class I Recall (initiated March 15, 2021): 61,973 U.S. Scalable Bradycardia Platform (Assurity and Endurity) devices distributed April 29, 2015 to February 20, 2019, with 135 complaints and 135 reported injuries linked to header moisture ingress. ([source](https://www.americanpatient.org/abbott-recalls-assurity-and-endurity-pacemakers/))

### `SURG-274` — smart_infusion_pumps (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER press START on an EHR auto-populated BD Alaris infusion without manually verifying live rate, dose, and volume against the current MAR after any system latency.
- **WHEN:** Using bidirectional EHR-to-pump automated programming workflows on BD Alaris Systems Manager with CCE Infusion Adapter
- **WHY:** System response delays cause Automated Programming Requests (APRs) to backlog in the CCE queue; when connectivity recovers, stale earlier APRs flush to the bedside PCU and overwrite or pre-populate obsolete titration rates and volumes, causing over- or under-infusion if blindly accepted.
- **PROOF:** FDA Class I Recall (initiated Feb 18, 2025): BD Alaris Systems Manager (v12.5.1, v12.5.2, and prior v4.33-v12.3) paired with Care Coordination Engine (CCE) Infusion Adapter v1.7.2, remediated by upgrading CCE Adapter to v1.7.3 and removing duplicate Systems Manager installs. ([source](https://www.fda.gov/medical-devices/medical-device-recalls-and-early-alerts/infusion-pump-software-correction-becton-dickinson-and-company-bd-issues-correction-bd-alaris))

### `SURG-275` — smart_infusion_pumps (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT use Delay Options on BD Alaris PCU 8000/8015 when Keep-Vein-Open patency is required, or run critical infusions on battery without AC power and active observation.
- **WHEN:** Programming continuous, delayed, or custom-concentration high-alert infusions on BD Alaris PCU Model 8000/8015 with Guardrails Suite MX
- **WHY:** Delay Options omit KVO flow causing silent line thrombosis or therapy interruption, System Error 255-XX-XXX locks clinicians out of editing active settings mid-infusion, and Low Battery Alarm firmware faults allow the pump to power off and halt therapy without sounding a low-battery warning.
- **PROOF:** FDA Class I Recall (RES #178655, initiated Feb 4, 2020; remediated July 29, 2021 via v12.1.2) for CareFusion/BD Alaris PCU 8000 (<=v9.5) and 8015 (<=v12.1.0), citing Error 255-XX-XXX edit lockouts, missing KVO on Delay Options, Low Battery Alarm failure, and medium-priority KVO alarms. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfRES/res.cfm?id=178655))

### `SURG-276` — smart_infusion_pumps (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER clear a tubing occlusion on a BD Alaris Model 8100 with patient flow open, or infuse <1 mL/h critical drugs through restrictive LVP infusion sets.
- **WHEN:** Delivering <1 mL/h infusions, <=5 mL boluses, or clearing occlusions on BD Alaris Model 8100 LVP sets with check valves, filters, or microbore tubing
- **WHY:** Restrictive set components combined with hydrostatic head height (>21 in above or below pump) or >50 mmHg pressure settings cause undetected under-infusion and delayed occlusion alarms; releasing an occlusion without clamping patient flow and venting via a stopcock injects a pressurized Post-Occlusion Bolus Volume surge.
- **PROOF:** FDA Class I Recall (August 19, 2026 BD/CareFusion letter, field action MMS-25-5311) for BD Alaris Pump Module Model 8100 infusion sets up to Guardrails v12.6: cites severe inaccuracy <1 mL/h and <=5 mL bolus, >21 in head-height limit, >50 mmHg selectable pressure restriction <10 mL/h, and Post Occlusion Bolus Volume surges. ([source](https://www.fda.gov/medical-devices/medical-device-recalls-and-early-alerts/infusion-set-recall-bd-and-carefusion-303-inc-remove-bd-alaris-pump-infusion-sets))

### `SURG-277` — smart_infusion_pumps (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT program a 10 mL or larger syringe below the Minimum Recommended Flow Rate on Baxter Novum IQ Syringe Pumps, or assume a blank Run screen means stopped delivery.
- **WHEN:** Operating Baxter Novum IQ Large Volume or Syringe Pumps for low-rate critical or high-risk medication infusions
- **WHY:** Programming >=10 mL syringes below the minimum flow threshold triggers false motor movement system errors that halt infusion, while a UI software defect blanks the Run screen during active delivery—requiring specific tubing/syringe reseating steps before power-cycling to avoid unmonitored dosing interruptions.
- **PROOF:** FDA Class I Recall (RES #215482, August 4, 2025 Urgent Medical Device Correction) for Baxter Novum IQ LVP and Syringe Pump (Product Code 40700BAX, all serial numbers), specifying load-point 3/4 reseating, syringe reload, and minimum flow-rate restrictions for >=10 mL syringes. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfRES/res.cfm?id=215482))

### `SURG-280` — post_anesthesia_airway_safety (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER unclamp, flush, or reuse an IV line that previously infused a neuromuscular blocker after extubation without first flushing or replacing the line prior to extubation.
- **WHEN:** Transitioning neuromuscular-blocker-treated surgical or ICU patients through extubation into PACU or step-down care
- **WHY:** Clamped IV extension tubing and manifold dead-space retain an active bolus of paralytic after the pump is stopped; subsequent flushing for routine analgesia or line-patency checks in PACU injects an unmonitored paralyzing dose into a newly extubated patient.
- **PROOF:** ISMP NurseAdviseERR (Vol. 14 Issue 8, Aug 2016) reported a PACU patient who developed acute paralysis, apnea, and SpO2 40% ~2 minutes after a nurse unclamped and flushed a right-arm IV line containing residual rocuronium, plus an ICU post-extubation vecuronium bag mistaken for KCl causing re-intubation for 6 hours. ([source](https://www.ismp.org/sites/default/files/attachments/2018-03/NurseAdviseERR201608.pdf))

### `SURG-282` — high_alert_medication_safety (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT apply opaque uniform shrink-wrap sleeves over NMBA vials or store uncapped or loose NMBA vials inside general ward, trauma, or nursery refrigerators.
- **WHEN:** Storing, refrigerating, or visually differentiating neuromuscular blocking agent vials across hospital pharmacies and clinical units
- **WHY:** Removing colored caps reduces vials to identical clear glass and white powder, while uniform shrink-wrap warning sleeves homogenize different drugs into identical silhouettes and obscure critical concentration text; loose OR vials returned to general refrigerators repeatedly cause fatal vaccine swaps.
- **PROOF:** ISMP NurseAdviseERR (Vol. 14 Issue 8, Aug 2016) documented fatal infant atracurium mix-ups with hepatitis B vaccine in a nursery refrigerator, ED pancuronium given instead of influenza vaccine, and near-identical uncapped NOVAPLUS flumazenil/vecuronium and Mylan vecuronium/vancomycin vials. ([source](https://www.ismp.org/sites/default/files/attachments/2018-03/NurseAdviseERR201608.pdf))

### `SURG-300` — infusion_delivery_physics (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume bi-directional smart-pump-to-EHR auto-programming guarantees safe delivery of secondary (IV piggyback) medications without verifying bag head-height differential and roller-clamp state.
- **WHEN:** An intermittent secondary medication is hung into the upper Y-port of a primary infusion set on a pump lacking automated secondary flow management.
- **WHY:** EHR auto-programming prevents rate/dose transcription errors yet cannot sense fluid-column head-height physics: failing to hang the primary bag lower than the secondary bag eliminates the pressure differential, causing both fluids to co-infuse unpredictably, stalling delivery, or infusing a high-alert drug far too fast.
- **PROOF:** ISMP 2020 Smart Infusion Pump Guidelines (citing Cassano-Piché et al. 2012 & Pinkney et al. 2014): ISMP MERP analyses confirmed secondary infusions ran too fast or stayed completely uninfused despite accurate smart-pump programming; additionally, 31% of surveyed neonatal/pediatric nurses used the same parenteral pump for enteral feedings. ([source](https://www.ismp.org/system/files/resources/2020-10/ISMP176C-Smart%20Infusion%20Pumps-100620.pdf))

### `SURG-314` — vascular_access_air_embolism (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER remove an internal jugular or subclavian central venous catheter with the patient upright or without immediately sealing the exit site with an airtight occlusive dressing
- **WHEN:** When withdrawing any internal jugular or subclavian central venous catheter in a spontaneously breathing patient
- **WHY:** Upright posture drops central venous pressure below atmospheric pressure during inspiration, drawing up to 200–300 mL of air within seconds through the open tract into the right ventricle (causing air-lock shock) or across a patent foramen ovale into cerebral/coronary arteries.
- **PROOF:** 2014 AHRQ WebM&M (Michelle Feil): a 27-year-old man whose right IJ CVC was removed upright without an occlusive dressing developed a neck "whistling sound" and acute hypoxia requiring 15 L O2 30 min post-discharge; CVC air embolism carries 23%–50% mortality, 200–300 mL is fatal in seconds, and ~25% of adults have a PFO enabling paradoxical stroke/MI. ([source](https://psnet.ahrq.gov/web-mm/cvc-removal-procedure-any-other))

### `SURG-320` — robotic_electrosurgery_insulation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on unaided visual inspection of reusable robotic monopolar scissors shafts after reprocessing to rule out distal dielectric insulation breakdown.
- **WHEN:** When preparing reprocessed da Vinci EndoWrist Hot Shears (8 mm Monopolar Curved Scissors) for laparoscopic or robotic abdominal/pelvic surgery.
- **WHY:** Repeated sterilization and mechanical stress open sub-visual micro-cracks confined to the 1 cm shaft segment proximal to the scissor blades, leaking monopolar current onto adjacent bowel without tactile feedback and causing delayed thermal perforation.
- **PROOF:** Intuitive Surgical Urgent Medical Device Notification 2955842-05-07-2013-005 (May 8, 2013) warned users of da Vinci 8 mm Monopolar Curved Scissors (parts 420179-09/-10 and 400179-09/-10) that reprocessing-induced micro-cracks in a 1 cm distal shaft zone may not be visible. ([source](https://fm.cnbc.com/applications/cnbc.com/resources/editorialfiles/2013/05/10/UrgentDaVinci.pdf))

### `SURG-321` — robotic_electrosurgery_energy (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT activate monopolar cautery pedals when robotic scissor tips are out of tissue contact ("air-firing") or exceed the instrument's 3 kV cautery limit.
- **WHEN:** When energizing da Vinci EndoWrist monopolar instruments inside narrow pelvic or abdominal cavities near non-target bowel walls.
- **WHY:** Open-circuit activation and high-voltage ESU settings spike peak voltage above 3 kV, forcing electrical arcs across distal shaft micro-cracks onto tissue resting behind the cannula or endoscope outside the magnified 3D field of view.
- **PROOF:** Intuitive Surgical Field Notification 2955842-05-07-2013-005 Attachment A (2013) bans air-firing, warns exceeding max ESU settings breaches the 3 kV limit causing arcs and alternate-site burns, and mandates surveying tissue behind the cannula outside the camera view. ([source](https://fm.cnbc.com/applications/cnbc.com/resources/editorialfiles/2013/05/10/UrgentDaVinci.pdf))

### `SURG-324` — transfusion_haemovigilance (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT draw two pre-transfusion group-check blood tubes during the same venipuncture episode or stagger their lab dispatch to satisfy a two-sample policy.
- **WHEN:** When a first-time transfusion candidate has no historical ABO group on record and staff try to avoid a second phlebotomy stick.
- **WHY:** Collecting two tubes in a single session from a misidentified patient or labeling both away from the bedside duplicates the Wrong-Blood-in-Tube (WBIT) error across both specimens, generating two concordant false ABO types that defeat the lab check.
- **PROOF:** SHOT Bite No. 10 (June 2018) documents a 60s CABG patient transfused four units of group A D-positive red cells who returned 14 days later with renal impairment and falling Hb typing as true group O D-positive because the original sample was taken from the wrong patient. ([source](https://www.isbtweb.org/static/3eb8fbe3-e3f0-4ba9-80d6a47ca24e3a2b/EN-2018-Why-2-Samples-SHOT.pdf))

## Tier A — Empirical Failure Modes & Postmortems (41)

### `SURG-316` — fibrin_sheath_air_embolism (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT omit an airtight occlusive dressing after removing a long-dwelling (>24 h to weeks) CVC even when Trendelenburg positioning and gauze pressure are used
- **WHEN:** When removing a central venous catheter indwelling for >24 hours to weeks or encountering withdrawal resistance/vein thrombosis
- **WHY:** A rigid endothelialized fibrin sheath forms around indwelling catheters and splints open a persistent dermis-to-vein fistula even after catheter extraction and head-down positioning, admitting breath-synchronous venous air bubbles for >24 hours until sealed with an air-occlusive dressing.
- **PROOF:** 2013 Case Rep Crit Care (PMC4010003, University Hospital of Padova): removing a 28-day left IJ CVC in head-down position with gauze pressure caused persistent shock (BP 86/40 mmHg, PaO2/FiO2 146); echo and CT >24 hours later proved a persistent fibrin sheath fistula from dermis to thrombosed IJ vein streaming breath-synchronous air bubbles into the right heart until sealed airtight. ([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC4010003/))

### `SURG-023` — surgical_safety_operations (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not deploy a surgical safety checklist across a hospital or surgical system without executive CEO-level sponsorship and a joint leadership triad of surgeon, anesthesiologist, and nurse leaders.
- **WHEN:** Implementing a surgical checklist across a surgical system performing 3,000 to 30,000 operations per year.
- **WHY:** Checklists depend on cross-role pre-case planning (e.g., verifying blood readiness at the start of the day), humility, and procedural discipline; without CEO-level authority clearing institutional hurdles and teaching surgeons, anesthesiologists, and nurses together with ongoing auditing, cultural resistance blocks adoption and forfeits reductions in mandatory nursing overtime and nurse turnover.
- **PROOF:** Atul Gawande, "The Power of Checklists (Part 2)" (AHA Health Forum Leadership Summit), citing Kaiser system adoption outcomes. ([source](https://www.youtube.com/watch?v=CGwOMM896Po))

### `SURG-130` — clinical_shift_handoffs (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT multiply clinical shift handoffs unnecessarily (such as splitting 24-hour coverage into 8-hour handoff chains) without strict structured transfer controls.
- **WHEN:** When staffing continuous inpatient coverage and transitioning acute patient responsibility across day, evening, and night clinical teams.
- **WHY:** Every extra handoff operates like a game of telephone in which subtle clinical details are dropped, care directions are mangled, and cumulative iatrogenic risk compounds with each transition between providers.
- **PROOF:** HN Veteran TuringNYC in 'Researchers: Medical errors now third leading cause of death in US' comparing four sequential 8-hour shift handoffs to a game of telephone where patient details are lost and risk accrues. ([source](https://news.ycombinator.com/item?id=12772943))

### `SURG-137` — ehr_integration_strategy (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER demonstrate a novel clinical workflow or chart-auditing product in full technical detail to an incumbent EHR's technical services team (e.g., Epic TS) before securing binding customer contracts.
- **WHEN:** When building SMART on FHIR or HL7 third-party clinical tools and engaging an incumbent hospital EHR vendor for integration guidance during active hospital sales cycles.
- **WHY:** The incumbent's technical services staff can immediately recognize how to replicate your workflow natively using built-in flowsheets and simple rules, prompting hospital prospects to freeze your rollout and buy the cheaper native clone instead.
- **PROOF:** HN Veteran cmiles74 in 'Launch HN: WorkDone (YC X25) – AI Audit of Medical Charts' recounting paying an Epic TS engineer who watched their SMART on FHIR demo, replicated it natively with flowsheets and logic, and undercut their pending deal. ([source](https://news.ycombinator.com/item?id=44063000))

### `SURG-138` — clinical_software_procurement (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT pitch a new clinical platform or EHR directly to full hospital purchasing departments on superior UI or AI features before completing ONC Health IT Certification and baseline procurement checklists.
- **WHEN:** When commercializing a new EHR, clinical charting, or diagnostic workflow system targeting US health systems.
- **WHY:** Hospital procurement committees automatically disqualify any system missing ONC certification and hundreds of baseline regulatory checklist items regardless of UI quality, burning years of runway unless you first wedge into a niche ambulatory specialty.
- **PROOF:** HN Veteran nradov in 'Launch HN: WorkDone (YC X25) – AI Audit of Medical Charts' explaining that hospital purchasing requires years of ONC certification and baseline checklist compliance before UI/capability improvements even matter, recommending niche ambulatory entry first. ([source](https://news.ycombinator.com/item?id=44063000))

### `SURG-139` — emergency_department_charting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on quarterly email newsletters or unassisted physician memory in the emergency department to capture critical care time, HEART scores, and insurer-specific billing elements.
- **WHEN:** When emergency physicians chart high-acuity encounters across heavily customized hospital EHR deployments under severe shift time pressure.
- **WHY:** Providers lack real-time visibility into insurer-varying reimbursement rules and face overwhelming clinical load, so passive quarterly reminders fail to prevent daily omissions of critical care time and risk scores that distort both clinical records and billing.
- **PROOF:** HN Veteran jmcgough (former ED scribe and SWE) in 'Launch HN: WorkDone (YC X25) – AI Audit of Medical Charts' observing daily missed critical care time, missing HEART scores, and blind billing errors across customized Epic instances. ([source](https://news.ycombinator.com/item?id=44063000))

### `SURG-149` — shock_index_occult_shock (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER dismiss early shock based on a normal-looking blood pressure without checking the Shock Index (heart rate divided by systolic blood pressure).
- **WHEN:** When evaluating an acutely ill patient with tachycardia whose standalone systolic blood pressure has not yet overtly crashed.
- **WHY:** Relying on systolic blood pressure alone misses compensated hypoperfusion; a Shock Index of 0.7 or above reveals occult shock before overt hypotension and end-organ infarction manifest.
- **PROOF:** Amal Mattu (Hippo EM, '5 Common Errors in Shock') emphasized that emergency physicians routinely overlook the Shock Index (HR / SBP, normally less than 0.7) long utilized in critical care. ([source](https://www.youtube.com/watch?v=4U0K1qVcLlA))

### `SURG-156` — cardiac_arrest_capnography_monitoring (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER manage an intubated cardiac arrest resuscitation without continuous waveform end-tidal CO2 (EtCO2) monitoring running throughout the arrest.
- **WHEN:** When conducting resuscitation and mechanical ventilation during an intubated cardiac arrest.
- **WHY:** Without continuous waveform EtCO2 throughout the arrest, the resuscitation team loses immediate verification that the endotracheal tube remains seated and that the ventilator is successfully delivering breaths during active compressions.
- **PROOF:** Scott Weingart (EMCrit, 'The New Intra-Arrest from SMACCgold') stressed that continuous waveform EtCO2 must run for the entirety of the arrest, including confirming that ventilator delivery under high peak pressure limits is actually working. ([source](https://www.youtube.com/watch?v=jKNFAfC7tB8))

### `SURG-158` — intra_arrest_stemi_pci (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT keep a witnessed intra-arrest STEMI patient in the ED waiting for ROSC instead of transporting to the cath lab with ongoing mechanical CPR.
- **WHEN:** A patient arrests in front of the team after a 12-lead ECG confirms an acute STEMI and a mechanical CPR device is available.
- **WHY:** Patient recovery hinges on opening the occluded coronary vessel as rapidly as possible; delaying catheterization while waiting for ROSC wastes salvageable myocardium when continuous mechanical CPR permits PCI during active arrest.
- **PROOF:** EMCrit ('The New Intra-Arrest from SMACCgold') noting that patients who arrest in front of you with a 12-lead-confirmed STEMI must go to the catheterization lab with mechanical CPR running. ([source](https://www.youtube.com/watch?v=jKNFAfC7tB8))

### `SURG-161` — resuscitation_team_cognitive_briefing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT plan or brief your resuscitation team beyond the immediate first 5 to 10 minutes during a pre-arrival critical care huddle.
- **WHEN:** Conducting a 30-second to 5-minute pre-arrival team briefing for a crashing trauma, cardiac arrest, or massive GI bleed patient.
- **WHY:** Teams in complex resuscitations have limited working-memory bandwidth; projecting downstream steps too far ahead causes cognitive overload and makes execution of immediate life-saving actions in the first 5 minutes more error-prone.
- **PROOF:** Dr. Chris Hicks on EM Cases Episode 83 ('5 Critical Care Controversies from SMACC Dublin'), detailing pre-arrival mental modeling for an incoming massive upper GI bleed in shock. ([source](https://www.youtube.com/watch?v=uDOsrjSExFY))

### `SURG-165` — septic_shock_early_vasopressors (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER withhold or delay starting norepinephrine after 1 to 3 liters of fluid in septic shock out of fear that starting a pressor commits the patient to the ICU.
- **WHEN:** Treating an emergency department septic shock patient who remains hypotensive or hypoperfused after an initial 1 to 3 liters of fluid.
- **WHY:** Treating norepinephrine as an irreversible ICU-escalation trigger forces clinicians to substitute excessive crystalloids for lost vascular tone; early norepinephrine often stabilizes shock so fast that fluids stop and patients wean off pressors within 6 hours to a ward bed.
- **PROOF:** Dr. Scott Weingart on EM Cases Episode 83 ('5 Critical Care Controversies from SMACC Dublin'), criticizing the false 'Damocles cutoff' surrounding ED norepinephrine initiation. ([source](https://www.youtube.com/watch?v=uDOsrjSExFY))

### `SURG-198` — preoperative_cardiac_risk_stratification (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat asymptomatic or preserved-ejection-fraction heart failure patients as normal-risk surgical candidates based on a 30-day symptom cutoff.
- **WHEN:** When clearing a patient with an active heart failure history (inpatient admission or two outpatient cardiology visits within 3 years) who has no symptoms within 30 days of elective noncardiac surgery.
- **WHY:** In the >600,000-case VASQIP cohort, 87% of active heart failure patients had no symptoms within 30 days and failed to trigger the ACS risk calculator definition, yet asymptomatic patients and those with preserved LVEF still had elevated 90-day mortality (4.88% crude, adjusted OR 1.51, rising to 8.34% and OR 2.35 in severely reduced LVEF).
- **PROOF:** Stanford Surgery talk by Ben Lerman analyzing >600,000 VA Surgical Quality Improvement Program elective noncardiac surgeries (2009–2016), showing 87% of active HF patients lacked 30-day symptoms yet still suffered elevated 90-day mortality even with preserved EF. ([source](https://www.youtube.com/watch?v=cI1SyxA_Toc))

### `SURG-199` — ambulatory_surgery_patient_selection (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume low-risk ambulatory outpatient surgery eliminates excess postoperative mortality in patients with documented heart failure.
- **WHEN:** When scheduling an ASA 3 or ASA 4 patient with documented heart failure—even if asymptomatic or with preserved ejection fraction—for a same-day ambulatory procedure without inpatient admission.
- **WHY:** While general-population 90-day mortality after ambulatory surgery is 0.42%, heart failure patients suffer a fivefold higher crude 90-day mortality of 2% (nearly twofold adjusted odds ratio) across both symptomatic and asymptomatic/preserved-EF subgroups, with no national society guidelines governing ambulatory HF candidacy.
- **PROOF:** Stanford Surgery talk by Ben Lerman on the VASQIP ambulatory surgery subset, where 72% of heart failure patients were ASA 3 and 23% were ASA 4 and mortality jumped fivefold despite same-day discharge. ([source](https://www.youtube.com/watch?v=cI1SyxA_Toc))

### `SURG-245` — maintenance_iv_fluid_rate_selection (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT blindly apply the surgical 4-2-1 maintenance fluid rate rule to elderly, frail, or medically ill inpatients.
- **WHEN:** When ordering NPO maintenance IV fluid rates for geriatric, frail, or multimorbid general-medicine inpatients.
- **WHY:** The 4-2-1 formula produces high hourly fluid rates calibrated for young, resilient surgical physiology, but overwhelms compromised cardiac and renal reserve in frail medical patients, precipitating acute volume overload and heart failure.
- **PROOF:** Conan Liu, M.D. (Guide To IV Fluids) warning that the 4-2-1 rule suits young healthy surgical patients but causes volume overload in elderly/frail medical patients, who should start around 50-75 cc/hr instead. ([source](https://www.youtube.com/watch?v=nAg3bdadiHk))

### `SURG-246` — inpatient_fluid_order_stewardship (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER order continuous maintenance IV fluids (such as 125 cc/hr) without explicitly programming a hard end time (10, 12, or 24 hours).
- **WHEN:** When placing initial maintenance IV fluid orders on hospital admission or for temporary NPO status.
- **WHY:** Open-ended maintenance orders are routinely forgotten across shift changes and multi-day stays, silently accumulating up to +20 liters of positive fluid balance that causes severe generalized edema and iatrogenic heart failure.
- **PROOF:** Conan Liu, M.D. (Guide To IV Fluids) recounting patients left on open-ended 125 cc/hr fluids for 5 days ending up +20 L positive with severe edema and heart failure, urging 10-24h end times on every order. ([source](https://www.youtube.com/watch?v=nAg3bdadiHk))

### `SURG-287` — maternity_retained_objects (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat delivery-suite and maternity-theatre swab reconciliations as continuous when transferring a postpartum patient between birth rooms and operating theatres.
- **WHEN:** Managing vaginal packing or perineal repair swabs across transitions from a labour/delivery room into an obstetric operating theatre.
- **WHY:** Swabs inserted in the delivery room are frequently placed without formal theatre count-board entry, and once saturated with blood they visually blend into vaginal tissue and clots. When the patient moves to theatre under acute hemorrhage or repair urgency, the theatre team starts its count from zero—creating a structural blind spot where pre-transfer swabs are never reconciled at all.
- **PROOF:** HSIB national investigation 'Detection of retained vaginal swabs and tampons following childbirth' (June 2021): vaginal swabs were the single most frequently reported category of retained foreign objects, driven by count-board variations between delivery suites and maternity theatres plus swab designs indistinguishable once blood-soaked, leaving women with delayed diagnosis, severe pain, and infection days after discharge. ([source](https://www.hssib.org.uk/patient-safety-investigations/detection-of-retained-vaginal-swabs-and-tampons-following-childbirth/investigation-report/))

### `SURG-295` — medical_device_connectors (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER deploy non-interconnectable ISO 80369 connectors (ENFit/NRFit) through a prolonged 'burn-down' of legacy Luer stock bridged by universal transition adapters without strict adapter quarantine.
- **WHEN:** A facility phases in ISO 80369 enteral or neuraxial sets while legacy Luer tubing remains on unit shelves and bridging adapters are stocked at the bedside to prevent therapy delays.
- **WHY:** Bridging adapters are introduced to maintain supply continuity, yet keeping Luer-to-ISO adapters freely accessible restores the exact mechanical cross-connection pathway between incompatible routes while adding unfamiliar multi-piece assembly steps and false confidence that conversion is complete.
- **PROOF:** The Joint Commission Sentinel Event Alert Issue 53 (August 20, 2014, 'Managing Risk During Transition to New ISO Tubing Connector Standards'): warns that depleting legacy Luer supplies alongside temporary bridging adapters after the Oct 2014 rollout preserves fatal cross-connection risk across hospital, long-term care, and home-care transitions. ([source](https://www.infectioncontroltoday.com/view/joint-commission-alerts-organizations-tubing-misconnection-risks))

### `SURG-301` — infusion_safety_auditing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER include a generic 'IV Fluid, No Drug' entry in a smart-pump DERS drug library without periodic bedside line-to-screen audits matching the physical bag to the selected library entry.
- **WHEN:** Hospital quality dashboards track high DERS compliance rates (>95%) via pump log downloads while frontline nurses face programming friction or unlisted infusions.
- **WHY:** Generic catch-all DERS entries create a compliance illusion: nurses under time pressure select 'IV Fluid, No Drug' to infuse active medications without triggering drug-specific limits, making automated CQI compliance reports look healthy while true dose-error protection is silently bypassed.
- **PROOF:** ISMP 2020 Smart Infusion Pump Guidelines (Section 1.6 & 2017–2018 Surveys of >1,000 clinicians): ISMP explicitly warns that an 'IV Fluid, No Drug' DERS entry lets users administer unguarded medication infusions while logging 100% DERS compliance; in surveys, 74% of organizations lacked analytics to detect risky pump workarounds such as unnecessary bedside dilution. ([source](https://www.ismp.org/system/files/resources/2020-10/ISMP176C-Smart%20Infusion%20Pumps-100620.pdf))

### `SURG-302` — medical_device_interoperability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER deploy wireless smart-pump-to-EHR auto-documentation or circulate rental infusion pumps without unique per-channel barcode serial verification and cached-data wiping.
- **WHEN:** Pump channels are tagged with facility barcode labels for EHR interoperability or short-term rental pumps arrive from external vendors during high-census surges.
- **WHY:** Automated charting induces blind trust in EHR infusion records; if one channel barcode ID resolves to two physical pumps, the EHR silently records conflicting rates on a high-alert drip, while unwiped rental pumps inject prior hospitals' alert histories into local CQI drug-library decisions.
- **PROOF:** ISMP 2020 Smart Infusion Pump Guidelines (Sections 1.16 & 5.14, citing 2017 ISMP Alert Vol. 22 Issue 24): a single duplicated pump-channel barcode linked to more than one physical pump caused simultaneous EHR auto-documentation of IV insulin at two conflicting rates (3 mL/h and 60 mL/h); rental pumps with unwiped logs also contaminate local CQI metrics and expose residual PHI. ([source](https://www.ismp.org/system/files/resources/2020-10/ISMP176C-Smart%20Infusion%20Pumps-100620.pdf))

### `SURG-304` — clinical_radiopathology (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER continue fractionated pelvic radiotherapy or dismiss prolonged acute diarrhea as normal reaction or comorbidity without immediate physical phantom dose verification.
- **WHEN:** When multiple radiotherapy patients on a shared planning workflow develop severe early diarrhea, hematochezia, or mucosal ulceration mid-course.
- **WHY:** Rapidly dividing intestinal crypt cells cross tolerance thresholds (TD 5/5 = 45-50 Gy for colon/small intestine) within weeks when per-fraction dose doubles; reviewing paper charts without phantom measurements allows cumulative exposure to exceed TD 50/5 (>65-80 Gy), causing fatal mucosal-barrier collapse and bacterial sepsis.
- **PROOF:** ION Panama oncologists observed unusually prolonged diarrhea in Nov-Dec 2000 and asked physicists to review charts, but chart checks missed the TPS bug and therapy continued until March 2001; Patient #8 died 3 weeks post-treatment (115 Gy 2-Gy-eq) and Patients #3 and #5 died at 12 and 10 weeks (140 Gy and 119 Gy 2-Gy-eq) from destroyed bowel mucosa, cecal perforation, and septic shock (IAEA STI/PUB/1114, 2001). ([source](https://www-pub.iaea.org/MTCD/Publications/PDF/Pub1114_scr.pdf))

### `SURG-180` — dsi_ketamine_dissociation_dosing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT administer large upfront boluses of ketamine (> 1 mg/kg initial) for Delayed Sequence Intubation (DSI) dissociation; give 1 mg/kg, wait seconds, and only add 0.5 mg/kg if needed.
- **WHEN:** Dissociating an agitated, combative hypoxemic patient with ketamine to allow pre-oxygenation and positioning during Delayed Sequence Intubation.
- **WHY:** A 1 mg/kg dose reaches the brain and induces calm dissociation with preserved airway reflexes and respiratory drive within one circulatory time; oversized upfront doses confer no faster onset while triggering dose-dependent complications like profuse hypersalivation that foul laryngoscopy.
- **PROOF:** Dr. Scott Weingart (Coda Change, 'Emergent Intubation Resequenced') specifies starting DSI at 1 mg/kg ketamine because full dissociation occurs within one circulatory time (seconds), whereas higher doses provoke dose-dependent hypersalivation. ([source](https://www.youtube.com/watch?v=yDfw95e2Qkc))

### `SURG-182` — resuscitation_bay_cpap_setup (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on ICU ventilators or unfamiliar dedicated CPAP machines in the resuscitation bay for emergency CPAP pre-oxygenation when a PEEP-valved BVM over a nasal cannula is safer and simpler.
- **WHEN:** Delivering rapid PEEP/CPAP pre-oxygenation (titrating 0 -> 5 -> 10 -> 15 cmH2O) to a patient failing a non-rebreather during DSI in a high-stress resuscitation bay.
- **WHY:** Full ventilators and unfamiliar CPAP rigs introduce setup delays and technical configuration errors under resuscitation pressure, whereas placing a high-flow nasal cannula beneath a two-hand-sealed BVM with an exhalation PEEP valve (without squeezing the bag) delivers instant titratable CPAP and forces direct continuous observation of the patient.
- **PROOF:** Dr. Scott Weingart (Coda Change, 'Emergent Intubation Resequenced') states he stopped recommending resus-bay ventilators for pre-oxygenation after road-testing across many institutions revealed unacceptable technical error rates compared to a nasal cannula under a two-hand-sealed BVM with a PEEP valve. ([source](https://www.youtube.com/watch?v=yDfw95e2Qkc))

### `SURG-192` — surgical_consult_signal_filtering (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT recite every individual normal vital sign (HR, BP, RR, SpO2) or full normal electrolyte breakdown during an initial consult presentation.
- **WHEN:** When presenting a hemodynamically stable consult patient whose baseline vital signs and basic metabolic panel are unremarkable.
- **WHY:** Flooding the listener with uninformative normal numbers wastes scarce decision time and obscures the abnormal findings needed to narrow the differential; summarize as 'reassuring vital signs' or 'BMP within normal limits' while keeping exact numbers ready if asked.
- **PROOF:** Dr. Eric Pearson (citizensurgeon, 'How to Present a Patient: What Your Attending Wants to Hear') contrasting HR 73 / BP 118/75 / RR 12 / SpO2 98% and full BMP electrolyte dumps against targeted differential-driving reporting. ([source](https://www.youtube.com/watch?v=bZru9zdh84s))

### `SURG-195` — preoperative_social_history (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT skip asking and reporting religious blood-product refusals (such as Jehovah's Witness status) or pediatric custody/living arrangements (both parents vs. foster care) in the social history.
- **WHEN:** When taking and presenting the social history for a surgical consult or pediatric operative candidate.
- **WHY:** Failing to surface blood-product restrictions preoperatively leaves the surgical team unprepared for difficult intraoperative transfusion and hemostasis decisions, while omitting living or foster care status obscures safe postoperative discharge and caregiver planning.
- **PROOF:** Dr. Eric Pearson (citizensurgeon, 'How to Present a Patient: What Your Attending Wants to Hear') highlighting Jehovah's Witness blood-product decisions and pediatric living/foster care situations in social history. ([source](https://www.youtube.com/watch?v=bZru9zdh84s))

### `SURG-196` — surgical_physical_exam_reporting (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT summarize the general exam as 'normal' or delay the physical exam of the consult's target body system behind unrelated exam findings.
- **WHEN:** When reporting physical examination findings for a focused surgical consult (such as acute abdominal pain in suspected appendicitis).
- **WHY:** Saying 'the patient looked normal' conveys zero clinical context, and delaying the target-organ exam hides urgent operative cues-such as vital-sign trends (worsening tachycardia or fluid-responsive hypotension) and whether the abdomen is soft, rigid with peritonitis, or shows McBurney's/Rovsing's signs.
- **PROOF:** Dr. Eric Pearson (citizensurgeon, 'How to Present a Patient: What Your Attending Wants to Hear') instructing trainees to replace 'normal' with vital-sign trends and lead immediately with the consult-relevant abdominal exam. ([source](https://www.youtube.com/watch?v=bZru9zdh84s))

### `SURG-212` — spinal_immobilization_transport (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave a trauma patient immobilized on a rigid long spine board longer than needed for extrication and initial transfer.
- **WHEN:** Once a trauma patient with suspected spinal injury has been extricated and transferred onto a hospital stretcher or resuscitation bed.
- **WHY:** Conflating spinal motion restriction with prolonged backboard immobilization subjects patients to high focal skin pressure over bony prominences, causing preventable pressure ulceration and pain without providing superior spinal protection after transfer.
- **PROOF:** Dr. Atef Ahmed (No1doctor) S2 Ep15 ATLS trauma review noting that spinal motion restriction does not equal the backboard and prolonged board time causes pressure injuries. ([source](https://www.youtube.com/watch?v=zEWcNaKz5gg))

### `SURG-222` — acls_atropine_dosing_ceiling (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT underdose Atropine at the outdated 0.5 mg bolus or exceed the maximum cumulative limit of 0.04 mg/kg or 3 mg total.
- **WHEN:** Administering IV Atropine every 3-5 minutes for symptomatic sinus bradycardia or AV nodal block per 2020 AHA guidelines.
- **WHY:** Using the pre-2020 0.5 mg dose underdoses symptomatic bradycardia relative to the 1 mg AHA standard, while pushing past 0.04 mg/kg or 3 mg total exceeds the safe cumulative anticholinergic ceiling without added nodal rescue.
- **PROOF:** The Resuscitation Coach (Marius) in 'ACLS Medications | ACLS Drugs' highlighting the 2020 AHA guideline increase from 0.5 mg to 1 mg IV every 3-5 minutes and the 0.04 mg/kg (3 mg max) total dose cap. ([source](https://www.youtube.com/watch?v=LEaTwBi7hR8))

### `SURG-223` — acls_epinephrine_et_and_flush (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT administer the standard 1 mg IV/IO cardiac arrest dose of Epinephrine via an endotracheal tube or skip the 20 mL flush and extremity elevation after IV/IO pushes.
- **WHEN:** Delivering Epinephrine (1:10,000 / 0.1 mg/mL) every 3-5 minutes during adult cardiac arrest resuscitation via IV/IO or fallback endotracheal routes.
- **WHY:** Endotracheal uptake of Epinephrine is unreliable and requires 2-2.5 mg diluted in 10 mL normal saline rather than 1 mg, while omitting the 20 mL flush and extremity elevation leaves peripheral IV Epinephrine stalled in the limb instead of reaching central circulation.
- **PROOF:** The Resuscitation Coach (Marius) in 'ACLS Medications | ACLS Drugs' contrasting the 1 mg (0.1 mg/mL) IV/IO + 20 mL flush and arm elevation protocol against the 2-2.5 mg diluted in 10 mL NS endotracheal fallback. ([source](https://www.youtube.com/watch?v=LEaTwBi7hR8))

### `SURG-224` — acls_amiodarone_flush_and_ceiling (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT exceed a 2.2 g cumulative 24-hour dose of Amiodarone, and DO NOT omit the D5W flush when pushing the 300 mg or 150 mg arrest boluses.
- **WHEN:** Treating shock-refractory VF or pulseless VT after defibrillation and Epinephrine, followed by 150 mg/10-min rapid and 0.5 mg/min maintenance infusions.
- **WHY:** Stacking repeat 300 mg and 150 mg arrest boluses with rapid 150 mg infusions and 0.5 mg/min maintenance drips without tracking totals breaches the 2.2 g/24-hour ceiling, while failing to follow arrest pushes with D5W impairs proper bolus delivery.
- **PROOF:** The Resuscitation Coach (Marius) in 'ACLS Medications | ACLS Drugs' specifying a D5 water flush after IV/IO Amiodarone arrest boluses and a strict 2.2 g maximum cumulative dose over 24 hours. ([source](https://www.youtube.com/watch?v=LEaTwBi7hR8))

### `SURG-225` — acls_dopamine_escalation_and_taper (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT abruptly stop a Dopamine infusion without tapering slowly, and DO NOT use it first-line for bradycardia before Atropine or transcutaneous pacing.
- **WHEN:** Managing post-cardiac arrest hypotension, fluid-refractory shock, or symptomatic bradycardia with a 5-20 mcg/kg/min Dopamine infusion.
- **WHY:** Dopamine is a second-line therapy after Atropine or transcutaneous pacing fails and must be titrated to effect; stopping the infusion abruptly instead of tapering slowly triggers sudden loss of vasopressor/chronotropic support and rebound hypotension.
- **PROOF:** The Resuscitation Coach (Marius) in 'ACLS Medications | ACLS Drugs' emphasizing second-line bradycardia placement and the requirement to titrate 5-20 mcg/kg/min Dopamine to effect and taper slowly. ([source](https://www.youtube.com/watch?v=LEaTwBi7hR8))

### `SURG-235` — amiodarone_iv_infusion_safety (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT infuse IV amiodarone through a peripheral line without verifying central-line protocol preference, checking closely for phlebitis, and reviewing chest X-ray results.
- **WHEN:** When initiating or maintaining intravenous amiodarone infusions for acute tachyarrhythmias.
- **WHY:** Peripheral IV amiodarone carries a high incidence of severe infusion-site phlebitis and extravasation injury, while systemic therapy risks pulmonary toxicity that goes undetected without reviewing baseline/follow-up chest radiographs.
- **PROOF:** RegisteredNurseRN (Pharmacology Cardiovascular Drugs Nursing NCLEX Review) noting that many protocols require central-line administration for amiodarone due to high peripheral phlebitis risk and mandate reviewing chest X-rays. ([source](https://www.youtube.com/watch?v=dSIJz81DnYk))

### `SURG-244` — hypoglycemia_volume_overload_dosing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT infuse D5W instead of D10W when treating severe hypoglycemia in a patient who is already fluid overloaded.
- **WHEN:** When a volume-overloaded patient (such as heart failure or pulmonary edema) requires continuous IV dextrose for severe hypoglycemia.
- **WHY:** Using 5% dextrose (D5W) forces double the infusion volume (e.g., 50 cc/hr vs. 25 cc/hr with D10W) to deliver the same glucose load, worsening pulmonary congestion and volume overload.
- **PROOF:** Conan Liu, M.D. (Guide To IV Fluids) showing that switching from D5W at 50 cc/hr to D10W at 25 cc/hr cuts fluid delivery in half for fluid-overloaded hypoglycemic patients. ([source](https://www.youtube.com/watch?v=nAg3bdadiHk))

### `SURG-247` — inpatient_mobility_delirium_prevention (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT tether elderly or mobile patients to continuous 10-hour maintenance IV drips when a 500 mL (for frail/elderly) to 1 L bolus achieves the hydration target.
- **WHEN:** When hydrating elderly, frail, or ambulatory hospitalized patients or testing fluid responsiveness in mild hypotension.
- **WHY:** Continuous IV pole tethering restricts ambulation, accelerates inpatient physical deconditioning, acts as a direct trigger for hospital-acquired delirium, and loses the immediate fluid-responsiveness diagnostic feedback provided by a 500 mL bolus.
- **PROOF:** Conan Liu, M.D. (Guide To IV Fluids) advising boluses (500 cc in elderly/frail) over 10-hour 100 cc/hr drips because IV tethering restricts mobility, causes deconditioning, and drives hospital-acquired delirium. ([source](https://www.youtube.com/watch?v=nAg3bdadiHk))

### `SURG-267` — iv_fluid_mechanics (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER run a secondary piggyback infusion without hanging the secondary bag higher than the primary bag and keeping rates below backfeed thresholds unless a verified backcheck valve is inline.
- **WHEN:** When administering intermittent secondary (piggyback) medications via an upper Y-site on a primary continuous IV infusion set.
- **WHY:** Because secondary selection relies on hydrostatic head-pressure differential rather than a separate pumping channel, hanging the secondary bag at or below the primary bag—or setting rates >=500 mL/h—causes fluid to pull from or backfeed into the primary bag, delaying drug delivery and contaminating the primary container.
- **PROOF:** BD Alaris infusion system technical mechanics & clinical engineering guidance: secondary delivery requires greater hydrostatic head height via an extension hook; high secondary rates (>=500 mL/h) or improper bag height induce unintended primary pull or backflow without check-valves. ([source](https://www.bd.com/content/dam/bd-assets/na/medication-management-solutions/documents/brochure/IF_Alaris-Pump-Module_FQ_EN.pdf))

### `SURG-273` — medical_device_firmware_security (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER deploy RF pacemaker cybersecurity firmware updates remotely, without printing programmed parameters, or outside a facility equipped for immediate temporary pacing in pacing-dependent patients.
- **WHEN:** Patching cybersecurity vulnerabilities on RF-enabled implantable cardiac pacemakers or CRT-Ps
- **WHY:** During the ~3-minute flash update the pacemaker drops to a fixed 67 bpm backup mode, and non-zero flash-write failure probabilities can wipe programmed patient settings or permanently brick the implanted generator, turning a security patch into acute asystole without bedside backup pacing.
- **PROOF:** FDA Safety Communication / Recall (August 2017) covering 465,000 U.S. RF-enabled St. Jude pacemakers/CRT-Ps: ~3-minute update runs at 67 bpm backup pacing and carries historical malfunction rates of 0.161% incomplete reload, 0.023% loss of programmed settings, and 0.003% complete loss of device functionality. ([source](https://www.biospace.com/fda-recalls-465-000-st-jude-medical-pacemakers-over-hacking-fears))

### `SURG-286` — retained_surgical_items (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER terminate a re-exploration search for a retained surgical item solely because one missing swab or object has been located and removed.
- **WHEN:** Performing take-back surgery or diagnostic imaging to retrieve an identified retained surgical swab or sponge.
- **WHY:** Finding one retained item triggers immediate 'search satisfaction' (satisfaction-of-search bias), psychologically closing the team's uncertainty when the root breakdown—corrupted pack reconciliation or blood-soaked visual camouflage—often conceals multiple swabs from the same pack or cavity. Without a full re-audit and post-retrieval imaging before closure, the second item remains invisible in the exact same anatomical pocket.
- **PROOF:** HSSIB national investigation report 'Retained swabs following invasive procedures' (April 16, 2024, reference event 'Helen'): after open-heart surgery, a chest X-ray revealed a retained swab requiring surgical removal; a subsequent X-ray then discovered a second retained swab in the exact same location, forcing a second repeat operation. ([source](https://www.hssib.org.uk/patient-safety-investigations/retained-surgical-swabs/))

### `SURG-288` — wrong_site_regional_anaesthesia (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER separate a wrong-site safety pause from the moment of needle insertion by draping, repositioning, or turning the patient in between.
- **WHEN:** Executing regional nerve blocks or bedside invasive procedures where patient positioning or sterile prep occurs near the anatomical site mark.
- **WHY:** A static verification pause conducted before prepping or turning the patient creates a vulnerable temporal gap: sterile drapes obscure the surgical mark, turning flips the clinician's left-right spatial frame of reference, and preparation distractions erase working memory of the verified side—leaving the clinician injecting the contralateral limb while believing the 'time-out' already cleared them.
- **PROOF:** HSIB wrong-site nerve block investigation and SALG/RA-UK 'Stop Before You Block' overhaul (2020-2021): wrong-site orthopaedic blocks persisted despite mandatory Stop Before You Block pauses due to distractions, covering site marks, and turning awake patients after verification, forcing conversion to the 'Prep, Stop, Block' standard immediately before needle insertion. ([source](https://www.rainbowtrays.com/stop-before-you-block))

### `SURG-290` — diagnostic_anchoring_bias (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER explain away worsening serial imaging as 'slow treatment response' simply because clinical symptoms temporarily improved after empiric steroids.
- **WHEN:** Re-evaluating an inpatient or outpatient whose biopsy-supported working diagnosis shows discordant radiological progression despite apparent symptom relief.
- **WHY:** Corticosteroids reduce peritumoral edema and transiently relieve neurological symptoms even in aggressive malignancy, creating a deceptive clinical-radiological split. Anchoring and confirmation bias push teams to dismiss objective MRI progression as benign post-inflammatory lag rather than recognizing sampling error on the initial biopsy, delaying definitive tumor diagnosis until progression is fatal.
- **PROOF:** AHRQ WebM&M 'From Possible to Probable to Sure to Wrong' (April 2013, David E. Newman-Toker): a 44-year-old man whose brain biopsy showed focal vasculitis improved clinically on steroids and cyclophosphamide, leading clinicians to rationalize progressive lesions on serial MRIs over the next month as slow response; four months later he was diagnosed with fatal glioblastoma multiforme. ([source](https://psnet.ahrq.gov/web-mm/possible-probable-sure-wrong-premature-closure-and-anchoring-complicated-case))

### `SURG-291` — diagnostic_anchoring_postop_sepsis (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER attribute persistent postoperative fever solely to common nosocomial pneumonia without auditing prior surgical-site CT images for missed foreign-body markers.
- **WHEN:** Investigating unexplained, refractory fever or fungemia weeks to months after major vascular, abdominal, or thoracic surgery.
- **WHY:** Common post-op diagnoses like ventilator-associated pneumonia create strong cognitive framing that biases radiologists and surgeons away from inspecting the operative bed for foreign bodies. Even when a radiopaque marker appears on CT near a vascular graft, both groups overlook it unless retained surgical item is explicitly on the differential diagnosis, allowing indolent fungal or bacterial seeding to become lethal endocarditis.
- **PROOF:** AHRQ WebM&M 'Did We Forget Something?' (September 2003, Verna C. Gibbs): a 76-year-old man developed persistent fever after right aorto-iliac aneurysm repair, was treated for two months for presumed ventilator-associated pneumonia, and died of Candida albicans endocarditis; autopsy revealed a retained surgical sponge whose metallic marker was retrospectively visible near the graft on an earlier abdominal CT. ([source](https://psnet.ahrq.gov/web-mm/did-we-forget-something))

### `SURG-298` — emergency_diagnostic_decision_making (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER exclude Stanford Type A aortic dissection solely because four-limb blood pressures and pulses are equal, troponins are negative, and bedside transthoracic echocardiogram (TTE) shows a normal aortic root.
- **WHEN:** A severely hypertensive chest-pain patient has non-specific ST-T changes, normal cardiac enzymes, and a reassuring bedside TTE yet exhibits sharp discordance between severe pain and mild initial findings.
- **WHY:** Clinicians anchor on the textbook triad (tearing back pain, pulse deficit, dilated root on TTE) and prematurely close on accelerated hypertension or ACS, overlooking that bedside TTE frequently misses arch dissections and one-third of surviving AD patients present atypically without pulse or neurological deficits.
- **PROOF:** Kumar B, Kanna B, Kumar S (BMJ Case Rep 2011; PMC3189641, citing IRAD/Hagan et al. 2000 & von Kodolitsch 2000): 1/3 of ER-surviving aortic dissection patients present atypically with dull chest pain; a 51-year-old male (BP 246/140, equal 4-limb pulses, normal TTE root/wall motion) was deemed 'AD unlikely' by ED, attending, and cardiology until mild CXR mediastinal widening (pretest prob 0.39) + pain discordance prompted CT (LR 1.8) confirming Stanford Type A arch dissection. ([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC3189641/))

### `SURG-315` — cerebral_venous_air_embolism (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume reverse Trendelenburg with 5 minutes of manual pressure over plain sterilized gauze prevents retrograde cerebral venous air embolism during CVC removal
- **WHEN:** When removing a neck or chest central venous catheter using standard dry gauze dressings without Trendelenburg positioning
- **WHY:** Sterilized woven gauze remains air-permeable even after 5 minutes of manual compression, and upright/reverse-Trendelenburg negative venous pressure allows air to ascend retrograde through valveless jugular and vertebral veins into cortical veins and dural sinuses.
- **PROOF:** 2025 Case Rep Crit Care (PMC12438958): a 66-year-old male whose right IJ CVC was removed in reverse Trendelenburg with sterilized gauze and 5 min of external pressure (no occlusive dressing) developed focal seizures and left gaze deviation minutes later; CT/CTA/MRI showed air in the subcutaneous track, jugular/vertebral veins, cortical veins, and dural sinuses. ([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC12438958/))

## Tier B — Behavioral, Cognitive & Social Mechanics (3)

### `SURG-163` — resuscitation_cognitive_checkpoints (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT tell a resuscitation team what clinical course to expect without setting explicit failure thresholds and a deliberate 5-minute cognitive rally point.
- **WHEN:** Leading a pre-briefed resuscitation team through the initial minutes of an unstable critical care case.
- **WHY:** When a leader scripts expected physiology, team members anchor to that narrative and stop thinking outside it; without pre-defined failure criteria and a mandatory 5-minute stop-and-rethink checkpoint, the team persists in a failing plan.
- **PROOF:** Dr. Chris Nixon and Dr. Chris Hicks on EM Cases Episode 83 ('5 Critical Care Controversies from SMACC Dublin'), discussing leader-induced cognitive bias and 5-minute rally points. ([source](https://www.youtube.com/watch?v=uDOsrjSExFY))

### `SURG-127` — inpatient_safety_advocacy (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER leave a hospitalized patient without a dedicated, alert family member or advocate actively auditing drugs, dosages, and diagnoses.
- **WHEN:** When a patient is admitted to an inpatient ward, ICU, or hospital facility receiving multiple medications and active diagnostic workups.
- **WHY:** Because clinical staff operate across fragmented shifts with manual workflows, prescribing errors, wrong dosages, and missed diagnoses go uncaught until a catastrophic adverse event occurs unless an external advocate watches orders like a hawk.
- **PROOF:** HN Veteran corrral in 'Study Suggests Medical Errors Now Third Leading Cause of Death in U.S. (2016)' recounting firsthand hospital experience confirming that unmonitored patients face severe iatrogenic risk without an advocate checking prescriptions and diagnoses. ([source](https://news.ycombinator.com/item?id=31664748))

### `SURG-219` — acls_adenosine_patient_counseling (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER administer Adenosine to an awake SVT patient without first warning them that their heart will briefly stop and pause.
- **WHEN:** Preparing an alert patient with a 180 bpm supraventricular tachycardia for rapid IV Adenosine conversion.
- **WHY:** Adenosine abruptly drops the heart rate from roughly 180 bpm to 0 in a split second; without prior warning, the sudden pause makes the patient believe their heart has permanently stopped and they are dying, triggering severe acute panic.
- **PROOF:** The Resuscitation Coach (Marius) in 'ACLS Medications | ACLS Drugs' explaining why clinicians must prepare awake SVT patients before the split-second 180-to-0 bpm heart rate drop. ([source](https://www.youtube.com/watch?v=LEaTwBi7hR8))
