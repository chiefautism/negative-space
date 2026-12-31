# Pharma Manufacturing, Wet-Lab & Bioprocessing — Negative-Space Constraints (`34` verified)

> Ritonavir polymorphism, HeLa/Mycoplasma contamination, GMP/483, cold chain & chirality  
> **Compressed constraints:** `34` | **Back to:** [README.md](../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (29)

### `LAB-001` — adulterated_supplement_api_screening
- **DON'T:** Do NOT wholesale or retail "sexual enhancement" chocolates (e.g., Rhino-branded 10X chocolate bars) on vendor ingredient claims alone without independent analytical testing (LC-MS/HPLC) for undeclared PDE-5 inhibitors like Tadalafil.
- **WHEN (Context/Regime):** Sourcing or distributing over-the-counter "male sexual enhancement" confectionery products packed in retail 12-piece boxes.
- **WHY IT BREAKS:** Illicit manufacturers spike "natural" sexual enhancement chocolates with undeclared synthetic PDE-5 inhibitors (Tadalafil) to force acute efficacy; undetected APIs expose consumers—especially those taking nitrates—to life-threatening hypotension and trigger Class I FDA recalls.
- **PROOF:** FDA Food Recall H-0276-2027 (Class I): USA LESS Inc. recalled "Original Rhino Choco VIP 10X Sexual Enhancement Chocolate for Men" (10g, 12 pc packages, UPC 724087947668) due to the presence of the undeclared prescription drug ingredient Tadalafil. ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=H-0276-2027))

