# Nutrition & Drug Interactions (`78` walls · `0` code-provable [0.0%] · `78` informal-only · `17` Diamond S3)

> Refeeding syndrome, grapefruit CYP3A4 toxicity & lethal withdrawals  
> Pillar: [Biology, Medicine & Human Dynamics](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (65)

### `NUTR-050` — topical_miconazole_warfarin_cyp2c9 (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER prescribe oromucosal or topical miconazole for oral candidiasis to patients stabilized on warfarin without discontinuing or preemptively reducing warfarin and monitoring INR closely.
- **WHEN:** When treating oral candidiasis in anticoagulated patients on vitamin K antagonists (warfarin), particularly elderly patients with narrow therapeutic INR windows.
- **WHY:** Even locally applied oromucosal miconazole is absorbed systemically in sufficient quantities to potently inhibit hepatic CYP2C9, shutting down clearance of the active S-warfarin enantiomer, triggering a rapid, massive INR spike and spontaneous fatal intracranial hemorrhage.
- **PROOF:** FDA FAERS Fatal Interaction Report #10010302 (79-year-old patient treated with miconazole for oral candidiasis [role=1] alongside warfarin [role=3] developed markedly increased INR and fatal intracranial haemorrhage). ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10010302))

### `NUTR-090` — heparin_hypoaldosteronism_hyperkalemia (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER administer heparin alongside dexamethasone without daily potassium surveillance in patients presenting with circulatory shock or substance abuse.
- **WHEN:** Critically ill or shocked patients receiving systemic heparin and a pure glucocorticoid such as dexamethasone lacking mineralocorticoid activity.
- **WHY:** Heparin directly inhibits adrenal zona glomerulosa aldosterone synthesis, and dexamethasone suppresses endogenous ACTH without providing compensatory mineralocorticoid potassium clearance; superimposed circulatory shock and metabolic acidosis shift intracellular potassium outward, producing severe hyperkalaemia and hyperkalemic muscular weakness.
- **PROOF:** FDA FAERS #10026747: patient exposed to HEPARIN and DEXAMETHASONE developed Substance abuse, Shock, Hyperkalaemia, Muscular weakness, Tachypnoea, and Heart rate increased. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10026747))

### `NUTR-091` — nsaid_heparin_aldosterone_blockade (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER combine systemic diclofenac with heparin without monitoring serum potassium and neuromuscular status, even when no ACE inhibitor, ARB, or potassium-sparing diuretic is prescribed.
- **WHEN:** Patients co-administered systemic diclofenac and heparin concurrently with analgesics or corticosteroids without classic RAAS inhibitors on the medication list.
- **WHY:** Diclofenac reduces renal prostaglandin-dependent renin release and afferent glomerular filtration while heparin directly suppresses adrenal aldosterone synthase, creating a two-hit blockade of renal potassium excretion that drives life-threatening hyperkalaemia presenting as ascending areflexia, hypokinesia, muscular weakness, and left ventricular dysfunction.
- **PROOF:** FDA FAERS #10039161: patient receiving DICLOFENAC, HEPARIN, DEXAMETHASONE, TRAMADOL, PHENIRAMINE, and SALBUTAMOL developed Hyperkalaemia, Areflexia, Muscular weakness, Hypokinesia, Tachypnoea, and Left ventricular dysfunction. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10039161))

### `NUTR-099` — peritoneal_dialysis_potassium_balance (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER co-prescribe spironolactone (Aldactone) alongside amino-acid peritoneal dialysis solutions (Nutrineal PD4) during catabolic illness or GI dysfunction.
- **WHEN:** Patients with membranous glomerulonephritis on mixed icodextrin/glucose/amino-acid peritoneal dialysis regimens (Extraneal, Physioneal, Nutrineal) who have systemic inflammation, GI disorder, or pancreatic malignancy.
- **WHY:** Amino-acid dialysate delivers a nitrogenous and acidogenic load that shifts intracellular potassium outward in catabolic or inflamed states, while mineralocorticoid receptor blockade by spironolactone abolishes residual renal and colonic potassium excretion—triggering refractory hyperkalemia and tachycardia despite ongoing peritoneal dialysis.
- **PROOF:** FDA FAERS Safety Report #10047945 (2014-05-08): patient receiving Extraneal, Physioneal 40 Clear-Flex 2.27%, Nutrineal PD4 1.1% amino-acid solution, Aldactone, Dialvit, and Dafalgan developed hyperkalaemia, tachycardia, increased inflammatory markers, GI disorder, anaemia, and pancreatic adenocarcinoma with fatal outcome. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10047945))

### `NUTR-105` — hyperkalemic_neuromuscular_warning_signs (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT dismiss acute muscular weakness and tachypnoea as opioid sedation or anxiety in patients with poor venous access receiving heparin, diclofenac, and dexamethasone.
- **WHEN:** Patients with compromised venous access and soft-tissue injury (blisters/sepsis) exposed to heparin, tramadol, diclofenac, pheniramine, and dexamethasone.
- **WHY:** Muscular weakness signals impending hyperkalemic neuromuscular depolarization block while tachypnoea reflects respiratory compensation for septic metabolic acidosis amplified by heparin-induced hypoaldosteronism and diclofenac nephrotoxicity; failing to intervene immediately on potassium and acid-base balance leads directly to ventricular fibrillation.
- **PROOF:** FDA FAERS Safety Report #10064157 (2014-04-04): patient given heparin for poor venous access alongside tramadol, diclofenac, pheniramine, and dexamethasone developed blisters, sepsis, muscular weakness, tachypnoea, hyperkalaemia, and fatal ventricular fibrillation. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10064157))

### `NUTR-115` — supplement_electrolyte_loading_in_aki (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT continue daily mineral-containing multivitamin supplements alongside ACE inhibitor therapy (benazepril) once acute kidney injury or ischemic bowel injury begins, even at standard over-the-counter doses.
- **WHEN:** Patients taking routine multivitamins concurrently with ACE inhibitors (benazepril) who develop acute renal failure and gastrointestinal mucosal ischemia (ischemic colitis/peritonitis).
- **WHY:** Once GFR collapses and gut mucosal barrier integrity fails, exogenous mineral loads from daily multivitamins cannot be cleared renally while ACE inhibition blocks aldosterone-mediated potassium excretion, driving simultaneous fatal hyperkalemia and hypermagnesemia.
- **PROOF:** FAERS #10071712: Concurrent multivitamin intake with benazepril HCl, hydralazine, amlodipine, aspirin, and Prolia during ischemic colitis and acute renal failure produced dual fatal electrolyte toxicity (hyperkalemia and hypermagnesemia). ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10071712))

### `NUTR-139` — electrolyte_refeeding (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER clear a starved or chronically malnourished patient for full caloric refeeding based on normal baseline serum phosphate or potassium
- **WHEN:** When initiating oral, enteral, or parenteral nutrition after >5-10 days of starvation, anorexia, or severe weight loss
- **WHY:** Normal baseline serum electrolytes falsely mask profound total-body intracellular depletion; carbohydrate-triggered insulin surges drive phosphate, potassium, and magnesium into cells alongside sodium/water retention, precipitating fatal arrhythmias, ATP/2,3-DPG depletion, and acute heart/respiratory failure.
- **PROOF:** Mehanna et al., BMJ / PMC2654033 and ASPEN Consensus Recommendations (da Silva et al., Nutr Clin Pract 2020; PMID 32115791): intracellular phosphate, potassium, and magnesium are severely depleted during starvation while serum concentrations remain normal; refeeding drops electrolytes within 5 days, causing 34% ICU hypophosphatemia within mean 1.9 days and cardiac/respiratory arrest. ([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC2654033/))

### `NUTR-142` — herb_drug_pharmacokinetics (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER extrapolate short 3-to-4-day pharmacokinetic studies or St. John's wort tea safety to standardized extracts in transplant patients
- **WHEN:** When evaluating drug-interaction risk of St. John's wort (Hypericum perforatum) with cyclosporine or tacrolimus
- **WHY:** Hyperforin activates nuclear PXR to transcriptionally upregulate hepatic and intestinal CYP3A4 and P-glycoprotein over a 10-to-14-day lag; short trials miss the delayed >50% immunosuppressant drop that triggers irreversible allograft rejection.
- **PROOF:** Tacrolimus interaction review (PMC9611668) & Ruschitzka/Barone case (PMID 10981246): 3-4 days of 900 mg/day SJW showed no CYP3A4 effect, whereas 14 days at 600 mg/day cut tacrolimus AUC by 57.8%; 4-8 weeks of SJW caused subtherapeutic cyclosporine, kidney-pancreas rejection, and permanent return to dialysis. ([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC9611668/))

### `NUTR-146` — chemoprevention_toxicology (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER prescribe high-dose beta-carotene supplements for lung cancer chemoprevention in active smokers based on observational dietary epidemiology.
- **WHEN:** Current smoker exhibits low dietary carotenoid intake or low baseline serum beta-carotene and a preventive regimen extrapolates produce-consumption correlations to isolated beta-carotene pills.
- **WHY:** Although endogenous serum beta-carotene in the ATBC placebo arm correlated inversely with lung cancer, pharmacological 20 mg/day dosing raises serum beta-carotene >10-fold and inverts the direction of effect in smoker lung tissue, increasing both lung cancer incidence and ischemic heart disease mortality.
- **PROOF:** ATBC Study Group (NEJM, 1994; PMID 8127329; n=29,133 Finnish male smokers aged 50–69 followed 5–8 years, 876 lung cancers) found 20 mg/day beta-carotene caused an 18% higher lung cancer incidence (95% CI 3% to 36%) and 8% more total deaths, while alpha-tocopherol 50 mg/day gave no lung cancer reduction (-2%, 95% CI -14% to 12%). ([source](https://pubmed.ncbi.nlm.nih.gov/8127329/))

### `NUTR-147` — chemoprevention_toxicology (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER combine high-dose beta-carotene with preformed vitamin A (retinyl palmitate) in current/former heavy smokers or asbestos-exposed workers expecting synergistic chemoprevention.
- **WHEN:** High-risk tobacco- or asbestos-exposed patient receives combined antioxidant/retinoid capsules supported by earlier preneoplastic bronchial or buccal-smear biomarker studies.
- **WHY:** Short-term preneoplastic biomarker reversals fail to predict late-stage carcinogenesis in chronically damaged airway epithelium; supraphysiological beta-carotene plus retinyl palmitate acts as a tumor-promoting detriment rather than an antioxidant shield in smokers and asbestos workers, forcing early trial termination.
- **PROOF:** CARET trial (U.S., terminated early in Jan 1996 after ~4 years across 18,314 current [60%] and former [39%] heavy smokers plus 22% asbestos-exposed workers taking 30 mg/day beta-carotene + 25,000 IU retinyl palmitate) showed 28% more lung cancers and 17% more deaths versus placebo (Vainio, Scand J Work Environ Health, 1996). ([source](https://www.sjweh.fi/Beta-carotene-and-cancer-risk-or-protection-,238892,0,2.html))

### `NUTR-148` — exercise_electrolyte_physiology (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT instruct endurance or recreational exercisers to "drink as much as possible" or consume fluids ahead of thirst during prolonged physical activity.
- **WHEN:** Athlete in a marathon, ultramarathon, football practice, military march, short bike ride, or yoga class forces scheduled fluid intake at aid stations despite absent thirst.
- **WHY:** Exercise stress, pain, nausea, heat, IL-6 release, NSAIDs, and SSRIs drive non-osmotic arginine vasopressin (AVP) secretion that blocks renal free-water excretion despite hypo-osmolality; drinking beyond sweat and urine losses expands total body water, diluting plasma sodium <135 mmol/L and precipitating fatal hyponatremic encephalopathy.
- **PROOF:** Hew-Butler et al. (Frontiers in Medicine, Mar 2017) report EAH deaths in charity marathoners, high school football players, a Ranger trainee, and a 19-km cyclist, plus asymptomatic EAH (<135 mmol/L) in 67% of 15 ultramarathoners, 70% of 30 junior rowers, 33% of 10 rugby players, and 11% of 1,089 Ironman triathletes; Knechtle et al. (Medicina, 2019) note cerebral edema below 120 mmol/L and fatal respiratory arrest below 110–115 mmol/L. ([source](https://www.frontiersin.org/journals/medicine/articles/10.3389/fmed.2017.00021/pdf))

### `NUTR-149` — exercise_electrolyte_physiology (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume commercial sports drinks or heavy oral sodium supplementation prevent symptomatic hyponatremia in an athlete who overdrinks fluids.
- **WHEN:** Endurance competitor or athlete with prior exercise-associated hyponatremia relies on electrolyte sports drinks (~18 mmol/L Na+) or oral salt capsules while continuing high-volume fluid consumption.
- **WHY:** Commercial sports drinks remain profoundly hypotonic (~18 mmol/L Na+) compared to plasma (~135–145 mmol/L), so under non-osmotic AVP-mediated water retention, excess fluid volume still dilutes serum sodium; sweat is also hypotonic and up to one-fourth of body sodium sits in dynamic non-osmotic bone/skin/cartilage stores.
- **PROOF:** Hew-Butler et al. (Frontiers in Medicine, 2017) cite Hoffman et al.'s 161-km ultramarathon study showing EAH was unrelated to total sodium intake, plus a clinical case in which a runner with prior EAH followed a sports nutritionist's high-dose supplemental sodium regimen yet still developed symptomatic EAH when overhydrating. ([source](https://www.frontiersin.org/journals/medicine/articles/10.3389/fmed.2017.00021/pdf))

### `NUTR-152` — endurance_hydration_electrolytes (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT follow fixed aid-station hydration schedules ("drink every mile" or ahead of thirst) during marathons and ultra-endurance events lasting over 4 hours
- **WHEN:** Slower (>4 hour) marathoners or recreational endurance athletes consuming >3 L of water or hypotonic sports drinks across every mile marker and gaining body weight mid-race
- **WHY:** Prolonged exercise stimulates non-osmotic vasopressin (AVP) secretion that impairs renal free-water excretion; forcing hypotonic fluids (even commercial sports drinks, which remain hypotonic to plasma) dilutes extracellular sodium below 135 mmol/L and risks fatal cerebral edema.
- **PROOF:** Rosner (2019, Trans Am Clin Climatol Assoc, PMID 31516170) and Boston Marathon cohort data (Almond et al., 2005, NEJM, PMID 15829535, n=488) showed 13% developed EAH (<=135 mmol/L Na+; 0.6% <=120 mmol/L), driven by race weight gain (OR 4.2), >3 L intake, and >4:00h finish time (OR 7.4) regardless of sports-drink vs water composition. ([source](https://pubmed.ncbi.nlm.nih.gov/31516170/))

### `NUTR-153` — redox_adaptation_supplementation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT megadose exogenous Vitamin C (1,000 mg/day) and Vitamin E (235 mg/day) antioxidants during endurance training blocks to protect muscles from oxidative stress
- **WHEN:** Endurance training blocks where athletes take daily high-dose antioxidant supplements alongside high-intensity intervals (>90% HRmax) and steady-state runs
- **WHY:** Exercise-generated reactive oxygen species (ROS) act as mandatory upstream redox signaling triggers for MAPK1 and PGC-1alpha transcription; scavenging them with high-dose exogenous vitamins silences cellular mitochondrial biogenesis while masking the molecular deficit behind normal short-term VO2max tests.
- **PROOF:** Paulsen et al. (2014, J Physiol 11-wk double-blind RCT, n=54, PMID 24492839) found daily 1,000 mg Vitamin C + 235 mg Vitamin E blunted vastus lateralis mitochondrial biogenesis markers COX4 (-13% vs +59% placebo) and PGC-1alpha (-13% vs +19% placebo, p<=0.03) plus MAPK1 and CDC42 mRNA, even though short-term VO2max rose similarly (+8% vs +8%). ([source](https://pubmed.ncbi.nlm.nih.gov/24492839/))

### `NUTR-144` — food_drug_interactions (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER advise separating grapefruit juice consumption from oral CYP3A4-substrate medications by a few hours to avoid toxicity
- **WHEN:** When patients taking felodipine, simvastatin, lovastatin, or tacrolimus consume grapefruit at breakfast and take pills later
- **WHY:** Grapefruit furanocoumarins cause mechanism-based irreversible degradation of intestinal enterocyte CYP3A4 without triggering compensatory gene transcription, so morning juice maintains presystemic drug-exposure spikes for 24 to 72+ hours regardless of dose timing.
- **PROOF:** Lown et al., J Clin Invest 1997 (PMID 9153299) & Bailey/PMC2147024: grapefruit juice cuts small-bowel enterocyte CYP3A4 protein by 47% within 4 hours and 62% over 6 days with zero mRNA upregulation; 30% inhibition remains at 24 hours and full recovery takes 3-7 days of de novo protein synthesis. ([source](https://pubmed.ncbi.nlm.nih.gov/9153299/))

### `NUTR-151` — endurance_pharmacology_renal (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER ingest prophylactic ibuprofen or other NSAIDs during ultramarathons or prolonged endurance races to preemptively manage muscle soreness
- **WHEN:** Multi-hour endurance races or hot-weather runs where athletes experience dehydration, weight loss, and reduced splanchnic/renal perfusion while dosing NSAIDs every 4 hours
- **WHY:** Under endurance-induced hypovolemia and sympathetic renal vasoconstriction, COX-derived prostaglandins are essential to dilate the afferent glomerular arteriole; inhibiting COX with ibuprofen collapses glomerular filtration pressure and precipitates acute kidney injury.
- **PROOF:** Lipman et al. (2017, Emerg Med J multisite double-blind RCT, n=89 50-mile desert ultramarathon runners taking 400 mg ibuprofen q4h vs placebo, PMID 28679502) found 52% AKI incidence with ibuprofen vs 34% with placebo (18% difference, OR 2.1, NNH=5.5) and higher renal injury severity (14% vs 9% at 2x baseline creatinine). ([source](https://pubmed.ncbi.nlm.nih.gov/28679502/))

### `NUTR-047` — pgp_inhibitor_dabigatran_hemorrhage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER co-administer full-dose dabigatran (Pradaxa) with the P-gp inhibitor amiodarone (Cordarone) in octogenarians without dose reduction or alternative anticoagulation.
- **WHEN:** When managing atrial fibrillation in elderly patients (>= 80 years old, especially on concurrent corticosteroids like prednisone) requiring both antiarrhythmic therapy and direct oral anticoagulation.
- **WHY:** Amiodarone potently inhibits intestinal P-glycoprotein (P-gp) efflux of the prodrug dabigatran etexilate, spiking systemic dabigatran bioavailability; combined with age-related renal clearance decline and corticosteroid mucosal fragility, this precipitates catastrophic hemorrhagic shock.
- **PROOF:** FDA FAERS Fatal Interaction Report #10006214 (89-year-old patient on Cordarone [role=1], Pradaxa [role=3], Cortancyl, atenolol, bromazepam, and zolpidem suffered fatal haemorrhagic shock from drug interaction). ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10006214))

### `NUTR-048` — sulfonylurea_beta_blocker_hepatic_hypoglycemia (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER continue long-acting sulfonylureas like glibenclamide alongside non-selective beta-blockers (propranolol) and sorafenib (Nexavar) in cirrhotic or hepatocellular carcinoma patients.
- **WHEN:** When treating diabetes mellitus in older patients (>= 70 years) with hepatocellular carcinoma, portal hypertension, or deteriorating hepatorenal function receiving tyrosine kinase inhibitors and portal-pressure beta-blockade.
- **WHY:** Hepatic/renal failure and hepatorenal syndrome impair glibenclamide clearance and endogenous hepatic gluconeogenesis, while sorafenib-associated hepatic decompensation compounds insulin-secretagogue accumulation and propranolol blocks beta-2 glycogenolysis and masks adrenergic hypoglycemia warnings, causing silent, prolonged neuroglycopenia.
- **PROOF:** FDA FAERS Fatal Interaction Report #10007940 (70-year-old HCC and diabetes patient on glibenclamide [role=1], Nexavar [role=3], propranolol, ramipril, torasemide, and amlodipine developed fatal hypoglycaemia, disorientation, somnolence, hepatorenal syndrome, hepatic encephalopathy, and portal vein thrombosis). ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10007940))

### `NUTR-049` — protease_inhibitor_sorafenib_hepatotoxicity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT co-administer unadjusted sorafenib with atazanavir-based antiretroviral regimens (atazanavir plus Truvada) in patients with hepatocellular carcinoma and portal hypertension.
- **WHEN:** When treating HIV-infected patients with hepatocellular carcinoma who are maintained on protease-inhibitor ART (atazanavir) and tenofovir/emtricitabine (Truvada) alongside multi-kinase inhibitor therapy.
- **WHY:** Atazanavir inhibits CYP3A4 and UGT1A1/hepatic transporters while sorafenib is a CYP3A4/UGT1A9 substrate and UGT1A1 inhibitor, elevating systemic sorafenib exposure and compounding hepatocellular injury; VEGF-pathway inhibition concurrently impairs vascular integrity and precipitates fatal variceal bleeding.
- **PROOF:** FDA FAERS Fatal Interaction Report #10008594 (50-year-old HIV/HCC patient on Truvada [role=1], atazanavir [role=2], and sorafenib [role=2] suffered fatal drug interaction with hepatotoxicity, bleeding varicose vein, and fatigue). ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10008594))

### `NUTR-052` — doac_antiplatelet_intracranial_bleed (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER combine chronic rivaroxaban (Xarelto) with aspirin (Aspirin Cardio) in octogenarians under the assumption that co-prescribed PPI gastroprotection (pantoprazole) makes dual antithrombotic therapy safe.
- **WHEN:** When managing elderly patients (>= 80 years) with overlapping atrial fibrillation (stroke prophylaxis) and coronary artery disease, especially when adding sedating psychotropics (quetiapine, mirtazapine) that raise fall risk.
- **WHY:** Rivaroxaban blocks Factor Xa-driven fibrin clot formation while aspirin irreversibly acetylates platelet COX-1 to block aggregation, creating dual-pathway hemostatic failure; pantoprazole only buffers gastric mucosal bleeding and offers zero protection against fatal cerebral hemorrhage.
- **PROOF:** FDA FAERS Fatal Interaction Report #10013699 (80-year-old patient on Xarelto [role=1/3], Aspirin Cardio [role=3], pantoprazole, mirtazapine [Remeron], and quetiapine suffered fatal cerebral haemorrhage due to drug interaction). ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10013699))

### `NUTR-053` — aprepitant_trabectedin_cyp3a4_rhabdomyolysis (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT co-administer the NK1-antagonist antiemetic aprepitant (Emend) with the narrow-therapeutic-index alkylating agent trabectedin (Yondelis) without strict CYP3A4 interaction avoidance.
- **WHEN:** When providing chemotherapy-induced nausea and vomiting prophylaxis to soft-tissue sarcoma patients scheduled to receive trabectedin infusions.
- **WHY:** Aprepitant inhibits CYP3A4, the primary hepatic enzyme clearing trabectedin, driving supra-therapeutic trabectedin exposure that triggers acute hepatocellular necrosis, severe skeletal muscle breakdown (rhabdomyolysis), and myoglobinuric acute renal failure.
- **PROOF:** FDA FAERS Fatal Interaction Report #10013839 (37-year-old synovial sarcoma patient receiving Emend [role=3] and Yondelis [role=3] developed fatal drug interaction with abnormal hepatic function, increased liver function tests, rhabdomyolysis, and renal disorder). ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10013839))

### `NUTR-056` — simvastatin_clarithromycin_fusidic_acid_rhabdomyolysis (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER co-administer simvastatin with systemic fusidic acid or strong CYP3A4 inhibitors like clarithromycin, and NEVER omit immediate statin suspension during acute staphylococcal antibiotic therapy.
- **WHEN:** When treating staphylococcal infections with clarithromycin and/or systemic fusidic acid in older adults (>= 80 years) taking chronic CYP3A4/OATP1B1-cleared statins (simvastatin).
- **WHY:** Clarithromycin blocks CYP3A4 and P-gp/OATP1B1 while systemic fusidic acid potently inhibits hepatic OATP1B1 uptake and glucuronidation of simvastatin acid; combined with prolonged antibiotic duration, plasma statin concentrations surge, causing fulminant rhabdomyolysis, myoglobinuric acute renal failure, and fatal sepsis.
- **PROOF:** FDA FAERS Fatal Interaction Report #10022220 (87-year-old patient on simvastatin [role=1], clarithromycin [role=1], fusidic acid [role=1], and lansoprazole [role=1] suffered incorrect administration duration, drug interaction, rhabdomyolysis, acute renal failure, and fatal sepsis). ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10022220))

### `NUTR-059` — doac_cyp3a4_pgp_induction (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER co-administer the potent CYP3A4 and P-gp inducer rifampicin alongside the direct Factor Xa inhibitor rivaroxaban for anticoagulation.
- **WHEN:** When treating bacterial infections with rifampicin in patients concurrently maintained on rivaroxaban anticoagulant therapy.
- **WHY:** Rifampicin strongly induces hepatic and intestinal CYP3A4 and P-glycoprotein efflux, accelerating rivaroxaban clearance and dropping plasma anticoagulant concentrations below therapeutic thresholds, precipitating breakthrough venous thromboembolism and fatal pulmonary embolism.
- **PROOF:** FDA FAERS Fatal Interaction Report #10031531 (67-year-old female on rifampicin for staphylococcal wound infection, ciprofloxacin, and rivaroxaban who developed decreased drug levels, chest pain, dyspnoea, tachypnoea, and fatal pulmonary embolism). ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10031531))

### `NUTR-061` — trabectedin_cyp3a4_antiemetic_toxicity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER administer aprepitant (Emend) for antiemetic prophylaxis during trabectedin chemotherapy without accounting for CYP3A4 metabolic inhibition.
- **WHEN:** When prescribing aprepitant alongside palonosetron and betamethasone in patients treated with trabectedin (Yondelis).
- **WHY:** Aprepitant inhibits CYP3A4, the primary hepatic enzyme clearing trabectedin and corticosteroids, sharply elevating systemic trabectedin exposure and triggering severe multi-organ toxicity including bone marrow failure, hepatic failure, and renal failure.
- **PROOF:** FDA FAERS Fatal Interaction Report #10037184 (33-year-old female receiving Yondelis for metastatic synovial sarcoma alongside Emend, Aloxi, and Betapred who suffered bone marrow failure, hepatic failure, renal failure, and multi-agent toxicity). ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10037184))

### `NUTR-064` — thiazide_acei_ccb_electrolyte_collapse (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER combine indapamide, perindopril, and extended-release felodipine without early serial monitoring of serum sodium and potassium levels.
- **WHEN:** When initiating or maintaining triple antihypertensive therapy with indapamide (Natrilix), perindopril (Aceon), and felodipine (Felodur ER).
- **WHY:** Thiazide-like diuresis from indapamide impairs urinary free-water dilution and drives distal potassium wasting alongside ACE-inhibitor and CCB hemodynamic shifts, precipitating severe hyponatraemia (causing cerebral oedema, confusion, and grand mal convulsions) and hypokalaemia (triggering fatal cardiac arrest).
- **PROOF:** FDA FAERS Fatal Interaction Report #10041517 (63-year-old male on Aceon, Natrilix, and Felodur ER who developed hypokalaemia, hyponatraemia, confusional state, grand mal convulsion, and fatal cardiac arrest). ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10041517))

### `NUTR-065` — sulfonylurea_betablocker_cirrhosis_hypoglycemia (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER administer long-acting sulfonylureas (glibenclamide) alongside non-selective beta-blockers (propranolol), loop diuretics, and ACE inhibitors in patients with hepatic cirrhosis or hepatic cancer.
- **WHEN:** When treating type 2 diabetes and portal/cardiovascular disease in patients with hepatic cirrhosis or malignancy receiving sorafenib (Nexavar), glibenclamide, propranolol, ramipril, and torasemide.
- **WHY:** Hepatic cirrhosis impairs glibenclamide clearance and endogenous gluconeogenesis while propranolol blunts beta-2 glycogenolysis and masks adrenergic warning signs of hypoglycaemia; concurrently, torasemide plus ramipril depletes effective intravascular volume, precipitating hepatorenal syndrome, portal vein thrombosis, and hepatic encephalopathy.
- **PROOF:** FDA FAERS Fatal Interaction Report #10041523 (70-year-old male with type 2 diabetes and hepatic cancer on glibenclamide, propranolol, Nexavar, ramipril, torasemide, and amlodipine who suffered hypoglycaemia, hepatic cirrhosis, hepatorenal syndrome, hepatic encephalopathy, and portal vein thrombosis). ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10041523))

### `NUTR-066` — bupropion_metoprolol_cyp2d6_toxicity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER co-prescribe bupropion with metoprolol without reducing the beta-blocker dose to account for strong CYP2D6 inhibition and lowered seizure threshold.
- **WHEN:** When combining the antidepressant bupropion with the CYP2D6-substrate beta-blocker metoprolol, particularly in ingestion or overdose scenarios.
- **WHY:** Bupropion and its metabolites potently inhibit CYP2D6, blocking metoprolol metabolism and driving systemic beta-blocker accumulation that produces severe hypotension and somnolence, while elevated bupropion exposure lowers the cortical seizure threshold to trigger convulsions.
- **PROOF:** FDA FAERS Fatal Interaction Report #10041977 (50-year-old female exposed to metoprolol, bupropion, and fenofibrate who suffered somnolence, convulsion, hypotension, and lack of therapeutic response). ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10041977))

### `NUTR-067` — non_dhp_ccb_betablocker_cyp2d6_av_block (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER combine a non-dihydropyridine calcium channel blocker (diltiazem) with a beta-blocker (propranolol) and a CYP2D6 inhibitor (fluoxetine).
- **WHEN:** When co-administering diltiazem, propranolol, and fluoxetine in patients with cardiovascular and psychiatric polypharmacy.
- **WHY:** Fluoxetine inhibits CYP2D6 clearance of propranolol while diltiazem inhibits CYP3A4 and adds direct pharmacodynamic AV-nodal calcium-channel blockade on top of beta-adrenergic blockade, arresting sinoatrial and AV conduction to cause complete AV block, severe bradycardia, hypoxia, respiratory failure, and cardiac arrest.
- **PROOF:** FDA FAERS Fatal Interaction Report #10042301 (53-year-old male on diltiazem, propranolol, fluoxetine, olmesartan, lorazepam, and warfarin who developed complete atrioventricular block, bradycardia, hypoxia, respiratory failure, increased blood glucose, and cardiac arrest). ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10042301))

### `NUTR-068` — metformin_nsaid_aminoglycoside_renal_failure (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER co-administer systemic NSAIDs (ibuprofen) and aminoglycoside antibiotics (gentamicin) in surgical patients taking metformin and apixaban.
- **WHEN:** During postoperative hip or knee arthroplasty infection management in diabetic patients maintained on metformin and apixaban (Eliquis).
- **WHY:** NSAID constriction of renal afferent arterioles combined with direct gentamicin proximal tubular nephrotoxicity and systemic hypotension collapses glomerular filtration, causing acute renal failure, impaired creatinine clearance, and dangerous systemic retention of renally cleared metformin and apixaban.
- **PROOF:** FDA FAERS Fatal Interaction Report #10042811 (female with diabetes mellitus receiving metformin HCl, Eliquis for hip/knee arthroplasty thrombosis prophylaxis, ibuprofen, and gentamicin who developed hypotension, abnormal creatinine renal clearance, and fatal renal failure). ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10042811))

### `NUTR-071` — nsaid_lithium_renal_toxicity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER co-prescribe systemic NSAIDs such as nimesulide with lithium alongside multiple serotonergic antidepressants (venlafaxine, duloxetine, trazodone) in older adults.
- **WHEN:** Applies to older adults (age 75+) stabilized on lithium for bipolar disorder who require analgesia while concurrently taking SNRIs or serotonin modulators.
- **WHY:** Nimesulide inhibits renal prostaglandin synthesis, reducing glomerular filtration rate and increasing proximal tubular lithium reabsorption, driving acute lithium neurotoxicity (ataxia, tremor, aphasia) that compounds serotonergic/noradrenergic autonomic instability from venlafaxine, duloxetine, and trazodone into acute coronary syndrome and cardiogenic shock.
- **PROOF:** FDA FAERS Fatal Drug Interaction Report #10044894 (75-year-old patient on lithium, nimesulide/Mesulid, venlafaxine, trazodone, duloxetine/Cymbalta, and simvastatin developing aphasia, ataxia, tremor, acute coronary syndrome, and cardiogenic shock). ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10044894))

### `NUTR-073` — rivaroxaban_amiodarone_antiplatelet_hemorrhage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT co-administer rivaroxaban (Xarelto) with amiodarone and aspirin without dose adjustment or bleed-risk de-escalation in older surgical patients.
- **WHEN:** Applies to older adults (age 75+) receiving rivaroxaban for post-arthroplasty VTE prophylaxis or atrial fibrillation while taking amiodarone and antiplatelet aspirin.
- **WHY:** Amiodarone inhibits both P-glycoprotein efflux and CYP3A4 hepatic metabolism of rivaroxaban, raising systemic Factor Xa inhibitor exposure, while concurrent aspirin irreversibly blocks COX-1 platelet aggregation and injures gastric mucosa, resulting in uncontrolled haemorrhagic shock.
- **PROOF:** FDA FAERS Fatal Drug Interaction Report #10047359 (75-year-old male on Xarelto for knee arthroplasty thrombosis prophylaxis, amiodarone for atrial fibrillation, and aspirin dying from haemorrhagic shock). ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10047359))

### `NUTR-075` — sulfonylurea_betablocker_cirrhosis_hypoglycemia (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT prescribe long-acting sulfonylureas (glyburide) together with non-selective beta-blockers (propranolol) and sorafenib (Nexavar) in patients with hepatic cirrhosis and hypoalbuminemia.
- **WHEN:** Applies to type 2 diabetes patients with hepatocellular carcinoma, hepatic cirrhosis, or decreased blood albumin taking glyburide alongside beta-blockade (propranolol) and loop diuretics.
- **WHY:** Hypoalbuminemia increases the free unbound fraction of glyburide while cirrhosis impairs its hepatic clearance and depletes glycogen stores; concurrently, propranolol blocks beta-2-mediated hepatic glycogenolysis/gluconeogenesis and masks adrenergic warning signs, causing unheralded neuroglycopenic hypoglycaemia and neurological collapse.
- **PROOF:** FDA FAERS Fatal Drug Interaction Report #10049703 (70-year-old male with type 2 diabetes, hepatocellular carcinoma, hepatic cirrhosis, and decreased blood albumin on glyburide, Nexavar/sorafenib, propranolol, torasemide, and amlodipine developing severe hypoglycaemia, disorientation, and somnolence). ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10049703))

### `NUTR-076` — rifampicin_rivaroxaban_cyp3a4_pgp_induction (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on rivaroxaban for postoperative VTE prophylaxis during concomitant rifampicin therapy.
- **WHEN:** Applies to orthopedic or surgical patients (e.g., hip arthroplasty) requiring VTE anticoagulation who are concurrently treated with rifampicin for staphylococcal or wound infections.
- **WHY:** Rifampicin potently induces hepatic/intestinal CYP3A4 and P-glycoprotein efflux via PXR activation, accelerating rivaroxaban clearance and slashing systemic drug exposure below therapeutic anticoagulant levels, which precipitates breakthrough fatal pulmonary embolism.
- **PROOF:** FDA FAERS Fatal Drug Interaction Report #10052665 (67-year-old patient on rivaroxaban for hip arthroplasty thrombosis prophylaxis plus rifampicin and ciprofloxacin for staphylococcal postoperative wound infection developing subtherapeutic drug levels, decreased drug effect, and fatal pulmonary embolism). ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10052665))

### `NUTR-077` — sertraline_omeprazole_oxycodone_pregabalin_convulsion (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT combine sertraline with a CYP2C19-inhibiting proton pump inhibitor (omeprazole), oxycodone, and pregabalin without reducing serotonergic and CNS-depressant load.
- **WHEN:** Applies to patients treated with sertraline for anxiety who concurrently receive omeprazole alongside oxycodone and pregabalin.
- **WHY:** Omeprazole inhibits CYP2C19-mediated N-demethylation of sertraline, elevating sertraline plasma levels and lowering the seizure threshold while oxycodone adds serotonergic/pro-convulsant toxicity and pregabalin compounds CNS depression and emesis, culminating in convulsions, vomiting, and fatal overdose.
- **PROOF:** FDA FAERS Fatal Drug Interaction Report #10052705 (and earlier report #10050096; 37-year-old patient on sertraline HCl, omeprazole, pregabalin, and oxycodone HCl developing vomiting, convulsion, and fatal overdose). ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10052705))

### `NUTR-078` — doac_dual_antiplatelet_triple_therapy_bleed (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER maintain triple antithrombotic therapy combining rivaroxaban (Xarelto) with both aspirin (ASS) and clopidogrel without strict time-limited clinical justification and bleed mitigation.
- **WHEN:** Applies to patients with atrial fibrillation or cerebrovascular accident prophylaxis who are concurrently prescribed dual antiplatelet therapy (aspirin plus a P2Y12 inhibitor).
- **WHY:** Simultaneous Factor Xa inhibition (blocking thrombin generation and fibrin clot stabilization) alongside irreversible COX-1 and P2Y12 platelet receptor blockade disables both primary hemostasis and secondary coagulation cascades, producing catastrophic fatal haemorrhage.
- **PROOF:** FDA FAERS Fatal Drug Interaction Report #10052751 (patient on Xarelto for atrial fibrillation and cerebrovascular accident prophylaxis co-treated with ASS/aspirin and clopidogrel suffering fatal haemorrhage). ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10052751))

### `NUTR-080` — temozolomide_tmpsmx_pulmonary_toxicity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER continue sulfamethoxazole/trimethoprim prophylaxis alongside temozolomide unmonitored when acute respiratory symptoms emerge.
- **WHEN:** During concurrent temozolomide chemotherapy for glioblastoma and sulfamethoxazole/trimethoprim (TMP-SMX) prophylaxis.
- **WHY:** Both temozolomide and sulfamethoxazole/trimethoprim carry pulmonary hypersensitivity and parenchymal toxicity liabilities; their interaction can trigger acute interstitial pneumonitis and rapid fatal pulmonary toxicity rather than isolated myelosuppression.
- **PROOF:** FDA FAERS Fatal Drug Interaction Report #10058324 (20140414): 67-year-old female on temozolomide (glioblastoma, role=1) and interacting sulfamethoxazole/trimethoprim (role=3) developed fatal acute interstitial pneumonitis and pulmonary toxicity. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10058324))

### `NUTR-081` — metformin_nsaid_aminoglycoside_nephrotoxicity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT co-administer metformin with concurrent NSAIDs and aminoglycoside antibiotics during acute systemic infection.
- **WHEN:** In patients with diabetes mellitus taking metformin who develop infection and receive gentamicin plus ibuprofen or naproxen.
- **WHY:** NSAID-mediated afferent arteriolar prostaglandin blockade combined with gentamicin proximal tubular nephrotoxicity and infection-related hypotension precipitates acute renal failure; because metformin is cleared renally without hepatic metabolism, sudden GFR collapse drives systemic toxicity and fatal hemodynamic collapse.
- **PROOF:** FDA FAERS Fatal Drug Interaction Report #10058596 (20140609): female diabetic patient on metformin (role=1), ibuprofen (role=1), naproxen (role=2), gentamicin sulfate (role=1), flucloxacillin sodium (role=1), and Eliquis (role=3) suffered renal failure, decreased blood pressure, and death. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10058596))

### `NUTR-083` — rivaroxaban_omeprazole_lower_gi_bleed (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume co-prescribing omeprazole with rivaroxaban (Xarelto) eliminates serious gastrointestinal hemorrhage risk or avoids drug interaction.
- **WHEN:** Whenever rivaroxaban (Xarelto) is co-administered with omeprazole, including when PPI therapy is used for perceived GI protection.
- **WHY:** Omeprazole only suppresses gastric acid in the upper gastrointestinal tract and offers no mucosal protection against lower-tract bleeding in the colon or rectum, while concurrent Xarelto and omeprazole exposure is associated with reported drug interaction and fatal rectal haemorrhage.
- **PROOF:** FDA FAERS Fatal Drug Interaction Report #10058755 (20140404): male patient exposed to Xarelto (role=1) and interacting omeprazole (role=3) experienced fatal rectal haemorrhage attributed to drug interaction. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10058755))

### `NUTR-084` — warfarin_clarithromycin_omeprazole_inr_spike (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER add clarithromycin (Klacid) to warfarin (Coumadin) in a patient already taking omeprazole (Antra) without aggressive INR reduction or alternative antibiotic selection.
- **WHEN:** In elderly patients on chronic Coumadin (warfarin) for pulmonary embolism and Antra (omeprazole) who require pneumonia treatment.
- **WHY:** Clarithromycin strongly inhibits CYP3A4/P-gp and disrupts vitamin-K-synthesizing intestinal flora while omeprazole concurrently inhibits CYP2C19-mediated R-warfarin clearance; in nonagenarians with reduced hepatic reserve, this multi-pathway inhibition drives acute supratherapeutic INR elevation, pleural effusion, and death.
- **PROOF:** FDA FAERS Fatal Drug Interaction Report #10060414 (20140623): 93.7-year-old female (age 34229 days) taking Antra (role=1) with interacting Klacid (pneumonia, role=3) and Coumadin (pulmonary embolism, role=3) developed increased INR, pleural effusion, and fatal drug interaction. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10060414))

### `NUTR-085` — capecitabine_oxaliplatin_intestinal_ischemia (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER dismiss acute colitis or abdominal symptoms as benign chemotherapy diarrhea during combined capecitabine (Xeloda) and oxaliplatin therapy.
- **WHEN:** In colon cancer patients receiving concurrent Xeloda (capecitabine) and oxaliplatin (CAPOX/XELOX).
- **WHY:** Synergistic fluoropyrimidine mucosal injury and platinum-associated vascular/ischemic toxicity can escalate rapidly from colitis and intestinal ischaemia to full-thickness gastrointestinal perforation, translocation sepsis, and death.
- **PROOF:** FDA FAERS Fatal Drug Interaction Report #10061360 (20140423): 65-year-old male treated for colon cancer with Xeloda (role=1) and interacting oxaliplatin (role=3) developed colitis, intestinal ischaemia, gastrointestinal perforation, sepsis, and death. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10061360))

### `NUTR-086` — capox_dalteparin_paradoxical_embolism_perforation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on concurrent low-molecular-weight heparin (dalteparin/Fragmin) to prevent thromboembolic fatality during capecitabine-oxaliplatin GI toxicity.
- **WHEN:** In colon cancer patients receiving Xeloda (capecitabine) plus oxaliplatin alongside concomitant Fragmin (dalteparin).
- **WHY:** Malignancy-associated prothrombotic state plus chemotherapy-induced endothelial injury and sepsis can trigger fatal embolism even under dalteparin anticoagulation, while anticoagulation simultaneously exacerbates hemorrhagic and surgical risk once intestinal ischaemia progresses to GI perforation.
- **PROOF:** FDA FAERS Fatal Drug Interaction Report #10061360 (20140423): 65-year-old colon cancer patient on Xeloda (role=1), oxaliplatin (role=3), and concomitant Fragmin (role=2) suffered simultaneous embolism, intestinal ischaemia, gastrointestinal perforation, and fatal sepsis. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10061360))

### `NUTR-087` — triple_whammy_renal_electrolyte_collapse (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER continue an ACE inhibitor, systemic NSAID, and loop diuretic concurrently during acute diarrheal fluid loss without immediate drug hold and electrolyte/renal panel check.
- **WHEN:** Patients with congestive heart failure and osteoarthritis taking ACE inhibitors, NSAIDs, and loop diuretics who develop gastrointestinal volume depletion.
- **WHY:** Diarrhoea plus furosemide depletes intravascular volume while diclofenac constricts the afferent glomerular arteriole and perindopril dilates the efferent arteriole, collapsing glomerular filtration rate into acute renal failure; metabolic acidosis then shifts intracellular potassium extracellularly while impaired filtration causes concurrent hyperphosphataemia and lethal hyperkalaemia.
- **PROOF:** FDA FAERS #10011344 (fatal hyperkalemia bucket): patient on ACEON (perindopril) for congestive cardiac failure, DICLOFENAC for osteoarthritis, and FUROSEMIDE developed Diarrhoea, Renal failure acute, Acidosis, Hyperphosphataemia, Hyperkalaemia, and Cerebrovascular disorder. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10011344))

### `NUTR-088` — arb_thiazide_ischemic_hyperkalemia (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume the hydrochlorothiazide component in a fixed-dose ARB-thiazide pill prevents fatal hyperkalemia during acute coronary ischemia.
- **WHEN:** Hypertensive patients maintained on fixed-dose olmesartan-hydrochlorothiazide who experience acute myocardial ischemia or hypoperfusion.
- **WHY:** Thiazide-induced volume contraction lowers distal nephron sodium and fluid delivery needed for potassium excretion while olmesartan blocks aldosterone-driven potassium secretion; when acute myocardial infarction releases intracellular potassium and impairs cardiac output, the kidney cannot clear the surge, precipitating diastolic cardioplegia and sudden cardiac death.
- **PROOF:** FDA FAERS #10015694: patient treated with OLMESARTAN-HCTZ for hypertension suffered Acute myocardial infarction, Hyperkalaemia, Cardioplegia, and Sudden cardiac death. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10015694))

### `NUTR-093` — peritoneal_dialysis_peritonitis_hyperkalemia (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER maintain standard peritoneal dialysis dextrose exchanges as sufficient potassium clearance once peritonitis develops without switching to urgent potassium-lowering and renal-replacement escalation.
- **WHEN:** End-stage kidney disease patients maintained on Dianeal PD-2 1.5%/2.5% dextrose peritoneal dialysis who develop acute infectious peritonitis.
- **WHY:** Peritoneal membrane inflammation rapidly collapses osmotic ultrafiltration and diffusive peritoneal solute clearance while septic inflammation accelerates tissue catabolism and cellular potassium release, causing unbuffered serum potassium accumulation that progresses to hyperkalemic flaccid paralysis and cardiac arrest.
- **PROOF:** FDA FAERS #10041897: patient on DIANEAL PD-2 peritoneal dialysis solutions (1.5% and 2.5% dextrose) developed Peritonitis, Hyperkalaemia, Paralysis, and Cardiac arrest. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10041897))

### `NUTR-094` — beta_blocker_ckd_sepsis_hyperkalemia (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER continue beta-blocker therapy unadjusted during sepsis and acute respiratory failure in patients taking alfacalcidol for secondary hyperparathyroidism.
- **WHEN:** Immunosuppressed patients with chronic kidney disease (evidenced by alfacalcidol for secondary hyperparathyroidism) receiving metoprolol who develop sepsis and acute respiratory failure.
- **WHY:** Acute respiratory failure induces hypercapnic acidosis that drives potassium out of cells, while metoprolol blunts beta-2 mediated cellular potassium re-uptake and underlying CKD limits renal potassium excretion; sepsis-induced hypoperfusion completes the cascade to fatal hyperkalaemia and cardio-respiratory arrest.
- **PROOF:** FDA FAERS #10038903: patient on ALFACALCIDOL (secondary hyperparathyroidism), METOPROLOL, NIFEDIPINE, REMICADE, and ISONIAZID developed Sepsis, Acute respiratory failure, Pleural effusion, Hyperkalaemia, and Cardio-respiratory arrest. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10038903))

### `NUTR-096` — trimethoprim_enac_urosepsis_aki_wall (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER prescribe trimethoprim without renal function and electrolyte monitoring in patients with urosepsis, acute kidney injury, or concurrent gastrointestinal bleeding.
- **WHEN:** Patients treated with trimethoprim for urinary infection who have or develop acute kidney injury, urosepsis, or aspirin-associated GI hemorrhage.
- **WHY:** Trimethoprim blocks epithelial sodium channels (ENaC) in the renal collecting duct in an amiloride-like manner to impair potassium excretion; when urosepsis and acute renal failure collapse filtration while GI haemorrhage adds an endogenous potassium load from digested blood, lethal cardiorespiratory arrest follows.
- **PROOF:** FDA FAERS #10026533 (from fatal hyperkalemia cohort): patient taking TRIMETHOPRIM, ASPIRIN, TECFIDERA, NEURONTIN, and FERROUS SULFATE developed Urosepsis, Renal failure acute, Gastrointestinal haemorrhage, Respiratory failure, Pulmonary embolism, and Cardio-respiratory arrest. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10026533))

### `NUTR-097` — dual_raas_warfarin_gi_hemorrhage_wall (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER co-administer ramipril, spironolactone, and warfarin without tight INR and GI-bleed surveillance, because upper GI hemorrhage catastrophically destabilizes dual-RAAS heart failure therapy.
- **WHEN:** Heart failure and atrial fibrillation patients maintained on both ramipril and spironolactone alongside warfarin anticoagulation.
- **WHY:** Supratherapeutic warfarin (elevated INR) triggers acute haematemesis, delivering both hypovolemic prerenal hypoperfusion and a massive intraluminal potassium load from digested erythrocytes while ramipril and spironolactone prevent compensatory aldosterone-mediated renal potassium clearance, precipitating decompensated cardiac failure.
- **PROOF:** FDA FAERS #10014722 (from fatal hyperkalemia cohort): patient on RAMIPRIL, SPIRON (spironolactone), and repeated MAREVAN (warfarin) doses developed International normalised ratio increased, Haematemesis, Abdominal pain upper, Cardiac failure, and Infection. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10014722))

### `NUTR-101` — heparin_nsaid_aldosterone_collapse (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER co-administer systemic heparin with diclofenac and dexamethasone in patients developing sepsis, coagulopathy, or metabolic acidosis.
- **WHEN:** Patients abusing or dependent on parenteral/off-label heparin, diclofenac, dexamethasone, and tramadol who present with systemic infection, coagulopathy, or acidemia.
- **WHY:** Heparin directly inhibits adrenal zona glomerulosa aldosterone synthase (inducing hypoaldosteronism), diclofenac suppresses prostaglandin-driven renin release and renal blood flow, and septic metabolic acidosis plus steroid-induced tissue catabolism force intracellular potassium into the bloodstream—producing lethal hyperkalemia alongside coagulopathy.
- **PROOF:** FDA FAERS Safety Report #10049840 (2014-04-01): combined heparin (drug abuse), dexamethasone, diclofenac, and tramadol exposure culminated in sepsis, metabolic acidosis, coagulopathy, and fatal hyperkalaemia. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10049840))

### `NUTR-102` — diuretic_diarrhea_paradoxical_hyperkalemia (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume loop diuretic therapy (furosemide/Lasix) combined with active diarrhea protects against fatal hyperkalemia during acute infection or fluid overload.
- **WHEN:** Fluid-overloaded cardiopulmonary patients maintained on furosemide, inhaled bronchodilators/steroids, and aluminum hydroxide who develop diarrhea and pneumonia requiring carbapenem therapy.
- **WHY:** Diarrheal fluid loss superimposed on loop-diuretic natriuresis induces prerenal hypoperfusion and reduces distal tubular flow needed for potassium secretion, while pneumonia-driven catabolism and acidosis shift potassium extracellularly—precipitating paradoxical hyperkalemia, new left bundle branch block, and atrial fibrillation.
- **PROOF:** FDA FAERS Safety Report #10053711 (2014-07-22): patient receiving Lasix for fluid overload alongside Merrem, aluminum hydroxide, fentanyl, tiotropium, and Advair HFA developed diarrhoea, pneumonia, anaemia, left bundle branch block, atrial fibrillation, and fatal hyperkalaemia. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10053711))

### `NUTR-104` — oncology_cachexia_acidosis_hyperkalemia (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER leave progressive failure to thrive during EGFR inhibitor therapy (erlotinib/Tarceva) unmonitored for mixed acidosis and hyperkalemic arrhythmia.
- **WHEN:** Patients with progressive malignant lung neoplasm on erlotinib developing severe nutritional decline (failure to thrive) and worsening respiratory compromise.
- **WHY:** Severe cachexia and lean-mass catabolism combined with erlotinib-associated nutritional/GI depletion and neoplastic respiratory failure generate uncompensated metabolic and respiratory acidosis; extracellular proton buffering forces potassium efflux from skeletal muscle and triggers fatal hyperkalemic ventricular tachycardia.
- **PROOF:** FDA FAERS Safety Report #10061957 (2014-06-16): lung cancer patient treated with Tarceva developed failure to thrive, malignant neoplasm progression, respiratory failure, metabolic acidosis, hyperkalaemia, and fatal ventricular tachycardia. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10061957))

### `NUTR-106` — diabetic_biliary_drainage_hyperkalemia (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER maintain routine sitagliptin (Januvia) diabetes therapy without intensive renal and electrolyte surveillance after bile duct T-tube insertion or pancreatic malignancy diagnosis.
- **WHEN:** Type 2 diabetes patients with systemic atherosclerosis (aortic arteriosclerosis) undergoing external biliary T-tube drainage or diagnosed with metastatic pancreatic carcinoma.
- **WHY:** External bile loss via a T-tube causes volume and bicarbonate depletion that triggers prerenal hypoperfusion and metabolic acidosis on top of diabetic hyporeninemic hypoaldosteronism; declining GFR impairs renal clearance of sitagliptin while tumor catabolism accelerates extracellular potassium rise into fatal hyperkalemia.
- **PROOF:** FDA FAERS Safety Report #10064475 (2014-06-25): type 2 diabetes patient on Januvia with metastatic pancreatic carcinoma, bile duct T-tube insertion, and aortic arteriosclerosis developed fatal hyperkalaemia. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10064475))

### `NUTR-107` — myeloma_steroid_hypermagnesemia_hyperkalemia (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat dexamethasone-induced hyperglycemia in plasma cell myeloma without simultaneously tracking serum magnesium and potassium for combined tubular retention.
- **WHEN:** Patients with plasma cell myeloma receiving pomalidomide (Pomalyst) plus dexamethasone who develop acute hyperglycemia, delirium, or declining renal function.
- **WHY:** Myeloma-associated renal tubular injury impairs excretion of both divalent magnesium and monovalent potassium, while dexamethasone drives severe hyperglycemia, osmotic volume contraction, and catabolism; concurrent hypermagnesemia and hyperkalemia synergistically depress cardiac conduction and worsen encephalopathy (delirium) before arrest.
- **PROOF:** FDA FAERS Safety Report #10065037 (2014-04-08): plasma cell myeloma patient receiving Pomalyst, dexamethasone, aspirin, amlodipine, Cardura, and Xanax developed hyperglycaemia, hypermagnesaemia, delirium, and death. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10065037))

### `NUTR-108` — aortic_stenosis_dual_vasodilator_collapse (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER combine dihydropyridine calcium channel blockers (amlodipine) with alpha-1 blockers (doxazosin/Cardura) in patients with fixed-output aortic stenosis.
- **WHEN:** Patients with documented aortic stenosis (or intracardiac outflow obstruction) and multimorbid polypharmacy concurrently prescribed amlodipine, doxazosin, and benzodiazepines.
- **WHY:** Fixed mechanical outflow obstruction in aortic stenosis prevents stroke volume from rising when systemic vascular resistance falls; dual arterial and venous vasodilation from amlodipine plus doxazosin collapses diastolic coronary and renal perfusion pressure, precipitating cerebral hypoperfusion (delirium), acute renal electrolyte retention, and death.
- **PROOF:** FDA FAERS Safety Report #10065037 (2014-04-08): patient with aortic stenosis and cardiac myxoma taking amlodipine and Cardura (doxazosin) alongside Xanax and myeloma therapy suffered delirium, hypermagnesaemia, and fatal outcome. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10065037))

### `NUTR-110` — incretin_biliary_dysmotility_stenting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT continue dual incretin therapy (sitagliptin plus exenatide) when a diabetic patient develops unexplained malnutrition, hyponatremia, or biliary obstruction.
- **WHEN:** Type 2 diabetes patients on GLP-1 receptor agonist and/or DPP-4 inhibitor regimens exhibiting progressive weight/nutritional loss or requiring biliary intervention.
- **WHY:** Excessive incretin signaling suppresses gallbladder contractility and cholecystokinin-driven biliary flow while aggravating nausea and fluid/electrolyte depletion; continuing therapy into biliary obstruction and stenting compounds catabolic malnutrition, hyponatremia, and cardiac decompensation.
- **PROOF:** FDA FAERS Safety Report #10065078 (2015-08-21): concurrent Januvia and Byetta use in a type 2 diabetes patient culminated in bile duct stent insertion alongside malnutrition, hyponatraemia, cardiac disorder, and death. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10065078))

### `NUTR-114` — atherosclerotic_vasodilator_mesenteric_ischemia (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER stack an ACE inhibitor (benazepril), a dihydropyridine calcium-channel blocker (amlodipine), and a direct arterial vasodilator (hydralazine) in patients with severe aortic arteriosclerosis without safeguarding mesenteric and renal perfusion pressure.
- **WHEN:** Older or osteoporotic patients with advanced aortic arteriosclerosis maintained on multi-class vasodilator therapy combining benazepril, amlodipine, and hydralazine.
- **WHY:** Rigid atherosclerotic aortic and splanchnic vessels require adequate mean arterial pressure for end-organ perfusion; triple arteriolar/RAAS vasodilation drops perfusion below critical mesenteric and renal thresholds, inducing ischemic colitis, peritonitis, and acute renal failure with severe electrolyte retention.
- **PROOF:** FAERS #10071712: Concomitant benazepril HCl, amlodipine, hydralazine HCl, aspirin, denosumab (Prolia), and a multivitamin in a patient with aortic arteriosclerosis led to ischemic colitis, peritonitis, acute renal failure, hyperkalemia, and hypermagnesemia. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10071712))

### `NUTR-116` — antiandrogen_spironolactone_electrolyte_toxicity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT escalate or permit unmonitored supratherapeutic dosing of spironolactone in estradiol-based feminizing hormone regimens without strict prescription limits and serial serum potassium surveillance.
- **WHEN:** Off-label or high-dose spironolactone co-administered with estradiol for acquired feminization, particularly when adherence or dosing exceeds monitored clinical thresholds (drug abuse).
- **WHY:** Excessive spironolactone saturates mineralocorticoid receptors in renal cortical collecting ducts, abolishing ENaC sodium reabsorption and the lumen-negative voltage gradient required for ROMK potassium secretion, causing silent hyperkalemia that degenerates into ventricular tachycardia, arrest, and brain death.
- **PROOF:** FAERS #10075869: Spironolactone and estradiol used for acquired feminization in a context of drug abuse caused gynecomastia, severe hyperkalemia, ventricular tachycardia, cardiac arrest, and brain death. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10075869))

### `NUTR-118` — sepsis_acidosis_multidrug_hyperkalemia (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT combine systemic diclofenac, dexamethasone, and heparin in patients with active or evolving sepsis without aggressive lactate, acid-base, and serum potassium monitoring.
- **WHEN:** Patients experiencing systemic infection or sepsis treated concurrently with an NSAID (diclofenac), corticosteroid (dexamethasone), anticoagulant (heparin), and tramadol.
- **WHY:** Dexamethasone masks early inflammatory signs while sepsis triggers lactic and metabolic acidosis that shifts intracellular potassium outward; simultaneously, diclofenac impairs renal perfusion and heparin suppresses adrenal aldosterone synthesis, driving fatal hyperkalemia and cardiac arrest.
- **PROOF:** FAERS #10085941: Co-administration of diclofenac, dexamethasone, heparin, tramadol, and pheniramine culminated in sepsis, thrombocytopenia, metabolic acidosis, lactic acidosis, hyperkalemia, and fatal cardiac arrest. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10085941))

### `NUTR-119` — myeloma_gi_obstruction_arb_aki (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER continue ARB-thiazide combination antihypertensives (azilsartan/chlorthalidone, Edarbyclor) during acute gastrointestinal obstruction in multiple myeloma patients on active immunomodulatory/proteasome therapy.
- **WHEN:** Plasma cell myeloma patients receiving lenalidomide, bortezomib, and dexamethasone who develop mechanical or functional gastrointestinal obstruction while taking Edarbyclor, amlodipine, and clonidine.
- **WHY:** Gastrointestinal obstruction sequesters intravascular volume into the gut lumen, while myeloma paraproteinemia and anti-myeloma cytotoxicity stress renal tubules; ongoing azilsartan blockade prevents compensatory efferent arteriolar constriction, precipitating acute renal failure, hyperkalemia, and arrest.
- **PROOF:** FAERS #10090492: Edarbyclor, amlodipine, and clonidine continued alongside Revlimid (lenalidomide), bortezomib, and Decadron (dexamethasone) in plasma cell myeloma with gastrointestinal obstruction led to acute renal failure, hyperkalemia, and cardiac arrest. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10090492))

### `NUTR-120` — vegfr_tki_nephrotic_fluid_shift (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT continue VEGFR tyrosine kinase inhibitor therapy (axitinib) once nephrotic-range proteinuria, peripheral edema, or pleural effusion appears without urgent renal-function and potassium reassessment.
- **WHEN:** Renal cell carcinoma patients receiving axitinib who develop new-onset proteinuria, peripheral edema, or pleural effusion with dyspnea.
- **WHY:** VEGFR blockade disrupts glomerular endothelial and podocyte integrity, triggering nephrotic proteinuria and hypoalbuminemic third-spacing into peripheral tissues and pleural cavities; contracted effective arterial volume starves renal distal potassium excretion, culminating in hyperkalemia.
- **PROOF:** FAERS #10102117: Monotherapy with axitinib for renal cell carcinoma resulted in nephrotic syndrome, proteinuria, peripheral edema, pleural effusion, dyspnea, and fatal hyperkalemia. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10102117))

### `NUTR-121` — immunosuppression_ebv_lymphoproliferative_hyperkalemia (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER stack overlapping cytotoxic and B/T-cell-depleting immunosuppressants (methotrexate, azathioprine, cyclophosphamide, and rituximab) in autoimmune disease without EBV viral-load surveillance and tumor-lysis potassium prophylaxis.
- **WHEN:** Autoimmune patients (such as Sjogren's syndrome) exposed to cumulative multi-agent immunosuppression combining methotrexate, azathioprine, cyclophosphamide, and rituximab.
- **WHY:** Deep multi-pathway immune ablation destroys T-cell surveillance over latent Epstein-Barr virus, unleashing aggressive EBV-driven B-cell lymphomas (MALT and DLBCL) and multi-organ failure; rapid malignant cell turnover and renal shutdown release lethal intracellular potassium causing cardiac arrest.
- **PROOF:** FAERS #10102749: Stacked methotrexate, azathioprine, cyclophosphamide, rituximab, and immunoglobulins for Sjogren's syndrome resulted in Epstein-Barr virus infection, extranodal MALT lymphoma, diffuse large B-cell lymphoma, multi-organ failure, hyperkalemia, and cardiac arrest. ([source](https://api.fda.gov/drug/event.json?search=safetyreportid:10102749))

### `NUTR-122` — nutrigenomics_personalized_diets (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT pay for or prescribe commercial DNA-SNP and metabolome-clustered personalized nutrition plans expecting superior fat loss or cardiometabolic biomarker improvements over standard high-fiber healthy diet advice.
- **WHEN:** When evaluating saliva/blood metabolomic and genetic testing platforms marketed for individualized fat loss or metabolic health optimization.
- **WHY:** Despite clustering across oxidative stress, inflammation, carb/lipid metabolism, and microbiota metabolites and doubling fiber intake, the personalized group showed no advantage in body weight, visceral adipose tissue, blood pressure, lipids, HOMA-IR, inflammatory cytokines (CRP, TNF-alpha, IL-6), adipokines, or liver/renal markers—even when each cluster was analyzed separately.
- **PROOF:** Dr. Layne Norton (Biolayne) breakdown of the 10-week double-blind PREVENTOMICS RCT (n=100 adults, 12 of 21 weekly meals provided, 5 SNP/metabolite clusters vs. general plant-based healthy diet control), where both groups lost ~2 kg and improved biomarkers with zero between-group or per-cluster advantage. ([source](https://www.youtube.com/watch?v=-sARgu_EoGU))

### `NUTR-125` — energy_balance_and_fat_loss (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER delay or bypass establishing a calorie deficit under the premise of 'fixing inflammation, oxidative stress, or gut microbiota first' before fat loss can occur.
- **WHEN:** When coaching fat-loss or metabolic-health clients who claim a calorie deficit does not work for them due to inflammation, oxidation, or gut dysbiosis.
- **WHY:** Energy deficit combined with adequate protein and high fiber drives weight loss and downstream improvements in inflammatory markers (oxLDL, CRP, TNF-alpha, IL-6) and insulin sensitivity directly; postponing energy control to chase unvalidated pre-deficit 'fixes' stalls fat loss and wastes client resources.
- **PROOF:** Dr. Layne Norton (Biolayne) critique of inflammation/microbiota-first claims alongside PREVENTOMICS trial results showing ~2 kg fat loss and simultaneous inflammatory/metabolic biomarker improvements across both control and stratified groups. ([source](https://www.youtube.com/watch?v=-sARgu_EoGU))

### `NUTR-133` — supplement_hepatotoxicity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER extrapolate culinary turmeric safety to commercial turmeric supplements co-formulated with black-pepper piperine
- **WHEN:** When evaluating or formulating oral curcumin/turmeric supplements containing absorption enhancers such as piperine
- **WHY:** Unenhanced oral curcumin is poorly absorbed and generally safe up to 6 g/day, but adding just 20 mg of piperine inhibits glucuronidation and increases systemic bioavailability 20-fold, converting a benign spice into an immune-mediated hepatotoxin capable of fatal acute liver failure.
- **PROOF:** U.S. DILIN 10-case turmeric DILI series (Halegoua-DeMarzio et al., Am J Med 2023; PMC9892270): 5/10 hospitalized, 1 died of acute liver failure, 3/7 tested products contained piperine; cites Shoba showing 20 mg piperine boosts curcumin serum bioavailability 20-fold vs unenhanced 6 g/day oral safety. ([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC9892270/))

### `NUTR-134` — supplement_hepatotoxicity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume green tea extract or turmeric hepatotoxicity is purely dose-dependent and safe at standard label doses
- **WHEN:** When assessing acute hepatocellular injury risk from green tea extract (EGCG) or bioavailable turmeric supplements
- **WHY:** Both unrelated botanicals trigger idiosyncratic, T-cell-mediated hepatocellular injury strongly restricted to carriers of the HLA-B*35:01 allele, causing severe hepatitis (35% severe, 8% liver transplant in GTE) at ordinary supplement doses rather than following predictable dose-response curves.
- **PROOF:** U.S. DILIN cohort of 1,414 patients (Hoofnagle et al., Hepatology 2021; PMID 32892374) found HLA-B*35:01 in 72% (95% CI 58-87%) of 40 green tea DILI cases vs 11% controls; DILIN turmeric series (PMC9892270) found HLA-B*35:01 in 7/10 cases (allele freq 0.450 vs 0.056-0.069 controls). ([source](https://pubmed.ncbi.nlm.nih.gov/32892374/))

### `NUTR-143` — fat_soluble_vitamin_toxicity (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rule out hypervitaminosis A cirrhosis on the basis of moderate daily doses or absence of supplement suspicion at initial intake interview
- **WHEN:** When investigating unexplained cryptogenic cirrhosis, perisinusoidal fibrosis, or non-cirrhotic portal hypertension
- **WHY:** Preformed retinol accumulates slowly in hepatic stellate (Ito) cells over years, activating fibrogenesis and portal hypertension at chronically ingested 25,000 IU/day doses while remaining clinically unsuspected in two-thirds of patients without biopsy fluorescence.
- **PROOF:** Geubel et al., Gastroenterology 1991 (PMID 2019375): among 41 consecutive vitamin A hepatotoxicity cases (17 cirrhosis, 5 non-cirrhotic portal hypertension, 6 liver-related deaths), cause was suspected at initial interview in only 13 (32%), and cirrhosis occurred down to 25,000 IU/day for 6 years. ([source](https://pubmed.ncbi.nlm.nih.gov/2019375/))

## Tier A — Empirical Failure Modes & Postmortems (11)

### `NUTR-132` — longevity_epidemiology_interpretation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT cite single-site primate caloric-restriction longevity trials as unconditional proof without accounting for site and control-diet confounders.
- **WHEN:** When interpreting decades-long non-human primate caloric restriction studies to justify human lifespan-extension protocols.
- **WHY:** Even with 20+ years of caged intake control in rhesus monkeys—an experiment impossible to replicate easily—differences between the Wisconsin and Bethesda (NIA) study protocols produced seemingly contradictory answers on whether caloric restriction extends life unless the underlying study design nuances are properly dissected.
- **PROOF:** Peter Attia MD critique of the 20+ year NIA (Bethesda, Maryland) vs. Wisconsin rhesus monkey caloric restriction studies from the late 1980s. ([source](https://www.youtube.com/watch?v=lImvn5_Bzpg))

### `NUTR-124` — nutrigenomics_clinical_translation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT extrapolate isolated genetic single-nucleotide polymorphisms (SNPs) or blood/saliva metabolite snapshots into rigid macronutrient prescriptions.
- **WHEN:** When interpreting consumer genetic polymorphism reports or metabolomic panels to dictate exact carbohydrate, fat, or micronutrient ratios.
- **WHY:** While labs can sequence SNPs and measure biofluid metabolites accurately, nutrition science does not yet understand the full downstream metabolic effects of each polymorphism or how they interact dynamically with dietary manipulations, causing algorithm-matched diets to perform no better than generic guidance.
- **PROOF:** Dr. Layne Norton (Biolayne) on why commercial DNA/metabolome diet companies fail clinical validation despite sequencing real SNPs and quantifying biofluid metabolites. ([source](https://www.youtube.com/watch?v=-sARgu_EoGU))

### `NUTR-126` — macronutrient_programming (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT force an arbitrary fixed carbohydrate-to-fat ratio onto a general fat-loss client when a different split is far more sustainable for them.
- **WHEN:** When setting daily macronutrient targets for clients pursuing fat loss and metabolic health outside rare extreme physiological outliers.
- **WHY:** Because fat loss and metabolic improvement depend primarily on maintaining a calorie deficit alongside high protein and fiber, rigidly enforcing an unsustainable carb-to-fat split causes adherence collapse without providing superior body-composition or biomarker outcomes.
- **PROOF:** Dr. Layne Norton (Biolayne) clinical guidance on macronutrient allocation once a calorie deficit, higher protein intake, and ample dietary fiber are established. ([source](https://www.youtube.com/watch?v=-sARgu_EoGU))

### `NUTR-129` — insulin_resistance_intervention (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT default to straight calorie counting or fat restriction as the first-line intake-reduction tool in patients with profound insulin resistance.
- **WHEN:** When attempting to create a necessary caloric deficit in a clinical patient presenting with profound insulin resistance.
- **WHY:** While a caloric deficit is still required to restore energy balance, Attia observes that profoundly insulin-resistant patients tend to respond worse to straight caloric restriction or fat restriction and achieve better total-intake reduction when using carbohydrate restriction as the primary lever.
- **PROOF:** Peter Attia MD clinical observation contrasting carbohydrate restriction against straight caloric restriction or fat restriction in profoundly insulin-resistant patients. ([source](https://www.youtube.com/watch?v=lImvn5_Bzpg))

### `NUTR-136` — supplement_hepatotoxicity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER equate traditional Pacific aqueous kava infusions with Western commercial acetone or ethanol kava extracts
- **WHEN:** When evaluating safety of commercial kava (Piper methysticum) dietary supplements using traditional ethnobotanical history
- **WHY:** Organic-solvent extraction concentrates lipophilic kavalactones and flavokawains while stripping co-extracted glutathione that neutralizes reactive o-quinone metabolites, and western products contaminated with stem/leaf pipermethystine or used by CYP2D6 poor metabolizers precipitate acute hepatic necrosis requiring transplantation.
- **PROOF:** Pantano et al., Molecules 2016 (PMC4849036): aqueous preparations maintain a ~1:1 glutathione-to-kavalactone protective ratio, whereas organic-solvent extracts are GSH-depleted and concentrate flavokawain B/kavalactones; leaf-alkaloid pipermethystine (100 uM) caused 90% HepG2 loss in 24h, and Caucasian CYP2D6 poor-metabolizer prevalence is 12-21% vs 1% in Pacific Islanders. ([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC4849036/))

### `NUTR-141` — electrolyte_refeeding (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER use ASPEN's 10% relative electrolyte-drop threshold alone as a diagnostic trigger for lethal refeeding syndrome without clinical stratification
- **WHEN:** When designing automated EMR refeeding-syndrome alerts or interpreting relative electrolyte-decline criteria in enterally fed adults
- **WHY:** Relative percentage drops as small as 10% occur in 90% of routine enteral-feeding hospitalizations due to lab draw timing and regression from high-normal baselines, causing severe alert fatigue while failing to isolate organ dysfunction or mortality risk.
- **PROOF:** Retrospective cohort of 3,854 enterally fed adults (PMC9464262): 90% (3,480/3,854) met the >=10% ASPEN mild RFS threshold and had lower 30-day mortality than non-RFS patients (18% vs 24%, p<0.01); high pre-feeding serum phosphorus paradoxically yielded >6-fold higher odds of >=50% relative drop. ([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC9464262/))

### `NUTR-150` — anticoagulation_nutrition (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume a warfarin patient who avoids dark green leafy vegetables has minimal or constant dietary vitamin K intake.
- **WHEN:** Warfarin-treated patient demonstrates unexplained subtherapeutic INR or apparent dietary warfarin resistance while consistently reporting zero consumption of spinach, kale, or broccoli.
- **WHY:** Dark green vegetables are not consumed daily in many Western diets, yet significant phylloquinone enters unnoticed through plant oils used in baking, margarines, and salad dressings—delivering erratic vitamin K loads that antagonize warfarin despite strict leafy-green avoidance.
- **PROOF:** Booth & Centurelli (Nutr Rev, 1999; PMID 10568341) showed via food-composition analysis that phylloquinone-rich plant oils and prepared foods made with them (baked goods, margarines, salad dressings) are major unrecognized contributors to dietary warfarin resistance in U.S. diets. ([source](https://pubmed.ncbi.nlm.nih.gov/10568341/))

### `NUTR-135` — herb_drug_pharmacokinetics (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow heavy culinary turmeric dosing in transplant recipients stabilized on CYP3A4/P-gp-cleared calcineurin inhibitors
- **WHEN:** When managing solid-organ transplant recipients on tacrolimus who use whole spices rather than commercial supplement pills
- **WHY:** Even without piperine pills, high culinary turmeric intake inhibits intestinal CYP3A4 and P-glycoprotein first-pass clearance, multiplying systemic tacrolimus exposure three-fold and precipitating acute calcineurin-inhibitor nephrotoxicity.
- **PROOF:** Review of tacrolimus interactions (PMC9611668) citing Nayeri et al.: a transplant patient adding >15 spoons/day of culinary turmeric to meals developed a 3-fold surge in blood tacrolimus concentrations and acute calcineurin-inhibitor nephrotoxicity. ([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC9611668/))

### `NUTR-137` — supplement_hepatotoxicity (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER co-administer acetaminophen (paracetamol) with kava extracts in patients with marginal hepatic glutathione reserves
- **WHEN:** When patients consuming kava-containing anxiolytic supplements take over-the-counter analgesics
- **WHY:** Reactive kavalactone electrophiles (such as 11,12-dihydroxykavain-o-quinone) consume hepatic glutathione via the same detoxification pathway as acetaminophen's NAPQI metabolite, producing synergistic 100% hepatocyte collapse and mitochondrial failure.
- **PROOF:** Yang et al. cited in Pantano et al. (PMC4849036): in rat primary hepatocytes, kava alone reduced viability by 30% and acetaminophen alone by 50%, whereas co-treatment produced 100% cell vitality loss with synergistic GSH depletion, mitochondrial membrane collapse, and elevated ROS. ([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC4849036/))

### `NUTR-140` — electrolyte_refeeding (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER attempt to correct refeeding hypokalemia with potassium repletion alone without concurrent magnesium replacement
- **WHEN:** When managing refractory hypokalemia and cardiac arrhythmia risk during refeeding syndrome resuscitation
- **WHY:** Intracellular magnesium deficiency impairs Na-K-ATPase pump activity and promotes renal potassium wasting, making isolated potassium infusions biochemically futile and leaving myocardial membrane potentials unstable.
- **PROOF:** Mehanna et al. (PMC2654033): magnesium is an obligate cofactor for Na-K-ATPase and intracellular potassium retention; replacing potassium alone fails to correct serum potassium deficits until concurrent hypomagnesemia is corrected. ([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC2654033/))

### `NUTR-145` — food_drug_interactions (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER restrict transplant patients exclusively from grapefruit while permitting pomelo, heavy clementine intake, or pomegranate concentrates
- **WHEN:** When drafting dietary restriction lists for transplant recipients receiving oral tacrolimus
- **WHY:** Related citrus species (pomelo) contain identical 6',7'-dihydroxybergamottin furanocoumarins, while furanocoumarin-free clementines and quercetin-rich pomegranate concentrates independently inhibit intestinal CYP3A4 enough to double tacrolimus levels.
- **PROOF:** PMC9611668: 100 g of pomelo eaten the previous day elevated tacrolimus via 6',7'-DHB; >1 kg/day of furanocoumarin-free clementines caused de-challenge/re-challenge-verified tacrolimus elevation; and 1-2 pomegranate-concentrate popsicles/day doubled blood tacrolimus concentrations. ([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC9611668/))

## Tier B — Behavioral, Cognitive & Social Mechanics (2)

### `NUTR-123` — dietary_adherence_psychology (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume proprietary biomarker- or gene-guided diet algorithms are psychologically benign or improve dietary adherence over generic healthy eating guidance.
- **WHEN:** When assigning clients or patients to highly prescriptive algorithm-generated personalized nutrition plans instead of simple whole-food guidelines.
- **WHY:** In the PREVENTOMICS trial, the sole statistically significant difference across all measured endpoints was higher dietary disinhibition—the inclination to overeat or binge eat in response to dieting—undermining behavioral adherence without delivering any physiological benefit.
- **PROOF:** Dr. Layne Norton (Biolayne) on the PREVENTOMICS 10-week RCT outcome showing that across dozens of anthropometric and blood biomarkers, the only statistically significant difference was a slightly higher dietary disinhibition score in the personalized group. ([source](https://www.youtube.com/watch?v=-sARgu_EoGU))

### `NUTR-138` — herb_drug_pharmacokinetics (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely solely on prescription dose reduction when supratherapeutic CYP-substrate toxicity co-occurs with mild LFT elevation in a kratom user
- **WHEN:** When a patient on tricyclic antidepressants or other CYP-cleared drugs presents with supratherapeutic levels and cholestatic/mixed enzymes
- **WHY:** Kratom simultaneously inflicts direct herb-induced liver injury and inhibits hepatic CYP enzymes, so titrating down the prescription drug neither resolves the ongoing hepatocellular/cholestatic injury nor eliminates variable alkaloid inhibition without complete kratom cessation.
- **PROOF:** 2026 Cureus case report (PMID 42051846): 45-year-old male taking 2 tbsp/day raw kratom leaf developed AST 33, ALT 70, ALP 136, GGT 141 U/L and toxic nortriptyline of 350 mcg/L; lowering nortriptyline partially reduced drug levels but LFTs remained elevated until kratom cessation normalized both within 3 weeks. ([source](https://pubmed.ncbi.nlm.nih.gov/42051846/))
