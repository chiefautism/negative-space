# Clinical Trials & Medicine (`162` walls · `16` code-provable [9.9%] · `146` informal-only · `41` Diamond S3)

> Terminated Phase 3 trials, FDA drug recalls, surrogate endpoints & biases  
> Pillar: [Biology, Medicine & Human Dynamics](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (121)

### `BIO-005` — clinical_trial_covariate_adjustment (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do not use standard unpenalized maximum likelihood estimation in canonical generalized linear models for g-computation covariate adjustment when the sample size or event count is small relative to the number of covariates.
- **WHEN:** When estimating unconditional treatment effects via g-computation in randomized clinical trials or subgroup analyses with small sample sizes or sparse events relative to covariate dimensionality.
- **WHY:** Under small sample sizes or low event counts relative to covariates, canonical GLM maximum likelihood estimators may fail to exist or produce unbounded/biased nuisance estimates, causing regression model fitting to fail entirely.
- **PROOF:** arXiv paper "Bias reduction in g-computation for covariate adjustment in randomized clinical trials" (2509.07369v2) shows standard g-computation fails to fit a regression model in a small RCT subgroup reanalysis due to MLE nonexistence, whereas generalized Oaxaca-Blinder estimators with modified MLE or Firth correction guarantee bounded estimates. ([source](http://arxiv.org/abs/2509.07369v2))

### `BIO-008` — cluster_randomized_trials (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do NOT run an intention-to-treat (ITT) analysis on the recruited sample of a cluster randomized trial to estimate either the overall-population ATE or the recruited-population ATE when recruitment is post-randomization and unblinded.
- **WHEN:** Cluster randomized trials where patients are recruited after cluster randomization and recruiters or patients are unblinded to treatment assignment.
- **WHY:** Unblinded post-randomization recruitment causes differential enrollment and systematic baseline differences between intervention and control arms, inducing post-randomization selection bias that invalidates ITT estimates for both the overall-population and recruited-population ATEs.
- **PROOF:** arXiv paper 'Clarifying Selection Bias in Cluster Randomized Trials: Estimands and Estimation' (arXiv:2107.07967v3) proves via principal stratification and simulation studies that ITT on the recruited sample yields biased estimates of both ATE estimands under post-randomization selection. ([source](http://arxiv.org/abs/2107.07967v3))

### `BIO-009` — cluster_randomized_trials (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do NOT treat the recruited-population ATE and overall-population ATE as equal—or attempt to estimate the overall-population ATE without non-recruited subject data—when treatment effects are heterogeneous across principal strata.
- **WHEN:** Analyzing cluster randomized trials with post-randomization selection bias when no additional data on non-recruited subjects are available.
- **WHY:** When treatment effects vary across principal strata, the recruited-population ATE differs from the overall-population ATE; without data on non-recruited individuals, the overall-population ATE is generally non-estimable and even the recruited-population ATE cannot be identified unless effects are homogeneous across principal strata.
- **PROOF:** arXiv paper 'Clarifying Selection Bias in Cluster Randomized Trials: Estimands and Estimation' (arXiv:2107.07967v3) derives analytical principal-stratum formulas showing the two ATEs diverge under effect heterogeneity and that without non-recruited subject data, the overall ATE is generally not estimable and the recruited ATE requires effect homogeneity. ([source](http://arxiv.org/abs/2107.07967v3))

### `BIO-010` — cluster_randomized_trials (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do NOT rely on multivariable regression covariate adjustment to eliminate post-randomization selection bias in cluster randomized trials under heterogeneous treatment effects across principal strata.
- **WHEN:** Applying standard multivariable covariate adjustment to recruited-sample data in cluster randomized trials experiencing differential post-randomization recruitment.
- **WHY:** Standard covariate adjustment only removes selection bias to the extent that treatment effects are homogeneous across principal strata; when strata-specific treatment effects are heterogeneous, multivariable adjustment leaves residual selection bias.
- **PROOF:** arXiv paper 'Clarifying Selection Bias in Cluster Randomized Trials: Estimands and Estimation' (arXiv:2107.07967v3) demonstrates across simulated data-generating processes that the bias removed by multivariable regression adjustment depends inversely on effect heterogeneity across principal strata. ([source](http://arxiv.org/abs/2107.07967v3))

### `BIO-013` — external_control_survival_analysis (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do not compare time-to-event endpoints such as progression-free survival (PFS) between clinical trial cohorts and external real-world or historical controls using only baseline covariate balancing without harmonizing disease assessment schedules (DAS).
- **WHEN:** When comparing assessment-dependent time-to-event endpoints like PFS between a randomized trial arm and non-randomized real-world or historical external control cohorts assessed on different schedules.
- **WHY:** Baseline covariate balancing (such as propensity-score weighting) removes measured baseline confounding but leaves systematic timing discrepancies in disease assessment schedules unadjusted, shifting observed progression times and biasing comparative survival metrics.
- **PROOF:** arXiv paper "A Flexible Multiple Imputation Approach to Reduce Assessment Schedule Bias in Clinical Trial and Real-World Progression-Free Survival Data" (2612.45143v1) demonstrates in simulations and two case studies that unadjusted DAS mismatches bias RMST differences, hazard ratios, and landmark probability differences even when baseline covariates are balanced. ([source](http://arxiv.org/abs/2612.45143v1))

### `BIO-024` — phase_iii_clinical_trials (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do not rely solely on fixed per-trial statistical hypothesis-testing thresholds to claim efficacy across a large volume of Phase III randomized clinical trials without accounting for the population distribution of trial effect sizes.
- **WHEN:** When evaluating medical product efficacy and controlling false-positive rates across a high-volume portfolio of Phase III randomized clinical trials.
- **WHY:** Standard single-trial hypothesis testing uses rigid significance thresholds and ignores the underlying population effect-size distribution, leaving no mechanism to control the total cumulative number of false positives generated across many trials.
- **PROOF:** arXiv paper "Towards More Flexible False Positive Control in Phase III Randomized Clinical Trials" (1902.08229v1) shows standard hypothesis testing cannot adapt success thresholds or bound aggregate false positives across large trial volumes, and derives frequentist and Bayesian frameworks using clinicaltrials.gov effect-size distributions. ([source](http://arxiv.org/abs/1902.08229v1))

### `BIO-025` — pragmatic_clinical_trials (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do not treat intervention and control arms as independent in a pragmatic clinical trial when the intervention alters the allocation of shared scarce clinical resources.
- **WHEN:** In pragmatic clinical trials deployed in real-world care settings where intervention and comparison patients compete for the same finite staff, monitoring, or procedural capacity.
- **WHY:** Diverting scarce resources toward the intervention group degrades care or timeliness for control-group patients (negative spillover), directly harming the control arm and inflating the apparent treatment effect.
- **PROOF:** arXiv paper "Negative Spillover: A Potential Source of Bias in Pragmatic Clinical Trials" (2309.10978v4) documents how negative spillover from scarce resource reallocation may have caused treatment-effect overestimation in trials of patient navigation, AI-based physiological alarms, and elective induction of labor. ([source](http://arxiv.org/abs/2309.10978v4))

### `BIO-113` — learned_intermediary_iud_exception (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely solely on physician-directed warnings under the learned intermediary rule to defeat failure-to-warn liability for a prescription copper IUD.
- **WHEN:** When defending or evaluating failure-to-warn claims involving prescription copper intrauterine contraceptive devices such as the Searle CU-7.
- **WHY:** Even when the prescribing physician received an adequate warning of uterine perforation risk, the Eighth Circuit reversed summary judgment for the manufacturer and held that the patient herself was entitled to be personally warned, creating a triable dispute over whether personal warning occurred.
- **PROOF:** Connie Hill, William Hill v. Searle Laboratories, 884 F.2d 1064 (8th Cir. 1989) (reversing summary judgment at 686 F. Supp. 720). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIO-117` — manufacturer_punitive_liability_off_label_use (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a jury verdict exonerating the injecting physician insulates the drug manufacturer from compensatory or punitive liability for off-label or mistaken intraocular injection.
- **WHEN:** When a pharmaceutical manufacturer and treating physician are co-defendants in a failure-to-warn trial arising from mistaken or off-label route administration.
- **WHY:** After a five-week trial over Dr. Davis's mistaken intraocular Depo-Medrol injection, the jury found in favor of the physician yet awarded $3,047,819.76 in compensatory damages and $124,573,750 in punitive damages (remitted to $35 million) against manufacturer Upjohn, which the appellate court affirmed.
- **PROOF:** Proctor v. Davis, 275 Ill. App. 3d 593, 656 N.E.2d 23 (Ill. App. Ct. 1995) (affirming judgment for Dr. Davis and judgment against Upjohn). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIO-135` — heavy_metal_neurotoxicology_diagnosis (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT exclude organomercury poisoning or dismiss progressive ataxia, dysmetria, and constricted vision because the patient looks healthy externally or the exposure occurred up to 5 months earlier.
- **WHEN:** When evaluating unexplained 15-lb weight loss, GI discomfort, walking into walls, near-miss driving errors, slurred speech, finger paresthesias, visual flashes, and background-noise hearing loss.
- **WHY:** Organic mercury has a deceptive multi-month silent latency (~5 months) before overt cerebellar and sensory neurodegeneration appears; patients look externally healthy early on and attributing initial balance slips to fatigue misses the critical link to remote laboratory exposures.
- **PROOF:** Chubbyemu / NEJM 1998 ('A Scientist Spilled 2 Drops Organic Mercury On Her Hand'): Dr. Karen Wetterhahn had to actively recall a 5-month-old 2-drop dimethylmercury spill after presenting looking "skin-deep healthy" with 15-lb weight loss, upper-extremity dysmetria, ataxic gait, slurred speech, visual tunneling, and >4,000 mcg/L blood mercury. ([source](https://www.youtube.com/watch?v=NJ7M01jV058))

### `BIO-156` — mso_percentage_fee_splitting (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER price MSO or DSO management fees as a percentage of a professional clinic's gross clinical collections or patient volume.
- **WHEN:** Non-clinician management entities contracting with physician or dental PCs in fee-splitting states or serving federal healthcare program beneficiaries.
- **WHY:** Revenue-percentage take rates tie non-licensed investors directly to clinical billing volume, violating state fee-splitting bans (voiding the management contract) and triggering federal Anti-Kickback Statute exposure that turns Medicare or Medicaid claims into qui tam False Claims Act liabilities.
- **PROOF:** Healthcare compliance enforcement across NY OMIG and state medical and dental boards invalidates percentage-of-revenue MSAs as illegal fee-splitting or volume-based kickbacks unless fees are structured as flat Fair Market Value or fixed cost-plus models. ([source](https://www.scoperesearch.co/insights/corporate-practice-of-medicine-mso))

### `BIO-161` — dpc_hsa_irs_disqualification (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER build a Direct Primary Care clinic's B2B employer growth plan around HSA-enrolled workforces without solving IRS health-plan disqualification.
- **WHEN:** Cash-pay Direct Primary Care practices selling flat monthly membership subscriptions to employers or individuals paired with High-Deductible Health Plans (HDHPs).
- **WHY:** Under IRS classifications, flat-fee DPC memberships are frequently treated as disqualifying health plan coverage rather than qualified medical expenses, legally barring members from contributing pre-tax dollars to HSAs and locking DPC out of mainstream corporate benefits.
- **PROOF:** Society of Actuaries analyses document that IRS classification of DPC memberships as health plans legally prohibits HDHP-enrolled individuals from making pre-tax Health Savings Account contributions, imposing a structural tax penalty that stalls mainstream employer adoption. ([source](https://www.soa.org/globalassets/assets/files/resources/research-report/2020/direct-primary-care-eval-model.pdf))

### `BIO-166` — ira_small_molecule_pill_penalty (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT underwrite a small-molecule oral drug targeting Medicare-heavy aging indications using a traditional 12-to-14-year peak-revenue lifecycle curve.
- **WHEN:** When allocating discovery R&D or pricing licensing deals for small-molecule drugs in oncology, cardiovascular, or neurodegenerative diseases.
- **WHY:** Under the Inflation Reduction Act, small molecules become eligible for Medicare price selection at year 7 with Maximum Fair Price taking effect at year 9—4 years earlier than biologics' 13-year window—truncating peak commercial years and destroying post-approval indication expansion NPV.
- **PROOF:** Industry tracking post-IRA shows early-stage VC funding for small molecules fell up to 70% (with biologics outpacing small molecules 10x in tracked cohorts), years 10–13 account for roughly one-third of lifetime small-molecule revenue, and ~78% of surveyed biotech executives/VCs reported delaying or canceling early small-molecule projects. ([source](https://cahc.net/wp-content/uploads/2025/04/CAHC-Understanding-the-Inflation-Reduction-Acts-Pill-Penalty.pdf))

### `BIO-168` — pharmacy_pbm_dir_cashflow (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER forecast pharmacy liquidity across a PBM fee-reform transition without modeling overlapping retroactive clawback settlements and lower upfront POS pay.
- **WHEN:** Modeling working capital or debt covenants for independent or retail pharmacies dispensing Medicare Part D prescriptions across regulatory cutovers.
- **WHY:** Eliminating future retroactive DIR fees on Jan 1, 2024 forced pharmacies into a cash-flow 'double dip'—paying off retroactive 2023 DIR clawbacks simultaneously while receiving sharply reduced upfront 2024 point-of-sale reimbursements, draining operating cash overnight.
- **PROOF:** CMS reported retroactive Part D DIR fees surged >100,000% (2010–2020) before shifting concessions to point-of-sale on Jan 1, 2024; the resulting 2024 'DIR hangover / double dip' squeezed pharmacy cash reserves and contributed to Rite Aid's Chapter 11 store closures. ([source](https://www.benefitsblake.com/articles/dir-fees-employers-never-see))

### `BIO-174` — drug_preclusion_cliff (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT formulate a supplement around a trendy active ingredient assuming a filed 75-day NDIN protects against drug preclusion
- **WHEN:** Selecting novel longevity, cannabinoid, or amino-acid derivative ingredients for dietary supplement commercialization
- **WHY:** An FDA NDIN acknowledgment letter is not a safety approval; if a pharmaceutical sponsor filed an IND before documented U.S. supplement sales, 21 U.S.C. § 321(ff)(3)(B) retroactively renders the entire inventory an illegal adulterated food or unapproved drug.
- **PROOF:** Under 21 U.S.C. § 321(ff)(3)(B), the FDA excludes articles approved as new drugs (e.g., CBD via Epidiolex) or studied under public IND clinical trials prior to food/supplement marketing, even if an NDIN is submitted under 21 CFR 190.6. ([source](https://www.fda.gov/news-events/public-health-focus/fda-regulation-cannabis-and-cannabis-derived-products-including-cannabidiol-cbd))

### `BIO-176` — ftc_contempt_disgorgement (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume the Supreme Court's AMG Capital ruling protects supplement executives from multi-million-dollar FTC monetary judgments
- **WHEN:** Continuing aggressive weight-loss, cognitive, or performance claims after an FTC consent decree or rule violation
- **WHY:** Founders misread AMG Capital as ending FTC financial claws, yet contempt proceedings, ROSCA, and Section 19 rule enforcement bypass Section 13(b) entirely and impose tens of millions in personal and corporate sanctions.
- **PROOF:** Even after AMG Capital curbed FTC Section 13(b) equitable disgorgement, the 11th Circuit and Supreme Court upheld a $40 million contempt sanction against Hi-Tech Pharmaceuticals and CEO Jared Wheat for violating an existing federal injunction. ([source](https://www.ftc.gov/news-events/news/press-releases/2017/10/us-district-court-rules-ftcs-favor-imposes-40-million-judgment-against-weight-loss-supplement))

### `BIO-180` — prop65_heavy_metal_bounty (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER ship mineral cosmetics or herbal/protein supplements into California without lot-level heavy-metal assays against Prop 65's 0.5 mcg/day lead limit
- **WHEN:** Selling zinc/titanium mineral sunscreens, pigmented cosmetics, or botanical/plant-protein supplements nationwide without state-level toxicology screens
- **WHY:** Natural soil-derived botanicals and mineral pigments routinely exceed 0.5 µg/day of lead; because Prop 65 reverses the litigation economics onto defendants, 60-day notices routinely force five-to-six-figure settlements and reformulations.
- **PROOF:** California Proposition 65 sets a 0.5 micrograms/day lead MADL and empowers private "bounty hunter" plaintiffs via 60-day notices carrying up to $2,500/day per-violation civil penalties plus plaintiff attorney fees, shifting safe-exposure proof onto the brand. ([source](https://www.khlaw.com/insights/november-2025-bounty-hunter-plaintiff-claims))

### `BIO-183` — surrogate_endpoint_validity (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER infer survival or clinical-event benefit for an anti-arrhythmic or disease-modifying therapy solely from suppression of a pathophysiologic biomarker such as ventricular ectopy.
- **WHEN:** When designing pivotal Phase 3 clinical trials or clinical practice guidelines that rely on electrophysiological or biochemical surrogate endpoints in high-risk cardiovascular populations.
- **WHY:** Pharmacologic suppression of an electrical marker (premature ventricular contractions) via sodium-channel blockade can simultaneously destabilize ischemic myocardium, slow conduction, and induce lethal pro-arrhythmic reentry or cardiogenic shock during recurrent ischemia, inverting a presumed protective biomarker response into excess mortality.
- **PROOF:** In the Cardiac Arrhythmia Suppression Trial (CAST, NEJM 1991, PMID 1900101), among 1,498 post-MI patients whose ventricular ectopy was suppressed by encainide or flecainide, active drug caused 43 arrhythmic deaths vs 16 on placebo (P=0.0004) and 17 nonarrhythmic cardiac deaths (11 vs 3 from acute MI with shock) vs 5 on placebo (P=0.01) over 10 months mean follow-up. ([source](https://pubmed.ncbi.nlm.nih.gov/1900101/))

### `BIO-185` — surrogate_endpoint_validity (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume large concordant improvements in validated epidemiologic lipid biomarkers (raising HDL-C and lowering LDL-C) guarantee net mortality reduction when off-target hemodynamic or electrolyte shifts appear.
- **WHEN:** When evaluating cardiometabolic candidates in Phase 2/3 that achieve strong lipid-profile shifts while exhibiting modest blood pressure increases or subtle serum electrolyte drift.
- **WHY:** Even seemingly modest mean blood pressure elevation (+5.4 mm Hg) coupled with aldosterone-mediated hypokalemia can completely overwhelm massive improvements in HDL-C and LDL-C, turning an ostensibly protective lipoprotein shift into a 58% increase in all-cause mortality.
- **PROOF:** In ILLUMINATE (NEJM 2007, PMID 17984165, N=15,067), torcetrapib + atorvastatin raised HDL-C by 72.1% and lowered LDL-C by 24.9% at 12 months (P<0.001), yet increased major cardiovascular events (HR 1.25, 95% CI 1.09-1.44, P=0.001) and all-cause death (HR 1.58, 95% CI 1.14-2.19, P=0.006), alongside +5.4 mm Hg systolic BP, lower potassium, and elevated sodium, bicarbonate, and aldosterone. ([source](https://pubmed.ncbi.nlm.nih.gov/17984165/))

### `BIO-187` — first_in_human_dosing (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER dose an entire healthy-volunteer Phase 1 cohort concurrently (within minutes) with a first-in-human receptor-activating biologic without an observation-gated sentinel staggering interval.
- **WHEN:** When designing first-in-human Phase 1 dosing schedules for novel immunomodulatory monoclonal antibodies, superagonists, or high-risk biologics.
- **WHY:** Because acute cytokine release syndrome erupts over 60-90 minutes and escalates to multi-organ failure within hours, spacing infusions by minutes delivers the full active dose to every subject before the index subject manifests clinical distress, converting a single preventable SAE into a simultaneous ICU catastrophe.
- **PROOF:** In the March 2006 Northwick Park TGN1412 trial (NEJM 2006, PMID 16908486; MedCrave 2016), six volunteers received 0.1 mg/kg IV spaced only 10 minutes apart; all six suffered cytokine storm within 90 minutes and pulmonary infiltrates, renal failure, and DIC by 12-16 hours, with two requiring 8 and 16 days of intensive organ support. ([source](https://pubmed.ncbi.nlm.nih.gov/16908486/))

### `BIO-190` — delayed_cumulative_toxicity (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER extrapolate multi-month clinical safety from 2-to-4-week Phase 1/2 trials for nucleoside analogues capable of mitochondrial DNA incorporation without long-horizon mtDNA-depletion testing.
- **WHEN:** When advancing nucleoside or nucleotide analogues from short-duration Phase 1/2 safety cohorts into 12-to-24-week chronic dosing studies.
- **WHY:** Mitochondrial DNA incorporation acts as a delayed cumulative threshold bomb: hepatic and muscle oxidative phosphorylation collapses abruptly after months of silent mtDNA depletion and continues progressing fatally even after immediate drug cessation.
- **PROOF:** In the fialuridine (FIAU) chronic hepatitis B trial (NEJM 1995, PMID 7565947, N=15 at 0.10 or 0.25 mg/kg/day), short-term Phase 1/2 trials appeared safe, but sudden lactic acidosis and hepatic failure erupted at Week 13; despite emergency drug withdrawal, 7 developed severe hepatotoxicity, 5 died, and 2 required liver transplants, with EM confirming widespread mitochondrial injury. ([source](https://pubmed.ncbi.nlm.nih.gov/7565947/))

### `BIO-197` — food_allergy_immunology (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER enforce strict dietary peanut avoidance through infancy in high-risk infants with severe eczema or egg allergy who pass screening.
- **WHEN:** Infant aged 4–10 months presents with severe eczema, egg allergy, or both without known prior peanut reaction.
- **WHY:** Delaying oral peanut exposure leaves the infant vulnerable to transcutaneous epicutaneous sensitization through inflamed skin and household dust before gut-associated lymphoid tissue can establish oral tolerance, multiplying clinical allergy risk.
- **PROOF:** LEAP randomized trial (Du Toit et al., NEJM 2015, as summarized by FARE): among >600 high-risk infants enrolled at 4–10 months with severe eczema or egg allergy, regular peanut consumption reduced age-5 peanut allergy by >80% compared with avoidance (mirroring the 10-fold higher peanut allergy rate in UK avoiders vs Israeli infants). ([source](https://www.foodallergy.org/resources/learning-early-about-peanut-allergy-leap))

### `BIO-202` — herb_drug_interactions (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER co-administer St. John's wort with narrow-therapeutic-index CYP3A4 and P-glycoprotein substrates such as cyclosporine or HIV protease inhibitors like indinavir.
- **WHEN:** Solid-organ transplant recipient on cyclosporine or HIV patient on indinavir initiates an OTC herbal mood supplement or shows unexplained subtherapeutic trough concentrations.
- **WHY:** In vitro CYP3A4 induction models underestimate real-world trough collapse because St. John's wort simultaneously upregulates P-glycoprotein (P-gp) drug-efflux expression and transport in vivo, creating a synergistic intestinal-absorption barrier and clearance sink that even P-gp inhibitors like ritonavir fail to fully reverse.
- **PROOF:** Hennessy et al. (Br J Clin Pharmacol, Jan 2002; healthy-volunteer RCT n=22: 600 mg SJW 3x/day x16 days vs placebo) showed PBMC P-gp expression rose 4.2-fold (MFI 7.0±1.9 to 29.5±14.3, p<0.05) and ritonavir-mediated efflux inhibition fell from 75.4±16.4% to 23.9±15.3% (p<0.05), explaining steep clinical trough drops in cyclosporine and indinavir. ([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC1874544/))

### `BIO-204` — food_drug_pharmacokinetics (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT attempt to bypass grapefruit-drug toxicity by separating morning grapefruit juice from an evening oral dose of a low-bioavailability CYP3A4 substrate.
- **WHEN:** Patient taking an oral CYP3A4 substrate with low-to-intermediate baseline bioavailability (<10–30%, e.g., felodipine, colchicine, simvastatin, amiodarone, verapamil) drinks even 200–250 mL of grapefruit juice hours apart from dosing.
- **WHY:** Grapefruit furanocoumarins undergo CYP3A4 metabolism into reactive intermediates that covalently suicide-inactivate intestinal enterocyte CYP3A4 and trigger rapid protein degradation; restoring first-pass metabolism requires de novo enzyme synthesis over 24–72 hours, and repeated daily intake compounds systemic overdose.
- **PROOF:** University of Calgary CPT Pearl (2024/2025, citing Bailey et al. CMAJ 2013 & Lundahl et al. Eur J Clin Pharmacol 1995) notes a single 200 mL serving elevates felodipine XR Cmax for >=24 hours, Lown et al. (1997) found 0–8-fold inter-individual variability from baseline gut CYP3A4 levels, and a 50-year-old woman on 0.6 mg/day colchicine drinking 400–500 mL/day developed pancytopenia and AKI (creatinine doubled from 60s to 120). ([source](https://cumming.ucalgary.ca/sites/default/files/teams/127/CPT%20Pearl%20Grapefruit%20Juice.pdf))

### `BIO-206` — exercise_electrolyte_physiology (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT administer IV isotonic (0.9%) normal saline as empiric resuscitation for symptomatic exercise-associated hyponatremic encephalopathy unless clear volume depletion is confirmed.
- **WHEN:** Collapsed athlete presents to a race medical tent or ED with confusion, vomiting, seizures, or blood sodium <135 mmol/L and standard dehydration protocols call for 0.9% saline.
- **WHY:** In the presence of persistent exercise-induced non-osmotic AVP secretion, infusing 0.9% saline triggers urinary sodium excretion while the distal nephron retains the infused free water—paradoxically worsening fluid retention and driving serum sodium even lower instead of correcting cerebral edema.
- **PROOF:** Hew-Butler et al. (Frontiers in Medicine, 2017) warn that IV isotonic saline exacerbates fluid retention and urinary sodium excretion during non-osmotic AVP secretion, whereas 100 mL IV boluses of 3% hypertonic saline every 10 min (up to 950 mL in severe encephalopathy) reversed symptoms with zero reported central pontine myelinolysis complications. ([source](https://www.frontiersin.org/journals/medicine/articles/10.3389/fmed.2017.00021/pdf))

### `BIO-214` — local_anesthetic_toxicology (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat Local Anesthetic Systemic Toxicity (LAST) cardiac arrest with standard 1 mg epinephrine doses, vasopressin, lidocaine, beta-blockers, or calcium channel blockers
- **WHEN:** When seizures, ventricular arrhythmias, severe hypotension, or cardiac arrest follow regional nerve block or local anesthetic administration
- **WHY:** Standard-dose epinephrine (>=1 mcg/kg) and vasopressin elevate afterload, worsen myocardial ischemia, and counteract lipid rescue; lidocaine compounds sodium-channel blockade, while beta-blockers and calcium channel blockers deepen local-anesthetic myocardial depression.
- **PROOF:** 2020 ASRA LAST Checklist v1.1 (Neal, Neal & Weinberg): explicitly warns "LAST Resuscitation is DIFFERENT from Standard ACLS," capping epinephrine at <1 mcg/kg, banning vasopressin, lidocaine, beta-blockers, and calcium channel blockers, and mandating immediate 20% lipid emulsion (1.5 mL/kg bolus + 0.25 mL/kg/min infusion, max 12 mL/kg). ([source](https://asra.com/docs/default-source/guidelines-articles/local-anesthetic-systemic-toxicity-rgb.pdf?sfvrsn=33b348e_2))

### `BIO-216` — immunotherapy_preclinical_translation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on equal target-binding affinity or non-human primate NOAEL (even at 50 mg/kg/week) to clear an immunomodulatory mAb when the target receptor is absent on the animal model's CD4+ effector memory T-cell subset.
- **WHEN:** Translating first-in-human agonistic or superagonistic biologics from cynomolgus or rhesus macaque safety studies into healthy volunteers.
- **WHY:** Macaque naive and central memory CD4+ T cells express CD28, creating false reassurance in binding and proliferation assays, while their CCR7- CD4+ effector memory T cells lose CD28 expression—blinding the primate model to massive human CCR7- CD28+ effector memory cytokine release.
- **PROOF:** In the 2006 TGN1412 disaster (6 healthy recipients critically ill in 12-16 h), cynomolgus macaques tolerated up to 50 mg/kg/week despite equal CD28 affinity; Eastwood et al. (Br J Pharmacol 2010) proved macaque CCR7- CD4+ effector memory T cells lack CD28, whereas human Tem-enriched PBMCs yielded 14.3-16.3% IFN-gamma+ and 49.4-55.4% IL-2+ CD4+ cells vs 0.8-0.9% IFN-gamma+ when Tem-depleted. ([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC2990151/))

### `BIO-221` — cardiology_surrogate_endpoints (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER approve or prescribe a chronic therapy for mortality reduction solely because it normalizes an observational risk biomarker (such as suppressing post-MI premature ventricular complexes) without randomized hard-endpoint survival proof.
- **WHEN:** Using physiological or electrophysiologic surrogate endpoints to justify chronic preventive pharmacotherapy in post-myocardial infarction or structural heart disease patients.
- **WHY:** An observational risk marker can be an epiphenomenon of damaged myocardium rather than its causal driver; pharmacologically suppressing the marker with Class IC sodium-channel blockers leaves the reentrant scar intact while inducing lethal proarrhythmia and negative inotropy.
- **PROOF:** In the NHLBI CAST trial (1989 NEJM preliminary report; Ruskin 1990), encainide and flecainide successfully suppressed >=80% of asymptomatic/mildly symptomatic ventricular premature complexes during open-label titration in post-MI survivors, yet produced a 3.6-fold increase in arrhythmic death compared with placebo across 725 active patients over 10 months. ([source](https://pubmed.ncbi.nlm.nih.gov/2105049/))

### `BIO-223` — cardiovascular_surrogate_endpoints (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat massive favorable shifts in dual lipid surrogates (+72% HDL-C and -25% LDL-C) as de-risking a Phase 3 cardiovascular outcomes trial when the drug elevates systolic blood pressure and perturbs serum electrolytes.
- **WHEN:** Advancing CETP inhibitors or dual-lipid-modulating small molecules into mega-scale Phase 3 cardiovascular outcome trials.
- **WHY:** Pharmacologically elevating circulating HDL-C via CETP inhibition does not ensure functional atheroprotection, while off-target mineralocorticoid and pressor toxicities simultaneously drive fatal cardiovascular and non-cardiovascular events that overwhelm any lipid benefit.
- **PROOF:** In Pfizer's 15,067-patient ILLUMINATE Phase 3 trial (Barter et al., NEJM 2007), torcetrapib + atorvastatin raised HDL-C by 72.1% and lowered LDL-C by 24.9% at 12 months (P<0.001), yet increased systolic BP by 5.4 mm Hg, raised aldosterone/sodium/bicarbonate, lowered potassium (P<0.001), and was halted early for 25% higher major CV events (HR 1.25, P=0.001) and 58% higher all-cause death (HR 1.58, P=0.006). ([source](https://pubmed.ncbi.nlm.nih.gov/17984165/))

### `BIO-224` — off_target_endocrine_toxicity (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume that a drug's mortality hazard scales monotonically with its average systolic blood pressure increase (+5.4 mm Hg) or treat small potassium drops (>=0.1 mmol/L) and bicarbonate rises (>0.7 mmol/L) as clinically trivial.
- **WHEN:** Triaging blood pressure and basic metabolic panel electrolyte shifts in Phase 2/3 cardiovascular trials.
- **WHY:** When a molecule triggers off-target adrenal steroidogenesis (hyperaldosteronism), mild hypokalemia and metabolic alkalosis mark intracellular and neurohormonal toxicity that drives both CV and non-CV deaths even in patients without large cuff blood-pressure spikes.
- **PROOF:** In ILLUMINATE (ACC/AHA 2007 summary, N=15,067, median 550 days; CV events 6.2% vs 5.0%, all-cause death 1.2% vs 0.8%, CV death 49 vs 35, non-CV death 40 vs 20), post-hoc analysis showed torcetrapib mortality was paradoxically higher when SBP rose <=2.5 mm Hg than >2.5 mm Hg (1.5% vs 0.9%), and higher with K+ drop >=0.1 mmol/L (1.5% vs 1.0%) or HCO3- rise >0.7 mmol/L (1.5% vs 0.9%). ([source](https://www.acc.org/latest-in-cardiology/clinical-trials/2010/02/23/19/09/illuminate--presented-at-aha-2007))

### `BIO-225` — gene_therapy_viral_vectors (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume that genome-deleted (second- or third-generation E1/E4-deleted) adenoviral vectors eliminate acute systemic immune lethality or guarantee a safety margin by scaling 17-fold below first-generation primate lethal doses.
- **WHEN:** Scaling systemic or liver-directed adenoviral vector doses into human Phase 1 cohorts based on attenuated vector genomes and non-human primate tolerability.
- **WHY:** Genome deletions reduce late adaptive T-cell hepatotoxicity in mice, but structural vector capsid proteins alone directly trigger host dendritic cells and macrophages to unleash a fulminant innate inflammatory cytokine cascade within hours of high-dose intravascular delivery.
- **PROOF:** In Penn's Phase 1 OTCD gene therapy trial (Wilson, Mol Genet Metab 2009), a third-generation adenoviral vector was dosed 17-fold below the first-generation rhesus macaque lethal dose after baboon safety studies showed only transient lab abnormalities, yet subject OTC019 (Jesse Gelsinger) suffered capsid-driven innate immune activation and died of multiorgan failure 98 hours after dosing on Sept 13, 1999. ([source](https://genetics.ucsd.edu/_files/WIlsonOTC.pdf))

### `BIO-227` — transfusion_haemovigilance (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER manufacture FFP or suspend pooled platelet concentrates from untested multiparous female donors without screening for anti-HLA and anti-HNA antibodies.
- **WHEN:** When blood establishments source plasma-rich components (FFP or platelets, carrying 7-8x higher TRALI risk than RBCs) from previously pregnant donors.
- **WHY:** Pregnancy alloimmunizes donors against paternal leukocyte antigens; passively transfused anti-HLA and anti-HNA antibodies bind neutrophils sequestered in recipient pulmonary capillaries, triggering lethal non-cardiogenic pulmonary edema (TRALI).
- **PROOF:** Bolton-Maggs & Cohen (2013, PMC3935404) cite FDA reporting 74 TRALI deaths (37% of 198 deaths, 2008-2012), whereas UK adoption of male-only FFP and platelet-pool plasma (2003) plus female HLA/HNA screening cut suspected TRALI from 36 cases (7 deaths) in 2003 to 11 cases (0 deaths) in 2012. ([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC3935404/))

### `BIO-230` — solid_organ_transplantation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER exclude occult viral encephalitis such as LCMV in organ donors solely because neuroimaging shows intracerebral hemorrhage without overt systemic infection.
- **WHEN:** When multiple recipients from one donor (even a presumed stroke/ICH donor) develop fever, diarrhea, altered mental status, or multiorgan failure early post-transplant.
- **WHY:** Lymphocytic choriomeningitis virus (LCMV) causes mild or subclinical rodent-borne illness in donors and mimics spontaneous intracranial hemorrhage, yet replicates fulminantly under transplant immunosuppression while leaving avascular cornea recipients uninfected.
- **PROOF:** CDC MMWR (Mar 21, 2014; mm6311a6) reported the fifth US transplant-associated LCMV cluster (14 prior infected recipients, 11 deaths): an Iowa donor declared brain dead from a large intracerebral hemorrhage on March 24, 2013 transmitted LCMV to liver and both kidney recipients (1 death, 1 graft failure). ([source](https://www.cdc.gov/mmwr/preview/mmwrhtml/mm6311a6.htm))

### `BIO-231` — solid_organ_transplantation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER clear an organ donor dying of presumed stroke or ADEM without investigating chronic non-healing skin plaques or "insect bite" lesions for Balamuthia mandrillaris.
- **WHEN:** When a soil-exposed donor dies unexpectedly of presumed cerebral infarction or encephalitis alongside a persistent cutaneous plaque.
- **WHY:** Free-living soil amebae (Balamuthia mandrillaris) disseminate hematogenously from chronic skin lesions into brain and solid organs, mimicking stroke in the donor and causing nearly universally fatal granulomatous amebic encephalitis in immunosuppressed recipients.
- **PROOF:** CDC MMWR (Sep 17, 2010; mm5936a1) reported a 27-year-old Arizona landscaper who died July 21, 2010 of presumed stroke with a 6-month back skin lesion attributed to an insect bite; his liver (age 56) and kidney-pancreas (age 24) recipients developed Balamuthia encephalitis with MRI ring-enhancing lesions. ([source](https://www.cdc.gov/mmwr/preview/mmwrhtml/mm5936a1.htm))

### `BIO-215` — lipid_emulsion_resuscitation (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT substitute propofol for 20% intravenous lipid emulsion in LAST cardiovascular collapse, and restrict propofol to 20 mg increments only if benzodiazepines are unavailable for seizures
- **WHEN:** When treating LAST-induced seizures or cardiovascular instability and 20% Intralipid is not yet at the bedside
- **WHY:** Propofol is formulated in only a 10% lipid carrier alongside a potent myocardial depressant; administering large volumes to match a 1.5 mL/kg 20% lipid-sink dose triggers severe hypotension, bradycardia, and refractory cardiac arrest.
- **PROOF:** 2020 ASRA LAST Checklist v1.1 (Neal et al., ASRA Pain Medicine): specifies 20% lipid emulsion (~100 mL bolus over 2–3 min plus ~250 mL over 15–20 min if >70 kg; max 12 mL/kg), designates benzodiazepines as first-line for seizures, and warns that if only propofol is available it must be restricted to low 20 mg increments. ([source](https://asra.com/news-publications/asra-updates/blog-landing/guidelines/2020/11/01/checklist-for-treatment-of-local-anesthetic-systemic-toxicity))

### `BIO-007` — clinical_trial_inference (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do not use unadjusted asymptotic variance estimators for g-computation inference in small-sample or low-event-count randomized clinical trial analyses.
- **WHEN:** When computing standard errors or confidence intervals for g-computation treatment-effect estimates with small sample sizes or few events relative to the number of covariates.
- **WHY:** Asymptotic variance formulas systematically underestimate true finite-sample sampling variability when events or observations are scarce relative to covariates, producing anticonservative confidence intervals and invalid statistical inference.
- **PROOF:** arXiv paper "Bias reduction in g-computation for covariate adjustment in randomized clinical trials" (2509.07369v2) identifies systematic variance underestimation under small samples/events and validates a small-sample bias adjustment for variance estimation across simulations to restore finite-sample inference validity. ([source](http://arxiv.org/abs/2509.07369v2))

### `BIO-015` — histopathology_federated_learning (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** Do not use standard Federated Averaging (FedAvg) where hospitals transmit individual local model weights directly to a central server when training on private histopathology images.
- **WHEN:** Collaboratively training federated learning models across hospitals on private patient histopathology repositories (such as TCGA).
- **WHY:** Direct central-server access to individual hospitals' model parameters or gradients risks exposing private patient training samples, whereas cluster-based SMC summation prevents the central server from accessing any individual hospital's weights.
- **PROOF:** arXiv:2208.10919v1 ('Cluster Based Secure Multi-Party Computation in Federated Learning for Histopathology Images') notes that server access to hospital model parameters or gradients exposes private patient samples, and replaces direct FedAvg weight uploads with cluster-based SMC summation on TCGA histopathology data. ([source](http://arxiv.org/abs/2208.10919v1))

### `BIO-017` — medical_imaging_privacy_accuracy_tradeoff (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** Do not default to Differential Privacy over cluster-based Secure Multi-Party Computation (SMC) in multi-hospital histopathology FL when diagnostic accuracy loss is unacceptable and higher communication overhead is tolerable.
- **WHEN:** Training federated histopathology classifiers across hospitals (e.g., TCGA) where model accuracy and patient privacy are both critical.
- **WHY:** Differential privacy degrades model accuracy compared to unperturbed aggregation while still trading off privacy budget against leakage risk; cluster-based SMC achieves higher accuracy on TCGA with no privacy leakage risk from exposed weights, trading off higher communication overhead.
- **PROOF:** arXiv:2208.10919v1 ('Cluster Based Secure Multi-Party Computation in Federated Learning for Histopathology Images') compared cluster-based SMC against differential privacy and FedAvg on TCGA, showing higher accuracy than DP with zero individual-weight leakage risk at higher communication overhead. ([source](http://arxiv.org/abs/2208.10919v1))

### `BIO-018` — meta_analysis_confidence_intervals (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do not use asymptotic confidence intervals in place of parametric bootstrap confidence intervals for registry-informed inverse-probability-weighted (IPW) meta-analysis estimators.
- **WHEN:** When constructing confidence intervals for overall means and heterogeneity metrics in a publication-bias-adjusted IPW meta-analysis using clinical trial registry data.
- **WHY:** Asymptotic variance approximations can produce excessively wide, uninformative confidence intervals in finite-sample or selection-skewed scenarios compared to parametric bootstrapping.
- **PROOF:** arXiv paper "Adjusting for publication bias in meta-analysis via inverse probability weighting using clinical trial registries" (2109.12526v1) finds in numerical experiments that asymptotic confidence intervals are much wider than parametric bootstrap intervals in several scenarios while bootstrap intervals maintain empirical coverage close to nominal levels. ([source](http://arxiv.org/abs/2109.12526v1))

### `BIO-019` — meta_analysis_count_outcomes (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do not pool unadjusted standard Poisson regression intervention-effect estimates from randomized clinical trials on zero-inflated count endpoints directly into a meta-analysis.
- **WHEN:** When synthesizing RCTs with excessive-zero count endpoints (e.g., weekly standard drinks or hospital length-of-stay days) and individual participant-level data are unavailable for re-fitting zero-inflated models.
- **WHY:** Standard Poisson regression misspecifies structural zero inflation, biasing each study's estimated intervention effect and propagating that bias directly into the pooled meta-analysis estimate unless corrected (e.g., via ZIBC).
- **PROOF:** arXiv paper "A Bias Correction Method in Meta-analysis of Randomized Clinical Trials with no Adjustments for Zero-inflated Outcomes" (2009.10265v3) shows ignoring excessive zeros in Poisson regression biases both study-level and pooled meta-analytic effects, and introduces the summary-data ZIBC correction to match zero-inflated Poisson regression. ([source](http://arxiv.org/abs/2009.10265v3))

### `BIO-020` — meta_analysis_heterogeneity (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do not ignore conducted-but-unpublished trials in clinical trial registries or rely solely on complex likelihood selection models when estimating pooled effects and heterogeneity (between-study variance, I^2) under selective publication.
- **WHEN:** When conducting systematic reviews and meta-analyses where non-publication depends on study results (MNAR) and unpublished studies appear in trial registries.
- **WHY:** Selective publication induces Missing Not At Random (MNAR) distortion in both pooled treatment means and heterogeneity statistics (between-study variance and I^2), while pure likelihood selection models struggle to produce precise parameter estimates and well-behaved confidence intervals without registry information.
- **PROOF:** arXiv paper "Adjusting for publication bias in meta-analysis via inverse probability weighting using clinical trial registries" (2109.12526v1) models publication bias as Missing Not At Random (MNAR) and shows registry-informed IPW estimating equations eliminate bias in overall mean and IPW heterogeneity estimators where likelihood selection models struggle to obtain precise estimates. ([source](http://arxiv.org/abs/2109.12526v1))

### `BIO-021` — meta_analysis_publication_bias (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do not rely solely on graphical publication-bias heuristics (funnel plots, trim-and-fill) or leave Copas selection model parameters unspecified when unpublished trial records are available in clinical trial registries.
- **WHEN:** When conducting publication-bias sensitivity analysis in a clinical meta-analysis where conducted trials are prospectively registered in clinical trial registries.
- **WHY:** Graphical methods like funnel plots and trim-and-fill are less objective than selection modeling, while standard Copas sensitivity analyses leave selection parameters unspecified—making results hard to interpret and yielding larger bias and worse interval coverage than registry-informed estimation.
- **PROOF:** arXiv paper "Using clinical trial registries to inform Copas selection model for publication bias in meta-analysis" (2005.14396v1) demonstrates in simulations and two re-analyzed meta-analyses that estimating all Copas parameters from clinical trial registry records yields smaller biases and more accurate confidence intervals than existing methods. ([source](http://arxiv.org/abs/2005.14396v1))

### `BIO-022` — network_meta_analysis (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do not naively apply pairwise publication-bias adjustments to network meta-analysis (NMA) or omit unpublished clinical trial registry studies when pooling and ranking multiple active interventions.
- **WHEN:** When conducting a network meta-analysis simultaneously comparing multiple competing therapies under potential publication bias.
- **WHY:** Standard pairwise bias-correction methods break down under NMA's multi-arm data structure and pooling assumptions, and ignoring unpublished registry trials distorts relative effect estimates, confidence coverage, and therapy rankings.
- **PROOF:** arXiv paper "Publication bias adjustment in network meta-analysis: an inverse probability weighting approach using clinical trial registries" (2402.00239v1) shows pairwise methods do not readily extend to NMA's multi-treatment structure, whereas registry-informed IPW with t-type selection functions improves effect estimates, coverage probabilities, and treatment rankings. ([source](http://arxiv.org/abs/2402.00239v1))

### `BIO-027` — survival_imputation_modeling (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do not prespecify an inflexible single-shape parametric hazard model or rely on Gaussian posterior approximations when harmonizing mismatched disease assessment schedules under uncertain hazard shapes.
- **WHEN:** When protocols must specify an endpoint-harmonization imputation model for TTE/PFS data before the true underlying hazard shape is known.
- **WHY:** A rigid prespecified hazard shape misrepresents time-varying event risks across assessment intervals, while Gaussian approximations fail to faithfully propagate component-model parameter uncertainty into downstream survival estimates.
- **PROOF:** arXiv paper "A Flexible Multiple Imputation Approach to Reduce Assessment Schedule Bias in Clinical Trial and Real-World Progression-Free Survival Data" (2612.45143v1) resolves this by using a piecewise exponential model for time-varying hazards with fully Bayesian multiple imputation to propagate parameter uncertainty without Gaussian approximations. ([source](http://arxiv.org/abs/2612.45143v1))

### `BIO-004` — clinical_pharmacology_drug_safety (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not conduct or continue multiple-dose pharmacokinetic drug-drug interaction (DDI) regimens pairing sitaxsentan with sildenafil or tadalafil for Pulmonary Arterial Hypertension without accounting for sitaxsentan-associated hepatic injury risk.
- **WHEN:** Multiple-dose pharmacokinetic DDI administration of sitaxsentan with sildenafil or tadalafil in Pulmonary Arterial Hypertension (PAH) populations.
- **WHY:** Emerging evidence of sitaxsentan-associated hepatic injury (organ-level hepatotoxicity) makes continued multi-dose clinical exposure and PDE5-inhibitor DDI evaluation unsafe, forcing premature trial termination.
- **PROOF:** NCT01244620 (Pfizer): "A Pharmacokinetic Drug-Drug Interaction (DDI) Study Between Sitaxsentan And Sildenafil, And Between Sitaxsentan And Tadalafil After Multiple Doses" was prematurely terminated on Dec 9, 2010 due to safety concerns, specifically new emerging evidence of hepatic injury. ([source](https://clinicaltrials.gov/study/NCT01244620))

### `BIO-006` — clinical_trial_design_equipoise (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not attempt to establish strong clinical equipoise imbalance from inconsistent Phase 2 and Phase 3 oncology outcomes merely by increasing trial sample size.
- **WHEN:** When designing or evaluating oncology clinical development plans spanning Phase 2 and Phase 3 studies whose primary endpoint outcomes conflict.
- **WHY:** Achieving strong mathematical equipoise imbalance when Phase 2 and Phase 3 results disagree demands massive sample sizes whose detectable effect sizes are too small to remain clinically meaningful.
- **PROOF:** arXiv paper "Equipoise calibration of clinical trial design" (2501.03009v3) demonstrates on standard oncology endpoints that while consistent positive Phase 2 and Phase 3 outcomes yield >=90-95% equipoise imbalance under standard power/alpha, inconsistent outcomes require large sample sizes unlikely to reflect clinically meaningful effect sizes. ([source](http://arxiv.org/abs/2501.03009v3))

### `BIO-023` — neuroradiology_clinical_trials (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not design comparative MRI perfusion studies in brain tumor patients that require administering an additional or repeated dose of gadolinium-based contrast agent without direct clinical benefit to subjects.
- **WHEN:** Head-to-head MRI perfusion contrast comparison protocols in Central Nervous System neoplasm (brain tumor) patients that expose participants to an extra gadolinium-based contrast dose solely for study comparison.
- **WHY:** Repeated use of gadolinium-based contrast triggers FDA safety concerns over cumulative contrast exposure; exposing subjects to an additional contrast dose without direct clinical benefit fails regulatory safety/risk-benefit standards and causes trial termination.
- **PROOF:** NCT02095353 (University of Nebraska: Comparison of Contrast Agents for MRI Perfusion Analysis in Brain Tumor Patients) was terminated due to FDA safety concerns with repeated use of gadolinium-based contrast where subjects received an additional dose with no direct clinical benefit. ([source](https://clinicaltrials.gov/study/NCT02095353))

### `BIO-026` — pulmonary_vascular_pharmacology (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not administer or test sitaxsentan (including in randomized combination with sildenafil) in patients with Pulmonary Arterial Hypertension or Pulmonary Hypertension.
- **WHEN:** Clinical treatment or prospective randomized assessment of adding sildenafil to sitaxsentan in Pulmonary Arterial Hypertension or Pulmonary Hypertension.
- **WHY:** Emerging clinical trial evidence demonstrated hepatic injury associated with sitaxsentan, creating an unacceptable hepatotoxicity safety risk that forced premature trial termination.
- **PROOF:** NCT00795639 (Pfizer SR-PAAS: Sitaxsentan Efficacy And Safety Trial With A Randomized Prospective Assessment Of Adding Sildenafil) was prematurely terminated on Dec 9, 2010 due to new emerging evidence of hepatic injury. ([source](https://clinicaltrials.gov/study/NCT00795639))

### `BIO-062` — autoimmune_spondyloarthritis_trials (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT run un-gated parallel Phase 3 ustekinumab (45/90 mg) trials in nonradiographic axial spondyloarthritis without first clearing sibling-study primary efficacy endpoints.
- **WHEN:** Evaluating IL-12/23 inhibition with ustekinumab (45 mg or 90 mg) versus placebo in adult active nonradiographic axial spondyloarthritis (nr-AxSpA).
- **WHY:** Even when safety profiles remain consistent with prior ustekinumab studies, failure to achieve key efficacy endpoints in a related Phase 3 study invalidates the therapeutic premise across the indication and forces cross-trial termination.
- **PROOF:** ClinicalTrials.gov NCT02407223 (Ustekinumab 45 mg / 90 mg vs Placebo in nr-AxSpA) was terminated after ustekinumab failed to achieve key endpoints in a related study despite a consistent safety profile. ([source](https://clinicaltrials.gov/study/NCT02407223))

### `BIO-063` — neurology_remyelination_trial_design (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER design a single-center 36-month Phase 3 remyelination trial requiring narrow MS-with-INO phenotyping and infrared oculography without pre-verified accrual velocity.
- **WHEN:** Testing oral clemastine fumarate (4 mg BID for 180 days plus baseline 10 mg fampridine challenge and 30-month follow-up) in MS patients aged 18-70 with internuclear ophthalmoparesis.
- **WHY:** Restricting single-center eligibility to MS patients with measurable INO for infrared-oculography VDI endpoints bottlenecks recruitment, triggering protocol-mandated interim futility analyses under low accrual that terminate in a statistical no-go.
- **PROOF:** ClinicalTrials.gov NCT05338450 (Clemastine Fumarate 8 mg/day in MS with INO, N=80) received an independent statistician "no-go" on Q1 2025 futility analysis triggered by slow recruitment. ([source](https://clinicaltrials.gov/study/NCT05338450))

### `BIO-064` — acute_ischemic_stroke_interventions (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume adding endovascular recanalization to IV rt-PA within 3 hours of stroke symptom onset improves outcomes over IV rt-PA alone across unstratified stroke cohorts.
- **WHEN:** Comparing combined intravenous rt-PA plus endovascular therapy against standard IV rt-PA alone initiated within 3 hours of acute stroke symptom onset.
- **WHY:** Despite the absence of excess safety concerns, unselected rapid endovascular intervention on top of early IV thrombolysis fails to generate incremental clinical recanalization benefit over IV rt-PA alone, causing DSMB stopping for statistical futility.
- **PROOF:** ClinicalTrials.gov NCT00359424 (IMS III: Interventional Management of Stroke III Trial) was halted on NINDS/NIH-DSMB recommendation due to futility with no safety concerns. ([source](https://clinicaltrials.gov/study/NCT00359424))

### `BIO-068` — urology_nutraceutical_prophylaxis (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on 90-day oral D-Mannose nutraceutical supplementation to achieve Phase 3 efficacy endpoints for preventing recurrent UTIs in postmenopausal women.
- **WHEN:** Administering oral D-Mannose over a 90-day prevention window as non-antibiotic prophylaxis in postmenopausal women with recurrent urinary tract infections, with or without vaginal estrogen therapy.
- **WHY:** Across postmenopausal cohorts both on and off vaginal estrogen therapy, oral D-Mannose fails to produce sufficient prophylactic effect against recurrent UTIs, causing futility analysis to conclude that primary study objectives cannot be met.
- **PROOF:** ClinicalTrials.gov NCT03395288 (Nutraceutical Efficacy of D-Mannose for rUTI in Postmenopausal Women) was terminated after futility analysis determined study objectives could not be met. ([source](https://clinicaltrials.gov/study/NCT03395288))

### `BIO-072` — cutaneous_oncology_adjuvant_immunotherapy (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume adjuvant PD-1 checkpoint blockade (pembrolizumab) improves recurrence-free survival after curative-intent surgery and radiotherapy in locally advanced cSCC.
- **WHEN:** Administering adjuvant pembrolizumab (MK-3475) versus placebo following curative-intent surgery plus radiotherapy in high-risk locally advanced cutaneous squamous cell carcinoma.
- **WHY:** After curative-intent surgery combined with radiotherapy, adjuvant pembrolizumab fails to demonstrate superiority over placebo in increasing recurrence-free survival (RFS), causing the Phase 3 trial to stop for futility.
- **PROOF:** ClinicalTrials.gov NCT03833167 (KEYNOTE-630 / MK-3475-630: Adjuvant Pembrolizumab vs Placebo in High-Risk LA cSCC) stopped due to futility. ([source](https://clinicaltrials.gov/study/NCT03833167))

### `BIO-074` — antiviral_drug_repurposing_covid19 (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on pleiotropic in-vitro antiviral and immunomodulatory mechanisms to extrapolate Phase 3 outpatient COVID-19 efficacy for repurposed nitazoxanide.
- **WHEN:** Deploying oral antiprotozoal nitazoxanide (NTZ) versus placebo in ambulatory SARS-CoV-2 patients to reduce viral replication, modulate type I IFN/IL-6 responses, and prevent hospitalization.
- **WHY:** Broad preclinical antiviral and immunomodulatory activities (RNA sensing amplification, type I interferon induction, IL-6 inhibition, glycosylation interference) fail to translate into clinical containment of ambulatory COVID-19, triggering an interim futility signal.
- **PROOF:** ClinicalTrials.gov NCT04523090 (Catalysing the Containment of COVID-19: Nitazoxanide vs Placebo) was terminated due to a signal of futility at interim analysis. ([source](https://clinicaltrials.gov/study/NCT04523090))

### `BIO-075` — hematology_first_line_tki_selection (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT deploy third-generation BCR-ABL TKI ponatinib as first-line therapy against imatinib in newly diagnosed chronic-phase CML.
- **WHEN:** Comparing frontline ponatinib directly against standard-of-care imatinib in treatment-naive patients with newly diagnosed chronic-phase chronic myeloid leukemia (CML).
- **WHY:** In newly diagnosed chronic-phase CML where standard-of-care imatinib sets a high tolerability benchmark, ponatinib's safety data fails risk-benefit evaluation and forces premature Phase 3 termination.
- **PROOF:** ClinicalTrials.gov NCT01650805 (EPIC: Ponatinib vs Imatinib in Newly Diagnosed Chronic-Phase CML) was terminated based on evaluation of safety data. ([source](https://clinicaltrials.gov/study/NCT01650805))

### `BIO-079` — pediatric_gi_motility_trials (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume adult-proven prucalopride regimens (low or high dose QD) will show efficacy over placebo in pediatric functional constipation without a strict DMC futility stop.
- **WHEN:** Testing 12-week double-blind low-dose or high-dose daily prucalopride against placebo (followed by 36-week active continuation) in children and teenagers with functional constipation.
- **WHY:** Even with dual dose levels and a 12-week randomized window, prucalopride failed to demonstrate sufficient bowel-movement benefit over placebo in pediatric functional constipation, prompting Data Monitoring Committee futility termination with FDA agreement.
- **PROOF:** NCT04759833 (Two-part pediatric functional constipation trial of low/high-dose prucalopride vs placebo; terminated due to DMC futility decision with FDA agreement). ([source](https://clinicaltrials.gov/study/NCT04759833))

### `BIO-080` — gynecologic_oncology_checkpoint (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER deploy avelumab concurrently with or as maintenance after frontline carboplatin/paclitaxel in unselected newly diagnosed Stage III-IV epithelial ovarian cancer without prior efficacy gating.
- **WHEN:** Treating previously untreated Stage III-IV epithelial ovarian, fallopian tube, or primary peritoneal cancer patients eligible for frontline platinum-based chemotherapy.
- **WHY:** Adding anti-PD-L1 avelumab in combination with and/or following carboplatin/paclitaxel failed to outperform platinum-based chemotherapy alone followed by observation at the planned interim analysis, crossing into efficacy futility.
- **PROOF:** NCT02718417 (JAVELIN OVARIAN 100 international Phase 3 trial; terminated after planned interim analysis showed futility of efficacy for avelumab with or after frontline chemotherapy). ([source](https://clinicaltrials.gov/study/NCT02718417))

### `BIO-081` — surgical_procedural_equipoise (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER launch an emergency-room minimally invasive procedural RCT against an operative standard with a 98% success rate without locking in durable investigator equipoise.
- **WHEN:** Randomizing recurrent or refractory epistaxis patients between emergency room selective packing/cauterization (MICE) and operative sphenopalatine artery (SPA) ligation.
- **WHY:** Even with zero adverse events and a compelling cost-saving hypothesis, a single principal investigator losing clinical equipoise against a 98%-effective surgical gold standard halts randomization and forces trial termination.
- **PROOF:** NCT00666471 (Minimally Invasive Control of Epistaxis [MICE] vs operative SPA ligation; terminated with no adverse events because one PI [BM] no longer felt clinical equipoise). ([source](https://clinicaltrials.gov/study/NCT00666471))

### `BIO-085` — geriatric_prevention_powering (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER base sample-size powering for an inpatient delirium-prevention trial on published literature prevalence without a blinded interim incidence audit to catch low event rates.
- **WHEN:** Designing randomized double-blind placebo-controlled melatonin prophylaxis studies in medically hospitalized older adults (>=65 years) admitted to general medical wards.
- **WHY:** Published high delirium prevalence rates can fail to materialize in the actually enrolled general-ward cohort; a very low observed delirium incidence at interim collapses statistical power and renders benefit unprovable within the planned sample size.
- **PROOF:** NCT06509191 (Melatonin vs placebo for delirium prevention in medical-ward adults >=65; stopped early for futility after interim showed very low delirium incidence and low likelihood of demonstrating benefit). ([source](https://clinicaltrials.gov/study/NCT06509191))

### `BIO-088` — psychiatry_adaptive_ssr (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT expect a late (~75% enrollment) sample-size re-estimation interim analysis in an outpatient adjunctive MDD trial to salvage weak conditional power instead of forcing termination.
- **WHEN:** Running a 2-arm outpatient placebo-controlled Phase 3 trial of adjunctive REL-1017 once daily added to existing antidepressant therapy with planned N=280 and a 75%-enrollment SSR look.
- **WHY:** When an adjunctive MDD candidate fails to generate adequate treatment separation by 75% of planned enrollment (N=280), the prespecified sample-size re-estimation interim exposes unrecoverable conditional power or prohibitive sample expansion, triggering immediate sponsor termination.
- **PROOF:** NCT04855747 (Study REL-1017-302 adjunctive REL-1017 QD vs placebo in MDD; terminated early by sponsor following prespecified SSR interim analysis at ~75% of N=280). ([source](https://clinicaltrials.gov/study/NCT04855747))

### `BIO-090` — infectious_disease_biologics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat FDA emergency IND authorization of convalescent plasma as predictive of mortality reduction in hospitalized COVID-19 adults.
- **WHEN:** When designing or scaling inpatient Phase 3 transfusion trials of COVID-19 convalescent plasma targeting in-hospital mortality, intubation, or ICU length of stay.
- **WHY:** Convalescent plasma transfused after hospital admission for acute COVID-19 failed to show sufficient reduction in in-hospital mortality or respiratory progression, hitting the pre-defined futility threshold at planned interim analysis.
- **PROOF:** ClinicalTrials.gov NCT04348656 (CONCOR-1): despite FDA eIND authorization on March 25, 2020, the pan-Canadian Phase 3 trial met its pre-defined futility threshold at planned interim analysis. ([source](https://clinicaltrials.gov/study/NCT04348656))

### `BIO-093` — trial_enrollment_geopolitics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on steady baseline recruitment in prophylaxis trials when the investigational drug becomes a focal point of media and political polarization.
- **WHEN:** When testing repurposed legacy drugs such as hydroxychloroquine for pre-exposure prophylaxis in frontline emergency department healthcare workers during a pandemic.
- **WHY:** Unproven safety claims amplified by media and political misinformation erode clinician and participant willingness globally, collapsing accrual across parallel international trials simultaneously and halting enrollment before efficacy can be measured.
- **PROOF:** ClinicalTrials.gov NCT04374942 ("Does Hydroxychloroquine Before & During Patient Exposure Protect Healthcare Workers From Coronavirus?"): stopped because unproven HCQ safety issues plus media and political misinformation halted enrollment across global HCQ studies. ([source](https://clinicaltrials.gov/study/NCT04374942))

### `BIO-096` — nephrology_cardiovascular_safety (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume background standard-of-care therapy protects Stage 4 CKD and type 2 diabetes patients from bardoxolone methyl safety liabilities.
- **WHEN:** When administering bardoxolone methyl 20 mg on top of standard of care in Stage 4 chronic kidney disease with type 2 diabetes targeting ESRD and CV death.
- **WHY:** Stage 4 CKD patients with type 2 diabetes already receiving standard of care are at high risk of ESRD progression and cardiovascular death; bardoxolone methyl 20 mg triggered unacceptable safety signals relative to placebo, prompting an IDMC safety termination.
- **PROOF:** ClinicalTrials.gov NCT01351675 ("Bardoxolone Methyl Evaluation in Patients With Chronic Kidney Disease and Type 2 Diabetes"): terminated early upon IDMC recommendation due to safety concerns. ([source](https://clinicaltrials.gov/study/NCT01351675))

### `BIO-103` — cardiac_surgery_arrhythmia_prophylaxis (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT extrapolate small conflicting perioperative studies to deploy intravenous magnesium as routine atrial fibrillation prophylaxis in cardiac surgery.
- **WHEN:** Patients with coronary artery disease or valvular heart disease undergoing cardiac surgery, including high-risk valve surgery cohorts previously excluded from small trials.
- **WHY:** Positive signals from underpowered, conflicting prior magnesium studies fail to hold up in a large definitive randomized trial; even when including high-risk valvular surgery patients, intravenous magnesium does not prevent postoperative atrial fibrillation and triggers DSMB futility termination.
- **PROOF:** Phase 3 MPAACS trial (NCT00250965) of intravenous magnesium in coronary artery disease and valvular heart disease cardiac surgery was terminated by the DSMB after interim futility analysis showed treatment was not efficacious. ([source](https://clinicaltrials.gov/study/NCT00250965))

### `BIO-107` — neutropenia_supportive_nutrition (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT replace a neutropenic diet with a liberalized fresh fruit-and-vegetable diet during prolonged neutropenia solely on FDA food-safety hygiene.
- **WHEN:** Patients undergoing HSCT or remission-induction chemotherapy for acute leukemia or myelodysplastic syndromes (MDS) with prolonged neutropenia.
- **WHY:** Even when both cohorts strictly follow FDA-endorsed food-safety hygiene guidelines, exposing patients with prolonged neutropenia to a liberalized hospital diet containing fresh fruits and vegetables triggers an interim safety stopping rule against the standard neutropenic diet.
- **PROOF:** Phase 3 open-label non-inferiority trial UF-BMT-LDND-101 (NCT03016130) comparing a liberalized fresh-produce hospital diet against a neutropenic diet in HSCT and acute leukemia/MDS induction chemotherapy reached an interim safety stopping rule. ([source](https://clinicaltrials.gov/study/NCT03016130))

### `BIO-108` — inpatient_hyponatremia_trial_design (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT use length of hospital stay as the primary Phase 3 endpoint when testing tolvaptan versus fluid restriction in hospitalized dilutional hyponatremia.
- **WHEN:** Hospitalized patients with symptomatic dilutional hyponatremia or inappropriate ADH syndrome (SIADH) randomized to tolvaptan versus fluid restriction.
- **WHY:** Length of hospital stay fails to separate tolvaptan from fluid restriction reliably enough to meet Phase 3 superiority expectations at interim analysis, triggering futility termination alongside acute inpatient recruitment bottlenecks.
- **PROOF:** Phase 3 trial NCT01227512 comparing tolvaptan versus fluid restriction in hospitalized patients with symptomatic dilutional hyponatremia or SIADH was terminated due to recruitment challenges and interim futility on length of hospital stay. ([source](https://clinicaltrials.gov/study/NCT01227512))

### `BIO-110` — cluster_headache_biologics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume either tested dose regimen of TEV-48125 (fremanezumab) prevents episodic cluster headache attacks over a 13-week preventive window.
- **WHEN:** Adult patients with episodic cluster headache (ECH) treated across two dose regimens of fremanezumab versus placebo in a 13-week preventive trial.
- **WHY:** Across 13 weeks of randomized double-blind preventive therapy, neither tested dose regimen of TEV-48125 demonstrates sufficient separation from placebo in episodic cluster headache prevention, crossing the pre-specified interim futility boundary at 150 evaluated participants.
- **PROOF:** Phase 3 randomized double-blind trial NCT02945046 of two TEV-48125 (fremanezumab) dose regimens versus placebo for episodic cluster headache prevention was terminated at a pre-specified interim futility analysis after 150 participants completed efficacy evaluation. ([source](https://clinicaltrials.gov/study/NCT02945046))

### `BIO-112` — acute_respiratory_distress_syndrome (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT administer albuterol sulfate to mechanically ventilated ALI or ARDS patients expecting faster liberation from mechanical ventilation.
- **WHEN:** Adult patients with Acute Lung Injury (ALI) or Acute Respiratory Distress Syndrome (ARDS) requiring mechanical ventilation due to severe bilateral pulmonary inflammation and edema.
- **WHY:** In severe diffuse pulmonary inflammation and alveolar edema characteristic of ALI and ARDS, administering albuterol sulfate fails to shorten the duration required for unassisted breathing compared with placebo, prompting DSMB termination for futility.
- **PROOF:** Phase 3 randomized trial NCT00434993 evaluating albuterol sulfate versus placebo for reducing time to ventilator-free breathing in Acute Lung Injury and Adult ARDS was stopped for futility by the DSMB. ([source](https://clinicaltrials.gov/study/NCT00434993))

### `BIO-119` — nj_affidavit_of_merit_physician_bar (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER file a New Jersey medical malpractice claim against prescribing physicians in a drug-injury suit without complying with the statutory Affidavit of Merit requirement.
- **WHEN:** When bringing physician malpractice claims alongside pharmaceutical failure-to-warn claims in New Jersey state court (even if later removed to federal court).
- **WHY:** Noncompliance with N.J.S.A. 2A:53A-27 mandates state-court dismissal of claims against the prescribing physician and co-defendant doctors before federal removal, leaving plaintiffs unable to pursue clinician liability.
- **PROOF:** Grobelny v. Baxter Healthcare Corp. (3d Cir. July 24, 2009) (citing state-court dismissal of Dr. Bruno Fang under N.J.S.A. 2A:53A-27). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIO-120` — fda_approval_no_preapproval_preemption (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on FDA marketing approval to preempt state-law negligence claims or punitive damages targeting a drug manufacturer's pre-approval conduct.
- **WHEN:** When asserting federal preemption defenses in tort litigation over an FDA-approved prescription drug (such as the diet pill Redux) later withdrawn for severe toxicity.
- **WHY:** The Sixth Circuit reversed summary judgment on pre-approval negligence and punitive damages claims, holding that FDA approval of Redux in April 1996 did not preempt state-law negligence claims challenging Wyeth's actions taken prior to FDA approval.
- **PROOF:** Wimbush Ex Rel. Estate of Buchanan v. Wyeth (6th Cir. Aug. 18, 2010) (reversing FDA-preemption dismissal of pre-approval Redux negligence and punitive damages claims). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIO-121` — anorectic_redux_delayed_pph_mortality (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat short-term anorectic (Redux) exposure or a post-approval 'small risk' health-professional warning as clinically benign after drug discontinuation or market withdrawal.
- **WHEN:** When evaluating long-term cardiopulmonary risk in patients who ingested Redux for several months during its 1996-1997 availability prior to its September 15, 1997 withdrawal.
- **WHY:** Despite an April 1996 health-professional letter describing only a small risk of life-threatening disease and market withdrawal in September 1997, ingesting Redux for several months in 1996-1997 preceded a November 2001 diagnosis of primary pulmonary hypertension and death in December 2003.
- **PROOF:** Wimbush Ex Rel. Estate of Buchanan v. Wyeth (6th Cir. Aug. 18, 2010) (Redux marketed June 1996 to Sept. 15, 1997; PPH diagnosed Nov. 2001; death Dec. 18, 2003). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIO-123` — fda_new_drug_combination (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER distribute a multi-ingredient drug formulation in interstate commerce without FDA approval under the assumption that matching two active ingredients of an existing drug grants GRAS/GRAE or 1962 grandfather-clause exemption.
- **WHEN:** Shipping a combination suppository (2 mg ergotamine tartrate, 100 mg caffeine, 60 mg pentobarbital, 0.25 mg bellafoline) across state lines when only two active ingredients match an existing product.
- **WHY:** Under 21 U.S.C. §§ 321(p) and 355(a), adding active ingredients such as pentobarbital and bellafoline creates an unapproved 'new drug' outside both the general-recognition exception and the 1962 grandfather clause, resulting in summary-judgment in rem forfeiture and destruction.
- **PROOF:** United States v. 50 Boxes [OF] ... Cafergot P-B Suppositories (D. Mass. 1989-09-01), where summary judgment was granted for the United States ordering forfeiture and destruction of Sandoz's CPB Suppository despite matching ergotamine tartrate and caffeine amounts in Cafergot S. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIO-125` — generic_drug_failure_to_warn (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume federal generic-drug labeling regulations preempt state-law failure-to-warn claims in the Fifth Circuit solely because the generic label matches the brand-name label.
- **WHEN:** Defending state-law failure-to-warn tort claims brought against a generic pharmaceutical manufacturer in the Fifth Circuit after updating the generic label to mirror the FDA-approved brand-name label.
- **WHY:** In Demahy v. Actavis, Inc., the Fifth Circuit extended Wyeth v. Levine's non-preemption principle to generic manufacturers, ruling that federal pharmaceutical regulations do not preempt state failure-to-warn claims even when the generic metoclopramide label matched Reglan's 1985 tardive dyskinesia warning.
- **PROOF:** Demahy v. Actavis, Inc., 593 F.3d 428, 430 (5th Cir. 2010), rejecting federal preemption for generic manufacturer Actavis even though its metoclopramide label comported with Reglan's 1985 tardive dyskinesia warning. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIO-129` — neuro_ophthalmology_toxic_nutritional_workup (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rule out optic nerve neurodegeneration or discharge a patient with progressive visual blind spots solely because brain MRI and slit-lamp exams appear normal.
- **WHEN:** When evaluating a patient reporting spots in front of their eyes or progressive visual darkening whose structural brain MRI and slit-lamp optic nerve appearance show no abnormalities.
- **WHY:** Nutritional and metabolic optic neuropathies such as chronic vitamin B12 deficiency cause bilateral nerve fiber layer loss and central scotomas progressing to 20/200 legal blindness before producing visible optic disc abnormalities on slit-lamp exam or lesions on brain MRI.
- **PROOF:** Chubbyemu ('A Boy Ate Only Chips And French Fries For 10 Years'): patient DA had a normal brain MRI and two normal slit-lamp exams while his sight degraded to 20/200 legal blindness, which was only detected when neuro-ophthalmology testing found bilateral central visual field defects and nerve fiber loss. ([source](https://www.youtube.com/watch?v=VINtwoyaF_8))

### `BIO-138` — emergency_neurotoxicology_disposition (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT discharge a patient with progressive hand weakness and nocturnal pins-and-needles paresthesias for a 2-week outpatient follow-up solely because acute vitals are not immediately life-threatening.
- **WHEN:** In the emergency department when a patient presents with new object-dropping weakness and intense nocturnal hand numbness without an exposure or cosmetic history having been obtained.
- **WHY:** Subacute mercury neurotoxicity accelerates rapidly once peripheral sensory-motor threshold is crossed; deferring evaluation to a routine 2-week specialist visit allows progression within 14 days from distal paresthesias to pan-neurological failure with dysarthria, blurred vision, and ataxia.
- **PROOF:** Chubbyemu ('A Woman Put Mercury Skin Cream On Her Face'): B.D. was sent home from the ER with hand weakness and nocturnal pins-and-needles for a 2-week outpatient follow-up because nothing looked immediately life-threatening, and returned 2 weeks later unable to drive, walk steadily, see clearly, or speak intelligibly. ([source](https://www.youtube.com/watch?v=E680urg4EiY))

### `BIO-139` — neuroimaging_limitations_in_toxic_encephalopathy (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rule out central nervous system toxic encephalopathy when a patient has pan-sensory and motor deficits (slurred speech, blurred vision, ataxia, neuropathy) just because a brain MRI is normal.
- **WHEN:** During emergency neurological workup of rapid 2-week progression from distal limb paresthesias to bulbar, visual, and cerebellar dysfunction.
- **WHY:** Toxic heavy-metal neuropathies such as mercury poisoning produce whole-body motor and sensory failure spanning peripheral nerves and central pathways without necessarily generating acute structural lesions visible on standard brain MRI, falsely reassuring clinicians if used to exclude CNS toxicity.
- **PROOF:** Chubbyemu ('A Woman Put Mercury Skin Cream On Her Face'): when B.D. returned to the ER with slurred speech, blurred vision, unsteady gait, and limb numbness indicating brain involvement, a brain MRI revealed nothing wrong despite severe ongoing mercury neurotoxicity. ([source](https://www.youtube.com/watch?v=E680urg4EiY))

### `BIO-151` — ma_capitation_v28_cliff (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER scale a debt-financed primary care roll-up on full-risk Medicare Advantage capitation assuming historical diagnosis-coding risk scores persist.
- **WHEN:** Value-based primary care groups accepting full-risk capitated PMPM contracts for Medicare Advantage senior populations.
- **WHY:** CMS risk-adjustment model transitions such as V28 overhaul diagnosis-code weights and tighten coding intensity, cutting baseline capitated revenue per patient while senior medical utilization spikes and uncapped downstream claims consume operating liquidity.
- **PROOF:** SPAC-backed Medicare Advantage primary care roll-up Cano Health suffered surging senior utilization under full-risk capitation alongside CMS V28 headwinds, filing pre-arranged Chapter 11 in February 2024 to wipe out legacy equity and convert over $1B of funded debt. ([source](https://www.bankruptcydata.com/feeds/blog/cano-health-bankruptcy))

### `BIO-152` — virtual_capitation_adverse_selection (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER acquire flat-fee or capitated patient panels for a virtual-first clinic without hard actuarial controls over downstream specialty and acute utilization.
- **WHEN:** Digital-first primary care platforms contracting on fixed-fee public or capitated value-based arrangements.
- **WHY:** Virtual-first convenience attracts high-utilization cohorts while rule-based triage trees fail to contain real medical loss ratios; because capitation caps revenue per life, every newly acquired patient with mispriced utilization accelerates net cash burn rather than scaling margin.
- **PROOF:** Babylon Health merged via a 2021 SPAC at a $4.2B valuation touting AI triage (found to rely heavily on basic decision trees), burned through hundreds of millions under flat-fee and capitated contracts, and filed Chapter 7 bankruptcy in August 2023, selling core assets for a fraction of a million dollars. ([source](https://www.whyaifails.com/case-studies/babylon-health-ai-collapse))

### `BIO-153` — telehealth_ryan_haight_waiver_cliff (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER build a telehealth subscription growth engine on temporary Ryan Haight Act waivers or recurring-revenue incentives tied to Schedule II prescribing.
- **WHEN:** Direct-to-consumer digital health platforms prescribing DEA-scheduled stimulants or controlled substances remotely via subscription models.
- **WHY:** The Ryan Haight Act normally mandates a prior in-person medical evaluation before internet controlled-substance prescribing; building paid acquisition and subscription retention around frictionless stimulant refills exposes executives and the corporate entity to federal Controlled Substances Act and fraud prosecutions.
- **PROOF:** DOJ indicted Done Global over a $100M scheme distributing over 40 million Adderall pills using social media targeting and subscription retention mechanics; Founder/CEO Ruthia He and Clinical President David Brody were convicted by a federal jury and sentenced to federal prison. ([source](https://www.justice.gov/opa/pr/digital-health-company-and-medical-practice-indicted-100m-adderall-distribution-scheme))

### `BIO-154` — telehealth_rosca_ad_pixel_phi (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER deploy third-party advertising pixels or high-friction subscription cancellation flows inside a telehealth intake and billing funnel.
- **WHEN:** DTC telehealth startups running paid social retargeting and recurring monthly membership billing on patient intake web apps.
- **WHY:** Standard consumer SaaS growth tracking leaks sensitive patient health conditions to ad networks without authorization, while multi-step cancellation friction violates the Restore Online Shoppers' Confidence Act (ROSCA), triggering multi-million-dollar FTC enforcement.
- **PROOF:** Alongside its DOJ settlement, Cerebral and former leadership settled with the FTC for millions of dollars over deceptive ROSCA subscription-cancellation practices and unauthorized sharing of patients' sensitive health data with third-party advertisers. ([source](https://www.ftc.gov/news-events/news/press-releases/2024/04/proposed-ftc-order-will-prohibit-telehealth-firm-cerebral-using-or-disclosing-sensitive-data))

### `BIO-155` — cpom_friendly_pc_captive_control (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER enforce de facto lay control over a friendly PC via unilateral equity-transfer options, clinician replacement rights, or MSO scheduling mandates.
- **WHEN:** Non-physician MSOs or PE-backed DSOs operating in strict CPOM/CPOD states such as California and New York.
- **WHY:** Regulators and courts look past paper separation to evaluate de facto dominion; restrictive continuity covenants strip nominal physician autonomy, rendering Management Services Agreements void ab initio (forfeiting management fees and risking disgorgement) and inviting private Unfair Competition Law suits.
- **PROOF:** California AG intervention in Art Center Holdings targeted friendly-PC replacement rights and equity-transfer options, following enforcement settlements against Aspen Dental Management and Carbon Health plus private UCL litigation exposure established in Envision Healthcare and Discovery Radiology. ([source](https://www.dorseyhealthlaw.com/california-attorney-general-escalates-corporate-practice-enforcement-in-medical-and-dental-care))

### `BIO-157` — stark_law_dhs_ancillary (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER add in-house imaging, clinical lab, or physical therapy revenue streams to an MSO-backed clinic without strict Stark Law exception structuring.
- **WHEN:** Multi-specialty outpatient clinics or roll-ups expanding ancillary service lines to boost per-visit unit economics for Medicare patients.
- **WHY:** Imaging, labs, and physical therapy are Designated Health Services (DHS) under the federal Stark Law; any indirect financial link between referring physicians and DHS entity profits outside a narrow statutory safe harbor or exception triggers strict-liability False Claims Act clawbacks regardless of intent.
- **PROOF:** Federal Stark enforcement treats non-compliant indirect compensation structures between physician-owned PCs and MSO ancillary entities as prohibited Designated Health Services referrals, exposing associated Medicare claims to False Claims Act liability. ([source](https://www.permithealth.com/post/does-stark-or-the-anti-kickback-statute-apply-to-your-pc-mso))

### `BIO-160` — fixed_fee_schedule_labor_inflation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER project multi-year clinic EBITDA expansion from visit volume when clinician labor floats on agency rates against fixed statutory fee schedules.
- **WHEN:** Cognitive specialty and primary care clinics heavily exposed to Medicare Physician Fee Schedule reimbursement and post-pandemic labor shortages.
- **WHY:** Locum tenens and clinical staffing shortages ratchet baseline clinician wages upward permanently, whereas statutory Medicare conversion factors face recurring flatlining or downward cuts—eliminating price pass-through and compressing unit margin on every incremental visit.
- **PROOF:** Across distressed providers such as Envision Healthcare and Steward Health Care, persistent post-pandemic locum and nursing wage inflation collided with recurring downward Medicare Physician Fee Schedule conversion-factor adjustments, eroding operating margins below debt-service thresholds. ([source](https://www.medcentral.com/biz-policy/three-physician-pay-challenges-loom-in-2025-how-to-combat-them))

### `BIO-163` — venture_debt_binary_covenants (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT layer amortizing venture debt with broad Material Adverse Change (MAC), minimum-cash, or springing-maturity covenants onto a single-asset clinical-stage biotech.
- **WHEN:** When a pre-revenue biotech takes senior secured venture debt ahead of a binary Phase 2/3 clinical readout or FDA decision.
- **WHY:** A missed endpoint crashes the equity 70% to 90% and closes ATM or follow-on equity markets, while the lender simultaneously declares the clinical failure a MAC Event of Default, freezes undrawn tranches, triggers springing maturity or minimum-cash breaches under account control agreements, and accelerates the senior blanket lien over all IP—forcing immediate Chapter 11 or Article 9 foreclosure before the company can pivot.
- **PROOF:** Covington & Burling venture-debt restructuring analyses and Chapter 11 dockets (such as Clovis Oncology's Dec 2022 Delaware Chapter 11 and Athersys' Jan 2024 Chapter 11) document how clinical/commercial shocks paired with rigid liquidity and debt triggers shut off equity access and force asset sales or bankruptcy. ([source](https://www.cov.com/-/media/files/corporate/publications/2025/05/an-overview-of-debt-and-royalty-financing-structures-for-life-sciences-businesses.pdf))

### `BIO-164` — accelerated_approval_confirmatory_trap (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT scale full commercial sales infrastructure on a surrogate-endpoint Accelerated Approval before the post-approval Phase 3 confirmatory trial reads out.
- **WHEN:** When an oncology or rare-disease biotech receives FDA Accelerated Approval based on Phase 2 response rates while a Phase 3 confirmatory trial is ongoing under FDORA.
- **WHY:** Commercial launch SG&A multiplies fixed cash burn just ahead of a binary confirmatory trial; if the Phase 3 trial fails to verify survival or clinical benefit, FDORA empowers the FDA to execute expedited approval withdrawal, wiping out 100% of product revenue overnight while leaving unabsorbed commercial headcount and wind-down liabilities.
- **PROOF:** Oncopeptides' Pepaxto became the first oncology drug whose Accelerated Approval was upheld for expedited withdrawal by FDA CBER in Feb 2024 under FDORA after the Phase 3 OCEAN trial showed inferior overall survival; similarly, Amylyx's Relyvrio failed its Phase 3 PHOENIX trial in March 2024, triggering an 82%–85% stock drop, market pull, and 70% layoffs. ([source](https://endpoints.news/fda-formally-pulls-oncopeptides-cancer-drug-after-prolonged-back-and-forth/))

### `BIO-167` — cro_backlog_cancellation_cliff (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT staff full-time Clinical Research Associates (CRAs) or model multi-year revenue certainty against gross CRO backlog dominated by Phase 1/2 VC-backed biotechs.
- **WHEN:** When a CRO's book-to-bill relies on tentative letters of intent or pre-Phase 3 trials funded by venture-backed or micro-cap biotechs.
- **WHY:** Unlike Big Pharma Phase 3 trials, early-stage biotech trials cancel or throttle enrollment immediately when capital markets tighten; cancellation spikes north of 6%–7% of beginning backlog leave pre-hired CRA headcount unabsorbed on the bench while ASC 606 unbilled receivables and DSO climb due to sponsor milestone disputes.
- **PROOF:** Syneos Health's clinical backlog shrank from $7.5B (end of 2021) to $6.8B (end of 2022) amid biotech funding cancellations, contributing to a ~52% 12-month share drop and 2023 private-equity buyout; separately, ICON plc dropped 37%–40% in Feb 2026 during an internal investigation into 2023–2024 revenue overstatements. ([source](https://firstwordpharma.com/story/5710033))

### `BIO-170` — pbm_mac_transparency_evasion (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on state MAC transparency laws to guarantee positive generic dispensing margins under PBM network contracts.
- **WHEN:** Evaluating state Maximum Allowable Cost (MAC) appeal statutes or projecting generic pharmacy gross-margin floors.
- **WHY:** Even when state MAC laws regulate per-claim generic pricing lists, PBMs bypass per-claim floors through aggregate effective-rate reconciliations and blanket DIR adjustments across a pharmacy's entire network volume.
- **PROOF:** FTC Section 6(b) PBM inquiry analysis documented how PBMs historically circumvented state MAC transparency laws via network-wide retroactive effective-rate adjustments and blanket DIR concessions after the point of sale. ([source](https://www.ftc.gov/system/files/ftc_gov/pdf/pharmacy-benefit-managers-staff-report.pdf))

### `BIO-171` — pbm_vertical_steering_spread (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER model an unaffiliated specialty pharmacy's economics against the specialty-generic margin pool captured by Big-3 PBM-owned pharmacies.
- **WHEN:** Benchmarking specialty pharmacy take-rates or launching an independent dispensing model for high-cost oncology, HIV, or MS generics.
- **WHY:** Vertically integrated PBMs steer high-margin specialty generics to their own affiliated pharmacies—capturing massive markups above NADAC—while excluding or squeezing unaffiliated independents through opaque reimbursement caps.
- **PROOF:** FTC's second interim 6(b) PBM staff report found the Big 3 PBMs (Caremark, Express Scripts, OptumRx) and affiliated pharmacies generated >$7.3B above estimated acquisition cost (NADAC) in 2017–2022 via hundreds-to-thousands-of-percent markups on cancer, HIV, and MS specialty generics. ([source](https://www.ftc.gov/news-events/news/press-releases/2025/01/ftc-releases-second-interim-staff-report-prescription-drug-middlemen))

### `BIO-172` — cosmetic_drug_classification (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER market a cosmetic with cellular-repair, collagen-production, or skin-healing claims under cosmetic labeling rules
- **WHEN:** Drafting packaging, web copy, or social ads for topical serums, anti-aging creams, or acne-adjacent skincare
- **WHY:** Unlike dietary supplements under DSHEA, cosmetics have zero structure/function safe harbor; any physiological-modification claim legally converts the SKU into an unapproved new drug subject to 15-day FDA warning-letter remediation, import detention, and seizure.
- **PROOF:** FD&C Act 21 U.S.C. § 321(g)(1) classifies products intended to affect body structure/function or treat conditions like eczema as unapproved new drugs under §§ 505(a) and 502, triggering FDA Warning Letters and parallel FTC Section 5 scrutiny. ([source](https://www.offitkurman.com/offit-kurman-blogs/fda-and-ftc-legal-boundaries-for-cosmetics))

### `BIO-177` — cmo_moq_stability_liability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER commit to commercial CMO MOQ runs or sign acceptance clauses before real-time stability passes in final primary packaging
- **WHEN:** Executing Master Service Agreements and opening commercial POs for active skincare (Vitamin C, retinol) or probiotics
- **WHY:** Scaling to 50,000+ MOQ units before final-container stability finishes converts packaging-formula incompatibilities into stranded raw-material and batch-scrap write-offs—plus mandatory recalls and tort liability if fault allocation isn't carved out in the MSA.
- **PROOF:** Under MoCRA and 21 CFR Part 111, stability failures (active degradation, preservative collapse, container leaching) trigger mandatory FDA recall authority and hand plaintiffs "negligence per se" liability when cGMP or safety substantiation records fail. ([source](https://www.gtlaw.com/en/insights/2022/12/potential-litigation-impacts-of-the-modernization-of-cosmetics-regulation-act-of-2022))

### `BIO-178` — otc_sunscreen_spf_drift (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT formulate or market an SPF sunscreen under cosmetic-only stability assumptions without full OTC Monograph M020 and 21 CFR 201.327 testing
- **WHEN:** Launching mineral or chemical SPF moisturizers, tinted balms, or spray sunscreens with third-party CMOs
- **WHY:** Any formulation-to-packaging drift that drops determined SPF below the principal display panel rating turns the batch into an adulterated/misbranded OTC drug, triggering FDA enforcement and retailer-wide recalls.
- **PROOF:** Sunscreens are regulated as OTC drugs under CARES Act Monograph M020 (replacing stayed 21 CFR Part 352), requiring in vivo SPF (21 CFR 201.327(i)) and Broad Spectrum (201.327(j)) validation where stability-induced SPF drift below label claim forces misbranding recalls. ([source](https://www.fda.gov/media/122882/download))

### `BIO-181` — wrong_route_drug_delivery (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER supply enteral feeding, neuraxial/intrathecal catheters, or vinca-alkaloid chemotherapy syringes with universal Luer-lock connectors capable of mating to IV or spinal ports.
- **WHEN:** When specifying connector hardware or compounding protocols for enteral nutrition, neuraxial anesthesia, or intravenous vincristine.
- **WHY:** Physical compatibility of universal Luer tapers turns human slips into lethal cross-route infusions: intrathecal vincristine causes ascending irreversible paralysis and agonizing death, while intravenous enteral feeding causes fatal sepsis and embolism.
- **PROOF:** FDA Safety Communications & ISO 80369 standards: transitioning to mechanically incompatible ENFit (ISO 80369-3) enteral and 20%-smaller NRFit (ISO 80369-6) neuraxial connectors plus minibag dilution of vincristine eliminates physical Luer wrong-route misconnections. ([source](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/safety-considerations-mitigate-risks-misconnections-small-bore-connectors-intended-enteral))

### `BIO-184` — trial_randomization_bias (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT condition randomization on biomarker response and short-term tolerability in an open-label active-drug run-in when evaluating net clinical safety or generalizing trial risk.
- **WHEN:** When structuring a pivotal randomized controlled trial with a pre-randomization open-label titration or enrichment phase to filter for surrogate-marker responders.
- **WHY:** Excluding non-responders and early intolerant dropouts prior to randomization blinds the randomized comparison to acute drug toxicity and biases the cohort toward an artificially favorable subset, yet still fails to prevent delayed fatal pro-arrhythmia in the enriched survivors.
- **PROOF:** Per NCT00000526 and NEJM 1991 (PMID 1900101), CAST required an open-label titration run-in so only the 1,727 responders whose ectopy was suppressed were randomized (1,455 to encainide/flecainide/placebo; 272 to moricizine/placebo); even in this pre-selected responder cohort, encainide/flecainide caused excess sudden death (halted April 1989) and moricizine was later halted (August 1991) for excess deaths. ([source](https://clinicaltrials.gov/study/NCT00000526))

### `BIO-186` — subgroup_post_hoc_bias (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on post-hoc stratification by post-randomization biomarker changes to cleanly separate on-target class toxicity from molecule-specific off-target effects without orthogonal mechanistic testing.
- **WHEN:** When interpreting unexpected trial mortality via post-hoc subgroup splits defined by post-baseline laboratory shifts such as serum potassium or bicarbonate changes.
- **WHY:** Stratifying on post-randomization laboratory trajectories introduces collider and confounding bias from baseline renal reserve, diuretic exposure, and frailty, leaving on-target vs off-target attribution unresolved unless tested head-to-head against a structurally distinct class comparator.
- **PROOF:** In ILLUMINATE (PMID 17984165), post-hoc analyses linked excess deaths to greater-than-median potassium drops or bicarbonate increases, yet CETP-mediated harm could not be excluded until PMC2440088 demonstrated torcetrapib—unlike comparator anacetrapib—acutely releases adrenal aldosterone/corticosterone and elevates BP via an adrenal-dependent, CETP-independent pathway. ([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC2440088/))

### `BIO-188` — preclinical_signal_triage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT dismiss mild-to-moderate transient cytokine elevations or acute T-cell lymphopenia in animal toxicology studies as benign pharmacodynamics when subjective symptoms cannot be measured in animals.
- **WHEN:** When reviewing preclinical primate and rodent immunology packages prior to approving first-in-human dosing for T-cell-directed biologics.
- **WHY:** Rodents and primates cannot report early subjective cytokine prodromes (headache, myalgia, nausea), and acute peripheral lymphopenia via splenic/nodal T-cell sequestration can be the sole visible preclinical signature of massive T-cell activation that erupts into lethal shock in humans.
- **PROOF:** In TGN1412 (PMC2269728; PMC5020770), low-level cytokine/interferon elevations recorded in preclinical cynomolgus studies were overlooked in the investigator brochure, and rat anti-CD28 JJ316 studies (JCI 2008, PMC2269728) showed severe T-cell lymphopenia from lymphoid trapping without reproducing the human cytokine storm. ([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC2269728/))

### `BIO-193` — chemotherapy_protocol_dosing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER issue clinical-trial chemotherapy protocols using cumulative multi-day doses in phrasing that can be misread as a daily dose without explicit per-day caps.
- **WHEN:** Authoring, transcribing, or pharmacy-verifying multi-day high-dose oncology or experimental clinical-trial regimens.
- **WHY:** Complex research protocol prose (e.g., total course dose over N days) induces systematic interpretation ambiguity across hierarchical tiers: fellows assume the attending's protocol specifies daily doses, and oncology pharmacists defer to the trial protocol sheet rather than challenging a 4-fold daily multiplier—leading to repeated lethal administration over multiple days and weeks-long blind spots before discovery.
- **PROOF:** Betsy Lehman postmortem investigation (1994, Dana-Farber Cancer Institute): Globe health columnist Betsy Lehman died in a breast cancer clinical trial after receiving four times the intended daily dose of cyclophosphamide over four consecutive days (~4x total prescribed dose); the overdose—and a second patient's non-fatal overdose—went unrecognized by oncologists, fellows, and pharmacists for weeks. ([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC11541923/))

### `BIO-194` — wrong_route_device_forcing_functions (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on behavioral warnings, separate checklists, or staff seniority to prevent lethal wrong-route injections when intravenous and intrathecal ports share physically compatible connectors.
- **WHEN:** Administering high-alert intravenous chemotherapeutics or oral/enteral liquids in the same clinical session or room as intrathecal or central-line procedures.
- **WHY:** Under cognitive fatigue, multitasking, or tray co-location, clinicians routinely perform automatic motor actions whenever two syringes and ports physically mate. Because intrathecal vincristine is near-universally fatal and cannot be reversed once injected, any safety architecture relying on human label-reading instead of physically incompatible connectors (forcing functions) mathematically guarantees eventual lethal cross-route errors.
- **PROOF:** Wayne Jowett inquiry / Toft Report (2001, Nottingham UK): 18-year-old leukemia patient died after intravenous-only vincristine was mistakenly injected intrathecally into his spinal cord; Professor Brian Toft's inquiry concluded individual vigilance fails against compatible syringe connectors, driving NHS redesigns of non-interchangeable neuraxial delivery devices. ([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC1120176/))

### `BIO-195` — clinical_trial_regulatory_governance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT co-author a joint regulator-sponsor Advisory Committee briefing document or hold undocumented working-group calls before internal biostatistics consensus exists.
- **WHEN:** Reviewing discordant, incomplete, or futility-terminated Phase 3 clinical trial datasets where sponsors seek rescue via post-hoc subgroup analyses.
- **WHY:** Joint briefing documents give sponsors advance visibility and editorial entanglement in agency responses while sidelining dissenting statistical reviewers until days before submission—creating confirmation bias, undermining advisory independence, and collapsing post-approval clinical and payer adoption.
- **PROOF:** The Dec 2022 House Oversight & E&C Joint Staff Report on Aduhelm documented >=115 FDA-Biogen contacts (40+ working group meetings, 66 unmemorialized calls/emails), FDA asking Biogen on Oct 9, 2020 to move FDA text into Biogen's section, Biometrics I given only 2–3 days notice, 0/11 PCNS AdComm votes (Nov 2020), and 3 AdComm resignations. ([source](https://oversightdemocrats.house.gov/imo/media/doc/2022-12-29.COR%20&%20E&C%20Joint%20Staff%20Report%20re.%20Aduhelm.pdf))

### `BIO-196` — accelerated_approval_surrogate_endpoints (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT pivot a rejected traditional BLA to an unvalidated accelerated-approval surrogate endpoint three weeks before decision or grant a label broader than trial stages.
- **WHEN:** Rescuing failed pivotal trials in high-unmet-need diseases using a biomarker surrogate that contradicts the regulator's own published industry guidance.
- **WHY:** Approving an unvalidated biomarker surrogate on an abbreviated 3-week pivot with a 9-year confirmatory deadline and an overbroad disease label triggers medical revolt, label retraction, and payer National Coverage Determination denial—gutting commercial viability.
- **PROOF:** Per the Dec 2022 House Joint Staff Report, after an Apr 7, 2021 council rejected traditional approval for Aduhelm, FDA pivoted on Apr 28 to accelerated approval (June 7, 2021) without reconvening AdComm, despite Feb 2018 FDA guidance calling beta-amyloid unreliable; broad labeling was narrowed July 7, 2021, and $56k/yr pricing ($12B/yr Medicare risk) ended in CMS non-coverage. ([source](https://oversightdemocrats.house.gov/imo/media/doc/2022-12-29.COR%20&%20E&C%20Joint%20Staff%20Report%20re.%20Aduhelm.pdf))

### `BIO-198` — food_allergy_immunology (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume a 12-month hiatus from peanut consumption after early childhood tolerance automatically erases protection or induces allergy relapse.
- **WHEN:** Child who established peanut consumption from infancy (4–10 months) through age 5 undergoes a prolonged temporary avoidance period.
- **WHY:** Early dietary introduction during infancy induces durable immunological oral tolerance rather than transient desensitization, so protection persists across extended avoidance rather than resetting to baseline sensitivity.
- **PROOF:** LEAP-On (Persistence of Oral Tolerance to Peanut, FARE summary): children who consumed peanut from infancy through age 5 and then strictly avoided peanut foods for a full year from age 5 to age 6 remained 74% less likely to have peanut allergy than lifelong avoiders. ([source](https://www.foodallergy.org/resources/learning-early-about-peanut-allergy-leap))

### `BIO-199` — pediatric_infectious_disease (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER administer bactericidal antibiotics to clear gut Clostridium botulinum when infant botulism is suspected—and DO NOT delay antitoxin pending stool confirmation.
- **WHEN:** Afebrile infant <12 months presents with acute constipation (90% of cases), poor suck, ptosis, weak cry, and hypotonia mimicking neonatal sepsis.
- **WHY:** Bactericidal antibiotics lyse vegetative C. botulinum cells inside the intestinal lumen and release a sudden bolus of intracellular botulinum neurotoxin, accelerating neuromuscular and respiratory paralysis while clinicians wait days for mouse-bioassay stool confirmation.
- **PROOF:** MSD Manual Professional Edition (citing Rao et al., CDC MMWR Recomm Rep 2021;70(2):1–30): stool confirmatory testing takes days so treatment must not wait, and antibiotics are withheld because they may lyse C. botulinum in the gut and increase toxin availability. ([source](https://www.msdmanuals.com/professional/infectious-diseases/anaerobic-bacteria/infant-botulism))

### `BIO-201` — pediatric_infectious_disease (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT withhold or delay Human Botulism Immune Globulin (BIG-IV / BabyBIG) beyond early admission while pursuing exhaustive MRI, EMG, or stool toxin bioassays.
- **WHEN:** Hospitalized infant presents with clinical hallmarks of infant botulism (constipation, bulbar weakness, descending hypotonia) before lab assays return.
- **WHY:** BIG-IV only neutralizes circulating unbound neurotoxin, not toxin already internalized at motor endplates; delaying infusion while waiting days for confirmatory stool tests locks in weeks of avoidable paralysis, mechanical ventilation, and ICU morbidity.
- **PROOF:** Arnon et al. (NEJM 2006, PMID 16452558, N=122 California RCT + N=382 open-label study): BIG-IV given within 3 days cut mean hospital stay from 5.7 to 2.6 weeks (P<0.001), ICU stay by 3.2 weeks (P<0.001), mechanical ventilation by 2.6 weeks (P=0.01), tube/IV feeding by 6.4 weeks, and hospital charges by $88,600 (open-label <=7 days: 2.2 weeks). ([source](https://pubmed.ncbi.nlm.nih.gov/16452558/))

### `BIO-203` — herb_drug_interactions (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on combined oral contraceptives as sole pregnancy protection during concurrent standard-extract St. John's wort use, even in long-term adherent pill users.
- **WHEN:** Woman stabilized on ethinyl estradiol/progestin oral contraceptives (>3 months) starts St. John's wort and develops breakthrough bleeding or assumes botanicals do not affect hormonal contraception.
- **WHY:** St. John's wort induces CYP3A4 clearance of both ethinyl estradiol and progestins proportionally to systemic CYP3A induction, triggering intermenstrual bleeding, follicular maturation, and probable ovulation—while negative studies using low-hypericin extracts create false reassurance across standard commercial preparations.
- **PROOF:** Hall et al. (Clin Pharmacol Ther, Dec 2003; n=12 women on Ortho-Novum 1/35 + SJW 300 mg 3x/day) observed breakthrough bleeding rise from 2/12 to 7/12 women, with midazolam oral clearance over twice as high in bleeders (215.9±66.5 vs 97.5±37.2 L/h, p=0.005); Berry-Bibee et al. (Contraception, Dec 2016) confirmed follicular growth and probable ovulation. ([source](https://scholarcommons.towerhealth.org/gme_int_med_resident_program_read/380/))

### `BIO-205` — food_drug_pharmacokinetics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume switching from grapefruit to lime juice or citrus marmalade eliminates CYP3A4 drug-interaction risk, or trust a negative acute (<1-hour) co-ingestion screen.
- **WHEN:** Patient on tacrolimus or another narrow-margin CYP3A4 substrate avoids whole grapefruit but consumes lime juice, Seville oranges, pomelos, or citrus marmalade, or an interaction study tests only <1 h co-exposure.
- **WHY:** While 6',7'-dihydroxybergamottin (DHB) inhibits CYP3A4 >=85% within 30 minutes, bergamottin (BG)—present without DHB in foods such as lime juice—exhibits delayed, substrate-dependent onset that spares or activates certain substrates for <1 hour before catching up to >=70% inhibition and 40–50% enzyme degradation hours later.
- **PROOF:** Paine et al. (J Pharmacol Exp Ther, 2005; PMID 15485894) showed in CYP3A4 Caco-2 cells that bergamottin spared/activated midazolam 1'-hydroxylation at <1 h yet hit >=70% inhibition by 3 h with 40–50% CYP3A4 protein loss after just 30-min exposure; Peynaud et al. (2007, in UCalgary CPT Pearl) reported severe tacrolimus overdosage from 1.5 kg of masked-grapefruit orange marmalade over 1 week. ([source](https://pubmed.ncbi.nlm.nih.gov/15485894/))

### `BIO-207` — immunoassay_supplement_interference (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rule out acute myocardial infarction on a normal or low troponin value alone if the patient takes biotin supplements and the hospital runs an unmitigated streptavidin-biotin immunoassay.
- **WHEN:** Patient with acute chest pain or ischemic symptoms has unexpectedly normal/low troponin while taking multivitamins, hair/skin/nail formulas (serum biotin >1 ng/mL), or therapeutic biotin up to 300 mg/day (>1,000 ng/mL).
- **WHY:** Sandwich troponin immunoassays built on biotin-streptavidin capture rely on biotinylated antibodies anchoring to a streptavidin solid phase; high circulating biotin saturates streptavidin binding sites, preventing capture of the troponin-antibody complex and yielding a life-threatening false-negative troponin while historical IVD validation only tested 30 µg/day dietary levels (<1 ng/mL).
- **PROOF:** FDA Safety Communications (Nov 2017, Nov 2019) and FDA Guidance for Industry (Oct 2020) document continued adverse event reports of falsely low troponin results on unmitigated assays (e.g., Cardiac STATus SPECTRAL'S TROPONIN I K014105, Nano-Check AMI cTnI K102131) and recommend testing up to 3,500 ng/mL biotin (3x the >1,000 ng/mL level seen at 300 mg/day). ([source](https://www.fda.gov/medical-devices/in-vitro-diagnostics/biotin-interference-troponin-lab-tests-assays-subject-biotin-interference))

### `BIO-208` — immunoassay_supplement_interference (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT diagnose or treat hyperthyroidism from suppressed TSH and elevated free T4/T3 results that clash with a euthyroid clinical exam without first checking for biotin supplementation.
- **WHEN:** Clinically euthyroid patient taking OTC hair/skin/nail supplements or high-dose biotin presents with a Graves'-like biochemical panel (falsely low TSH paired with falsely elevated free T4/T3).
- **WHY:** Excess serum biotin produces opposite directional errors across immunoassay formats: in sandwich assays (such as TSH) free biotin blocks antibody capture to generate falsely LOW readings, whereas in competitive assays (such as free T4/T3) it displaces labeled analog to generate falsely HIGH readings—perfectly mimicking primary hyperthyroidism.
- **PROOF:** FDA Guidance for Industry (Oct 2020, citing Piketty et al. 2017, Chun 2017, and Barbesino 2016) and FDA Safety Communications (Nov 2017, Nov 2019) document spurious endocrine immunoassay profiles from supplement-elevated serum biotin (>1 ng/mL to >1,000 ng/mL) causing misdiagnosis and inappropriate patient management. ([source](https://www.fda.gov/media/127915/download))

### `BIO-209` — anticoagulation_nutrition (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER instruct patients on warfarin therapy to strictly eliminate all dietary vitamin K rather than maintaining a stable, consistent daily vitamin K intake.
- **WHEN:** Patient on maintenance warfarin therapy exhibits erratic INR swings or abruptly cuts out all green vegetables after hearing that vitamin K counteracts warfarin.
- **WHY:** Stripping dietary vitamin K to near zero removes the physiological buffer against minor intake fluctuations, amplifying relative INR volatility and bleeding risk whenever small unrecognized vitamin K pulses occur—whereas steady daily phylloquinone intake (~65–80 µg/day) lets warfarin dosing equilibrate stably.
- **PROOF:** Booth & Centurelli (Nutr Rev, 1999; PMID 10568341) established that consistent dietary vitamin K intake meeting 65–80 µg/day is the standard practice for stable anticoagulation, while Booth (Nutr Rev, 2010; PMID 20384848) and Lurie et al. (Br J Clin Pharmacol, 2010) highlight randomized trial evidence that dietary vitamin K guidance stabilizes unstable oral anticoagulation beyond CYP2C9/VKORC1 genetics. ([source](https://pubmed.ncbi.nlm.nih.gov/10568341/))

### `BIO-217` — first_in_human_dose_selection (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT derive first-in-human starting doses for high-risk immune agonists by dividing animal NOAEL by a large fixed divisor (e.g., 1/500th) or infuse an entire 6-subject cohort at 10-minute intervals without MABEL modeling.
- **WHEN:** Designing first-in-human starting doses and intra-cohort sentinel dosing intervals for novel mechanism-of-action biological agonists.
- **WHY:** A 1/500th NOAEL dose can still saturate human target receptors near maximum immunostimulation when animal NOAEL reflects species-specific signaling attenuation, and 10-minute staggered infusions dose every volunteer before the 60-90 minute cytokine cascade presents clinically.
- **PROOF:** On March 13, 2006 at Northwick Park (TeGenero/PAREXEL), 0.1 mg/kg TGN1412 (1/500th of the 50 mg/kg macaque NOAEL) was infused over 3-6 min every 10 min starting 8:00 AM; all 6 active recipients suffered systemic cytokine storm within 90 min, ARDS/renal failure/DIC within 12-24 h, and 1-2 weeks of multi-organ failure (St. Clair, JCI 2008). ([source](https://dm5migu4zj3pb.cloudfront.net/manuscripts/35000/35382/cache/35382.2-20201218131322-covered-e0fd13ba177f913fd3156f593ead4cfd.pdf))

### `BIO-219` — phase_1_pk_pd_escalation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER advance a multiple-ascending-dose (MAD) cohort to daily doses whose accumulated exposure exceeds the highest tolerated single-ascending-dose (SAD) exposure while omitting daily vital, ECG, physical, and neurological exams on MAD Days 3-9.
- **WHEN:** Transitioning from SAD to MAD cohorts and scheduling inpatient safety monitoring for CNS-penetrant small molecules.
- **WHY:** Multi-day drug or metabolite accumulation pushes tissue concentrations past the highest acute SAD exposure around Days 5-6, and skipping mid-week clinical and neurological exams removes the last safety net before irreversible brainstem and hippocampal necrosis occurs.
- **PROOF:** In Bial/Biotrial's 2016 Rennes Phase 1 trial of BIA 10-2474 (84 HVs; SAD 0.25-100 mg, MAD 2.5-100 mg/d x 10 d planned), no vitals, ECGs, physical exams, or neuro exams were scheduled on MAD Days 3-9 (only 1 lab set on Day 5); at 50 mg/d MAD—whose accumulated exposure likely exceeded 100 mg SAD—5 of 6 active subjects developed bilateral symmetric hemorrhagic lesions in pons and hippocampus on Days 5-6 (1 died, 4 injured; Müller SOT 2016). ([source](https://www.toxicology.org/groups/ss/rsess/doc/BIA_10-2474_background_Lutz%20Mueller.pdf))

### `BIO-229` — solid_organ_transplantation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER procure organs from a donor with acute encephalopathy, dysphagia, or cardiac arrest when the DRAI records an animal scratch or bite within the prior year.
- **WHEN:** When a donor's Donor Risk Assessment Interview (DRAI) discloses a mammal scratch/bite (e.g., skunk or bat) weeks earlier and donor serum rabies antibody is negative.
- **WHY:** Rabies patients frequently remain seronegative in serum at brain death while presenting with hallucinations, dysphagia, or cardiac arrest; routine rapid donor screening omits rabies RNA, transmitting fatal silver-haired bat variant rabies to recipients and exposing hundreds of contacts.
- **PROOF:** CDC MMWR (Dec 4, 2025; mm7439a1) documented an Idaho donor scratched by a skunk ~6 weeks before death whose DRAI noted the scratch and whose day-3 serum was rabies-antibody negative; an Ohio kidney recipient died 51 days post-transplant, 3 cornea grafts were removed, and 46/357 contacts needed PEP. ([source](https://www.cdc.gov/mmwr/volumes/74/wr/mm7439a1.htm))

### `BIO-016` — interventional_endoscopy_oncology (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** Do not administer Mitomycin C via endoscopic injection into pharyngoesophageal stenosis tissue.
- **WHEN:** Patients with Esophageal Stenosis, Deglutition Disorders, Head and Neck Neoplasms, or Esophageal Neoplasms receiving endoscopic injection of Mitomycin C for pharyngoesophageal stenosis (NCT03540953).
- **WHY:** Direct endoscopic injection of Mitomycin C into pharyngoesophageal stenotic tissue caused local tissue breakdown manifested as ulcer development and intense neck pain in 100% ("all of them") of treated participants, forcing study termination (the record does not specify dosage or downstream cellular mechanism beyond local ulceration and pain).
- **PROOF:** NCT03540953 (Endoscopic Injection of Mitomycin C for the Treatment of Pharyngoesophageal Stenosis, sponsor Fauze Maluf Filho) was terminated because "adverse events was observed in all of them, with intense neck pain and ulcer evelopment". ([source](https://clinicaltrials.gov/study/NCT03540953))

### `BIO-114` — iud_uterine_perforation_bowel_embedment (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a copper IUD (CU-7) was harmlessly expelled or remains safely intrauterine after a patient conceives and delivers a child.
- **WHEN:** When performing postpartum surgery (such as tubal ligation) or managing pregnancy in a patient with a history of copper IUD implantation.
- **WHY:** Three years after CU-7 implantation, the patient conceived and gave birth, and during tubal ligation surgery the next day the device was discovered to have perforated the uterus and become partially embedded in her small bowel.
- **PROOF:** Connie Hill, William Hill v. Searle Laboratories, 884 F.2d 1064 (8th Cir. 1989) (CU-7 implanted in 1981; birth and postpartum tubal ligation three years later). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIO-118` — ivig_preop_itp_thromboembolism (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER administer consecutive-day intravenous immunoglobulin (IGIV/IVIG) infusions before splenectomy without mitigating acute arterial and venous thrombotic risk.
- **WHEN:** When preparing a patient with Idiopathic Thrombocytopenic Purpura (ITP) for surgical splenectomy using multi-day IGIV infusions.
- **WHY:** IGIV treatments administered on February 7 and 8, 2002 in preparation for splenectomy caused multiple thrombotic events (blood clots in blood vessels, arteries, or veins), resulting in a pulmonary embolism and permanent reduction of left kidney function.
- **PROOF:** Grobelny v. Baxter Healthcare Corp. (3d Cir. July 24, 2009) (Feb. 7-8, 2002 IGIV treatments prior to planned splenectomy for ITP). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIO-122` — ssri_reinitiation_akathisia_suicidality (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER re-prescribe an SSRI (Zoloft) to a patient who previously discontinued it due to side effects without intensive early monitoring during the initial two-week re-titration window.
- **WHEN:** When re-initiating selective serotonin reuptake inhibitor therapy (Zoloft) in a patient with major depressive disorder and prior SSRI side-effect intolerance.
- **WHY:** As summarized from the complaint in the court's summary-judgment background, refilling Zoloft after prior side-effect-driven discontinuation caused pronounced akathisia, insomnia, mania, agitation, emotional blunting, paradoxical worsening of depression, and emergent suicidality culminating in suicide two weeks after prescription.
- **PROOF:** Cartwright v. Pfizer, Inc., 369 F. Supp. 2d 876 (E.D. Tex. 2005) (No. 6:04CV292, summarizing Plaintiffs' Complaint ¶¶ 13-14 regarding May 30, 2002 suicide). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIO-124` — metoclopramide_chronic_reflux (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT maintain multi-year continuous metoclopramide (Reglan) therapy for gastroesophageal reflux without monitoring and mitigating tardive dyskinesia risk.
- **WHEN:** Prescribing or refilling generic metoclopramide over prolonged periods (such as four years of continuous use) to treat gastroesophageal reflux.
- **WHY:** Long-term ingestion of metoclopramide carries an FDA-recognized risk (mandated on Reglan labeling since 1985) of causing tardive dyskinesia, a severe neurological movement disorder, turning chronic reflux symptom management into disabling iatrogenic injury.
- **PROOF:** Demahy v. Actavis, Inc., 593 F.3d 428, 430 (5th Cir. 2010), documenting a patient who developed tardive dyskinesia after four years of generic metoclopramide refills prescribed for gastroesophageal reflux. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIO-134` — organomercury_laboratory_biosafety (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume standard disposable laboratory gloves protect against liquid dimethylmercury or treat a 2-drop spill onto a gloved hand as harmless after routine cleanup.
- **WHEN:** When pipetting or transferring liquid organic mercury compounds (dimethylmercury), especially when hands have been sweating inside gloves during extended bench work.
- **WHY:** Liquid dimethylmercury penetrates standard laboratory gloves and absorbs through intact skin—compounded by prolonged glove wear and sweat—allowing even 2 drops without bare-skin contact to produce lethal blood mercury levels exceeding 4,000 mcg/L (4,000x the upper limit of normal).
- **PROOF:** Chubbyemu / NEJM 1998; 338:1672-1676 ('A Scientist Spilled 2 Drops Organic Mercury On Her Hand'): Dartmouth chemistry professor Dr. Karen Wetterhahn spilled 2 drops of dimethylmercury onto the back of her gloved hand while sweating inside gloves, cleaned up per protocol, and developed blood mercury over 4,000 mcg/L. ([source](https://www.youtube.com/watch?v=NJ7M01jV058))

### `BIO-173` — implied_disease_claims (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on the mandatory DSHEA disclaimer to shield brand names, meta-tags, or customer testimonials implying disease treatment
- **WHEN:** Naming supplement SKUs, configuring SEO meta-tags, or publishing buyer reviews alongside structure/function copy
- **WHY:** Founders treat the DSHEA disclaimer as a legal forcefield, yet 21 CFR 101.93(g) treats contextual references to abnormal biomarkers, diseased organs, or user-reported symptom cures as illegal drug claims that bypass structure/function eligibility.
- **PROOF:** Under 21 CFR § 101.93(g), the FDA evaluates overall context—including brand names, vignettes, symbols, and meta-tags—meaning implied disease claims convert a supplement into an unapproved new drug regardless of the disclaimer, and require ODSP notification within 30 days of first marketing. ([source](https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-101/subpart-F/section-101.93))

### `BIO-175` — ftc_substantiation_penalties (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on ingredient-supplier white papers or animal studies to substantiate cosmetic or supplement efficacy claims after 2022
- **WHEN:** Approving clinical-sounding efficacy copy ("reduces hair loss", "boosts cellular energy") for beauty or nutraceutical ads
- **WHY:** Once placed on notice via FTC Penalty Offense letters, unsubstantiated claims lacking human RCTs trigger statutory civil penalties exceeding $50,000 per ad impression or violation without needing a prior cease-and-desist order.
- **PROOF:** The FTC Health Products Compliance Guidance replaced the 1998 supplement guide, extending rigorous randomized controlled human trial (RCT) substantiation expectations to cosmetics and OTC claims, backed by >$50,000 per-violation Penalty Offense notices under Section 5(m)(1)(B). ([source](https://www.dglaw.com/can-you-back-that-claim-up-ftc-sends-nearly-700-notices-about-substantiating-product-claims/))

### `BIO-179` — lab_fraud_benzene_contamination (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER accept a single contract lab's SPF report or unvetted hydrocarbon aerosol propellant batch without independent analytical verification
- **WHEN:** Qualifying contract testing laboratories for SPF/safety dossiers or sourcing hydrocarbon-propelled aerosol dry shampoos and sunscreens
- **WHY:** Blind reliance on a single testing vendor or unscreened propellant lot exposes the brand to criminal-tainted invalidation of every compliance dossier on file or carcinogen-driven MDL class actions and recalls.
- **PROOF:** AMA Laboratories owner Gabriel Letizia Jr. received 60 months in prison in May 2022 for a 30-year $46M fraud fabricating SPF/safety panel data for hundreds of beauty clients, while Valisure benzene detections triggered P&G's $8M aerosol MDL settlement and Unilever/Kenvue recalls. ([source](https://www.justice.gov/usao-sdny/pr/owner-consumer-products-testing-company-sentenced-60-months-prison-fraud-scheme))

### `BIO-182` — iv_dead_space_pharmacokinetics (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER flush or rapidly increase a primary carrier line downstream of a manifold or catheter hub containing residual high-potency vasoactive or neonatal micro-volume medication.
- **WHEN:** When switching infusions, clearing lines, or altering primary carrier flow rates in patients receiving low-flow vasoactive drips or neonatal micro-doses.
- **WHY:** Fluid trapped in syringe hubs, needleless connectors, and tubing dead space acts as a concentrated reservoir; pushing a standard flush or raising carrier flow propels that entire dead-space bolus into the bloodstream at the flush's velocity, causing acute hemodynamic crisis or neonatal overdose.
- **PROOF:** ISMP & NIH neonatal/vasoactive dead-space medication safety alerts: residual dead-space volume in catheter hubs and manifolds produces delayed onset followed by catastrophic bolus overdoses when carrier rates jump or flushes clear trapped high-alert drugs (e.g., digoxin, inotropes). ([source](https://www.ismp.org/sites/default/files/attachments/2017-11/ISMP97-Guidelines-071415-3.%20FINAL.pdf))

### `BIO-191` — respiratory_ventilator_materials (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER clean respiratory devices containing internal PE-PUR acoustic foam with ozone/UV sanitizers, and never abruptly halt life-sustaining recalled ventilators without a backup.
- **WHEN:** Maintaining, cleaning, or triaging recalled Philips Respironics first-generation DreamStation, System One, BiPAP, or mechanical ventilators
- **WHY:** Polyester-based polyurethane (PE-PUR) sound-abatement foam inside the air path degrades under heat, humidity, and especially ozone cleaning, releasing inhalable black particulates and invisible toxic/carcinogenic VOCs; however, abruptly stopping life-sustaining ventilators without a replacement causes immediate hypoxic fatality.
- **PROOF:** FDA Class I Recall (June 2021) and April 9, 2024 federal district court Consent Decree impacting 15 million Philips Respironics CPAP, BiPAP, and ventilator devices globally; Philips reported a deceptive 0.03% complaint rate in 2020 prior to FDA section 518(a) testing orders. ([source](https://www.fda.gov/medical-devices/recalled-philips-ventilators-bipap-machines-and-cpap-machines/foam-testing-summary-recalled-philips-ventilators-bipap-machines-and-cpap-machines))

## Tier A — Empirical Failure Modes & Postmortems (38)

### `BIO-048` — erratum_to_retraction_escalation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat an initial publisher correction or erratum on an image-error paper as a permanent integrity clearance when an author is tied to a federal research misconduct finding.
- **WHEN:** During post-publication literature auditing or citation verification of biomedical articles carrying prior correction notices alongside image-integrity flags.
- **WHY:** Journals often issue an interim correction first and only escalate the action ('Updated to Retraction') years later once institutional or ORI misconduct findings establish that the underlying image errors invalidate the published conclusions.
- **PROOF:** 'The anticancer drug sunitinib promotes autophagyand protects from neurotoxicity in an HIV-1 Tat model of neurodegeneration' (Journal of NeuroVirology, published 2017-01-19, retracted 2023-10-09; Exact Retraction Reasons: Error in Image; Updated to Retraction; Federal Register ORI finding 2023-09355). ([source](https://doi.org/10.1007/s13365-016-0502-z))

### `BIO-056` — conference_abstract_evidence_synthesis (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT ingest or cite published conference-supplement abstracts into clinical systematic reviews or meta-analyses without verifying live conference presentation.
- **WHEN:** When extracting grey literature or epidemiology baselines from journal conference-proceeding supplements (e.g., numbered poster abstracts like PP01.04).
- **WHY:** Journals routinely typeset and assign DOIs to conference-supplement abstracts prior to the meeting, then immediately retract and remove records that were never presented, severing DOI provenance and polluting meta-analyses with unvetted, withdrawn estimates.
- **PROOF:** "PP01.04: Lung Cancer Risk Factors in Singapore: A Systematic Review and Meta-analysis With Comparative Insights From Across Asia" in Journal of Thoracic Oncology was published and retracted on the same day (1/15/2026 -> 1/15/2026) with reasons "Not Presented at Conference;Removed;". ([source](https://doi.org/10.1016/J.JTHO.2025.12.022))

### `BIO-140` — medication_error_evidence_preservation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT return a misfilled medication, its packaging, bag, or receipt to the pharmacy under any circumstance.
- **WHEN:** When a patient suspects a pharmacy dispensed the wrong drug, prescription, or dosage.
- **WHY:** Handing back the misfilled medication, packaging, bag, or receipt destroys the physical proof of what the pharmacy actually dispensed, leaving the patient unable to substantiate the error to doctors or in a malpractice case.
- **PROOF:** MattLaw ('When Pharmacy Gives Wrong Medication, Prescription, or Dosage (Simple Guide)'): warns patients never to give back misfilled medication under any circumstance and to save the unused medication, packaging, bag, and receipt. ([source](https://www.youtube.com/watch?v=weEusW_AZhI))

### `BIO-212` — neuromuscular_pharmacology (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER administer succinylcholine for ICU re-intubation after prolonged immobilization or sepsis—even if admission intubation was uneventful or pancuronium precurarization is given
- **WHEN:** When performing rapid sequence re-intubation in an ICU patient immobilized or septic beyond 48 hours (or with burns >24–48 h or denervation)
- **WHY:** Prolonged ICU immobility and sepsis induce pan-sarcolemmal upregulation of immature extrajunctional nicotinic acetylcholine receptors; succinylcholine depolarizes the entire muscle membrane at once, causing massive potassium efflux (>8.6 mmol/L within 2 min) that precurarization with non-depolarizers fails to prevent.
- **PROOF:** 2007 pediatric ICU sepsis report (PMID 17273116): a 16-year-old boy with Klebsiella sepsis had uneventful succinylcholine intubation on Day 1, then on Day 15 re-intubation—despite pancuronium precurarization—developed VF cardiac arrest 2 minutes after succinylcholine as serum K+ surged from 3.19 to 8.64 mmol/L. ([source](https://pubmed.ncbi.nlm.nih.gov/17273116/))

### `BIO-218` — translational_immunology (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER extrapolate rodent or non-human primate T-cell activation thresholds and CD4+CD25+FoxP3+ Treg expansion to human dosing when human T cells lack inhibitory CD33-related siglecs or differ in the target binding loop.
- **WHEN:** Interpreting preclinical efficacy and cytokine data for T-cell costimulatory antibodies tested in rodents or non-human primates.
- **WHY:** Human T cells lost inhibitory CD33-related siglecs during evolution, lowering their activation threshold relative to macaques, while rat CD28 superagonist JJ316 induces an asymptomatic first wave of T-cell trapping before a second Treg wave—hiding the lethal human first-wave cytokine secretion.
- **PROOF:** St. Clair (JCI 2008), reviewing Müller et al. (2008) and Nguyen et al. (2006), notes human CD28 differs from macaque CD28 by 4 amino acids including G68E in the C''D superagonist binding loop, human T cells lack inhibitory CD33-related siglecs abundant on NHP T cells, and rat JJ316 triggered 8-24 h lymphopenia via EDG-1 downregulation without cytokine storm. ([source](https://dm5migu4zj3pb.cloudfront.net/manuscripts/35000/35382/cache/35382.2-20201218131322-covered-e0fd13ba177f913fd3156f593ead4cfd.pdf))

### `BIO-226` — gene_therapy_patient_selection (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume pre-existing neutralizing antibody titers (e.g., 1/80 vs 1/20) protect against systemic viral-vector toxicity or enroll minimally symptomatic partial-phenotype adults into high-dose Phase 1 escalation without modeling innate immune amplification.
- **WHEN:** Setting inclusion criteria, neutralizing antibody thresholds, and disease-severity risk-benefit gates for first-in-human systemic viral vector trials.
- **WHY:** Pre-existing humoral immunity against natural viral serotypes does not prevent acute bolus capsid toxicity and may amplify innate immune activation in humans, exposing stable adult partial-deficiency volunteers to catastrophic mortality risk absent in preclinical animal models.
- **PROOF:** Wilson (Mol Genet Metab 2009) documents that in cohort 6 of Penn's OTCD trial, subject OTC018 (19F) had neutralizing antibody (NAB) titer at the 1/20 detection limit and experienced transient fever, whereas OTC019 (18M Jesse Gelsinger, mild adult OTCD) had a 4-fold higher NAB titer (1/80) yet suffered fatal SIRS 98 h post-vector—a disparity NHP and mouse pre-immunization models failed to reproduce. ([source](https://genetics.ucsd.edu/_files/WIlsonOTC.pdf))

### `BIO-030` — clinical_trial_design (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT lock a multi-year Phase 3 interventional trial into a rigid protocol without pre-planned adaptive governance to revise comparator or design assumptions when clinical science shifts.
- **WHEN:** Multi-year Phase 3 prevention trials (such as Magnesium Sulfate prophylaxis in Post-ERCP Pancreatitis) conducted in therapeutic areas where standard-of-care or scientific consensus evolves faster than trial accrual and follow-up.
- **WHY:** Static Phase 3 designs assume stable background science across the entire enrollment window; when clinical evidence or guidelines advance mid-trial, the fixed comparator, eligibility criteria, or intervention protocol becomes scientifically non-compliant, forcing termination before efficacy can be resolved and stranding accrued patient-years.
- **PROOF:** University Medicine Greifswald terminated the Phase 3 MagPEP trial evaluating Magnesium Sulfate for Post-ERCP Pancreatitis (NCT03749590) because its design fell out of compliance with the current state of science. ([source](https://clinicaltrials.gov/study/NCT03749590))

### `BIO-031` — clinical_trial_operations (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT initiate an investigator-initiated Phase 3 clinical trial anchored to a single Principal Investigator without a pre-committed institutional co-PI or succession handoff.
- **WHEN:** Single-sponsor, investigator-initiated Phase 3 procedural trials hosted at an institution where regulatory and operational ownership rests on one clinician.
- **WHY:** When the sole Principal Investigator departs the institution and no colleague has prior commitment or incentive to assume sponsorship and execution, subject accrual drops to zero and the trial stalls indefinitely until forced termination.
- **PROOF:** NCT03983941 (IPACK vs. Popliteal Sciatic Nerve Block in ACL Reconstruction, sponsored by Sujana Dontukurthy) was terminated after the PI left the institution, no subjects were enrolled since 2019, and no other PI was interested in taking it over. ([source](https://clinicaltrials.gov/study/NCT03983941))

### `BIO-033` — digital_health_trials (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT hinge a passive digital-monitoring implementation trial's evaluability on active, sustained patient survey completion without a non-survey primary capture mechanism.
- **WHEN:** Phase 3 / implementation studies deploying passive digital vital-sign monitoring to reduce sleep interruption and improve patient engagement and recovery.
- **WHY:** Even when physiological sensing is automated via digital vital-sign monitoring, tying trial outcomes to active patient survey compliance reintroduces an unassisted human-engagement bottleneck; poor patient engagement with survey completion, compounded by slow accrual, starves the study of evaluable outcomes and forces early termination.
- **PROOF:** M.D. Anderson Cancer Center terminated Phase II of the PROSPER project evaluating digital vital sign monitoring to decrease sleep interruption and enhance recovery (NCT05456360) due to poor accrual and poor patient engagement with survey completion. ([source](https://clinicaltrials.gov/study/NCT05456360))

### `BIO-035` — health_services_trials (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on treating clinicians as the sole manual gatekeeper to offer supportive-care or care-navigation trials to eligible patients at the point of care.
- **WHEN:** Multi-cancer Phase 3 health-services and supportive-care trials (such as nurse-navigator interventions across lung, breast, colorectal, and prostate cancer) where high-volume eligible populations exist in routine oncology clinics.
- **WHY:** Making point-of-care clinicians responsible for manually introducing the study creates a single-point human bottleneck; when clinicians fail to offer the trial to eligible patients, the recruitment funnel collapses to zero despite abundant eligible disease prevalence.
- **PROOF:** The University of Wisconsin, Madison terminated its Phase 3 trial on the Effect of Cancer Nurse Navigators on Patient Outcomes across lung, breast, colorectal, and prostate cancers (NCT01902823) because clinicians were not offering the study to eligible potential subjects. ([source](https://clinicaltrials.gov/study/NCT01902823))

### `BIO-037` — patient_recruitment (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT project Phase 3 acute medical-therapy enrollment from historical patient volumes without deducting future adoption of competing surgical interventions that directly resolve the target pathology.
- **WHEN:** Phase 3 comparative-effectiveness drug trials in acute neurotrauma (e.g., hyperosmolar agents for elevated intracranial pressure) where surgical decompression is an active alternative treatment modality.
- **WHY:** Rising clinical adoption of an upstream surgical procedure (craniectomy) directly treats or bypasses the physiological state targeted by the medical arms, cannibalizing the eligible patient pool mid-trial and collapsing recruitment below protocol power requirements.
- **PROOF:** The University of Cincinnati terminated its Phase 3 trial comparing Hypertonic Saline vs. Mannitol for Elevated Intracranial Pressure in Traumatic Brain Injury (NCT01111682) in part because more frequent use of craniectomy reduced the pool of potential subjects. ([source](https://clinicaltrials.gov/study/NCT01111682))

### `BIO-038` — patient_recruitment (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT extrapolate multi-year Phase 3 trauma or acute-injury sample sizes from static historical incidence rates when background injury epidemiology is declining.
- **WHEN:** Multi-year Phase 3 acute-care trials in injury-driven conditions (such as Traumatic Brain Injury and elevated intracranial pressure) reliant on steady incident trauma presentations.
- **WHY:** A secular drop in head-injury incidence permanently contracts the top of the screening funnel before site-level recruitment efforts even operate; when paired with shifting procedural care, site accrual slows below the threshold needed to complete the study.
- **PROOF:** The University of Cincinnati's Phase 3 Hypertonic Saline vs. Mannitol trial in Traumatic Brain Injury (NCT01111682) was terminated early because a significant reduction in head injuries, alongside increased craniectomy use, shrank available subjects below accrual needs. ([source](https://clinicaltrials.gov/study/NCT01111682))

### `BIO-039` — portfolio_strategy (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT run concurrent, un-gated Phase 3 trials for the same drug across closely adjacent sub-indications without staging enrollment behind the lead sister study's primary endpoint readout.
- **WHEN:** Late-stage Phase 3 indication-expansion programs (such as testing ustekinumab in nonradiographic axial spondyloarthritis concurrently with a related axial spondyloarthritis study) where the molecule's safety profile is already established.
- **WHY:** Because parallel sibling studies test the same drug mechanism across linked pathophysiology, missing key efficacy endpoints in one study immediately invalidates the therapeutic thesis across the entire cluster—triggering sponsor termination of the parallel Phase 3 trial regardless of clean safety, stranding simultaneous Phase 3 capital and patient exposure.
- **PROOF:** Janssen Research & Development, LLC terminated its Phase 3 study of Ustekinumab in Active Nonradiographic Axial Spondyloarthritis (NCT02407223) because ustekinumab failed to achieve key endpoints in a related study, even though its safety profile remained consistent with past ustekinumab studies. ([source](https://clinicaltrials.gov/study/NCT02407223))

### `BIO-047` — preclinical_ori_misconduct_screening (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER incorporate single-lab preclinical neuroprotection or drug-repurposing claims into target validation pipelines without screening authors against US ORI misconduct findings and PubPeer image-error flags.
- **WHEN:** When evaluating repurposed kinase inhibitors or mechanistic autophagy assays (such as sunitinib in HIV-1 Tat neurodegeneration models) from legacy literature.
- **WHY:** Image-level defects in western blots or microscopy panels can survive peer review for years before surfacing via PubPeer or federal ORI misconduct findings (2023-09355), collapsing the evidentiary basis for the purported autophagy and neuroprotection mechanism.
- **PROOF:** Retracted Paper 'The anticancer drug sunitinib promotes autophagyand protects from neurotoxicity in an HIV-1 Tat model of neurodegeneration' (Journal of NeuroVirology, 2017-01-19 -> Retracted 2023-10-09) following Error in Image, PubPeer thread (CF5C57C50D5733A52129666CFC687D), and US ORI misconduct finding for Johnny H He (Federal Register 2023-09355). ([source](https://doi.org/10.1007/s13365-016-0502-z))

### `BIO-051` — veterinary_clinical_case_iacuc_compliance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume single-animal veterinary or primate therapeutic case reports are exempt from formal IACUC or institutional animal-welfare approval and compliance documentation.
- **WHEN:** When publishing single-patient clinical treatment outcomes (such as brain abscess management in Macaca fuscata) in laboratory-animal or veterinary journals.
- **WHY:** Publishers require verifiable IACUC or institutional animal ethics compliance even for individual therapeutic case reports; failing to produce compliance documentation during a publisher investigation—especially alongside author unresponsiveness—causes mandatory retraction.
- **PROOF:** Retracted Paper 'Case report on successful treatment for brain abscess in a Japanese monkey (Macaca fuscata)' (Laboratory Animal Research, 2023-06-09 -> Retracted 2026-01-29; reasons: Author Unresponsive; Investigation by Journal/Publisher; Lack of IRB/IACUC Approval and/or Compliance). ([source](https://doi.org/10.1186/S42826-023-00165-4))

### `BIO-052` — meta_analysis_retracted_citation_contamination (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER pool or synthesize primary clinical trial data in a systematic review or meta-analysis without screening every included trial and citation against retraction databases before final pooling.
- **WHEN:** When conducting comparative clinical efficacy and safety meta-analyses of obstetric or pharmacological regimens (such as nifedipine plus sildenafil citrate vs nifedipine in threatened preterm labor).
- **WHY:** Incorporating or citing retracted primary studies ('Cites Retracted Work') injects invalidated patient and outcome data directly into the pooled effect estimate, rendering the secondary meta-analysis conclusions unreliable and forcing retraction of the synthesis itself.
- **PROOF:** Retracted Paper 'Efficient administration of a combination of nifedipine and sildenafil citrate versus only nifedipine on clinical outcomes in women with threatened preterm labor: a systematic review and meta-analysis' (BMC Pediatrics, 2024-02-10 -> Retracted 2026-02-07; reasons: Cites Retracted Work; Unreliable Results and/or Conclusions). ([source](https://doi.org/10.1186/S12887-024-04588-3))

### `BIO-057` — preclinical_third_party_paper_mill (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER advance preclinical drug-discovery leads based on combined molecular-docking and in vivo/in vitro manuscripts that show signs of third-party manuscript outsourcing.
- **WHEN:** When evaluating novel small-molecule candidates (such as thiadiazole Schiff bases) claiming multi-assay efficacy from docking plus cellular/animal oncology models.
- **WHY:** Third-party involvement in preclinical pharmacology manuscripts frequently pairs unvalidated computational docking with plagiarized or duplicated biological images, causing publisher investigations and PubPeer audits to invalidate the entire therapeutic and hepatoprotective mechanism.
- **PROOF:** "Molecular docking and in vivo / in vitro studies of a novel thiadiazole Schiff base as a hepatoprotective drug against angiogenesis induced by breast cancer" (RSC Advances, 12/10/2024 -> Retracted 5/28/2026) retracted for "Concerns/Issues about Third Party Involvement", "Plagiarism of Image", "Duplication of/in Image", and "Unreliable Results and/or Conclusions" (PubPeer: 17CEE307A97A95264BC0194E151DAD). ([source](https://doi.org/10.1039/D4RA06398H))

### `BIO-058` — pharmacology_image_forensics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat editorial euphemisms for image overlap or reuse in oncology pharmacology notices as minor formatting flaws rather than fatal evidence invalidation.
- **WHEN:** When screening in vitro or in vivo cancer angiogenesis and hepatoprotection literature that carries PubPeer flags or softened duplication/plagiarism language.
- **WHY:** Euphemisms for duplication and plagiarism mask cross-study image plagiarism and intra-paper image duplication in experimental figures; once investigated by the journal, those figure defects render all downstream biological conclusions unreliable and trigger full retraction.
- **PROOF:** "Molecular docking and in vivo / in vitro studies of a novel thiadiazole Schiff base as a hepatoprotective drug against angiogenesis induced by breast cancer" (RSC Advances, retracted 5/28/2026) explicitly lists "Euphemisms for Duplication;Euphemisms for Plagiarism;Duplication of/in Image;Plagiarism of Image;Unreliable Results and/or Conclusions;". ([source](https://doi.org/10.1039/D4RA06398H))

### `BIO-059` — biomaterial_scaffold_prior_notice_escalation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT cite or translate composite nanoparticle-hydrogel wound-healing studies carrying prior editorial notices on the assumption that an un-retracted notice is resolved.
- **WHEN:** When reviewing biomaterials, tissue-engineering scaffolds, or nanoparticle-embedded hydrogels (e.g., lignin-agarose, silk fibroin, zinc chromite) that have an open or prior publisher notice.
- **WHY:** Third-party post-publication investigations (e.g., via PubPeer) into image duplication and data integrity frequently take years to conclude, causing initial prior notices to be upgraded to full retraction nearly five years after initial publication.
- **PROOF:** "Investigation of the biological activity, mechanical properties and wound healing application of a novel scaffold based on lignin–agarose hydrogel and silk fibroin embedded zinc chromite nanoparticles" (RSC Advances, published 5/18/2021 -> retracted 2/11/2026) cites "Upgrade/Update of Prior Notice(s)", "Investigation by Third Party", "Concerns/Issues about Data", and "Duplication of/in Image" (PubPeer: B46E684732C73AD0C5BBFBC2EA234C). ([source](https://doi.org/10.1039/D1RA01300A))

### `BIO-061` — clinical_ai_compromised_peer_review (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT adopt deep-learning drug-recommendation models published in non-clinical computing journals without independently auditing their citations and review provenance.
- **WHEN:** When sourcing ML-based clinical decision support or drug-optimization algorithms from general computer-science or soft-computing venues outside specialist pharmacology/medical journals.
- **WHY:** Compromised peer review and defective referencing/attributions in non-clinical computing venues allow unvetted drug-recommendation models to remain indexed for years before publisher investigations expose unreliable conclusions and retract the work.
- **PROOF:** "Drug-based recommendation system based on deep learning approach for data optimization" (Soft Computing, 7/12/2023 -> Retracted 1/20/2026) was retracted for "Compromised Peer Review;Concerns/Issues about Peer Review;Concerns/Issues about Referencing/Attributions;Investigation by Journal/Publisher;Unreliable Results and/or Conclusions;". ([source](https://doi.org/10.1007/s00500-023-08742-4))

### `BIO-128` — emergency_toxicology_triage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT wait until after sedating or intubating a severely poisoned patient to establish advance directives and goals of care.
- **WHEN:** Upon emergency department admission of an alert, panicked patient with confirmed acute herbicide ingestion requiring imminent sedation and physiological control.
- **WHY:** Severe systemic herbicide toxicity forces clinicians to sedate the patient and assume full respiratory and physiological control immediately, meaning the initial admission window may be the patient's final opportunity to express directives while conscious.
- **PROOF:** Chubbyemu ('A Farmer Mistakenly Drank His Own Herbicide'): once a rapid urine chemical test confirmed herbicide ingestion in farmer GW, the ER team immediately asked for advance directives before sedating him to take control of his body in case it was the last time he was conscious. ([source](https://www.youtube.com/watch?v=0VtUGoGZtI8))

### `BIO-130` — pediatric_nutritional_deficiency_management (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat severe macrocytic anemia and vitamin B12 deficiency from a texture-restricted diet with a single course of injections and generic dietary advice without structured follow-up.
- **WHEN:** When managing an adolescent or patient whose diet consists exclusively of B12-devoid processed carbohydrates (fries, chips, white bread) due to sensory texture preference.
- **WHY:** Deeply ingrained texture aversions prevent patients from adopting B12-containing foods (eggs, beef, yogurt, fortified cereals) on verbal advice alone; once initial injection stores deplete, unmonitored deficiency progresses to irreversible optic nerve fiber loss and bilateral hearing loss.
- **PROOF:** Chubbyemu ('A Boy Ate Only Chips And French Fries For 10 Years'): 14-year-old DA received B12 injections and advice to diversify his diet after macrocytic anemia diagnosis, continued eating only french fries, potato chips, and white bread, and returned at age 17 legally blind (20/200) with severe hearing loss. ([source](https://www.youtube.com/watch?v=VINtwoyaF_8))

### `BIO-158` — prior_auth_rework_working_capital (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER model outpatient clinic working capital on billed-to-collected timing without pricing multi-cycle automated denial rework and A/R stretch.
- **WHEN:** Insurance-accepting medical clinics billing commercial and Medicare Advantage payers that deploy algorithmic utilization management.
- **WHY:** Algorithmic payer flags drive high initial claim denials and heavy weekly prior-authorization labor; even when most denied claims are eventually paid, delayed adjudication balloons Days in A/R and forces expensive administrative rework just to recover care already delivered.
- **PROOF:** AHA and AMA analyses show hospital initial claim denial rates sit around 11% to 12%, physicians and staff lose 13 to 14 hours weekly to prior authorizations, and health systems suffer drops in expected revenue collected within 6 months while incurring dozens of billions annually in leakage and rework. ([source](https://bilnow.com/medical-billing-statistics/))

### `BIO-159` — single_clearinghouse_concentration (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER route 100% of clinic claims, eligibility checks, and prior authorizations through a single clearinghouse without pre-staged failover and credit lines.
- **WHEN:** Insurance-reimbursed clinics and health systems operating on tight cash reserves with electronic EDI claim workflows.
- **WHY:** A ransomware or infrastructure outage at a centralized clearinghouse halts electronic claims, eligibility verification, and remittance simultaneously across payers, freezing incoming cash flow while biweekly clinician payroll continues unabated.
- **PROOF:** In an AHA survey of nearly 1,000 hospitals following the Change Healthcare cyberattack, 94% suffered financial impacts and over 80% reported immediate cash-flow disruptions—with affected revenue often totaling upwards of $1M per day—pushing smaller independent clinics toward insolvency. ([source](https://www.fiercehealthcare.com/providers/aha-94-hospitals-financially-impacted-change-healthcares-cyberattack))

### `BIO-162` — dso_leveraged_dentist_churn (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER underwrite leveraged DSO acquisitions assuming newly graduated dentists on guaranteed base salaries will stay once production quotas kick in.
- **WHEN:** PE-backed Dental Support Organizations servicing high acquisition and de-novo debt loads via associate dentist staffing.
- **WHY:** Debt-burdened dental graduates join DSOs for initial salary guarantees, then exit rapidly for private practices when corporate production quotas and administrative friction trigger burnout—creating chronic recruiting drag, lost chair utilization, and EBITDA erosion just as higher interest rates squeeze debt maturities.
- **PROOF:** Industry analyses of PE-backed DSOs (such as Aspen Dental/TAG and KKR-backed Heartland Dental) document chronic associate dentist and hygienist turnover driven by production-quota burnout, directly eroding practice-level EBITDA against rising refinancing costs. ([source](https://www.beckersdental.com/featured-perspectives/where-dsos-dental-offices-are-seeing-the-biggest-financial-strain/))

### `BIO-165` — option_to_license_burn_trap (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT grant a Big Pharma partner a multi-year exclusive option-to-license without binding opt-in deadlines, protocol-freeze protections, and funded study overruns.
- **WHEN:** When a biotech enters an option-based collaboration where Big Pharma pays a modest upfront fee for the right to opt in after Phase 1 or Phase 2a data.
- **WHY:** Big Pharma preserves capital flexibility while requesting protocol amendments, extra safety cohorts, or expanded preclinical packages that stretch timelines; meanwhile the biotech funds trial operations, CMC scale-up, and headcount out of its own treasury, burning down its cash runway until it either faces a liquidity cliff or must accept distressed renegotiation terms.
- **PROOF:** SEC Form 10-K collaboration footnotes show option fees are deferred ratably while partner delays, additional cohort requests, and ROFR/consent restrictions block third-party sublicensing and accelerate the biotech's standalone cash burn ahead of option expiry. ([source](https://liberigroup.com/licensing-deal-terms/))

### `BIO-169` — pbm_pos_reimbursement_floor (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume banning retroactive PBM DIR clawbacks raises net pharmacy dispensing margins or prevents underwater prescriptions.
- **WHEN:** Underwriting community pharmacy gross margin expansion following Medicare Part D point-of-sale DIR pricing reform.
- **WHY:** Without post-fill clawbacks to true up adherence and generic metrics, PBMs pre-price worst-case performance into upfront point-of-sale rates—locking in immediate underwater fills below Wholesale Acquisition Cost (WAC) at the counter.
- **PROOF:** After the Jan 1, 2024 CMS Part D POS rule took effect, PBMs lowered upfront point-of-sale reimbursements to the lowest possible contractual baseline to hedge performance risk, leaving pharmacies filling prescriptions below Wholesale Acquisition Cost (WAC). ([source](https://rxinsider.com/market-buzz/12500-cms-eliminates-retroactive-dir-fees/))

### `BIO-189` — first_in_human_dosing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER omit sentinel staggering and inter-subject observation windows in Multiple Ascending Dose (MAD) cohorts merely because Single Ascending Dose (SAD) sentinels were well tolerated.
- **WHEN:** When transitioning a Phase 1 first-in-human protocol from single ascending doses to repeated multi-day dosing at escalated dose levels.
- **WHY:** Drug and metabolite accumulation over consecutive days can push MAD tissue exposure past the highest tolerated single dose, triggering synchronous delayed organ necrosis across an entire unstaggered cohort once a cumulative toxicity threshold is crossed.
- **PROOF:** In the BIA 10-2474 Phase 1 study (Toxicology.org Roche background deck; PharmExec/ANSM), SAD cohorts up to 100 mg used 1:1 24-hour sentinels, whereas the 50 mg/day MAD cohort dosed 6 active and 2 placebo subjects simultaneously without sentinels; acute cerebral toxicity struck on Day 5-6 because MAD accumulation likely exceeded 100 mg SAD exposure. ([source](https://www.toxicology.org/groups/ss/rsess/doc/BIA_10-2474_background_Lutz%20Mueller.pdf))

### `BIO-192` — cpoe_automation_bias (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER design weight-based EHR prescribing interfaces that fail to enforce hard maximum-dose stops, trusting downstream pharmacy robots or nurses to catch decimal or unit errors.
- **WHEN:** Building or using Computerized Provider Order Entry (CPOE) workflows for pediatric weight-based medication dosing connected to automated pharmacy dispensing.
- **WHY:** Automation bias flips human safeguards upside down: instead of catching absurd quantities, downstream pharmacists and nurses assume that because the EHR allowed the order and the dispensing robot counted 38.5 pills, a hidden clinical indication must justify it. Without hard, non-overridable physiological dose ceilings, digital automation accelerates lethal errors through every human checkpoint.
- **PROOF:** UCSF Benioff Children's Hospital 38-fold Bactrim overdose case (2003, documented in Robert Wachter's 'The Digital Doctor'): a confusing weight-based EHR dropdown caused a resident to order 160 mg/kg instead of 4 mg/kg for 16-year-old Pablo Garcia; the pharmacy robot dispensed 38.5 pills and the bedside nurse trusted the computerized verification, causing a grand mal seizure and respiratory arrest. ([source](https://nursing.ucsf.edu/scienceofcaring/news/ucsf-and-others-strive-create-true-health-care-teams))

### `BIO-200` — pediatric_infectious_disease (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT dismiss constipation plus subtle weak suck or head lag in an exclusively breastfed 2–4 month old as benign stool spacing—and NEVER give aminoglycosides for empiric sepsis coverage.
- **WHEN:** Exclusively breastfed 2–4 month old develops multi-day constipation followed by quieter demeanor, poor latch/suck, and head lag.
- **WHY:** Exclusive breastfeeding paradoxically correlates with higher infant botulism susceptibility via intestinal microbiome composition permitting spore germination, while empiric aminoglycosides directly compound presynaptic neuromuscular junction blockade and precipitate respiratory arrest.
- **PROOF:** Don't Forget the Bubbles (2014/2026, citing Underwood et al., Pediatrics 2007;120:e1380 at Children's Hospital LA: 52 untreated vs 15 BIG-IV infants over 30 years): identifies exclusive breastfeeding as a risk factor (due to flora permitting spore germination), warns aminoglycosides worsen neuromuscular blockade, and shows BIG-IV within 10 days cuts ICU/ventilation stay. ([source](https://dontforgetthebubbles.com/infantile-botulism/))

### `BIO-210` — endocrine_botanical_toxicity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER overlook black licorice, herbal teas, or licorice-flavored smoking-cessation candies when evaluating refractory hypokalemia, metabolic alkalosis, and hypertension with suppressed renin and aldosterone.
- **WHEN:** Patient presents with unexplained severe hypokalemia (<2.6 mmol/L), metabolic alkalosis, and new or worsening hypertension while aldosterone and renin levels are paradoxically suppressed.
- **WHY:** Glycyrrhizin (and glycyrrhetinic acid) inhibits renal 11β-hydroxysteroid dehydrogenase type 2 (11β-HSD2), blocking conversion of active cortisol into inactive cortisone; because cortisol binds mineralocorticoid receptors with equal affinity to aldosterone, local cortisol excess triggers pseudohyperaldosteronism with sodium retention and renal potassium wasting despite suppressed endogenous aldosterone.
- **PROOF:** Albahlawan et al. (Cureus, Nov 2024; PMC11533832) report a 78-year-old man consuming daily licorice for smoking cessation who presented with BP 172/87 mmHg, serum K+ 2.3 mmol/L, metabolic alkalosis, and suppressed aldosterone/renin—differentiating pseudohyperaldosteronism from Conn's syndrome; Sontia et al. (J Clin Hypertens, 2008) confirm the 11β-HSD2 mechanism. ([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC11533832/))

### `BIO-211` — endocrine_botanical_toxicity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT expect oral/IV potassium chloride supplementation and standard antihypertensives (e.g., amlodipine) alone to normalize licorice-induced hypokalemia and hypertension while glycyrrhizin exposure or unblocked renal ENaC wasting persists.
- **WHEN:** Patient's serum potassium stays <2.6 mmol/L and blood pressure remains 166–189/87–98 mmHg across days 1–4 of aggressive potassium repletion and calcium-channel-blocker therapy.
- **WHY:** Ongoing cortisol stimulation of renal mineralocorticoid receptors keeps apical epithelial sodium channels (ENaC) maximally active, routing supplemental potassium straight into urinary excretion and sustaining volume-expanded hypertension until glycyrrhizin is stopped and distal ENaC/MR blockade (e.g., amiloride) is introduced.
- **PROOF:** Albahlawan et al. (Cureus, Nov 2024; PMC11533832) documented serum K+ stuck at 2.3, 2.5, 2.3, and 2.4 mmol/L with BP 166–189/87–98 mmHg across hospital days 1–4 despite amlodipine and oral/IV K+ replacement, recovering to K+ 3.0–3.4 mmol/L and BP 135/90 mmHg only after stopping licorice and starting amiloride on day 5. ([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC11533832/))

### `BIO-213` — myopathy_succinylcholine_toxicity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER administer succinylcholine to patients with suspected occult pediatric myopathies or acute neuromuscular denervation syndromes such as wound botulism
- **WHEN:** When inducing anesthesia or intubating pediatric patients with potential occult myopathy or patients with neuroparalytic denervation syndromes
- **WHY:** Dystrophic sarcolemma and denervated muscle fibers undergo acute rhabdomyolysis and extrajunctional nAChR potassium release immediately upon depolarization, precipitating refractory hyperkalemic cardiac arrest and fatal anoxic encephalopathy.
- **PROOF:** 2004 pediatric myopathy report (PMID 15567650) & 2000 wound botulism report (PMID 10773516): an 11-year-old boy with undiagnosed myopathy suffered severe rhabdomyolysis and hyperkalemic cardiac arrest after succinylcholine, requiring emergency ECMO and dying 11 days later of ischemic brain injury. ([source](https://pubmed.ncbi.nlm.nih.gov/15567650/))

### `BIO-220` — preclinical_safety_signal_triage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER waive metabolite toxicology solely because peripheral plasma metabolites represent ~1% of parent drug or dismiss transient MAD prodromes (blurred vision) when primate toxicology showed high-dose medulla axonal dystrophy.
- **WHEN:** Evaluating SAD PK linearity, lower-cohort AE logs, and metabolite safety thresholds prior to authorizing higher MAD escalations in CNS trials.
- **WHY:** Low plasma abundance (~1%) hides CNS tissue accumulation of long-half-life active metabolites, while saturating clearance (nonlinear AUC/t1/2) amplifies inter-individual exposure so transient visual or autonomic prodromes at low MAD doses foreshadow catastrophic brainstem injury at the next step.
- **PROOF:** In the 2016 BIA 10-2474 investigation (Kaur et al. 2016), 2 volunteers in the 10 mg MAD cohort had two 10-30 min episodes of blurred vision dismissed as irrelevant, cynomolgus monkeys at 100 mg/kg/24 h showed medulla oblongata axonal dystrophy, SAD PK showed nonlinear AUC and rising half-life at 40-100 mg, and 5 of 9 plasma metabolites (~1% of parent) escaped mandatory tox testing despite 3 matching parent FAAH potency and persisting 14 days in animals. ([source](https://www.jpharmacol.com/article/j-pharmacol-pharmacother-7-3-120.pdf))

### `BIO-222` — clinical_trial_epidemiology (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on large uncontrolled or short-term pre-approval safety databases (>3,000 patients) to rule out chronic lethal drug hazard when excess mortality accumulates continuously in a low-baseline-risk randomized population.
- **WHEN:** Assessing long-term mortality risk of ion-channel-active drugs before expanding chronic prescribing beyond severely symptomatic cohorts.
- **WHY:** In heterogeneous non-randomized safety databases, drug-induced deaths are masked by high background disease mortality; only randomization against placebo exposes continuous hazard accumulation over months in moderately ill survivors whose untreated risk was actually low.
- **PROOF:** Ruskin (1990) and ACC CAST records (2,309 enrolled post-MI patients with >=6 VPDs/h, mean EF 40%) show >3,000 prior database patients revealed no proarrhythmic signal, yet CAST's placebo arm had low mortality (95% 1-yr survival; 96% arrest-free) while encainide/flecainide dropped 1-yr survival to 90% (P=0.0006) and arrest-free survival to 93% (P=0.003), yielding CV mortality RR 2.5 (95% CI 1.7-8.5). ([source](https://www.acc.org/latest-in-cardiology/clinical-trials/2010/02/23/18/58/cast))

### `BIO-228` — transfusion_haemovigilance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER infuse room-temperature platelet concentrates without bacterial risk-mitigation (diversion, screening, or pathogen reduction) given rapid skin-flora growth at 20-24C.
- **WHEN:** When apheresis or pooled platelets stored at ambient 20-24C agitation near expiration are released for thrombocytopenic patients.
- **WHY:** Unlike cold-stored red cells, 20-24C platelet storage permits exponential proliferation of skin commensals introduced at venipuncture, turning trace initial contamination into lethal septic shock upon infusion.
- **PROOF:** Bolton-Maggs & Cohen (2013, PMC3935404) cite FDA 2008-2012 fatality data showing 21 deaths from microbial infection (11% of 198 deaths), of which 13/21 (61.9%) were caused by platelets, while UK universal leucodepletion (1999) virtually eliminated TAGvHD despite 877 non-irradiated reports. ([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC3935404/))

### `BIO-137` — heavy_metal_prodromal_symptom_recognition (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT continue twice-daily application of a topical skin cream after experiencing unexplained vomiting and diarrhea accompanied by a piercing metallic taste and tongue burning.
- **WHEN:** When a user of chronic facial skin-lightening products develops sudden bidirectional GI distress paired with transient, painless metallic taste and oral burning.
- **WHY:** Acute GI emptying paired with metallic taste and tongue burning is a classic prodromal sign of systemic heavy-metal absorption; because these mucocutaneous warnings come and go without persistent pain, continued topical application drives cumulative dosing into severe peripheral and central neuropathy.
- **PROOF:** Chubbyemu ('A Woman Put Mercury Skin Cream On Her Face'): B.D. suddenly emptied her stomach from both ends with a piercing metallic taste and tongue burning, dismissed it because it was painless and intermittent, kept applying the cream twice daily, and progressed to dropping her phone and severe neuropathy. ([source](https://www.youtube.com/watch?v=E680urg4EiY))

### `BIO-150` — point_of_sale_patient_counseling (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT release a prescription without stopping to ask the patient what the doctor said it is for and how to take it.
- **WHEN:** At prescription pickup when a pharmacist hands medication to a patient, especially in busy high-volume settings.
- **WHY:** Skipping the counseling questions prevents comparing the patient's expected indication and directions against the dispensed drug label, missing the pharmacist's best final opportunity to catch their own wrong-drug or wrong-dose error before ingestion.
- **PROOF:** MattLaw ('When Pharmacy Gives Wrong Medication, Prescription, or Dosage (Simple Guide)'): details that asking what the physician said the drug is for and how to take it lets the pharmacist compare against the label and catch mismatches before the patient takes the drug. ([source](https://www.youtube.com/watch?v=weEusW_AZhI))

## Tier B — Behavioral, Cognitive & Social Mechanics (3)

### `BIO-045` — sleep_pharmacology_architecture (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not rely on sleeping pills to restore deep-sleep memory consolidation or treat age- or Alzheimer's-related deep-sleep decline.
- **WHEN:** Attempting to recover deep non-REM slow-wave sleep and memory transfer capacity in aging or cognitive-decline contexts.
- **WHY:** Memory consolidation relies on coordinated deep-sleep slow brainwaves paired with sleep spindles to transfer memories from a vulnerable short-term reservoir to permanent long-term storage; sleeping pills act as blunt instruments that do not generate naturalistic sleep brainwave architecture.
- **PROOF:** Matthew Walker ("Sleep Is Your Superpower" TED talk) states his sleep center avoids sleeping pills for restoring deep-sleep memory consolidation in aging and dementia, pursuing direct current brain stimulation instead. ([source](https://www.youtube.com/watch?v=5MuIMqhT8DM))

### `BIO-131` — adolescent_neurosensory_triage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT attribute progressive bilateral central visual field loss and bilateral tinnitus in an outwardly healthy adolescent to excessive screen time or loud headphones.
- **WHEN:** When a teenager with normal motor and cognitive function develops worsening visual blind spots and ringing in the ears requiring maximum headphone volume.
- **WHY:** Simultaneous progressive bilateral central vision loss and bilateral auditory decline in a healthy-appearing teen points to systemic toxic or nutritional neurodegeneration rather than benign behavioral overuse, delaying specialized visual field testing until legal blindness sets in.
- **PROOF:** Chubbyemu ('A Boy Ate Only Chips And French Fries For 10 Years'): DA blamed darkened vision on screen time and deafness on loud meme videos while appearing "skin-deep healthy," delaying neuro-ophthalmology workup until bilateral nerve fiber loss reached 20/200 legal blindness. ([source](https://www.youtube.com/watch?v=VINtwoyaF_8))

### `BIO-141` — malpractice_insurer_communication (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT give a recorded statement to the pharmacy or related parties after discovering a suspected dispensing error.
- **WHEN:** When reporting or discussing a suspected wrong-drug or wrong-dosage dispensing error before consulting legal counsel.
- **WHY:** Giving a recorded statement prematurely creates an on-the-record account without legal protection, which can undermine a subsequent pharmacy malpractice claim even when the pharmacy made a clear dispensing mistake.
- **PROOF:** MattLaw ('When Pharmacy Gives Wrong Medication, Prescription, or Dosage (Simple Guide)'): explicitly instructs patients not to give a recorded statement after a suspected drug error before speaking with a board-certified pharmacy malpractice attorney. ([source](https://www.youtube.com/watch?v=weEusW_AZhI))
