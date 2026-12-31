# Surgery, Anesthesia & Diagnostics (`142` constraints)

> Wrong-site surgery, intrathecal vincristine, malignant hyperthermia & sepsis  
> Pillar: [Biology, Medicine & Human Dynamics](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (105)

### `SURG-003` — clinical_protocol_implementation (`PRIMARY`)
- **DON'T:** Do NOT assume strong clinical trial evidence alone will cause hospitals to adopt a surgical checklist into routine operating-room care.
- **WHEN:** Deploying a proven clinical safety intervention like the WHO Surgical Safety Checklist across multiple hospitals or a state health system.
- **WHY:** Demonstrated mortality reductions do not automatically translate into bedside compliance; without structured organizational meetings, a guided multi-week (8-week) implementation program, and continuous outcome monitoring, hospitals fail to embed the protocol into routine care.
- **PROOF:** Dr. Atul Gawande describing the South Carolina Hospital Association rollout of the WHO checklist, explaining that evidence alone doesn't drive adoption and requiring statewide infection/death monitoring, organizational kickoff meetings, and a structured 8-week implementation program. ([source](https://www.youtube.com/watch?v=CGwOMM896Po))

### `SURG-016` — surgical_safety_checklists (`PRIMARY`)
- **DON'T:** Do NOT rely on surgical teams' unaided memory instead of executing a standardized pre-surgical verification checklist in the operating room.
- **WHEN:** Conducting surgical procedures in hospital operating rooms (or ICU central-line procedures).
- **WHY:** Without a mandatory, standardized ~19-item, 2-minute checklist, routine critical safety steps are omitted under clinical complexity, causing substantially higher preventable surgical complications and patient mortality.
- **PROOF:** Dr. Atul Gawande (AHA Leadership Summit interview on the WHO Surgical Safety Checklist), citing a 19-item, 2-minute checklist cutting complications and deaths by over one-third in 8 hospitals, cutting death rates 47% in the Netherlands, and cutting death rates 18% across 74 VA hospitals vs. controls. ([source](https://www.youtube.com/watch?v=CGwOMM896Po))

### `SURG-040` — elective_neck_hypoglossal_consent (`PRIMARY`)
- **DON'T:** NEVER perform cosmetic neck tumor excision without preoperatively disclosing the material, foreseeable risk of hypoglossal nerve severance and permanent loss of tongue function.
- **WHEN:** Before performing elective or cosmetic surgical removal of a neck tumor located near the hypoglossal nerve.
- **WHY:** Severing the hypoglossal nerve during neck tumor removal causes permanent, almost total loss of tongue function; under Mass. G. L. c. 231, § 60B, failing to disclose that material foreseeable risk constitutes actionable malpractice for lack of informed consent even when the surgical technique itself is non-negligent.
- **PROOF:** Harnish v. Children's Hospital Medical Center (Mass. 1982) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SURG-041` — pelvic_surgery_bowel_perforation_delay (`PRIMARY`)
- **DON'T:** DO NOT delay diagnostic workup and surgical treatment for suspected intraoperative bowel perforation when severe post-operative infection follows pelvic prolapse surgery.
- **WHEN:** Post-operatively in elderly patients (mid-70s) with prior pelvic surgery (partial hysterectomy) following vaginal prolapse and cystocele repair.
- **WHY:** Intraoperative bowel perforation during gynecological prolapse surgery causes severe post-operative infection; diagnostic and treatment delays across the operating gynecologist, covering gynecologist, and consulting general surgeon worsen infectious morbidity and defeat summary judgment in malpractice litigation.
- **PROOF:** Church v. Perales, 39 S.W.3d 149 (Tenn. Ct. App. 2000) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SURG-042` — cemented_humeral_hemiarthroplasty_extrusion (`PRIMARY`)
- **DON'T:** NEVER ream a humeral canal and insert surgical cement during shoulder hemiarthroplasty without assessing for an intraoperative humeral fracture.
- **WHEN:** During humeral head replacement (hemiarthroplasty) in patients with severe rheumatoid arthritis affecting the shoulder joint.
- **WHY:** Drilling and reaming the humerus in severe rheumatoid arthritis can fracture the upper arm undetected, allowing a large volume of surgical cement to leak through the fracture defect and harden directly around the radial nerve, resulting in permanent disabling radial nerve palsy.
- **PROOF:** Boudreaux v. Parnell (La. Ct. App. 2012) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SURG-043` — postop_radial_nerve_palsy_xray_omission (`PRIMARY`)
- **DON'T:** DO NOT omit immediate surgical-site X-rays when a patient exhibits post-operative finger-extension difficulty or radial nerve palsy after cemented shoulder hemiarthroplasty.
- **WHEN:** Immediately post-operatively after cemented humeral head replacement when finger-extension weakness or radial nerve palsy is documented.
- **WHY:** Skipping post-operative radiographs leaves an unrecognized intraoperative humeral fracture and extruded surgical cement undetected while the cement hardens around the radial nerve, preventing timely recognition of mechanical nerve entrapment.
- **PROOF:** Boudreaux v. Parnell (La. Ct. App. 2012) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SURG-044` — urologic_prosthesis_consent_substitution (`PRIMARY`)
- **DON'T:** NEVER implant a permanent inflatable penile pump prosthesis during surgery when pre-operative consent covered only an outpatient revascularization procedure.
- **WHEN:** During corrective urologic surgery for Peyronie's disease and venous-leak impotence after non-surgical Papaverine and Regitine injections fail.
- **WHY:** Performing a substantially different surgical procedure (implanting an inflatable prosthesis) than the revascularization explained to the patient constitutes non-consensual surgery and sounds in medical battery rather than negligence under Pennsylvania law.
- **PROOF:** Montgomery v. Bazaz-Sehgal (Pa. 2002) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SURG-045` — vaginal_hysterectomy_nerve_consent (`PRIMARY`)
- **DON'T:** DO NOT perform a vaginal hysterectomy without obtaining and preserving a signed informed-consent form covering possible lower-extremity nerve injury and paralysis.
- **WHEN:** Pre-operatively before performing a vaginal hysterectomy in patients presenting with pelvic pain.
- **WHY:** Vaginal hysterectomy can result in right-leg nerve injury, weakness, impaired movement, and persistent paralysis despite physical therapy; without a signed consent form in the medical record, the hospital faces summary judgment liability ($500,000 award) for lack of informed consent.
- **PROOF:** Jordan v. State ex rel. Board of Administrators (La. Ct. App. 2010) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SURG-046` — clinical_chart_disaster_spoliation (`PRIMARY`)
- **DON'T:** NEVER rely on subsequent facility flood or disaster damage to excuse a missing signed consent form when an earlier certified medical record copy already lacked it.
- **WHEN:** In malpractice discovery following catastrophic record damage (such as Hurricane Katrina flooding) when a full certified chart was produced pre-disaster.
- **WHY:** Courts reasonably presume that files lost in a later flood were identical to the full certified medical record produced prior to the disaster; if the pre-disaster copy lacked a signed consent form, claiming flood destruction fails to defeat summary judgment.
- **PROOF:** Jordan v. State ex rel. Board of Administrators (La. Ct. App. 2010) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SURG-047` — high_risk_abdominoplasty_patient_selection (`PRIMARY`)
- **DON'T:** NEVER perform elective abdominoplasty with same-day discharge in a patient who is >100 pounds overweight, hypertensive, and a 20-year smoker without accounting for severe healing and respiratory failure.
- **WHEN:** When evaluating patients with hypertension, a 20-year smoking history (1/4 pack/day), and >100 pounds of excess weight for elective abdominoplasty.
- **WHY:** Same-day discharge after abdominoplasty in a hypertensive, >100-lb-overweight, 20-year smoker can precipitate acute breathing difficulty, impaired wound healing, and surgical wound infections requiring multiple hospitalizations, repeat surgical tissue debridements, skin grafting, and blood transfusions carrying Hepatitis C exposure.
- **PROOF:** Dennis v. Jones, 928 A.2d 672 (D.C. 2007) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SURG-048` — elective_surgery_assumption_of_risk (`PRIMARY`)
- **DON'T:** DO NOT assume that a patient's election of an affordable plastic surgery over a costlier recommended procedure or signing off on risks bars malpractice liability.
- **WHEN:** When a high-risk patient declines a recommended surgery (breast reduction for chronic back pain) due to cost and elects an alternative procedure (abdominoplasty).
- **WHY:** A patient's cost-driven choice of an elective procedure does not insulate the plastic surgeon from malpractice liability for severe post-operative wound and respiratory complications; appellate courts affirm plaintiff verdicts even where assumption-of-risk instructions are omitted alongside contributory negligence.
- **PROOF:** Dennis v. Jones, 928 A.2d 672 (D.C. 2007) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SURG-049` — ent_informed_consent_expert_specialty (`PRIMARY`)
- **DON'T:** DO NOT rely on a non-surgical pulmonologist's expert affidavit to establish an otolaryngologist's surgical informed-consent standard of care in obstructive sleep apnea surgery.
- **WHEN:** During pre-suit or summary-judgment expert review of post-operative lung bleeding, respiratory distress, and coma after ENT sleep apnea surgery under OCGA § 24-9-67.1(c).
- **WHY:** Even when an obstructive sleep apnea patient suffers immediate post-operative pulmonary bleeding, respiratory distress, and coma, statutory specialty-matching rules under OCGA § 24-9-67.1(c) disqualify a pulmonologist from opining on an ENT surgeon's informed-consent duty, resulting in summary judgment dismissal.
- **PROOF:** Nathans v. Diamond, 654 S.E.2d 121 (Ga. 2007) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SURG-050` — oral_surgery_cplr_4401a_dismissal (`PRIMARY`)
- **DON'T:** NEVER move to dismiss an oral-surgery lack-of-informed-consent action under NY CPLR 4401-a solely because the plaintiff failed to call a consent expert on direct examination.
- **WHEN:** Defending a dental or oral-surgery malpractice suit (such as impacted molar extraction) where both negligence and lack of informed consent are pleaded in New York.
- **WHY:** CPLR 4401-a mandates dismissal for lack of plaintiff expert testimony only in medical malpractice actions founded solely on lack of informed consent; dental claims and mixed negligence-plus-consent complaints bypass the statutory bar and proceed to the jury.
- **PROOF:** Carrasquillo v. Rothschild (1981-09-02): NY trial court denied defense motion to dismiss after jury verdict for oral-surgery patient following impacted molar extraction, holding CPLR 4401-a applies only to medical—not dental—malpractice and only to actions based solely on lack of informed consent, not combined negligence and consent complaints. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SURG-051` — defense_expert_consent_cross_exam (`PRIMARY`)
- **DON'T:** DO NOT call a defense expert witness in an oral-surgery trial assuming they are insulated from proving the plaintiff's qualitative informed-consent disclosure standard.
- **WHEN:** Litigating an oral-surgery informed-consent claim where plaintiff rested without an affirmative consent expert and the defense puts its own clinical expert on the stand.
- **WHY:** Plaintiff's counsel can cross-examine the defense's retained expert on what qualitative risk information should have been disclosed prior to surgery, supplying the very expert testimony needed to sustain the plaintiff's informed-consent verdict.
- **PROOF:** Carrasquillo v. Rothschild (1981-09-02): During defendants' case-in-chief, plaintiff's counsel questioned defendants' own retained expert about the qualitative information required prior to surgical extraction of an impacted molar, satisfying any expert-testimony requirement over defense objection. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SURG-052` — gynecologic_surgery_prior_laparoscopy_audit (`PRIMARY`)
- **DON'T:** NEVER proceed to irreversible gynecologic organ removal (uterus, fallopian tubes, and ovaries) based only on a referring specialist's oral theory without obtaining prior operative records.
- **WHEN:** Evaluating a patient with chronic pelvic/abdominal pain and endocrine symptoms (such as PCOD) who previously underwent diagnostic laparoscopy at another institution before scheduling hysterectomy or salpingo-oophorectomy.
- **WHY:** An earlier diagnostic laparoscopy may have already ruled out structural pain etiologies (endometriosis, adhesions, fibrosis) and documented non-surgical endocrine pathology (PCOD); relying on a referring colleague's unverified hypothesis without obtaining those records exposes the patient to unwarranted organ resection and the surgeon to malpractice liability.
- **PROOF:** Zacher v. Petty (1990-08-08): Gynecologic surgeon Dr. Petty spoke with referring endocrinologist Cook—who believed removing the patient's uterus, fallopian tubes, and ovaries might help her hormonal imbalance—and examined her, but failed to obtain prior 1977 OHSU laparoscopy findings showing PCOD with no endometriosis, adhesions, or fibrosis, resulting in a malpractice verdict. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SURG-053` — neurosurgery_res_judicata_informed_consent (`PRIMARY`)
- **DON'T:** DO NOT assume res judicata barring negligence claims extinguishes a patient's lack-of-informed-consent action or that a brief ER procedural overview suffices as a matter of law.
- **WHEN:** Obtaining surgical consent for high-risk neurosurgery (such as suboccipital craniectomy for refractory tic douloureux) during a brief emergency-room encounter, or defending a suit where negligence counts are barred by res judicata.
- **WHY:** Lack of informed consent is an independent cause of action that survives res judicata dismissal of negligence counts; summarizing only incision site, nerve deadening, general anesthesia, hospital stay, and expected pain relief does not defeat a prima facie informed-consent claim supported by expert testimony.
- **PROOF:** Brown v. Capanna (1989-11-27), 782 P.2d 1299: Although negligence counts were barred by res judicata, the Supreme Court of Nevada reversed a directed verdict for neurosurgeon Dr. Capanna after the trial court excluded plaintiffs' expert testimony on failure to acquire informed consent for a suboccipital craniectomy. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SURG-054` — prosthesis_insertion_fraudulent_concealment (`PRIMARY`)
- **DON'T:** NEVER omit disclosing to a surgical patient the actual manner in which an implantable prosthesis was inserted during the operation.
- **WHEN:** Counseling or following up with a patient after surgical implantation of a permanent medical prosthesis (such as an Angelchik anti-reflux device) where statutory repose periods would otherwise bar late claims.
- **WHY:** Withholding how a prosthetic device was surgically placed can constitute fraudulent concealment under Tennessee law, tolling the statute of repose beyond three years and keeping malpractice liability open until one year after the patient discovers the injury.
- **PROOF:** Green v. Sacks (2001-03-15), 56 S.W.3d 513: Tennessee Court of Appeals reversed summary judgment for a surgeon nearly five years after implanting an Angelchik anti-reflux prosthesis, holding that failing to inform the patient of the manner of insertion raised a triable issue of fraudulent concealment tolling Tenn. Code Ann. § 29-26-116(a)(3). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SURG-055` — sterilization_equipment_malpractice_scope (`PRIMARY`)
- **DON'T:** DO NOT classify post-operative injuries from a hospital's failure to maintain or service surgical instrument sterilization equipment as ordinary non-medical negligence.
- **WHEN:** Litigating or defending post-operative injury claims tied to hospital maintenance and servicing of surgical instrument sterilization equipment in jurisdictions with statutory medical malpractice pre-suit screening (such as Louisiana).
- **WHY:** Because instrument sterilization is integral to surgical care, maintenance and servicing failures of sterilization equipment are governed by the Medical Malpractice Act rather than general tort law, subjecting non-compliant suits to mandatory dismissal on an exception of prematurity.
- **PROOF:** Dupuy v. NMC Operating Company, L.L.C. (2016-03-15), No. 2015-CC-1754: Supreme Court of Louisiana reversed partial denial of the hospital's second exception of prematurity, holding that post-operative injuries from alleged failure to maintain and service surgical instrument sterilization equipment fall entirely within the Louisiana Medical Malpractice Act. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SURG-056` — unopened_clinic_material_risk_disclosure (`PRIMARY`)
- **DON'T:** NEVER examine or treat a patient in an office undergoing renovations without explicitly disclosing that the practice is not yet officially open for business.
- **WHEN:** Seeing clinical or dental patients in a newly acquired practice undergoing active physical renovations prior to its official opening date.
- **WHY:** Telling a patient that renovations will be completed next week does not cure concealing that the facility is not yet officially open for business; facility un-readiness and unopened operational status constitute a material risk whose omission supports a jury verdict for lack of informed consent.
- **PROOF:** DeGennaro v. Tandon (2005-05-24), 873 A.2d 191, 89 Conn. App. 183: Connecticut Appellate Court affirmed a lack-of-informed-consent verdict where a dentist saw a toothache patient in a chaotic, renovating office, promised renovations would finish next week, prescribed antibiotics, and withheld that the office was not yet officially open for business. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SURG-057` — facility_disarray_expert_testimony_exception (`PRIMARY`)
- **DON'T:** DO NOT rely on the plaintiff lacking expert testimony on the standard of care to defeat a clinical negligence claim when care was delivered in an unopened office in physical disarray.
- **WHEN:** Moving for a directed verdict or JNOV in a clinical or dental negligence trial where treatment occurred while the clinic was in physical disarray and not officially open for business.
- **WHY:** Delivering care inside an unprepared, renovating, officially unopened facility allows a factfinder to infer negligence without expert standard-of-care testimony from the plaintiff, defeating defense motions for directed verdict or judgment notwithstanding the verdict.
- **PROOF:** DeGennaro v. Tandon (2005-05-24), 873 A.2d 191, 89 Conn. App. 183: Appellate Court affirmed denial of directed verdict and JNOV on dental negligence despite the plaintiff presenting no expert testimony on the standard of care, given the office's state of disarray and unopened status during treatment. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `SURG-058` — home_oxygen_ignition_hazard (`PRIMARY`)
- **DON'T:** NEVER allow a patient actively using a home oxygen concentrator to smoke, light a cigarette, or bring an open flame near the delivery interface.
- **WHEN:** During active home oxygen concentrator therapy (21 CFR 868.5440), even after documented patient fire-safety education.
- **WHY:** Oxygen enrichment around the face, cannula, and clothing lowers ignition thresholds and accelerates flash combustion upon contact with a lit cigarette, producing severe head, face, and upper-extremity burns plus inhalational airway injury that causes fatal respiratory failure within days.
- **PROOF:** FDA MAUDE Report 1525712-2008-00010 (Invacare 868.5440 home oxygen concentrator): despite prior fire-safety education, patient lit a cigarette while using the concentrator, sustaining head, face, and arm burns and dying 4 days later from secondary respiratory failure. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1000021))

### `SURG-059` — telemetry_arrhythmia_alarm_disable (`PRIMARY`)
- **DON'T:** NEVER switch off bedside ECG or arrhythmia analysis on a centrally monitored patient while relying on pulse oximetry alarms to detect cardiac arrest.
- **WHEN:** When monitoring an inpatient (e.g., respiratory distress or suspected COVID-19) on a Philips IntelliVue Information Center (PIIC) where bedside arrhythmia analysis can be toggled off.
- **WHY:** Disabling ECG/arrhythmia analysis simultaneously suppresses heart-rate alarms, preventing extreme bradycardia and asystole alerts; meanwhile, pre-arrest SpO2 values remaining above the low-saturation limit (e.g., 93% vs 90%) keep the pulse-oximetry channel silent until circulatory arrest occurs.
- **PROOF:** FDA MAUDE Report 1218950-2020-02489 (Philips IntelliVue Information Center central station monitor): staff disabled arrhythmia analysis at the bedside at 19:27; patient maintained ~93% SpO2 (above 90% limit) until fatal unwitnessed cardiac arrest at 21:57 with no heart-rate or asystole alarm. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10001003))

### `SURG-060` — spo2_technical_alarm_triage (`PRIMARY`)
- **DON'T:** NEVER dismiss technical blue SpO2 alarms ("SPO2 NOISY SIGNAL", "SPO2 NO PULSE") as benign sensor artifacts when ECG or arrhythmia monitoring is disabled.
- **WHEN:** Whenever a centrally monitored patient lacks active ECG/arrhythmia monitoring and the SpO2 channel transitions from steady saturation readings to technical signal-loss or no-pulse alerts.
- **WHY:** Loss of arterial pulsatility during cardiac arrest directly degrades optical plethysmography signal quality, causing the monitor to emit low-priority technical blue alarms ("SPO2 NOISY SIGNAL", "SPO2 NO PULSE") rather than a physiological cardiac arrest alarm, allowing fatal arrest to go unrecognized.
- **PROOF:** FDA MAUDE Report 1218950-2020-02489 (Philips PIIC): Philips clinical specialist log analysis showed that once cardiac arrest occurred with arrhythmia monitoring switched off, absent pulse degraded SpO2 signal quality so the monitor emitted only technical blue "SPO2 NOISY SIGNAL" / "SPO2 NO PULSE" alarms. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10001003))

### `SURG-061` — coronary_des_offlabel_renal_use (`PRIMARY`)
- **DON'T:** NEVER implant a coronary drug-eluting stent (e.g., BX Velocity Cypher) off-label into the main renal artery outside its IFU coronary vessel criteria.
- **WHEN:** When treating main left renal artery stenosis using a drug-eluting stent whose IFU limits indication to symptomatic ischemic heart disease in native coronary arteries (<= 30 mm length, 3.0-5.0 mm reference diameter).
- **WHY:** Deploying a coronary-calibrated drug-eluting stent into the non-indicated hemodynamics and wall mechanics of the main renal artery predisposes to aggressive, accelerated in-stent restenosis within 2 to 4 months, precipitating fatal hypertensive and atherosclerotic cardiovascular decompensation.
- **PROOF:** FDA MAUDE Report 3003742446-2008-00018 (Cordis BX Velocity Cypher stent): deployed off-label in the main left renal artery (IFU specifies native coronary lesions <= 30 mm, RVD 3.0-5.0 mm); patient developed severe in-stent restenosis and died 2-4 months later with atherosclerotic CVD and hypertension. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1000155))

### `SURG-062` — defibrillator_non_oem_electrode_mismatch (`PRIMARY`)
- **DON'T:** NEVER use non-OEM defibrillation electrodes and a non-OEM adapter with an external defibrillator during high-energy resuscitation shocks.
- **WHEN:** During emergent external defibrillation at full therapeutic energy (e.g., 200 J) for a shockable rhythm after an internal automatic cardiac defibrillator (IACD) fails to convert.
- **WHY:** Electrical mismatch or excess impedance across third-party electrodes and adapters severely attenuates energy transfer—dropping a 200 J selected shock to under 40 J delivered to the patient—causing defibrillation failure even when the defibrillator hardware itself meets specification.
- **PROOF:** FDA MAUDE Report 1220908-2007-02741 (Zoll Defibrillator/Pacemaker): after an IACD failed to convert a shockable rhythm, clinicians shocked at 200 J through non-Zoll electrodes and a non-Zoll adapter; medics observed <40 J delivered, patient expired, and bench testing could not replicate a defibrillator fault. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1000161))

### `SURG-063` — insulin_pump_disconnection_dka_arrest (`PRIMARY`)
- **DON'T:** NEVER leave an insulin-dependent patient disconnected from an artificial pancreas insulin pump for up to 48 hours without active alternative insulin coverage.
- **WHEN:** When a patient relying on a single-hormonal artificial pancreas insulin pump disconnects or removes the pump for intervals approaching 48 hours.
- **WHY:** Prolonged disconnection halts continuous insulin delivery, driving blood glucose above 400 mg/dL into diabetic ketoacidosis, airway-compromising aspiration, and fatal pulseless electrical activity (PEA) cardiac arrest.
- **PROOF:** FDA MAUDE Death Report 2032227-2020-110508 (Medtronic Artificial Pancreas Device System): patient disconnected the insulin pump within 48 hours prior to passing, was admitted with blood glucose >400 mg/dL, and died of diabetic ketoacidosis, aspiration, and PEA cardiac arrest. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10003052))

### `SURG-064` — stent_graft_balloon_calcified_rupture (`PRIMARY`)
- **DON'T:** NEVER expand a compliant percutaneous balloon catheter aggressively inside a vascular stent graft across heavily calcified vessel walls.
- **WHEN:** During endovascular expansion of self-expanding vascular prostheses using a compliant balloon (Reliant) in vessels with heavy calcification.
- **WHY:** Rigid calcific plaques concentrate localized puncture and shear stress on the compliant elastomeric membrane, causing intraprocedural balloon rupture and catastrophic calcified vessel or aneurysm rupture.
- **PROOF:** FDA MAUDE Death Report 9612164-2020-01693 (Medtronic Reliant Percutaneous Catheter, 600 stent-graft expansion cases): operator reported device-related balloon ruptures in vessels with heavy calcium and aneurysm ruptures in patients with calcified vessels. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10003981))

### `SURG-065` — stent_graft_balloon_dilated_aneurysm_death (`PRIMARY`)
- **DON'T:** DO NOT apply compliant balloon expansion inside self-expanding stent grafts seated within very dilated aneurysms without extreme radial-force restraint.
- **WHEN:** During compliant-balloon-assisted expansion of vascular stent-graft prostheses in patients with very dilated aneurysms.
- **WHY:** Radial outward pressure transmitted through the stent graft against a severely thinned, maximally dilated aneurysmal wall exceeds wall tensile strength, precipitating acute aneurysm rupture and death.
- **PROOF:** FDA MAUDE Death Report 9612164-2020-01693 (Medtronic Reliant Percutaneous Catheter): post-market clinical follow-up survey across 600 stent-graft expansion procedures documented death events specifically occurring in patients with very dilated aneurysms. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10003981))

### `SURG-066` — stent_graft_balloon_entrapment_complex (`PRIMARY`)
- **DON'T:** NEVER advance or retract an expansion balloon catheter inside a deployed vascular stent graft during complex anatomy without confirming full deflation and unobstructed tracking.
- **WHEN:** During catheter repositioning or withdrawal of a compliant expansion balloon (Reliant) inside a self-expanding vascular prosthesis in complex endovascular procedures.
- **WHY:** Residual balloon profile or folded membrane shoulders snag mechanically on stent-graft struts or bends in complex graft geometry, causing balloon catching inside the graft during catheter movement.
- **PROOF:** FDA MAUDE Death Report 9612164-2020-01693 (Medtronic Reliant Percutaneous Catheter): interventionalist with 600 prosthesis-expansion uses reported device-related balloon catching inside the graft during catheter movement in complex procedures. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10003981))

### `SURG-067` — endovascular_balloon_arteriosclerosis_stroke (`PRIMARY`)
- **DON'T:** DO NOT perform compliant balloon expansion of vascular prostheses across heavily arteriosclerotic segments without accounting for atheroembolic stroke risk.
- **WHEN:** When using a percutaneous compliant balloon (Reliant) to expand self-expanding vascular stent grafts in patients with extensive arteriosclerosis.
- **WHY:** Balloon inflation and catheter manipulation mechanically fracture and dislodge friable atherosclerotic plaque and mural debris into the bloodstream, triggering device-related ischemic stroke.
- **PROOF:** FDA MAUDE Death Report 9612164-2020-01693 (Medtronic Reliant Percutaneous Catheter): post-market clinical follow-up survey documented device-related stroke complications specifically in patients with extensive arteriosclerosis. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10003981))

### `SURG-068` — endovascular_balloon_elderly_perforation_hemorrhage (`PRIMARY`)
- **DON'T:** NEVER deploy percutaneous stent-graft expansion balloons with standard force or access-site management in anticoagulated or very old patients with fragile vessels.
- **WHEN:** During percutaneous balloon expansion of vascular prostheses in very old patients, fragile vascular cases, difficult arterial punctures, or anticoagulated patients.
- **WHY:** Age-fragile arterial walls tear under radial expansion stress causing perforation or dissection, while difficult punctures and systemic anticoagulation overwhelm access hemostasis, progressing from hematoma to hemorrhage.
- **PROOF:** FDA MAUDE Death Report 9612164-2020-01693 (Medtronic Reliant Percutaneous Catheter): PMCF survey linked vessel perforation/dissection to very old patients, hematomas to fragile/difficult punctures in very old patients, and hemorrhage to anticoagulated or very old patients. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10003981))

### `SURG-069` — rescue_pci_anticoagulant_stacking_retroperitoneal_bleed (`PRIMARY`)
- **DON'T:** NEVER stack Angiomax onto prior procedural heparin during prolonged rescue PCI for acute stent thrombosis and treat immediate post-procedure stability as exclusion of occult hemorrhage.
- **WHEN:** When an acute STEMI patient treated with intraprocedural heparin undergoes same-day rescue PCI with Angiomax and repeated balloon dilatations.
- **WHY:** Overlapping parenteral anticoagulants (heparin plus Angiomax) combined with prolonged repeat arterial instrumentation drive silent, high-volume retroperitoneal bleeding that proves fatal hours later despite initially stable post-procedure status.
- **PROOF:** FDA MAUDE Death Report 2134265-2008-00489 (Boston Scientific Taxus Express2 Stent): after STEMI PCI with heparin, same-day rescue PCI administered Angiomax with serial Maverick/Quantum Maverick dilatations; patient exited critical but stable and died later that day from retroperitoneal bleed. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1000420))

### `SURG-070` — acute_stent_thrombosis_aspiration_reformation (`PRIMARY`)
- **DON'T:** DO NOT rely on repeated mechanical aspiration thrombectomy passes alone when angiography demonstrates active thrombus re-forming faster than aspiration clears the stent.
- **WHEN:** During rescue PCI for complete acute same-day thrombosis of a freshly implanted coronary drug-eluting stent (3.0x32mm Taxus Express2) where clot actively reforms during aspiration.
- **WHY:** Ongoing local prothrombotic activation regenerates thrombus faster than suction clears it, prolonging catheter instrumentation, forcing escalated antithrombotics and serial ballooning, and compounding fatal hemorrhagic collapse.
- **PROOF:** FDA MAUDE Death Report 2134265-2008-00489 (Taxus Express2 3.0x32mm DES): during same-day angiography for complete stent thrombosis, multiple aspiration passes failed as more clot was forming while clearing clot, escalating to Angiomax, serial balloon dilatations, and fatal retroperitoneal bleed. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1000420))

### `SURG-071` — lvad_va_ecmo_premature_explant (`PRIMARY`)
- **DON'T:** DO NOT explant VA-ECMO support while leaving the chest open in a post-LVAD patient with right ventricular failure before confirming sustained RV recovery.
- **WHEN:** Post-operative HeartMate 3 LVAD patients complicated by RV dysfunction, coagulopathy, and vasoplegia requiring VA-ECMO and surgical bleeding exploration.
- **WHY:** Decannulating VA-ECMO prematurely leaves the failing right ventricle unsupported, triggering progressive metabolic acidosis and narrowing pulmonary artery pressures that force delayed rescue RVAD implantation after irreversible multi-organ failure requiring CRRT sets in.
- **PROOF:** FDA MAUDE Death Report 2916596-2020-02306 (HeartMate 3 LVAS): post-op RV dysfunction/failure required VA-ECMO and OR bleeding re-exploration; after ECMO was explanted with the chest kept open, the patient developed worsening acidosis and narrowing PA pressures, required delayed RVAD implantation, progressed to CRRT-dependent multi-organ failure, and expired. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10004505))

### `SURG-072` — lvad_afterload_hypertension_low_flow (`PRIMARY`)
- **DON'T:** NEVER allow systemic hypertension (e.g., 180s/120s mmHg) or mean arterial pressure above 70-90 mmHg to persist in a continuous-flow LVAD patient.
- **WHEN:** During post-resuscitation or ICU care of a HeartMate 3 LVAD patient, even when pump speed (5200 RPM), power (3.9 W), and battery charge appear nominal.
- **WHY:** Continuous-flow centrifugal LVADs are acutely afterload-sensitive; elevated systemic vascular resistance at 180s/120s mmHg directly depresses pump output (low flow at 3.4 L/min) and spikes Pulsatility Index (7.7), worsening cerebral hypoperfusion toward anoxic brain injury.
- **PROOF:** FDA MAUDE Death Report 2916596-2020-02202 (HeartMate 3 LVAS): post-cardiac-arrest patient had blood pressure in the 180s/120s mmHg with persistent hypertension from 09:00 through 15:46 despite medication and increased sedation; low flows (3.4 L/min at 5200 RPM, PI 7.7) were determined to be blood-pressure related against a recommended MAP of 70-90 mmHg before death from anoxic brain injury. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10005069))

### `SURG-073` — lvad_low_flow_alarm_blindspot (`PRIMARY`)
- **DON'T:** DO NOT rely on the absence of bedside Low Flow alarms to rule out sub-threshold pump output in continuous-flow LVAD patients.
- **WHEN:** When monitoring HeartMate 3 controller status or triaging clinical deterioration without concurrent elevation in Pulsatility Index.
- **WHY:** System controller log analysis demonstrated multiple genuine low-flow events occurring silently without triggering Low Flow alarms; audible alarms only fired on subsequent episodes when Pulsatility Index became elevated, delaying recognition of hemodynamic collapse.
- **PROOF:** FDA MAUDE Death Report 2916596-2020-02202 (HeartMate 3 LVAS): manufacturer controller event log analysis revealed multiple low-flow events that did not trigger Low Flow alarms, whereas later low-flow episodes triggered alarms only when Pulsatility Index was elevated around CPR. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10005069))

### `SURG-074` — telemetry_manual_page_no_ack (`PRIMARY`)
- **DON'T:** NEVER rely on a central monitor's manual 'page sent' confirmation (or absence of a 'PAGE FAIL' popup) as proof of caregiver alert receipt without a follow-up phone call.
- **WHEN:** Whenever dispatching manual alarm pages through one-way hospital paging systems (such as GE PatientNet SW2.0.1) to alert bedside nurses of critical events.
- **WHY:** Manual paging only confirms outbound dispatch; if the recipient pager is off, out of range, or in poor signal coverage, the page fails silently with no 'PAGE FAIL' screen alert, which left an arresting, vomiting patient unattended for 17 minutes before resuscitation.
- **PROOF:** FDA MAUDE Death Report 2124823-2008-00006 (GE Healthcare PatientNet SW2.0.1): technician clicked 'YES' on the manual page prompt with no 'PAGE FAIL' alert displayed, yet nurses never received the page; the patient vomited, arrested, was down for 17 minutes, and died despite 30 minutes of resuscitation. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1000523))

### `SURG-075` — telemetry_log_overwrite_forensics (`PRIMARY`)
- **DON'T:** DO NOT allow central patient monitoring consoles to remain in uninterrupted circular logging after a fatal suspected alarm-delivery failure.
- **WHEN:** Immediately post-resuscitation or death whenever central-station paging or telemetry alarm delivery timing is disputed before vendor field-service log extraction.
- **WHY:** Continued normal operation overwrites historical PatientNet event buffers before engineers arrive on site, destroying the timestamped dispatch records needed to distinguish central monitoring software faults from downstream pager-network failures.
- **PROOF:** FDA MAUDE Death Report 2124823-2008-00006 (GE Healthcare PatientNet): during the on-site root-cause investigation after a fatal 17-minute unattended arrest, GE field service printed system logs and found the logs covering the alleged missed-page event had already been overwritten. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1000523))

### `SURG-076` — post_evar_amiodarone_lung_toxicity (`PRIMARY`)
- **DON'T:** DO NOT attribute acute post-EVAR dyspnea and diffuse lung injury solely to procedural or cardiac causes without immediately evaluating for amiodarone pulmonary toxicity.
- **WHEN:** Within 7 to 30 days after endovascular abdominal aortic aneurysm repair in patients exposed to amiodarone who present with shortness of breath, fatigue, syncope, and diffuse lung injury.
- **WHY:** Amiodarone toxicity induces rapid interstitial lung disease and diffuse alveolar damage that progresses to irreversible interstitial fibrosis and fatal ventilator-dependent respiratory failure within 30 days if missed prior to lung biopsy.
- **PROOF:** FDA MAUDE Death Report 2953200-2008-00066 (AneuRx AAAdvantage Stent Graft System): patient returned 7 days post-EVAR with fatigue, syncope, SOB, hypotension-related ATN, and diffuse lung injury; lower-left-lobe lung biopsy revealed interstitial lung disease and patient died at 30 days from respiratory failure due to amiodarone-induced interstitial fibrosis. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1000527))

### `SURG-077` — evar_progressive_renal_stenosis_delay (`PRIMARY`)
- **DON'T:** DO NOT defer intervention on progressing renal artery stenosis or asymmetric nephrogram findings during post-EVAR surveillance merely because the aneurysm sac has shrunk without endoleak.
- **WHEN:** At post-EVAR follow-up imaging (e.g., 6 months after AneurX stent-grafting) when nephrogram-phase asymmetry progresses relative to the prior angiogram despite sac regression (4.4 cm to 3.7 cm).
- **WHY:** Unaddressed progressive renal artery stenosis can advance to complete renal artery occlusion within a single month, forcing higher-risk rescue angioplasty and stenting of a totally occluded vessel followed within days by syncope, falls, and fatal intracranial hemorrhage.
- **PROOF:** FDA MAUDE Death Report 2953200-2008-00068 (AneuRx AAAdvantage Stent Graft System): at 6-month follow-up, AAA shrank from 4.4 cm to 3.7 cm with no endoleaks while nephrogram-phase asymmetry showed progressing renal artery stenosis; one month later the left renal artery was completely occluded, forcing rescue angioplasty/stenting followed within a week by syncope, a fall, and fatal left frontal-temporal hemorrhagic contusion. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1000528))

### `SURG-078` — robotic_stapler_wrist_integrity (`PRIMARY`)
- **DON'T:** NEVER operate a robotic Curved-Tip Stapler 45 straight-wristed after distal impact, 40% initialization stall, or backend grinding noise.
- **WHEN:** When a robotic Curved-Tip Stapler 45 stalls near 40% initialization with coupling clamp resistance or emits backend screeching/grinding noise after suspected distal mishandling.
- **WHY:** Excessive distal force bends or fractures the yaw plate web outward toward the clamp cardan; even if the stapler subsequently passes initialization and operates with a straight wrist, cardan-to-yaw-plate contact grinds metal and sheds metallic particulate onto the wrist inside the surgical field.
- **PROOF:** FDA MAUDE 2955842-2020-10433: Intuitive failure analysis measured 175 mNm coupling clamp jam resistance at 40% initialization failure and confirmed a broken, outwardly bent yaw plate rubbing the clamp cardan and shedding metal particulate onto the wrist during straight-wrist clamping and unclamping. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10008216))

### `SURG-079` — circular_stapler_anvil_reopening (`PRIMARY`)
- **DON'T:** DO NOT reopen the wingnut of a circular stapler to correct a bowel kink after closing to the green firing indicator.
- **WHEN:** During laparoscopic rectal anastomosis after mating the anvil to the circular stapler shaft and rotating the wingnut closed until the green mark is visible.
- **WHY:** Reversing the wingnut to open the closed stapler releases seating tension on the mated anvil head and causes the anvil to tilt prematurely inside the bowel lumen, mechanically trapping the assembly so it cannot be withdrawn without resecting the bowel segment.
- **PROOF:** FDA MAUDE 1219930-2008-00160: During a laparoscopic rectal procedure, reopening the wingnut after closing to the green mark to fix a bowel kink caused the anvil to tilt, forcing tissue resection to extract the anvil and stapler. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1001043))

### `SURG-080` — robotic_stapler_reload_verification (`PRIMARY`)
- **DON'T:** NEVER assume full staple-row deployment from intact cartridge appearance or completed knife transection on a robotic Stapler 45 reload.
- **WHEN:** After firing a robotic Stapler 45 reload even when no visible cartridge, knife, or pusher damage is observed during the procedure.
- **WHY:** Proximal leadscrew thread damage can prevent the shuttle from driving consecutive outer-row pushers upward, leaving multiple staples completely pristine and undeployed inside the cartridge while the rest of the staple line and knife cut proceed normally.
- **PROOF:** FDA MAUDE 2955842-2020-10440: Engineering evaluation of a Green Stapler 45 reload confirmed five outer-row pushers never moved upward (X-ray showed pristine staples) due to proximal leadscrew thread damage despite undamaged pushers, cartridge, and knife. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10016073))

### `SURG-081` — chemotherapy_tissue_stapling (`PRIMARY`)
- **DON'T:** DO NOT rely on zero stapler error alerts, intact staple shapes, or single-layer suture closure alone when firing a robotic Stapler 60 across chemotherapy-exposed gastric wall.
- **WHEN:** During the 4th or 5th firing of a robotic Stapler 60 on neoadjuvant chemotherapy-exposed stomach wall tissue without buttress reinforcement.
- **WHY:** Chemotherapy-exposed gastric wall can sustain a focal staple-line hole without generating clamping faults, stapler error alerts, or malformed staples, and simple intraoperative suturing of the visible defect fails to prevent a severe delayed postoperative anastomotic leak.
- **PROOF:** FDA MAUDE 2955842-2020-10441: On the 4th to 5th fire on chemotherapy-exposed stomach wall with no buttress, errors, or malformed staples, a staple-line hole occurred that was sutured closed yet resulted in a postoperative anastomotic leak requiring EndoVac therapy, 10 ICU days, and 3 extra weeks of hospitalization. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10016320))

### `SURG-082` — trocar_sleeve_jaw_clearance (`PRIMARY`)
- **DON'T:** NEVER fire an endoscopic linear stapler whose jaws resisted full opening upon passage through a laparoscopic trocar sleeve.
- **WHEN:** During laparoscopic gastric bypass or GI stapling immediately after passing an endoscopic stapler through a trocar sleeve when the jaws fail to open completely.
- **WHY:** Mechanical binding or deformation incurred while forcing restricted jaws open misaligns the anvil-cartridge closure geometry, causing complete failure of staple closure and formation upon firing and forcing additional gastric resection with a replacement stapler.
- **PROOF:** FDA MAUDE 1219930-2008-00173: In a laparoscopic gastric bypass, stapler jaws failed to open fully after trocar sleeve insertion; after the user forced them open and fired, staples neither closed nor formed, requiring a new stapler and additional stomach resection. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1002007))

### `SURG-083` — stapler_chassis_reuse_after_misfire (`PRIMARY`)
- **DON'T:** DO NOT install a second loading unit onto the same surgical stapler chassis after an abnormal firing sound or open-staple misfire.
- **WHEN:** Immediately after actuating a multi-fire surgical stapler during gastrectomy or GI anastomosis produces an abnormal noise alongside open, deformed staples.
- **WHY:** Abnormal actuation noise coupled with open, deformed staples indicates a structural alignment or firing-drive fault in the reusable stapler body rather than the single cartridge, so loading a second cartridge onto the same chassis reproduces the identical misfire.
- **PROOF:** FDA MAUDE 1219930-2008-00174: During a gastrectomy, an abnormal noise preceded open, deformed staples; firing a second loading unit on the same device reproduced the exact same failure, extending surgery by 1.5 hours and forcing laparoscopic hand-sewn anastomosis. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1002008))

### `SURG-084` — thoracoscopic_overlapping_staple_fires (`PRIMARY`)
- **DON'T:** NEVER fire a third consecutive stapler load of the same reload lot across the same already-stapled lung parenchyma during VATS wedge resection.
- **WHEN:** During video-assisted thoracoscopic (VATS) lung wedge resection after two prior firings from the same reload lot on the same portion of lung tissue.
- **WHY:** Cumulative tissue thickness, prior staple interference, or lot-specific reload dysfunction prevents staple formation while the integrated knife still cleanly transects the lung parenchyma, creating an unsealed cut lung surface that forces emergent open thoracotomy.
- **PROOF:** FDA MAUDE 1219930-2008-00175: During VATS wedge resection, after two loads of the same lot on the same lung segment, the third firing cut lung tissue without forming staples, forcing emergent formal thoracotomy, linear stapler correction, and Thoracic ICU admission. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1002009))

### `SURG-085` — asymmetric_staple_line_extraction (`PRIMARY`)
- **DON'T:** DO NOT forcibly pull or extract a surgical stapler that meets resistance after failing to cut tissue or stapling only one side.
- **WHEN:** During colon resection immediately after firing when inspection or withdrawal resistance reveals incomplete tissue cutting and unilateral stapling.
- **WHY:** Uncut tissue bridges and unilaterally deployed staples tether the colonic wall to the stapler jaws; applying traction to force extraction tears the bowel wall, causing moderate hemorrhage and forcing conversion to an open manual anastomosis.
- **PROOF:** FDA MAUDE 1219930-2008-00171: During colon resection, a stapler failed to cut tissue and stapled only one side; difficult extraction tore the patient's tissue with moderate blood loss, forcing conversion to open manual anastomosis. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1002010))

### `SURG-086` — pre_application_safety_lock_fracture (`PRIMARY`)
- **DON'T:** NEVER force insertion of a surgical stapler through narrow gynecologic or pelvic anatomy when introduction resistance is encountered.
- **WHEN:** During gynecologic or tight pelvic access when advancing the surgical stapler shaft into the operative field meets mechanical resistance.
- **WHY:** Excessive axial or bending force during difficult introduction can fracture the stapler's security lock prior to tissue clamping, causing the device to jam internally during use and risking iatrogenic fistula formation such as a vaginal fistula.
- **PROOF:** FDA MAUDE 1219930-2008-00172: In a GYN procedure where introduction was difficult, the security lock broke and the instrument jammed inside the patient (believed broken prior to or during introduction), extending surgery ~30 minutes with suspected vaginal fistula. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1002011))

### `SURG-087` — circular_stapler_incomplete_cut_rescue (`PRIMARY`)
- **DON'T:** NEVER attempt blind or forceful transanal withdrawal of a fired circular EEA stapler when an uncut proximal colon bridge traps the head.
- **WHEN:** After firing a circular end-to-end anastomosis stapler in low anterior resection when part of the proximal colon remains uncut and immobilizes the device.
- **WHY:** An intact proximal colonic bridge anchors the anvil/housing assembly across the staple ring; pulling against the uncut tissue risks tearing the bowel, requiring anvil detachment to remove the stapler body and resection of trapped proximal and distal colon to redo the anastomosis.
- **PROOF:** FDA MAUDE 2647580-2008-00091: In a low anterior resection EEA, uncut proximal colon prevented stapler removal; the surgeon had to detach the anvil to extract the stapler, then resect both distal and proximal colon to retrieve the anvil and create a second anastomosis. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1002012))

### `SURG-088` — circular_anastomosis_donut_false_reassurance (`PRIMARY`)
- **DON'T:** NEVER accept complete tissue donuts and a visible Mylar-ring cut as proof of staple integrity after a high-force or silent circular stapler firing.
- **WHEN:** During laparoscopic sigmoidectomy after firing a circular stapler that required excessive handle force, failed to close the firing handle completely, or lacked audible feedback.
- **WHY:** The circular blade can still sever the Mylar ring and produce two intact tissue donuts even when incomplete handle stroke leaves staples only half-closed instead of proper B-shapes, creating a false-normal visual check that leaks on air-testing and forces open conversion.
- **PROOF:** FDA MAUDE 1219930-2008-00170: In a laparoscopic sigmoidectomy with excessive firing force, incomplete handle closure, and no audible feedback, Mylar-ring cut and donuts were complete, yet air-leak testing bubbled from half-closed non-B-shaped staples, forcing open conversion. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1002013))

### `SURG-089` — loose_staple_cavity_retention (`PRIMARY`)
- **DON'T:** NEVER conclude a pelvic stapling procedure without cavity inspection and retrieval after a stapler fails to deploy staples into tissue.
- **WHEN:** During low anterior resection immediately after firing a surgical stapler that fails to form or anchor staples in the target tissue.
- **WHY:** When staple formation fails completely rather than jamming inside the cartridge, loose unformed staples can spill directly out of the cartridge into the pelvic or peritoneal cavity, leaving retained metallic foreign bodies unless systematically retrieved.
- **PROOF:** FDA MAUDE 2647580-2008-00090: During a low anterior resection, the stapler failed to staple and dropped its staples loose into the patient's cavity, requiring intraoperative retrieval that extended surgery by ~30 minutes. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1002014))

### `SURG-090` — circular_stapler_anvil_coupling (`PRIMARY`)
- **DON'T:** DO NOT reuse an already-deployed OrVil anvil with an EEAXL25 stapler after a failed coupling attempt on a standard EEA25 stapler
- **WHEN:** Laparoscopic gastric banding or upper GI anastomosis when switching from a short-shaft EEA25 to an extended-length EEAXL25 after failed anvil-to-center-rod mating
- **WHY:** Failed laparoscopic mating attempts with an undersized stapler can compromise or misalign the OrVil anvil interface, causing repeat docking failure even with an extended-reach EEAXL25 and forcing open laparotomy with full OrVil replacement and multi-hour operative delay.
- **PROOF:** FDA MAUDE 1219930-2008-00169 (mdrfoi__id=1002015): During laparoscopic gastric banding, the OrVil failed to connect to an EEA25 and then failed a second attempt with an EEAXL25 using the same OrVil, forcing laparotomy, placement of a new OrVil with a new EEAXL25, and a 3.5-hour surgical extension. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1002015))

### `SURG-091` — circular_stapler_extraction (`PRIMARY`)
- **DON'T:** NEVER withdraw a circular stapler through a sigmoid anastomosis under blind traction without verifying unobstructed release of the freshly stapled tissue ring
- **WHEN:** Immediately after firing and achieving a complete circular transection cut during colorectal or sigmoid anastomosis construction
- **WHY:** Even after complete circular knife transection, withdrawal friction or anvil-head hang-up against the newly formed staple line can shear the freshly stapled bowel wall, destroying anastomotic integrity and forcing segmental re-resection and re-anastomosis.
- **PROOF:** FDA MAUDE 1219930-2008-00168 (mdrfoi__id=1002016): During a sigmoid resection, the circular stapler achieved a complete transection cut of the anastomosis, yet upon removing the device the tissue tore, requiring resection of the damaged segment, re-anastomosis with a new instrument, and 1 hour of added surgery. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1002016))

### `SURG-092` — circular_stapler_incomplete_transection (`PRIMARY`)
- **DON'T:** DO NOT pull a circular stapler free by force when resistance indicates an incomplete circular knife cut across the anastomotic ring
- **WHEN:** Circular stapler withdrawal following firing in bowel resection when tactile resistance or partial tissue tethering signals incomplete 360-degree transection
- **WHY:** An incomplete circular blade stroke (such as 5/8 of the circumference) leaves the uncut tissue sector mechanically anchored around the stapler housing; applying extraction force avulses and tears the anastomotic margin, sacrificing bowel length and mandating a lower resection.
- **PROOF:** FDA MAUDE 1219930-2008-00167 (mdrfoi__id=1002019): During a bowel resection, the circular stapler knife cut only 5/8 of the anastomosis; pulling the instrument off the tissue damaged the bowel wall and forced a lower resection to construct a new anastomosis. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1002019))

### `SURG-093` — laparoscopic_stapler_misfire_recovery (`PRIMARY`)
- **DON'T:** NEVER blindly fire a second identical laparoscopic stapler after an initial cartridge divides non-thickened colon without forming any staples
- **WHEN:** Laparoscopic colonic transection when opening the jaws after firing reveals zero formed staples despite normal, non-thickened tissue thickness
- **WHY:** Repeating the same laparoscopic stapling approach after an unexplained zero-staple deployment exposes the patient to a second unstapled division and compounded hemorrhage, rapidly exhausting laparoscopic control and forcing emergent open laparotomy.
- **PROOF:** FDA MAUDE 1219930-2008-00164 (mdrfoi__id=1002020): During laparoscopic sigmoid transection without thickened tissue in the cartridge jaws, firing a new cartridge formed zero staples with <250 cc bleeding; a second instrument reproduced the exact zero-staple failure, forcing conversion to open laparotomy and adding 1 hour. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1002020))

### `SURG-094` — hepatic_vascular_stapling (`PRIMARY`)
- **DON'T:** DO NOT fire a surgical staple load adjacent to the inferior vena cava during hepatic lobectomy without positive physical clearance and vascular shielding
- **WHEN:** Parenchymal or vascular pedicle division during right hepatic lobectomy in close anatomical proximity to the retrohepatic inferior vena cava
- **WHY:** Staple legs or the advancing stapler tip/load operating near an unshielded vena cava wall can perforate the high-flow low-pressure venous wall, creating life-threatening hemorrhage that requires immediate vascular repair to prevent permanent injury.
- **PROOF:** FDA MAUDE 1219930-2008-00120 (mdrfoi__id=1003831): During a right hepatic lobectomy, a disposable surgical stapler (North Haven USS) caused a hole in the vena cava attributed to the staple load, requiring surgical intervention to prevent permanent damage. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1003831))

### `SURG-095` — stapler_mechanical_integrity (`PRIMARY`)
- **DON'T:** NEVER close an operative field after stapler firing without inspecting the withdrawn stapler knife blade and locking mechanism for structural completeness
- **WHEN:** Any thoracic or thoracoabdominal stapling procedure prior to surgical closure, especially after high-force or awkward-angle firings
- **WHY:** Internal fracture of the stapler blade and locking mechanism can leave millimeter-to-centimeter sharp metallic components in situ undetected; delayed radiographic discovery forces a high-morbidity re-operation or permanent retention when extraction risk exceeds retention risk.
- **PROOF:** FDA MAUDE 1219930-2008-00132 (mdrfoi__id=1003848): On post-operative follow-up chest X-ray, a retained 1 cm x 7 mm x 2 mm piece of stapler blade and locking mechanism was discovered inside the patient and judged riskier to extract than to leave permanently in place. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1003848))

### `SURG-096` — circular_stapler_anvil_rescue (`PRIMARY`)
- **DON'T:** NEVER pull an intact circular stapler assembly across an anastomotic lip when the anvil hangs up during low anterior resection withdrawal
- **WHEN:** Low anterior resection when a circular stapler anvil snags on the colorectal anastomotic lip and resists standard axial withdrawal
- **WHY:** Levering or pulling the coupled anvil-shaft unit against a deep pelvic anastomotic lip concentrates shear directly on the fresh staple ring, risking disruption or leak; uncoupling the anvil in situ allows independent, atraumatic retrieval with graspers.
- **PROOF:** FDA MAUDE 1219930-2008-00180 (mdrfoi__id=1004730): During a low anterior resection, the circular stapler anvil caught on the anastomotic lip and could not be removed; detaching the anvil from the device shaft and extracting it separately with graspers prevented blood loss and staple-line leak at a cost of 40 added minutes. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1004730))

### `SURG-097` — pelvic_stapler_jam_release (`PRIMARY`)
- **DON'T:** DO NOT cut a locked stapler off the bowel wall in deep pelvic surgery without immediate proximal control and planned re-stapling of the divided margin
- **WHEN:** Deep rectal resection when a fired linear or transverse stapler fails to unclamp/open in the narrow pelvic cavity
- **WHY:** When a jammed stapler must be severed free from clamped rectum in a confined pelvis, releasing or transecting across the locked jaws breaches the sealed bowel lumen, producing immediate fecal/enteric leakage unless controlled and re-closed with a replacement stapler.
- **PROOF:** FDA MAUDE 1219930-2008-00182 (mdrfoi__id=1004732): During a deep rectum resection, the stapler could not be opened after firing; cutting the instrument off the bowel caused bowel leakage and required a new instrument to re-close the tissue, extending surgery by 30 minutes. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1004732))

### `SURG-098` — stapler_cartridge_reload_protocol (`PRIMARY`)
- **DON'T:** NEVER reload a fresh staple cartridge into the same stapler chassis after a prior firing produces malformed non-B-shaped staples
- **WHEN:** Colectomy or GI anastomosis immediately after observing malformed staples lacking proper "B" closure and anastomotic separation on a fired load
- **WHY:** A deformed anvil pocket, misaligned firing cam, or compromised stapler jaw gap persists across reloads on the same chassis, causing a fresh SULU cartridge to replicate malformed staple geometry and fail hemostasis/anastomotic apposition again.
- **PROOF:** FDA MAUDE 2647580-2008-00107 (mdrfoi__id=1004733): During a colectomy, fired staples were malformed with no "B" formation and the anastomosis fell apart; inserting a new load produced the identical non-"B" failure, forcing use of a third load and adding 2 hours of OR time. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1004733))

### `SURG-099` — multi_fire_anastomosis_traceability (`PRIMARY`)
- **DON'T:** DO NOT fire multiple stapler models and heterogeneous manufacturing lots across multi-segment colon resections without per-line device mapping and leak verification
- **WHEN:** Multi-segment colorectal resections employing multiple linear and transverse staplers (e.g., GIA 3.8 mm and TA 3.5 mm) across mixed lots and shelf ages
- **WHY:** Combining numerous staple lines from multiple devices and multi-year manufacturing lots without intraoperatively mapping and testing each line prevents post-leak root-cause localization and leaves defects across different staple heights or aged reloads undetected until re-operation.
- **PROOF:** FDA MAUDE 2647580-2008-00106 (mdrfoi__id=1004735): Following resection of the sigmoid, descending, and transverse colon using 9 staplers/SULUs across 5 lots (GIA6038L and TA6035S/L, with manufacturing dates spanning 11/2003 to 11/2007), the patient required re-operation for a staple-line leak whose originating staple line could not be identified. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1004735))

### `SURG-100` — gastric_sleeve_stapling (`PRIMARY`)
- **DON'T:** NEVER continue sequential stapler firings down a gastric sleeve line using additional identical instruments after the first stapler cuts tissue without deploying staples
- **WHEN:** Sleeve gastrectomy when the initial stapler firing divides gastric tissue without staple deployment or formation
- **WHY:** Repeatedly applying additional instruments of the same configuration after an unstapled gastric division multiplies full-thickness tissue defects along the greater curvature, rendering tubular sleeve reconstruction impossible and forcing conversion to formal gastrectomy with anastomosis.
- **PROOF:** FDA MAUDE 1219930-2008-00185 (mdrfoi__id=1004739): During a sleeve gastrectomy, the stapler cut and damaged tissue without stapling; the operator repeated firings with two additional instruments that all failed identically, destroying the sleeve and forcing conversion to a gastrectomy with anastomosis. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1004739))

### `SURG-101` — circular_stapler_shaft_sizing (`PRIMARY`)
- **DON'T:** DO NOT attempt minimally invasive upper-GI circular anastomosis with a standard-length EEA25 stapler when anatomical reach requires an extended-length shaft
- **WHEN:** Minimally invasive or laparoscopic gastrectomy requiring deep or high intra-abdominal circular anvil-to-head coupling
- **WHY:** An undersized stapler shaft cannot reach the placed anvil without excessive tissue tension or loss of visualization, making intracorporeal anvil-to-center-rod docking physically impossible and forcing unplanned open laparotomy with major operative delay.
- **PROOF:** FDA MAUDE 1219930-2008-00178 (mdrfoi__id=1004771): During a gastrectomy, an EEA25 stapler proved too short for the operator to connect the anvil to the head of the device, forcing conversion to open surgery and extending operating time by 2 hours. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1004771))

### `SURG-102` — eea_anastomosis_verification (`PRIMARY`)
- **DON'T:** NEVER clear an end-to-end stapled anastomosis solely on intact tissue donuts when handle squeeze resistance was abnormally high during firing.
- **WHEN:** Low anterior resection with end-to-end anastomosis using a circular disposable stapler where handle actuation feels stiff despite normal-thickness tissue.
- **WHY:** Abnormal handle resistance reflects mechanical binding or incomplete stroke delivery across the anvil-cartridge interface, which can still punch out intact-looking proximal/distal tissue donuts while leaving the distal staple line uncut and staples malformed, causing an occult anastomotic leak unless challenged with a formal leak test and direct distal inspection.
- **PROOF:** FDA MAUDE 1219930-2008-00196 (North Haven - USS Disposable Surgical Stapler): during low anterior resection, tissue was not overly thick yet handle squeeze was hard; removed donuts appeared normal, but the distal staple line remained uncut and a leak test exposed two malformed staples requiring manual suturing and a 30-minute delay. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1004925))

### `SURG-103` — stapler_tissue_thickness_compatibility (`PRIMARY`)
- **DON'T:** NEVER assume effortless EEA handle squeeze guarantees complete circular tissue transection when firing over a thick edge pre-stapled by a curved cutter.
- **WHEN:** Anterior resection performing an end-to-end anastomosis with an EEA stapler over a thick tissue margin previously closed by a curved cutter.
- **WHY:** A thickened, pre-stapled curved-cutter edge can exceed the effective blade-to-cut-ring shear capacity without transmitting obvious tactile resistance to the handle, allowing the operator to complete a smooth stroke that leaves an uncut tissue bridge across the lumen and forces manual division, suture repair, and fecal diversion.
- **PROOF:** FDA MAUDE 1219930-2008-00195 (North Haven - USS Disposable Surgical Stapler): during anterior resection after suturing/stapling with a curved cutter leaving a thick tissue edge, the EEA handle squeezed without difficulty yet left an uncut tissue bridge requiring manual division, oversewing, and creation of a temporary colostomy. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1004927))

### `SURG-104` — staple_height_selection (`PRIMARY`)
- **DON'T:** NEVER substitute a 4.8 mm staple-height EEA25 circular stapler where a 3.5 mm staple-height EEA2535 is required for a gastrojejunostomy.
- **WHEN:** Laparoscopic gastric bypass constructing a 25 mm circular stapled gastrojejunostomy in standard-thickness gastric-jejunal tissue.
- **WHY:** Closed 4.8 mm staples leave excessive tissue gap on wall thickness sized for 3.5 mm staples, failing to compress submucosal vessels sufficiently for hemostasis; the staple line appears intact initially but bleeds profusely postoperatively, precipitating hemorrhagic shock and cardiac arrest requiring open reoperation.
- **PROOF:** FDA MAUDE 1219930-2008-00192 (North Haven - USS Disposable Surgical Stapler): during laparoscopic gastric bypass, using an EEA25 with 4.8 mm staples instead of an EEA2535 with 3.5 mm staples caused severe postoperative gastrojejunostomy bleeding, patient code, and emergent open laparotomy to oversew the anastomosis. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1004982))

### `SURG-105` — staple_line_extrusion_failure (`PRIMARY`)
- **DON'T:** NEVER rely solely on focal suture oversewing to salvage a staple line after tissue visibly squeezes out of the jaws during firing.
- **WHEN:** Sigmoid resection where bowel tissue extrudes laterally or slips out of the stapler jaws during clamp closure or firing actuation.
- **WHY:** Extruded tissue cannot receive uniform B-form staple compression across the intended seromuscular purchase, leaving structurally weak or ischemic margins along the staple line; superficial suture reinforcement over a failed firing masks underlying disruption that breaks down within hours postoperatively under luminal pressure.
- **PROOF:** FDA MAUDE 1219930-2008-00187 (North Haven - USS Disposable Surgical Stapler): during sigmoid resection, tissue squeezed out during stapler firing and caused staple-line failure; despite intraoperative suturing of the staple line, the anastomosis broke down and leaked 6 hours postoperatively, requiring a 2.5-hour reoperation with 250 cc blood loss. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1004929))

### `SURG-106` — anastomotic_tension_mobilization (`PRIMARY`)
- **DON'T:** NEVER engage and clamp a circular stapler across a colonic anastomosis before completing full tension-free mobilization of the colon.
- **WHEN:** Colonic resection preparing to approximate proximal and distal bowel ends with a circular anastomotic stapler.
- **WHY:** Clamping the stapler while the proximal colon remains tethered puts mechanical traction directly across the engaged bowel wall and mesentery, forcing subsequent mobilization maneuvers to tug on a fixed device-tissue junction and predisposing the staple line to mucosal/vascular tearing and delayed hemorrhage.
- **PROOF:** FDA MAUDE 1219930-2008-00191 (North Haven - USS Disposable Surgical Stapler): during colon resection, after applying the circular stapler the surgeon observed the anastomosis was being pulled and had to mobilize the colon afterward; the patient developed ICU rectal bleeding 5-6 hours postoperatively requiring return to the OR. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1004981))

### `SURG-107` — post_anastomosis_hemorrhage_screening (`PRIMARY`)
- **DON'T:** NEVER treat intact anastomotic donuts and a negative air leak test as ruling out delayed anastomotic hemorrhage when pre-existing bleeding or anastomotic tension occurred.
- **WHEN:** Post-anastomotic intraoperative verification after a colorectal resection complicated by pre-application bleeding or anastomotic traction.
- **WHY:** Air insufflation tests transmural pneumostatic seal and donut inspection confirms circumferential tissue capture, neither of which detects unsecured intraluminal submucosal bleeding or traction-injured staple-line vessels that can tamponade transiently under spasm and re-bleed massively 5-6 hours postoperatively in the ICU.
- **PROOF:** FDA MAUDE 1219930-2008-00191 (North Haven - USS Disposable Surgical Stapler): despite confirmed normal donuts and a negative air leak test during colon resection where prior bleeding and anastomotic pulling had occurred, the patient developed acute rectal bleeding in the ICU 5-6 hours later requiring reoperation. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1004981))

### `SURG-108` — duodenal_purse_string_tearing (`PRIMARY`)
- **DON'T:** NEVER fire a purse-stringed circular anvil inside the duodenum for a hemi-double gastroduodenostomy without assessing distal duodenal wall strain.
- **WHEN:** Laparoscopy-assisted distal gastrectomy performing a hemi-double-stapled gastroduodenostomy with a purse-string and circular anvil seated on the duodenum.
- **WHY:** The thin-walled, less-compliant distal duodenum is vulnerable to radial stretching and shear around a rigid anvil shoulder and purse-string cinch during approximation and firing, causing a 5-8 mm full-thickness tear distal to the staple line that invalidates the anastomosis and forces further resection.
- **PROOF:** FDA MAUDE 1219930-2008-00190 (North Haven - USS Disposable Surgical Stapler): during laparoscopy-assisted distal gastrectomy with purse-string and anvil placed on the duodenum for hemi-double anastomosis, firing produced a 5-8 mm tear on the distal duodenum requiring additional resection, manual suturing, and 30 extra minutes of surgery. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1004932))

### `SURG-109` — double_stapled_cross_firing (`PRIMARY`)
- **DON'T:** NEVER fire an EEA circular stapler across a colon stump closed with a TA linear stapler without having a backup stapler ready for simultaneous staple-and-cut failure.
- **WHEN:** Low anterior resection performing a double-stapled end-to-end anastomosis by firing a circular EEA stapler through a colon stump closed with a TA linear stapler.
- **WHY:** Crossing a pre-existing TA titanium staple line alters local tissue compression and blade load; if the EEA firing mechanism fails to overcome the resistance or jams against the linear staple row, both staple formation and circular knife transection fail simultaneously, stalling the anastomosis mid-procedure.
- **PROOF:** FDA MAUDE 1219930-2008-00188 (North Haven - USS Disposable Surgical Stapler): during low anterior resection with end-to-end anastomosis after closing the colon with a TA stapler, firing the EEA stapler resulted in neither staple formation nor tissue cutting, requiring a new instrument to complete the anastomosis. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1004930))

### `SURG-110` — intraluminal_anvil_impaction (`PRIMARY`)
- **DON'T:** NEVER persist with repeated transrectal extraction attempts when a curved intraluminal stapler jams and leaves its anvil stuck in the rectum.
- **WHEN:** Rectal end-to-end anastomosis (such as colostomy reversal) where a curved intraluminal stapler jams on firing and the anvil detaches into the rectum.
- **WHY:** Fracture and dislodgement of the internal plastic cut-ring inside the anvil mechanically locks the anvil against the rectal wall or staple line; forceful repeated transrectal tugging fails to release the wedged hardware and progressively macerates the fragile rectal stump, turning a reversible takedown into repeat fecal diversion or risking permanent colostomy.
- **PROOF:** FDA MAUDE MW5005743 (Ethicon Endo-Surgery Curved Intraluminal Stapler): during colostomy reversal, mechanism misfire/jamming broke the anvil's internal plastic ring and lodged the anvil in the rectum; multiple failed transrectal removal attempts macerated tissue, forcing surgical takedown and a second temporary colostomy to avoid a permanent colostomy. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1005330))

### `SURG-111` — retained_anvil_extraction_audit (`PRIMARY`)
- **DON'T:** NEVER close the abdomen or conclude a stapled colon resection without visually verifying the anvil remains attached to the extracted EEA shaft.
- **WHEN:** Immediately upon withdrawing a circular anastomotic stapler from the colon or rectum after firing an end-to-end anastomosis.
- **WHY:** Anvil detachment from the trocar shaft can occur silently during extraction through a tight staple ring or narrow lumen; if not detected on the instrument tray immediately, the metallic anvil can migrate or become obscured behind mucosal folds/stool where even rescue colonoscopy fails to locate it.
- **PROOF:** FDA MAUDE 1219930-2008-00189 (North Haven - USS Disposable Surgical Stapler): during colon resection, upon withdrawing the circular stapler after anastomosis, the anvil detached and remained stuck in the colon; subsequent colonoscopy failed to locate the retained anvil. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1004931))

### `SURG-112` — incarcerated_stapler_release (`PRIMARY`)
- **DON'T:** NEVER yank a disposable surgical stapler out of the bowel when its mechanism locks onto the tissue after firing.
- **WHEN:** Colon resection where a fired disposable surgical stapler refuses to release or slide free from the stapled bowel tissue.
- **WHY:** Post-firing incarceration occurs when malformed staples, un-retracted pins/knife, or jammed jaws bridge across intact tissue; applying axial extraction traction against an anchored jaw risks avulsing the bowel wall or tearing the mesentery, whereas sharp manual division of the captured tissue safely frees the device for hand-sewn repair.
- **PROOF:** FDA MAUDE 2647580-2008-00111 (Ponce - USS Disposable Surgical Stapler): during colon resection, the stapler became stuck in the patient after firing; the operator had to manually cut the entrapped tissue to extract the device and complete the anastomosis with manual sutures. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1004926))

### `SURG-113` — laparoscopic_cartridge_shearing (`PRIMARY`)
- **DON'T:** NEVER pull forcefully on a laparoscopic linear stapler whose jaws closed without engaging staples; assume the cartridge can shear off the shaft in situ.
- **WHEN:** Laparoscopic appendectomy or tubular organ transection where trigger actuation closes the stapler jaws without deploying staples.
- **WHY:** A closed but un-fired cartridge may remain mechanically wedged onto tissue or jammed against the anvil channel; applying withdrawal torque can fracture the cartridge-to-shaft coupling and leave a free-floating or tissue-pinned foreign body in the abdomen unless resected en bloc with a second proximal stapler firing and verified via cavity sweep.
- **PROOF:** FDA MAUDE MW5094491 (Covidien Surgical Stapler): during laparoscopic appendectomy, pulling the trigger closed the jaws without firing staples, and attempting to remove the stapler snapped the cartridge off the shaft inside the abdomen; the surgeon had to fire a second stapler proximal to the detached cartridge to remove both the appendix and cartridge together. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10055842))

### `SURG-114` — intraoperative_blade_fracture (`PRIMARY`)
- **DON'T:** NEVER treat an incomplete laparoscopic stapler firing as a benign jam without checking both for a snapped internal blade and an unstapled bowel defect.
- **WHEN:** Laparoscopic gastric bypass or bowel transection when a stapler experiences abnormal firing interruption or partial cut/staple failure.
- **WHY:** Excessive load during the cutting stroke can fracture the internal knife blade while decoupling staple formation, leaving both a sharp metallic fragment inside the peritoneal/luminal space and a full-thickness unstapled enterotomy that will cause peritonitis or retained-instrument injury if not immediately retrieved and sutured.
- **PROOF:** FDA MAUDE 1219930-2008-00119 (North Haven - USS Disposable Surgical Stapler): during laparoscopic gastric bypass, firing the stapler caused the internal blade to snap off inside the patient while leaving an unstapled hole in the bowel, requiring foreign-body retrieval, suture closure, and a 15-minute OR delay (MedWatch codes for cuts/tears by device). ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1006359))

### `SURG-115` — pre_fire_jaw_entrapment (`PRIMARY`)
- **DON'T:** NEVER close surgical stapler jaws during gastrectomy before visually confirming adjacent small bowel is completely clear of the clamp path.
- **WHEN:** Positioning and closing a surgical stapler across gastric tissue during gastrectomy in proximity to mobile small bowel loops.
- **WHY:** The mechanical advantage of stapler jaw closure alone—prior to safety release or trigger firing—exerts enough focal crush and shear stress to lacerate seromuscular and full-thickness small bowel wall caught in the heel or tip of the jaws, creating an iatrogenic enterotomy before a single staple is deployed.
- **PROOF:** FDA MAUDE 1219930-2008-00197 (North Haven - USS Disposable Surgical Stapler): during gastrectomy, even before the stapler was fired, a segment of small bowel was pinched by the closing device and torn, forcing abandonment of the stapler and conversion to manual suturing. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1004924))

### `SURG-116` — airway_fire_oxygen_cutoff_before_extubation (`PRIMARY`)
- **DON'T:** NEVER pull an ignited endotracheal tube out of a patient while 100% oxygen is still flowing through the circuit.
- **WHEN:** During an active operating room airway fire with an endotracheal tube in place under general anesthesia.
- **WHY:** Withdrawing a burning endotracheal tube while 100% oxygen is blasting through the lumen turns the tube into a flamethrower, projecting intense fire outward and worsening thermal injury.
- **PROOF:** Max Feinstein (Mount Sinai anesthesiology resident, 'Patient on fire - anesthesia emergency in the operating room [part 1]') warns that pulling an ETT with 100% oxygen blasting through it turns the tube into a flamethrower. ([source](https://www.youtube.com/watch?v=U3i-Fp9sAgE))

### `SURG-117` — airway_fire_immediate_extubation (`PRIMARY`)
- **DON'T:** DO NOT leave an endotracheal tube inside the airway during an airway fire once the oxygen flow has been turned down.
- **WHEN:** Immediately after halting surgery and turning down oxygen concentration during an intraoperative airway fire.
- **WHY:** Although extubating a patient under general anesthesia feels counterintuitive, many endotracheal tubes act as a fuel source that continues burning and can melt directly into the patient's airway, causing severe internal damage.
- **PROOF:** Max Feinstein ('Patient on fire - anesthesia emergency in the operating room [part 1]') explains that despite feeling counterintuitive under general anesthesia, the ETT must be removed right away after dropping oxygen. ([source](https://www.youtube.com/watch?v=U3i-Fp9sAgE))

### `SURG-118` — airway_fire_drape_smoke_halt (`PRIMARY`)
- **DON'T:** NEVER keep surgery or electrocautery (such as a Bovie) running when smoke appears from under the surgical drapes.
- **WHEN:** During any operation using electrocautery (Bovie) near surgical drapes, endotracheal tubes, and supplemental oxygen.
- **WHY:** Smoke emerging from under drapes can signal an active mouth or airway fire sustained by the triad of Bovie ignition, drape/ETT fuel, and oxygen oxidizer; failing to stop surgery immediately allows rapid fire escalation.
- **PROOF:** Max Feinstein ('Patient on fire - anesthesia emergency in the operating room [part 1]') cites 50-200 US airway fires per year driven by Bovie electrocautery, ETT/drape fuel, and oxygen, requiring immediate surgical halt when smoke appears. ([source](https://www.youtube.com/watch?v=U3i-Fp9sAgE))

### `SURG-119` — airway_fire_extinguish_sequence (`PRIMARY`)
- **DON'T:** DO NOT attempt to extinguish an airway fire before turning down oxygen flow and removing the burning endotracheal tube.
- **WHEN:** When responding to an active airway fire in an intubated patient in the operating room.
- **WHY:** Trying to extinguish the fire while leaving the oxygen-fed endotracheal tube in place leaves the active fuel source inside the patient, allowing the tube to keep burning and melt into the airway tissue.
- **PROOF:** Max Feinstein ('Patient on fire - anesthesia emergency in the operating room [part 1]') specifies the exact sequence: stop surgery, turn down oxygen, remove the ETT fuel source, and then extinguish the fire on short notice. ([source](https://www.youtube.com/watch?v=U3i-Fp9sAgE))

### `SURG-121` — or_medication_blunt_needle_syringe_safety (`PRIMARY`)
- **DON'T:** DO NOT draw medications from operating room vials without a blunt-tip needle and an appropriately sized syringe.
- **WHEN:** Whenever drawing anesthetic medications—particularly paralytics—from vials into syringes in the operating room.
- **WHY:** Using needles in the OR carries an ever-present risk of inadvertent needle sticks to yourself, the patient, or staff, which can cause severe harm if paralytics or other potent anesthetic drugs are accidentally injected.
- **PROOF:** Max Feinstein ('How Anesthesiologists Draw Medications from a Vial in the Operating Room [part 1]') instructs grabbing an appropriately sized syringe and a blunt-tip needle to prevent needle sticks involving paralytics. ([source](https://www.youtube.com/watch?v=pZkPyNjo4wA))

### `SURG-124` — or_induction_baseline_monitoring (`PRIMARY`)
- **DON'T:** DO NOT administer intravenous relaxing or sleep induction medications before verifying blood pressure cuff, EKG, and pulse oximeter placement.
- **WHEN:** Immediately prior to pushing any intravenous anxiolytic (10-15 second onset) or sleep induction drug in the OR.
- **WHY:** Pushing rapid-onset intravenous sedatives or induction agents without baseline blood pressure, ECG, and pulse oximetry attached leaves sudden hemodynamic drops or hypoxia unmonitored during the critical onset window.
- **PROOF:** Max Feinstein ('What Anesthesiologists Are Actually Thinking During Induction [part 1]') verifies the BP cuff, EKG stickers, and pulse oximeter and cycles the BP cuff before giving the 10-15 second onset relaxing medication and sleep agent. ([source](https://www.youtube.com/watch?v=0wwQ0ERX98I))

### `SURG-126` — medication_dosage_calculation (`PRIMARY`)
- **DON'T:** NEVER administer or calculate high-risk medication dosages using unchecked mental or manual arithmetic without an independent math verification step.
- **WHEN:** When prescribing, compounding, or administering weight-based or high-alert inpatient medications under time pressure.
- **WHY:** A single manual arithmetic or unit-conversion slip causes an avoidable fatal iatrogenic overdose, which constitutes negligence as a matter of law and can be prosecuted or classified as medical error homicide even without intent to harm.
- **PROOF:** HN Veteran hNewsLover99 in 'Medical error is third biggest cause of death in the US' citing the fatal chemotherapy dosage miscalculation of Boston Globe journalist Betsy Lehman and its classification as negligent medical error homicide. ([source](https://news.ycombinator.com/item?id=11627213))

### `SURG-128` — surgical_procedural_checklists (`PRIMARY`)
- **DON'T:** NEVER rely on clinician memory or informal habit for multi-step manual clinical and surgical procedures instead of rigorously executing a standardized checklist.
- **WHEN:** When performing recurring manual diagnostic, perioperative, or bedside hospital procedures across busy clinical teams.
- **WHY:** Unlike automated software safeguards, human memory degrades under fatigue and distraction, causing the exact same omitted steps and preventable patient harm to recur indefinitely when checklists are treated as optional rather than mandatory.
- **PROOF:** HN Veteran ncmncm in 'Study Suggests Medical Errors Now Third Leading Cause of Death in U.S. (2016)' noting that medicine relies on manual procedures that repeat the same lethal mistakes whenever proven checklists are skipped or applied inconsistently. ([source](https://news.ycombinator.com/item?id=31664748))

### `SURG-129` — psychiatric_pharmacotherapy (`PRIMARY`)
- **DON'T:** DO NOT evaluate an antidepressant as ineffective after a few days of therapy or discontinue it abruptly without a structured taper.
- **WHEN:** When initiating, titrating, or discontinuing prescription antidepressant medications in outpatient or follow-up clinical care.
- **WHY:** Antidepressants require weeks to accumulate to therapeutic effect, so early mood improvement over a couple of days reflects only the relief of taking action, while premature stopping or failing to taper triggers withdrawal destabilization and false treatment failure.
- **PROOF:** HN Veteran jfoutz in 'Researchers: Medical errors now third leading cause of death in US' explaining antidepressant pharmacological build-up timelines, initial psychological relief vs. true onset, and mandatory tapering. ([source](https://news.ycombinator.com/item?id=12772943))

### `SURG-131` — cardiorespiratory_sleep_diagnostics (`PRIMARY`)
- **DON'T:** DO NOT diagnose nocturnal racing heart, adrenaline rushes, and daytime mood or concentration decline as purely psychiatric without ordering a sleep study to rule out occult sleep apnea.
- **WHEN:** When evaluating patients presenting with unexplained nighttime tachycardia, adrenaline surges, poor daytime concentration, and mood disturbances, especially when sleeping supine.
- **WHY:** Repeated nocturnal apnea episodes drop blood oxygen saturation and force the body into a sympathetic fight-or-flight state with adrenaline spikes and fragmented sleep, leading to misdirected psychiatric treatment while hypoxic cardiovascular strain continues undiagnosed.
- **PROOF:** HN Veteran deftnerd in 'Researchers: Medical errors now third leading cause of death in US' detailing how undiagnosed obstructive apnea during sleep drops O2 saturation and triggers fight-or-flight adrenaline surges mimicking daytime anxiety/mood issues. ([source](https://news.ycombinator.com/item?id=12772943))

### `SURG-132` — inpatient_care_coordination (`PRIMARY`)
- **DON'T:** NEVER rely on pagers, ad-hoc phone calls, or static long-term EMR notes alone to communicate rapidly changing inpatient care plans across shift transitions.
- **WHEN:** When updating active treatment plans, medication changes, or acute status shifts across nurses, physicians, and incoming shift teams.
- **WHY:** EMRs are built for static long-term documentation rather than live plan evolution, while verbal calls and pagers leave zero persistent shared record, rendering critical real-time plan changes completely invisible to the next clinician taking over.
- **PROOF:** HN Veteran ashearer (Care Thread, deployed at Partners / Brigham & Women's Hospital) in 'Medical error in hospitals is the third leading cause of death in the U.S.' explaining why real-time plan changes vanish between shifts on pagers and phones. ([source](https://news.ycombinator.com/item?id=11676174))

### `SURG-140` — emergency_triage_compliance (`PRIMARY`)
- **DON'T:** NEVER gate, delay, or condition emergency room triage and stabilization on collecting insurance or patient registration information.
- **WHEN:** When designing emergency department intake, patient registration workflows, and back-office automation software.
- **WHY:** Collecting insurance or registration before triage and stabilization violates emergency care law and exposes the hospital to catastrophic malpractice lawsuits and multimillion-dollar liability whenever delayed treatment worsens an acute condition.
- **PROOF:** HN Veteran trollbridge in 'Launch HN: Cenote (YC W25) – Back Office Automation for Medical Clinics' warning that tying ER registration to patient care is blatantly illegal and creates multimillion-dollar lawsuit exposure if anything goes wrong. ([source](https://news.ycombinator.com/item?id=43280836))

### `SURG-001` — anesthesiology (`ENCYC`)
- **DON'T:** NEVER administer triggering volatile anesthetic agents or succinylcholine to patients susceptible to malignant hyperthermia.
- **WHEN:** During general anesthesia in individuals with MH susceptibility (at least six known genetic mutations—most commonly autosomal dominant RYR1—new mutations, or associated inherited myopathies such as central core disease).
- **WHY:** Triggering volatile anesthetics or succinylcholine induce massive release of stored calcium ions inside muscle cells, causing sustained muscle fiber contraction, excessive heat generation, metabolic acidosis, muscle breakdown, and life-threatening hyperkalemia.
- **PROOF:** Malignant hyperthermia (MH) hypermetabolic crisis (RYR1-mediated intracellular calcium release, ~75% mortality if untreated). ([source](https://en.wikipedia.org/wiki/Malignant_hyperthermia))

### `SURG-002` — anesthesiology (`ENCYC`)
- **DON'T:** NEVER withhold dantrolene and rapid cooling once malignant hyperthermia (muscle rigidity, fever, tachycardia) develops under anesthesia.
- **WHEN:** Intraoperative onset of muscle rigidity, fever, and tachycardia following exposure to volatile anesthetic agents or succinylcholine.
- **WHY:** Unchecked intracellular calcium release sustains hypermetabolic muscle contraction, hyperthermia, metabolic acidosis, rhabdomyolysis, and high blood potassium, raising mortality from ~5% with prompt dantrolene and cooling to ~75% without treatment.
- **PROOF:** Lethal progression of untreated malignant hyperthermia (~75% mortality without proper treatment vs ~5% with dantrolene and rapid cooling). ([source](https://en.wikipedia.org/wiki/Malignant_hyperthermia))

### `SURG-004` — critical_care_and_emergency_medicine (`ENCYC`)
- **DON'T:** DO NOT rely solely on intravenous fluid replacement to correct hypotension once sepsis enters septic shock.
- **WHEN:** In sepsis complicated by persistent low blood pressure that fails to improve after fluid replacement.
- **WHY:** Septic shock is characterized by circulatory hypotension unresponsive to fluid replacement alone, requiring vasoactive medications to raise blood pressure and restore organ perfusion.
- **PROOF:** Fluid-refractory hypotension defining septic shock. ([source](https://en.wikipedia.org/wiki/Sepsis))

### `SURG-005` — emergency_and_vascular_medicine (`ENCYC`)
- **DON'T:** DO NOT treat pulmonary embolism with low-molecular-weight heparin in patients with renal failure or a high risk of bleeding.
- **WHEN:** Selecting anticoagulation for confirmed or suspected pulmonary embolism in patients with concurrent renal failure or high bleeding risk.
- **WHY:** Low-molecular-weight heparin is unsafe and not recommended in renal failure or high-bleeding-risk states, requiring alternative safe anticoagulants or mechanical protection such as a temporary vena cava filter when blood thinners are inappropriate.
- **PROOF:** Low-molecular-weight heparin (LMWH) contraindication in pulmonary embolism (PE) with renal failure or high bleeding risk. ([source](https://en.wikipedia.org/wiki/Pulmonary_embolism))

### `SURG-006` — emergency_thoracic_medicine (`ENCYC`)
- **DON'T:** NEVER delay emergency reversal or expect spontaneous resolution in a pneumothorax exhibiting progressive hypoxia and falling blood pressure.
- **WHEN:** Sudden sharp unilateral chest pain and dyspnea evolving into steadily worsening oxygen shortage and hypotension (tension pneumothorax physiology).
- **WHY:** Damaged pleural or lung tissue forms a one-way valve that traps air and drives pleural pressure above surrounding levels, progressively collapsing cardiopulmonary function into fatal obstructive shock unless reversed.
- **PROOF:** Tension pneumothorax progressing to fatal obstructive shock. ([source](https://en.wikipedia.org/wiki/Pneumothorax))

### `SURG-007` — hematology_and_vascular_medicine (`ENCYC`)
- **DON'T:** NEVER continue administering any form of heparin when a patient develops falling platelet counts or new/worsening thrombosis on heparin therapy.
- **WHEN:** In any patient receiving any form of heparin who exhibits thrombocytopenia or new/worsening blood clots.
- **WHY:** Heparin triggers abnormal antibodies that activate platelets, causing them to release microparticles that activate thrombin and paradoxically drive severe intravascular thrombosis despite falling platelet counts.
- **PROOF:** Heparin-induced thrombocytopenia and thrombosis (HITT). ([source](https://en.wikipedia.org/wiki/Heparin-induced_thrombocytopenia))

### `SURG-008` — hematology_and_vascular_medicine (`ENCYC`)
- **DON'T:** DO NOT merely stop heparin without initiating a non-platelet-depleting alternative anticoagulant (danaparoid, fondaparinux, argatroban, or bivalirudin) in suspected or confirmed HIT.
- **WHEN:** Managing heparin-induced thrombocytopenia (HIT) immediately after discontinuing heparin.
- **WHY:** Antibody-mediated platelet activation and microparticle-driven thrombin generation maintain a high thrombotic risk after heparin cessation; the patient requires both thrombosis protection and an agent that will not reduce platelet counts further.
- **PROOF:** Progressive thrombosis in heparin-induced thrombocytopenia and thrombosis (HITT) when heparin is withdrawn without alternative anticoagulation. ([source](https://en.wikipedia.org/wiki/Heparin-induced_thrombocytopenia))

### `SURG-009` — hyperbaric_and_vascular_medicine (`ENCYC`)
- **DON'T:** DO NOT assume pulmonary alveolar capillaries will trap gas bubbles introduced into the lungs during pulmonary barotrauma or lung over-expansion injury.
- **WHEN:** Following lung over-expansion injury or pulmonary barotrauma (such as during diving ascent) where gas enters the pulmonary venous system.
- **WHY:** Unlike systemic venous inert gas bubbles that lodge harmlessly in lung capillaries, gas entering the pulmonary venous system bypasses alveolar capillary filtration and enters the systemic arterial circulation directly, creating a high risk of arterial embolism.
- **PROOF:** Arterial gas embolism (AGE) secondary to pulmonary barotrauma in divers. ([source](https://en.wikipedia.org/wiki/Air_embolism))

### `SURG-010` — hyperbaric_and_vascular_medicine (`ENCYC`)
- **DON'T:** NEVER dismiss systemic venous decompression gas bubbles as self-limiting in an individual with a patent foramen ovale (PFO).
- **WHEN:** During decompression when inert gas bubbles form in the systemic venous circulation of a patient with a patent foramen ovale.
- **WHY:** Venous bubbles normally filtered by pulmonary capillaries shunt through the patent foramen ovale into the systemic arterial circulation, lodging in cerebral vessels (causing embolic stroke) or coronary capillaries (causing myocardial ischaemia).
- **PROOF:** Paradoxical arterial gas embolism causing embolic stroke or myocardial ischaemia across a patent foramen ovale. ([source](https://en.wikipedia.org/wiki/Air_embolism))

### `SURG-011` — oncology_medication_safety (`ENCYC`)
- **DON'T:** NEVER administer vincristine intrathecally; deliver strictly via the intravenous route.
- **WHEN:** Chemotherapy administration for acute lymphocytic leukemia, acute myeloid leukemia, Hodgkin lymphoma, neuroblastoma, or small cell lung cancer, especially alongside intrathecal regimens.
- **WHY:** Vincristine (leurocristine) is a mitotic-inhibiting vinca alkaloid formulated exclusively for intravenous infusion; accidental intrathecal injection into the cerebrospinal fluid causes lethal central neurotoxicity and kills the patient.
- **PROOF:** Fatal intrathecal vincristine administration (lethal vinca alkaloid route error). ([source](https://en.wikipedia.org/wiki/Vincristine))

### `SURG-012` — oncology_pharmacology (`ENCYC`)
- **DON'T:** DO NOT administer vincristine during pregnancy without accounting for teratogenic fetal harm.
- **WHEN:** Systemic intravenous vincristine therapy in pregnant patients with hematologic malignancies or solid tumors.
- **WHY:** Vincristine arrests proper cell division, disrupting rapidly dividing fetal tissues and risking severe birth defects.
- **PROOF:** Vincristine-associated birth defects from mitotic inhibition during gestation. ([source](https://en.wikipedia.org/wiki/Vincristine))

### `SURG-013` — operative_safety (`ENCYC`)
- **DON'T:** NEVER close a surgical incision or conclude an invasive procedure without completing formal surgical counts covering swabs, gauze sponges, needles, whole instruments, and intact instrument fragments—augmented by team communication and supplementary detection when indicated.
- **WHEN:** Closure of any surgical cavity or invasive operative field involving countable sponges, swabs, needles, medical devices, or multi-part instruments.
- **WHY:** Failure to account for both whole items and broken instrument fragments leaves foreign bodies inside tissues, causing postoperative infection, chronic pain, organ damage, and reoperation.
- **PROOF:** Retained Surgical Item (RSI) / Unintentionally Retained Foreign Object (URFO) surgical never event. ([source](https://en.wikipedia.org/wiki/Retained_surgical_items))

### `SURG-014` — orthopedic_and_trauma_surgery (`ENCYC`)
- **DON'T:** NEVER delay surgical fasciotomy (opening the compartment) beyond six hours when acute compartment syndrome is present.
- **WHEN:** Acute compartment syndrome following bone fracture (including 1–10% of tibial shaft fractures), crush injury, or post-ischemic reperfusion, with intracompartmental pressure elevated above the normal 12–18 mmHg.
- **WHY:** Elevated intracompartmental pressure compromises capillary blood flow and tissue perfusion; exceeding six hours without surgical decompression causes irreversible muscle death, permanent nerve damage, Volkmann's contracture, and potential limb loss.
- **PROOF:** Volkmann's contracture, irreversible muscle/nerve necrosis, and limb loss from delayed decompression of acute compartment syndrome (>6 hours). ([source](https://en.wikipedia.org/wiki/Compartment_syndrome))

### `SURG-015` — surgical_asepsis (`ENCYC`)
- **DON'T:** NEVER reuse reusable surgical instruments or medical devices on another patient without full sterile processing reprocessing prior to reuse.
- **WHEN:** Turnover between surgical or invasive procedures using reusable instruments that contact incised skin or subcutaneous tissue.
- **WHY:** Bacteria adhering to inadequately reprocessed instruments directly infiltrate open surgical incisions, seeding superficial incisional or deeper surgical site infections during or after the procedure.
- **PROOF:** Instrument-borne Surgical Site Infection (SSI), where superficial incisional SSIs constitute >50% of reported cases. ([source](https://en.wikipedia.org/wiki/Surgical_site_infection))

### `SURG-017` — transfusion_medicine (`ENCYC`)
- **DON'T:** NEVER transfuse ABO-incompatible donor red blood cells—most critically type A donor blood into a type O recipient—even in volumes of only a few milliliters.
- **WHEN:** During blood transfusion in a recipient carrying anti-donor ABO antibodies (especially a type O recipient), within the first 24 hours of exposure.
- **WHY:** Host antibodies rapidly bind and destroy donor red blood cells upon contact, triggering a life-threatening acute hemolytic reaction from as little as a few milliliters of incompatible blood.
- **PROOF:** Acute hemolytic transfusion reaction (AHTR), presenting within 24 hours with maximum severity in type A-to-type O incompatibility. ([source](https://en.wikipedia.org/wiki/Acute_hemolytic_transfusion_reaction))

## Tier A — Empirical Failure Modes & Postmortems (22)

### `SURG-023` — surgical_safety_operations (`PRIMARY`)
- **DON'T:** Do not deploy a surgical safety checklist across a hospital or surgical system without executive CEO-level sponsorship and a joint leadership triad of surgeon, anesthesiologist, and nurse leaders.
- **WHEN:** Implementing a surgical checklist across a surgical system performing 3,000 to 30,000 operations per year.
- **WHY:** Checklists depend on cross-role pre-case planning (e.g., verifying blood readiness at the start of the day), humility, and procedural discipline; without CEO-level authority clearing institutional hurdles and teaching surgeons, anesthesiologists, and nurses together with ongoing auditing, cultural resistance blocks adoption and forfeits reductions in mandatory nursing overtime and nurse turnover.
- **PROOF:** Atul Gawande, "The Power of Checklists (Part 2)" (AHA Health Forum Leadership Summit), citing Kaiser system adoption outcomes. ([source](https://www.youtube.com/watch?v=CGwOMM896Po))

### `SURG-120` — or_medication_draw_verification (`PRIMARY`)
- **DON'T:** DO NOT prioritize drawing speed over drug and dose verification when preparing medications from vials in the operating room.
- **WHEN:** During high-volume routine OR medication preparation (~100 draws/day, 500-600/week) or time-pressured emergencies.
- **WHY:** High daily repetition creates false confidence and makes drawing the wrong medication or wrong dose much easier than expected, risking catastrophic harm if potent agents like paralytics are given in error.
- **PROOF:** Max Feinstein ('How Anesthesiologists Draw Medications from a Vial in the Operating Room [part 1]') notes drawing meds ~100 times/day (500-600/week) and warns it is easier than you think to draw the wrong drug or dose, including paralytics. ([source](https://www.youtube.com/watch?v=pZkPyNjo4wA))

### `SURG-122` — or_medication_aseptic_prep (`PRIMARY`)
- **DON'T:** DO NOT handle anesthesia medication vials, syringes, or patient-care items before washing your hands and putting on gloves.
- **WHEN:** At the start of drawing up medications or preparing syringes for administration in the operating room.
- **WHY:** Handling vials and syringes bare-handed or unwashed contaminates medication prep prior to intravenous administration and removes barrier protection while manipulating high-risk anesthetic drugs up to 100 times a day.
- **PROOF:** Max Feinstein ('How Anesthesiologists Draw Medications from a Vial in the Operating Room [part 1]') identifies hand washing and gloving as the mandatory very first step before touching any medications or patient-care items. ([source](https://www.youtube.com/watch?v=pZkPyNjo4wA))

### `SURG-123` — or_pre_induction_resuscitation_check (`PRIMARY`)
- **DON'T:** DO NOT approach the anesthesia machine to induce a patient before verifying emergency resuscitative equipment in the room.
- **WHEN:** Upon entering the operating room prior to touching the anesthesia machine or starting general anesthesia induction.
- **WHY:** Without confirming beforehand that a defibrillator and bag-valve mask are present and accessible in the room, an acute crisis during induction forces wasted seconds searching for rescue gear instead of resuscitating the patient.
- **PROOF:** Max Feinstein ('What Anesthesiologists Are Actually Thinking During Induction [part 1]') states that before even getting to the anesthesia machine he establishes situational awareness of the defibrillator and bag-valve mask in the OR. ([source](https://www.youtube.com/watch?v=0wwQ0ERX98I))

### `SURG-125` — or_induction_preoxygenation_and_warning (`PRIMARY`)
- **DON'T:** DO NOT push the intravenous sleep induction agent before preoxygenating with deep breaths of pure oxygen and warning of IV warmth.
- **WHEN:** During the final minute before administering the primary intravenous medication to induce unconsciousness for general anesthesia.
- **WHY:** Inducing unconsciousness without first having the patient take deep breaths of pure oxygen sacrifices pre-induction oxygen delivery, while failing to warn of IV warmth causes unannounced discomfort right as the patient loses consciousness.
- **PROOF:** Max Feinstein ('What Anesthesiologists Are Actually Thinking During Induction [part 1]') delivers 'just oxygen, nothing else' with deep breaths all the way in and out and warns the patient of IV warmth immediately before pushing the sleep drug. ([source](https://www.youtube.com/watch?v=0wwQ0ERX98I))

### `SURG-130` — clinical_shift_handoffs (`PRIMARY`)
- **DON'T:** DO NOT multiply clinical shift handoffs unnecessarily (such as splitting 24-hour coverage into 8-hour handoff chains) without strict structured transfer controls.
- **WHEN:** When staffing continuous inpatient coverage and transitioning acute patient responsibility across day, evening, and night clinical teams.
- **WHY:** Every extra handoff operates like a game of telephone in which subtle clinical details are dropped, care directions are mangled, and cumulative iatrogenic risk compounds with each transition between providers.
- **PROOF:** HN Veteran TuringNYC in 'Researchers: Medical errors now third leading cause of death in US' comparing four sequential 8-hour shift handoffs to a game of telephone where patient details are lost and risk accrues. ([source](https://news.ycombinator.com/item?id=12772943))

### `SURG-133` — clinical_mortality_review (`PRIMARY`)
- **DON'T:** NEVER allow the hospital system or clinical entity directly exposed to liability, PR, and profitability risk to run the sole investigation into a severe or fatal medical error.
- **WHEN:** When conducting root-cause analysis and incident investigation after an unexpected inpatient death or severe iatrogenic injury.
- **WHY:** Entities whose financial survival, malpractice liability, and public reputation depend on the findings face overwhelming structural incentives to suppress, minimize, or misattribute systemic failures rather than exposing and fixing root causes.
- **PROOF:** HN Veteran poof131 in 'Medical error in hospitals is the third leading cause of death in the U.S.' contrasting aviation's independent external crash investigations with hospitals self-investigating life-and-death errors. ([source](https://news.ycombinator.com/item?id=11676174))

### `SURG-134` — clinical_llm_decision_support (`PRIMARY`)
- **DON'T:** DO NOT use leading clinical prompts like 'Is it possible for symptoms X to be caused by condition Y and treated by Z?' on PubMed-trained LLMs and treat the answer as diagnostic confirmation.
- **WHEN:** When clinicians or patients query generative AI models about symptom etiology, differential diagnoses, or speculative treatments.
- **WHY:** PubMed and PMC contain directly contradictory studies and questionable publications, so a PubMed-trained LLM prompted with a leading hypothesis will synthesize fluent, authoritative-sounding confirmation of bad or fabricated medical claims.
- **PROOF:** HN Veteran JPLeRouzic in 'GenAI and erroneous medical references' describing how leading prompts elicit confirmatory walls of text from LLMs trained on contradictory and ghost-authored PubMed/PMC papers. ([source](https://news.ycombinator.com/item?id=39496096))

### `SURG-135` — clinical_ai_documentation (`PRIMARY`)
- **DON'T:** DO NOT dump raw unedited AI scribe transcripts directly into a patient's permanent medical record in place of physician-reviewed clinical summaries and problem charting.
- **WHEN:** When deploying ambient AI medical scribes to capture patient-clinician encounters inside an EHR charting workflow.
- **WHY:** Raw ASR/LLM transcripts preserve speech-recognition hallucinations, offhand remarks, and unverified diagnostic noise directly in the legal chart, devastating patients and corrupting downstream clinical history when not curated by the physician.
- **PROOF:** HN Veteran roosterIllusi0n in 'Error by AI scribe during medical appointment leaves patient devastated' warning against placing raw transcripts in medical records instead of physician-edited summaries and structured condition/problem entry. ([source](https://news.ycombinator.com/item?id=49294441))

### `SURG-137` — ehr_integration_strategy (`PRIMARY`)
- **DON'T:** NEVER demonstrate a novel clinical workflow or chart-auditing product in full technical detail to an incumbent EHR's technical services team (e.g., Epic TS) before securing binding customer contracts.
- **WHEN:** When building SMART on FHIR or HL7 third-party clinical tools and engaging an incumbent hospital EHR vendor for integration guidance during active hospital sales cycles.
- **WHY:** The incumbent's technical services staff can immediately recognize how to replicate your workflow natively using built-in flowsheets and simple rules, prompting hospital prospects to freeze your rollout and buy the cheaper native clone instead.
- **PROOF:** HN Veteran cmiles74 in 'Launch HN: WorkDone (YC X25) – AI Audit of Medical Charts' recounting paying an Epic TS engineer who watched their SMART on FHIR demo, replicated it natively with flowsheets and logic, and undercut their pending deal. ([source](https://news.ycombinator.com/item?id=44063000))

### `SURG-138` — clinical_software_procurement (`PRIMARY`)
- **DON'T:** DO NOT pitch a new clinical platform or EHR directly to full hospital purchasing departments on superior UI or AI features before completing ONC Health IT Certification and baseline procurement checklists.
- **WHEN:** When commercializing a new EHR, clinical charting, or diagnostic workflow system targeting US health systems.
- **WHY:** Hospital procurement committees automatically disqualify any system missing ONC certification and hundreds of baseline regulatory checklist items regardless of UI quality, burning years of runway unless you first wedge into a niche ambulatory specialty.
- **PROOF:** HN Veteran nradov in 'Launch HN: WorkDone (YC X25) – AI Audit of Medical Charts' explaining that hospital purchasing requires years of ONC certification and baseline checklist compliance before UI/capability improvements even matter, recommending niche ambulatory entry first. ([source](https://news.ycombinator.com/item?id=44063000))

### `SURG-139` — emergency_department_charting (`PRIMARY`)
- **DON'T:** DO NOT rely on quarterly email newsletters or unassisted physician memory in the emergency department to capture critical care time, HEART scores, and insurer-specific billing elements.
- **WHEN:** When emergency physicians chart high-acuity encounters across heavily customized hospital EHR deployments under severe shift time pressure.
- **WHY:** Providers lack real-time visibility into insurer-varying reimbursement rules and face overwhelming clinical load, so passive quarterly reminders fail to prevent daily omissions of critical care time and risk scores that distort both clinical records and billing.
- **PROOF:** HN Veteran jmcgough (former ED scribe and SWE) in 'Launch HN: WorkDone (YC X25) – AI Audit of Medical Charts' observing daily missed critical care time, missing HEART scores, and blind billing errors across customized Epic instances. ([source](https://news.ycombinator.com/item?id=44063000))

### `SURG-141` — clinical_revenue_cycle_ops (`PRIMARY`)
- **DON'T:** DO NOT replace human clinic back-office billing and insurance staff wholesale with unverified AI automation without human audit loops.
- **WHEN:** When automating medical clinic eligibility verification, claims submission, and patient billing back-office workflows.
- **WHY:** Automated systems silently miscode or mishandle edge-case coverage rules without flagging exceptions, leaving the clinic's errors unresolved until patients are hit with surprise denials and unnavigable insurance billing nightmares.
- **PROOF:** HN Veteran 1oooqooq in 'Launch HN: Cenote (YC W25) – Back Office Automation for Medical Clinics' warning from firsthand ER billing experience that replacing back-office staff causes silent mistakes that dump insurance nightmares onto patients. ([source](https://news.ycombinator.com/item?id=43280836))

### `SURG-142` — prior_authorization_workflows (`PRIMARY`)
- **DON'T:** DO NOT deploy automated AI prior-authorization or appointment-approval workflows without a reachable human escalation contact when insurer systems kick back an order.
- **WHEN:** When automating diagnostic order approvals (such as sleep studies) and insurance eligibility checks between clinic portals and payer AI systems.
- **WHY:** Payers already use automated AI to reject diagnostic requests, so removing human clinic staff eliminates the rapid manual code adjustment needed to overturn kickbacks and traps patients in an unresolvable AI-versus-AI denial loop with no human to call.
- **PROOF:** HN Veteran jermaustin1 in 'Launch HN: Cenote (YC W25) – Back Office Automation for Medical Clinics' contrasting a sleep-study insurance kickback resolved in minutes by calling human staff against getting trapped with nobody to call when AI handles approvals on both sides. ([source](https://news.ycombinator.com/item?id=43280836))

### `SURG-018` — airway_and_critical_care (`ENCYC`)
- **DON'T:** DO NOT leave enteral tube feeding or oral intake unprotected in patients with decreased consciousness, dysphagia, alcoholism, or poor oral health.
- **WHEN:** Patients with impaired consciousness, swallowing disorders, alcoholism, poor oral hygiene, or active tube feeding, particularly in elderly or nursing-home populations.
- **WHY:** Impaired airway protection permits large-volume entry of oral bacteria or acidic stomach contents into the lower respiratory tract, rapidly progressing to pneumonia, lung abscess, empyema, parapneumonic effusion, or ARDS.
- **PROOF:** Aspiration pneumonia complicated by lung abscess, empyema, parapneumonic effusion, and acute respiratory distress syndrome (ARDS). ([source](https://en.wikipedia.org/wiki/Aspiration_pneumonia))

### `SURG-019` — anesthesiology (`ENCYC`)
- **DON'T:** DO NOT administer complete neuromuscular blockade (muscle paralysis) when avoidable in high-risk general anesthesia cases without ensuring adequate anesthetic agent delivery.
- **WHEN:** During general anesthesia in high-risk surgeries or patients (cardiac surgery, trauma/emergency, Caesarean section, reduced cardiovascular reserve, substance use history, or prior intraoperative awareness).
- **WHY:** Complete paralysis immobilizes the patient and masks motor signs of consciousness while inadequate anesthetic delivery leaves the patient awake and feeling surgical pain, resulting in explicit recall and severe post-traumatic stress disorder.
- **PROOF:** Accidental awareness during general anesthesia (AAGA) with explicit recall leading to post-traumatic stress disorder (0.1–0.2% incidence). ([source](https://en.wikipedia.org/wiki/Anesthesia_awareness))

### `SURG-020` — anesthesiology (`ENCYC`)
- **DON'T:** DO NOT use routine anesthetic delivery without heightened dosing vigilance and pre-medication strategies in patients with substance use history, prior awareness, or restricted cardiovascular reserve during high-risk procedures.
- **WHEN:** Administering general anesthesia (especially intravenous anesthetics) during cardiac surgery, trauma/emergency, or Caesarean section, or in patients with reduced cardiovascular reserve, substance use history, or prior awareness.
- **WHY:** Delivery of inadequate anesthetic agents relative to the patient's physiological requirements—whether from heightened tolerance, technical/mechanical errors, or constrained dosing in low cardiovascular reserve—permits intraoperative consciousness and explicit recall.
- **PROOF:** Intraoperative awareness with explicit recall driven by anesthetic, surgical, and patient-specific risk factors in AAGA. ([source](https://en.wikipedia.org/wiki/Anesthesia_awareness))

### `SURG-021` — emergency_and_vascular_medicine (`ENCYC`)
- **DON'T:** DO NOT discontinue anticoagulant therapy earlier than three months following a pulmonary embolism.
- **WHEN:** Outpatient or inpatient maintenance anticoagulation (heparin, warfarin, or DOACs) after acute pulmonary embolism.
- **WHY:** Anticoagulants are recommended for at least three months to prevent recurrent deep vein thrombosis and pulmonary arterial embolization leading to obstructive shock and sudden death.
- **PROOF:** Minimum three-month anticoagulation standard for venous thromboembolism (VTE) / pulmonary embolism (PE). ([source](https://en.wikipedia.org/wiki/Pulmonary_embolism))

### `SURG-022` — orthopedic_and_trauma_surgery (`ENCYC`)
- **DON'T:** DO NOT discontinue surveillance for acute compartment syndrome once blood flow is restored to a previously ischemic limb.
- **WHEN:** Immediately after arterial or collateral blood flow returns to a limb following a period of poor circulation.
- **WHY:** Reperfusion after poor circulation drives acute pressure elevation within the closed fascial compartment above 12–18 mmHg, compromising local perfusion and causing secondary muscle and nerve death unless urgently decompressed.
- **PROOF:** Reperfusion-induced acute compartment syndrome (ACS) following restoration of circulation after poor perfusion. ([source](https://en.wikipedia.org/wiki/Compartment_syndrome))

### `SURG-024` — surgical_systems_safety (`ENCYC`)
- **DON'T:** DO NOT bypass or omit pre- and post-procedure WHO Surgical Safety Checklist execution to accommodate local customs or surgical staff reluctance.
- **WHEN:** Before and after surgical procedures in any operating room, including low- and middle-income settings or teams with entrenched local habits.
- **WHY:** Skipping structured team verification forfeits up to a one-third reduction in surgical deaths and complications, directly increasing preventable surgical site infections and retained surgical instruments.
- **PROOF:** WHO Surgical Safety Checklist mortality and complication reduction (up to one-third reduction across studied centers). ([source](https://en.wikipedia.org/wiki/WHO_Surgical_Safety_Checklist))

### `SURG-025` — trauma_emergency_medicine (`ENCYC`)
- **DON'T:** NEVER use a makeshift or improvised tourniquet (such as a stick and cloth) as the primary hemorrhage control intervention for life-threatening limb bleeding when a commercially manufactured tourniquet is available.
- **WHEN:** Emergency or prehospital management of life-threatening extremity hemorrhage where commercial tourniquets can be deployed.
- **WHY:** Makeshift stick-and-cloth tourniquets are empirically less effective at occluding arterial blood flow than commercial professional devices and inflict preventable soft tissue damage and nerve damage.
- **PROOF:** Improvised tourniquet ineffectiveness and iatrogenic soft-tissue and nerve damage under first-aid hemorrhage guidelines. ([source](https://en.wikipedia.org/wiki/Tourniquet))

### `SURG-026` — vascular_access_critical_care (`ENCYC`)
- **DON'T:** DO NOT infuse peripheral-vein-damaging medications/fluids or attempt large-volume resuscitation via a small peripheral vein when central venous catheter (CVC or PICC) access is indicated.
- **WHEN:** Critically ill patients or patients needing prolonged IV therapy, irritant/vesicant infusions, large-volume fluid/blood resuscitation, central venous pressure measurement, or central venous oxygen saturation sampling.
- **WHY:** Small peripheral veins suffer direct chemical/physical harm from high-risk infusions and lack the caliber and central flow needed for large-volume resuscitation or accurate central venous pressure and central venous oxygen saturation measurement, necessitating 15–30 cm central catheters (internal jugular, subclavian, axillary, femoral, or PICC).
- **PROOF:** Peripheral vascular injury and resuscitation/monitoring failure requiring 15–30 cm central venous catheters in central veins. ([source](https://en.wikipedia.org/wiki/Central_venous_catheter))

## Tier B — Behavioral, Cognitive & Social Mechanics (15)

### `SURG-127` — inpatient_safety_advocacy (`PRIMARY`)
- **DON'T:** NEVER leave a hospitalized patient without a dedicated, alert family member or advocate actively auditing drugs, dosages, and diagnoses.
- **WHEN:** When a patient is admitted to an inpatient ward, ICU, or hospital facility receiving multiple medications and active diagnostic workups.
- **WHY:** Because clinical staff operate across fragmented shifts with manual workflows, prescribing errors, wrong dosages, and missed diagnoses go uncaught until a catastrophic adverse event occurs unless an external advocate watches orders like a hawk.
- **PROOF:** HN Veteran corrral in 'Study Suggests Medical Errors Now Third Leading Cause of Death in U.S. (2016)' recounting firsthand hospital experience confirming that unmonitored patients face severe iatrogenic risk without an advocate checking prescriptions and diagnoses. ([source](https://news.ycombinator.com/item?id=31664748))

### `SURG-136` — clinical_ai_documentation (`PRIMARY`)
- **DON'T:** NEVER skip or skim end-of-encounter line-by-line review of AI-scribed clinical notes just because prior AI drafts required no edits.
- **WHEN:** When busy clinicians use ambient AI scribes across back-to-back patient visits where most generated notes appear accurate on a quick glance.
- **WHY:** A streak of mostly accurate AI notes lulls distracted clinicians into rubber-stamping charts without close verification, guaranteeing that sporadic fabricated diagnoses or severe transcription errors slip straight into the permanent medical record.
- **PROOF:** HN Veteran Herodotus38 in 'Error by AI scribe during medical appointment leaves patient devastated' diagnosing the automation-complacency trap where clinicians stop reviewing AI scribe output closely after strings of clean notes. ([source](https://news.ycombinator.com/item?id=49294441))

### `SURG-027` — anesthesiology (`ENCYC`)
- **DON'T:** DO NOT rely on bispectral index (BIS) monitoring as proven protection against accidental awareness during general anesthesia.
- **WHEN:** Monitoring anesthetic depth intraoperatively with a BIS monitor in patients at risk for AAGA.
- **WHY:** Although BIS or end-tidal anesthetic concentration (ETAC) monitoring may aid depth tracking, clinical trials have not yet demonstrated a decreased incidence of AAGA with BIS monitoring, creating false reassurance if inadequate anesthetic delivery goes uncorrected.
- **PROOF:** Clinical trial failure of bispectral index (BIS) monitoring to demonstrate a reduced incidence of accidental awareness during general anesthesia (AAGA). ([source](https://en.wikipedia.org/wiki/Anesthesia_awareness))

### `SURG-028` — anesthesiology (`ENCYC`)
- **DON'T:** DO NOT assume normal baseline neuromuscular function rules out malignant hyperthermia susceptibility prior to anesthetic exposure.
- **WHEN:** Preoperative screening of asymptomatic patients, especially those with a family history of MH or inherited muscle disorders such as central core disease.
- **WHY:** Most MH-susceptible individuals remain clinically unaffected until exposed to triggering volatile anesthetics or succinylcholine, requiring proactive avoidance and family genetic or muscle biopsy screening rather than relying on baseline clinical appearance.
- **PROOF:** Latent malignant hyperthermia (MH) susceptibility unmasked during general anesthesia (1 in 5,000 to 50,000 anesthetic gas exposures). ([source](https://en.wikipedia.org/wiki/Malignant_hyperthermia))

### `SURG-029` — clinical_diagnostics (`ENCYC`)
- **DON'T:** DO NOT interpret the lay or clinical phrase "collapsed lung" as uniquely denoting pneumothorax when triaging respiratory symptoms.
- **WHEN:** Patient history intake or bedside handoff where a "collapsed lung" is reported without distinguishing pleural air from parenchymal collapse.
- **WHY:** "Collapsed lung" refers both to pneumothorax (air in the pleural space between lung and chest wall, capable of tension shock) and to atelectasis; conflating the two leads to wrong diagnostic assumptions and mistargeted interventions.
- **PROOF:** Terminological ambiguity of "collapsed lung" encompassing both pneumothorax and atelectasis. ([source](https://en.wikipedia.org/wiki/Pneumothorax))

### `SURG-030` — clinical_epidemiology (`ENCYC`)
- **DON'T:** DO NOT exclude a hospital-acquired (nosocomial) infection classification simply because the isolated microorganism originated from the patient's own skin microbiota.
- **WHEN:** Post-admission infection following surgery or invasive procedures that breach the skin barrier or compromise host immunity.
- **WHY:** Surgical incisions and invasive healthcare procedures compromise the protective skin barrier and immune defenses, turning commensal skin flora into opportunistic pathogens; because the infection develops in the healthcare setting, it remains nosocomial despite endogenous origin.
- **PROOF:** Endogenous opportunistic nosocomial infection following surgical or procedural skin-barrier breach. ([source](https://en.wikipedia.org/wiki/Hospital-acquired_infection))

### `SURG-031` — critical_care_and_emergency_medicine (`ENCYC`)
- **DON'T:** DO NOT rule out sepsis based on normal/low body temperature or the absence of site-specific infection symptoms in infants, elderly, or immunocompromised patients.
- **WHEN:** Evaluating very young, elderly, or immunocompromised patients (e.g., cancer or diabetes) for suspected infection or acute deterioration.
- **WHY:** These populations frequently exhibit normal or low body temperature instead of fever and lack localized symptoms (such as cough or dysuria), allowing dysregulated host immune injury and organ hypoperfusion to progress unrecognized into septic shock.
- **PROOF:** Afebrile/hypothermic and non-focal occult sepsis presentation in very young, elderly, and immunocompromised hosts. ([source](https://en.wikipedia.org/wiki/Sepsis))

### `SURG-032` — critical_care_and_emergency_medicine (`ENCYC`)
- **DON'T:** DO NOT require blood infection (bacteremia) or an identified pathogen to establish a clinical diagnosis of sepsis.
- **WHEN:** Diagnostic workup of suspected sepsis with organ dysfunction, elevated lactate, low urine output, or qSOFA >= 2 (increased breathing rate, altered consciousness, low blood pressure).
- **WHY:** An infectious pathogen is identified in only 60–70% of sepsis cases and blood infection is not required for diagnosis; waiting for positive blood cultures delays recognition of life-threatening dysregulated tissue and organ injury.
- **PROOF:** Culture-negative sepsis diagnostic trap (30–40% of sepsis cases yield no identified infectious pathogen). ([source](https://en.wikipedia.org/wiki/Sepsis))

### `SURG-033` — diagnostic_medicine (`ENCYC`)
- **DON'T:** DO NOT rely on chest X-ray and sputum culture alone without presenting aspiration risk history to rule out aspiration pneumonia.
- **WHEN:** Workup of hospitalized pneumonia patients—especially older adults and nursing-home residents—whose imaging and sputum cultures resemble non-aspiration pneumonia.
- **WHY:** Aspiration pneumonia is difficult to differentiate from other pneumonias on clinical and radiographic grounds alone despite causing roughly 10% of hospitalized pneumonia cases; omitting history of swallowing dysfunction or consciousness impairment misses the diagnosis.
- **PROOF:** Diagnostic mimicry of aspiration pneumonia (~10% of hospitalized pneumonia cases). ([source](https://en.wikipedia.org/wiki/Aspiration_pneumonia))

### `SURG-034` — emergency_and_vascular_medicine (`ENCYC`)
- **DON'T:** DO NOT use a D-dimer blood test to rule out pulmonary embolism when clinical pretest risk is not low.
- **WHEN:** Evaluating suspected pulmonary embolism in patients with elevated risk (e.g., cancer, recent surgery, trauma/bone fracture, prolonged immobilization, >4h travel, stroke, estrogen therapy, pregnancy, or obesity).
- **WHY:** D-dimer is only valid to rule out PE when clinical risk is low; non-low-risk patients require definitive imaging (CT pulmonary angiography, lung ventilation/perfusion scan, or leg ultrasound) to avoid missing an obstructive clot that can cause shock and sudden death.
- **PROOF:** Missed pulmonary embolism (PE) from inappropriate D-dimer rule-out outside low-risk stratification. ([source](https://en.wikipedia.org/wiki/Pulmonary_embolism))

### `SURG-035` — emergency_diagnostics (`ENCYC`)
- **DON'T:** DO NOT rule out bilateral pneumothorax solely because pneumothorax classically presents with one-sided chest pain.
- **WHEN:** Severe unexplained hypoxia or hemodynamic instability where unilateral pain or asymmetrical exam cues focus attention on a single hemithorax.
- **WHY:** Although pneumothorax typically produces sharp one-sided chest pain, both pleural spaces can rarely be affected simultaneously; anchoring on unilaterality delays recognition of contralateral lung collapse.
- **PROOF:** Simultaneous bilateral pneumothorax presentation. ([source](https://en.wikipedia.org/wiki/Pneumothorax))

### `SURG-036` — infection_control (`ENCYC`)
- **DON'T:** DO NOT assume an infection is non-nosocomial solely because it occurred in an outpatient clinic, nursing home, rehabilitation facility, or diagnostic laboratory—or without documented evidence it was present at admission.
- **WHEN:** Diagnostic attribution of infections emerging after entry into hospitals, nursing homes, rehabilitation centers, outpatient clinics, or diagnostic laboratories.
- **WHY:** Nosocomial/healthcare-associated criteria apply whenever evidence is lacking that the infection existed upon entry; contaminated staff, equipment, bed linens, or air droplets transmit pathogens across all clinical facility types.
- **PROOF:** Healthcare-associated infection (HAI) / nosocomial attribution criterion across inpatient and outpatient clinical environments. ([source](https://en.wikipedia.org/wiki/Hospital-acquired_infection))

### `SURG-037` — orthopedic_and_trauma_surgery (`ENCYC`)
- **DON'T:** DO NOT wait for a definitive laboratory or specific diagnostic test to diagnose acute compartment syndrome when classic clinical signs are present.
- **WHEN:** Evaluating a limb after fracture (up to 75% of ACS cases), crush injury, or restored circulation presenting with severe pain out of proportion to injury, pain on passive muscle stretching, numbness, pallor, or decreased movement.
- **WHY:** ACS is a clinical diagnosis rather than a test-defined condition (intracompartmental pressure measurement above 12–18 mmHg is supportive only); waiting for a specific confirmatory test wastes the critical 6-hour surgical window before permanent neuromuscular necrosis occurs.
- **PROOF:** Diagnostic delay trap in acute compartment syndrome (ACS) leading to Volkmann's contracture. ([source](https://en.wikipedia.org/wiki/Compartment_syndrome))

### `SURG-038` — pulmonary_critical_care (`ENCYC`)
- **DON'T:** DO NOT routinely initiate broad-spectrum aspiration antibiotics (such as clindamycin, meropenem, ampicillin/sulbactam, or moxifloxacin) when lung injury is isolated chemical pneumonitis rather than bacterial infection.
- **WHEN:** Acute post-aspiration lung inflammation caused by acidic, non-infectious gastric contents without evidence of bacterial pneumonia.
- **WHY:** Pure chemical pneumonitis is driven by sterile acid-mediated inflammation of lung parenchyma rather than bacterial proliferation; antibiotics are not typically required and are misapplied when clinical overlap masks non-infectious etiology.
- **PROOF:** Acid-induced non-infectious chemical pneumonitis subtype of aspiration lung injury. ([source](https://en.wikipedia.org/wiki/Aspiration_pneumonia))

### `SURG-039` — surgical_infectious_disease (`ENCYC`)
- **DON'T:** DO NOT rule out a Surgical Site Infection (SSI) merely because wound symptoms appear after day 30 postoperatively when an implant was placed.
- **WHEN:** Postoperative surgical site evaluation between day 31 and day 90 following any procedure involving an implanted device.
- **WHY:** Standard non-implant SSI surveillance ends at 30 days, but implant-involved procedures extend the SSI window to 90 days; applying the 30-day cutoff to implant cases misclassifies late surgical contamination as unrelated to the operation.
- **PROOF:** SSI diagnostic time-window rule (30-day standard threshold vs. 90-day implant threshold) in surgical infection surveillance. ([source](https://en.wikipedia.org/wiki/Surgical_site_infection))
