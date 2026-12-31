# Clinical Trials & Medicine (`150` constraints)

> Terminated Phase 3 trials, FDA drug recalls, surrogate endpoints & biases  
> Pillar: [Biology, Medicine & Human Dynamics](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (106)

### `BIO-001` — adulterated_supplements_toxicology (`PRIMARY`)
- **DON'T:** Do not market, distribute, or consume unapproved "dietary supplement" capsules that contain undeclared prescription PDE-5 inhibitors (sildenafil) or OTC analgesics (acetaminophen) outside NDA/ANDA and GMP controls.
- **WHEN:** In 1-2 capsule blister-carded "dietary supplements" (3200 mg/capsule) sold without an approved NDA/ANDA.
- **WHY:** Undeclared sildenafil causes life-threatening hypotension when combined with prescription nitrates (e.g., for chest pain/heart disease), while undeclared acetaminophen causes silent cumulative overdose and acute hepatotoxicity when taken alongside other acetaminophen-containing medications, earning a Class I recall for reasonable probability of serious adverse health consequences or death.
- **PROOF:** FDA Drug Recall D-0196-2027 (Class I): Game Changer Products, LLC recalled "10 Day Forecast", 3200 mg per capsule Dietary Supplement (1-2 capsules per card, UPC 1 91645 85271 7) for marketing without an approved NDA/ANDA after testing revealed it was tainted with sildenafil and acetaminophen. ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=D-0196-2027))

