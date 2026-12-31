# Nutrition & Drug Interactions (`84` distilled walls · `8` Diamond S3)

> Refeeding syndrome, grapefruit CYP3A4 toxicity & lethal withdrawals  
> Pillar: [Biology, Medicine & Human Dynamics](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (70)

### `NUTR-050` — topical_miconazole_warfarin_cyp2c9 (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER prescribe oromucosal or topical miconazole for oral candidiasis to patients stabilized on warfarin without discontinuing or preemptively reducing warfarin and monitoring INR closely.
- **WHEN:** When treating oral candidiasis in anticoagulated patients on vitamin K antagonists (warfarin), particularly elderly patients with narrow therapeutic INR windows.
- **WHY:** Even locally applied oromucosal miconazole is absorbed systemically in sufficient quantities to potently inhibit hepatic CYP2C9, shutting down clearance of the active S-warfarin enantiomer, triggering a rapid, massive INR spike and spontaneous fatal intracranial hemorrhage.
- **PROOF:** FDA FAERS Fatal Interaction Report #10010302 (79-year-old patient treated with miconazole for oral candidiasis [role=1] alongside warfarin [role=3] developed markedly increased INR and fatal intracranial haemorrhage). ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10010302))

### `NUTR-090` — heparin_hypoaldosteronism_hyperkalemia (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER administer heparin alongside dexamethasone without daily potassium surveillance in patients presenting with circulatory shock or substance abuse.
- **WHEN:** Critically ill or shocked patients receiving systemic heparin and a pure glucocorticoid such as dexamethasone lacking mineralocorticoid activity.
- **WHY:** Heparin directly inhibits adrenal zona glomerulosa aldosterone synthesis, and dexamethasone suppresses endogenous ACTH without providing compensatory mineralocorticoid potassium clearance; superimposed circulatory shock and metabolic acidosis shift intracellular potassium outward, producing severe hyperkalaemia and hyperkalemic muscular weakness.
- **PROOF:** FDA FAERS #10026747: patient exposed to HEPARIN and DEXAMETHASONE developed Substance abuse, Shock, Hyperkalaemia, Muscular weakness, Tachypnoea, and Heart rate increased. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10026747))

### `NUTR-091` — nsaid_heparin_aldosterone_blockade (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER combine systemic diclofenac with heparin without monitoring serum potassium and neuromuscular status, even when no ACE inhibitor, ARB, or potassium-sparing diuretic is prescribed.
- **WHEN:** Patients co-administered systemic diclofenac and heparin concurrently with analgesics or corticosteroids without classic RAAS inhibitors on the medication list.
- **WHY:** Diclofenac reduces renal prostaglandin-dependent renin release and afferent glomerular filtration while heparin directly suppresses adrenal aldosterone synthase, creating a two-hit blockade of renal potassium excretion that drives life-threatening hyperkalaemia presenting as ascending areflexia, hypokinesia, muscular weakness, and left ventricular dysfunction.
- **PROOF:** FDA FAERS #10039161: patient receiving DICLOFENAC, HEPARIN, DEXAMETHASONE, TRAMADOL, PHENIRAMINE, and SALBUTAMOL developed Hyperkalaemia, Areflexia, Muscular weakness, Hypokinesia, Tachypnoea, and Left ventricular dysfunction. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10039161))

### `NUTR-099` — peritoneal_dialysis_potassium_balance (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER co-prescribe spironolactone (Aldactone) alongside amino-acid peritoneal dialysis solutions (Nutrineal PD4) during catabolic illness or GI dysfunction.
- **WHEN:** Patients with membranous glomerulonephritis on mixed icodextrin/glucose/amino-acid peritoneal dialysis regimens (Extraneal, Physioneal, Nutrineal) who have systemic inflammation, GI disorder, or pancreatic malignancy.
- **WHY:** Amino-acid dialysate delivers a nitrogenous and acidogenic load that shifts intracellular potassium outward in catabolic or inflamed states, while mineralocorticoid receptor blockade by spironolactone abolishes residual renal and colonic potassium excretion—triggering refractory hyperkalemia and tachycardia despite ongoing peritoneal dialysis.
- **PROOF:** FDA FAERS Safety Report #10047945 (2014-05-08): patient receiving Extraneal, Physioneal 40 Clear-Flex 2.27%, Nutrineal PD4 1.1% amino-acid solution, Aldactone, Dialvit, and Dafalgan developed hyperkalaemia, tachycardia, increased inflammatory markers, GI disorder, anaemia, and pancreatic adenocarcinoma with fatal outcome. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10047945))

### `NUTR-105` — hyperkalemic_neuromuscular_warning_signs (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT dismiss acute muscular weakness and tachypnoea as opioid sedation or anxiety in patients with poor venous access receiving heparin, diclofenac, and dexamethasone.
- **WHEN:** Patients with compromised venous access and soft-tissue injury (blisters/sepsis) exposed to heparin, tramadol, diclofenac, pheniramine, and dexamethasone.
- **WHY:** Muscular weakness signals impending hyperkalemic neuromuscular depolarization block while tachypnoea reflects respiratory compensation for septic metabolic acidosis amplified by heparin-induced hypoaldosteronism and diclofenac nephrotoxicity; failing to intervene immediately on potassium and acid-base balance leads directly to ventricular fibrillation.
- **PROOF:** FDA FAERS Safety Report #10064157 (2014-04-04): patient given heparin for poor venous access alongside tramadol, diclofenac, pheniramine, and dexamethasone developed blisters, sepsis, muscular weakness, tachypnoea, hyperkalaemia, and fatal ventricular fibrillation. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10064157))

### `NUTR-115` — supplement_electrolyte_loading_in_aki (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT continue daily mineral-containing multivitamin supplements alongside ACE inhibitor therapy (benazepril) once acute kidney injury or ischemic bowel injury begins, even at standard over-the-counter doses.
- **WHEN:** Patients taking routine multivitamins concurrently with ACE inhibitors (benazepril) who develop acute renal failure and gastrointestinal mucosal ischemia (ischemic colitis/peritonitis).
- **WHY:** Once GFR collapses and gut mucosal barrier integrity fails, exogenous mineral loads from daily multivitamins cannot be cleared renally while ACE inhibition blocks aldosterone-mediated potassium excretion, driving simultaneous fatal hyperkalemia and hypermagnesemia.
- **PROOF:** FAERS #10071712: Concurrent multivitamin intake with benazepril HCl, hydralazine, amlodipine, aspirin, and Prolia during ischemic colitis and acute renal failure produced dual fatal electrolyte toxicity (hyperkalemia and hypermagnesemia). ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10071712))

### `NUTR-023` — micronutrient_toxicity (`DIAMOND-S3` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT use serum retinol concentration to rule out Hypervitaminosis A.
- **WHEN:** When diagnosing suspected vitamin A toxicity following high-dose liver, supplement, or prescription retinoid intake.
- **WHY:** Serum retinol is insensitive to toxic total body levels of preformed vitamin A, yielding false-negative exclusions while altered bone metabolism and disrupted metabolism of other fat-soluble vitamins continue.
- **PROOF:** Hypervitaminosis A serum retinol diagnostic insensitivity ([source](https://en.wikipedia.org/wiki/Hypervitaminosis_A))

### `NUTR-047` — pgp_inhibitor_dabigatran_hemorrhage (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER co-administer full-dose dabigatran (Pradaxa) with the P-gp inhibitor amiodarone (Cordarone) in octogenarians without dose reduction or alternative anticoagulation.
- **WHEN:** When managing atrial fibrillation in elderly patients (>= 80 years old, especially on concurrent corticosteroids like prednisone) requiring both antiarrhythmic therapy and direct oral anticoagulation.
- **WHY:** Amiodarone potently inhibits intestinal P-glycoprotein (P-gp) efflux of the prodrug dabigatran etexilate, spiking systemic dabigatran bioavailability; combined with age-related renal clearance decline and corticosteroid mucosal fragility, this precipitates catastrophic hemorrhagic shock.
- **PROOF:** FDA FAERS Fatal Interaction Report #10006214 (89-year-old patient on Cordarone [role=1], Pradaxa [role=3], Cortancyl, atenolol, bromazepam, and zolpidem suffered fatal haemorrhagic shock from drug interaction). ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10006214))

### `NUTR-048` — sulfonylurea_beta_blocker_hepatic_hypoglycemia (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER continue long-acting sulfonylureas like glibenclamide alongside non-selective beta-blockers (propranolol) and sorafenib (Nexavar) in cirrhotic or hepatocellular carcinoma patients.
- **WHEN:** When treating diabetes mellitus in older patients (>= 70 years) with hepatocellular carcinoma, portal hypertension, or deteriorating hepatorenal function receiving tyrosine kinase inhibitors and portal-pressure beta-blockade.
- **WHY:** Hepatic/renal failure and hepatorenal syndrome impair glibenclamide clearance and endogenous hepatic gluconeogenesis, while sorafenib-associated hepatic decompensation compounds insulin-secretagogue accumulation and propranolol blocks beta-2 glycogenolysis and masks adrenergic hypoglycemia warnings, causing silent, prolonged neuroglycopenia.
- **PROOF:** FDA FAERS Fatal Interaction Report #10007940 (70-year-old HCC and diabetes patient on glibenclamide [role=1], Nexavar [role=3], propranolol, ramipril, torasemide, and amlodipine developed fatal hypoglycaemia, disorientation, somnolence, hepatorenal syndrome, hepatic encephalopathy, and portal vein thrombosis). ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10007940))

### `NUTR-049` — protease_inhibitor_sorafenib_hepatotoxicity (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT co-administer unadjusted sorafenib with atazanavir-based antiretroviral regimens (atazanavir plus Truvada) in patients with hepatocellular carcinoma and portal hypertension.
- **WHEN:** When treating HIV-infected patients with hepatocellular carcinoma who are maintained on protease-inhibitor ART (atazanavir) and tenofovir/emtricitabine (Truvada) alongside multi-kinase inhibitor therapy.
- **WHY:** Atazanavir inhibits CYP3A4 and UGT1A1/hepatic transporters while sorafenib is a CYP3A4/UGT1A9 substrate and UGT1A1 inhibitor, elevating systemic sorafenib exposure and compounding hepatocellular injury; VEGF-pathway inhibition concurrently impairs vascular integrity and precipitates fatal variceal bleeding.
- **PROOF:** FDA FAERS Fatal Interaction Report #10008594 (50-year-old HIV/HCC patient on Truvada [role=1], atazanavir [role=2], and sorafenib [role=2] suffered fatal drug interaction with hepatotoxicity, bleeding varicose vein, and fatigue). ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10008594))

### `NUTR-052` — doac_antiplatelet_intracranial_bleed (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER combine chronic rivaroxaban (Xarelto) with aspirin (Aspirin Cardio) in octogenarians under the assumption that co-prescribed PPI gastroprotection (pantoprazole) makes dual antithrombotic therapy safe.
- **WHEN:** When managing elderly patients (>= 80 years) with overlapping atrial fibrillation (stroke prophylaxis) and coronary artery disease, especially when adding sedating psychotropics (quetiapine, mirtazapine) that raise fall risk.
- **WHY:** Rivaroxaban blocks Factor Xa-driven fibrin clot formation while aspirin irreversibly acetylates platelet COX-1 to block aggregation, creating dual-pathway hemostatic failure; pantoprazole only buffers gastric mucosal bleeding and offers zero protection against fatal cerebral hemorrhage.
- **PROOF:** FDA FAERS Fatal Interaction Report #10013699 (80-year-old patient on Xarelto [role=1/3], Aspirin Cardio [role=3], pantoprazole, mirtazapine [Remeron], and quetiapine suffered fatal cerebral haemorrhage due to drug interaction). ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10013699))

### `NUTR-053` — aprepitant_trabectedin_cyp3a4_rhabdomyolysis (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT co-administer the NK1-antagonist antiemetic aprepitant (Emend) with the narrow-therapeutic-index alkylating agent trabectedin (Yondelis) without strict CYP3A4 interaction avoidance.
- **WHEN:** When providing chemotherapy-induced nausea and vomiting prophylaxis to soft-tissue sarcoma patients scheduled to receive trabectedin infusions.
- **WHY:** Aprepitant inhibits CYP3A4, the primary hepatic enzyme clearing trabectedin, driving supra-therapeutic trabectedin exposure that triggers acute hepatocellular necrosis, severe skeletal muscle breakdown (rhabdomyolysis), and myoglobinuric acute renal failure.
- **PROOF:** FDA FAERS Fatal Interaction Report #10013839 (37-year-old synovial sarcoma patient receiving Emend [role=3] and Yondelis [role=3] developed fatal drug interaction with abnormal hepatic function, increased liver function tests, rhabdomyolysis, and renal disorder). ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10013839))

### `NUTR-056` — simvastatin_clarithromycin_fusidic_acid_rhabdomyolysis (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER co-administer simvastatin with systemic fusidic acid or strong CYP3A4 inhibitors like clarithromycin, and NEVER omit immediate statin suspension during acute staphylococcal antibiotic therapy.
- **WHEN:** When treating staphylococcal infections with clarithromycin and/or systemic fusidic acid in older adults (>= 80 years) taking chronic CYP3A4/OATP1B1-cleared statins (simvastatin).
- **WHY:** Clarithromycin blocks CYP3A4 and P-gp/OATP1B1 while systemic fusidic acid potently inhibits hepatic OATP1B1 uptake and glucuronidation of simvastatin acid; combined with prolonged antibiotic duration, plasma statin concentrations surge, causing fulminant rhabdomyolysis, myoglobinuric acute renal failure, and fatal sepsis.
- **PROOF:** FDA FAERS Fatal Interaction Report #10022220 (87-year-old patient on simvastatin [role=1], clarithromycin [role=1], fusidic acid [role=1], and lansoprazole [role=1] suffered incorrect administration duration, drug interaction, rhabdomyolysis, acute renal failure, and fatal sepsis). ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10022220))

### `NUTR-059` — doac_cyp3a4_pgp_induction (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER co-administer the potent CYP3A4 and P-gp inducer rifampicin alongside the direct Factor Xa inhibitor rivaroxaban for anticoagulation.
- **WHEN:** When treating bacterial infections with rifampicin in patients concurrently maintained on rivaroxaban anticoagulant therapy.
- **WHY:** Rifampicin strongly induces hepatic and intestinal CYP3A4 and P-glycoprotein efflux, accelerating rivaroxaban clearance and dropping plasma anticoagulant concentrations below therapeutic thresholds, precipitating breakthrough venous thromboembolism and fatal pulmonary embolism.
- **PROOF:** FDA FAERS Fatal Interaction Report #10031531 (67-year-old female on rifampicin for staphylococcal wound infection, ciprofloxacin, and rivaroxaban who developed decreased drug levels, chest pain, dyspnoea, tachypnoea, and fatal pulmonary embolism). ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10031531))

### `NUTR-061` — trabectedin_cyp3a4_antiemetic_toxicity (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER administer aprepitant (Emend) for antiemetic prophylaxis during trabectedin chemotherapy without accounting for CYP3A4 metabolic inhibition.
- **WHEN:** When prescribing aprepitant alongside palonosetron and betamethasone in patients treated with trabectedin (Yondelis).
- **WHY:** Aprepitant inhibits CYP3A4, the primary hepatic enzyme clearing trabectedin and corticosteroids, sharply elevating systemic trabectedin exposure and triggering severe multi-organ toxicity including bone marrow failure, hepatic failure, and renal failure.
- **PROOF:** FDA FAERS Fatal Interaction Report #10037184 (33-year-old female receiving Yondelis for metastatic synovial sarcoma alongside Emend, Aloxi, and Betapred who suffered bone marrow failure, hepatic failure, renal failure, and multi-agent toxicity). ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10037184))

### `NUTR-064` — thiazide_acei_ccb_electrolyte_collapse (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER combine indapamide, perindopril, and extended-release felodipine without early serial monitoring of serum sodium and potassium levels.
- **WHEN:** When initiating or maintaining triple antihypertensive therapy with indapamide (Natrilix), perindopril (Aceon), and felodipine (Felodur ER).
- **WHY:** Thiazide-like diuresis from indapamide impairs urinary free-water dilution and drives distal potassium wasting alongside ACE-inhibitor and CCB hemodynamic shifts, precipitating severe hyponatraemia (causing cerebral oedema, confusion, and grand mal convulsions) and hypokalaemia (triggering fatal cardiac arrest).
- **PROOF:** FDA FAERS Fatal Interaction Report #10041517 (63-year-old male on Aceon, Natrilix, and Felodur ER who developed hypokalaemia, hyponatraemia, confusional state, grand mal convulsion, and fatal cardiac arrest). ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10041517))

### `NUTR-065` — sulfonylurea_betablocker_cirrhosis_hypoglycemia (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER administer long-acting sulfonylureas (glibenclamide) alongside non-selective beta-blockers (propranolol), loop diuretics, and ACE inhibitors in patients with hepatic cirrhosis or hepatic cancer.
- **WHEN:** When treating type 2 diabetes and portal/cardiovascular disease in patients with hepatic cirrhosis or malignancy receiving sorafenib (Nexavar), glibenclamide, propranolol, ramipril, and torasemide.
- **WHY:** Hepatic cirrhosis impairs glibenclamide clearance and endogenous gluconeogenesis while propranolol blunts beta-2 glycogenolysis and masks adrenergic warning signs of hypoglycaemia; concurrently, torasemide plus ramipril depletes effective intravascular volume, precipitating hepatorenal syndrome, portal vein thrombosis, and hepatic encephalopathy.
- **PROOF:** FDA FAERS Fatal Interaction Report #10041523 (70-year-old male with type 2 diabetes and hepatic cancer on glibenclamide, propranolol, Nexavar, ramipril, torasemide, and amlodipine who suffered hypoglycaemia, hepatic cirrhosis, hepatorenal syndrome, hepatic encephalopathy, and portal vein thrombosis). ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10041523))

### `NUTR-066` — bupropion_metoprolol_cyp2d6_toxicity (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER co-prescribe bupropion with metoprolol without reducing the beta-blocker dose to account for strong CYP2D6 inhibition and lowered seizure threshold.
- **WHEN:** When combining the antidepressant bupropion with the CYP2D6-substrate beta-blocker metoprolol, particularly in ingestion or overdose scenarios.
- **WHY:** Bupropion and its metabolites potently inhibit CYP2D6, blocking metoprolol metabolism and driving systemic beta-blocker accumulation that produces severe hypotension and somnolence, while elevated bupropion exposure lowers the cortical seizure threshold to trigger convulsions.
- **PROOF:** FDA FAERS Fatal Interaction Report #10041977 (50-year-old female exposed to metoprolol, bupropion, and fenofibrate who suffered somnolence, convulsion, hypotension, and lack of therapeutic response). ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10041977))

### `NUTR-067` — non_dhp_ccb_betablocker_cyp2d6_av_block (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER combine a non-dihydropyridine calcium channel blocker (diltiazem) with a beta-blocker (propranolol) and a CYP2D6 inhibitor (fluoxetine).
- **WHEN:** When co-administering diltiazem, propranolol, and fluoxetine in patients with cardiovascular and psychiatric polypharmacy.
- **WHY:** Fluoxetine inhibits CYP2D6 clearance of propranolol while diltiazem inhibits CYP3A4 and adds direct pharmacodynamic AV-nodal calcium-channel blockade on top of beta-adrenergic blockade, arresting sinoatrial and AV conduction to cause complete AV block, severe bradycardia, hypoxia, respiratory failure, and cardiac arrest.
- **PROOF:** FDA FAERS Fatal Interaction Report #10042301 (53-year-old male on diltiazem, propranolol, fluoxetine, olmesartan, lorazepam, and warfarin who developed complete atrioventricular block, bradycardia, hypoxia, respiratory failure, increased blood glucose, and cardiac arrest). ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10042301))

### `NUTR-068` — metformin_nsaid_aminoglycoside_renal_failure (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER co-administer systemic NSAIDs (ibuprofen) and aminoglycoside antibiotics (gentamicin) in surgical patients taking metformin and apixaban.
- **WHEN:** During postoperative hip or knee arthroplasty infection management in diabetic patients maintained on metformin and apixaban (Eliquis).
- **WHY:** NSAID constriction of renal afferent arterioles combined with direct gentamicin proximal tubular nephrotoxicity and systemic hypotension collapses glomerular filtration, causing acute renal failure, impaired creatinine clearance, and dangerous systemic retention of renally cleared metformin and apixaban.
- **PROOF:** FDA FAERS Fatal Interaction Report #10042811 (female with diabetes mellitus receiving metformin HCl, Eliquis for hip/knee arthroplasty thrombosis prophylaxis, ibuprofen, and gentamicin who developed hypotension, abnormal creatinine renal clearance, and fatal renal failure). ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10042811))

### `NUTR-071` — nsaid_lithium_renal_toxicity (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER co-prescribe systemic NSAIDs such as nimesulide with lithium alongside multiple serotonergic antidepressants (venlafaxine, duloxetine, trazodone) in older adults.
- **WHEN:** Applies to older adults (age 75+) stabilized on lithium for bipolar disorder who require analgesia while concurrently taking SNRIs or serotonin modulators.
- **WHY:** Nimesulide inhibits renal prostaglandin synthesis, reducing glomerular filtration rate and increasing proximal tubular lithium reabsorption, driving acute lithium neurotoxicity (ataxia, tremor, aphasia) that compounds serotonergic/noradrenergic autonomic instability from venlafaxine, duloxetine, and trazodone into acute coronary syndrome and cardiogenic shock.
- **PROOF:** FDA FAERS Fatal Drug Interaction Report #10044894 (75-year-old patient on lithium, nimesulide/Mesulid, venlafaxine, trazodone, duloxetine/Cymbalta, and simvastatin developing aphasia, ataxia, tremor, acute coronary syndrome, and cardiogenic shock). ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10044894))

### `NUTR-073` — rivaroxaban_amiodarone_antiplatelet_hemorrhage (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT co-administer rivaroxaban (Xarelto) with amiodarone and aspirin without dose adjustment or bleed-risk de-escalation in older surgical patients.
- **WHEN:** Applies to older adults (age 75+) receiving rivaroxaban for post-arthroplasty VTE prophylaxis or atrial fibrillation while taking amiodarone and antiplatelet aspirin.
- **WHY:** Amiodarone inhibits both P-glycoprotein efflux and CYP3A4 hepatic metabolism of rivaroxaban, raising systemic Factor Xa inhibitor exposure, while concurrent aspirin irreversibly blocks COX-1 platelet aggregation and injures gastric mucosa, resulting in uncontrolled haemorrhagic shock.
- **PROOF:** FDA FAERS Fatal Drug Interaction Report #10047359 (75-year-old male on Xarelto for knee arthroplasty thrombosis prophylaxis, amiodarone for atrial fibrillation, and aspirin dying from haemorrhagic shock). ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10047359))

### `NUTR-075` — sulfonylurea_betablocker_cirrhosis_hypoglycemia (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT prescribe long-acting sulfonylureas (glyburide) together with non-selective beta-blockers (propranolol) and sorafenib (Nexavar) in patients with hepatic cirrhosis and hypoalbuminemia.
- **WHEN:** Applies to type 2 diabetes patients with hepatocellular carcinoma, hepatic cirrhosis, or decreased blood albumin taking glyburide alongside beta-blockade (propranolol) and loop diuretics.
- **WHY:** Hypoalbuminemia increases the free unbound fraction of glyburide while cirrhosis impairs its hepatic clearance and depletes glycogen stores; concurrently, propranolol blocks beta-2-mediated hepatic glycogenolysis/gluconeogenesis and masks adrenergic warning signs, causing unheralded neuroglycopenic hypoglycaemia and neurological collapse.
- **PROOF:** FDA FAERS Fatal Drug Interaction Report #10049703 (70-year-old male with type 2 diabetes, hepatocellular carcinoma, hepatic cirrhosis, and decreased blood albumin on glyburide, Nexavar/sorafenib, propranolol, torasemide, and amlodipine developing severe hypoglycaemia, disorientation, and somnolence). ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10049703))

### `NUTR-076` — rifampicin_rivaroxaban_cyp3a4_pgp_induction (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER rely on rivaroxaban for postoperative VTE prophylaxis during concomitant rifampicin therapy.
- **WHEN:** Applies to orthopedic or surgical patients (e.g., hip arthroplasty) requiring VTE anticoagulation who are concurrently treated with rifampicin for staphylococcal or wound infections.
- **WHY:** Rifampicin potently induces hepatic/intestinal CYP3A4 and P-glycoprotein efflux via PXR activation, accelerating rivaroxaban clearance and slashing systemic drug exposure below therapeutic anticoagulant levels, which precipitates breakthrough fatal pulmonary embolism.
- **PROOF:** FDA FAERS Fatal Drug Interaction Report #10052665 (67-year-old patient on rivaroxaban for hip arthroplasty thrombosis prophylaxis plus rifampicin and ciprofloxacin for staphylococcal postoperative wound infection developing subtherapeutic drug levels, decreased drug effect, and fatal pulmonary embolism). ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10052665))

### `NUTR-077` — sertraline_omeprazole_oxycodone_pregabalin_convulsion (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT combine sertraline with a CYP2C19-inhibiting proton pump inhibitor (omeprazole), oxycodone, and pregabalin without reducing serotonergic and CNS-depressant load.
- **WHEN:** Applies to patients treated with sertraline for anxiety who concurrently receive omeprazole alongside oxycodone and pregabalin.
- **WHY:** Omeprazole inhibits CYP2C19-mediated N-demethylation of sertraline, elevating sertraline plasma levels and lowering the seizure threshold while oxycodone adds serotonergic/pro-convulsant toxicity and pregabalin compounds CNS depression and emesis, culminating in convulsions, vomiting, and fatal overdose.
- **PROOF:** FDA FAERS Fatal Drug Interaction Report #10052705 (and earlier report #10050096; 37-year-old patient on sertraline HCl, omeprazole, pregabalin, and oxycodone HCl developing vomiting, convulsion, and fatal overdose). ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10052705))

### `NUTR-078` — doac_dual_antiplatelet_triple_therapy_bleed (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER maintain triple antithrombotic therapy combining rivaroxaban (Xarelto) with both aspirin (ASS) and clopidogrel without strict time-limited clinical justification and bleed mitigation.
- **WHEN:** Applies to patients with atrial fibrillation or cerebrovascular accident prophylaxis who are concurrently prescribed dual antiplatelet therapy (aspirin plus a P2Y12 inhibitor).
- **WHY:** Simultaneous Factor Xa inhibition (blocking thrombin generation and fibrin clot stabilization) alongside irreversible COX-1 and P2Y12 platelet receptor blockade disables both primary hemostasis and secondary coagulation cascades, producing catastrophic fatal haemorrhage.
- **PROOF:** FDA FAERS Fatal Drug Interaction Report #10052751 (patient on Xarelto for atrial fibrillation and cerebrovascular accident prophylaxis co-treated with ASS/aspirin and clopidogrel suffering fatal haemorrhage). ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10052751))

### `NUTR-080` — temozolomide_tmpsmx_pulmonary_toxicity (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER continue sulfamethoxazole/trimethoprim prophylaxis alongside temozolomide unmonitored when acute respiratory symptoms emerge.
- **WHEN:** During concurrent temozolomide chemotherapy for glioblastoma and sulfamethoxazole/trimethoprim (TMP-SMX) prophylaxis.
- **WHY:** Both temozolomide and sulfamethoxazole/trimethoprim carry pulmonary hypersensitivity and parenchymal toxicity liabilities; their interaction can trigger acute interstitial pneumonitis and rapid fatal pulmonary toxicity rather than isolated myelosuppression.
- **PROOF:** FDA FAERS Fatal Drug Interaction Report #10058324 (20140414): 67-year-old female on temozolomide (glioblastoma, role=1) and interacting sulfamethoxazole/trimethoprim (role=3) developed fatal acute interstitial pneumonitis and pulmonary toxicity. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10058324))

### `NUTR-081` — metformin_nsaid_aminoglycoside_nephrotoxicity (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT co-administer metformin with concurrent NSAIDs and aminoglycoside antibiotics during acute systemic infection.
- **WHEN:** In patients with diabetes mellitus taking metformin who develop infection and receive gentamicin plus ibuprofen or naproxen.
- **WHY:** NSAID-mediated afferent arteriolar prostaglandin blockade combined with gentamicin proximal tubular nephrotoxicity and infection-related hypotension precipitates acute renal failure; because metformin is cleared renally without hepatic metabolism, sudden GFR collapse drives systemic toxicity and fatal hemodynamic collapse.
- **PROOF:** FDA FAERS Fatal Drug Interaction Report #10058596 (20140609): female diabetic patient on metformin (role=1), ibuprofen (role=1), naproxen (role=2), gentamicin sulfate (role=1), flucloxacillin sodium (role=1), and Eliquis (role=3) suffered renal failure, decreased blood pressure, and death. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10058596))

### `NUTR-083` — rivaroxaban_omeprazole_lower_gi_bleed (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume co-prescribing omeprazole with rivaroxaban (Xarelto) eliminates serious gastrointestinal hemorrhage risk or avoids drug interaction.
- **WHEN:** Whenever rivaroxaban (Xarelto) is co-administered with omeprazole, including when PPI therapy is used for perceived GI protection.
- **WHY:** Omeprazole only suppresses gastric acid in the upper gastrointestinal tract and offers no mucosal protection against lower-tract bleeding in the colon or rectum, while concurrent Xarelto and omeprazole exposure is associated with reported drug interaction and fatal rectal haemorrhage.
- **PROOF:** FDA FAERS Fatal Drug Interaction Report #10058755 (20140404): male patient exposed to Xarelto (role=1) and interacting omeprazole (role=3) experienced fatal rectal haemorrhage attributed to drug interaction. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10058755))

### `NUTR-084` — warfarin_clarithromycin_omeprazole_inr_spike (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER add clarithromycin (Klacid) to warfarin (Coumadin) in a patient already taking omeprazole (Antra) without aggressive INR reduction or alternative antibiotic selection.
- **WHEN:** In elderly patients on chronic Coumadin (warfarin) for pulmonary embolism and Antra (omeprazole) who require pneumonia treatment.
- **WHY:** Clarithromycin strongly inhibits CYP3A4/P-gp and disrupts vitamin-K-synthesizing intestinal flora while omeprazole concurrently inhibits CYP2C19-mediated R-warfarin clearance; in nonagenarians with reduced hepatic reserve, this multi-pathway inhibition drives acute supratherapeutic INR elevation, pleural effusion, and death.
- **PROOF:** FDA FAERS Fatal Drug Interaction Report #10060414 (20140623): 93.7-year-old female (age 34229 days) taking Antra (role=1) with interacting Klacid (pneumonia, role=3) and Coumadin (pulmonary embolism, role=3) developed increased INR, pleural effusion, and fatal drug interaction. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10060414))

### `NUTR-085` — capecitabine_oxaliplatin_intestinal_ischemia (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER dismiss acute colitis or abdominal symptoms as benign chemotherapy diarrhea during combined capecitabine (Xeloda) and oxaliplatin therapy.
- **WHEN:** In colon cancer patients receiving concurrent Xeloda (capecitabine) and oxaliplatin (CAPOX/XELOX).
- **WHY:** Synergistic fluoropyrimidine mucosal injury and platinum-associated vascular/ischemic toxicity can escalate rapidly from colitis and intestinal ischaemia to full-thickness gastrointestinal perforation, translocation sepsis, and death.
- **PROOF:** FDA FAERS Fatal Drug Interaction Report #10061360 (20140423): 65-year-old male treated for colon cancer with Xeloda (role=1) and interacting oxaliplatin (role=3) developed colitis, intestinal ischaemia, gastrointestinal perforation, sepsis, and death. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10061360))

### `NUTR-086` — capox_dalteparin_paradoxical_embolism_perforation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely on concurrent low-molecular-weight heparin (dalteparin/Fragmin) to prevent thromboembolic fatality during capecitabine-oxaliplatin GI toxicity.
- **WHEN:** In colon cancer patients receiving Xeloda (capecitabine) plus oxaliplatin alongside concomitant Fragmin (dalteparin).
- **WHY:** Malignancy-associated prothrombotic state plus chemotherapy-induced endothelial injury and sepsis can trigger fatal embolism even under dalteparin anticoagulation, while anticoagulation simultaneously exacerbates hemorrhagic and surgical risk once intestinal ischaemia progresses to GI perforation.
- **PROOF:** FDA FAERS Fatal Drug Interaction Report #10061360 (20140423): 65-year-old colon cancer patient on Xeloda (role=1), oxaliplatin (role=3), and concomitant Fragmin (role=2) suffered simultaneous embolism, intestinal ischaemia, gastrointestinal perforation, and fatal sepsis. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10061360))

### `NUTR-087` — triple_whammy_renal_electrolyte_collapse (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER continue an ACE inhibitor, systemic NSAID, and loop diuretic concurrently during acute diarrheal fluid loss without immediate drug hold and electrolyte/renal panel check.
- **WHEN:** Patients with congestive heart failure and osteoarthritis taking ACE inhibitors, NSAIDs, and loop diuretics who develop gastrointestinal volume depletion.
- **WHY:** Diarrhoea plus furosemide depletes intravascular volume while diclofenac constricts the afferent glomerular arteriole and perindopril dilates the efferent arteriole, collapsing glomerular filtration rate into acute renal failure; metabolic acidosis then shifts intracellular potassium extracellularly while impaired filtration causes concurrent hyperphosphataemia and lethal hyperkalaemia.
- **PROOF:** FDA FAERS #10011344 (fatal hyperkalemia bucket): patient on ACEON (perindopril) for congestive cardiac failure, DICLOFENAC for osteoarthritis, and FUROSEMIDE developed Diarrhoea, Renal failure acute, Acidosis, Hyperphosphataemia, Hyperkalaemia, and Cerebrovascular disorder. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10011344))

### `NUTR-088` — arb_thiazide_ischemic_hyperkalemia (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume the hydrochlorothiazide component in a fixed-dose ARB-thiazide pill prevents fatal hyperkalemia during acute coronary ischemia.
- **WHEN:** Hypertensive patients maintained on fixed-dose olmesartan-hydrochlorothiazide who experience acute myocardial ischemia or hypoperfusion.
- **WHY:** Thiazide-induced volume contraction lowers distal nephron sodium and fluid delivery needed for potassium excretion while olmesartan blocks aldosterone-driven potassium secretion; when acute myocardial infarction releases intracellular potassium and impairs cardiac output, the kidney cannot clear the surge, precipitating diastolic cardioplegia and sudden cardiac death.
- **PROOF:** FDA FAERS #10015694: patient treated with OLMESARTAN-HCTZ for hypertension suffered Acute myocardial infarction, Hyperkalaemia, Cardioplegia, and Sudden cardiac death. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10015694))

### `NUTR-093` — peritoneal_dialysis_peritonitis_hyperkalemia (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER maintain standard peritoneal dialysis dextrose exchanges as sufficient potassium clearance once peritonitis develops without switching to urgent potassium-lowering and renal-replacement escalation.
- **WHEN:** End-stage kidney disease patients maintained on Dianeal PD-2 1.5%/2.5% dextrose peritoneal dialysis who develop acute infectious peritonitis.
- **WHY:** Peritoneal membrane inflammation rapidly collapses osmotic ultrafiltration and diffusive peritoneal solute clearance while septic inflammation accelerates tissue catabolism and cellular potassium release, causing unbuffered serum potassium accumulation that progresses to hyperkalemic flaccid paralysis and cardiac arrest.
- **PROOF:** FDA FAERS #10041897: patient on DIANEAL PD-2 peritoneal dialysis solutions (1.5% and 2.5% dextrose) developed Peritonitis, Hyperkalaemia, Paralysis, and Cardiac arrest. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10041897))

### `NUTR-094` — beta_blocker_ckd_sepsis_hyperkalemia (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER continue beta-blocker therapy unadjusted during sepsis and acute respiratory failure in patients taking alfacalcidol for secondary hyperparathyroidism.
- **WHEN:** Immunosuppressed patients with chronic kidney disease (evidenced by alfacalcidol for secondary hyperparathyroidism) receiving metoprolol who develop sepsis and acute respiratory failure.
- **WHY:** Acute respiratory failure induces hypercapnic acidosis that drives potassium out of cells, while metoprolol blunts beta-2 mediated cellular potassium re-uptake and underlying CKD limits renal potassium excretion; sepsis-induced hypoperfusion completes the cascade to fatal hyperkalaemia and cardio-respiratory arrest.
- **PROOF:** FDA FAERS #10038903: patient on ALFACALCIDOL (secondary hyperparathyroidism), METOPROLOL, NIFEDIPINE, REMICADE, and ISONIAZID developed Sepsis, Acute respiratory failure, Pleural effusion, Hyperkalaemia, and Cardio-respiratory arrest. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10038903))

### `NUTR-096` — trimethoprim_enac_urosepsis_aki_wall (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER prescribe trimethoprim without renal function and electrolyte monitoring in patients with urosepsis, acute kidney injury, or concurrent gastrointestinal bleeding.
- **WHEN:** Patients treated with trimethoprim for urinary infection who have or develop acute kidney injury, urosepsis, or aspirin-associated GI hemorrhage.
- **WHY:** Trimethoprim blocks epithelial sodium channels (ENaC) in the renal collecting duct in an amiloride-like manner to impair potassium excretion; when urosepsis and acute renal failure collapse filtration while GI haemorrhage adds an endogenous potassium load from digested blood, lethal cardiorespiratory arrest follows.
- **PROOF:** FDA FAERS #10026533 (from fatal hyperkalemia cohort): patient taking TRIMETHOPRIM, ASPIRIN, TECFIDERA, NEURONTIN, and FERROUS SULFATE developed Urosepsis, Renal failure acute, Gastrointestinal haemorrhage, Respiratory failure, Pulmonary embolism, and Cardio-respiratory arrest. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10026533))

### `NUTR-097` — dual_raas_warfarin_gi_hemorrhage_wall (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER co-administer ramipril, spironolactone, and warfarin without tight INR and GI-bleed surveillance, because upper GI hemorrhage catastrophically destabilizes dual-RAAS heart failure therapy.
- **WHEN:** Heart failure and atrial fibrillation patients maintained on both ramipril and spironolactone alongside warfarin anticoagulation.
- **WHY:** Supratherapeutic warfarin (elevated INR) triggers acute haematemesis, delivering both hypovolemic prerenal hypoperfusion and a massive intraluminal potassium load from digested erythrocytes while ramipril and spironolactone prevent compensatory aldosterone-mediated renal potassium clearance, precipitating decompensated cardiac failure.
- **PROOF:** FDA FAERS #10014722 (from fatal hyperkalemia cohort): patient on RAMIPRIL, SPIRON (spironolactone), and repeated MAREVAN (warfarin) doses developed International normalised ratio increased, Haematemesis, Abdominal pain upper, Cardiac failure, and Infection. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10014722))

### `NUTR-101` — heparin_nsaid_aldosterone_collapse (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER co-administer systemic heparin with diclofenac and dexamethasone in patients developing sepsis, coagulopathy, or metabolic acidosis.
- **WHEN:** Patients abusing or dependent on parenteral/off-label heparin, diclofenac, dexamethasone, and tramadol who present with systemic infection, coagulopathy, or acidemia.
- **WHY:** Heparin directly inhibits adrenal zona glomerulosa aldosterone synthase (inducing hypoaldosteronism), diclofenac suppresses prostaglandin-driven renin release and renal blood flow, and septic metabolic acidosis plus steroid-induced tissue catabolism force intracellular potassium into the bloodstream—producing lethal hyperkalemia alongside coagulopathy.
- **PROOF:** FDA FAERS Safety Report #10049840 (2014-04-01): combined heparin (drug abuse), dexamethasone, diclofenac, and tramadol exposure culminated in sepsis, metabolic acidosis, coagulopathy, and fatal hyperkalaemia. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10049840))

### `NUTR-102` — diuretic_diarrhea_paradoxical_hyperkalemia (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume loop diuretic therapy (furosemide/Lasix) combined with active diarrhea protects against fatal hyperkalemia during acute infection or fluid overload.
- **WHEN:** Fluid-overloaded cardiopulmonary patients maintained on furosemide, inhaled bronchodilators/steroids, and aluminum hydroxide who develop diarrhea and pneumonia requiring carbapenem therapy.
- **WHY:** Diarrheal fluid loss superimposed on loop-diuretic natriuresis induces prerenal hypoperfusion and reduces distal tubular flow needed for potassium secretion, while pneumonia-driven catabolism and acidosis shift potassium extracellularly—precipitating paradoxical hyperkalemia, new left bundle branch block, and atrial fibrillation.
- **PROOF:** FDA FAERS Safety Report #10053711 (2014-07-22): patient receiving Lasix for fluid overload alongside Merrem, aluminum hydroxide, fentanyl, tiotropium, and Advair HFA developed diarrhoea, pneumonia, anaemia, left bundle branch block, atrial fibrillation, and fatal hyperkalaemia. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10053711))

### `NUTR-104` — oncology_cachexia_acidosis_hyperkalemia (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER leave progressive failure to thrive during EGFR inhibitor therapy (erlotinib/Tarceva) unmonitored for mixed acidosis and hyperkalemic arrhythmia.
- **WHEN:** Patients with progressive malignant lung neoplasm on erlotinib developing severe nutritional decline (failure to thrive) and worsening respiratory compromise.
- **WHY:** Severe cachexia and lean-mass catabolism combined with erlotinib-associated nutritional/GI depletion and neoplastic respiratory failure generate uncompensated metabolic and respiratory acidosis; extracellular proton buffering forces potassium efflux from skeletal muscle and triggers fatal hyperkalemic ventricular tachycardia.
- **PROOF:** FDA FAERS Safety Report #10061957 (2014-06-16): lung cancer patient treated with Tarceva developed failure to thrive, malignant neoplasm progression, respiratory failure, metabolic acidosis, hyperkalaemia, and fatal ventricular tachycardia. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10061957))

### `NUTR-106` — diabetic_biliary_drainage_hyperkalemia (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER maintain routine sitagliptin (Januvia) diabetes therapy without intensive renal and electrolyte surveillance after bile duct T-tube insertion or pancreatic malignancy diagnosis.
- **WHEN:** Type 2 diabetes patients with systemic atherosclerosis (aortic arteriosclerosis) undergoing external biliary T-tube drainage or diagnosed with metastatic pancreatic carcinoma.
- **WHY:** External bile loss via a T-tube causes volume and bicarbonate depletion that triggers prerenal hypoperfusion and metabolic acidosis on top of diabetic hyporeninemic hypoaldosteronism; declining GFR impairs renal clearance of sitagliptin while tumor catabolism accelerates extracellular potassium rise into fatal hyperkalemia.
- **PROOF:** FDA FAERS Safety Report #10064475 (2014-06-25): type 2 diabetes patient on Januvia with metastatic pancreatic carcinoma, bile duct T-tube insertion, and aortic arteriosclerosis developed fatal hyperkalaemia. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10064475))

### `NUTR-107` — myeloma_steroid_hypermagnesemia_hyperkalemia (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER treat dexamethasone-induced hyperglycemia in plasma cell myeloma without simultaneously tracking serum magnesium and potassium for combined tubular retention.
- **WHEN:** Patients with plasma cell myeloma receiving pomalidomide (Pomalyst) plus dexamethasone who develop acute hyperglycemia, delirium, or declining renal function.
- **WHY:** Myeloma-associated renal tubular injury impairs excretion of both divalent magnesium and monovalent potassium, while dexamethasone drives severe hyperglycemia, osmotic volume contraction, and catabolism; concurrent hypermagnesemia and hyperkalemia synergistically depress cardiac conduction and worsen encephalopathy (delirium) before arrest.
- **PROOF:** FDA FAERS Safety Report #10065037 (2014-04-08): plasma cell myeloma patient receiving Pomalyst, dexamethasone, aspirin, amlodipine, Cardura, and Xanax developed hyperglycaemia, hypermagnesaemia, delirium, and death. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10065037))

### `NUTR-108` — aortic_stenosis_dual_vasodilator_collapse (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER combine dihydropyridine calcium channel blockers (amlodipine) with alpha-1 blockers (doxazosin/Cardura) in patients with fixed-output aortic stenosis.
- **WHEN:** Patients with documented aortic stenosis (or intracardiac outflow obstruction) and multimorbid polypharmacy concurrently prescribed amlodipine, doxazosin, and benzodiazepines.
- **WHY:** Fixed mechanical outflow obstruction in aortic stenosis prevents stroke volume from rising when systemic vascular resistance falls; dual arterial and venous vasodilation from amlodipine plus doxazosin collapses diastolic coronary and renal perfusion pressure, precipitating cerebral hypoperfusion (delirium), acute renal electrolyte retention, and death.
- **PROOF:** FDA FAERS Safety Report #10065037 (2014-04-08): patient with aortic stenosis and cardiac myxoma taking amlodipine and Cardura (doxazosin) alongside Xanax and myeloma therapy suffered delirium, hypermagnesaemia, and fatal outcome. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10065037))

### `NUTR-110` — incretin_biliary_dysmotility_stenting (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT continue dual incretin therapy (sitagliptin plus exenatide) when a diabetic patient develops unexplained malnutrition, hyponatremia, or biliary obstruction.
- **WHEN:** Type 2 diabetes patients on GLP-1 receptor agonist and/or DPP-4 inhibitor regimens exhibiting progressive weight/nutritional loss or requiring biliary intervention.
- **WHY:** Excessive incretin signaling suppresses gallbladder contractility and cholecystokinin-driven biliary flow while aggravating nausea and fluid/electrolyte depletion; continuing therapy into biliary obstruction and stenting compounds catabolic malnutrition, hyponatremia, and cardiac decompensation.
- **PROOF:** FDA FAERS Safety Report #10065078 (2015-08-21): concurrent Januvia and Byetta use in a type 2 diabetes patient culminated in bile duct stent insertion alongside malnutrition, hyponatraemia, cardiac disorder, and death. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10065078))

### `NUTR-114` — atherosclerotic_vasodilator_mesenteric_ischemia (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER stack an ACE inhibitor (benazepril), a dihydropyridine calcium-channel blocker (amlodipine), and a direct arterial vasodilator (hydralazine) in patients with severe aortic arteriosclerosis without safeguarding mesenteric and renal perfusion pressure.
- **WHEN:** Older or osteoporotic patients with advanced aortic arteriosclerosis maintained on multi-class vasodilator therapy combining benazepril, amlodipine, and hydralazine.
- **WHY:** Rigid atherosclerotic aortic and splanchnic vessels require adequate mean arterial pressure for end-organ perfusion; triple arteriolar/RAAS vasodilation drops perfusion below critical mesenteric and renal thresholds, inducing ischemic colitis, peritonitis, and acute renal failure with severe electrolyte retention.
- **PROOF:** FAERS #10071712: Concomitant benazepril HCl, amlodipine, hydralazine HCl, aspirin, denosumab (Prolia), and a multivitamin in a patient with aortic arteriosclerosis led to ischemic colitis, peritonitis, acute renal failure, hyperkalemia, and hypermagnesemia. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10071712))

### `NUTR-116` — antiandrogen_spironolactone_electrolyte_toxicity (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT escalate or permit unmonitored supratherapeutic dosing of spironolactone in estradiol-based feminizing hormone regimens without strict prescription limits and serial serum potassium surveillance.
- **WHEN:** Off-label or high-dose spironolactone co-administered with estradiol for acquired feminization, particularly when adherence or dosing exceeds monitored clinical thresholds (drug abuse).
- **WHY:** Excessive spironolactone saturates mineralocorticoid receptors in renal cortical collecting ducts, abolishing ENaC sodium reabsorption and the lumen-negative voltage gradient required for ROMK potassium secretion, causing silent hyperkalemia that degenerates into ventricular tachycardia, arrest, and brain death.
- **PROOF:** FAERS #10075869: Spironolactone and estradiol used for acquired feminization in a context of drug abuse caused gynecomastia, severe hyperkalemia, ventricular tachycardia, cardiac arrest, and brain death. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10075869))

### `NUTR-118` — sepsis_acidosis_multidrug_hyperkalemia (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT combine systemic diclofenac, dexamethasone, and heparin in patients with active or evolving sepsis without aggressive lactate, acid-base, and serum potassium monitoring.
- **WHEN:** Patients experiencing systemic infection or sepsis treated concurrently with an NSAID (diclofenac), corticosteroid (dexamethasone), anticoagulant (heparin), and tramadol.
- **WHY:** Dexamethasone masks early inflammatory signs while sepsis triggers lactic and metabolic acidosis that shifts intracellular potassium outward; simultaneously, diclofenac impairs renal perfusion and heparin suppresses adrenal aldosterone synthesis, driving fatal hyperkalemia and cardiac arrest.
- **PROOF:** FAERS #10085941: Co-administration of diclofenac, dexamethasone, heparin, tramadol, and pheniramine culminated in sepsis, thrombocytopenia, metabolic acidosis, lactic acidosis, hyperkalemia, and fatal cardiac arrest. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10085941))

### `NUTR-119` — myeloma_gi_obstruction_arb_aki (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER continue ARB-thiazide combination antihypertensives (azilsartan/chlorthalidone, Edarbyclor) during acute gastrointestinal obstruction in multiple myeloma patients on active immunomodulatory/proteasome therapy.
- **WHEN:** Plasma cell myeloma patients receiving lenalidomide, bortezomib, and dexamethasone who develop mechanical or functional gastrointestinal obstruction while taking Edarbyclor, amlodipine, and clonidine.
- **WHY:** Gastrointestinal obstruction sequesters intravascular volume into the gut lumen, while myeloma paraproteinemia and anti-myeloma cytotoxicity stress renal tubules; ongoing azilsartan blockade prevents compensatory efferent arteriolar constriction, precipitating acute renal failure, hyperkalemia, and arrest.
- **PROOF:** FAERS #10090492: Edarbyclor, amlodipine, and clonidine continued alongside Revlimid (lenalidomide), bortezomib, and Decadron (dexamethasone) in plasma cell myeloma with gastrointestinal obstruction led to acute renal failure, hyperkalemia, and cardiac arrest. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10090492))

### `NUTR-120` — vegfr_tki_nephrotic_fluid_shift (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT continue VEGFR tyrosine kinase inhibitor therapy (axitinib) once nephrotic-range proteinuria, peripheral edema, or pleural effusion appears without urgent renal-function and potassium reassessment.
- **WHEN:** Renal cell carcinoma patients receiving axitinib who develop new-onset proteinuria, peripheral edema, or pleural effusion with dyspnea.
- **WHY:** VEGFR blockade disrupts glomerular endothelial and podocyte integrity, triggering nephrotic proteinuria and hypoalbuminemic third-spacing into peripheral tissues and pleural cavities; contracted effective arterial volume starves renal distal potassium excretion, culminating in hyperkalemia.
- **PROOF:** FAERS #10102117: Monotherapy with axitinib for renal cell carcinoma resulted in nephrotic syndrome, proteinuria, peripheral edema, pleural effusion, dyspnea, and fatal hyperkalemia. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10102117))

### `NUTR-121` — immunosuppression_ebv_lymphoproliferative_hyperkalemia (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER stack overlapping cytotoxic and B/T-cell-depleting immunosuppressants (methotrexate, azathioprine, cyclophosphamide, and rituximab) in autoimmune disease without EBV viral-load surveillance and tumor-lysis potassium prophylaxis.
- **WHEN:** Autoimmune patients (such as Sjogren's syndrome) exposed to cumulative multi-agent immunosuppression combining methotrexate, azathioprine, cyclophosphamide, and rituximab.
- **WHY:** Deep multi-pathway immune ablation destroys T-cell surveillance over latent Epstein-Barr virus, unleashing aggressive EBV-driven B-cell lymphomas (MALT and DLBCL) and multi-organ failure; rapid malignant cell turnover and renal shutdown release lethal intracellular potassium causing cardiac arrest.
- **PROOF:** FAERS #10102749: Stacked methotrexate, azathioprine, cyclophosphamide, rituximab, and immunoglobulins for Sjogren's syndrome resulted in Epstein-Barr virus infection, extranodal MALT lymphoma, diffuse large B-cell lymphoma, multi-organ failure, hyperkalemia, and cardiac arrest. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10102749))

### `NUTR-122` — nutrigenomics_personalized_diets (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT pay for or prescribe commercial DNA-SNP and metabolome-clustered personalized nutrition plans expecting superior fat loss or cardiometabolic biomarker improvements over standard high-fiber healthy diet advice.
- **WHEN:** When evaluating saliva/blood metabolomic and genetic testing platforms marketed for individualized fat loss or metabolic health optimization.
- **WHY:** Despite clustering across oxidative stress, inflammation, carb/lipid metabolism, and microbiota metabolites and doubling fiber intake, the personalized group showed no advantage in body weight, visceral adipose tissue, blood pressure, lipids, HOMA-IR, inflammatory cytokines (CRP, TNF-alpha, IL-6), adipokines, or liver/renal markers—even when each cluster was analyzed separately.
- **PROOF:** Dr. Layne Norton (Biolayne) breakdown of the 10-week double-blind PREVENTOMICS RCT (n=100 adults, 12 of 21 weekly meals provided, 5 SNP/metabolite clusters vs. general plant-based healthy diet control), where both groups lost ~2 kg and improved biomarkers with zero between-group or per-cluster advantage. ([source](https://www.youtube.com/watch?v=-sARgu_EoGU))

### `NUTR-125` — energy_balance_and_fat_loss (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER delay or bypass establishing a calorie deficit under the premise of 'fixing inflammation, oxidative stress, or gut microbiota first' before fat loss can occur.
- **WHEN:** When coaching fat-loss or metabolic-health clients who claim a calorie deficit does not work for them due to inflammation, oxidation, or gut dysbiosis.
- **WHY:** Energy deficit combined with adequate protein and high fiber drives weight loss and downstream improvements in inflammatory markers (oxLDL, CRP, TNF-alpha, IL-6) and insulin sensitivity directly; postponing energy control to chase unvalidated pre-deficit 'fixes' stalls fat loss and wastes client resources.
- **PROOF:** Dr. Layne Norton (Biolayne) critique of inflammation/microbiota-first claims alongside PREVENTOMICS trial results showing ~2 kg fat loss and simultaneous inflammatory/metabolic biomarker improvements across both control and stratified groups. ([source](https://www.youtube.com/watch?v=-sARgu_EoGU))

### `NUTR-002` — cardiac_electrophysiology_diagnostics (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER rule out hyperkalemia (> 5.5 mmol/L) solely because the patient is asymptomatic or displays a normal electrocardiogram (ECG).
- **WHEN:** Suspected elevated serum potassium (> 5.5 mmol/L) in hospitalized patients (1–2.5% incidence) or individuals with renal failure, hypoaldosteronism, or rhabdomyolysis.
- **WHY:** Hyperkalemia is typically asymptomatic even in moderate (6.0–6.5 mmol/L) or severe (> 6.5 mmol/L) ranges, and the predictive measurement properties of ECG changes are unknown, so a clean ECG misses lethal cardiac arrest risk.
- **PROOF:** Silent hyperkalemia and unvalidated ECG screening sensitivity culminating in sudden cardiac arrhythmia and cardiac arrest. ([source](https://en.wikipedia.org/wiki/Hyperkalemia))

### `NUTR-003` — clinical_chemistry_preanalytical (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER escalate hyperkalemia treatment on a single elevated serum potassium result (> 5.5 mmol/L) without first excluding pseudohyperkalemia.
- **WHEN:** Unexpected laboratory hyperkalemia (> 5.5 mmol/L) in a specimen exposed to mechanical trauma, delayed processing, or cellular fragility during/after phlebotomy.
- **WHY:** Intracellular potassium released by lysed cells during or after blood collection falsely elevates measured serum K+, misleading clinicians into unnecessary aggressive potassium-lowering therapy.
- **PROOF:** Pseudohyperkalemia caused by cellular breakdown during or after venipuncture blood sample collection. ([source](https://en.wikipedia.org/wiki/Hyperkalemia))

### `NUTR-005` — drug_food_interactions (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT assume consuming one whole grapefruit or 200 mL of grapefruit juice even 3 days before taking felodipine or labeled drugs is safe.
- **WHEN:** Within at least 72 hours (3 days) prior to dosing medications carrying "Do not take with grapefruit" auxiliary warnings.
- **WHY:** Non-flavonoid grapefruit components produce persistent drug-metabolism inhibition such that a single whole grapefruit or 200 mL glass of juice ingested three days earlier still precipitates drug overdose toxicity and correlates with increased all-cause mortality in frequent consumers.
- **PROOF:** Grapefruit–felodipine overdose toxicity and 3-day persistence window ([source](https://en.wikipedia.org/wiki/Grapefruit%E2%80%93drug_interactions))

### `NUTR-006` — electrolyte_repletion_physiology (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT treat hypokalemia (< 3.5 mmol/L) with potassium repletion alone while neglecting concurrent hypomagnesemia.
- **WHEN:** Hypokalemia (< 3.5 mmol/L or severe < 2.5 mmol/L) accompanied by magnesium depletion, diuretic (furosemide)/steroid use, vomiting, or diarrhea.
- **WHY:** Hypomagnesemia is a direct cause of hypokalemia; omitting magnesium replacement leaves the underlying driver intact and maintains risk of bradyarrhythmia and cardiac arrest.
- **PROOF:** Refractory hypokalemia driven by uncorrected hypomagnesemia, requiring co-administration of magnesium replacement. ([source](https://en.wikipedia.org/wiki/Hypokalemia))

### `NUTR-008` — gastrointestinal_malabsorption (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER rely on ordinary oral dietary vitamin B12 alone to maintain cobalamin levels in patients with pernicious anemia, gastrectomy, chronic pancreatitis, or intestinal parasites.
- **WHEN:** Autoimmune gastritis (pernicious anemia), surgical removal of the stomach, chronic pancreatitis, or intestinal parasite infestation.
- **WHY:** Structural or autoimmune loss of gastric/intestinal absorption mechanisms blocks uptake of food-bound vitamin B12, causing severe deficiency despite normal dietary intake.
- **PROOF:** Malabsorption-driven vitamin B12 deficiency in autoimmune gastritis (pernicious anemia), stomach resection, chronic pancreatic inflammation, and parasitic infection. ([source](https://en.wikipedia.org/wiki/Vitamin_B12_deficiency))

### `NUTR-009` — heavy_metal_toxicology (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT apply the adult blood-lead upper limit (10 μg/dL) or adult gastrointestinal absorption assumptions when screening children.
- **WHEN:** During pediatric blood-lead screening or environmental assessment of children exposed to lead paint, dust, toys, water, or soil.
- **WHY:** Children absorb greater quantities of ingested lead than adults and ingest more via mouthing objects; applying the 10 μg/dL adult threshold misses toxic exposure above the 3.5 μg/dL CDC pediatric limit, risking permanent neurological injury.
- **PROOF:** Lead poisoning (plumbism/saturnism) CDC pediatric (3.5 μg/dL) vs. adult (10 μg/dL) blood-lead thresholds ([source](https://en.wikipedia.org/wiki/Lead_poisoning))

### `NUTR-010` — heavy_metal_toxicology (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT treat blood, urine, or hair mercury levels as accurate measures of total body mercury burden.
- **WHEN:** When evaluating suspected elemental, vapor, inorganic salt, or organic methylmercury toxicity.
- **WHY:** Mercury concentrations in blood, urine, and hair relate poorly to the total quantity stored in the body, risking underestimation of ongoing renal and irreversible neurological damage.
- **PROOF:** Mercury poisoning blood/urine/hair biomarker-to-body-burden mismatch ([source](https://en.wikipedia.org/wiki/Mercury_poisoning))

### `NUTR-012` — heavy_metal_toxicology (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT delay DMSA or DMPS chelation beyond a few hours in acute inorganic mercury salt poisoning, and DO NOT assume chelation works for chronic long-term mercury exposure.
- **WHEN:** When managing acute inorganic mercury salt ingestion versus long-term low-dose methylmercury exposure.
- **WHY:** Chelation with DMSA or DMPS improves outcomes only when administered within a few hours of acute inorganic salt exposure, whereas chelation in chronic exposure has unclear benefit and cannot reverse established neurological injury.
- **PROOF:** Acute inorganic mercury salt DMSA/DMPS time-window vs. chronic mercury chelation uncertainty ([source](https://en.wikipedia.org/wiki/Mercury_poisoning))

### `NUTR-013` — hematology_neuro_nutrition (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER defer vitamin B12 testing or treatment on the assumption that mild, absent, or multi-year delayed symptoms indicate benign cobalamin status.
- **WHEN:** Patients with unexplained hematological or neurological signs (numbness, tingling, tinnitus, fatigue, mouth ulcers, pallor) or long-term risk factors.
- **WHY:** Large hepatic/body B12 stores and slow turnover delay clinical onset for years, masking progressive deficiency until bone-marrow suppression, cardiac impairment, and permanent central/peripheral neurological damage occur.
- **PROOF:** Irreversible neurological sequelae (sensory loss, abnormal reflexes, gait failure, vision/memory loss, psychosis), bone-marrow suppression, and reduced heart function in untreated vitamin B12 deficiency. ([source](https://en.wikipedia.org/wiki/Vitamin_B12_deficiency))

### `NUTR-014` — hepatic_toxicology (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT withhold Rumack-Matthew blood-level plotting or acetylcysteine based on mild symptoms in the first 24 hours or an asymptomatic interval on days 2–3 after paracetamol overdose.
- **WHEN:** During the first 72 hours post-overdose of paracetamol (acetaminophen), especially in patients with alcoholism, malnutrition, or concurrent hepatotoxic medications.
- **WHY:** Hepatocellular necrosis is driven silently by the metabolite NAPQI depleting liver glutathione before jaundice, coagulopathy, hypoglycemia, lactic acidosis, and confusion emerge; withholding early acetylcysteine leads to liver failure and death 4–18 days later.
- **PROOF:** Paracetamol (acetaminophen) poisoning latent phase, NAPQI glutathione depletion, and Rumack-Matthew nomogram ([source](https://en.wikipedia.org/wiki/Paracetamol_poisoning))

### `NUTR-017` — infectious_gut_pathology (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT retest stool for Clostridioides difficile after antimicrobial treatment once symptoms have resolved.
- **WHEN:** After metronidazole, vancomycin, or fidaxomicin therapy for CDI when diarrhea and abdominal symptoms have resolved.
- **WHY:** Patients frequently remain asymptomatically colonized after clinical resolution, so positive follow-up DNA/toxin or culture tests reflect harmless colonization rather than active infection.
- **PROOF:** Clostridioides difficile asymptomatic colonization vs. symptomatic CDI distinction ([source](https://en.wikipedia.org/wiki/Clostridioides_difficile_infection))

### `NUTR-020` — maternal_infant_micronutrition (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER allow vegan mothers to exclusively breastfeed infants without ensuring adequate maternal and infant vitamin B12 supplementation.
- **WHEN:** Exclusive breastfeeding by mothers following a vegan or animal-product-free diet.
- **WHY:** Inadequate maternal dietary cobalamin depletes breastmilk B12 supply, causing undetected infantile deficiency that impairs somatic growth, neurodevelopment, and motor function.
- **PROOF:** Infantile vitamin B12 deficiency syndrome (poor growth, developmental delay, and movement difficulties) in exclusively breastfed infants of vegan mothers. ([source](https://en.wikipedia.org/wiki/Vitamin_B12_deficiency))

### `NUTR-021` — metabolic_refeeding (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT reintroduce large amounts of food or liquid nutrition supplements during the first 4 to 7 days after starvation or severe malnutrition.
- **WHEN:** During the initial 4–7 days of nutritional reinstitution in starved, severely malnourished, or severely ill metabolically stressed patients.
- **WHY:** Rapid substrate influx drives intracellular glycogen, fat, and protein synthesis that sharply depletes serum potassium, magnesium, and phosphate, triggering potentially fatal cardiac, pulmonary, neurologic, neuromuscular, and hematologic complications.
- **PROOF:** Refeeding syndrome (RFS) hypokalemia, hypomagnesemia, and hypophosphatemia cascade ([source](https://en.wikipedia.org/wiki/Refeeding_syndrome))

### `NUTR-026` — mineral_overload_pathology (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT wait for the classic triad of liver cirrhosis, secondary diabetes mellitus, and bronze skin before evaluating for iron overload.
- **WHEN:** In patients presenting only with non-specific chronic malaise, arthralgia, or hepatomegaly, or with hereditary haemochromatosis, aceruloplasminemia, or repeated transfusions.
- **WHY:** Excess intracellular iron catalyzes free-radical generation via the Fenton reaction, progressively injuring the liver, pancreas, skin, heart, and joints long before late-stage bronze skin, cirrhosis, and secondary diabetes appear.
- **PROOF:** Iron overload (hereditary haemochromatosis / transfusional iron overload) Fenton-reaction oxidative injury ([source](https://en.wikipedia.org/wiki/Iron_overload))

### `NUTR-029` — serotonergic_pharmacology (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT wait for a confirmatory laboratory test before stopping offending serotonergic drugs and starting cooling, benzodiazepines, or cyproheptadine in suspected Serotonin Syndrome.
- **WHEN:** In agitated, tremulous, hyperreflexic, or hyperthermic patients with recent serotonergic drug exposure after ruling out NMS, malignant hyperthermia, anticholinergic toxicity, heat stroke, and meningitis.
- **WHY:** No laboratory test can confirm serotonin syndrome; delaying drug discontinuation and active cooling while awaiting lab confirmation allows progression to lethal >41.1 °C hyperthermia, seizures, and rhabdomyolysis.
- **PROOF:** Serotonin syndrome clinical diagnosis without confirmatory laboratory tests ([source](https://en.wikipedia.org/wiki/Serotonin_syndrome))

### `NUTR-016` — infectious_gut_pathology (`SCAR-S2` · `CRAFT` · `ENCYC`)
- **DON'T:** DO NOT rely on alcohol-based hand sanitizer for hand hygiene when managing or exposed to Clostridioides difficile.
- **WHEN:** In hospital or caregiving environments with fecal contamination or active C. difficile-associated watery diarrhea.
- **WHY:** C. difficile spreads via resilient fecal bacterial spores that alcohol-based sanitizers fail to inactivate, enabling healthcare-worker hands and surfaces to transmit spores and cause pseudomembranous colitis, toxic megacolon, colonic perforation, and sepsis.
- **PROOF:** Clostridioides difficile infection (CDI) fecal-spore hospital transmission dynamics ([source](https://en.wikipedia.org/wiki/Clostridioides_difficile_infection))

### `NUTR-018` — intravenous_electrolyte_therapy (`SCAR-S2` · `CRAFT` · `ENCYC`)
- **DON'T:** NEVER infuse intravenous potassium faster than 20 mmol/hour when treating hypokalemia (< 3.5 mmol/L), and NEVER administer high-concentration solutions (> 40 mmol/L) through a peripheral vein instead of a central venous catheter.
- **WHEN:** Intravenous potassium repletion for symptomatic, ECG-abnormal, or severe (< 2.5 mmol/L) hypokalemia caused by vomiting, diarrhea, furosemide, steroids, or dialysis.
- **WHY:** Exceeding safe infusion rates (> 20 mmol/hour) or infusing concentrated K+ (> 40 mmol/L) outside central venous access risks acute extracellular potassium spikes, severe cardiac rhythm disturbances, and cardiac arrest.
- **PROOF:** Standard clinical IV potassium replacement ceilings (< 20 mmol/hour rate; central venous catheter requirement for > 40 mmol/L) in hospitalized hypokalemia (~20% admission prevalence). ([source](https://en.wikipedia.org/wiki/Hypokalemia))

## Tier A — Empirical Failure Modes & Postmortems (13)

### `NUTR-132` — longevity_epidemiology_interpretation (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT cite single-site primate caloric-restriction longevity trials as unconditional proof without accounting for site and control-diet confounders.
- **WHEN:** When interpreting decades-long non-human primate caloric restriction studies to justify human lifespan-extension protocols.
- **WHY:** Even with 20+ years of caged intake control in rhesus monkeys—an experiment impossible to replicate easily—differences between the Wisconsin and Bethesda (NIA) study protocols produced seemingly contradictory answers on whether caloric restriction extends life unless the underlying study design nuances are properly dissected.
- **PROOF:** Peter Attia MD critique of the 20+ year NIA (Bethesda, Maryland) vs. Wisconsin rhesus monkey caloric restriction studies from the late 1980s. ([source](https://www.youtube.com/watch?v=lImvn5_Bzpg))

### `NUTR-124` — nutrigenomics_clinical_translation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT extrapolate isolated genetic single-nucleotide polymorphisms (SNPs) or blood/saliva metabolite snapshots into rigid macronutrient prescriptions.
- **WHEN:** When interpreting consumer genetic polymorphism reports or metabolomic panels to dictate exact carbohydrate, fat, or micronutrient ratios.
- **WHY:** While labs can sequence SNPs and measure biofluid metabolites accurately, nutrition science does not yet understand the full downstream metabolic effects of each polymorphism or how they interact dynamically with dietary manipulations, causing algorithm-matched diets to perform no better than generic guidance.
- **PROOF:** Dr. Layne Norton (Biolayne) on why commercial DNA/metabolome diet companies fail clinical validation despite sequencing real SNPs and quantifying biofluid metabolites. ([source](https://www.youtube.com/watch?v=-sARgu_EoGU))

### `NUTR-126` — macronutrient_programming (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT force an arbitrary fixed carbohydrate-to-fat ratio onto a general fat-loss client when a different split is far more sustainable for them.
- **WHEN:** When setting daily macronutrient targets for clients pursuing fat loss and metabolic health outside rare extreme physiological outliers.
- **WHY:** Because fat loss and metabolic improvement depend primarily on maintaining a calorie deficit alongside high protein and fiber, rigidly enforcing an unsustainable carb-to-fat split causes adherence collapse without providing superior body-composition or biomarker outcomes.
- **PROOF:** Dr. Layne Norton (Biolayne) clinical guidance on macronutrient allocation once a calorie deficit, higher protein intake, and ample dietary fiber are established. ([source](https://www.youtube.com/watch?v=-sARgu_EoGU))

### `NUTR-129` — insulin_resistance_intervention (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT default to straight calorie counting or fat restriction as the first-line intake-reduction tool in patients with profound insulin resistance.
- **WHEN:** When attempting to create a necessary caloric deficit in a clinical patient presenting with profound insulin resistance.
- **WHY:** While a caloric deficit is still required to restore energy balance, Attia observes that profoundly insulin-resistant patients tend to respond worse to straight caloric restriction or fat restriction and achieve better total-intake reduction when using carbohydrate restriction as the primary lever.
- **PROOF:** Peter Attia MD clinical observation contrasting carbohydrate restriction against straight caloric restriction or fat restriction in profoundly insulin-resistant patients. ([source](https://www.youtube.com/watch?v=lImvn5_Bzpg))

### `NUTR-033` — body_composition_diagnostics (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT rely on declining or low Body Mass Index (BMI) alone to assume low body fat or rule out sarcopenic muscle degeneration in aging adults.
- **WHEN:** When evaluating aging or immobilized populations where anterior thigh and abdominal muscles degrade first.
- **WHY:** Loss of skeletal muscle mass pulls BMI downward even as bioelectrical impedance analysis (BIA) shows body-fat proportion rising, masking sarcopenia-driven frailty, falls, fractures, and disability.
- **PROOF:** Sarcopenia (ICD-10-CM M62.84) BMI-decrease vs. BIA body-fat-rise divergence ([source](https://en.wikipedia.org/wiki/Sarcopenia))

### `NUTR-034` — drug_food_interactions (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT substitute other citrus fruits assuming they lack grapefruit-like drug interactions.
- **WHEN:** When selecting non-grapefruit citrus fruits or juices while taking medications bearing grapefruit-interaction warnings.
- **WHY:** Similar adverse drug-interaction effects occur with certain other citrus fruits whose relative risks have not been systematically studied, exposing patients to unquantified overdose toxicity.
- **PROOF:** Uncharacterized cross-citrus drug interaction risk in grapefruit-sensitive regimens ([source](https://en.wikipedia.org/wiki/Grapefruit%E2%80%93drug_interactions))

### `NUTR-036` — drug_nutrient_malabsorption (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT maintain patients on long-term proton pump inhibitors (PPIs), H2-receptor blockers, or metformin without monitoring for vitamin B12 deficiency.
- **WHEN:** Chronic pharmacotherapy with proton pump inhibitors, H2-receptor antagonists, or metformin, especially in elderly patients.
- **WHY:** These drugs induce intestinal vitamin B12 malabsorption, progressively exhausting slow-turnover body stores over years and precipitating anemia, neuropathy, or neuropsychiatric decline.
- **PROOF:** Drug-induced cobalamin malabsorption caused by chronic PPI, H2-blocker, and metformin therapy. ([source](https://en.wikipedia.org/wiki/Vitamin_B12_deficiency))

### `NUTR-037` — endocrine_bone_prevention (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT delay bone-density monitoring and preventive action until after menopause is established.
- **WHEN:** Women entering the ~2-year window preceding final menopause.
- **WHY:** Declining estrogen triggers accelerated bone resorption starting ~2 years before menopause, causing women to lose roughly 10% of their bone density during that narrow premenopausal window.
- **PROOF:** Accelerated perimenopausal bone-density loss (~10% loss starting ~2 years before menopause). ([source](https://en.wikipedia.org/wiki/Osteoporosis))

### `NUTR-039` — glucose_insulin_endocrinology (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT treat sustained hyperinsulinemia as harmless compensation or assume routine clinical workups test directly for insulin resistance.
- **WHEN:** Chronic hyperinsulinemia in states of obesity, sedentary lifestyle, or metabolic syndrome managed in standard outpatient care.
- **WHY:** Persistent hyperinsulinemia induces insulin-sensitive tissues to downregulate insulin receptors so normal insulin amounts fail to transport blood glucose into cells—driving prediabetes and type 2 diabetes while gold-standard clamp/suppression/fasting-insulin tests are rarely run clinically.
- **PROOF:** Hyperinsulinemia-induced insulin receptor downregulation and underutilization of diagnostic clamps/fasting-insulin tests in clinical practice. ([source](https://en.wikipedia.org/wiki/Insulin_resistance))

### `NUTR-040` — glycemic_metabolism (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT use a food's Glycemic Index (GI) table value to predict an individual person's postprandial blood glucose response.
- **WHEN:** When forecasting a specific individual's 2-hour blood glucose excursion from population GI rankings.
- **WHY:** GI only reflects population-averaged insulin response burden per available carbohydrate; individual glycemic responses vary greatly and shift with carbohydrate entrapment, fat, protein, fiber, moisture, organic acids (citric/acetic), and cooking method.
- **PROOF:** Glycemic index (GI) inter-individual postprandial glycemic response variance ([source](https://en.wikipedia.org/wiki/Glycemic_index))

### `NUTR-041` — glycemic_metabolism (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT evaluate a food's metabolic glucose impact from its Glycemic Index (GI) score without multiplying by actual serving available carbohydrate (Glycemic Load).
- **WHEN:** When comparing real-world portions across low-GI (≤55), mid-GI (56–69), and high-GI (≥70) foods.
- **WHY:** GI normalizes only against available carbohydrate (total carbohydrate minus fiber) relative to pure glucose (100), misrepresenting the actual postprandial glycemic load unless scaled by the carbohydrate mass actually consumed in the serving.
- **PROOF:** Glycemic index (GI) vs. Glycemic load (GL) serving-carbohydrate adjustment ([source](https://en.wikipedia.org/wiki/Glycemic_index))

### `NUTR-043` — hepatology_differential_diagnosis (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT misclassify steatotic liver disease with both metabolic risk factors and elevated alcohol intake as pure MASLD or pure ALD, and DO NOT confirm MASLD by liver biopsy before excluding competing fatty-liver causes.
- **WHEN:** Patients presenting with hepatic steatosis plus metabolic risk factors and concurrent increased alcohol consumption.
- **WHY:** Failing to separate MetALD from MASLD and alcohol-predominant ALD obscures dual metabolic and alcoholic hepatotoxicity, while premature biopsy without excluding other causes risks misdiagnosis.
- **PROOF:** Diagnostic differentiation of MetALD (metabolic dysfunction and alcohol-associated liver disease) from MASLD and alcohol-predominant ALD, and exclusion-first biopsy confirmation protocol. ([source](https://en.wikipedia.org/wiki/Metabolic_dysfunction%E2%80%93associated_steatotic_liver_disease))

### `NUTR-038` — food_preparation_micronutrient_loss (`SCAR-S2` · `CRAFT` · `ENCYC`)
- **DON'T:** DO NOT rely exclusively on cooked foods to supply daily vitamin C in a minimal-produce diet.
- **WHEN:** Marginal diets devoid of raw citrus fruit, raw vegetables, or oral ascorbic acid supplementation.
- **WHY:** Cooking reduces residual vitamin C in foods, leaving humans—who lack endogenous ascorbic acid biosynthesis—vulnerable to subclinical depletion crossing the ~1-month scurvy threshold.
- **PROOF:** Thermal degradation of residual ascorbic acid during cooking versus raw citrus, red peppers, broccoli, and tomatoes required to prevent scurvy. ([source](https://en.wikipedia.org/wiki/Scurvy))

## Tier B — Behavioral, Cognitive & Social Mechanics (1)

### `NUTR-123` — dietary_adherence_psychology (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume proprietary biomarker- or gene-guided diet algorithms are psychologically benign or improve dietary adherence over generic healthy eating guidance.
- **WHEN:** When assigning clients or patients to highly prescriptive algorithm-generated personalized nutrition plans instead of simple whole-food guidelines.
- **WHY:** In the PREVENTOMICS trial, the sole statistically significant difference across all measured endpoints was higher dietary disinhibition—the inclination to overeat or binge eat in response to dieting—undermining behavioral adherence without delivering any physiological benefit.
- **PROOF:** Dr. Layne Norton (Biolayne) on the PREVENTOMICS 10-week RCT outcome showing that across dozens of anthropometric and blood biomarkers, the only statistically significant difference was a slightly higher dietary disinhibition score in the personalized group. ([source](https://www.youtube.com/watch?v=-sARgu_EoGU))
