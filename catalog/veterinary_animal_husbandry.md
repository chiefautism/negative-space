# Veterinary Medicine, Pets & Livestock — Negative-Space Constraints (`42` verified)

> Xylitol dog lethality, lilies/permethrin cat fatality, bloat/GDV, equine laminitis & biosecurity  
> **Compressed constraints:** `42` | **Back to:** [README.md](../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (23)

### `VET-001` — aquaculture_and_aquatic_ecotoxicology
- **DON'T:** NEVER spray, apply, or discharge permethrin near fish, shrimp, or aquatic aquaculture systems.
- **WHEN (Context/Regime):** Using permethrin sprays, nets, or agricultural treatments adjacent to fish ponds, tanks, waterways, or shrimp habitats.
- **WHY IT BREAKS:** Permethrin disrupts arthropod neuronal function (killing shrimp as well as insects, lice, and mites) and is directly highly toxic to fish at environmental exposure levels.
- **PROOF:** Acute permethrin neurotoxicity in fish and arthropods (including shrimp) despite low avian/non-feline mammalian toxicity. ([source](https://en.wikipedia.org/wiki/Permethrin))

### `VET-002` — aquaculture_water_chemistry
- **DON'T:** NEVER stock a newly set-up aquarium to full fish capacity immediately before establishing ammonia-oxidizing bacteria.
- **WHEN (Context/Regime):** Newly filled aquariums lacking established Nitrosospira and Nitrosomonas bacterial populations.
- **WHY IT BREAKS:** Fish excrete ammonia as nitrogenous waste; without ammonia-oxidizing bacteria (AOB) to convert ammonia into less toxic nitrogen compounds, NH3/NH4+ accumulates to >= 0.25 mg/L and damages fish gills.
- **PROOF:** New-tank ammonia poisoning and gill damage (>= 0.25 mg/L NH3) ([source](https://en.wikipedia.org/wiki/Ammonia_poisoning))

### `VET-003` — aquaculture_water_chemistry
- **DON'T:** DO NOT allow water pH to rise in aquariums with detectable ammonia (NH3/NH4+), nor tolerate chronic non-zero trace ammonia levels.
- **WHEN (Context/Regime):** Any fish tank with NH3/NH4+ levels above the ideal target of 0 mg/L (acute gill damage starts at 0.25 mg/L).
- **WHY IT BREAKS:** Ammonia is a base that is only stabilized in acidic water; rising pH accompanies and worsens ammonia toxicity, damaging gills at 0.25 mg/L while trace amounts cause cumulative harm over time.
- **PROOF:** pH-exacerbated ammonia gill toxicity at >= 0.25 mg/L and chronic trace ammonia injury ([source](https://en.wikipedia.org/wiki/Ammonia_poisoning))

### `VET-004` — canine_cardiopulmonary
- **DON'T:** DO NOT leave canine Dirofilaria immitis infection untreated or delay heartworm intervention in mosquito-endemic zones.
- **WHEN (Context/Regime):** Dogs and susceptible mammals exposed to Aedes, Culex, Anopheles, or Mansonia mosquito vectors.
- **WHY IT BREAKS:** Adult heartworms lodge in the pulmonary arterial system and heart, causing progressive damage to lung vessels and tissues that culminates in fatal secondary congestive heart failure.
- **PROOF:** Canine dirofilariasis progressing to fatal secondary congestive heart failure ([source](https://en.wikipedia.org/wiki/Dirofilaria_immitis))

### `VET-005` — canine_emergency_surgery
- **DON'T:** NEVER dismiss acute gastric gas distension ("bloat") in a deep-chested or large-breed dog as benign post-eating distension or delay emergency surgery.
- **WHEN (Context/Regime):** Deep-chested or large-breed dogs (and rarely cats or guinea pigs) presenting with acute gastric overstretching by gas.
- **WHY IT BREAKS:** In Gastric Dilatation Volvulus, the gas-distended stomach rotates, mechanically compressing both the diaphragm and the caudal vena cava, rapidly precipitating fatal respiratory and circulatory collapse even with treatment (10–60% mortality; 15–33% with surgery).
- **PROOF:** Canine Gastric Dilatation Volvulus (GDV / gastric torsion) cardiopulmonary collapse (10–60% treated mortality; 15–33% surgical mortality). ([source](https://en.wikipedia.org/wiki/Gastric_dilatation_volvulus))

### `VET-006` — canine_toxicology
- **DON'T:** NEVER feed grapes or raisins to dogs in any form.
- **WHEN (Context/Regime):** Any canine ingestion of fresh grapes or dried raisins.
- **WHY IT BREAKS:** Grape and raisin consumption triggers rapid-onset acute kidney injury with anuria (complete lack of urine production) and high risk of fatal renal failure.
- **PROOF:** ASPCA Animal Poison Control Center (APCC) grape and raisin toxicosis cohort (140 cases in 2003–2004, 50 symptomatic, 7 deaths) ([source](https://en.wikipedia.org/wiki/Grape_toxicity_in_dogs))

### `VET-007` — canine_toxicology
- **DON'T:** NEVER give dogs foods, doughs, or sauces containing cream of tartar or tamarind.
- **WHEN (Context/Regime):** Canine dietary exposure to cream of tartar or tamarind (tartaric acid and tartrate sources).
- **WHY IT BREAKS:** Dogs exhibit identical acute kidney injury symptoms and renal pathological lesions after ingesting cream of tartar or tamarind as after eating grapes or raisins.
- **PROOF:** Tartaric acid / tartrate-induced canine acute kidney injury matching grape/raisin pathology ([source](https://en.wikipedia.org/wiki/Grape_toxicity_in_dogs))

### `VET-008` — equine_and_bovine_podiatry
- **DON'T:** NEVER ignore early foot tenderness, elevated digital pulses, or warm hooves in horses or cattle by continuing weight-bearing work without intervention.
- **WHEN (Context/Regime):** Horses or cattle presenting with early foot tenderness, increased digital pulses, and elevated hoof temperature.
- **WHY IT BREAKS:** Progressive inflammation of the hoof laminae destroys laminar support of the distal phalanx, leading to severe founder where the coffin bone perforates through the hoof sole or the animal cannot stand, often requiring euthanasia.
- **PROOF:** Equine and bovine laminitis progression to founder (coffin bone perforation through the sole of the hoof and euthanasia). ([source](https://en.wikipedia.org/wiki/Laminitis))

### `VET-009` — feedlot_cattle_nutrition
- **DON'T:** NEVER feed feedlot cattle a diet with an excessively high proportion of cereal grain without bloat control.
- **WHEN (Context/Regime):** Formulating high-grain finishing rations for feedlot cattle.
- **WHY IT BREAKS:** High proportions of rapidly fermentable cereal grain drive excessive microbial gas production trapped within fermenting digesta foam (primary frothy ruminal tympany), preventing eructation and causing fatal respiratory/circulatory distress in 3–4 hours.
- **PROOF:** Feedlot cereal-grain primary frothy ruminal tympany (dyspnea, bilateral abdominal distension, 3–4 hour lethality). ([source](https://en.wikipedia.org/wiki/Ruminal_tympany))

### `VET-010` — feline_toxicology
- **DON'T:** NEVER apply permethrin insecticides, creams, or lotions to cats or expose cats to permethrin-treated surfaces or animals.
- **WHEN (Context/Regime):** Treating ectoparasites or insects in environments with cats, even when using permethrin formulations of low toxicity to dogs, birds, or humans (>2 months old).
- **WHY IT BREAKS:** Permethrin is a pyrethroid that disrupts neuronal function; cats have a much slower metabolism than other mammals, preventing timely detoxification and producing severe pyrethroid neurotoxicity.
- **PROOF:** Feline permethrin (pyrethroid) neurotoxicity resulting from slow feline metabolic clearance. ([source](https://en.wikipedia.org/wiki/Permethrin))

### `VET-011` — livestock_fomite_biosecurity
- **DON'T:** NEVER transfer uncleaned farming equipment, vehicles, clothing, animal feed, pets, or recently exposed humans from FMD-affected premises to clean ungulate farms.
- **WHEN (Context/Regime):** Moving machinery, transport vehicles, personnel, companion animals, or feed between premises housing >70 susceptible even-toed ungulate species (note: horses are not susceptible).
- **WHY IT BREAKS:** FMDV is highly infectious via aerosols and contaminated equipment, vehicles, clothing, feed, and pets, and humans can harbor and transmit the virus for a couple of days despite rarely developing mild symptoms.
- **PROOF:** Foot-and-mouth disease mechanical fomite, pet, airborne, and transient human-carriage outbreak transmission across cloven-hoofed livestock. ([source](https://en.wikipedia.org/wiki/Foot-and-mouth_disease))

### `VET-012` — livestock_pharmacology
- **DON'T:** NEVER administer sub-therapeutic doses of medically important antibiotics in livestock feed or water to promote growth or improve feed efficiency.
- **WHEN (Context/Regime):** Commercial farm-animal feed and water supplementation regimes.
- **WHY IT BREAKS:** Sub-therapeutic dosing in livestock (which consumes an estimated 73% of global antimicrobials) selects for drug-resistant bacteria across animals and the environment, eroding treatment efficacy in both veterinary and human medicine.
- **PROOF:** Antimicrobial resistance selection prompting the 2006 EU ban and 1 January 2017 US FDA ban on antibiotic growth promotion ([source](https://en.wikipedia.org/wiki/Antibiotic_use_in_livestock))

### `VET-013` — livestock_quarantine_and_movement
- **DON'T:** NEVER move or commingle asymptomatic FMD-exposed even-toed ungulates or clinically recovered cattle into susceptible herds.
- **WHEN (Context/Regime):** Transporting or introducing cattle, sheep, goats, pigs, or other susceptible even-toed ungulates during the 2-day to 2-week incubation window or after recovery from Foot-and-mouth disease.
- **WHY IT BREAKS:** FMDV-infected animals become infectious before oral/hoof blisters and fever develop, and recovered animals—particularly cattle—can continue carrying and shedding FMDV for years after recovery.
- **PROOF:** Foot-and-mouth disease pre-symptomatic shedding and multi-year persistent FMDV carrier state in recovered cattle. ([source](https://en.wikipedia.org/wiki/Foot-and-mouth_disease))

### `VET-014` — poultry_and_dairy_biosecurity
- **DON'T:** NEVER allow poultry flocks or personnel to contact wild aquatic birds, contaminated surfaces, or improperly prepared animal byproducts (including infected cow milk).
- **WHEN (Context/Regime):** Managing domestic poultry farms, dairy herds, or animal byproduct processing during influenza A circulation.
- **WHY IT BREAKS:** Influenza A is enzootic in wild aquatic birds and is shed in avian saliva, mucus, and feces as well as mammalian respiratory secretions and cow milk, enabling rapid flock spread and mammalian/human infection via contaminated surfaces or improperly prepared byproducts.
- **PROOF:** Enzootic wild aquatic bird spillover, cow-milk viral shedding, fomite/byproduct human infections, and ~500 million farmed birds culled for A/H5N1 containment. ([source](https://en.wikipedia.org/wiki/Avian_influenza))

### `VET-015` — ruminant_emergency_triage
- **DON'T:** NEVER delay emergency intervention when cattle show left-sided abdominal distension and dyspnea, and NEVER treat free-gas bloat as purely dietary foam without checking for esophageal blockage.
- **WHEN (Context/Regime):** Triaging ruminants with acute left-sided (or progressing bilateral) abdominal distension, dyspnea, and severe distress.
- **WHY IT BREAKS:** Once ruminal gas accumulation progresses to right-sided abdominal distension, cattle die within 3–4 hours of symptom onset; additionally, secondary (free-gas) bloat stems from physical esophageal blockage trapping gas rather than fermentation foam.
- **PROOF:** Bovine ruminal tympany 3–4 hour lethality post-onset and mechanistic distinction between frothy bloat and esophageal-obstruction free-gas bloat. ([source](https://en.wikipedia.org/wiki/Ruminal_tympany))

### `VET-016` — ruminant_feed_safety
- **DON'T:** NEVER feed meat-and-bone meal containing cattle remains or scrapie-infected sheep products to cattle or young dairy calves.
- **WHEN (Context/Regime):** Formulating rations or protein supplements for cattle and young dairy calves.
- **WHY IT BREAKS:** Misfolded prion proteins in rendered remains from spontaneous-BSE cattle or scrapie-infected sheep transmit transmissible spongiform encephalopathy, causing progressive brain vacuolation (spongy holes), reduced brain mass, and universally fatal neurodegeneration.
- **PROOF:** 1980s–1990s UK Bovine Spongiform Encephalopathy (BSE) epidemic (>184,000 UK cattle diagnosed 1986–2015, ~4 million cows killed, and 233 human vCJD cases globally by 2024). ([source](https://en.wikipedia.org/wiki/Bovine_spongiform_encephalopathy))

### `VET-017` — ruminant_pasture_management
- **DON'T:** NEVER turn cattle out to gorge on easily fermenting bloat-prone legumes—specifically alfalfa, red clover, or white clover—without bloat mitigation.
- **WHEN (Context/Regime):** Grazing cattle on lush legume pastures instead of non-bloating legumes (sainfoin, birdsfoot trefoil, or cicer milkvetch).
- **WHY IT BREAKS:** Rapid microbial fermentation of alfalfa, red clover, and white clover traps fermentation gas inside stable rumen foam (frothy bloat) that cannot be expelled by eructation (burping), causing left-then-right abdominal distension, dyspnea, and death within 3–4 hours.
- **PROOF:** Bovine primary frothy ruminal tympany on alfalfa, red clover, and white clover pastures (death within 3–4 hours of symptom onset). ([source](https://en.wikipedia.org/wiki/Ruminal_tympany))

### `VET-018` — slaughter_and_feed_chain_biosecurity
- **DON'T:** NEVER allow cattle older than 30 months (without mandatory testing) or specified risk material (nervous/brain tissue of concern) into human food, livestock feed, or pet food.
- **WHEN (Context/Regime):** Slaughtering or rendering cattle >30 months old or handling specified risk material tissues for human food, animal feed, or pet food.
- **WHY IT BREAKS:** Older cattle (>30 months) and specified risk material tissues can harbor infectious BSE prions prior to clinical onset and transmit fatal BSE to livestock/pets or variant Creutzfeldt–Jakob disease (vCJD) to humans.
- **PROOF:** UK >30-month food/feed ban, continental European >30-month testing mandate, and North American specified risk material ban in animal and pet food. ([source](https://en.wikipedia.org/wiki/Bovine_spongiform_encephalopathy))

### `VET-019` — swine_biosecurity
- **DON'T:** NEVER introduce naive domestic pigs into territories or enclosures overlapping with warthogs, bushpigs, or soft ticks of the genus Ornithodoros.
- **WHEN (Context/Regime):** Domestic swine husbandry in ASFV-endemic regions (such as sub-Saharan Africa) with wild African suids and argasid ticks.
- **WHY IT BREAKS:** ASFV spills over from natural sylvatic cycles into domestic pigs, causing acute hemorrhagic fever with high mortality and death within as little as one week of infection.
- **PROOF:** African swine fever (ASF) emergence upon European settler introduction of domestic pigs into ASFV-endemic Africa ([source](https://en.wikipedia.org/wiki/African_swine_fever_virus))

### `VET-020` — swine_biosecurity
- **DON'T:** DO NOT clear warthogs, bushpigs, or Ornithodoros soft ticks as free of African swine fever virus based on the absence of outward clinical signs.
- **WHEN (Context/Regime):** Biosecurity screening of wild suids and tick vectors adjacent to domestic swine facilities.
- **WHY IT BREAKS:** Warthogs, bushpigs, and Ornithodoros soft ticks maintain persistent ASFV infection with no outward signs of disease, acting as silent reservoirs and vectors.
- **PROOF:** Asymptomatic persistent ASFV carriage in warthogs, bushpigs, and Ornithodoros soft ticks ([source](https://en.wikipedia.org/wiki/African_swine_fever_virus))

### `VET-021` — zoonotic_exposure_assessment
- **DON'T:** NEVER dismiss non-bite mucous membrane contact with saliva—or exposure to tears or nervous tissue—from a suspect mammal as zero-risk for rabies.
- **WHEN (Context/Regime):** Evaluating veterinary, animal-handling, or human exposures where saliva contacts eyes, mouth, or nose, or when handling tears or nervous tissue without a bite or scratch.
- **WHY IT BREAKS:** Lyssaviruses in saliva, tears, and nervous tissue penetrate mucosal surfaces (eyes, mouth, nose) in the absence of skin puncture and travel along peripheral nerves to the central nervous system.
- **PROOF:** Non-bite mucosal, tear, and nervous-tissue lyssavirus transmission causing fatal rabies encephalitis. ([source](https://en.wikipedia.org/wiki/Rabies))

### `VET-022` — zoonotic_post_exposure_prophylaxis
- **DON'T:** NEVER wait for clinical symptoms or diagnostic test confirmation before administering rabies vaccine and rabies immunoglobulin after suspected exposure.
- **WHEN (Context/Regime):** Managing any human or animal following exposure to a rabid or suspect-rabid mammal prior to neurological signs.
- **WHY IT BREAKS:** Rabies can be diagnosed only after symptom onset (fever, paresthesia, excitation, hydrophobia, paralysis, confusion), by which point lyssavirus brain inflammation is virtually always fatal and post-exposure vaccine/immunoglobulin can no longer prevent death.
- **PROOF:** Virtually 100% fatal clinical rabies encephalitis and impossibility of antemortem diagnosis before symptom onset. ([source](https://en.wikipedia.org/wiki/Rabies))

### `VET-023` — zoonotic_virology
- **DON'T:** DO NOT allow co-circulation or unprotected interface between human influenza strains and avian or swine reservoirs, nor dismiss animal influenza viruses as low pandemic risk because direct animal-to-human transmission is rare.
- **WHEN (Context/Regime):** Avian or swine influenza viruses circulating in agricultural or wildlife interfaces alongside human influenza strains.
- **WHY IT BREAKS:** Although animal influenza viruses rarely transmit efficiently to or among humans on their own, avian and swine influenza viruses carry high zoonotic potential and can recombine with human flu strains to generate pandemic viruses.
- **PROOF:** 2009 swine flu pandemic triggered by influenza strain recombination ([source](https://en.wikipedia.org/wiki/Zoonosis))

## Tier A — Repeated Empirical Failure Modes & Postmortems (11)

### `VET-024` — animal_breeding_genetics
- **DON'T:** DO NOT mate closely related individuals repeatedly within a small or bottlenecked animal breeding population without introducing genetic diversity.
- **WHEN (Context/Regime):** Small captive, livestock, or conservation breeding populations recovering from a population bottleneck.
- **WHY IT BREAKS:** Inbreeding increases genetic similarity, amplifying deleterious genes and stripping overall genetic variation, which depresses survival, reproductive fitness, and evolutionary adaptability.
- **PROOF:** Inbreeding depression following population bottlenecks ([source](https://en.wikipedia.org/wiki/Inbreeding_depression))

### `VET-025` — biosecurity
- **DON'T:** DO NOT expose susceptible livestock, companion animals, or wildlife to infected human handlers under the assumption that zoonotic transmission only flows from animals to humans.
- **WHEN (Context/Regime):** Infected humans in direct respiratory, saliva, or close-contact proximity to susceptible non-human hosts.
- **WHY IT BREAKS:** Transmission is bidirectional; humans can transmit pathogens back into non-human animals (reverse zoonosis / anthroponosis), seeding animal infection cycles.
- **PROOF:** Reverse zoonosis (anthroponosis) ([source](https://en.wikipedia.org/wiki/Zoonosis))

### `VET-026` — lactation_mammary_medicine
- **DON'T:** DO NOT discontinue breastfeeding or milk evacuation, nor initiate abrupt weaning, during uncomplicated acute mastitis.
- **WHEN (Context/Regime):** Rapid-onset mastitis within the first few months post-delivery presenting with local pain, redness, fever, and soreness.
- **WHY IT BREAKS:** Emptying the breast/udder is essential for healing; weaning and retained milk are primary risk factors that escalate inflammation and predispose to Staphylococcus aureus abscess formation.
- **PROOF:** Lactational mastitis worsening and mammary abscess formation from milk stasis ([source](https://en.wikipedia.org/wiki/Mastitis))

### `VET-027` — lactation_mammary_medicine
- **DON'T:** DO NOT rely solely on external clinical inspection to rule out a mammary abscess during severe or persistent bacterial mastitis.
- **WHEN (Context/Regime):** Rapid-onset infectious mastitis (most commonly Staphylococcus aureus) unresponsive to conservative emptying alone.
- **WHY IT BREAKS:** Bacterial mastitis frequently complicates into localized abscess formation that requires ultrasound imaging for detection alongside targeted anti-staphylococcal therapy such as flucloxacillin.
- **PROOF:** Staphylococcus aureus mastitis progressing to deep abscess formation requiring ultrasound and flucloxacillin ([source](https://en.wikipedia.org/wiki/Mastitis))

### `VET-028` — livestock_stewardship
- **DON'T:** DO NOT use medically important antibiotics indiscriminately for routine herd prophylaxis when therapeutic or targeted metaphylactic indications are absent.
- **WHEN (Context/Regime):** High-density livestock operations managing healthy herds or environmental runoff zones.
- **WHY IT BREAKS:** Irresponsible prophylactic overuse elevates environmental antibiotic residues and resistant bacteria, threatening loss of effective antibiotics for fatal bacterial diseases in humans and animals.
- **PROOF:** WHO 2017 antimicrobial reduction warning and projected 67% agricultural antibiotic rise (2010–2030) ([source](https://en.wikipedia.org/wiki/Antibiotic_use_in_livestock))

### `VET-029` — livestock_vaccination_and_diagnostics
- **DON'T:** NEVER administer an FMD vaccine without matching the circulating serotype, assume immunity lasts longer than 4–6 months, or rely on standard diagnostic assays without accounting for vaccine interference.
- **WHEN (Context/Regime):** Conducting Foot-and-mouth disease immunization and post-vaccination herd testing/surveillance in cattle, sheep, goats, or pigs.
- **WHY IT BREAKS:** Seven distinct FMDV serotypes require serotype-matched vaccines, vaccine protection wanes after 4 to 6 months, and prior vaccination renders certain diagnostic methods inaccurate, obscuring true infection status.
- **PROOF:** Seven-serotype FMDV vaccine specificity failure, 4–6 month immunity decay, and post-vaccination ELISA/diagnostic inaccuracy. ([source](https://en.wikipedia.org/wiki/Foot-and-mouth_disease))

### `VET-030` — neonatal_and_young_stock_triage
- **DON'T:** NEVER extrapolate low adult FMD mortality to young stock or treat clinical FMD expecting an antiviral cure.
- **WHEN (Context/Regime):** Triaging FMD outbreaks in herds containing young cattle, sheep, goats, or pigs, or planning clinical therapy for infected animals.
- **WHY IT BREAKS:** Although death is uncommon in adults, FMD can kill 25% of young animals in certain species, and once infected there is no specific cure (only secondary bacterial infections can be treated), alongside miscarriage and lost milk production.
- **PROOF:** Foot-and-mouth disease 25% juvenile mortality rate in certain species, miscarriage, decreased milk output, and lack of specific antiviral cure. ([source](https://en.wikipedia.org/wiki/Foot-and-mouth_disease))

### `VET-031` — rabies_wound_decontamination
- **DON'T:** NEVER omit immediate 15-minute wound washing with soap and water, povidone-iodine, or detergent after a mammal bite or scratch at risk for rabies.
- **WHEN (Context/Regime):** Immediate first aid for any bite or scratch from a dog, bat, or suspect mammal before administering rabies vaccine/immunoglobulin.
- **WHY IT BREAKS:** Failure to wash the wound for 15 minutes with soap and water, povidone-iodine, or detergent leaves lyssavirus at the entry site to invade peripheral nerves and ascend to the brain.
- **PROOF:** Rabies post-exposure 15-minute soap-and-water, povidone-iodine, or detergent wound-decontamination protocol. ([source](https://en.wikipedia.org/wiki/Rabies))

### `VET-032` — swine_reproduction
- **DON'T:** DO NOT exclude porcine parvovirus from the differential diagnosis of swine herd infertility because breeding pigs lack the severe systemic illness typical of canine or feline parvovirus.
- **WHEN (Context/Regime):** Breeding swine herds presenting with unexplained infertility or reproductive failure.
- **WHY IT BREAKS:** While canine and feline parvoviruses cause severe systemic disease in dogs and cats, porcine parvovirus primarily manifests as a major cause of infertility in pigs after ssDNA viral entry and replication in dividing host cells.
- **PROOF:** Porcine parvovirus-induced swine infertility ([source](https://en.wikipedia.org/wiki/Parvoviridae))

### `VET-033` — veterinary_parasitology
- **DON'T:** DO NOT restrict Dirofilaria immitis screening and mosquito-vector protection solely to domestic dogs.
- **WHEN (Context/Regime):** Cats, ferrets, captive seals, sea lions, and wild carnivores housed in areas with Aedes, Culex, Anopheles, or Mansonia mosquitoes.
- **WHY IT BREAKS:** Although the dog is the definitive host, all four mosquito genera transmit infective D. immitis across cats, ferrets, pinnipeds, and rarely humans, risking pulmonary vascular injury and heart failure.
- **PROOF:** Cross-species dirofilariasis in cats, ferrets, seals, sea lions, and humans ([source](https://en.wikipedia.org/wiki/Dirofilaria_immitis))

### `VET-034` — zoonotic_virology
- **DON'T:** DO NOT assume a non-human animal reservoir virus is biologically contained solely because it does not currently replicate in human cells.
- **WHEN (Context/Regime):** Non-human viruses whose host genetics compatibility requires only a few mutations to begin replicating in human cells.
- **WHY IT BREAKS:** Required combinations of mutations can arise randomly inside the natural animal reservoir, enabling sudden viral replication in human cells.
- **PROOF:** Zoonotic spillover from natural viral reservoirs (61% of 1,415 known human pathogens are zoonotic) ([source](https://en.wikipedia.org/wiki/Zoonosis))

## Tier B — Behavioral, Cognitive & Social Failure Mechanics (8)

### `VET-035` — canine_cardiopulmonary
- **DON'T:** DO NOT evaluate heartworm disease pathology exclusively within the cardiac chambers while neglecting the pulmonary arterial vasculature.
- **WHEN (Context/Regime):** Clinical workup of suspected or confirmed Dirofilaria immitis infection prior to overt congestive heart failure.
- **WHY IT BREAKS:** Adult heartworms routinely reside in the pulmonary arterial system (lung arteries) as well as the heart, inflicting major damage on lung vessels and parenchyma before secondary heart failure develops.
- **PROOF:** Pulmonary arterial colonization and lung tissue injury in dirofilariasis ([source](https://en.wikipedia.org/wiki/Dirofilaria_immitis))

### `VET-036` — lactation_mammary_medicine
- **DON'T:** DO NOT attribute mastitis directly to breast-pump usage as a primary cause while leaving poor latch, cracked nipples, or weaning stasis uncorrected.
- **WHEN (Context/Regime):** Postpartum mastitis assessment in pumping individuals with concurrent nipple trauma or incomplete milk drainage.
- **WHY IT BREAKS:** Breast-pump use has only an indirect association with mastitis, whereas poor latch, cracked nipples, and weaning are the actual drivers of Staphylococcus aureus entry and inflammatory stasis.
- **PROOF:** Indirect pump association vs. mechanical latch/nipple-trauma/weaning etiology in mastitis ([source](https://en.wikipedia.org/wiki/Mastitis))

### `VET-037` — poultry_and_cross_species_virology
- **DON'T:** NEVER treat an avian influenza strain classified as low pathogenic (LPAI) as low-risk or asymptomatic in non-chicken birds or mammals.
- **WHEN (Context/Regime):** Assessing virulence, quarantine, or spillover risk for an influenza A strain designated LPAI outside of domestic chickens.
- **WHY IT BREAKS:** LPAI versus HPAI classification is calibrated strictly to symptom severity in domestic chickens and does not predict clinical severity in other avian or mammalian hosts.
- **PROOF:** Cross-species LPAI/HPAI severity mismatch in influenza A (including A/H5N1 outbreaks totaling ~500 million farmed birds slaughtered). ([source](https://en.wikipedia.org/wiki/Avian_influenza))

### `VET-038` — prion_disease_surveillance
- **DON'T:** NEVER clear exposed cattle cohorts of BSE infection based on normal gait, weight, or behavior during the first few years post-exposure.
- **WHEN (Context/Regime):** Tracing feed-exposed cattle cohorts within 4–5 years of suspected prion exposure while animals appear clinically normal.
- **WHY IT BREAKS:** BSE has a prolonged subclinical incubation of approximately 4 to 5 years before abnormal behavior, trouble walking, and weight loss emerge, after which death occurs within weeks to months.
- **PROOF:** WHO 2002 BSE latency characterization (4–5 year incubation preceding weeks-to-months terminal decline). ([source](https://en.wikipedia.org/wiki/Bovine_spongiform_encephalopathy))

### `VET-039` — rabies_incubation_and_reservoir_bias
- **DON'T:** NEVER clear a rabies exposure after a short (<1–3 month) observation window, and NEVER assume low rabies risk in the Americas based on absence of dog bites.
- **WHEN (Context/Regime):** Evaluating post-exposure incubation timelines or regional mammalian vector risk (Americas vs. canine-rabies-endemic countries).
- **WHY IT BREAKS:** Incubation scales with peripheral nerve distance to the CNS—typically 1–3 months but ranging from <1 week to >1 year—and while dogs drive >99% of human rabies in canine-endemic regions, bat bites are the primary human source in the Americas (<5% from dogs).
- **PROOF:** Peripheral-nerve transit incubation variability (<1 week to >1 year) and Americas bat-reservoir predominance (<5% canine vs. >99% canine in endemic regions). ([source](https://en.wikipedia.org/wiki/Rabies))

### `VET-040` — veterinary_diagnostics
- **DON'T:** DO NOT rule out arthropod-vector transmission when tracing a swine outbreak solely because the causative agent has a double-stranded DNA genome.
- **WHEN (Context/Regime):** Epidemiological source-tracing of large cytoplasmic double-stranded DNA viral hemorrhagic fever in pigs.
- **WHY IT BREAKS:** ASFV replicates in the host cytoplasm and is the only known double-stranded DNA virus transmitted by arthropods (Ornithodoros soft ticks), sustaining vector-borne reinfection.
- **PROOF:** African swine fever virus (unique known arthropod-transmitted dsDNA virus in Asfarviridae) ([source](https://en.wikipedia.org/wiki/African_swine_fever_virus))

### `VET-041` — veterinary_diagnostics
- **DON'T:** DO NOT exclude African swine fever virus from the differential diagnosis of fatal swine hemorrhagic fever because exposed farm workers remain healthy.
- **WHEN (Context/Regime):** High-mortality hemorrhagic fever killing domestic pigs within a week while human handlers show zero clinical illness.
- **WHY IT BREAKS:** ASFV causes lethal hemorrhagic fever in domestic pigs but does not cause disease in humans, so absence of human symptoms does not rule out ASFV.
- **PROOF:** Non-zoonotic host restriction of African swine fever virus (ASFV) ([source](https://en.wikipedia.org/wiki/African_swine_fever_virus))

### `VET-042` — veterinary_emergency
- **DON'T:** DO NOT withhold emergency decontamination or renal monitoring after canine grape or raisin ingestion on the grounds that the toxic mechanism is unconfirmed.
- **WHEN (Context/Regime):** Confirmed or suspected canine ingestion of grapes or raisins prior to anuria onset.
- **WHY IT BREAKS:** Even though the exact toxic mechanism remains formally unresolved (with tartaric acid/tartrate as a leading hypothesis), clinical progression to anuric acute kidney injury is rapid and frequently fatal.
- **PROOF:** 14% mortality among symptomatic APCC grape/raisin toxicosis dogs (7 deaths out of 50 symptomatic cases) ([source](https://en.wikipedia.org/wiki/Grape_toxicity_in_dogs))