### `BIO-004` — clinical_pharmacology_drug_safety (`PRIMARY`)
- **DON'T:** Do not conduct or continue multiple-dose pharmacokinetic drug-drug interaction (DDI) regimens pairing sitaxsentan with sildenafil or tadalafil for Pulmonary Arterial Hypertension without accounting for sitaxsentan-associated hepatic injury risk.
- **WHEN:** Multiple-dose pharmacokinetic DDI administration of sitaxsentan with sildenafil or tadalafil in Pulmonary Arterial Hypertension (PAH) populations.
- **WHY:** Emerging evidence of sitaxsentan-associated hepatic injury (organ-level hepatotoxicity) makes continued multi-dose clinical exposure and PDE5-inhibitor DDI evaluation unsafe, forcing premature trial termination.
- **PROOF:** NCT01244620 (Pfizer): "A Pharmacokinetic Drug-Drug Interaction (DDI) Study Between Sitaxsentan And Sildenafil, And Between Sitaxsentan And Tadalafil After Multiple Doses" was prematurely terminated on Dec 9, 2010 due to safety concerns, specifically new emerging evidence of hepatic injury. ([source](https://clinicaltrials.gov/study/NCT01244620))

### `BIO-005` — clinical_trial_covariate_adjustment (`PRIMARY`)
- **DON'T:** Do not use standard unpenalized maximum likelihood estimation in canonical generalized linear models for g-computation covariate adjustment when the sample size or event count is small relative to the number of covariates.
- **WHEN:** When estimating unconditional treatment effects via g-computation in randomized clinical trials or subgroup analyses with small sample sizes or sparse events relative to covariate dimensionality.
- **WHY:** Under small sample sizes or low event counts relative to covariates, canonical GLM maximum likelihood estimators may fail to exist or produce unbounded/biased nuisance estimates, causing regression model fitting to fail entirely.
- **PROOF:** arXiv paper "Bias reduction in g-computation for covariate adjustment in randomized clinical trials" (2509.07369v2) shows standard g-computation fails to fit a regression model in a small RCT subgroup reanalysis due to MLE nonexistence, whereas generalized Oaxaca-Blinder estimators with modified MLE or Firth correction guarantee bounded estimates. ([source](http://arxiv.org/abs/2509.07369v2))

### `BIO-006` — clinical_trial_design_equipoise (`PRIMARY`)
- **DON'T:** Do not attempt to establish strong clinical equipoise imbalance from inconsistent Phase 2 and Phase 3 oncology outcomes merely by increasing trial sample size.
- **WHEN:** When designing or evaluating oncology clinical development plans spanning Phase 2 and Phase 3 studies whose primary endpoint outcomes conflict.
- **WHY:** Achieving strong mathematical equipoise imbalance when Phase 2 and Phase 3 results disagree demands massive sample sizes whose detectable effect sizes are too small to remain clinically meaningful.
- **PROOF:** arXiv paper "Equipoise calibration of clinical trial design" (2501.03009v3) demonstrates on standard oncology endpoints that while consistent positive Phase 2 and Phase 3 outcomes yield >=90-95% equipoise imbalance under standard power/alpha, inconsistent outcomes require large sample sizes unlikely to reflect clinically meaningful effect sizes. ([source](http://arxiv.org/abs/2501.03009v3))

### `BIO-007` — clinical_trial_inference (`PRIMARY`)
- **DON'T:** Do not use unadjusted asymptotic variance estimators for g-computation inference in small-sample or low-event-count randomized clinical trial analyses.
- **WHEN:** When computing standard errors or confidence intervals for g-computation treatment-effect estimates with small sample sizes or few events relative to the number of covariates.
- **WHY:** Asymptotic variance formulas systematically underestimate true finite-sample sampling variability when events or observations are scarce relative to covariates, producing anticonservative confidence intervals and invalid statistical inference.
- **PROOF:** arXiv paper "Bias reduction in g-computation for covariate adjustment in randomized clinical trials" (2509.07369v2) identifies systematic variance underestimation under small samples/events and validates a small-sample bias adjustment for variance estimation across simulations to restore finite-sample inference validity. ([source](http://arxiv.org/abs/2509.07369v2))

### `BIO-008` — cluster_randomized_trials (`PRIMARY`)
- **DON'T:** Do NOT run an intention-to-treat (ITT) analysis on the recruited sample of a cluster randomized trial to estimate either the overall-population ATE or the recruited-population ATE when recruitment is post-randomization and unblinded.
- **WHEN:** Cluster randomized trials where patients are recruited after cluster randomization and recruiters or patients are unblinded to treatment assignment.
- **WHY:** Unblinded post-randomization recruitment causes differential enrollment and systematic baseline differences between intervention and control arms, inducing post-randomization selection bias that invalidates ITT estimates for both the overall-population and recruited-population ATEs.
- **PROOF:** arXiv paper 'Clarifying Selection Bias in Cluster Randomized Trials: Estimands and Estimation' (arXiv:2107.07967v3) proves via principal stratification and simulation studies that ITT on the recruited sample yields biased estimates of both ATE estimands under post-randomization selection. ([source](http://arxiv.org/abs/2107.07967v3))

### `BIO-009` — cluster_randomized_trials (`PRIMARY`)
- **DON'T:** Do NOT treat the recruited-population ATE and overall-population ATE as equal—or attempt to estimate the overall-population ATE without non-recruited subject data—when treatment effects are heterogeneous across principal strata.
- **WHEN:** Analyzing cluster randomized trials with post-randomization selection bias when no additional data on non-recruited subjects are available.
- **WHY:** When treatment effects vary across principal strata, the recruited-population ATE differs from the overall-population ATE; without data on non-recruited individuals, the overall-population ATE is generally non-estimable and even the recruited-population ATE cannot be identified unless effects are homogeneous across principal strata.
- **PROOF:** arXiv paper 'Clarifying Selection Bias in Cluster Randomized Trials: Estimands and Estimation' (arXiv:2107.07967v3) derives analytical principal-stratum formulas showing the two ATEs diverge under effect heterogeneity and that without non-recruited subject data, the overall ATE is generally not estimable and the recruited ATE requires effect homogeneity. ([source](http://arxiv.org/abs/2107.07967v3))

### `BIO-010` — cluster_randomized_trials (`PRIMARY`)
- **DON'T:** Do NOT rely on multivariable regression covariate adjustment to eliminate post-randomization selection bias in cluster randomized trials under heterogeneous treatment effects across principal strata.
- **WHEN:** Applying standard multivariable covariate adjustment to recruited-sample data in cluster randomized trials experiencing differential post-randomization recruitment.
- **WHY:** Standard covariate adjustment only removes selection bias to the extent that treatment effects are homogeneous across principal strata; when strata-specific treatment effects are heterogeneous, multivariable adjustment leaves residual selection bias.
- **PROOF:** arXiv paper 'Clarifying Selection Bias in Cluster Randomized Trials: Estimands and Estimation' (arXiv:2107.07967v3) demonstrates across simulated data-generating processes that the bias removed by multivariable regression adjustment depends inversely on effect heterogeneity across principal strata. ([source](http://arxiv.org/abs/2107.07967v3))

### `BIO-013` — external_control_survival_analysis (`PRIMARY`)
- **DON'T:** Do not compare time-to-event endpoints such as progression-free survival (PFS) between clinical trial cohorts and external real-world or historical controls using only baseline covariate balancing without harmonizing disease assessment schedules (DAS).
- **WHEN:** When comparing assessment-dependent time-to-event endpoints like PFS between a randomized trial arm and non-randomized real-world or historical external control cohorts assessed on different schedules.
- **WHY:** Baseline covariate balancing (such as propensity-score weighting) removes measured baseline confounding but leaves systematic timing discrepancies in disease assessment schedules unadjusted, shifting observed progression times and biasing comparative survival metrics.
- **PROOF:** arXiv paper "A Flexible Multiple Imputation Approach to Reduce Assessment Schedule Bias in Clinical Trial and Real-World Progression-Free Survival Data" (2612.45143v1) demonstrates in simulations and two case studies that unadjusted DAS mismatches bias RMST differences, hazard ratios, and landmark probability differences even when baseline covariates are balanced. ([source](http://arxiv.org/abs/2612.45143v1))

### `BIO-015` — histopathology_federated_learning (`PRIMARY`)
- **DON'T:** Do not use standard Federated Averaging (FedAvg) where hospitals transmit individual local model weights directly to a central server when training on private histopathology images.
- **WHEN:** Collaboratively training federated learning models across hospitals on private patient histopathology repositories (such as TCGA).
- **WHY:** Direct central-server access to individual hospitals' model parameters or gradients risks exposing private patient training samples, whereas cluster-based SMC summation prevents the central server from accessing any individual hospital's weights.
- **PROOF:** arXiv:2208.10919v1 ('Cluster Based Secure Multi-Party Computation in Federated Learning for Histopathology Images') notes that server access to hospital model parameters or gradients exposes private patient samples, and replaces direct FedAvg weight uploads with cluster-based SMC summation on TCGA histopathology data. ([source](http://arxiv.org/abs/2208.10919v1))

### `BIO-016` — interventional_endoscopy_oncology (`PRIMARY`)
- **DON'T:** Do not administer Mitomycin C via endoscopic injection into pharyngoesophageal stenosis tissue.
- **WHEN:** Patients with Esophageal Stenosis, Deglutition Disorders, Head and Neck Neoplasms, or Esophageal Neoplasms receiving endoscopic injection of Mitomycin C for pharyngoesophageal stenosis (NCT03540953).
- **WHY:** Direct endoscopic injection of Mitomycin C into pharyngoesophageal stenotic tissue caused local tissue breakdown manifested as ulcer development and intense neck pain in 100% ("all of them") of treated participants, forcing study termination (the record does not specify dosage or downstream cellular mechanism beyond local ulceration and pain).
- **PROOF:** NCT03540953 (Endoscopic Injection of Mitomycin C for the Treatment of Pharyngoesophageal Stenosis, sponsor Fauze Maluf Filho) was terminated because "adverse events was observed in all of them, with intense neck pain and ulcer evelopment". ([source](https://clinicaltrials.gov/study/NCT03540953))

### `BIO-017` — medical_imaging_privacy_accuracy_tradeoff (`PRIMARY`)
- **DON'T:** Do not default to Differential Privacy over cluster-based Secure Multi-Party Computation (SMC) in multi-hospital histopathology FL when diagnostic accuracy loss is unacceptable and higher communication overhead is tolerable.
- **WHEN:** Training federated histopathology classifiers across hospitals (e.g., TCGA) where model accuracy and patient privacy are both critical.
- **WHY:** Differential privacy degrades model accuracy compared to unperturbed aggregation while still trading off privacy budget against leakage risk; cluster-based SMC achieves higher accuracy on TCGA with no privacy leakage risk from exposed weights, trading off higher communication overhead.
- **PROOF:** arXiv:2208.10919v1 ('Cluster Based Secure Multi-Party Computation in Federated Learning for Histopathology Images') compared cluster-based SMC against differential privacy and FedAvg on TCGA, showing higher accuracy than DP with zero individual-weight leakage risk at higher communication overhead. ([source](http://arxiv.org/abs/2208.10919v1))

### `BIO-018` — meta_analysis_confidence_intervals (`PRIMARY`)
- **DON'T:** Do not use asymptotic confidence intervals in place of parametric bootstrap confidence intervals for registry-informed inverse-probability-weighted (IPW) meta-analysis estimators.
- **WHEN:** When constructing confidence intervals for overall means and heterogeneity metrics in a publication-bias-adjusted IPW meta-analysis using clinical trial registry data.
- **WHY:** Asymptotic variance approximations can produce excessively wide, uninformative confidence intervals in finite-sample or selection-skewed scenarios compared to parametric bootstrapping.
- **PROOF:** arXiv paper "Adjusting for publication bias in meta-analysis via inverse probability weighting using clinical trial registries" (2109.12526v1) finds in numerical experiments that asymptotic confidence intervals are much wider than parametric bootstrap intervals in several scenarios while bootstrap intervals maintain empirical coverage close to nominal levels. ([source](http://arxiv.org/abs/2109.12526v1))

### `BIO-019` — meta_analysis_count_outcomes (`PRIMARY`)
- **DON'T:** Do not pool unadjusted standard Poisson regression intervention-effect estimates from randomized clinical trials on zero-inflated count endpoints directly into a meta-analysis.
- **WHEN:** When synthesizing RCTs with excessive-zero count endpoints (e.g., weekly standard drinks or hospital length-of-stay days) and individual participant-level data are unavailable for re-fitting zero-inflated models.
- **WHY:** Standard Poisson regression misspecifies structural zero inflation, biasing each study's estimated intervention effect and propagating that bias directly into the pooled meta-analysis estimate unless corrected (e.g., via ZIBC).
- **PROOF:** arXiv paper "A Bias Correction Method in Meta-analysis of Randomized Clinical Trials with no Adjustments for Zero-inflated Outcomes" (2009.10265v3) shows ignoring excessive zeros in Poisson regression biases both study-level and pooled meta-analytic effects, and introduces the summary-data ZIBC correction to match zero-inflated Poisson regression. ([source](http://arxiv.org/abs/2009.10265v3))

### `BIO-020` — meta_analysis_heterogeneity (`PRIMARY`)
- **DON'T:** Do not ignore conducted-but-unpublished trials in clinical trial registries or rely solely on complex likelihood selection models when estimating pooled effects and heterogeneity (between-study variance, I^2) under selective publication.
- **WHEN:** When conducting systematic reviews and meta-analyses where non-publication depends on study results (MNAR) and unpublished studies appear in trial registries.
- **WHY:** Selective publication induces Missing Not At Random (MNAR) distortion in both pooled treatment means and heterogeneity statistics (between-study variance and I^2), while pure likelihood selection models struggle to produce precise parameter estimates and well-behaved confidence intervals without registry information.
- **PROOF:** arXiv paper "Adjusting for publication bias in meta-analysis via inverse probability weighting using clinical trial registries" (2109.12526v1) models publication bias as Missing Not At Random (MNAR) and shows registry-informed IPW estimating equations eliminate bias in overall mean and IPW heterogeneity estimators where likelihood selection models struggle to obtain precise estimates. ([source](http://arxiv.org/abs/2109.12526v1))

### `BIO-021` — meta_analysis_publication_bias (`PRIMARY`)
- **DON'T:** Do not rely solely on graphical publication-bias heuristics (funnel plots, trim-and-fill) or leave Copas selection model parameters unspecified when unpublished trial records are available in clinical trial registries.
- **WHEN:** When conducting publication-bias sensitivity analysis in a clinical meta-analysis where conducted trials are prospectively registered in clinical trial registries.
- **WHY:** Graphical methods like funnel plots and trim-and-fill are less objective than selection modeling, while standard Copas sensitivity analyses leave selection parameters unspecified—making results hard to interpret and yielding larger bias and worse interval coverage than registry-informed estimation.
- **PROOF:** arXiv paper "Using clinical trial registries to inform Copas selection model for publication bias in meta-analysis" (2005.14396v1) demonstrates in simulations and two re-analyzed meta-analyses that estimating all Copas parameters from clinical trial registry records yields smaller biases and more accurate confidence intervals than existing methods. ([source](http://arxiv.org/abs/2005.14396v1))

### `BIO-022` — network_meta_analysis (`PRIMARY`)
- **DON'T:** Do not naively apply pairwise publication-bias adjustments to network meta-analysis (NMA) or omit unpublished clinical trial registry studies when pooling and ranking multiple active interventions.
- **WHEN:** When conducting a network meta-analysis simultaneously comparing multiple competing therapies under potential publication bias.
- **WHY:** Standard pairwise bias-correction methods break down under NMA's multi-arm data structure and pooling assumptions, and ignoring unpublished registry trials distorts relative effect estimates, confidence coverage, and therapy rankings.
- **PROOF:** arXiv paper "Publication bias adjustment in network meta-analysis: an inverse probability weighting approach using clinical trial registries" (2402.00239v1) shows pairwise methods do not readily extend to NMA's multi-treatment structure, whereas registry-informed IPW with t-type selection functions improves effect estimates, coverage probabilities, and treatment rankings. ([source](http://arxiv.org/abs/2402.00239v1))

### `BIO-023` — neuroradiology_clinical_trials (`PRIMARY`)
- **DON'T:** Do not design comparative MRI perfusion studies in brain tumor patients that require administering an additional or repeated dose of gadolinium-based contrast agent without direct clinical benefit to subjects.
- **WHEN:** Head-to-head MRI perfusion contrast comparison protocols in Central Nervous System neoplasm (brain tumor) patients that expose participants to an extra gadolinium-based contrast dose solely for study comparison.
- **WHY:** Repeated use of gadolinium-based contrast triggers FDA safety concerns over cumulative contrast exposure; exposing subjects to an additional contrast dose without direct clinical benefit fails regulatory safety/risk-benefit standards and causes trial termination.
- **PROOF:** NCT02095353 (University of Nebraska: Comparison of Contrast Agents for MRI Perfusion Analysis in Brain Tumor Patients) was terminated due to FDA safety concerns with repeated use of gadolinium-based contrast where subjects received an additional dose with no direct clinical benefit. ([source](https://clinicaltrials.gov/study/NCT02095353))

### `BIO-024` — phase_iii_clinical_trials (`PRIMARY`)
- **DON'T:** Do not rely solely on fixed per-trial statistical hypothesis-testing thresholds to claim efficacy across a large volume of Phase III randomized clinical trials without accounting for the population distribution of trial effect sizes.
- **WHEN:** When evaluating medical product efficacy and controlling false-positive rates across a high-volume portfolio of Phase III randomized clinical trials.
- **WHY:** Standard single-trial hypothesis testing uses rigid significance thresholds and ignores the underlying population effect-size distribution, leaving no mechanism to control the total cumulative number of false positives generated across many trials.
- **PROOF:** arXiv paper "Towards More Flexible False Positive Control in Phase III Randomized Clinical Trials" (1902.08229v1) shows standard hypothesis testing cannot adapt success thresholds or bound aggregate false positives across large trial volumes, and derives frequentist and Bayesian frameworks using clinicaltrials.gov effect-size distributions. ([source](http://arxiv.org/abs/1902.08229v1))

### `BIO-025` — pragmatic_clinical_trials (`PRIMARY`)
- **DON'T:** Do not treat intervention and control arms as independent in a pragmatic clinical trial when the intervention alters the allocation of shared scarce clinical resources.
- **WHEN:** In pragmatic clinical trials deployed in real-world care settings where intervention and comparison patients compete for the same finite staff, monitoring, or procedural capacity.
- **WHY:** Diverting scarce resources toward the intervention group degrades care or timeliness for control-group patients (negative spillover), directly harming the control arm and inflating the apparent treatment effect.
- **PROOF:** arXiv paper "Negative Spillover: A Potential Source of Bias in Pragmatic Clinical Trials" (2309.10978v4) documents how negative spillover from scarce resource reallocation may have caused treatment-effect overestimation in trials of patient navigation, AI-based physiological alarms, and elective induction of labor. ([source](http://arxiv.org/abs/2309.10978v4))

### `BIO-026` — pulmonary_vascular_pharmacology (`PRIMARY`)
- **DON'T:** Do not administer or test sitaxsentan (including in randomized combination with sildenafil) in patients with Pulmonary Arterial Hypertension or Pulmonary Hypertension.
- **WHEN:** Clinical treatment or prospective randomized assessment of adding sildenafil to sitaxsentan in Pulmonary Arterial Hypertension or Pulmonary Hypertension.
- **WHY:** Emerging clinical trial evidence demonstrated hepatic injury associated with sitaxsentan, creating an unacceptable hepatotoxicity safety risk that forced premature trial termination.
- **PROOF:** NCT00795639 (Pfizer SR-PAAS: Sitaxsentan Efficacy And Safety Trial With A Randomized Prospective Assessment Of Adding Sildenafil) was prematurely terminated on Dec 9, 2010 due to new emerging evidence of hepatic injury. ([source](https://clinicaltrials.gov/study/NCT00795639))

### `BIO-027` — survival_imputation_modeling (`PRIMARY`)
- **DON'T:** Do not prespecify an inflexible single-shape parametric hazard model or rely on Gaussian posterior approximations when harmonizing mismatched disease assessment schedules under uncertain hazard shapes.
- **WHEN:** When protocols must specify an endpoint-harmonization imputation model for TTE/PFS data before the true underlying hazard shape is known.
- **WHY:** A rigid prespecified hazard shape misrepresents time-varying event risks across assessment intervals, while Gaussian approximations fail to faithfully propagate component-model parameter uncertainty into downstream survival estimates.
- **PROOF:** arXiv paper "A Flexible Multiple Imputation Approach to Reduce Assessment Schedule Bias in Clinical Trial and Real-World Progression-Free Survival Data" (2612.45143v1) resolves this by using a piecewise exponential model for time-varying hazards with fully Bayesian multiple imputation to propagate parameter uncertainty without Gaussian approximations. ([source](http://arxiv.org/abs/2612.45143v1))

### `BIO-028` — undeclared_api_adulteration (`PRIMARY`)
- **DON'T:** Do not put prescription selective serotonin reuptake inhibitors (fluoxetine) into over-the-counter weight-loss tablets, especially without label disclosure.
- **WHEN:** Formulating or selling daytime ("AM") appetite-suppressant or fat-burner supplement tablets to consumers without prescription oversight.
- **WHY:** Undeclared fluoxetine exposes unsuspecting consumers—including patients taking prescribed SSRIs, SNRIs, MAOIs, or triptans—to acute serotonin syndrome, QT prolongation, and severe drug-drug interactions, while making the product an illegal unapproved drug.
- **PROOF:** FDA Food Recall H-0228-2027 (Class I): Ana Salazar Modela Tu Cuerpo recalled Lipofit Extreme Fat Burner 2.0 (60 tablets/box) because the daytime (AM) tablets contained undeclared fluoxetine not listed on the product label. ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=H-0228-2027))

### `BIO-062` — autoimmune_spondyloarthritis_trials (`PRIMARY`)
- **DON'T:** DO NOT run un-gated parallel Phase 3 ustekinumab (45/90 mg) trials in nonradiographic axial spondyloarthritis without first clearing sibling-study primary efficacy endpoints.
- **WHEN:** Evaluating IL-12/23 inhibition with ustekinumab (45 mg or 90 mg) versus placebo in adult active nonradiographic axial spondyloarthritis (nr-AxSpA).
- **WHY:** Even when safety profiles remain consistent with prior ustekinumab studies, failure to achieve key efficacy endpoints in a related Phase 3 study invalidates the therapeutic premise across the indication and forces cross-trial termination.
- **PROOF:** ClinicalTrials.gov NCT02407223 (Ustekinumab 45 mg / 90 mg vs Placebo in nr-AxSpA) was terminated after ustekinumab failed to achieve key endpoints in a related study despite a consistent safety profile. ([source](https://clinicaltrials.gov/study/NCT02407223))

### `BIO-063` — neurology_remyelination_trial_design (`PRIMARY`)
- **DON'T:** NEVER design a single-center 36-month Phase 3 remyelination trial requiring narrow MS-with-INO phenotyping and infrared oculography without pre-verified accrual velocity.
- **WHEN:** Testing oral clemastine fumarate (4 mg BID for 180 days plus baseline 10 mg fampridine challenge and 30-month follow-up) in MS patients aged 18-70 with internuclear ophthalmoparesis.
- **WHY:** Restricting single-center eligibility to MS patients with measurable INO for infrared-oculography VDI endpoints bottlenecks recruitment, triggering protocol-mandated interim futility analyses under low accrual that terminate in a statistical no-go.
- **PROOF:** ClinicalTrials.gov NCT05338450 (Clemastine Fumarate 8 mg/day in MS with INO, N=80) received an independent statistician "no-go" on Q1 2025 futility analysis triggered by slow recruitment. ([source](https://clinicaltrials.gov/study/NCT05338450))

### `BIO-064` — acute_ischemic_stroke_interventions (`PRIMARY`)
- **DON'T:** DO NOT assume adding endovascular recanalization to IV rt-PA within 3 hours of stroke symptom onset improves outcomes over IV rt-PA alone across unstratified stroke cohorts.
- **WHEN:** Comparing combined intravenous rt-PA plus endovascular therapy against standard IV rt-PA alone initiated within 3 hours of acute stroke symptom onset.
- **WHY:** Despite the absence of excess safety concerns, unselected rapid endovascular intervention on top of early IV thrombolysis fails to generate incremental clinical recanalization benefit over IV rt-PA alone, causing DSMB stopping for statistical futility.
- **PROOF:** ClinicalTrials.gov NCT00359424 (IMS III: Interventional Management of Stroke III Trial) was halted on NINDS/NIH-DSMB recommendation due to futility with no safety concerns. ([source](https://clinicaltrials.gov/study/NCT00359424))

### `BIO-065` — antiviral_combination_trials (`PRIMARY`)
- **DON'T:** NEVER run twin Phase 3 outpatient influenza trials assuming oral pimodivir (600 mg) adds clinical or virologic benefit on top of standard-of-care therapy.
- **WHEN:** Evaluating pimodivir 600 mg combined with standard-of-care (SOC) versus placebo plus SOC in non-hospitalized adolescent, adult, and elderly Influenza A patients at risk of complications.
- **WHY:** Background SOC therapy compresses the detectable incremental virologic and clinical margin of pimodivir; once interim analysis demonstrates futility in the lead study (FLZ3001), both linked Phase 3 studies (FLZ3001 and FLZ3002) collapse together despite clean safety.
- **PROOF:** ClinicalTrials.gov NCT03381196 (FLZ3002, Pimodivir 600 mg + SOC in Influenza A) was early-terminated alongside FLZ3001 after interim analysis showed futility in FLZ3001 with no safety concern. ([source](https://clinicaltrials.gov/study/NCT03381196))

### `BIO-066` — oncology_met_pathway_chemotherapy (`PRIMARY`)
- **DON'T:** DO NOT combine the anti-HGF/MET antibody rilotumumab (AMG102) with ECX (epirubicin, cisplatin, capecitabine) chemotherapy in first-line MET-positive gastric or GEJ adenocarcinoma.
- **WHEN:** Administering rilotumumab alongside ECX triplet chemotherapy as first-line treatment in locally advanced or metastatic MET-positive gastric, lower esophageal, or GEJ adenocarcinoma.
- **WHY:** Adding MET-pathway blockade with rilotumumab to an ECX chemotherapy backbone introduces severe safety liability identified on pre-planned DMC review, forcing immediate program-wide termination of all AMG102 trials.
- **PROOF:** ClinicalTrials.gov NCT01697072 (Rilotumumab + ECX in MET+ Gastric/GEJ Cancer) and all Amgen-sponsored AMG102 clinical studies were terminated following a pre-planned DMC safety review of study 20070622. ([source](https://clinicaltrials.gov/study/NCT01697072))

### `BIO-067` — pulmonary_hypertension_hepatotoxicity (`PRIMARY`)
- **DON'T:** NEVER initiate or continue multi-study Phase 3 PAH combination programs using sitaxsentan once emerging hepatic injury signals appear in the regimen.
- **WHEN:** Evaluating sitaxsentan alone or in randomized prospective combination with sildenafil in patients with pulmonary arterial hypertension (PAH).
- **WHY:** Sitaxsentan carries hepatotoxicity risk (emerging evidence of hepatic injury) that overrides potential clinical benefit alongside sildenafil in PAH, forcing premature safety termination of the multi-study SR-PAAS program.
- **PROOF:** ClinicalTrials.gov NCT00795639 (SR-PAAS: Sitaxsentan +/- Sildenafil in PAH) was prematurely terminated on Dec 9, 2010 due to safety concerns over emerging hepatic injury. ([source](https://clinicaltrials.gov/study/NCT00795639))

### `BIO-068` — urology_nutraceutical_prophylaxis (`PRIMARY`)
- **DON'T:** DO NOT rely on 90-day oral D-Mannose nutraceutical supplementation to achieve Phase 3 efficacy endpoints for preventing recurrent UTIs in postmenopausal women.
- **WHEN:** Administering oral D-Mannose over a 90-day prevention window as non-antibiotic prophylaxis in postmenopausal women with recurrent urinary tract infections, with or without vaginal estrogen therapy.
- **WHY:** Across postmenopausal cohorts both on and off vaginal estrogen therapy, oral D-Mannose fails to produce sufficient prophylactic effect against recurrent UTIs, causing futility analysis to conclude that primary study objectives cannot be met.
- **PROOF:** ClinicalTrials.gov NCT03395288 (Nutraceutical Efficacy of D-Mannose for rUTI in Postmenopausal Women) was terminated after futility analysis determined study objectives could not be met. ([source](https://clinicaltrials.gov/study/NCT03395288))

### `BIO-069` — critical_care_septic_shock (`PRIMARY`)
- **DON'T:** NEVER assume a two-part adaptive dose-selection Phase 3 design can rescue selective vasopressin-receptor agonist therapy (selepressin) in vasopressor-dependent septic shock.
- **WHEN:** Testing multiple dosing regimens of selepressin versus placebo in a two-part adaptive randomized trial for adult patients with sepsis-induced shock requiring vasopressors.
- **WHY:** Adaptive dose exploration followed by confirmation cannot overcome lack of therapeutic efficacy in heterogeneous vasopressor-dependent septic shock, resulting in trial termination for futility.
- **PROOF:** ClinicalTrials.gov NCT02508649 (Selepressin Evaluation Programme for Sepsis-Induced Shock — Adaptive Clinical Trial) was terminated due to futility. ([source](https://clinicaltrials.gov/study/NCT02508649))

### `BIO-070` — ibd_long_term_extension_governance (`PRIMARY`)
- **DON'T:** DO NOT commit patients to multi-year open-label extension and safety monitoring rollovers fed by multiple parallel Phase II/III UC trials without consistent parent-trial efficacy.
- **WHEN:** Operating a long-term open-label extension (up to 9 years) and 92-week safety monitoring study for moderate-to-severe ulcerative colitis patients rolled over from multiple etrolizumab Phase II/III parent trials.
- **WHY:** Mixed efficacy readouts across multiple parallel parent studies undermine regulatory viability even in the absence of safety signals, forcing total program discontinuation and invalidating long-horizon rollover extension studies.
- **PROOF:** ClinicalTrials.gov NCT02118584 (Etrolizumab Phase II/III OLE-SM in Ulcerative Colitis) was terminated due to program discontinuation driven by mixed efficacy results across parent studies (GA27927, GA28948, GA28949, GA28950, GA29102, GA29103) with no safety concerns. ([source](https://clinicaltrials.gov/study/NCT02118584))

### `BIO-071` — clinical_trial_gcp_compliance (`PRIMARY`)
- **DON'T:** NEVER execute Phase 3 immunogenicity bridging or post-approval studies without verifiable end-to-end site compliance with strict Good Clinical Practice (GCP) standards.
- **WHEN:** Conducting a Phase 3 immunogenicity evaluation of injectable biologics (Saizen growth hormone solution) in adult subjects with documented Growth Hormone Deficiency.
- **WHY:** Inability to ensure strict GCP compliance compromises trial data integrity and regulatory acceptability for immunogenicity endpoints, forcing voluntary sponsor termination regardless of the absence of drug safety issues.
- **PROOF:** ClinicalTrials.gov NCT01237340 (Saizen Solution for Injection Adult GHD Immunogenicity Study) was voluntarily terminated by the sponsor because compliance with strict GCP requirements was not ensured, despite no safety concerns. ([source](https://clinicaltrials.gov/study/NCT01237340))

### `BIO-072` — cutaneous_oncology_adjuvant_immunotherapy (`PRIMARY`)
- **DON'T:** DO NOT assume adjuvant PD-1 checkpoint blockade (pembrolizumab) improves recurrence-free survival after curative-intent surgery and radiotherapy in locally advanced cSCC.
- **WHEN:** Administering adjuvant pembrolizumab (MK-3475) versus placebo following curative-intent surgery plus radiotherapy in high-risk locally advanced cutaneous squamous cell carcinoma.
- **WHY:** After curative-intent surgery combined with radiotherapy, adjuvant pembrolizumab fails to demonstrate superiority over placebo in increasing recurrence-free survival (RFS), causing the Phase 3 trial to stop for futility.
- **PROOF:** ClinicalTrials.gov NCT03833167 (KEYNOTE-630 / MK-3475-630: Adjuvant Pembrolizumab vs Placebo in High-Risk LA cSCC) stopped due to futility. ([source](https://clinicaltrials.gov/study/NCT03833167))

### `BIO-073` — neurodegeneration_mitochondrial_antioxidants (`PRIMARY`)
- **DON'T:** NEVER advance high-dose Coenzyme Q10 plus vitamin E into Phase 3 disease-modification trials expecting to slow clinical decline in early Parkinson's disease.
- **WHEN:** Evaluating high-dosage Coenzyme Q10 co-administered with vitamin E versus placebo with vitamin E to slow clinical decline in early Parkinson disease.
- **WHY:** Despite having no safety issues, high-dose Coenzyme Q10 antioxidant supplementation fails to separate from placebo plus vitamin E in slowing clinical progression, proving futile for early Parkinson disease modification.
- **PROOF:** ClinicalTrials.gov NCT00740714 (Effects of High-Dose Coenzyme Q10 + Vitamin E in Early Parkinson Disease) was stopped because the investigational drug was unlikely to demonstrate efficacy over placebo despite no safety issues. ([source](https://clinicaltrials.gov/study/NCT00740714))

### `BIO-074` — antiviral_drug_repurposing_covid19 (`PRIMARY`)
- **DON'T:** DO NOT rely on pleiotropic in-vitro antiviral and immunomodulatory mechanisms to extrapolate Phase 3 outpatient COVID-19 efficacy for repurposed nitazoxanide.
- **WHEN:** Deploying oral antiprotozoal nitazoxanide (NTZ) versus placebo in ambulatory SARS-CoV-2 patients to reduce viral replication, modulate type I IFN/IL-6 responses, and prevent hospitalization.
- **WHY:** Broad preclinical antiviral and immunomodulatory activities (RNA sensing amplification, type I interferon induction, IL-6 inhibition, glycosylation interference) fail to translate into clinical containment of ambulatory COVID-19, triggering an interim futility signal.
- **PROOF:** ClinicalTrials.gov NCT04523090 (Catalysing the Containment of COVID-19: Nitazoxanide vs Placebo) was terminated due to a signal of futility at interim analysis. ([source](https://clinicaltrials.gov/study/NCT04523090))

### `BIO-075` — hematology_first_line_tki_selection (`PRIMARY`)
- **DON'T:** DO NOT deploy third-generation BCR-ABL TKI ponatinib as first-line therapy against imatinib in newly diagnosed chronic-phase CML.
- **WHEN:** Comparing frontline ponatinib directly against standard-of-care imatinib in treatment-naive patients with newly diagnosed chronic-phase chronic myeloid leukemia (CML).
- **WHY:** In newly diagnosed chronic-phase CML where standard-of-care imatinib sets a high tolerability benchmark, ponatinib's safety data fails risk-benefit evaluation and forces premature Phase 3 termination.
- **PROOF:** ClinicalTrials.gov NCT01650805 (EPIC: Ponatinib vs Imatinib in Newly Diagnosed Chronic-Phase CML) was terminated based on evaluation of safety data. ([source](https://clinicaltrials.gov/study/NCT01650805))

### `BIO-076` — hematology_mds_immunotherapy (`PRIMARY`)
- **DON'T:** DO NOT advance sabatolimab (MBG453) plus azacitidine into full Phase 3 execution in transplant-ineligible HR-MDS or CMML-2 without gated Phase 2 primary-endpoint proof.
- **WHEN:** Designing or continuing Phase 3 add-on trials to azacitidine in adult IPSS-R intermediate, high, or very high-risk MDS or CMML-2 patients ineligible for intensive chemotherapy or HSCT.
- **WHY:** Combining MBG453 with azacitidine failed to meet primary clinical objectives in both Phase II (MDS1) and Phase III (MDS2) despite no safety concerns, forcing total termination of the sabatolimab development program in December 2023.
- **PROOF:** NCT04266301 (Novartis Phase III MDS2 study of MBG453/sabatolimab + azacitidine vs placebo + azacitidine; terminated Dec 2023 after Phase II MDS1 and Phase III MDS2 failed primary objectives). ([source](https://clinicaltrials.gov/study/NCT04266301))

### `BIO-077` — cardiovascular_trial_recruitment (`PRIMARY`)
- **DON'T:** NEVER rely solely on hospital-centric enrollment for multi-indication IV iron cardiovascular trials during pandemic disruptions without decentralized recruitment fallbacks.
- **WHEN:** Running Phase 3 ferric carboxymaltose versus saline trials targeting iron-deficiency anemia across acute myocardial infarction, atrial fibrillation, and systolic heart failure.
- **WHY:** Acute and chronic cardiovascular patients face severe hospital-access bottlenecks during infectious outbreaks like COVID-19, collapsing enrollment velocity until the trial becomes unviable and must terminate despite zero safety concerns.
- **PROOF:** NCT03991000 (Ferric carboxymaltose vs saline in cardiovascular disease with iron-deficiency anemia; terminated early due to poor recruitment largely driven by the COVID-19 pandemic). ([source](https://clinicaltrials.gov/study/NCT03991000))

### `BIO-078` — autoimmune_nephritis_ole_gating (`PRIMARY`)
- **DON'T:** NEVER maintain or rely on a Phase 3 open-label extension of secukinumab in active lupus nephritis independently of the parent randomized trial passing interim futility.
- **WHEN:** Operating an open-label long-term extension (OLE) for active lupus nephritis patients transitioning from a core Phase 3 secukinumab study (CAIN457Q12301).
- **WHY:** When the core randomized study fails interim futility analysis, long-term OLE enrollment loses its efficacy rationale and must be terminated immediately, stranding long-term safety and tolerability follow-up infrastructure.
- **PROOF:** NCT05232864 (Open-label extension of secukinumab in active lupus nephritis; terminated by sponsor based on futility analysis of core study CAIN457Q12301 / NCT04181762). ([source](https://clinicaltrials.gov/study/NCT05232864))

### `BIO-079` — pediatric_gi_motility_trials (`PRIMARY`)
- **DON'T:** DO NOT assume adult-proven prucalopride regimens (low or high dose QD) will show efficacy over placebo in pediatric functional constipation without a strict DMC futility stop.
- **WHEN:** Testing 12-week double-blind low-dose or high-dose daily prucalopride against placebo (followed by 36-week active continuation) in children and teenagers with functional constipation.
- **WHY:** Even with dual dose levels and a 12-week randomized window, prucalopride failed to demonstrate sufficient bowel-movement benefit over placebo in pediatric functional constipation, prompting Data Monitoring Committee futility termination with FDA agreement.
- **PROOF:** NCT04759833 (Two-part pediatric functional constipation trial of low/high-dose prucalopride vs placebo; terminated due to DMC futility decision with FDA agreement). ([source](https://clinicaltrials.gov/study/NCT04759833))

### `BIO-080` — gynecologic_oncology_checkpoint (`PRIMARY`)
- **DON'T:** NEVER deploy avelumab concurrently with or as maintenance after frontline carboplatin/paclitaxel in unselected newly diagnosed Stage III-IV epithelial ovarian cancer without prior efficacy gating.
- **WHEN:** Treating previously untreated Stage III-IV epithelial ovarian, fallopian tube, or primary peritoneal cancer patients eligible for frontline platinum-based chemotherapy.
- **WHY:** Adding anti-PD-L1 avelumab in combination with and/or following carboplatin/paclitaxel failed to outperform platinum-based chemotherapy alone followed by observation at the planned interim analysis, crossing into efficacy futility.
- **PROOF:** NCT02718417 (JAVELIN OVARIAN 100 international Phase 3 trial; terminated after planned interim analysis showed futility of efficacy for avelumab with or after frontline chemotherapy). ([source](https://clinicaltrials.gov/study/NCT02718417))

### `BIO-081` — surgical_procedural_equipoise (`PRIMARY`)
- **DON'T:** NEVER launch an emergency-room minimally invasive procedural RCT against an operative standard with a 98% success rate without locking in durable investigator equipoise.
- **WHEN:** Randomizing recurrent or refractory epistaxis patients between emergency room selective packing/cauterization (MICE) and operative sphenopalatine artery (SPA) ligation.
- **WHY:** Even with zero adverse events and a compelling cost-saving hypothesis, a single principal investigator losing clinical equipoise against a 98%-effective surgical gold standard halts randomization and forces trial termination.
- **PROOF:** NCT00666471 (Minimally Invasive Control of Epistaxis [MICE] vs operative SPA ligation; terminated with no adverse events because one PI [BM] no longer felt clinical equipoise). ([source](https://clinicaltrials.gov/study/NCT00666471))

### `BIO-082` — transplant_rejection_biologics (`PRIMARY`)
- **DON'T:** DO NOT expect anti-IL-6 monoclonal antibody therapy (clazakizumab) to clear Phase 3 efficacy hurdles in chronic active antibody-mediated kidney transplant rejection without early interim futility checks.
- **WHEN:** Administering clazakizumab versus physiologic saline to kidney transplant recipients diagnosed with chronic active antibody-mediated rejection (CABMR).
- **WHY:** Interleukin-6 blockade failed to show sufficient clinical efficacy over saline placebo in established CABMR at interim analysis, causing early termination for lack of efficacy and futility.
- **PROOF:** NCT03744910 (Phase 3 study of clazakizumab vs physiologic saline in kidney transplant CABMR; stopped early for lack of efficacy/futility at interim analysis). ([source](https://clinicaltrials.gov/study/NCT03744910))

### `BIO-083` — inhaled_biologics_respiratory (`PRIMARY`)
- **DON'T:** DO NOT run a multi-year inhaled Alpha 1-Antitrypsin (80 mg/day) lung-preservation trial in genetic AATD without an early interim futility stop in the placebo-controlled phase.
- **WHEN:** Evaluating daily 80 mg inhaled Kamada-AAT versus placebo over a 2-year randomized period (followed by 2 years active) on spirometry and CT lung density in severe genetic AATD.
- **WHY:** Daily 80 mg inhaled AAT failed to demonstrate adequate slowing of lung function worsening or lung density loss against placebo at interim analysis, triggering early futility termination before completing the 4-year protocol.
- **PROOF:** NCT04204252 (Phase III Kamada-AAT for Inhalation 80 mg/day vs placebo in severe genetic AATD; terminated following interim analysis for futility). ([source](https://clinicaltrials.gov/study/NCT04204252))

### `BIO-084` — pediatric_antiviral_bridging (`PRIMARY`)
- **DON'T:** NEVER treat EU/US pediatric regulatory commitments for telbivudine (20 mg/kg up to 600 mg QD) in compensated pediatric CHB as guaranteed efficacy wins over placebo.
- **WHEN:** Conducting placebo-controlled Phase 3 antiviral trials of telbivudine in HBeAg-positive or -negative compensated chronic Hepatitis B patients aged 2 to <18 years.
- **WHY:** Pediatric compensated CHB subjects aged 2 to <18 failed to show sufficient antiviral efficacy separation over placebo at interim analysis, leading the independent Data Monitoring Committee to recommend immediate termination for futility.
- **PROOF:** NCT02058108 (Pediatric telbivudine 20 mg/kg up to 600 mg q.d. vs placebo in compensated CHB ages 2 to <18; terminated on independent DMC recommendation after interim futility). ([source](https://clinicaltrials.gov/study/NCT02058108))

### `BIO-085` — geriatric_prevention_powering (`PRIMARY`)
- **DON'T:** NEVER base sample-size powering for an inpatient delirium-prevention trial on published literature prevalence without a blinded interim incidence audit to catch low event rates.
- **WHEN:** Designing randomized double-blind placebo-controlled melatonin prophylaxis studies in medically hospitalized older adults (>=65 years) admitted to general medical wards.
- **WHY:** Published high delirium prevalence rates can fail to materialize in the actually enrolled general-ward cohort; a very low observed delirium incidence at interim collapses statistical power and renders benefit unprovable within the planned sample size.
- **PROOF:** NCT06509191 (Melatonin vs placebo for delirium prevention in medical-ward adults >=65; stopped early for futility after interim showed very low delirium incidence and low likelihood of demonstrating benefit). ([source](https://clinicaltrials.gov/study/NCT06509191))

### `BIO-086` — anticoagulant_safety_withdrawal (`PRIMARY`)
- **DON'T:** NEVER continue 5-to-6-week extended post-operative VTE comparator trials using melagatran/ximelagatran once systemic safety signals trigger market and development withdrawal.
- **WHEN:** Testing sequential melagatran injection followed by oral ximelagatran tablets against enoxaparin over 5-6 weeks with 6-month post-surgical follow-up.
- **WHY:** Patient safety liabilities in melagatran/ximelagatran forced simultaneous withdrawal from both commercial markets and clinical development in February 2006, instantly invalidating all ongoing extended-duration prophylaxis comparator protocols.
- **PROOF:** NCT00206089 (Melagatran/ximelagatran [EXANTA] 5-6 week VTE prevention vs enoxaparin; terminated after Feb 2006 withdrawal from market and clinical development for patient safety). ([source](https://clinicaltrials.gov/study/NCT00206089))

### `BIO-087` — adjuvant_tnbc_immunotherapy (`PRIMARY`)
- **DON'T:** DO NOT continue adjuvant atezolizumab plus anthracycline/taxane chemotherapy in operable Stage II-III TNBC once interim ITT invasive disease-free survival crosses HR > 1.
- **WHEN:** Combining adjuvant anti-PD-L1 (atezolizumab) with paclitaxel followed by dose-dense doxorubicin/epirubicin plus cyclophosphamide versus chemotherapy alone in operable Stage II-III TNBC.
- **WHY:** Instead of adding protective immune surveillance, adjuvant atezolizumab on top of dose-dense anthracycline/taxane chemotherapy crossed the pre-specified futility boundary of iDFS hazard ratio > 1 in the Intent-to-Treat population, signaling zero benefit or potential detriment.
- **PROOF:** NCT03498716 (Phase 3 adjuvant atezolizumab + paclitaxel + dose-dense AC/EC vs chemo alone in Stage II-III TNBC; terminated after ITT iDFS crossed futility boundary HR > 1). ([source](https://clinicaltrials.gov/study/NCT03498716))

### `BIO-088` — psychiatry_adaptive_ssr (`PRIMARY`)
- **DON'T:** DO NOT expect a late (~75% enrollment) sample-size re-estimation interim analysis in an outpatient adjunctive MDD trial to salvage weak conditional power instead of forcing termination.
- **WHEN:** Running a 2-arm outpatient placebo-controlled Phase 3 trial of adjunctive REL-1017 once daily added to existing antidepressant therapy with planned N=280 and a 75%-enrollment SSR look.
- **WHY:** When an adjunctive MDD candidate fails to generate adequate treatment separation by 75% of planned enrollment (N=280), the prespecified sample-size re-estimation interim exposes unrecoverable conditional power or prohibitive sample expansion, triggering immediate sponsor termination.
- **PROOF:** NCT04855747 (Study REL-1017-302 adjunctive REL-1017 QD vs placebo in MDD; terminated early by sponsor following prespecified SSR interim analysis at ~75% of N=280). ([source](https://clinicaltrials.gov/study/NCT04855747))

### `BIO-089` — hepatology_clinical_trials (`PRIMARY`)
- **DON'T:** DO NOT commit multi-year Phase 3 primary sclerosing cholangitis trials on high-dose ursodeoxycholic acid without early DSMB futility gates.
- **WHEN:** When testing high-dose ursodiol against placebo over ~5-year follow-up for death, liver transplant eligibility, histology, and cholangiogram endpoints in PSC.
- **WHY:** High-dose ursodeoxycholic acid failed to demonstrate sufficient benefit over placebo on long-term clinical endpoints (death, transplant eligibility, histological and cholangiographic progression), triggering DSMB interim futility termination.
- **PROOF:** ClinicalTrials.gov NCT00059202 ("Trial of High-dose Urso in Primary Sclerosing Cholangitis"): DSMB terminated the ~5-year randomized controlled trial at interim analysis for futility. ([source](https://clinicaltrials.gov/study/NCT00059202))

### `BIO-090` — infectious_disease_biologics (`PRIMARY`)
- **DON'T:** NEVER treat FDA emergency IND authorization of convalescent plasma as predictive of mortality reduction in hospitalized COVID-19 adults.
- **WHEN:** When designing or scaling inpatient Phase 3 transfusion trials of COVID-19 convalescent plasma targeting in-hospital mortality, intubation, or ICU length of stay.
- **WHY:** Convalescent plasma transfused after hospital admission for acute COVID-19 failed to show sufficient reduction in in-hospital mortality or respiratory progression, hitting the pre-defined futility threshold at planned interim analysis.
- **PROOF:** ClinicalTrials.gov NCT04348656 (CONCOR-1): despite FDA eIND authorization on March 25, 2020, the pan-Canadian Phase 3 trial met its pre-defined futility threshold at planned interim analysis. ([source](https://clinicaltrials.gov/study/NCT04348656))

### `BIO-091` — neurodegenerative_trial_design (`PRIMARY`)
- **DON'T:** DO NOT assume passing a first interim analysis guarantees Phase 3 functional efficacy for reldesemtiv in amyotrophic lateral sclerosis.
- **WHEN:** When evaluating reldesemtiv versus placebo on functional outcome endpoints across sequential DMC-monitored interim analyses in ALS.
- **WHY:** Functional outcomes in ALS can fail to separate from placebo as enrollment matures even after clearing an initial interim review, leading the DMC to recommend discontinuation for futility at the second planned interim analysis.
- **PROOF:** ClinicalTrials.gov NCT04944784 ("A Study to Evaluate the Efficacy and Safety of Reldesemtiv in Patients With Amyotrophic Lateral Sclerosis"): discontinued due to DMC-determined futility at the planned second interim analysis. ([source](https://clinicaltrials.gov/study/NCT04944784))

### `BIO-092` — pediatric_extension_feasibility (`PRIMARY`)
- **DON'T:** NEVER design standalone 6-month pediatric hyponatremia extension trials dependent solely on rollover from a prior acute tolvaptan trial without validating pool size.
- **WHEN:** When planning open-label or optional continuing-treatment long-term safety follow-up for children and adolescents with euvolemic or hypervolemic dilutional hyponatremia.
- **WHY:** Restricting eligibility to pediatric and adolescent participants who previously completed a tolvaptan hyponatremia trial creates an overly narrow recruitment funnel, stalling enrollment until the study becomes impossible or highly impracticable despite no safety concerns.
- **PROOF:** ClinicalTrials.gov NCT02020278: 6-month pediatric/adolescent tolvaptan extension for dilutional hyponatremia was terminated because recruitment and enrollment issues made the trial impossible or highly impracticable. ([source](https://clinicaltrials.gov/study/NCT02020278))

### `BIO-093` — trial_enrollment_geopolitics (`PRIMARY`)
- **DON'T:** NEVER rely on steady baseline recruitment in prophylaxis trials when the investigational drug becomes a focal point of media and political polarization.
- **WHEN:** When testing repurposed legacy drugs such as hydroxychloroquine for pre-exposure prophylaxis in frontline emergency department healthcare workers during a pandemic.
- **WHY:** Unproven safety claims amplified by media and political misinformation erode clinician and participant willingness globally, collapsing accrual across parallel international trials simultaneously and halting enrollment before efficacy can be measured.
- **PROOF:** ClinicalTrials.gov NCT04374942 ("Does Hydroxychloroquine Before & During Patient Exposure Protect Healthcare Workers From Coronavirus?"): stopped because unproven HCQ safety issues plus media and political misinformation halted enrollment across global HCQ studies. ([source](https://clinicaltrials.gov/study/NCT04374942))

### `BIO-094` — rare_disease_comparator_trials (`PRIMARY`)
- **DON'T:** DO NOT launch large adaptive Phase 3 inhibitor-prevention head-to-head trials in severe hemophilia A without confirming real-world accrual velocity.
- **WHEN:** When comparing Eloctate against Emicizumab (Hemlibra) in an adaptive multicenter Phase 3 design among severe hemophilia A patients without inhibitors.
- **WHY:** Slow patient enrollment in rare-bleeding-disorder prophylaxis trials starves adaptive randomization of statistical power over feasible timelines, forcing the IDSMB to recommend formal futility discontinuation even before comparative efficacy matures.
- **PROOF:** ClinicalTrials.gov NCT04303559 (The Hemophilia Inhibitor Prevention Trial / INHIBIT Trials): IDSMB letter dated 05-18-22 recommended discontinuation for futility driven by slow enrollment. ([source](https://clinicaltrials.gov/study/NCT04303559))

### `BIO-095` — respiratory_dose_selection (`PRIMARY`)
- **DON'T:** DO NOT rely on multi-arm parallel dosing (four active arms) in Phase 3 severe eosinophilic asthma trials to rescue weak exacerbation-rate efficacy.
- **WHEN:** When testing multiple doses of CHF 6532 against placebo on moderate and severe asthma exacerbation rates in uncontrolled severe eosinophilic asthma.
- **WHY:** Testing four parallel active treatment arms against placebo without sufficient effect size on moderate and severe exacerbations causes all regimens to fall short of protocol-defined interim futility rules, prompting DMC-recommended termination of the entire Phase 3 study.
- **PROOF:** ClinicalTrials.gov NCT04049175: Phase 3 trial of CHF 6532 (Treatments A, B, C, D vs placebo) met protocol-defined futility rules at DMC interim analysis. ([source](https://clinicaltrials.gov/study/NCT04049175))

### `BIO-096` — nephrology_cardiovascular_safety (`PRIMARY`)
- **DON'T:** NEVER assume background standard-of-care therapy protects Stage 4 CKD and type 2 diabetes patients from bardoxolone methyl safety liabilities.
- **WHEN:** When administering bardoxolone methyl 20 mg on top of standard of care in Stage 4 chronic kidney disease with type 2 diabetes targeting ESRD and CV death.
- **WHY:** Stage 4 CKD patients with type 2 diabetes already receiving standard of care are at high risk of ESRD progression and cardiovascular death; bardoxolone methyl 20 mg triggered unacceptable safety signals relative to placebo, prompting an IDMC safety termination.
- **PROOF:** ClinicalTrials.gov NCT01351675 ("Bardoxolone Methyl Evaluation in Patients With Chronic Kidney Disease and Type 2 Diabetes"): terminated early upon IDMC recommendation due to safety concerns. ([source](https://clinicaltrials.gov/study/NCT01351675))

### `BIO-097` — otc_switch_data_infrastructure (`PRIMARY`)
- **DON'T:** DO NOT run simulated Over-the-Counter actual-use contraceptive trials without redundant, pre-validated consumer data-capture pipelines.
- **WHEN:** When evaluating consumer self-selection and label-directed adherence of progestin-only oral contraception (norgestrel 0.075 mg) in an OTC-like setting.
- **WHY:** Actual-use OTC-switch studies depend entirely on decentralized self-selection and dosing-compliance logs; failure of a single data collection system invalidates behavioral regulatory endpoints and forces premature termination even when subject safety is intact.
- **PROOF:** ClinicalTrials.gov NCT03559010 ("A Study of Oral Contraception Under Simulated OTC Conditions"): terminated prematurely due to issues with one of the data collection systems with no impact on subject safety. ([source](https://clinicaltrials.gov/study/NCT03559010))

### `BIO-098` — autoimmune_nephritis_biologics (`PRIMARY`)
- **DON'T:** NEVER assume adding secukinumab to background standard-of-care therapy improves 52-week outcomes in active Class III or IV lupus nephritis.
- **WHEN:** When conducting pivotal randomized placebo-controlled trials of secukinumab plus SoC in active ISN/RPS Class III or IV lupus nephritis (with or without Class V).
- **WHY:** Against placebo on top of active background SoC therapy in ISN/RPS Class III or IV lupus nephritis (with or without Class V features), adjunctive secukinumab failed to show sufficient Week 52 benefit and was halted after futility analysis.
- **PROOF:** ClinicalTrials.gov NCT04181762: pivotal 52-week Phase 3 trial of secukinumab versus placebo plus SoC in active Class III/IV (+/- V) lupus nephritis was terminated by the sponsor after futility analysis. ([source](https://clinicaltrials.gov/study/NCT04181762))

### `BIO-099` — hematologic_oncology_adc (`PRIMARY`)
- **DON'T:** DO NOT expect inotuzumab ozogamicin plus rituximab to beat active chemoimmunotherapy on overall survival in transplant-ineligible R/R aggressive NHL.
- **WHEN:** When pitting inotuzumab ozogamicin plus rituximab against investigator's choice of R-bendamustine or R-gemcitabine for OS in R/R aggressive NHL.
- **WHY:** When benchmarked against investigator's choice of rituximab plus bendamustine or rituximab plus gemcitabine rather than placebo, inotuzumab ozogamicin plus rituximab failed to show overall survival superiority and stopped prematurely for futility despite no new safety issues.
- **PROOF:** ClinicalTrials.gov NCT01232556: Phase 3 trial comparing inotuzumab ozogamicin + rituximab vs R-bendamustine or R-gemcitabine on OS was terminated on May 16, 2013 for futility. ([source](https://clinicaltrials.gov/study/NCT01232556))

### `BIO-100` — gastroenterology_metabolic_therapies (`PRIMARY`)
- **DON'T:** DO NOT advance modified-release propionyl-L-carnitine hydrochloride into Phase 3 mild ulcerative colitis trials expecting 8-week remission.
- **WHEN:** When testing propionyl-L-carnitine hydrochloride 1 g/day against placebo for 8-week remission, 4-week withdrawal maintenance, histology, and SIBDQ in mild UC.
- **WHY:** At 1 g/day, modified-release propionyl-L-carnitine hydrochloride showed very low probability of success over placebo on 8-week symptom remission, post-interruption maintenance, histology, and SIBDQ, forcing termination despite no safety issues.
- **PROOF:** ClinicalTrials.gov NCT01538251: Phase 3 trial of Propionyl-L-Carnitine HCl (1 g/day) in mild ulcerative colitis was terminated due to evidence of very low probability to success with no safety issues. ([source](https://clinicaltrials.gov/study/NCT01538251))

### `BIO-101` — psychiatry_extension_programs (`PRIMARY`)
- **DON'T:** NEVER assume benign 6-month tolerability will keep an adjunctive armodafinil extension study alive in Bipolar I major depression when efficacy fails.
- **WHEN:** When operating 6-month safety and tolerability extension studies of adjunctive armodafinil alongside mood stabilizers in Bipolar I major depression.
- **WHY:** Even when adjunctive armodafinil alongside mood-stabilizing medications encounters no tolerability or safety limitations over 6 months, poor efficacy undermines the program's rationale and triggers efficacy-driven business termination of the extension trial.
- **PROOF:** ClinicalTrials.gov NCT01121536: 6-month adjunctive armodafinil safety/tolerability extension in Bipolar I major depression was terminated due to a business decision related to efficacy rather than tolerability limitations. ([source](https://clinicaltrials.gov/study/NCT01121536))

### `BIO-102` — metabolic_hepatotoxicity (`PRIMARY`)
- **DON'T:** NEVER advance fasiglifam (TAK-875) plus metformin into comparative 24-week Phase 3 type 2 diabetes trials without resolving liver safety risks.
- **WHEN:** When evaluating fasiglifam (TAK-875) plus metformin against sitagliptin plus metformin over 24 weeks in patients with type 2 diabetes.
- **WHY:** When comparing glycemic control against an established sitagliptin plus metformin regimen over 24 weeks in type 2 diabetes, emerging potential concerns about liver safety render the regimen unacceptable and force early Phase 3 termination.
- **PROOF:** ClinicalTrials.gov NCT01834274 ("Comparison of Fasiglifam (TAK-875) With Sitagliptin When Used in Combination With Metformin in Patients With Type 2 Diabetes"): stopped due to potential concerns about liver safety. ([source](https://clinicaltrials.gov/study/NCT01834274))

### `BIO-103` — cardiac_surgery_arrhythmia_prophylaxis (`PRIMARY`)
- **DON'T:** DO NOT extrapolate small conflicting perioperative studies to deploy intravenous magnesium as routine atrial fibrillation prophylaxis in cardiac surgery.
- **WHEN:** Patients with coronary artery disease or valvular heart disease undergoing cardiac surgery, including high-risk valve surgery cohorts previously excluded from small trials.
- **WHY:** Positive signals from underpowered, conflicting prior magnesium studies fail to hold up in a large definitive randomized trial; even when including high-risk valvular surgery patients, intravenous magnesium does not prevent postoperative atrial fibrillation and triggers DSMB futility termination.
- **PROOF:** Phase 3 MPAACS trial (NCT00250965) of intravenous magnesium in coronary artery disease and valvular heart disease cardiac surgery was terminated by the DSMB after interim futility analysis showed treatment was not efficacious. ([source](https://clinicaltrials.gov/study/NCT00250965))

### `BIO-104` — alzheimers_passive_immunotherapy (`PRIMARY`)
- **DON'T:** NEVER continue or launch long-term extension dosing of 10% IGIV (0.2 or 0.4 g/kg) for Alzheimer's disease when precursor co-primary efficacy fails.
- **WHEN:** Patients with Alzheimer's disease completing precursor Phase 3 dosing of Immune Globulin Intravenous (Human) 10% at 0.2 g/kg or 0.4 g/kg body weight.
- **WHY:** An unchanged safety profile does not justify ongoing chronic intravenous immunoglobulin exposure once the precursor Phase 3 study fails its co-primary clinical endpoints, rendering blinded long-term extension dosing clinically futile and forcing termination.
- **PROOF:** Phase 3 long-term extension NCT01736579 of IGIV 10% (0.2 or 0.4 g/kg) in Alzheimer's disease was terminated after precursor Baxter Phase 3 study 160701 failed to demonstrate efficacy on co-primary endpoints. ([source](https://clinicaltrials.gov/study/NCT01736579))

### `BIO-105` — type2_diabetes_hepatic_safety (`PRIMARY`)
- **DON'T:** DO NOT advance once-daily TAK-559 into chronic outpatient Phase 3 glycemic-control regimens for type 2 diabetes mellitus.
- **WHEN:** Patients with type 2 diabetes mellitus receiving once-daily (QD) oral TAK-559 versus placebo for chronic glycemic management.
- **WHY:** Repeated once-daily systemic exposure to TAK-559 in the target type 2 diabetes population induces a hepatic safety signal during Phase 3 evaluation, creating an unacceptable toxicity-to-benefit profile for chronic metabolic therapy and halting development.
- **PROOF:** Phase 3 randomized placebo-controlled trial NCT00762684 evaluating once-daily TAK-559 for type 2 diabetes mellitus was terminated prematurely after a hepatic safety signal was identified. ([source](https://clinicaltrials.gov/study/NCT00762684))

### `BIO-106` — crohns_disease_cellular_therapy (`PRIMARY`)
- **DON'T:** NEVER escalate relapsing Crohn's disease patients to stem cell mobilization plus high-dose immuno-ablation and autologous HSCT without strict safety stops.
- **WHEN:** Patients with relapsing Crohn's disease demonstrating clear intolerance or toxicity to conventional therapy evaluated for autologous hematopoietic stem cell transplantation.
- **WHY:** Pairing hematopoietic stem cell mobilization with high-dose immuno-ablation and autologous transplantation subjects treatment-intolerant Crohn's patients to severe conditioning and immunosuppression toxicity relative to mobilization with best clinical practice, forcing premature recruitment arrest.
- **PROOF:** Phase 3 ASTIC trial (NCT00297193) comparing stem cell mobilization plus high-dose immuno-ablation and autologous HSCT versus mobilization plus best clinical practice in Crohn's disease halted recruitment prematurely for safety reasons. ([source](https://clinicaltrials.gov/study/NCT00297193))

### `BIO-107` — neutropenia_supportive_nutrition (`PRIMARY`)
- **DON'T:** DO NOT replace a neutropenic diet with a liberalized fresh fruit-and-vegetable diet during prolonged neutropenia solely on FDA food-safety hygiene.
- **WHEN:** Patients undergoing HSCT or remission-induction chemotherapy for acute leukemia or myelodysplastic syndromes (MDS) with prolonged neutropenia.
- **WHY:** Even when both cohorts strictly follow FDA-endorsed food-safety hygiene guidelines, exposing patients with prolonged neutropenia to a liberalized hospital diet containing fresh fruits and vegetables triggers an interim safety stopping rule against the standard neutropenic diet.
- **PROOF:** Phase 3 open-label non-inferiority trial UF-BMT-LDND-101 (NCT03016130) comparing a liberalized fresh-produce hospital diet against a neutropenic diet in HSCT and acute leukemia/MDS induction chemotherapy reached an interim safety stopping rule. ([source](https://clinicaltrials.gov/study/NCT03016130))

### `BIO-108` — inpatient_hyponatremia_trial_design (`PRIMARY`)
- **DON'T:** DO NOT use length of hospital stay as the primary Phase 3 endpoint when testing tolvaptan versus fluid restriction in hospitalized dilutional hyponatremia.
- **WHEN:** Hospitalized patients with symptomatic dilutional hyponatremia or inappropriate ADH syndrome (SIADH) randomized to tolvaptan versus fluid restriction.
- **WHY:** Length of hospital stay fails to separate tolvaptan from fluid restriction reliably enough to meet Phase 3 superiority expectations at interim analysis, triggering futility termination alongside acute inpatient recruitment bottlenecks.
- **PROOF:** Phase 3 trial NCT01227512 comparing tolvaptan versus fluid restriction in hospitalized patients with symptomatic dilutional hyponatremia or SIADH was terminated due to recruitment challenges and interim futility on length of hospital stay. ([source](https://clinicaltrials.gov/study/NCT01227512))

### `BIO-109` — alzheimers_disease_therapeutics (`PRIMARY`)
- **DON'T:** NEVER continue 5 mg/day azeliragon maintenance dosing in mild Alzheimer's disease extension cohorts after pivotal Phase 3 efficacy fails.
- **WHEN:** Patients with mild Alzheimer's disease treated with azeliragon 5 mg/day after completing the pivotal STEADFAST Phase 3 trial.
- **WHY:** Despite an acceptable safety profile permitting 2-year open-label follow-up, the 5 mg daily azeliragon dose fails to achieve clinical efficacy in mild Alzheimer's disease, invalidating continued maintenance exposure and forcing extension termination.
- **PROOF:** Phase 3 2-year STEADFAST Extension trial (NCT02916056) of azeliragon 5 mg/day in mild Alzheimer's disease was terminated due to lack of efficacy at the 5 mg dose rather than safety concerns. ([source](https://clinicaltrials.gov/study/NCT02916056))

### `BIO-110` — cluster_headache_biologics (`PRIMARY`)
- **DON'T:** DO NOT assume either tested dose regimen of TEV-48125 (fremanezumab) prevents episodic cluster headache attacks over a 13-week preventive window.
- **WHEN:** Adult patients with episodic cluster headache (ECH) treated across two dose regimens of fremanezumab versus placebo in a 13-week preventive trial.
- **WHY:** Across 13 weeks of randomized double-blind preventive therapy, neither tested dose regimen of TEV-48125 demonstrates sufficient separation from placebo in episodic cluster headache prevention, crossing the pre-specified interim futility boundary at 150 evaluated participants.
- **PROOF:** Phase 3 randomized double-blind trial NCT02945046 of two TEV-48125 (fremanezumab) dose regimens versus placebo for episodic cluster headache prevention was terminated at a pre-specified interim futility analysis after 150 participants completed efficacy evaluation. ([source](https://clinicaltrials.gov/study/NCT02945046))

### `BIO-111` — pediatric_cardiac_surgery_ali_prevention (`PRIMARY`)
- **DON'T:** NEVER rely on perioperative intravenous L-citrulline to prevent acute lung injury sequelae after cardiopulmonary bypass in pediatric septal-defect repair.
- **WHEN:** Pediatric patients undergoing cardiopulmonary bypass surgery for large unrestrictive ventricular septal defect, partial/complete atrioventricular septal defect, or ostium primum atrial septal defect.
- **WHY:** Perioperative IV L-citrulline fails to measurably prevent clinical sequelae of cardiopulmonary-bypass-induced acute lung injury compared with Plasmalyte A placebo in pediatric congenital heart defect repair, triggering early interim futility termination.
- **PROOF:** Phase 3 randomized double-blind multicenter trial NCT05253209 of IV L-citrulline versus Plasmalyte A placebo for preventing post-CPB acute lung injury sequelae in pediatric VSD, AVSD, and primum ASD repair was terminated after interim analysis triggered futility. ([source](https://clinicaltrials.gov/study/NCT05253209))

### `BIO-112` — acute_respiratory_distress_syndrome (`PRIMARY`)
- **DON'T:** DO NOT administer albuterol sulfate to mechanically ventilated ALI or ARDS patients expecting faster liberation from mechanical ventilation.
- **WHEN:** Adult patients with Acute Lung Injury (ALI) or Acute Respiratory Distress Syndrome (ARDS) requiring mechanical ventilation due to severe bilateral pulmonary inflammation and edema.
- **WHY:** In severe diffuse pulmonary inflammation and alveolar edema characteristic of ALI and ARDS, administering albuterol sulfate fails to shorten the duration required for unassisted breathing compared with placebo, prompting DSMB termination for futility.
- **PROOF:** Phase 3 randomized trial NCT00434993 evaluating albuterol sulfate versus placebo for reducing time to ventilator-free breathing in Acute Lung Injury and Adult ARDS was stopped for futility by the DSMB. ([source](https://clinicaltrials.gov/study/NCT00434993))

### `BIO-113` — learned_intermediary_iud_exception (`PRIMARY`)
- **DON'T:** NEVER rely solely on physician-directed warnings under the learned intermediary rule to defeat failure-to-warn liability for a prescription copper IUD.
- **WHEN:** When defending or evaluating failure-to-warn claims involving prescription copper intrauterine contraceptive devices such as the Searle CU-7.
- **WHY:** Even when the prescribing physician received an adequate warning of uterine perforation risk, the Eighth Circuit reversed summary judgment for the manufacturer and held that the patient herself was entitled to be personally warned, creating a triable dispute over whether personal warning occurred.
- **PROOF:** Connie Hill, William Hill v. Searle Laboratories, 884 F.2d 1064 (8th Cir. 1989) (reversing summary judgment at 686 F. Supp. 720). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIO-114` — iud_uterine_perforation_bowel_embedment (`PRIMARY`)
- **DON'T:** NEVER assume a copper IUD (CU-7) was harmlessly expelled or remains safely intrauterine after a patient conceives and delivers a child.
- **WHEN:** When performing postpartum surgery (such as tubal ligation) or managing pregnancy in a patient with a history of copper IUD implantation.
- **WHY:** Three years after CU-7 implantation, the patient conceived and gave birth, and during tubal ligation surgery the next day the device was discovered to have perforated the uterus and become partially embedded in her small bowel.
- **PROOF:** Connie Hill, William Hill v. Searle Laboratories, 884 F.2d 1064 (8th Cir. 1989) (CU-7 implanted in 1981; birth and postpartum tubal ligation three years later). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIO-115` — copper_iud_reinsertion_chronic_pid (`PRIMARY`)
- **DON'T:** NEVER re-insert a copper intrauterine contraceptive (Cu-7) in a patient who developed acute pelvic inflammatory disease (PID) shortly after an earlier insertion.
- **WHEN:** When selecting or replacing contraception for a patient with a prior episode of acute PID occurring within 60 to 90 days of copper IUD placement.
- **WHY:** After developing acute PID 60-90 days post-insertion (requiring antibiotic therapy) and later receiving a replacement Cu-7 worn from October 1980 to April 1984, the patient developed chronic PID that made conception all but impossible.
- **PROOF:** Amore v. G.D. Searle & Co., Inc., 748 F. Supp. 845 (S.D. Fla. 1990) (Aug. 1977 insertion, acute PID within 60-90 days, Oct. 1980 replacement, chronic PID by 1984). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIO-116` — off_label_intraocular_corticosteroid_injury (`PRIMARY`)
- **DON'T:** NEVER inject depot corticosteroid suspension (Depo-Medrol) directly into the eye during ophthalmic procedures.
- **WHEN:** When administering corticosteroids near ocular structures using Upjohn Depo-Medrol or equivalent depot corticosteroid formulations.
- **WHY:** Mistaken injection of Depo-Medrol directly into Meyer Proctor's left eye caused retinal detachment that failed three surgical reattachment attempts, leaving the eye blind and painful and requiring surgical removal.
- **PROOF:** Proctor v. Davis, 275 Ill. App. 3d 593, 656 N.E.2d 23 (Ill. App. Ct. 1995) (Nov. 7, 1983 intraocular Depo-Medrol injection). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIO-117` — manufacturer_punitive_liability_off_label_use (`PRIMARY`)
- **DON'T:** NEVER assume a jury verdict exonerating the injecting physician insulates the drug manufacturer from compensatory or punitive liability for off-label or mistaken intraocular injection.
- **WHEN:** When a pharmaceutical manufacturer and treating physician are co-defendants in a failure-to-warn trial arising from mistaken or off-label route administration.
- **WHY:** After a five-week trial over Dr. Davis's mistaken intraocular Depo-Medrol injection, the jury found in favor of the physician yet awarded $3,047,819.76 in compensatory damages and $124,573,750 in punitive damages (remitted to $35 million) against manufacturer Upjohn, which the appellate court affirmed.
- **PROOF:** Proctor v. Davis, 275 Ill. App. 3d 593, 656 N.E.2d 23 (Ill. App. Ct. 1995) (affirming judgment for Dr. Davis and judgment against Upjohn). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIO-118` — ivig_preop_itp_thromboembolism (`PRIMARY`)
- **DON'T:** NEVER administer consecutive-day intravenous immunoglobulin (IGIV/IVIG) infusions before splenectomy without mitigating acute arterial and venous thrombotic risk.
- **WHEN:** When preparing a patient with Idiopathic Thrombocytopenic Purpura (ITP) for surgical splenectomy using multi-day IGIV infusions.
- **WHY:** IGIV treatments administered on February 7 and 8, 2002 in preparation for splenectomy caused multiple thrombotic events (blood clots in blood vessels, arteries, or veins), resulting in a pulmonary embolism and permanent reduction of left kidney function.
- **PROOF:** Grobelny v. Baxter Healthcare Corp. (3d Cir. July 24, 2009) (Feb. 7-8, 2002 IGIV treatments prior to planned splenectomy for ITP). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIO-119` — nj_affidavit_of_merit_physician_bar (`PRIMARY`)
- **DON'T:** NEVER file a New Jersey medical malpractice claim against prescribing physicians in a drug-injury suit without complying with the statutory Affidavit of Merit requirement.
- **WHEN:** When bringing physician malpractice claims alongside pharmaceutical failure-to-warn claims in New Jersey state court (even if later removed to federal court).
- **WHY:** Noncompliance with N.J.S.A. 2A:53A-27 mandates state-court dismissal of claims against the prescribing physician and co-defendant doctors before federal removal, leaving plaintiffs unable to pursue clinician liability.
- **PROOF:** Grobelny v. Baxter Healthcare Corp. (3d Cir. July 24, 2009) (citing state-court dismissal of Dr. Bruno Fang under N.J.S.A. 2A:53A-27). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIO-120` — fda_approval_no_preapproval_preemption (`PRIMARY`)
- **DON'T:** NEVER rely on FDA marketing approval to preempt state-law negligence claims or punitive damages targeting a drug manufacturer's pre-approval conduct.
- **WHEN:** When asserting federal preemption defenses in tort litigation over an FDA-approved prescription drug (such as the diet pill Redux) later withdrawn for severe toxicity.
- **WHY:** The Sixth Circuit reversed summary judgment on pre-approval negligence and punitive damages claims, holding that FDA approval of Redux in April 1996 did not preempt state-law negligence claims challenging Wyeth's actions taken prior to FDA approval.
- **PROOF:** Wimbush Ex Rel. Estate of Buchanan v. Wyeth (6th Cir. Aug. 18, 2010) (reversing FDA-preemption dismissal of pre-approval Redux negligence and punitive damages claims). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIO-121` — anorectic_redux_delayed_pph_mortality (`PRIMARY`)
- **DON'T:** NEVER treat short-term anorectic (Redux) exposure or a post-approval 'small risk' health-professional warning as clinically benign after drug discontinuation or market withdrawal.
- **WHEN:** When evaluating long-term cardiopulmonary risk in patients who ingested Redux for several months during its 1996-1997 availability prior to its September 15, 1997 withdrawal.
- **WHY:** Despite an April 1996 health-professional letter describing only a small risk of life-threatening disease and market withdrawal in September 1997, ingesting Redux for several months in 1996-1997 preceded a November 2001 diagnosis of primary pulmonary hypertension and death in December 2003.
- **PROOF:** Wimbush Ex Rel. Estate of Buchanan v. Wyeth (6th Cir. Aug. 18, 2010) (Redux marketed June 1996 to Sept. 15, 1997; PPH diagnosed Nov. 2001; death Dec. 18, 2003). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIO-122` — ssri_reinitiation_akathisia_suicidality (`PRIMARY`)
- **DON'T:** NEVER re-prescribe an SSRI (Zoloft) to a patient who previously discontinued it due to side effects without intensive early monitoring during the initial two-week re-titration window.
- **WHEN:** When re-initiating selective serotonin reuptake inhibitor therapy (Zoloft) in a patient with major depressive disorder and prior SSRI side-effect intolerance.
- **WHY:** As summarized from the complaint in the court's summary-judgment background, refilling Zoloft after prior side-effect-driven discontinuation caused pronounced akathisia, insomnia, mania, agitation, emotional blunting, paradoxical worsening of depression, and emergent suicidality culminating in suicide two weeks after prescription.
- **PROOF:** Cartwright v. Pfizer, Inc., 369 F. Supp. 2d 876 (E.D. Tex. 2005) (No. 6:04CV292, summarizing Plaintiffs' Complaint ¶¶ 13-14 regarding May 30, 2002 suicide). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIO-123` — fda_new_drug_combination (`PRIMARY`)
- **DON'T:** NEVER distribute a multi-ingredient drug formulation in interstate commerce without FDA approval under the assumption that matching two active ingredients of an existing drug grants GRAS/GRAE or 1962 grandfather-clause exemption.
- **WHEN:** Shipping a combination suppository (2 mg ergotamine tartrate, 100 mg caffeine, 60 mg pentobarbital, 0.25 mg bellafoline) across state lines when only two active ingredients match an existing product.
- **WHY:** Under 21 U.S.C. §§ 321(p) and 355(a), adding active ingredients such as pentobarbital and bellafoline creates an unapproved 'new drug' outside both the general-recognition exception and the 1962 grandfather clause, resulting in summary-judgment in rem forfeiture and destruction.
- **PROOF:** United States v. 50 Boxes [OF] ... Cafergot P-B Suppositories (D. Mass. 1989-09-01), where summary judgment was granted for the United States ordering forfeiture and destruction of Sandoz's CPB Suppository despite matching ergotamine tartrate and caffeine amounts in Cafergot S. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIO-124` — metoclopramide_chronic_reflux (`PRIMARY`)
- **DON'T:** DO NOT maintain multi-year continuous metoclopramide (Reglan) therapy for gastroesophageal reflux without monitoring and mitigating tardive dyskinesia risk.
- **WHEN:** Prescribing or refilling generic metoclopramide over prolonged periods (such as four years of continuous use) to treat gastroesophageal reflux.
- **WHY:** Long-term ingestion of metoclopramide carries an FDA-recognized risk (mandated on Reglan labeling since 1985) of causing tardive dyskinesia, a severe neurological movement disorder, turning chronic reflux symptom management into disabling iatrogenic injury.
- **PROOF:** Demahy v. Actavis, Inc., 593 F.3d 428, 430 (5th Cir. 2010), documenting a patient who developed tardive dyskinesia after four years of generic metoclopramide refills prescribed for gastroesophageal reflux. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIO-125` — generic_drug_failure_to_warn (`PRIMARY`)
- **DON'T:** NEVER assume federal generic-drug labeling regulations preempt state-law failure-to-warn claims in the Fifth Circuit solely because the generic label matches the brand-name label.
- **WHEN:** Defending state-law failure-to-warn tort claims brought against a generic pharmaceutical manufacturer in the Fifth Circuit after updating the generic label to mirror the FDA-approved brand-name label.
- **WHY:** In Demahy v. Actavis, Inc., the Fifth Circuit extended Wyeth v. Levine's non-preemption principle to generic manufacturers, ruling that federal pharmaceutical regulations do not preempt state failure-to-warn claims even when the generic metoclopramide label matched Reglan's 1985 tardive dyskinesia warning.
- **PROOF:** Demahy v. Actavis, Inc., 593 F.3d 428, 430 (5th Cir. 2010), rejecting federal preemption for generic manufacturer Actavis even though its metoclopramide label comported with Reglan's 1985 tardive dyskinesia warning. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `BIO-126` — agrochemical_container_management (`PRIMARY`)
- **DON'T:** NEVER decant herbicides or agricultural chemicals into empty or partially consumed sports drink or food bottles, even if you apply a handwritten label.
- **WHEN:** When consolidating leftover pesticides or herbicides for barn storage or carrying refill liquid alongside hydration drinks during hot fieldwork.
- **WHY:** Clear herbicides look identical to sports drinks, labels get swapped onto the wrong bottle during transfer, and a dehydrated worker unscrewing a bottle without inspecting it will swallow a large gulp of toxic herbicide before taste stops them.
- **PROOF:** Chubbyemu ('A Farmer Mistakenly Drank His Own Herbicide'): farmer GW poured leftover herbicide into sports drink bottles in his barn, mislabeled them, carried both into the field, and swallowed a full gulp of herbicide thinking it was his sports drink. ([source](https://www.youtube.com/watch?v=0VtUGoGZtI8))

### `BIO-127` — acute_toxic_ingestion_decontamination (`PRIMARY`)
- **DON'T:** DO NOT induce vomiting at home after swallowing a burning or caustic herbicide to try to empty your stomach.
- **WHEN:** Immediately after realizing an accidental ingestion of an agricultural herbicide that causes esophageal or abdominal burning.
- **WHY:** Self-induced emesis fails to reliably verify or complete gastric clearance while re-exposing the esophageal mucosa to the irritating chemical, compounding esophageal burns and delaying hospital airway and organ support.
- **PROOF:** Chubbyemu ('A Farmer Mistakenly Drank His Own Herbicide'): after swallowing herbicide, farmer GW ran to his bathroom to force himself to vomit, resulting in a burning sensation lining his esophagus, heat in his abdomen, and only unclear liquid coming up without knowing if any toxin was removed. ([source](https://www.youtube.com/watch?v=0VtUGoGZtI8))

### `BIO-129` — neuro_ophthalmology_toxic_nutritional_workup (`PRIMARY`)
- **DON'T:** NEVER rule out optic nerve neurodegeneration or discharge a patient with progressive visual blind spots solely because brain MRI and slit-lamp exams appear normal.
- **WHEN:** When evaluating a patient reporting spots in front of their eyes or progressive visual darkening whose structural brain MRI and slit-lamp optic nerve appearance show no abnormalities.
- **WHY:** Nutritional and metabolic optic neuropathies such as chronic vitamin B12 deficiency cause bilateral nerve fiber layer loss and central scotomas progressing to 20/200 legal blindness before producing visible optic disc abnormalities on slit-lamp exam or lesions on brain MRI.
- **PROOF:** Chubbyemu ('A Boy Ate Only Chips And French Fries For 10 Years'): patient DA had a normal brain MRI and two normal slit-lamp exams while his sight degraded to 20/200 legal blindness, which was only detected when neuro-ophthalmology testing found bilateral central visual field defects and nerve fiber loss. ([source](https://www.youtube.com/watch?v=VINtwoyaF_8))

### `BIO-132` — supplement_compounding_and_dosing_safety (`PRIMARY`)
- **DON'T:** NEVER resume scooping or mixing bulk white supplement powders after stepping away or when container labels become obscured without re-verifying identity and weight.
- **WHEN:** When formulating personal pre-workout mixes from wholesale raw powders containing potent alkaloids like yohimbine alongside high-gram bulk ingredients.
- **WHY:** Bulk bodybuilding powders and potent adrenergic alkaloids like yohimbine are visually indistinguishable white powders whose safe doses differ by orders of magnitude; mixing across obscured labels causes >300x overdoses, triggering sympathetic storm, respiratory distress, and recurrent seizures.
- **PROOF:** Chubbyemu ('A Bodybuilder Mistook An Aphrodisiac for Pre-Workout Supplement'): bodybuilder JC stepped away for a phone call while mixing wholesale powders, returned to obscured labels, dumped over 300 times the normal yohimbine dose into his pre-workout bottle, and suffered multiple ambulance seizures and coma. ([source](https://www.youtube.com/watch?v=wmT7njYx3MY))

### `BIO-133` — sports_toxicology_and_sympathomimetic_overdose (`PRIMARY`)
- **DON'T:** DO NOT continue strenuous resistance training after ingesting a suspect supplement mix or developing acute tremor, tachycardia, jaw tightness, dyspnea, and impending doom.
- **WHEN:** Within minutes of consuming an unverified pre- or peri-workout drink when initial ingestion felt benign but adrenergic warning signs begin during gym sets.
- **WHY:** Orally ingested sympathomimetic toxins like high-dose yohimbine exhibit a brief absorption lag of minutes before peak systemic surge; continuing physical exertion compounds endogenous catecholamine demand with severe adrenergic toxicity, accelerating cardiopulmonary collapse and generalized seizures.
- **PROOF:** Chubbyemu ('A Bodybuilder Mistook An Aphrodisiac for Pre-Workout Supplement'): JC felt nothing immediately after drinking his >300x yohimbine mix and kept lifting, then tried to push through sets despite uncontrollable shaking, racing heart, jaw discomfort, dyspnea, and impending doom before seizing in the ambulance. ([source](https://www.youtube.com/watch?v=wmT7njYx3MY))

### `BIO-134` — organomercury_laboratory_biosafety (`PRIMARY`)
- **DON'T:** NEVER assume standard disposable laboratory gloves protect against liquid dimethylmercury or treat a 2-drop spill onto a gloved hand as harmless after routine cleanup.
- **WHEN:** When pipetting or transferring liquid organic mercury compounds (dimethylmercury), especially when hands have been sweating inside gloves during extended bench work.
- **WHY:** Liquid dimethylmercury penetrates standard laboratory gloves and absorbs through intact skin—compounded by prolonged glove wear and sweat—allowing even 2 drops without bare-skin contact to produce lethal blood mercury levels exceeding 4,000 mcg/L (4,000x the upper limit of normal).
- **PROOF:** Chubbyemu / NEJM 1998; 338:1672-1676 ('A Scientist Spilled 2 Drops Organic Mercury On Her Hand'): Dartmouth chemistry professor Dr. Karen Wetterhahn spilled 2 drops of dimethylmercury onto the back of her gloved hand while sweating inside gloves, cleaned up per protocol, and developed blood mercury over 4,000 mcg/L. ([source](https://www.youtube.com/watch?v=NJ7M01jV058))

### `BIO-135` — heavy_metal_neurotoxicology_diagnosis (`PRIMARY`)
- **DON'T:** DO NOT exclude organomercury poisoning or dismiss progressive ataxia, dysmetria, and constricted vision because the patient looks healthy externally or the exposure occurred up to 5 months earlier.
- **WHEN:** When evaluating unexplained 15-lb weight loss, GI discomfort, walking into walls, near-miss driving errors, slurred speech, finger paresthesias, visual flashes, and background-noise hearing loss.
- **WHY:** Organic mercury has a deceptive multi-month silent latency (~5 months) before overt cerebellar and sensory neurodegeneration appears; patients look externally healthy early on and attributing initial balance slips to fatigue misses the critical link to remote laboratory exposures.
- **PROOF:** Chubbyemu / NEJM 1998 ('A Scientist Spilled 2 Drops Organic Mercury On Her Hand'): Dr. Karen Wetterhahn had to actively recall a 5-month-old 2-drop dimethylmercury spill after presenting looking "skin-deep healthy" with 15-lb weight loss, upper-extremity dysmetria, ataxic gait, slurred speech, visual tunneling, and >4,000 mcg/L blood mercury. ([source](https://www.youtube.com/watch?v=NJ7M01jV058))

### `BIO-136` — cosmetic_dermal_heavy_metal_toxicology (`PRIMARY`)
- **DON'T:** NEVER apply unregulated, privately imported, or "special-channel" skin-lightening creams twice daily without verified ingredient disclosure and heavy-metal screening.
- **WHEN:** When treating facial dark spots, aging blemishes, or sun damage using informal import creams marketed as inactivating pigment enzymes.
- **WHY:** Unregulated skin-lightening creams often achieve potent pigment-enzyme inactivation by incorporating toxic mercury compounds, which absorb steadily through facial skin and accumulate in the central and peripheral nervous systems to cause rapid neurotoxicity.
- **PROOF:** Chubbyemu ('A Woman Put Mercury Skin Cream On Her Face'): patient B.D. applied a friend-sourced imported skin-lightening cream to her face twice daily for blemishes and developed severe systemic mercury neurotoxicity with hand numbness, ataxia, slurred speech, and blurred vision. ([source](https://www.youtube.com/watch?v=E680urg4EiY))

### `BIO-138` — emergency_neurotoxicology_disposition (`PRIMARY`)
- **DON'T:** DO NOT discharge a patient with progressive hand weakness and nocturnal pins-and-needles paresthesias for a 2-week outpatient follow-up solely because acute vitals are not immediately life-threatening.
- **WHEN:** In the emergency department when a patient presents with new object-dropping weakness and intense nocturnal hand numbness without an exposure or cosmetic history having been obtained.
- **WHY:** Subacute mercury neurotoxicity accelerates rapidly once peripheral sensory-motor threshold is crossed; deferring evaluation to a routine 2-week specialist visit allows progression within 14 days from distal paresthesias to pan-neurological failure with dysarthria, blurred vision, and ataxia.
- **PROOF:** Chubbyemu ('A Woman Put Mercury Skin Cream On Her Face'): B.D. was sent home from the ER with hand weakness and nocturnal pins-and-needles for a 2-week outpatient follow-up because nothing looked immediately life-threatening, and returned 2 weeks later unable to drive, walk steadily, see clearly, or speak intelligibly. ([source](https://www.youtube.com/watch?v=E680urg4EiY))

### `BIO-139` — neuroimaging_limitations_in_toxic_encephalopathy (`PRIMARY`)
- **DON'T:** DO NOT rule out central nervous system toxic encephalopathy when a patient has pan-sensory and motor deficits (slurred speech, blurred vision, ataxia, neuropathy) just because a brain MRI is normal.
- **WHEN:** During emergency neurological workup of rapid 2-week progression from distal limb paresthesias to bulbar, visual, and cerebellar dysfunction.
- **WHY:** Toxic heavy-metal neuropathies such as mercury poisoning produce whole-body motor and sensory failure spanning peripheral nerves and central pathways without necessarily generating acute structural lesions visible on standard brain MRI, falsely reassuring clinicians if used to exclude CNS toxicity.
- **PROOF:** Chubbyemu ('A Woman Put Mercury Skin Cream On Her Face'): when B.D. returned to the ER with slurred speech, blurred vision, unsteady gait, and limb numbness indicating brain involvement, a brain MRI revealed nothing wrong despite severe ongoing mercury neurotoxicity. ([source](https://www.youtube.com/watch?v=E680urg4EiY))

### `BIO-142` — look_alike_sound_alike_dispensing (`PRIMARY`)
- **DON'T:** NEVER confuse or substitute sound-alike medications such as Lindane for Lidocaine during prescription filling.
- **WHEN:** When selecting and verifying medications with similar-sounding names (e.g., Lidocaine vs. Lindane) in a busy pharmacy.
- **WHY:** Lidocaine is used orally by patients for mouth yeast infections, whereas Lindane is a lice poison that must never be used orally; swapping the two because their names sound alike directly poisons the patient.
- **PROOF:** MattLaw ('When Pharmacy Gives Wrong Medication, Prescription, or Dosage (Simple Guide)'): cites sound-alike errors where Lidocaine (used in the mouth for oral yeast infections) is confused with Lindane (a lice poison never to be used orally), poisoning the patient. ([source](https://www.youtube.com/watch?v=weEusW_AZhI))

### `BIO-143` — compounding_dosage_calculation (`PRIMARY`)
- **DON'T:** NEVER dispense a compounded medication without verifying ingredient selection and dosage strength math independently.
- **WHEN:** When a pharmacy prepares a custom compounded medication from constituent ingredients and calculates final strength.
- **WHY:** A single unchecked arithmetic mistake or wrong ingredient during compounding can produce a formulation thousands of times stronger than ordered—such as a documented case compounded 3,000 times too strong—causing severe patient harm.
- **PROOF:** MattLaw ('When Pharmacy Gives Wrong Medication, Prescription, or Dosage (Simple Guide)'): describes a handled compounding malpractice case where a simple pharmacist math error made the medication 3,000 times too strong, causing serious problems for the client. ([source](https://www.youtube.com/watch?v=weEusW_AZhI))

### `BIO-146` — teratogen_pregnancy_contraindication (`PRIMARY`)
- **DON'T:** NEVER dispense or allow Isotretinoin use in a pregnant patient under any circumstances.
- **WHEN:** When filling or counseling on an Isotretinoin prescription for acne treatment.
- **WHY:** Isotretinoin is absolutely contraindicated during pregnancy because fetal exposure carries a direct risk of severe birth defects.
- **PROOF:** MattLaw ('When Pharmacy Gives Wrong Medication, Prescription, or Dosage (Simple Guide)'): cites Isotretinoin for acne as an absolute contraindication in pregnancy due to the risk of birth defects. ([source](https://www.youtube.com/watch?v=weEusW_AZhI))

### `BIO-147` — anticoagulant_aspirin_contraindication (`PRIMARY`)
- **DON'T:** NEVER combine or dispense aspirin concurrently for a patient who is taking Warfarin to thin their blood.
- **WHEN:** When reviewing concurrent medications or regimens for any patient taking Warfarin for blood thinning.
- **WHY:** Warfarin and aspirin are contraindicated together; failing to catch the combination exposes an anticoagulated patient to dangerous drug interaction harm.
- **PROOF:** MattLaw ('When Pharmacy Gives Wrong Medication, Prescription, or Dosage (Simple Guide)'): explicitly notes that a person taking Warfarin to thin the blood should never take aspirin. ([source](https://www.youtube.com/watch?v=weEusW_AZhI))

### `BIO-002` — biostatistics (`ENCYC`)
- **DON'T:** NEVER run multiple hypothesis tests across variable combinations or subgroups on a single dataset and report only the statistically significant results.
- **WHEN:** Analyzing an empirical dataset under conventional significance testing (e.g., alpha = 0.05) without adjusting for the total number of tests performed.
- **WHY:** Significance tests accept a baseline false-positive rate under chance alone (e.g., 5% of randomly chosen hypotheses reject the null); exhaustively searching a single dataset multiplies false-positive hits while selective reporting hides the denominator of failed tests, drastically understating true Type I error risk.
- **PROOF:** Data dredging (p-hacking) statistical analysis demonstrating that testing many random hypotheses on one dataset generates ~5% spurious significant findings by chance alone. ([source](https://en.wikipedia.org/wiki/Data_dredging))

### `BIO-003` — biostatistics (`ENCYC`)
- **DON'T:** NEVER compute statistical improbability or responder efficacy solely over subjects who passed a selection screen while omitting rejected subjects from the effective sample size.
- **WHEN:** Evaluating high-scoring individuals, responders, or subcohorts filtered out of a larger initial screening pool.
- **WHY:** Excluding rejected subjects artificially shrinks the effective sample denominator, making ordinary chance streaks from a large trial pool appear astronomically improbable and creating the false inference that selected subjects possess a special causal property.
- **PROOF:** Joseph Banks Rhine's parapsychology Zener-card ESP experiments, where claims of extraordinary statistical improbability failed to account for the hundreds of rejected subjects excluded from the effective sample size. ([source](https://en.wikipedia.org/wiki/Survivorship_bias))

### `BIO-011` — diagnostic_screening (`ENCYC`)
- **DON'T:** NEVER infer high positive predictive value from high test accuracy alone when screening a low-prevalence population.
- **WHEN:** Deploying a diagnostic test or classifier (even at 99% accuracy) across a large general population (e.g., 10,000+ individuals daily) where true positive prevalence is low.
- **WHY:** Under Bayes' theorem (the false positive / accuracy paradox), a small false-positive rate multiplied by a large disease-free majority generates more absolute false positives than true positives from the tiny affected minority, collapsing classifier precision.
- **PROOF:** False positive paradox example of a 99% accurate classifier scanning 10,000 random people per day, producing more false positives than true positives when true prevalence is rare. ([source](https://en.wikipedia.org/wiki/Base_rate_fallacy))

### `BIO-012` — epidemiology (`ENCYC`)
- **DON'T:** NEVER evaluate the life-extending benefit of an early-detection screening test by comparing post-diagnosis survival duration of screen-detected patients against symptom-diagnosed patients.
- **WHEN:** Assessing screening programs or new diagnostic criteria that detect a disease earlier in its course than traditional clinical presentation.
- **WHY:** Effective screening introduces lead time by starting the post-diagnosis survival clock earlier; even if the patient dies on the exact same date with zero true extension of life, earlier diagnosis mechanically inflates measured post-diagnosis survival time.
- **PROOF:** Clinical epidemiology screening evaluations demonstrating artificial lengthening of post-diagnosis survival statistics solely from advancing the time of diagnosis (lead time). ([source](https://en.wikipedia.org/wiki/Lead_time_bias))

### `BIO-014` — forensic_genetics (`ENCYC`)
- **DON'T:** NEVER equate a test's random-match or false-positive probability with the posterior probability of innocence or non-liability without conditioning on the population base rate.
- **WHEN:** Presenting statistical match probabilities (such as DNA test results) as evidence of guilt or liability in legal proceedings.
- **WHY:** Base rate neglect (extension neglect) breaks Bayes' theorem by conflating P(evidence | innocent) with P(innocent | evidence), ignoring general prevalence in favor of case-specific match statistics and producing invalid imputations of guilt or liability.
- **PROOF:** William C. Thompson and Edward Schumann (1987) analysis of the prosecutor's fallacy and defense attorney's fallacy in DNA statistical evidence in court proceedings. ([source](https://en.wikipedia.org/wiki/Base_rate_fallacy))

## Tier A — Empirical Failure Modes & Postmortems (35)

### `BIO-030` — clinical_trial_design (`PRIMARY`)
- **DON'T:** DO NOT lock a multi-year Phase 3 interventional trial into a rigid protocol without pre-planned adaptive governance to revise comparator or design assumptions when clinical science shifts.
- **WHEN:** Multi-year Phase 3 prevention trials (such as Magnesium Sulfate prophylaxis in Post-ERCP Pancreatitis) conducted in therapeutic areas where standard-of-care or scientific consensus evolves faster than trial accrual and follow-up.
- **WHY:** Static Phase 3 designs assume stable background science across the entire enrollment window; when clinical evidence or guidelines advance mid-trial, the fixed comparator, eligibility criteria, or intervention protocol becomes scientifically non-compliant, forcing termination before efficacy can be resolved and stranding accrued patient-years.
- **PROOF:** University Medicine Greifswald terminated the Phase 3 MagPEP trial evaluating Magnesium Sulfate for Post-ERCP Pancreatitis (NCT03749590) because its design fell out of compliance with the current state of science. ([source](https://clinicaltrials.gov/study/NCT03749590))

### `BIO-031` — clinical_trial_operations (`PRIMARY`)
- **DON'T:** DO NOT initiate an investigator-initiated Phase 3 clinical trial anchored to a single Principal Investigator without a pre-committed institutional co-PI or succession handoff.
- **WHEN:** Single-sponsor, investigator-initiated Phase 3 procedural trials hosted at an institution where regulatory and operational ownership rests on one clinician.
- **WHY:** When the sole Principal Investigator departs the institution and no colleague has prior commitment or incentive to assume sponsorship and execution, subject accrual drops to zero and the trial stalls indefinitely until forced termination.
- **PROOF:** NCT03983941 (IPACK vs. Popliteal Sciatic Nerve Block in ACL Reconstruction, sponsored by Sujana Dontukurthy) was terminated after the PI left the institution, no subjects were enrolled since 2019, and no other PI was interested in taking it over. ([source](https://clinicaltrials.gov/study/NCT03983941))

### `BIO-033` — digital_health_trials (`PRIMARY`)
- **DON'T:** DO NOT hinge a passive digital-monitoring implementation trial's evaluability on active, sustained patient survey completion without a non-survey primary capture mechanism.
- **WHEN:** Phase 3 / implementation studies deploying passive digital vital-sign monitoring to reduce sleep interruption and improve patient engagement and recovery.
- **WHY:** Even when physiological sensing is automated via digital vital-sign monitoring, tying trial outcomes to active patient survey compliance reintroduces an unassisted human-engagement bottleneck; poor patient engagement with survey completion, compounded by slow accrual, starves the study of evaluable outcomes and forces early termination.
- **PROOF:** M.D. Anderson Cancer Center terminated Phase II of the PROSPER project evaluating digital vital sign monitoring to decrease sleep interruption and enhance recovery (NCT05456360) due to poor accrual and poor patient engagement with survey completion. ([source](https://clinicaltrials.gov/study/NCT05456360))

### `BIO-035` — health_services_trials (`PRIMARY`)
- **DON'T:** DO NOT rely on treating clinicians as the sole manual gatekeeper to offer supportive-care or care-navigation trials to eligible patients at the point of care.
- **WHEN:** Multi-cancer Phase 3 health-services and supportive-care trials (such as nurse-navigator interventions across lung, breast, colorectal, and prostate cancer) where high-volume eligible populations exist in routine oncology clinics.
- **WHY:** Making point-of-care clinicians responsible for manually introducing the study creates a single-point human bottleneck; when clinicians fail to offer the trial to eligible patients, the recruitment funnel collapses to zero despite abundant eligible disease prevalence.
- **PROOF:** The University of Wisconsin, Madison terminated its Phase 3 trial on the Effect of Cancer Nurse Navigators on Patient Outcomes across lung, breast, colorectal, and prostate cancers (NCT01902823) because clinicians were not offering the study to eligible potential subjects. ([source](https://clinicaltrials.gov/study/NCT01902823))

### `BIO-037` — patient_recruitment (`PRIMARY`)
- **DON'T:** DO NOT project Phase 3 acute medical-therapy enrollment from historical patient volumes without deducting future adoption of competing surgical interventions that directly resolve the target pathology.
- **WHEN:** Phase 3 comparative-effectiveness drug trials in acute neurotrauma (e.g., hyperosmolar agents for elevated intracranial pressure) where surgical decompression is an active alternative treatment modality.
- **WHY:** Rising clinical adoption of an upstream surgical procedure (craniectomy) directly treats or bypasses the physiological state targeted by the medical arms, cannibalizing the eligible patient pool mid-trial and collapsing recruitment below protocol power requirements.
- **PROOF:** The University of Cincinnati terminated its Phase 3 trial comparing Hypertonic Saline vs. Mannitol for Elevated Intracranial Pressure in Traumatic Brain Injury (NCT01111682) in part because more frequent use of craniectomy reduced the pool of potential subjects. ([source](https://clinicaltrials.gov/study/NCT01111682))

### `BIO-038` — patient_recruitment (`PRIMARY`)
- **DON'T:** DO NOT extrapolate multi-year Phase 3 trauma or acute-injury sample sizes from static historical incidence rates when background injury epidemiology is declining.
- **WHEN:** Multi-year Phase 3 acute-care trials in injury-driven conditions (such as Traumatic Brain Injury and elevated intracranial pressure) reliant on steady incident trauma presentations.
- **WHY:** A secular drop in head-injury incidence permanently contracts the top of the screening funnel before site-level recruitment efforts even operate; when paired with shifting procedural care, site accrual slows below the threshold needed to complete the study.
- **PROOF:** The University of Cincinnati's Phase 3 Hypertonic Saline vs. Mannitol trial in Traumatic Brain Injury (NCT01111682) was terminated early because a significant reduction in head injuries, alongside increased craniectomy use, shrank available subjects below accrual needs. ([source](https://clinicaltrials.gov/study/NCT01111682))

### `BIO-039` — portfolio_strategy (`PRIMARY`)
- **DON'T:** DO NOT run concurrent, un-gated Phase 3 trials for the same drug across closely adjacent sub-indications without staging enrollment behind the lead sister study's primary endpoint readout.
- **WHEN:** Late-stage Phase 3 indication-expansion programs (such as testing ustekinumab in nonradiographic axial spondyloarthritis concurrently with a related axial spondyloarthritis study) where the molecule's safety profile is already established.
- **WHY:** Because parallel sibling studies test the same drug mechanism across linked pathophysiology, missing key efficacy endpoints in one study immediately invalidates the therapeutic thesis across the entire cluster—triggering sponsor termination of the parallel Phase 3 trial regardless of clean safety, stranding simultaneous Phase 3 capital and patient exposure.
- **PROOF:** Janssen Research & Development, LLC terminated its Phase 3 study of Ustekinumab in Active Nonradiographic Axial Spondyloarthritis (NCT02407223) because ustekinumab failed to achieve key endpoints in a related study, even though its safety profile remained consistent with past ustekinumab studies. ([source](https://clinicaltrials.gov/study/NCT02407223))

### `BIO-047` — preclinical_ori_misconduct_screening (`PRIMARY`)
- **DON'T:** NEVER incorporate single-lab preclinical neuroprotection or drug-repurposing claims into target validation pipelines without screening authors against US ORI misconduct findings and PubPeer image-error flags.
- **WHEN:** When evaluating repurposed kinase inhibitors or mechanistic autophagy assays (such as sunitinib in HIV-1 Tat neurodegeneration models) from legacy literature.
- **WHY:** Image-level defects in western blots or microscopy panels can survive peer review for years before surfacing via PubPeer or federal ORI misconduct findings (2023-09355), collapsing the evidentiary basis for the purported autophagy and neuroprotection mechanism.
- **PROOF:** Retracted Paper 'The anticancer drug sunitinib promotes autophagyand protects from neurotoxicity in an HIV-1 Tat model of neurodegeneration' (Journal of NeuroVirology, 2017-01-19 -> Retracted 2023-10-09) following Error in Image, PubPeer thread (CF5C57C50D5733A52129666CFC687D), and US ORI misconduct finding for Johnny H He (Federal Register 2023-09355). ([source](https://doi.org/10.1007/s13365-016-0502-z))

### `BIO-048` — erratum_to_retraction_escalation (`PRIMARY`)
- **DON'T:** DO NOT treat an initial publisher correction or erratum on an image-error paper as a permanent integrity clearance when an author is tied to a federal research misconduct finding.
- **WHEN:** During post-publication literature auditing or citation verification of biomedical articles carrying prior correction notices alongside image-integrity flags.
- **WHY:** Journals often issue an interim correction first and only escalate the action ('Updated to Retraction') years later once institutional or ORI misconduct findings establish that the underlying image errors invalidate the published conclusions.
- **PROOF:** 'The anticancer drug sunitinib promotes autophagyand protects from neurotoxicity in an HIV-1 Tat model of neurodegeneration' (Journal of NeuroVirology, published 2017-01-19, retracted 2023-10-09; Exact Retraction Reasons: Error in Image; Updated to Retraction; Federal Register ORI finding 2023-09355). ([source](https://doi.org/10.1007/s13365-016-0502-z))

### `BIO-049` — clinical_ml_patient_consent_governance (`PRIMARY`)
- **DON'T:** NEVER train, validate, or publish a multimodal clinical prediction model on human neurodevelopmental datasets without verified patient informed consent and explicit third-party data-custodian approval.
- **WHEN:** When fusing multimodal clinical, behavioral, or neuroimaging records to build early-prediction ML frameworks for conditions such as Autism Spectrum Disorder.
- **WHY:** Even when a multimodal fusion architecture passes technical peer review, absent or withdrawn patient informed consent and missing third-party data-owner authorization invalidate ethical and legal data provenance, forcing post-publication retraction of the model and results.
- **PROOF:** Retracted Paper 'Multimodal Data Fusion Framework for Early Prediction of Autism Spectrum Disorder' (Human Behavior and Emerging Technologies, 2025-02-19 -> Retracted 2026-08-02; reasons: Concerns/Issues about Data; Informed/Patient Consent - None/Withdrawn; Lack of Approval from Third Party). ([source](https://doi.org/10.1155/HBE2/1496105))

### `BIO-050` — experimental_therapy_case_report_removal (`PRIMARY`)
- **DON'T:** NEVER publish an experimental cell-therapy clinical case report involving a cognitively impaired patient without verifiable patient/surrogate informed consent and third-party clinical approval, nor ignore editorial integrity inquiries.
- **WHEN:** When reporting clinical improvement from investigational interventions such as intravenous mesenchymal stem cell transplantation in severe Alzheimer's disease patients.
- **WHY:** Publishing sensitive clinical claims in vulnerable dementia patients without valid consent and third-party institutional approval—compounded by author unresponsiveness during investigation—triggers not merely a retraction notice, but complete article removal ('Removed') from the literature.
- **PROOF:** Retracted and Removed Paper 'A Severe Alzheimer’s Disease Patient Improved by Intravenous Mesenchymal Stem Cell Transplant' (Case Reports in Neurological Medicine, 2024-07-14 -> Retracted 2026-07-16; reasons: Author Unresponsive; Informed/Patient Consent - None/Withdrawn; Lack of Approval from Third Party; Removed). ([source](https://doi.org/10.1155/2024/8353492))

### `BIO-051` — veterinary_clinical_case_iacuc_compliance (`PRIMARY`)
- **DON'T:** DO NOT assume single-animal veterinary or primate therapeutic case reports are exempt from formal IACUC or institutional animal-welfare approval and compliance documentation.
- **WHEN:** When publishing single-patient clinical treatment outcomes (such as brain abscess management in Macaca fuscata) in laboratory-animal or veterinary journals.
- **WHY:** Publishers require verifiable IACUC or institutional animal ethics compliance even for individual therapeutic case reports; failing to produce compliance documentation during a publisher investigation—especially alongside author unresponsiveness—causes mandatory retraction.
- **PROOF:** Retracted Paper 'Case report on successful treatment for brain abscess in a Japanese monkey (Macaca fuscata)' (Laboratory Animal Research, 2023-06-09 -> Retracted 2026-01-29; reasons: Author Unresponsive; Investigation by Journal/Publisher; Lack of IRB/IACUC Approval and/or Compliance). ([source](https://doi.org/10.1186/S42826-023-00165-4))

### `BIO-052` — meta_analysis_retracted_citation_contamination (`PRIMARY`)
- **DON'T:** NEVER pool or synthesize primary clinical trial data in a systematic review or meta-analysis without screening every included trial and citation against retraction databases before final pooling.
- **WHEN:** When conducting comparative clinical efficacy and safety meta-analyses of obstetric or pharmacological regimens (such as nifedipine plus sildenafil citrate vs nifedipine in threatened preterm labor).
- **WHY:** Incorporating or citing retracted primary studies ('Cites Retracted Work') injects invalidated patient and outcome data directly into the pooled effect estimate, rendering the secondary meta-analysis conclusions unreliable and forcing retraction of the synthesis itself.
- **PROOF:** Retracted Paper 'Efficient administration of a combination of nifedipine and sildenafil citrate versus only nifedipine on clinical outcomes in women with threatened preterm labor: a systematic review and meta-analysis' (BMC Pediatrics, 2024-02-10 -> Retracted 2026-02-07; reasons: Cites Retracted Work; Unreliable Results and/or Conclusions). ([source](https://doi.org/10.1186/S12887-024-04588-3))

### `BIO-053` — thesis_to_journal_governance (`PRIMARY`)
- **DON'T:** DO NOT repurpose datasets from a graduate dissertation or thesis into a standalone journal manuscript without explicit institutional authorization, verified IRB/IACUC compliance, and written agreement from all thesis contributors.
- **WHEN:** When converting academic thesis measurements (such as physiological-stage hematobiochemical and echocardiographic data in dromedary camels) into peer-reviewed veterinary or biomedical articles.
- **WHY:** Extracting thesis data without contributor sign-off and institutional clearance triggers post-publication authorship objections and parallel institutional and journal investigations, while missing IACUC and institutional approval independently mandates retraction.
- **PROOF:** Retracted Paper 'Physiological stage dependent hematobiochemical and echocardiographic changes in dromedary camels' (BMC Veterinary Research, 2025-07-07 -> Retracted 2026-03-27; reasons: Taken from Dissertation/Thesis; Objections by Author(s); Concerns/Issues about Authorship/Affiliation; Lack of Approval from Company/Institution; Lack of IRB/IACUC Approval and/or Compliance). ([source](https://doi.org/10.1186/S12917-025-04897-4))

### `BIO-054` — decadal_retroactive_irb_iacuc_retraction (`PRIMARY`)
- **DON'T:** NEVER treat legacy stem-cell signaling papers as permanently ethics-cleared, and never publish tissue-derived stem cell or fibrosis studies without archivable IRB/IACUC approval records.
- **WHEN:** When authoring or citing cellular therapy and signaling pathway studies (such as adipose tissue-derived stem cells in hypertrophic scar fibrosis via p38/MAPK), even a decade after initial publication.
- **WHY:** Absence of verifiable IRB/IACUC approval or compliance carries no statute of limitations in biomedical publishing; missing ethics documentation surfaces in retrospective audits and triggers full retraction nearly ten years after publication.
- **PROOF:** Retracted Paper 'Adipose tissue-derived stem cells suppress hypertrophic scar fibrosis via the p38/MAPK signaling pathway' (Stem Cell Research & Therapy, published 2016-08-02 -> Retracted 2026-03-30, nearly 10 years later; sole exact retraction reason: Lack of IRB/IACUC Approval and/or Compliance). ([source](https://doi.org/10.1186/S13287-016-0356-6))

### `BIO-055` — cross_language_duplicate_translation (`PRIMARY`)
- **DON'T:** NEVER translate and submit a previously published non-English clinical cohort study as an original English-language manuscript without explicit secondary-publication disclosure, cross-citation, and permission from both journals.
- **WHEN:** When submitting surgical outcome and risk-factor cohort studies (such as liver transplants with retrograde reperfusion and early postoperative liver recovery) to international English-language journals.
- **WHY:** Undisclosed cross-language translation ('Taken via Translation') creates a hidden duplicate of an existing clinical cohort in indexed literature, double-counting patients in future evidence syntheses and triggering mandatory retraction for article duplication upon publisher investigation.
- **PROOF:** Retracted Paper 'Effect of liver transplants with retrograde reperfusion on early postoperative recovery of liver function and its risk factors' (BMC Surgery, 2024-06-01 -> Retracted 2026-04-15; reasons: Duplication of/in Article; Euphemisms for Duplication; Investigation by Journal/Publisher; Taken via Translation). ([source](https://doi.org/10.1186/S12893-024-02467-3))

### `BIO-056` — conference_abstract_evidence_synthesis (`PRIMARY`)
- **DON'T:** DO NOT ingest or cite published conference-supplement abstracts into clinical systematic reviews or meta-analyses without verifying live conference presentation.
- **WHEN:** When extracting grey literature or epidemiology baselines from journal conference-proceeding supplements (e.g., numbered poster abstracts like PP01.04).
- **WHY:** Journals routinely typeset and assign DOIs to conference-supplement abstracts prior to the meeting, then immediately retract and remove records that were never presented, severing DOI provenance and polluting meta-analyses with unvetted, withdrawn estimates.
- **PROOF:** "PP01.04: Lung Cancer Risk Factors in Singapore: A Systematic Review and Meta-analysis With Comparative Insights From Across Asia" in Journal of Thoracic Oncology was published and retracted on the same day (1/15/2026 -> 1/15/2026) with reasons "Not Presented at Conference;Removed;". ([source](https://doi.org/10.1016/J.JTHO.2025.12.022))

### `BIO-057` — preclinical_third_party_paper_mill (`PRIMARY`)
- **DON'T:** NEVER advance preclinical drug-discovery leads based on combined molecular-docking and in vivo/in vitro manuscripts that show signs of third-party manuscript outsourcing.
- **WHEN:** When evaluating novel small-molecule candidates (such as thiadiazole Schiff bases) claiming multi-assay efficacy from docking plus cellular/animal oncology models.
- **WHY:** Third-party involvement in preclinical pharmacology manuscripts frequently pairs unvalidated computational docking with plagiarized or duplicated biological images, causing publisher investigations and PubPeer audits to invalidate the entire therapeutic and hepatoprotective mechanism.
- **PROOF:** "Molecular docking and in vivo / in vitro studies of a novel thiadiazole Schiff base as a hepatoprotective drug against angiogenesis induced by breast cancer" (RSC Advances, 12/10/2024 -> Retracted 5/28/2026) retracted for "Concerns/Issues about Third Party Involvement", "Plagiarism of Image", "Duplication of/in Image", and "Unreliable Results and/or Conclusions" (PubPeer: 17CEE307A97A95264BC0194E151DAD). ([source](https://doi.org/10.1039/D4RA06398H))

### `BIO-058` — pharmacology_image_forensics (`PRIMARY`)
- **DON'T:** DO NOT treat editorial euphemisms for image overlap or reuse in oncology pharmacology notices as minor formatting flaws rather than fatal evidence invalidation.
- **WHEN:** When screening in vitro or in vivo cancer angiogenesis and hepatoprotection literature that carries PubPeer flags or softened duplication/plagiarism language.
- **WHY:** Euphemisms for duplication and plagiarism mask cross-study image plagiarism and intra-paper image duplication in experimental figures; once investigated by the journal, those figure defects render all downstream biological conclusions unreliable and trigger full retraction.
- **PROOF:** "Molecular docking and in vivo / in vitro studies of a novel thiadiazole Schiff base as a hepatoprotective drug against angiogenesis induced by breast cancer" (RSC Advances, retracted 5/28/2026) explicitly lists "Euphemisms for Duplication;Euphemisms for Plagiarism;Duplication of/in Image;Plagiarism of Image;Unreliable Results and/or Conclusions;". ([source](https://doi.org/10.1039/D4RA06398H))

### `BIO-059` — biomaterial_scaffold_prior_notice_escalation (`PRIMARY`)
- **DON'T:** DO NOT cite or translate composite nanoparticle-hydrogel wound-healing studies carrying prior editorial notices on the assumption that an un-retracted notice is resolved.
- **WHEN:** When reviewing biomaterials, tissue-engineering scaffolds, or nanoparticle-embedded hydrogels (e.g., lignin-agarose, silk fibroin, zinc chromite) that have an open or prior publisher notice.
- **WHY:** Third-party post-publication investigations (e.g., via PubPeer) into image duplication and data integrity frequently take years to conclude, causing initial prior notices to be upgraded to full retraction nearly five years after initial publication.
- **PROOF:** "Investigation of the biological activity, mechanical properties and wound healing application of a novel scaffold based on lignin–agarose hydrogel and silk fibroin embedded zinc chromite nanoparticles" (RSC Advances, published 5/18/2021 -> retracted 2/11/2026) cites "Upgrade/Update of Prior Notice(s)", "Investigation by Third Party", "Concerns/Issues about Data", and "Duplication of/in Image" (PubPeer: B46E684732C73AD0C5BBFBC2EA234C). ([source](https://doi.org/10.1039/D1RA01300A))

### `BIO-060` — author_objection_data_integrity (`PRIMARY`)
- **DON'T:** NEVER treat formal author objections to a retraction notice as evidence that duplicated biological images or disputed scaffold-assay data are scientifically valid.
- **WHEN:** When auditing contested surgical/rehabilitation biomaterials papers where authors dispute third-party PubPeer findings of data issues or image duplication.
- **WHY:** Even when authors formally object to editorial action, third-party forensic confirmation of image duplication and underlying data anomalies independently establishes that the reported biological activity and wound-healing conclusions are unreliable, resulting in retraction.
- **PROOF:** "Investigation of the biological activity, mechanical properties and wound healing application of a novel scaffold based on lignin–agarose hydrogel and silk fibroin embedded zinc chromite nanoparticles" (RSC Advances, retracted 2/11/2026) was retracted despite "Objections by Author(s)" due to "Concerns/Issues about Data;Duplication of/in Image;Investigation by Third Party;Unreliable Results and/or Conclusions;". ([source](https://doi.org/10.1039/D1RA01300A))

### `BIO-061` — clinical_ai_compromised_peer_review (`PRIMARY`)
- **DON'T:** DO NOT adopt deep-learning drug-recommendation models published in non-clinical computing journals without independently auditing their citations and review provenance.
- **WHEN:** When sourcing ML-based clinical decision support or drug-optimization algorithms from general computer-science or soft-computing venues outside specialist pharmacology/medical journals.
- **WHY:** Compromised peer review and defective referencing/attributions in non-clinical computing venues allow unvetted drug-recommendation models to remain indexed for years before publisher investigations expose unreliable conclusions and retract the work.
- **PROOF:** "Drug-based recommendation system based on deep learning approach for data optimization" (Soft Computing, 7/12/2023 -> Retracted 1/20/2026) was retracted for "Compromised Peer Review;Concerns/Issues about Peer Review;Concerns/Issues about Referencing/Attributions;Investigation by Journal/Publisher;Unreliable Results and/or Conclusions;". ([source](https://doi.org/10.1007/s00500-023-08742-4))

### `BIO-128` — emergency_toxicology_triage (`PRIMARY`)
- **DON'T:** DO NOT wait until after sedating or intubating a severely poisoned patient to establish advance directives and goals of care.
- **WHEN:** Upon emergency department admission of an alert, panicked patient with confirmed acute herbicide ingestion requiring imminent sedation and physiological control.
- **WHY:** Severe systemic herbicide toxicity forces clinicians to sedate the patient and assume full respiratory and physiological control immediately, meaning the initial admission window may be the patient's final opportunity to express directives while conscious.
- **PROOF:** Chubbyemu ('A Farmer Mistakenly Drank His Own Herbicide'): once a rapid urine chemical test confirmed herbicide ingestion in farmer GW, the ER team immediately asked for advance directives before sedating him to take control of his body in case it was the last time he was conscious. ([source](https://www.youtube.com/watch?v=0VtUGoGZtI8))

### `BIO-130` — pediatric_nutritional_deficiency_management (`PRIMARY`)
- **DON'T:** DO NOT treat severe macrocytic anemia and vitamin B12 deficiency from a texture-restricted diet with a single course of injections and generic dietary advice without structured follow-up.
- **WHEN:** When managing an adolescent or patient whose diet consists exclusively of B12-devoid processed carbohydrates (fries, chips, white bread) due to sensory texture preference.
- **WHY:** Deeply ingrained texture aversions prevent patients from adopting B12-containing foods (eggs, beef, yogurt, fortified cereals) on verbal advice alone; once initial injection stores deplete, unmonitored deficiency progresses to irreversible optic nerve fiber loss and bilateral hearing loss.
- **PROOF:** Chubbyemu ('A Boy Ate Only Chips And French Fries For 10 Years'): 14-year-old DA received B12 injections and advice to diversify his diet after macrocytic anemia diagnosis, continued eating only french fries, potato chips, and white bread, and returned at age 17 legally blind (20/200) with severe hearing loss. ([source](https://www.youtube.com/watch?v=VINtwoyaF_8))

### `BIO-137` — heavy_metal_prodromal_symptom_recognition (`PRIMARY`)
- **DON'T:** DO NOT continue twice-daily application of a topical skin cream after experiencing unexplained vomiting and diarrhea accompanied by a piercing metallic taste and tongue burning.
- **WHEN:** When a user of chronic facial skin-lightening products develops sudden bidirectional GI distress paired with transient, painless metallic taste and oral burning.
- **WHY:** Acute GI emptying paired with metallic taste and tongue burning is a classic prodromal sign of systemic heavy-metal absorption; because these mucocutaneous warnings come and go without persistent pain, continued topical application drives cumulative dosing into severe peripheral and central neuropathy.
- **PROOF:** Chubbyemu ('A Woman Put Mercury Skin Cream On Her Face'): B.D. suddenly emptied her stomach from both ends with a piercing metallic taste and tongue burning, dismissed it because it was painless and intermittent, kept applying the cream twice daily, and progressed to dropping her phone and severe neuropathy. ([source](https://www.youtube.com/watch?v=E680urg4EiY))

### `BIO-140` — medication_error_evidence_preservation (`PRIMARY`)
- **DON'T:** DO NOT return a misfilled medication, its packaging, bag, or receipt to the pharmacy under any circumstance.
- **WHEN:** When a patient suspects a pharmacy dispensed the wrong drug, prescription, or dosage.
- **WHY:** Handing back the misfilled medication, packaging, bag, or receipt destroys the physical proof of what the pharmacy actually dispensed, leaving the patient unable to substantiate the error to doctors or in a malpractice case.
- **PROOF:** MattLaw ('When Pharmacy Gives Wrong Medication, Prescription, or Dosage (Simple Guide)'): warns patients never to give back misfilled medication under any circumstance and to save the unused medication, packaging, bag, and receipt. ([source](https://www.youtube.com/watch?v=weEusW_AZhI))

### `BIO-144` — high_volume_pharmacy_workflow (`PRIMARY`)
- **DON'T:** DO NOT push prescription verification toward 50-fills-per-hour quotas while understaffed and fielding constant phone calls.
- **WHEN:** When corporate quotas or understaffing force pharmacists to fill thousands of prescriptions per day amid customer lines and phone interruptions.
- **WHY:** Overloaded volume, too many phone calls, distractions, and insufficient support staff to double-check work strip away concentration and secondary verification, causing preventable wrong-drug, wrong-dosage, and compounding errors.
- **PROOF:** MattLaw ('When Pharmacy Gives Wrong Medication, Prescription, or Dosage (Simple Guide)'): reports pharmacists identifying phone calls, overloaded days, long customer lines, lack of support staff to double-check, and 50 Rx/hour quotas as primary drivers of deadly mistakes. ([source](https://www.youtube.com/watch?v=weEusW_AZhI))

### `BIO-145` — multi_prescriber_contraindication_check (`PRIMARY`)
- **DON'T:** DO NOT dispense multiple prescriptions together without checking for drug-drug contraindications across all of a patient's doctors.
- **WHEN:** When a patient sees multiple physicians simultaneously and each doctor prescribes without knowing what the others ordered.
- **WHY:** Prescribers operating in silos write incompatible medications that should not be taken at the same time; if the pharmacist fails to catch the interaction and call the doctors or warn the patient, the combined drugs cause patient harm.
- **PROOF:** MattLaw ('When Pharmacy Gives Wrong Medication, Prescription, or Dosage (Simple Guide)'): explains contraindicated errors occur when patients see multiple doctors unaware of each other's prescriptions and the pharmacist fails to catch the interaction and call the doctors. ([source](https://www.youtube.com/watch?v=weEusW_AZhI))

### `BIO-148` — dispensing_expiration_control (`PRIMARY`)
- **DON'T:** DO NOT dispense medications beyond their expiration date during prescription fulfillment.
- **WHEN:** When selecting stock bottles or containers to fulfill a patient's prescription.
- **WHY:** Dispensing expired medications delivers degraded or sub-potent therapy, leaving the patient under-medicated for the condition being treated.
- **PROOF:** MattLaw ('When Pharmacy Gives Wrong Medication, Prescription, or Dosage (Simple Guide)'): notes pharmacies sometimes dispense medications beyond their expiration date, causing patients to be under-medicated. ([source](https://www.youtube.com/watch?v=weEusW_AZhI))

### `BIO-149` — generic_substitution_disclosure (`PRIMARY`)
- **DON'T:** DO NOT substitute a generic drug for a brand-name prescription without informing the patient.
- **WHEN:** When filling a brand-name prescription with a generic version at the pharmacy counter.
- **WHY:** Uninformed generic substitution bypasses patient awareness and physician confirmation, which in certain cases can result in patient injury if the substitution is not clinically safe for that individual.
- **PROOF:** MattLaw ('When Pharmacy Gives Wrong Medication, Prescription, or Dosage (Simple Guide)'): warns that substituting generic drugs without informing the patient can cause injury in some cases and advises confirming safety with the doctor. ([source](https://www.youtube.com/watch?v=weEusW_AZhI))

### `BIO-150` — point_of_sale_patient_counseling (`PRIMARY`)
- **DON'T:** DO NOT release a prescription without stopping to ask the patient what the doctor said it is for and how to take it.
- **WHEN:** At prescription pickup when a pharmacist hands medication to a patient, especially in busy high-volume settings.
- **WHY:** Skipping the counseling questions prevents comparing the patient's expected indication and directions against the dispensed drug label, missing the pharmacist's best final opportunity to catch their own wrong-drug or wrong-dose error before ingestion.
- **PROOF:** MattLaw ('When Pharmacy Gives Wrong Medication, Prescription, or Dosage (Simple Guide)'): details that asking what the physician said the drug is for and how to take it lets the pharmacist compare against the label and catch mismatches before the patient takes the drug. ([source](https://www.youtube.com/watch?v=weEusW_AZhI))

### `BIO-029` — clinical_research_publishing (`ENCYC`)
- **DON'T:** NEVER filter scientific publication or evidence synthesis toward statistically significant findings while excluding comparable-quality null studies.
- **WHEN:** Making editorial, submission, or literature-review decisions across completed clinical or experimental studies of similar design and execution quality.
- **WHY:** Significant findings are three times more likely to be published than null results of equal quality; excluding null studies skews the published evidence base toward positive effects and creates systemic pressure on researchers to engage in data dredging to secure publishable significance.
- **PROOF:** Metascience studies of publication bias showing papers with statistically significant results are 3x more likely to be published than null-result papers of similar quality. ([source](https://en.wikipedia.org/wiki/Publication_bias))

### `BIO-032` — clinical_trials (`ENCYC`)
- **DON'T:** NEVER substitute a correlated biomarker for a true clinical endpoint on the assumption that statistical correlation guarantees treatment surrogacy.
- **WHEN:** Designing or evaluating clinical trials where the primary clinical endpoint (such as death) is rare, delayed, or undesired, and markers like qEEG, MRI, PET, cognitive scores, or biochemical assays are used instead.
- **WHY:** A correlate does not make a surrogate: correlation between a biomarker and a clinical outcome does not guarantee a causal or treatment-invariant link, so an intervention can move the surrogate marker without delivering—or while failing—the true clinical benefit.
- **PROOF:** NIH clinical trial methodology definition and FDA regulatory warning that outcomes correlated with true clinical endpoints frequently fail as valid surrogate replacements. ([source](https://en.wikipedia.org/wiki/Surrogate_endpoint))

### `BIO-034` — epidemiology (`ENCYC`)
- **DON'T:** NEVER evaluate longitudinal performance or survival across a cohort using only surviving entities while excluding entities that failed or exited prior to analysis.
- **WHEN:** Measuring historical performance, outcomes, or success rates across multi-period cohorts subject to attrition or failure.
- **WHY:** Concentrating solely on entities that survived selection truncates the failure tail from the dataset, producing overly optimistic performance estimates and falsely attributing coincidental survival to a special causal property.
- **PROOF:** Survivorship bias analyses demonstrating systematically inflated performance estimates when defunct or failed entities are omitted from historical datasets. ([source](https://en.wikipedia.org/wiki/Survivorship_bias))

### `BIO-036` — infection_control (`ENCYC`)
- **DON'T:** NEVER move from performing autopsies or treating prior patients to examining or delivering subsequent patients—especially pregnant women—without disinfecting hands with an antiseptic solution.
- **WHEN:** Clinical and maternity ward workflows where physicians transition sequentially between autopsies, infected cases, and obstetric or general patient exams.
- **WHY:** Unwashed hands physically transfer infectious contaminants ('cadaverous particles') from cadavers or prior patients into vulnerable patients, driving severe nosocomial childbed fever outbreaks and an order-of-magnitude increase in maternal mortality.
- **PROOF:** Ignaz Semmelweis's 1847 university maternity ward intervention, where mandatory chlorine hand disinfection after autopsies and between patients reduced childbed fever mortality ten-fold. ([source](https://en.wikipedia.org/wiki/Semmelweis_reflex))

## Tier B — Behavioral, Cognitive & Social Mechanics (9)

### `BIO-040` — circadian_oncology_epidemiology (`PRIMARY`)
- **DON'T:** Do not treat chronic nighttime shift work or habitual short sleep ("sleep when you're dead") as benign to cancer risk or longevity.
- **WHEN:** Working chronic nighttime shifts or adopting sustained short-sleep schedules over time.
- **WHY:** Disrupting endogenous sleep-wake circadian rhythms impairs anticancer immune surveillance and raises risks for bowel, prostate, and breast cancer as well as all-cause mortality.
- **PROOF:** Matthew Walker ("Sleep Is Your Superpower" TED talk) cites the World Health Organization classification of any nighttime shift work as a probable carcinogen and epidemiological studies across millions showing shorter sleep predicts all-cause mortality. ([source](https://www.youtube.com/watch?v=5MuIMqhT8DM))

### `BIO-043` — sleep_immunology_nk_cells (`PRIMARY`)
- **DON'T:** Do not restrict sleep to 4 hours even for a single night under the assumption that short-term sleep loss leaves immune surveillance intact.
- **WHEN:** Curtailing sleep duration to 4 hours for even one night.
- **WHY:** A single 4-hour night triggers a 70% reduction in natural killer (NK) cell activity—the immune agents responsible for identifying and destroying cancerous tumor masses—producing an acute state of immune deficiency.
- **PROOF:** Matthew Walker ("Sleep Is Your Superpower" TED talk) cites a single-night 4-hour sleep-restriction experiment showing a 70% drop in natural killer cell activity, alongside links to bowel, prostate, and breast cancers. ([source](https://www.youtube.com/watch?v=5MuIMqhT8DM))

### `BIO-044` — sleep_neuroscience_memory_encoding (`PRIMARY`)
- **DON'T:** Do not pull an all-nighter or skip a night of sleep before attempting to learn new factual material or take an exam.
- **WHEN:** Prior to encoding new declarative facts or studying for an exam by substituting sleep with wakeful cramming.
- **WHY:** Sleep before learning is required to clear and prime hippocampal memory circuits like a dry sponge; without sleep, memory circuits become waterlogged and cannot absorb new information, causing a 40% drop in the brain's ability to form new memories.
- **PROOF:** Matthew Walker ("Sleep Is Your Superpower" TED talk) MRI learning study comparing an 8-hour sleep group against a supervised full-night sleep-deprivation group (no naps or caffeine), which measured a 40% deficit in new fact acquisition the following day. ([source](https://www.youtube.com/watch?v=5MuIMqhT8DM))

### `BIO-045` — sleep_pharmacology_architecture (`PRIMARY`)
- **DON'T:** Do not rely on sleeping pills to restore deep-sleep memory consolidation or treat age- or Alzheimer's-related deep-sleep decline.
- **WHEN:** Attempting to recover deep non-REM slow-wave sleep and memory transfer capacity in aging or cognitive-decline contexts.
- **WHY:** Memory consolidation relies on coordinated deep-sleep slow brainwaves paired with sleep spindles to transfer memories from a vulnerable short-term reservoir to permanent long-term storage; sleeping pills act as blunt instruments that do not generate naturalistic sleep brainwave architecture.
- **PROOF:** Matthew Walker ("Sleep Is Your Superpower" TED talk) states his sleep center avoids sleeping pills for restoring deep-sleep memory consolidation in aging and dementia, pursuing direct current brain stimulation instead. ([source](https://www.youtube.com/watch?v=5MuIMqhT8DM))

### `BIO-046` — sleep_transcriptomics (`PRIMARY`)
- **DON'T:** Do not restrict sleep to 6 hours per night for a week assuming genetic/transcriptional regulation remains unaffected.
- **WHEN:** Sustaining 6 hours of sleep per night across seven consecutive days in otherwise healthy adults.
- **WHY:** Week-long mild sleep restriction alters and erodes the baseline gene activity profile relative to full sleep in the same individuals, disrupting downstream biological regulation.
- **PROOF:** Matthew Walker ("Sleep Is Your Superpower" TED talk) cites a within-subject human study limiting healthy adults to 6 hours of sleep per night for one week and measuring significant changes in their gene activity profiles compared to adequate sleep. ([source](https://www.youtube.com/watch?v=5MuIMqhT8DM))

### `BIO-131` — adolescent_neurosensory_triage (`PRIMARY`)
- **DON'T:** DO NOT attribute progressive bilateral central visual field loss and bilateral tinnitus in an outwardly healthy adolescent to excessive screen time or loud headphones.
- **WHEN:** When a teenager with normal motor and cognitive function develops worsening visual blind spots and ringing in the ears requiring maximum headphone volume.
- **WHY:** Simultaneous progressive bilateral central vision loss and bilateral auditory decline in a healthy-appearing teen points to systemic toxic or nutritional neurodegeneration rather than benign behavioral overuse, delaying specialized visual field testing until legal blindness sets in.
- **PROOF:** Chubbyemu ('A Boy Ate Only Chips And French Fries For 10 Years'): DA blamed darkened vision on screen time and deafness on loud meme videos while appearing "skin-deep healthy," delaying neuro-ophthalmology workup until bilateral nerve fiber loss reached 20/200 legal blindness. ([source](https://www.youtube.com/watch?v=VINtwoyaF_8))

### `BIO-141` — malpractice_insurer_communication (`PRIMARY`)
- **DON'T:** DO NOT give a recorded statement to the pharmacy or related parties after discovering a suspected dispensing error.
- **WHEN:** When reporting or discussing a suspected wrong-drug or wrong-dosage dispensing error before consulting legal counsel.
- **WHY:** Giving a recorded statement prematurely creates an on-the-record account without legal protection, which can undermine a subsequent pharmacy malpractice claim even when the pharmacy made a clear dispensing mistake.
- **PROOF:** MattLaw ('When Pharmacy Gives Wrong Medication, Prescription, or Dosage (Simple Guide)'): explicitly instructs patients not to give a recorded statement after a suspected drug error before speaking with a board-certified pharmacy malpractice attorney. ([source](https://www.youtube.com/watch?v=weEusW_AZhI))

### `BIO-041` — clinical_research_publishing (`ENCYC`)
- **DON'T:** NEVER withhold a well-executed study from submission merely because a null result contradicts an established finding or seems unnewsworthy.
- **WHEN:** An investigator obtains a null result in a properly designed experiment, particularly when testing a widely accepted claim.
- **WHY:** Declining to submit null results (non-response bias)—often because investigators assume they erred, lose interest, or expect peer disinterest—removes falsifying evidence from the record, leaves false positives unchallenged, and makes unpublished studies nearly impossible to recover later.
- **PROOF:** Publication bias non-response findings showing that investigator self-censorship of null results opposing established findings systematically distorts the retrievable scientific record. ([source](https://en.wikipedia.org/wiki/Publication_bias))

### `BIO-042` — medical_epistemology (`ENCYC`)
- **DON'T:** NEVER reject overwhelming empirical clinical mortality reductions solely because the implied mechanism contradicts established medical paradigms or practitioner status norms.
- **WHEN:** Evaluating reproducible empirical interventions whose observed effects conflict with entrenched beliefs or professional self-image (e.g., before a formal mechanistic theory is established).
- **WHY:** The Semmelweis reflex—reflexive rejection of paradigm-threatening evidence for non-medical status reasons such as refusing to believe 'a gentleman's hands' can transmit disease—blocks adoption of life-saving protocols for decades until theory catches up.
- **PROOF:** Rejection of Ignaz Semmelweis's 1847 chlorine hand-washing protocol by fellow physicians despite a ten-fold drop in childbed fever mortality, twenty years before germ theory. ([source](https://en.wikipedia.org/wiki/Semmelweis_reflex))