### `LAB-002` — antimicrobial_stewardship
- **DON'T:** DO NOT overuse broad-spectrum antimicrobials in clinical practice or agriculture where narrow-spectrum therapy and hygiene controls suffice
- **WHEN (Context/Regime):** Deploying antibacterial, antiviral, antiparasitic, or antifungal agents across human healthcare and agricultural populations
- **WHY IT BREAKS:** Misuse and excessive selective pressure accelerate spontaneous mutation and horizontal gene transfer of resistance genes, breeding multidrug-resistant (MDR) superbugs that defeat standard therapies and require costlier, more toxic alternatives.
- **PROOF:** WHO global AMR estimates of 1.27 million direct bacterial AMR deaths in 2019 and over 4 million contributing deaths in 2021 (nearly 5 million annual associated deaths) ([source](https://en.wikipedia.org/wiki/Antimicrobial_resistance))

### `LAB-003` — bioprocess_feedstock_chirality
- **DON'T:** DO NOT substitute D-amino acids or racemic amino acid mixtures for natural L-enantiomers in enzymatic or ribosomal protein synthesis
- **WHEN (Context/Regime):** Supplying chiral amino acids such as alanine to biological translation or natural protein-synthesis systems
- **WHY IT BREAKS:** Biological systems are homochiral and enantiospecific—for example, only L-alanine is incorporated into proteins—so feeding the mirror-image D-enantiomer prevents biological incorporation.
- **PROOF:** Homochiral protein synthesis incorporating exclusively the L-isomer of alanine ([source](https://en.wikipedia.org/wiki/Enantiomer))

### `LAB-004` — bioprocessing_bioreactors
- **DON'T:** DO NOT run un-immobilized suspension cultures in a continuously operated bioreactor when biomass retention is required.
- **WHEN (Context/Regime):** Continuous-flow bioreactor operation (e.g., chemostat) where liquid medium continuously exits the vessel as effluent without cell attachment or entrapment.
- **WHY IT BREAKS:** Because suspended organisms lack surface anchoring or matrix entrapment, continuous effluent outflow physically sweeps the cells or biocatalysts out of the reactor along with the liquid stream.
- **PROOF:** Continuous stirred-tank / chemostat effluent washout of suspended cultures versus biomass-retaining immobilized reactors (MBBR, packed bed, fibrous bed, membrane). ([source](https://en.wikipedia.org/wiki/Bioreactor))

### `LAB-005` — bioprocessing_bioreactors
- **DON'T:** DO NOT expect immobilized-cell bioreactors to scale proportionally with bulk vessel liquid volume.
- **WHEN (Context/Regime):** Scaling up continuously operated immobilized-cell bioreactors where organisms or enzymes are attached to or entrapped on solid media.
- **WHY IT BREAKS:** Immobilized microbes reside only on the surfaces of the vessel or carrier media rather than throughout the bulk liquid volume, bounding total capacity and scale by available surface area.
- **PROOF:** Surface-area scale limitation observed across large-scale immobilized bioreactors (moving-bed biofilm [MBBR], packed-bed, fibrous-bed, and membrane reactors) relative to suspension reactors. ([source](https://en.wikipedia.org/wiki/Bioreactor))

### `LAB-006` — carcinogenic_impurity_chemistry
- **DON'T:** DO NOT permit deprotonated alkyl/secondary amines (R2N-) to contact nitrosating nitroso (NO+) or nitrite sources during synthesis, formulation, or storage
- **WHEN (Context/Regime):** Chemical synthesis, pharmaceutical formulation, or preservation regimes where deprotonated amines coexist with nitrites or nitroso (NO+) donors
- **WHY IT BREAKS:** Bonding of a nitroso group (NO+) to a deprotonated amine yields N-nitrosamines (R2N-N=O), potent human carcinogens strongly associated with gastrointestinal, oesophageal, pancreatic, and liver cancers.
- **PROOF:** Toxicological and epidemiological evidence linking N-nitrosamines (R2N-N=O) to gastric, oesophageal, pancreatic, and liver cancers ([source](https://en.wikipedia.org/wiki/Nitrosamine))

### `LAB-007` — chiral_pharmacology
- **DON'T:** DO NOT assume two mirror-image enantiomers will exhibit identical reactivity or pharmacological activity merely because their achiral physical and chemical properties match
- **WHEN (Context/Regime):** A chiral API or reagent with one or more stereogenic centers interacts with chiral biological receptors, enzymes, or chiral synthetic auxiliaries
- **WHY IT BREAKS:** Enantiomers share identical physical and chemical properties only in achiral contexts; whenever they react with other chiral compounds, their non-superposable 3D mirror-image geometries produce distinct reaction outcomes and opposite optical activities.
- **PROOF:** R/S enantiomeric pairs exhibiting divergent chemical behavior exclusively upon reaction with other chiral compounds ([source](https://en.wikipedia.org/wiki/Chirality_%28chemistry%29))

### `LAB-008` — chiral_qc_polarimetry
- **DON'T:** DO NOT treat zero optical rotation in polarimetry as proof that a chiral synthesis or API batch is achiral or isomerically pure
- **WHEN (Context/Regime):** Testing optical activity of a batch containing equal amounts of opposing mirror-image enantiomers (a racemate)
- **WHY IT BREAKS:** Opposite enantiomers rotate plane-polarized light in opposite directions; a 1:1 racemic mixture cancels out net optical rotation completely, masking chiral impurity or racemization.
- **PROOF:** Equimolar racemates exhibiting zero net rotation of plane-polarized light despite consisting of chiral molecules ([source](https://en.wikipedia.org/wiki/Enantiomer))

### `LAB-009` — enantiomeric_interconversion
- **DON'T:** DO NOT rely on molecular re-orientation, translation, or conformational bond rotation to convert one enantiomer into its antipode
- **WHEN (Context/Regime):** Processing or storing a single pure enantiomer without bond-breaking chemical inversion
- **WHY IT BREAKS:** Chirality reflects permanent three-dimensional spatial configuration; no combination of whole-molecule re-orientation or conformational change can transform an enantiomer into its non-superposable mirror image.
- **PROOF:** Permanent 3D non-superposability of enantiomers under any whole-molecule rotation, translation, or conformational change ([source](https://en.wikipedia.org/wiki/Enantiomer))

### `LAB-010` — endotoxin_pyrogen_control
- **DON'T:** DO NOT allow Gram-negative bacterial outer-membrane debris containing Lipopolysaccharide (LPS), specifically its covalently linked Lipid A domain, to remain in sterile parenteral products or bioprocess streams after bacterial cell lysis
- **WHEN (Context/Regime):** Parenteral pharmaceutical manufacturing, fermentation, or cell harvesting involving Gram-negative bacteria (e.g., E. coli, Salmonella) where cell disintegration releases outer-membrane envelope components
- **WHY IT BREAKS:** Lipid A (covalently linked to inner core oligosaccharide and O-antigen polysaccharide) carries the toxicity of LPS; as a potent pyrogen and immune activator, acute Lipid A exposure induces fever, brisk immune activation, multiple acute organ failures, and septic shock, while chronic low-level exposure contributes to autoimmunity and cellular senescence.
- **PROOF:** Gram-negative E. coli and Salmonella outer-membrane LPS Lipid A pyrogenicity causing fever, acute multi-organ failure, and septic shock ([source](https://en.wikipedia.org/wiki/Lipopolysaccharide))

### `LAB-011` — heteroatom_stereocenters
- **DON'T:** DO NOT restrict chiral stereocenter screening and R/S control exclusively to tetrahedral carbon atoms
- **WHEN (Context/Regime):** Synthesizing or characterizing APIs and intermediates containing N, P, S, or Si atoms bearing four distinct substituents (counting lone-pair electrons)
- **WHY IT BREAKS:** N, P, S, and Si atoms form true R/S stereocenters whenever four distinct substituents (including lone pairs) are attached, generating overlooked enantiomers or diastereomers if only carbon centers are controlled.
- **PROOF:** Stereogenic N, P, S, and Si centers with four distinct substituents including lone-pair electrons generating R/S isomers ([source](https://en.wikipedia.org/wiki/Chirality_%28chemistry%29))

### `LAB-012` — narrow_therapeutic_window_dosing
- **DON'T:** DO NOT administer narrow-therapeutic-index (NTI) drugs on unmonitored fixed-dose schedules without Therapeutic Drug Monitoring (TDM) of blood levels
- **WHEN (Context/Regime):** Dosing drugs with a narrow therapeutic window where minimal margin separates efficacious and toxic doses
- **WHY IT BREAKS:** Because toxic and therapeutic doses sit closely together, small individual shifts in absorption or clearance push blood concentrations past the toxicity threshold or below efficacy unless guided by TDM blood-level measurements.
- **PROOF:** Therapeutic Drug Monitoring (TDM) protocols required for narrow-therapeutic-range clinical agents ([source](https://en.wikipedia.org/wiki/Therapeutic_index))

### `LAB-013` — nitrosamine_product_withdrawal
- **DON'T:** DO NOT manufacture, hold, or dispense unreformulated legacy ranitidine products vulnerable to N-nitrosodimethylamine (NDMA) formation
- **WHEN (Context/Regime):** Commercial production, distribution, or dispensing of legacy oral or injectable ranitidine formulations prior to 2024–2025 reformulation approvals
- **WHY IT BREAKS:** Presence/formation of the probable human carcinogen NDMA in ranitidine across multiple manufacturers forced sweeping September 2019 recalls and April 2020 US withdrawal alongside EU and Australian suspensions.
- **PROOF:** September 2019 multi-manufacturer NDMA ranitidine recalls and April 2020 US withdrawal plus EU and Australian market suspensions ([source](https://en.wikipedia.org/wiki/Ranitidine))

### `LAB-014` — oral_presystemic_clearance
- **DON'T:** DO NOT dose high first-pass drugs orally expecting administered dose to match systemic exposure without presystemic loss compensation
- **WHEN (Context/Regime):** Oral administration of compounds subject to high hepatic and gut-wall presystemic metabolism (e.g., insulin, lidocaine, morphine, propranolol, midazolam, buprenorphine, diazepam, THC)
- **WHY IT BREAKS:** Metabolic degradation in the gut wall and liver during absorption strips active drug concentration before the compound reaches systemic circulation or its target site of action.
- **PROOF:** Extensive first-pass presystemic depletion documented in insulin, lidocaine, morphine, propranolol, diazepam, midazolam, buprenorphine, cimetidine, chlorpromazine, imipramine, pethidine, ethanol, and THC ([source](https://en.wikipedia.org/wiki/First_pass_effect))

### `LAB-015` — parenteral_presystemic_loss
- **DON'T:** DO NOT assume switching from oral to intravenous (IV) or intramuscular (IM) administration eliminates first-pass metabolism for every drug
- **WHEN (Context/Regime):** Delivering drugs susceptible to pulmonary or vascular metabolism via IV or IM injection
- **WHY IT BREAKS:** Although the liver is the major site, first-pass metabolism also occurs in the lungs, vasculature, and other metabolically active tissues, reducing active drug concentration prior to reaching the site of action even via parenteral routes.
- **PROOF:** Presystemic first-pass metabolism occurring in lungs, vasculature, and extrahepatic tissues during IV and IM delivery ([source](https://en.wikipedia.org/wiki/First_pass_effect))

### `LAB-016` — pharma_clinical_trials
- **DON'T:** NEVER dose first-in-human clinical volunteers with a strong CD28-superagonist monoclonal antibody (such as TGN1412 / theralizumab) without mitigating direct T-cell co-receptor activation.
- **WHEN (Context/Regime):** First-in-human Phase I administration of a humanized monoclonal antibody engineered to act as a strong agonist (rather than antagonist) of the T-cell CD28 co-receptor.
- **WHY IT BREAKS:** Strong agonism of the CD28 T-cell co-receptor mimics B7-family ligand co-stimulation and triggers uncontrolled systemic T-cell activation, driving severe inflammatory reactions and chronic organ failure.
- **PROOF:** March 2006 Parexel London first-in-human Phase I clinical trial of TeGenero's TGN1412 (CD28-SuperMAB, manufactured by Boehringer Ingelheim), which caused severe inflammatory reactions, chronic organ failure, and TeGenero's 2006 bankruptcy. ([source](https://en.wikipedia.org/wiki/Theralizumab))

### `LAB-017` — pharma_drug_interactions
- **DON'T:** DO NOT co-administer ritonavir (Norvir) with contraindicated interacting drugs such as amiodarone or simvastatin.
- **WHEN (Context/Regime):** Oral ritonavir therapy (whether used directly as a protease inhibitor or as a pharmacokinetic booster) alongside medications cleared by the inhibited metabolizing enzyme, specifically amiodarone or simvastatin.
- **WHY IT BREAKS:** Ritonavir inhibits the enzyme responsible for metabolizing other protease inhibitors and co-administered substrates, causing serious drug-drug interactions and risking arrhythmias, liver complications, pancreatitis, and allergic reactions.
- **PROOF:** Clinical serious-interaction contraindications for Norvir (ritonavir) co-administration with amiodarone and simvastatin during HAART, hepatitis C, and COVID-19 regimens. ([source](https://en.wikipedia.org/wiki/Ritonavir))

### `LAB-018` — pharma_pharmacovigilance_safety
- **DON'T:** DO NOT prescribe or administer rofecoxib (Vioxx) or other COX-2-selective or nonselective NSAIDs at high dosages for long durations without accounting for cardiovascular event risk.
- **WHEN (Context/Regime):** Long-term, high-dosage treatment of osteoarthritis, rheumatoid arthritis, or chronic pain with COX-2-selective (e.g., rofecoxib) or nonselective NSAIDs.
- **WHY IT BREAKS:** Sustained high-dose exposure to COX-2-selective and nonselective NSAIDs causes a dose- and duration-dependent elevation in serious adverse cardiovascular events, specifically heart attack and stroke.
- **PROOF:** Merck & Co.'s September 2004 Vioxx (rofecoxib) market withdrawal linked to 88,000–140,000 US cases of serious heart disease, and the 2005 and 2015 FDA memoranda on COX-2-selective and nonselective NSAID cardiovascular risk. ([source](https://en.wikipedia.org/wiki/Rofecoxib))

### `LAB-019` — pharma_pharmacovigilance_safety
- **DON'T:** NEVER withhold post-market clinical safety or cardiovascular risk disclosures from prescribing physicians and patients.
- **WHEN (Context/Regime):** Post-approval pharmacovigilance when accumulating evidence indicates serious dose- or duration-dependent organ/cardiovascular toxicity in a widely prescribed drug.
- **WHY IT BREAKS:** Suppressing risk information prevents clinicians from limiting dose/duration or switching patients off the drug, scaling preventable heart attacks and strokes across millions of exposed patients until disclosure forces total market withdrawal.
- **PROOF:** Merck & Co.'s five-year withholding of Vioxx (rofecoxib) cardiovascular risk data across >80 million prescribed patients worldwide, resulting in 88,000–140,000 US serious heart disease cases and the September 2004 withdrawal of a US$2.5B/year drug. ([source](https://en.wikipedia.org/wiki/Rofecoxib))

### `LAB-020` — pharma_regulatory_gmp
- **DON'T:** DO NOT authorize over-the-counter release or pregnancy-indicated marketing of sedatives or antiemetics without pre-market teratogenicity validation and regulatory safety monitoring.
- **WHEN (Context/Regime):** Regulatory approval and OTC/prescription scheduling of compounds intended for anxiety, sleep, or morning sickness in patients capable of pregnancy.
- **WHY IT BREAKS:** Permitting OTC access and pregnancy use based on unverified safety assumptions exposes large obstetric populations to single-dose teratogenesis before birth-defect clusters trigger market removal.
- **PROOF:** 1957 West German OTC release of Contergan (thalidomide) for anxiety, insomnia, and morning sickness, withdrawn across Europe in 1961 after 10,000–20,000 birth-defect casualties and catalyzing modern drug regulation. ([source](https://en.wikipedia.org/wiki/Thalidomide))

### `LAB-021` — pharma_teratogenicity_safety
- **DON'T:** NEVER administer thalidomide (Contergan, Distaval, Thalomid) in any dose—even a single dose—during pregnancy or for morning sickness.
- **WHEN (Context/Regime):** Any gestational exposure in a pregnant patient, regardless of dosage amount or single-dose administration.
- **WHY IT BREAKS:** Thalidomide is a human teratogen in which even a single dose disrupts fetal development, causing amelia (absent legs/arms), absence of bones, phocomelia (limb malformation), and severe eye, urinary tract, and heart defects with ~40% mortality around birth.
- **PROOF:** 1957–1961 European Contergan/thalidomide teratogenicity disaster, severely harming an estimated 10,000–20,000 infants (~40% perinatal mortality) while FDA reviewer Frances Oldham Kelsey blocked US market entry. ([source](https://en.wikipedia.org/wiki/Thalidomide))

### `LAB-022` — photostability_packaging
- **DON'T:** DO NOT expose photosensitive pharmaceuticals or materials to combined sunlight and atmospheric air, or to unshielded ultraviolet (UV) wavebands
- **WHEN (Context/Regime):** Manufacturing, storing, or handling light-sensitive compounds under ambient daylight, air, or any ultraviolet light waveband
- **WHY IT BREAKS:** Photons across all UV light wavebands act with atmospheric air to drive oxidative and hydrolytic chemical alteration (photodegradation), degrading material integrity.
- **PROOF:** Sunlight-and-air oxidation/hydrolysis and UV-waveband photodegradation destroying exposed materials ([source](https://en.wikipedia.org/wiki/Photodegradation))

### `LAB-023` — racemic_solid_state_formulation
- **DON'T:** DO NOT substitute an equimolar racemic mixture for a single pure enantiomer assuming equivalent bulk physical or chemical properties
- **WHEN (Context/Regime):** Formulating, crystallizing, or substituting an equal-part homogeneous mixture of both enantiomers in place of an enantiopure drug substance
- **WHY IT BREAKS:** A homogeneous 50:50 racemic mixture differs both chemically and physically from the isolated pure enantiomers, invalidating assumptions of identical physical or chemical behavior.
- **PROOF:** Homogeneous 50:50 racemic mixtures diverging chemically and physically from pure R/S enantiomers ([source](https://en.wikipedia.org/wiki/Chirality_%28chemistry%29))

### `LAB-024` — stability_qualification
- **DON'T:** DO NOT use infrared (IR) or thermal aging assays as a proxy to clear a product for photostability
- **WHEN (Context/Regime):** Qualifying material or drug shelf-life solely under heat or infrared exposure protocols without UV testing
- **WHY IT BREAKS:** Photodegradation excludes infrared and heat-driven aging while spanning all ultraviolet wavebands, so passing thermal/IR stress testing leaves UV-initiated oxidation and hydrolysis completely undetected.
- **PROOF:** Exclusion of infrared light and thermal aging from UV-waveband photodegradation mechanisms ([source](https://en.wikipedia.org/wiki/Photodegradation))

### `LAB-025` — stereochemical_assignment
- **DON'T:** DO NOT assume any organic compound with multiple stereogenic carbon centers is chiral and optically active
- **WHEN (Context/Regime):** Analyzing molecules containing two or more tetrahedral stereogenic carbons capable of adopting a symmetric conformation
- **WHY IT BREAKS:** If the stereocenters allow a conformation possessing an internal plane of symmetry or an inversion point, the molecule becomes superposable on its mirror image—yielding an achiral meso compound rather than a chiral isomer.
- **PROOF:** Multi-stereocenter meso compounds exhibiting achirality via internal plane of symmetry or inversion point ([source](https://en.wikipedia.org/wiki/Chirality_%28chemistry%29))

### `LAB-026` — teratogenic_contraindication
- **DON'T:** DO NOT prescribe or continue valsartan (angiotensin II receptor blocker) in pregnant or breastfeeding patients
- **WHEN (Context/Regime):** Managing hypertension, heart failure, or diabetic kidney disease in patients who are pregnant or breastfeeding
- **WHY IT BREAKS:** Angiotensin II receptor antagonism during pregnancy risks fetal harm and breastfeeding exposure is unsafe/not recommended, compounded by risks of hyperkalemia, renal impairment, hypotension, and angioedema.
- **PROOF:** Valsartan (Diovan) clinical contraindications for pregnancy fetal harm and breastfeeding avoidance ([source](https://en.wikipedia.org/wiki/Valsartan))

### `LAB-027` — toxicology_dose_escalation
- **DON'T:** DO NOT extrapolate maximum safe human doses directly from historical animal lethality ratios (LD50/ED50)
- **WHEN (Context/Regime):** Translating animal LD50/ED50 therapeutic index metrics into human dosing ceilings
- **WHY IT BREAKS:** For many drugs, severe and dose-limiting human toxicities occur at sublethal doses well below lethality, causing animal LD50/ED50 ratios to overestimate safe human exposure.
- **PROOF:** Sublethal severe human toxicities restricting maximum clinical drug doses below lethal dose thresholds ([source](https://en.wikipedia.org/wiki/Therapeutic_index))

### `LAB-028` — wetlab_contamination_biofilm
- **DON'T:** DO NOT dose planktonic bacterial contamination with sub-inhibitory concentrations of antibiotics.
- **WHEN (Context/Regime):** Antimicrobial treatment or decontamination of free-swimming planktonic bacteria when local antibiotic concentration falls below the inhibitory threshold.
- **WHY IT BREAKS:** Sub-inhibitory antibiotic stress triggers a phenotypic shift in gene regulation across large suites of genes, causing planktonic cells to adhere to surfaces and secrete an extracellular polymeric substance (EPS) hydrogel matrix (polysaccharides, proteins, lipids, DNA) that physically shields the community from antibiotics, toxins, desiccation, bacterivory, and host immune attack.
- **PROOF:** Sub-inhibitory antibiotic exposure drives planktonic-to-biofilm switching and hydrated EPS matrix formation on hospital/industrial surfaces and teeth (dental plaque causing tooth decay and gum disease). ([source](https://en.wikipedia.org/wiki/Biofilm))

### `LAB-029` — wetlab_contamination_mycoplasma
- **DON'T:** NEVER use beta-lactam antibiotics or cell-wall-synthesis inhibitors to prevent or eradicate Mycoplasma or Mollicutes contamination.
- **WHEN (Context/Regime):** Prophylactic antibiotic dosing or treatment targeting Mycoplasma or any member of class Mollicutes in culture or clinical infection.
- **WHY IT BREAKS:** Mycoplasma and all Mollicutes completely lack a peptidoglycan cell wall around their cell membrane, leaving beta-lactam antibiotics—which inhibit peptidoglycan cell-wall synthesis—without a molecular target and rendering the organisms naturally resistant.
- **PROOF:** Universal intrinsic beta-lactam resistance across the genus Mycoplasma and class Mollicutes (including clinically significant species reassigned to other Mollicutes genera in 2018). ([source](https://en.wikipedia.org/wiki/Mycoplasma))

## Tier A — Repeated Empirical Failure Modes & Postmortems (5)

### `LAB-030` — clinical_gastroenterology_safety
- **DON'T:** DO NOT prescribe ranitidine long-term for upper-GI symptoms without excluding gastric malignancy and monitoring for enteric infection
- **WHEN (Context/Regime):** Initiating H2 histamine receptor antagonist acid suppression in patients with undiagnosed peptic or reflux symptoms
- **WHY IT BREAKS:** Lowering gastric acid alleviates dyspeptic symptoms while masking underlying stomach cancer and increases susceptibility to Clostridioides difficile colitis and pneumonia.
- **PROOF:** Ranitidine safety profile associating H2 acid blockade with masked stomach cancer and increased Clostridioides difficile colitis risk ([source](https://en.wikipedia.org/wiki/Ranitidine))

### `LAB-031` — drug_repurposing
- **DON'T:** Do not default to developing a brand-new drug or product from scratch when an existing compound demonstrates a strong, marketable off-label effect.
- **WHEN (Context/Regime):** When clinical usage or testing of an existing pharmaceutical compound reveals an unexpected secondary physiological effect with broad demand.
- **WHY IT BREAKS:** Developing a novel drug from scratch imposes vastly higher R&D cost, failure risk, and timeline than repurposing an existing compound whose baseline formulation and safety profile are already established.
- **PROOF:** April Dunford ('Why Most B2B Positioning Fails — And How to Fix It'): Discussing Viagra—originally developed to treat heart conditions before patients reported vascular side effects—Dunford and host highlight that "it's way easier to repurpose a drug for another purpose than it is to develop a new one," noting Pfizer embraced and marketed the new indication nationally. ([source](https://www.youtube.com/watch?v=OMcDFjC_YPA))

### `LAB-032` — pharma_clinical_safety
- **DON'T:** DO NOT administer thalidomide to HIV-positive patients without monitoring HIV viral load and severe systemic toxicities.
- **WHEN (Context/Regime):** Thalidomide treatment for HIV-associated complications (aphthous ulcers, HIV-associated wasting syndrome, diarrhea, or Kaposi's sarcoma).
- **WHY IT BREAKS:** Thalidomide use in HIV-infected patients has been reported to increase HIV viral load alongside inducing severe adverse events including tumor lysis syndrome, blood clots, and peripheral neuropathy.
- **PROOF:** Clinical reports of increased HIV viral load in patients treated with thalidomide for HIV-associated aphthous ulcers, wasting syndrome, diarrhea, and Kaposi's sarcoma. ([source](https://en.wikipedia.org/wiki/Thalidomide))

### `LAB-033` — pk_pd_index_calculation
- **DON'T:** DO NOT confuse safety-based therapeutic index (TD50/ED50) with efficacy-based therapeutic index, or equate clinical administered-dose TI with development plasma-exposure TI
- **WHEN (Context/Regime):** Evaluating or comparing therapeutic index metrics between preclinical/development plasma-exposure models and clinical approved-indication dosing
- **WHY IT BREAKS:** Drug development computes TI from plasma exposure levels whereas clinical TI uses TD50/ED50 doses, and safety-based TI requires a higher ratio while efficacy-based TI requires a lower ratio—inverting interpretation if confused.
- **PROOF:** Opposite optimization directions of safety-based TI (higher preferable) versus efficacy-based TI (lower preferable) and dose vs plasma-exposure calculation bases ([source](https://en.wikipedia.org/wiki/Therapeutic_index))

### `LAB-034` — wetlab_contamination_biofilm
- **DON'T:** DO NOT apply planktonic-calibrated antibiotic killing or clearance assumptions to surface-adherent microbial colonies.
- **WHEN (Context/Regime):** Eradicating bacteria already embedded in a three-dimensional surface-attached biofilm on biotic tissues or abiotic equipment surfaces.
- **WHY IT BREAKS:** Biofilm cells are physiologically distinct from planktonic cells of the same organism and sit inside a water-retaining polymeric EPS hydrogel that acts as a physical barrier against toxins, antibiotics, bacterivory, and host immune defenses while sharing nutrients internally.
- **PROOF:** Physiological resistance and EPS barrier behavior of surface-bound biofilm communities versus planktonic cells in hospital, industrial, and oral plaque settings. ([source](https://en.wikipedia.org/wiki/Biofilm))
