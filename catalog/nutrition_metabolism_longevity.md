# Nutrition, Metabolism & Drug Interactions — Negative-Space Constraints (`46` verified)

> Refeeding syndrome, grapefruit CYP3A4 toxicity, fat-soluble overdoses & lethal withdrawals  
> **Compressed constraints:** `46` | **Back to:** [README.md](../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (32)

### `NUTR-001` — acid_base_ketone_metabolism
- **DON'T:** NEVER conflate uncontrolled ketone elevation in diabetes, alcohol misuse, medication/toxin exposure, or starvation with benign physiological ketosis.
- **WHEN (Context/Regime):** Elevated blood ketones occurring alongside diabetes, heavy alcohol intake, offending medications/toxins, or prolonged starvation.
- **WHY IT BREAKS:** Unlike simple ketosis (any elevation of blood ketones), ketoacidosis involves uncontrolled ketone body production that lowers blood pH into pathological metabolic acidosis requiring urgent medical treatment.
- **PROOF:** Diabetic, alcoholic, medication/toxin-induced, and starvation ketoacidosis causing pathological blood pH shifts. ([source](https://en.wikipedia.org/wiki/Ketoacidosis))

### `NUTR-002` — cardiac_electrophysiology_diagnostics
- **DON'T:** NEVER rule out hyperkalemia (> 5.5 mmol/L) solely because the patient is asymptomatic or displays a normal electrocardiogram (ECG).
- **WHEN (Context/Regime):** Suspected elevated serum potassium (> 5.5 mmol/L) in hospitalized patients (1–2.5% incidence) or individuals with renal failure, hypoaldosteronism, or rhabdomyolysis.
- **WHY IT BREAKS:** Hyperkalemia is typically asymptomatic even in moderate (6.0–6.5 mmol/L) or severe (> 6.5 mmol/L) ranges, and the predictive measurement properties of ECG changes are unknown, so a clean ECG misses lethal cardiac arrest risk.
- **PROOF:** Silent hyperkalemia and unvalidated ECG screening sensitivity culminating in sudden cardiac arrhythmia and cardiac arrest. ([source](https://en.wikipedia.org/wiki/Hyperkalemia))

### `NUTR-003` — clinical_chemistry_preanalytical
- **DON'T:** NEVER escalate hyperkalemia treatment on a single elevated serum potassium result (> 5.5 mmol/L) without first excluding pseudohyperkalemia.
- **WHEN (Context/Regime):** Unexpected laboratory hyperkalemia (> 5.5 mmol/L) in a specimen exposed to mechanical trauma, delayed processing, or cellular fragility during/after phlebotomy.
- **WHY IT BREAKS:** Intracellular potassium released by lysed cells during or after blood collection falsely elevates measured serum K+, misleading clinicians into unnecessary aggressive potassium-lowering therapy.
- **PROOF:** Pseudohyperkalemia caused by cellular breakdown during or after venipuncture blood sample collection. ([source](https://en.wikipedia.org/wiki/Hyperkalemia))

### `NUTR-004` — drug_electrolyte_interactions
- **DON'T:** NEVER continue mineralocorticoid receptor antagonists (spironolactone, eplerenone, finerenone), NSAIDs, potassium-sparing diuretics (amiloride), ARBs, ACE inhibitors, or a high-potassium diet once hyperkalemia (> 5.5 mmol/L) is present.
- **WHEN (Context/Regime):** Serum potassium > 5.5 mmol/L, particularly in patients with kidney failure, hypoaldosteronism, rhabdomyolysis, or acute hospitalization.
- **WHY IT BREAKS:** Continuing potassium-retaining drugs and dietary K+ intake drives mild hyperkalemia (5.5–5.9 mmol/L) into moderate/severe (> 6.0–6.5 mmol/L) territory, precipitating abnormal heart rhythms and cardiac arrest.
- **PROOF:** Drug-induced and drug-aggravated hyperkalemia leading to fatal cardiac arrhythmias and increased inpatient mortality. ([source](https://en.wikipedia.org/wiki/Hyperkalemia))

### `NUTR-005` — drug_food_interactions
- **DON'T:** DO NOT assume consuming one whole grapefruit or 200 mL of grapefruit juice even 3 days before taking felodipine or labeled drugs is safe.
- **WHEN (Context/Regime):** Within at least 72 hours (3 days) prior to dosing medications carrying "Do not take with grapefruit" auxiliary warnings.
- **WHY IT BREAKS:** Non-flavonoid grapefruit components produce persistent drug-metabolism inhibition such that a single whole grapefruit or 200 mL glass of juice ingested three days earlier still precipitates drug overdose toxicity and correlates with increased all-cause mortality in frequent consumers.
- **PROOF:** Grapefruit–felodipine overdose toxicity and 3-day persistence window ([source](https://en.wikipedia.org/wiki/Grapefruit%E2%80%93drug_interactions))

### `NUTR-006` — electrolyte_repletion_physiology
- **DON'T:** DO NOT treat hypokalemia (< 3.5 mmol/L) with potassium repletion alone while neglecting concurrent hypomagnesemia.
- **WHEN (Context/Regime):** Hypokalemia (< 3.5 mmol/L or severe < 2.5 mmol/L) accompanied by magnesium depletion, diuretic (furosemide)/steroid use, vomiting, or diarrhea.
- **WHY IT BREAKS:** Hypomagnesemia is a direct cause of hypokalemia; omitting magnesium replacement leaves the underlying driver intact and maintains risk of bradyarrhythmia and cardiac arrest.
- **PROOF:** Refractory hypokalemia driven by uncorrected hypomagnesemia, requiring co-administration of magnesium replacement. ([source](https://en.wikipedia.org/wiki/Hypokalemia))

### `NUTR-007` — fluid_electrolyte_acute_toxicity
- **DON'T:** NEVER ingest massive volumes of plain water in a compressed timeframe—such as 6 liters within 3 hours—during endurance exercise or water-drinking contests without electrolyte balance.
- **WHEN (Context/Regime):** Water-drinking contests, prolonged endurance exercise bouts, forced ingestion ("water cure"), or medical states causing hyponatremia.
- **WHY IT BREAKS:** Rapid free-water overload pushes electrolyte concentrations outside homeostatic limits (hyponatremia), causing potentially fatal disturbance of brain function despite water's oral LD50 exceeding 90,000 mg/kg in rats.
- **PROOF:** Human fatalities from acute water intoxication (hyperhydration/water toxemia), including documented death after drinking six liters in three hours. ([source](https://en.wikipedia.org/wiki/Water_intoxication))

### `NUTR-008` — gastrointestinal_malabsorption
- **DON'T:** NEVER rely on ordinary oral dietary vitamin B12 alone to maintain cobalamin levels in patients with pernicious anemia, gastrectomy, chronic pancreatitis, or intestinal parasites.
- **WHEN (Context/Regime):** Autoimmune gastritis (pernicious anemia), surgical removal of the stomach, chronic pancreatitis, or intestinal parasite infestation.
- **WHY IT BREAKS:** Structural or autoimmune loss of gastric/intestinal absorption mechanisms blocks uptake of food-bound vitamin B12, causing severe deficiency despite normal dietary intake.
- **PROOF:** Malabsorption-driven vitamin B12 deficiency in autoimmune gastritis (pernicious anemia), stomach resection, chronic pancreatic inflammation, and parasitic infection. ([source](https://en.wikipedia.org/wiki/Vitamin_B12_deficiency))

### `NUTR-009` — heavy_metal_toxicology
- **DON'T:** DO NOT apply the adult blood-lead upper limit (10 μg/dL) or adult gastrointestinal absorption assumptions when screening children.
- **WHEN (Context/Regime):** During pediatric blood-lead screening or environmental assessment of children exposed to lead paint, dust, toys, water, or soil.
- **WHY IT BREAKS:** Children absorb greater quantities of ingested lead than adults and ingest more via mouthing objects; applying the 10 μg/dL adult threshold misses toxic exposure above the 3.5 μg/dL CDC pediatric limit, risking permanent neurological injury.
- **PROOF:** Lead poisoning (plumbism/saturnism) CDC pediatric (3.5 μg/dL) vs. adult (10 μg/dL) blood-lead thresholds ([source](https://en.wikipedia.org/wiki/Lead_poisoning))

### `NUTR-010` — heavy_metal_toxicology
- **DON'T:** DO NOT treat blood, urine, or hair mercury levels as accurate measures of total body mercury burden.
- **WHEN (Context/Regime):** When evaluating suspected elemental, vapor, inorganic salt, or organic methylmercury toxicity.
- **WHY IT BREAKS:** Mercury concentrations in blood, urine, and hair relate poorly to the total quantity stored in the body, risking underestimation of ongoing renal and irreversible neurological damage.
- **PROOF:** Mercury poisoning blood/urine/hair biomarker-to-body-burden mismatch ([source](https://en.wikipedia.org/wiki/Mercury_poisoning))

### `NUTR-011` — heavy_metal_toxicology
- **DON'T:** DO NOT consume high-trophic-level predatory fish or apply adult mercury safety thresholds during pregnancy.
- **WHEN (Context/Regime):** During pregnancy and fetal development, particularly in fishing-reliant diets or frequent fish consumption.
- **WHY IT BREAKS:** Biomagnification concentrates methylmercury in fish higher up the food chain, and the fetal toxicity threshold is lower than the adult threshold, causing severe irreversible fetal neurotoxicity at doses tolerated by adults.
- **PROOF:** Methylmercury biomagnification and lower fetal neurotoxicity threshold (Minamata disease / acrodynia) ([source](https://en.wikipedia.org/wiki/Mercury_poisoning))

### `NUTR-012` — heavy_metal_toxicology
- **DON'T:** DO NOT delay DMSA or DMPS chelation beyond a few hours in acute inorganic mercury salt poisoning, and DO NOT assume chelation works for chronic long-term mercury exposure.
- **WHEN (Context/Regime):** When managing acute inorganic mercury salt ingestion versus long-term low-dose methylmercury exposure.
- **WHY IT BREAKS:** Chelation with DMSA or DMPS improves outcomes only when administered within a few hours of acute inorganic salt exposure, whereas chelation in chronic exposure has unclear benefit and cannot reverse established neurological injury.
- **PROOF:** Acute inorganic mercury salt DMSA/DMPS time-window vs. chronic mercury chelation uncertainty ([source](https://en.wikipedia.org/wiki/Mercury_poisoning))

### `NUTR-013` — hematology_neuro_nutrition
- **DON'T:** NEVER defer vitamin B12 testing or treatment on the assumption that mild, absent, or multi-year delayed symptoms indicate benign cobalamin status.
- **WHEN (Context/Regime):** Patients with unexplained hematological or neurological signs (numbness, tingling, tinnitus, fatigue, mouth ulcers, pallor) or long-term risk factors.
- **WHY IT BREAKS:** Large hepatic/body B12 stores and slow turnover delay clinical onset for years, masking progressive deficiency until bone-marrow suppression, cardiac impairment, and permanent central/peripheral neurological damage occur.
- **PROOF:** Irreversible neurological sequelae (sensory loss, abnormal reflexes, gait failure, vision/memory loss, psychosis), bone-marrow suppression, and reduced heart function in untreated vitamin B12 deficiency. ([source](https://en.wikipedia.org/wiki/Vitamin_B12_deficiency))

### `NUTR-014` — hepatic_toxicology
- **DON'T:** DO NOT withhold Rumack-Matthew blood-level plotting or acetylcysteine based on mild symptoms in the first 24 hours or an asymptomatic interval on days 2–3 after paracetamol overdose.
- **WHEN (Context/Regime):** During the first 72 hours post-overdose of paracetamol (acetaminophen), especially in patients with alcoholism, malnutrition, or concurrent hepatotoxic medications.
- **WHY IT BREAKS:** Hepatocellular necrosis is driven silently by the metabolite NAPQI depleting liver glutathione before jaundice, coagulopathy, hypoglycemia, lactic acidosis, and confusion emerge; withholding early acetylcysteine leads to liver failure and death 4–18 days later.
- **PROOF:** Paracetamol (acetaminophen) poisoning latent phase, NAPQI glutathione depletion, and Rumack-Matthew nomogram ([source](https://en.wikipedia.org/wiki/Paracetamol_poisoning))

### `NUTR-015` — hepatic_toxicology
- **DON'T:** DO NOT attempt to force a person to vomit after a paracetamol (acetaminophen) overdose.
- **WHEN (Context/Regime):** During acute post-ingestion emergency response to paracetamol overdose.
- **WHY IT BREAKS:** Forced emesis is clinically not recommended and should not displace early activated charcoal decontamination and timely acetylcysteine antidote administration.
- **PROOF:** Paracetamol poisoning emergency decontamination protocol (activated charcoal + acetylcysteine vs. forced emesis) ([source](https://en.wikipedia.org/wiki/Paracetamol_poisoning))

### `NUTR-016` — infectious_gut_pathology
- **DON'T:** DO NOT rely on alcohol-based hand sanitizer for hand hygiene when managing or exposed to Clostridioides difficile.
- **WHEN (Context/Regime):** In hospital or caregiving environments with fecal contamination or active C. difficile-associated watery diarrhea.
- **WHY IT BREAKS:** C. difficile spreads via resilient fecal bacterial spores that alcohol-based sanitizers fail to inactivate, enabling healthcare-worker hands and surfaces to transmit spores and cause pseudomembranous colitis, toxic megacolon, colonic perforation, and sepsis.
- **PROOF:** Clostridioides difficile infection (CDI) fecal-spore hospital transmission dynamics ([source](https://en.wikipedia.org/wiki/Clostridioides_difficile_infection))

### `NUTR-017` — infectious_gut_pathology
- **DON'T:** DO NOT retest stool for Clostridioides difficile after antimicrobial treatment once symptoms have resolved.
- **WHEN (Context/Regime):** After metronidazole, vancomycin, or fidaxomicin therapy for CDI when diarrhea and abdominal symptoms have resolved.
- **WHY IT BREAKS:** Patients frequently remain asymptomatically colonized after clinical resolution, so positive follow-up DNA/toxin or culture tests reflect harmless colonization rather than active infection.
- **PROOF:** Clostridioides difficile asymptomatic colonization vs. symptomatic CDI distinction ([source](https://en.wikipedia.org/wiki/Clostridioides_difficile_infection))

### `NUTR-018` — intravenous_electrolyte_therapy
- **DON'T:** NEVER infuse intravenous potassium faster than 20 mmol/hour when treating hypokalemia (< 3.5 mmol/L), and NEVER administer high-concentration solutions (> 40 mmol/L) through a peripheral vein instead of a central venous catheter.
- **WHEN (Context/Regime):** Intravenous potassium repletion for symptomatic, ECG-abnormal, or severe (< 2.5 mmol/L) hypokalemia caused by vomiting, diarrhea, furosemide, steroids, or dialysis.
- **WHY IT BREAKS:** Exceeding safe infusion rates (> 20 mmol/hour) or infusing concentrated K+ (> 40 mmol/L) outside central venous access risks acute extracellular potassium spikes, severe cardiac rhythm disturbances, and cardiac arrest.
- **PROOF:** Standard clinical IV potassium replacement ceilings (< 20 mmol/hour rate; central venous catheter requirement for > 40 mmol/L) in hospitalized hypokalemia (~20% admission prevalence). ([source](https://en.wikipedia.org/wiki/Hypokalemia))

### `NUTR-019` — lipid_metabolism_food_toxicity
- **DON'T:** NEVER manufacture, formulate, or consume processed foods containing industrial trans fatty acids from partially hydrogenated oils (PHOs).
- **WHEN (Context/Regime):** Commercial food processing or dietary intake of packaged/processed foods containing industrial PHOs.
- **WHY IT BREAKS:** Trans-conformation unsaturated double bonds in industrial triglycerides elevate cardiovascular disease, type 2 diabetes, and all-cause mortality risk compared with naturally occurring trace dairy/animal trans fats.
- **PROOF:** FDA 2015 determination revoking GRAS status for PHOs, June 18, 2018 US food ban, and subsequent EU/Canada/Australia/New Zealand bans linked to cardiovascular disease, diabetes, and mortality. ([source](https://en.wikipedia.org/wiki/Trans_fat))

### `NUTR-020` — maternal_infant_micronutrition
- **DON'T:** NEVER allow vegan mothers to exclusively breastfeed infants without ensuring adequate maternal and infant vitamin B12 supplementation.
- **WHEN (Context/Regime):** Exclusive breastfeeding by mothers following a vegan or animal-product-free diet.
- **WHY IT BREAKS:** Inadequate maternal dietary cobalamin depletes breastmilk B12 supply, causing undetected infantile deficiency that impairs somatic growth, neurodevelopment, and motor function.
- **PROOF:** Infantile vitamin B12 deficiency syndrome (poor growth, developmental delay, and movement difficulties) in exclusively breastfed infants of vegan mothers. ([source](https://en.wikipedia.org/wiki/Vitamin_B12_deficiency))

### `NUTR-021` — metabolic_refeeding
- **DON'T:** DO NOT reintroduce large amounts of food or liquid nutrition supplements during the first 4 to 7 days after starvation or severe malnutrition.
- **WHEN (Context/Regime):** During the initial 4–7 days of nutritional reinstitution in starved, severely malnourished, or severely ill metabolically stressed patients.
- **WHY IT BREAKS:** Rapid substrate influx drives intracellular glycogen, fat, and protein synthesis that sharply depletes serum potassium, magnesium, and phosphate, triggering potentially fatal cardiac, pulmonary, neurologic, neuromuscular, and hematologic complications.
- **PROOF:** Refeeding syndrome (RFS) hypokalemia, hypomagnesemia, and hypophosphatemia cascade ([source](https://en.wikipedia.org/wiki/Refeeding_syndrome))

### `NUTR-022` — micronutrient_deficiency_collagen_biology
- **DON'T:** NEVER sustain a diet providing little to no vitamin C (ascorbic acid) for 1 month or longer in high-risk clinical or dietary settings.
- **WHEN (Context/Regime):** Avoidant/restrictive food intake disorder (ARFID), alcoholism, intestinal malabsorption, dialysis, isolated elderly living, child neglect, or monotonous staple-food rations lacking fresh produce.
- **WHY IT BREAKS:** Humans cannot synthesize endogenous vitamin C; after >= 1 month of depletion, collagen, carnitine, and catecholamine synthesis plus intestinal iron absorption fail, progressing from fatigue and anemia to gum/skin bleeding, poor wound healing, personality changes, and fatal hemorrhage or infection.
- **PROOF:** Scurvy outbreaks (5–45% prevalence in refugees; historical ~50% mortality on long sea voyages) and modern cases in ARFID, alcoholism, dialysis, malabsorption, neglected children, and isolated elderly. ([source](https://en.wikipedia.org/wiki/Scurvy))

### `NUTR-023` — micronutrient_toxicity
- **DON'T:** DO NOT use serum retinol concentration to rule out Hypervitaminosis A.
- **WHEN (Context/Regime):** When diagnosing suspected vitamin A toxicity following high-dose liver, supplement, or prescription retinoid intake.
- **WHY IT BREAKS:** Serum retinol is insensitive to toxic total body levels of preformed vitamin A, yielding false-negative exclusions while altered bone metabolism and disrupted metabolism of other fat-soluble vitamins continue.
- **PROOF:** Hypervitaminosis A serum retinol diagnostic insensitivity ([source](https://en.wikipedia.org/wiki/Hypervitaminosis_A))

### `NUTR-024` — micronutrient_toxicity
- **DON'T:** DO NOT ingest preformed vitamin A (retinyl esters, retinol, retinal) above the recommended daily amount from animal liver, supplements, or prescriptions.
- **WHEN (Context/Regime):** During chronic or excessive consumption of liver, preformed vitamin A supplements, or retinoid medications (unlike plant provitamin carotenoids).
- **WHY IT BREAKS:** Unlike plant provitamin carotenoids such as beta-carotene—which do not cause hypervitaminosis A—excess preformed vitamin A accumulates to toxic levels that impair bone metabolism and disrupt other fat-soluble vitamins.
- **PROOF:** Hypervitaminosis A (preformed vitamin A toxicity vs. non-toxic provitamin beta-carotene) ([source](https://en.wikipedia.org/wiki/Hypervitaminosis_A))

### `NUTR-025` — micronutrient_toxicity_endocrinology
- **DON'T:** NEVER dose or accumulate vitamin D to drive adult serum 25-hydroxyvitamin D above the Endocrine Society safety ceiling of 100 ng/mL or the adverse-effect threshold of 150 ng/mL.
- **WHEN (Context/Regime):** High-dose vitamin D supplementation or unsupervised repletion in adults.
- **WHY IT BREAKS:** Serum 25-hydroxyvitamin D concentrations above 100 ng/mL breach established safety margins and concentrations above ~150 ng/mL precipitate systemic hypervitaminosis D toxicity.
- **PROOF:** Hypervitaminosis D clinical thresholds: normal adult range 20–50 ng/mL, Endocrine Society upper safety limit 100 ng/mL, and adverse-effect onset > 150 ng/mL. ([source](https://en.wikipedia.org/wiki/Vitamin_D_toxicity))

### `NUTR-026` — mineral_overload_pathology
- **DON'T:** DO NOT wait for the classic triad of liver cirrhosis, secondary diabetes mellitus, and bronze skin before evaluating for iron overload.
- **WHEN (Context/Regime):** In patients presenting only with non-specific chronic malaise, arthralgia, or hepatomegaly, or with hereditary haemochromatosis, aceruloplasminemia, or repeated transfusions.
- **WHY IT BREAKS:** Excess intracellular iron catalyzes free-radical generation via the Fenton reaction, progressively injuring the liver, pancreas, skin, heart, and joints long before late-stage bronze skin, cirrhosis, and secondary diabetes appear.
- **PROOF:** Iron overload (hereditary haemochromatosis / transfusional iron overload) Fenton-reaction oxidative injury ([source](https://en.wikipedia.org/wiki/Iron_overload))

### `NUTR-027` — occupational_pulmonary_toxicology
- **DON'T:** DO NOT disturb or break apart currently existing, undamaged asbestos-containing materials without specialized containment.
- **WHEN (Context/Regime):** When encountering intact, undamaged asbestos installations in existing structures or workplaces.
- **WHY IT BREAKS:** Mechanical disturbance aerosolizes respirable asbestos fibers; inhalation causes irreversible interstitial pulmonary fibrosis (asbestosis) with no specific treatment, alongside lung cancer, mesothelioma, and pulmonary heart disease.
- **PROOF:** Asbestosis (interstitial pulmonary fibrosis) and UK Health and Safety Executive mortality records ([source](https://en.wikipedia.org/wiki/Asbestosis))

### `NUTR-028` — serotonergic_pharmacology
- **DON'T:** DO NOT co-administer two or more serotonergic prescription drugs, OTC medications, or supplements (e.g., SSRIs/SNRIs/MAOIs/TCAs with tramadol, pethidine, dextromethorphan, triptans, metoclopramide, L-tryptophan, 5-HTP, or St. John's wort).
- **WHEN (Context/Regime):** Whenever overlapping, adding, or co-prescribing serotonergic agents (symptom onset typically within 24 hours).
- **WHY IT BREAKS:** Additive CNS serotonin excess predictably induces serotonin syndrome within a day, progressing from hypertension and tachycardia to >41.1 °C (106.0 °F) hyperthermia, hyperreflexia, seizures, extensive muscle breakdown, and death.
- **PROOF:** Serotonin syndrome (SS) polypharmacy toxicity and the Libby Zion case ([source](https://en.wikipedia.org/wiki/Serotonin_syndrome))

### `NUTR-029` — serotonergic_pharmacology
- **DON'T:** DO NOT wait for a confirmatory laboratory test before stopping offending serotonergic drugs and starting cooling, benzodiazepines, or cyproheptadine in suspected Serotonin Syndrome.
- **WHEN (Context/Regime):** In agitated, tremulous, hyperreflexic, or hyperthermic patients with recent serotonergic drug exposure after ruling out NMS, malignant hyperthermia, anticholinergic toxicity, heat stroke, and meningitis.
- **WHY IT BREAKS:** No laboratory test can confirm serotonin syndrome; delaying drug discontinuation and active cooling while awaiting lab confirmation allows progression to lethal >41.1 °C hyperthermia, seizures, and rhabdomyolysis.
- **PROOF:** Serotonin syndrome clinical diagnosis without confirmatory laboratory tests ([source](https://en.wikipedia.org/wiki/Serotonin_syndrome))

### `NUTR-030` — supplement_stimulant_adulteration
- **DON'T:** Do not formulate or distribute pre-workout supplement powders containing 1,4-dimethylamylamine (DMAA), and never omit stimulant actives from the product label.
- **WHEN (Context/Regime):** Formulating or marketing high-stimulant "extreme" pre-workout dietary supplement powders (e.g., 390 g tubs) for consumers.
- **WHY IT BREAKS:** DMAA is an unapproved synthetic sympathomimetic vasoconstrictor that elevates blood pressure and triggers severe cardiovascular events; hiding it off-label prevents consumers and clinicians from screening for stimulant contraindications and renders the supplement adulterated and misbranded.
- **PROOF:** FDA Food Recall (Not Yet Classified): Advanced Nutritional Supplements LLC recalled United Nutra Superior Formulations Pre-Formance Black Extreme Preworkout powder (390 gm, Fruit Smoothie, UPC 725272730843) because it contained 1,4-dimethylamylamine (DMAA) not listed on the product label. ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=N/A))

### `NUTR-031` — withdrawal_pharmacology
- **DON'T:** NEVER abruptly stop or reduce heavy chronic alcohol intake without symptom-guided benzodiazepine coverage, routine thiamine, and electrolyte/glucose correction.
- **WHEN (Context/Regime):** In alcohol-dependent individuals with decreased brain GABA receptor responsiveness following planned or unplanned reduction in alcohol intake.
- **WHY IT BREAKS:** Sudden loss of CNS alcohol depression against desensitized GABA receptors triggers autonomic hyperactivity at ~6 hours, withdrawal seizures peaking at 24–36 hours, and delirium tremens peaking at 48–72 hours, killing up to 15% of patients with severe symptoms.
- **PROOF:** Alcohol withdrawal syndrome (AWS), delirium tremens (DTs), and CIWA-Ar-tracked GABA receptor desensitization ([source](https://en.wikipedia.org/wiki/Alcohol_withdrawal_syndrome))

### `NUTR-032` — withdrawal_pharmacology
- **DON'T:** NEVER abruptly discontinue or cut benzodiazepines without an individualized taper schedule.
- **WHEN (Context/Regime):** In any patient who has developed physical dependence on benzodiazepines.
- **WHY IT BREAKS:** Stopping or reducing dosage without a safe taper precipitates acute withdrawal—including seizures, panic attacks, autonomic instability, and suicidal ideation—and can induce post-acute-withdrawal syndrome with cognitive disturbances persisting for months or years.
- **PROOF:** Benzodiazepine withdrawal syndrome (BZD withdrawal) and post-acute-withdrawal syndrome (PAWS) ([source](https://en.wikipedia.org/wiki/Benzodiazepine_withdrawal_syndrome))

## Tier A — Repeated Empirical Failure Modes & Postmortems (13)

### `NUTR-033` — body_composition_diagnostics
- **DON'T:** DO NOT rely on declining or low Body Mass Index (BMI) alone to assume low body fat or rule out sarcopenic muscle degeneration in aging adults.
- **WHEN (Context/Regime):** When evaluating aging or immobilized populations where anterior thigh and abdominal muscles degrade first.
- **WHY IT BREAKS:** Loss of skeletal muscle mass pulls BMI downward even as bioelectrical impedance analysis (BIA) shows body-fat proportion rising, masking sarcopenia-driven frailty, falls, fractures, and disability.
- **PROOF:** Sarcopenia (ICD-10-CM M62.84) BMI-decrease vs. BIA body-fat-rise divergence ([source](https://en.wikipedia.org/wiki/Sarcopenia))

### `NUTR-034` — drug_food_interactions
- **DON'T:** DO NOT substitute other citrus fruits assuming they lack grapefruit-like drug interactions.
- **WHEN (Context/Regime):** When selecting non-grapefruit citrus fruits or juices while taking medications bearing grapefruit-interaction warnings.
- **WHY IT BREAKS:** Similar adverse drug-interaction effects occur with certain other citrus fruits whose relative risks have not been systematically studied, exposing patients to unquantified overdose toxicity.
- **PROOF:** Uncharacterized cross-citrus drug interaction risk in grapefruit-sensitive regimens ([source](https://en.wikipedia.org/wiki/Grapefruit%E2%80%93drug_interactions))

### `NUTR-035` — drug_induced_bone_loss
- **DON'T:** DO NOT prescribe glucocorticosteroids or chemotherapy—or manage patients post-oophorectomy—without concurrent osteoporosis risk mitigation.
- **WHEN (Context/Regime):** Chronic glucocorticosteroid therapy, cancer chemotherapy, or surgical removal of the ovaries (oophorectomy).
- **WHY IT BREAKS:** These interventions sharply accelerate bone resorption relative to formation (via direct drug effects or abrupt estrogen loss), pushing bone mineral density below -2.5 SD into fragility-fracture territory.
- **PROOF:** Medication- and oophorectomy-induced accelerated bone loss leading to fragility fractures of vertebrae, hip, wrist, and forearm. ([source](https://en.wikipedia.org/wiki/Osteoporosis))

### `NUTR-036` — drug_nutrient_malabsorption
- **DON'T:** DO NOT maintain patients on long-term proton pump inhibitors (PPIs), H2-receptor blockers, or metformin without monitoring for vitamin B12 deficiency.
- **WHEN (Context/Regime):** Chronic pharmacotherapy with proton pump inhibitors, H2-receptor antagonists, or metformin, especially in elderly patients.
- **WHY IT BREAKS:** These drugs induce intestinal vitamin B12 malabsorption, progressively exhausting slow-turnover body stores over years and precipitating anemia, neuropathy, or neuropsychiatric decline.
- **PROOF:** Drug-induced cobalamin malabsorption caused by chronic PPI, H2-blocker, and metformin therapy. ([source](https://en.wikipedia.org/wiki/Vitamin_B12_deficiency))

### `NUTR-037` — endocrine_bone_prevention
- **DON'T:** DO NOT delay bone-density monitoring and preventive action until after menopause is established.
- **WHEN (Context/Regime):** Women entering the ~2-year window preceding final menopause.
- **WHY IT BREAKS:** Declining estrogen triggers accelerated bone resorption starting ~2 years before menopause, causing women to lose roughly 10% of their bone density during that narrow premenopausal window.
- **PROOF:** Accelerated perimenopausal bone-density loss (~10% loss starting ~2 years before menopause). ([source](https://en.wikipedia.org/wiki/Osteoporosis))

### `NUTR-038` — food_preparation_micronutrient_loss
- **DON'T:** DO NOT rely exclusively on cooked foods to supply daily vitamin C in a minimal-produce diet.
- **WHEN (Context/Regime):** Marginal diets devoid of raw citrus fruit, raw vegetables, or oral ascorbic acid supplementation.
- **WHY IT BREAKS:** Cooking reduces residual vitamin C in foods, leaving humans—who lack endogenous ascorbic acid biosynthesis—vulnerable to subclinical depletion crossing the ~1-month scurvy threshold.
- **PROOF:** Thermal degradation of residual ascorbic acid during cooking versus raw citrus, red peppers, broccoli, and tomatoes required to prevent scurvy. ([source](https://en.wikipedia.org/wiki/Scurvy))

### `NUTR-039` — glucose_insulin_endocrinology
- **DON'T:** DO NOT treat sustained hyperinsulinemia as harmless compensation or assume routine clinical workups test directly for insulin resistance.
- **WHEN (Context/Regime):** Chronic hyperinsulinemia in states of obesity, sedentary lifestyle, or metabolic syndrome managed in standard outpatient care.
- **WHY IT BREAKS:** Persistent hyperinsulinemia induces insulin-sensitive tissues to downregulate insulin receptors so normal insulin amounts fail to transport blood glucose into cells—driving prediabetes and type 2 diabetes while gold-standard clamp/suppression/fasting-insulin tests are rarely run clinically.
- **PROOF:** Hyperinsulinemia-induced insulin receptor downregulation and underutilization of diagnostic clamps/fasting-insulin tests in clinical practice. ([source](https://en.wikipedia.org/wiki/Insulin_resistance))

### `NUTR-040` — glycemic_metabolism
- **DON'T:** DO NOT use a food's Glycemic Index (GI) table value to predict an individual person's postprandial blood glucose response.
- **WHEN (Context/Regime):** When forecasting a specific individual's 2-hour blood glucose excursion from population GI rankings.
- **WHY IT BREAKS:** GI only reflects population-averaged insulin response burden per available carbohydrate; individual glycemic responses vary greatly and shift with carbohydrate entrapment, fat, protein, fiber, moisture, organic acids (citric/acetic), and cooking method.
- **PROOF:** Glycemic index (GI) inter-individual postprandial glycemic response variance ([source](https://en.wikipedia.org/wiki/Glycemic_index))

### `NUTR-041` — glycemic_metabolism
- **DON'T:** DO NOT evaluate a food's metabolic glucose impact from its Glycemic Index (GI) score without multiplying by actual serving available carbohydrate (Glycemic Load).
- **WHEN (Context/Regime):** When comparing real-world portions across low-GI (≤55), mid-GI (56–69), and high-GI (≥70) foods.
- **WHY IT BREAKS:** GI normalizes only against available carbohydrate (total carbohydrate minus fiber) relative to pure glucose (100), misrepresenting the actual postprandial glycemic load unless scaled by the carbohydrate mass actually consumed in the serving.
- **PROOF:** Glycemic index (GI) vs. Glycemic load (GL) serving-carbohydrate adjustment ([source](https://en.wikipedia.org/wiki/Glycemic_index))

### `NUTR-042` — hepatic_lipogenesis_nutrition
- **DON'T:** DO NOT pair a high-fructose diet with obesity, type 2 diabetes, or metabolic syndrome.
- **WHEN (Context/Regime):** Individuals with obesity, overweight, type 2 diabetes, older age, or >= 3 metabolic syndrome criteria.
- **WHY IT BREAKS:** High fructose intake compounds pre-existing insulin-resistant metabolic dysfunction to accelerate hepatic fat accumulation, increasing risk of MASLD onset and progression to MASH.
- **PROOF:** MASLD pathogenesis driven by dietary fructose stacked onto obesity, type 2 diabetes, and metabolic syndrome (>= 3 of abdominal obesity, hypertension, hyperglycemia, hypertriglyceridemia, low HDL). ([source](https://en.wikipedia.org/wiki/Metabolic_dysfunction%E2%80%93associated_steatotic_liver_disease))

### `NUTR-043` — hepatology_differential_diagnosis
- **DON'T:** DO NOT misclassify steatotic liver disease with both metabolic risk factors and elevated alcohol intake as pure MASLD or pure ALD, and DO NOT confirm MASLD by liver biopsy before excluding competing fatty-liver causes.
- **WHEN (Context/Regime):** Patients presenting with hepatic steatosis plus metabolic risk factors and concurrent increased alcohol consumption.
- **WHY IT BREAKS:** Failing to separate MetALD from MASLD and alcohol-predominant ALD obscures dual metabolic and alcoholic hepatotoxicity, while premature biopsy without excluding other causes risks misdiagnosis.
- **PROOF:** Diagnostic differentiation of MetALD (metabolic dysfunction and alcohol-associated liver disease) from MASLD and alcohol-predominant ALD, and exclusion-first biopsy confirmation protocol. ([source](https://en.wikipedia.org/wiki/Metabolic_dysfunction%E2%80%93associated_steatotic_liver_disease))

### `NUTR-044` — hepatology_metabolic_disease
- **DON'T:** DO NOT dismiss metabolic dysfunction–associated steatotic liver disease (MASLD/NAFLD) as a benign incidental finding.
- **WHEN (Context/Regime):** Hepatic steatosis combined with at least one metabolic risk factor (affecting ~25–38% of adults globally).
- **WHY IT BREAKS:** MASLD progresses to inflammatory steatohepatitis (MASH) in 7–35% of patients annually, driving cirrhosis, hepatocellular carcinoma, liver failure, cardiovascular events, and a 2.6% higher yearly death rate.
- **PROOF:** MASLD progression to MASH (7–35% per year) and MASH-associated 2.6% increased annual mortality risk alongside cirrhosis, liver cancer, liver failure, and cardiovascular disease. ([source](https://en.wikipedia.org/wiki/Metabolic_dysfunction%E2%80%93associated_steatotic_liver_disease))

### `NUTR-045` — skeletal_metabolism_diagnostics
- **DON'T:** DO NOT wait for bone pain, physical symptoms, or an overt fracture (spine, forearm, wrist, or hip) before performing DXA bone-density screening in at-risk patients.
- **WHEN (Context/Regime):** Aging, menopause, low testosterone in older men, alcoholism, anorexia, hyperthyroidism, kidney disease, smoking, or sedentary status.
- **WHY IT BREAKS:** Osteoclast bone resorption silently outpaces osteoblast formation without symptoms until micro-architectural deterioration reaches a DXA T-score <= -2.5, causing fractures under minor stress or spontaneously with lasting loss of function.
- **PROOF:** Asymptomatic osteoporosis progression (bone density <= 2.5 SD below young-adult mean on DXA) presenting first as spontaneous or minor-stress fractures and chronic post-healing disability. ([source](https://en.wikipedia.org/wiki/Osteoporosis))

## Tier B — Behavioral, Cognitive & Social Failure Mechanics (1)

### `NUTR-046` — energy_metabolism_body_composition
- **DON'T:** DO NOT engage in repeated rapid weight-loss and weight-regain cycles ("yo-yo dieting") through unsustainable strict diets or cyclical athletic/bodybuilding weight cuts.
- **WHEN (Context/Regime):** Repeated strict caloric deficits aborted by hunger/discomfort, or deliberate cyclical weight manipulation for bodybuilding and competitive athletics.
- **WHY IT BREAKS:** Repeated starvation-mode signaling conditions the body to store fat more readily upon regain while straining vital organs, increasing long-term obesity and cardiometabolic disease risk.
- **PROOF:** Weight cycling (yo-yo dieting) starvation-mode fat-retention adaptation and cumulative vital-organ cardiometabolic strain. ([source](https://en.wikipedia.org/wiki/Weight_cycling))
