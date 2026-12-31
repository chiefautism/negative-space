# Medicine, Biotech & Clinical Trials — Negative-Space Constraints (`46` verified)

> Terminated Phase 3 trials, FDA drug recalls, surrogate-endpoint traps & safety disasters  
> **Compressed constraints:** `46` | **Back to:** [README.md](../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (28)

### `BIO-001` — adulterated_supplements_toxicology
- **DON'T:** Do not market, distribute, or consume unapproved "dietary supplement" capsules that contain undeclared prescription PDE-5 inhibitors (sildenafil) or OTC analgesics (acetaminophen) outside NDA/ANDA and GMP controls.
- **WHEN (Context/Regime):** In 1-2 capsule blister-carded "dietary supplements" (3200 mg/capsule) sold without an approved NDA/ANDA.
- **WHY IT BREAKS:** Undeclared sildenafil causes life-threatening hypotension when combined with prescription nitrates (e.g., for chest pain/heart disease), while undeclared acetaminophen causes silent cumulative overdose and acute hepatotoxicity when taken alongside other acetaminophen-containing medications, earning a Class I recall for reasonable probability of serious adverse health consequences or death.
- **PROOF:** FDA Drug Recall D-0196-2027 (Class I): Game Changer Products, LLC recalled "10 Day Forecast", 3200 mg per capsule Dietary Supplement (1-2 capsules per card, UPC 1 91645 85271 7) for marketing without an approved NDA/ANDA after testing revealed it was tainted with sildenafil and acetaminophen. ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=D-0196-2027))

### `BIO-002` — biostatistics
- **DON'T:** NEVER run multiple hypothesis tests across variable combinations or subgroups on a single dataset and report only the statistically significant results.
- **WHEN (Context/Regime):** Analyzing an empirical dataset under conventional significance testing (e.g., alpha = 0.05) without adjusting for the total number of tests performed.
- **WHY IT BREAKS:** Significance tests accept a baseline false-positive rate under chance alone (e.g., 5% of randomly chosen hypotheses reject the null); exhaustively searching a single dataset multiplies false-positive hits while selective reporting hides the denominator of failed tests, drastically understating true Type I error risk.
- **PROOF:** Data dredging (p-hacking) statistical analysis demonstrating that testing many random hypotheses on one dataset generates ~5% spurious significant findings by chance alone. ([source](https://en.wikipedia.org/wiki/Data_dredging))

### `BIO-003` — biostatistics
- **DON'T:** NEVER compute statistical improbability or responder efficacy solely over subjects who passed a selection screen while omitting rejected subjects from the effective sample size.
- **WHEN (Context/Regime):** Evaluating high-scoring individuals, responders, or subcohorts filtered out of a larger initial screening pool.
- **WHY IT BREAKS:** Excluding rejected subjects artificially shrinks the effective sample denominator, making ordinary chance streaks from a large trial pool appear astronomically improbable and creating the false inference that selected subjects possess a special causal property.
- **PROOF:** Joseph Banks Rhine's parapsychology Zener-card ESP experiments, where claims of extraordinary statistical improbability failed to account for the hundreds of rejected subjects excluded from the effective sample size. ([source](https://en.wikipedia.org/wiki/Survivorship_bias))

### `BIO-004` — clinical_pharmacology_drug_safety
- **DON'T:** Do not conduct or continue multiple-dose pharmacokinetic drug-drug interaction (DDI) regimens pairing sitaxsentan with sildenafil or tadalafil for Pulmonary Arterial Hypertension without accounting for sitaxsentan-associated hepatic injury risk.
- **WHEN (Context/Regime):** Multiple-dose pharmacokinetic DDI administration of sitaxsentan with sildenafil or tadalafil in Pulmonary Arterial Hypertension (PAH) populations.
- **WHY IT BREAKS:** Emerging evidence of sitaxsentan-associated hepatic injury (organ-level hepatotoxicity) makes continued multi-dose clinical exposure and PDE5-inhibitor DDI evaluation unsafe, forcing premature trial termination.
- **PROOF:** NCT01244620 (Pfizer): "A Pharmacokinetic Drug-Drug Interaction (DDI) Study Between Sitaxsentan And Sildenafil, And Between Sitaxsentan And Tadalafil After Multiple Doses" was prematurely terminated on Dec 9, 2010 due to safety concerns, specifically new emerging evidence of hepatic injury. ([source](https://clinicaltrials.gov/study/NCT01244620))

### `BIO-005` — clinical_trial_covariate_adjustment
- **DON'T:** Do not use standard unpenalized maximum likelihood estimation in canonical generalized linear models for g-computation covariate adjustment when the sample size or event count is small relative to the number of covariates.
- **WHEN (Context/Regime):** When estimating unconditional treatment effects via g-computation in randomized clinical trials or subgroup analyses with small sample sizes or sparse events relative to covariate dimensionality.
- **WHY IT BREAKS:** Under small sample sizes or low event counts relative to covariates, canonical GLM maximum likelihood estimators may fail to exist or produce unbounded/biased nuisance estimates, causing regression model fitting to fail entirely.
- **PROOF:** arXiv paper "Bias reduction in g-computation for covariate adjustment in randomized clinical trials" (2509.07369v2) shows standard g-computation fails to fit a regression model in a small RCT subgroup reanalysis due to MLE nonexistence, whereas generalized Oaxaca-Blinder estimators with modified MLE or Firth correction guarantee bounded estimates. ([source](http://arxiv.org/abs/2509.07369v2))

### `BIO-006` — clinical_trial_design_equipoise
- **DON'T:** Do not attempt to establish strong clinical equipoise imbalance from inconsistent Phase 2 and Phase 3 oncology outcomes merely by increasing trial sample size.
- **WHEN (Context/Regime):** When designing or evaluating oncology clinical development plans spanning Phase 2 and Phase 3 studies whose primary endpoint outcomes conflict.
- **WHY IT BREAKS:** Achieving strong mathematical equipoise imbalance when Phase 2 and Phase 3 results disagree demands massive sample sizes whose detectable effect sizes are too small to remain clinically meaningful.
- **PROOF:** arXiv paper "Equipoise calibration of clinical trial design" (2501.03009v3) demonstrates on standard oncology endpoints that while consistent positive Phase 2 and Phase 3 outcomes yield >=90-95% equipoise imbalance under standard power/alpha, inconsistent outcomes require large sample sizes unlikely to reflect clinically meaningful effect sizes. ([source](http://arxiv.org/abs/2501.03009v3))

### `BIO-007` — clinical_trial_inference
- **DON'T:** Do not use unadjusted asymptotic variance estimators for g-computation inference in small-sample or low-event-count randomized clinical trial analyses.
- **WHEN (Context/Regime):** When computing standard errors or confidence intervals for g-computation treatment-effect estimates with small sample sizes or few events relative to the number of covariates.
- **WHY IT BREAKS:** Asymptotic variance formulas systematically underestimate true finite-sample sampling variability when events or observations are scarce relative to covariates, producing anticonservative confidence intervals and invalid statistical inference.
- **PROOF:** arXiv paper "Bias reduction in g-computation for covariate adjustment in randomized clinical trials" (2509.07369v2) identifies systematic variance underestimation under small samples/events and validates a small-sample bias adjustment for variance estimation across simulations to restore finite-sample inference validity. ([source](http://arxiv.org/abs/2509.07369v2))

### `BIO-008` — cluster_randomized_trials
- **DON'T:** Do NOT run an intention-to-treat (ITT) analysis on the recruited sample of a cluster randomized trial to estimate either the overall-population ATE or the recruited-population ATE when recruitment is post-randomization and unblinded.
- **WHEN (Context/Regime):** Cluster randomized trials where patients are recruited after cluster randomization and recruiters or patients are unblinded to treatment assignment.
- **WHY IT BREAKS:** Unblinded post-randomization recruitment causes differential enrollment and systematic baseline differences between intervention and control arms, inducing post-randomization selection bias that invalidates ITT estimates for both the overall-population and recruited-population ATEs.
- **PROOF:** arXiv paper 'Clarifying Selection Bias in Cluster Randomized Trials: Estimands and Estimation' (arXiv:2107.07967v3) proves via principal stratification and simulation studies that ITT on the recruited sample yields biased estimates of both ATE estimands under post-randomization selection. ([source](http://arxiv.org/abs/2107.07967v3))

### `BIO-009` — cluster_randomized_trials
- **DON'T:** Do NOT treat the recruited-population ATE and overall-population ATE as equal—or attempt to estimate the overall-population ATE without non-recruited subject data—when treatment effects are heterogeneous across principal strata.
- **WHEN (Context/Regime):** Analyzing cluster randomized trials with post-randomization selection bias when no additional data on non-recruited subjects are available.
- **WHY IT BREAKS:** When treatment effects vary across principal strata, the recruited-population ATE differs from the overall-population ATE; without data on non-recruited individuals, the overall-population ATE is generally non-estimable and even the recruited-population ATE cannot be identified unless effects are homogeneous across principal strata.
- **PROOF:** arXiv paper 'Clarifying Selection Bias in Cluster Randomized Trials: Estimands and Estimation' (arXiv:2107.07967v3) derives analytical principal-stratum formulas showing the two ATEs diverge under effect heterogeneity and that without non-recruited subject data, the overall ATE is generally not estimable and the recruited ATE requires effect homogeneity. ([source](http://arxiv.org/abs/2107.07967v3))

### `BIO-010` — cluster_randomized_trials
- **DON'T:** Do NOT rely on multivariable regression covariate adjustment to eliminate post-randomization selection bias in cluster randomized trials under heterogeneous treatment effects across principal strata.
- **WHEN (Context/Regime):** Applying standard multivariable covariate adjustment to recruited-sample data in cluster randomized trials experiencing differential post-randomization recruitment.
- **WHY IT BREAKS:** Standard covariate adjustment only removes selection bias to the extent that treatment effects are homogeneous across principal strata; when strata-specific treatment effects are heterogeneous, multivariable adjustment leaves residual selection bias.
- **PROOF:** arXiv paper 'Clarifying Selection Bias in Cluster Randomized Trials: Estimands and Estimation' (arXiv:2107.07967v3) demonstrates across simulated data-generating processes that the bias removed by multivariable regression adjustment depends inversely on effect heterogeneity across principal strata. ([source](http://arxiv.org/abs/2107.07967v3))

### `BIO-011` — diagnostic_screening
- **DON'T:** NEVER infer high positive predictive value from high test accuracy alone when screening a low-prevalence population.
- **WHEN (Context/Regime):** Deploying a diagnostic test or classifier (even at 99% accuracy) across a large general population (e.g., 10,000+ individuals daily) where true positive prevalence is low.
- **WHY IT BREAKS:** Under Bayes' theorem (the false positive / accuracy paradox), a small false-positive rate multiplied by a large disease-free majority generates more absolute false positives than true positives from the tiny affected minority, collapsing classifier precision.
- **PROOF:** False positive paradox example of a 99% accurate classifier scanning 10,000 random people per day, producing more false positives than true positives when true prevalence is rare. ([source](https://en.wikipedia.org/wiki/Base_rate_fallacy))

### `BIO-012` — epidemiology
- **DON'T:** NEVER evaluate the life-extending benefit of an early-detection screening test by comparing post-diagnosis survival duration of screen-detected patients against symptom-diagnosed patients.
- **WHEN (Context/Regime):** Assessing screening programs or new diagnostic criteria that detect a disease earlier in its course than traditional clinical presentation.
- **WHY IT BREAKS:** Effective screening introduces lead time by starting the post-diagnosis survival clock earlier; even if the patient dies on the exact same date with zero true extension of life, earlier diagnosis mechanically inflates measured post-diagnosis survival time.
- **PROOF:** Clinical epidemiology screening evaluations demonstrating artificial lengthening of post-diagnosis survival statistics solely from advancing the time of diagnosis (lead time). ([source](https://en.wikipedia.org/wiki/Lead_time_bias))

### `BIO-013` — external_control_survival_analysis
- **DON'T:** Do not compare time-to-event endpoints such as progression-free survival (PFS) between clinical trial cohorts and external real-world or historical controls using only baseline covariate balancing without harmonizing disease assessment schedules (DAS).
- **WHEN (Context/Regime):** When comparing assessment-dependent time-to-event endpoints like PFS between a randomized trial arm and non-randomized real-world or historical external control cohorts assessed on different schedules.
- **WHY IT BREAKS:** Baseline covariate balancing (such as propensity-score weighting) removes measured baseline confounding but leaves systematic timing discrepancies in disease assessment schedules unadjusted, shifting observed progression times and biasing comparative survival metrics.
- **PROOF:** arXiv paper "A Flexible Multiple Imputation Approach to Reduce Assessment Schedule Bias in Clinical Trial and Real-World Progression-Free Survival Data" (2612.45143v1) demonstrates in simulations and two case studies that unadjusted DAS mismatches bias RMST differences, hazard ratios, and landmark probability differences even when baseline covariates are balanced. ([source](http://arxiv.org/abs/2612.45143v1))

### `BIO-014` — forensic_genetics
- **DON'T:** NEVER equate a test's random-match or false-positive probability with the posterior probability of innocence or non-liability without conditioning on the population base rate.
- **WHEN (Context/Regime):** Presenting statistical match probabilities (such as DNA test results) as evidence of guilt or liability in legal proceedings.
- **WHY IT BREAKS:** Base rate neglect (extension neglect) breaks Bayes' theorem by conflating P(evidence | innocent) with P(innocent | evidence), ignoring general prevalence in favor of case-specific match statistics and producing invalid imputations of guilt or liability.
- **PROOF:** William C. Thompson and Edward Schumann (1987) analysis of the prosecutor's fallacy and defense attorney's fallacy in DNA statistical evidence in court proceedings. ([source](https://en.wikipedia.org/wiki/Base_rate_fallacy))

### `BIO-015` — histopathology_federated_learning
- **DON'T:** Do not use standard Federated Averaging (FedAvg) where hospitals transmit individual local model weights directly to a central server when training on private histopathology images.
- **WHEN (Context/Regime):** Collaboratively training federated learning models across hospitals on private patient histopathology repositories (such as TCGA).
- **WHY IT BREAKS:** Direct central-server access to individual hospitals' model parameters or gradients risks exposing private patient training samples, whereas cluster-based SMC summation prevents the central server from accessing any individual hospital's weights.
- **PROOF:** arXiv:2208.10919v1 ('Cluster Based Secure Multi-Party Computation in Federated Learning for Histopathology Images') notes that server access to hospital model parameters or gradients exposes private patient samples, and replaces direct FedAvg weight uploads with cluster-based SMC summation on TCGA histopathology data. ([source](http://arxiv.org/abs/2208.10919v1))

### `BIO-016` — interventional_endoscopy_oncology
- **DON'T:** Do not administer Mitomycin C via endoscopic injection into pharyngoesophageal stenosis tissue.
- **WHEN (Context/Regime):** Patients with Esophageal Stenosis, Deglutition Disorders, Head and Neck Neoplasms, or Esophageal Neoplasms receiving endoscopic injection of Mitomycin C for pharyngoesophageal stenosis (NCT03540953).
- **WHY IT BREAKS:** Direct endoscopic injection of Mitomycin C into pharyngoesophageal stenotic tissue caused local tissue breakdown manifested as ulcer development and intense neck pain in 100% ("all of them") of treated participants, forcing study termination (the record does not specify dosage or downstream cellular mechanism beyond local ulceration and pain).
- **PROOF:** NCT03540953 (Endoscopic Injection of Mitomycin C for the Treatment of Pharyngoesophageal Stenosis, sponsor Fauze Maluf Filho) was terminated because "adverse events was observed in all of them, with intense neck pain and ulcer evelopment". ([source](https://clinicaltrials.gov/study/NCT03540953))

### `BIO-017` — medical_imaging_privacy_accuracy_tradeoff
- **DON'T:** Do not default to Differential Privacy over cluster-based Secure Multi-Party Computation (SMC) in multi-hospital histopathology FL when diagnostic accuracy loss is unacceptable and higher communication overhead is tolerable.
- **WHEN (Context/Regime):** Training federated histopathology classifiers across hospitals (e.g., TCGA) where model accuracy and patient privacy are both critical.
- **WHY IT BREAKS:** Differential privacy degrades model accuracy compared to unperturbed aggregation while still trading off privacy budget against leakage risk; cluster-based SMC achieves higher accuracy on TCGA with no privacy leakage risk from exposed weights, trading off higher communication overhead.
- **PROOF:** arXiv:2208.10919v1 ('Cluster Based Secure Multi-Party Computation in Federated Learning for Histopathology Images') compared cluster-based SMC against differential privacy and FedAvg on TCGA, showing higher accuracy than DP with zero individual-weight leakage risk at higher communication overhead. ([source](http://arxiv.org/abs/2208.10919v1))

### `BIO-018` — meta_analysis_confidence_intervals
- **DON'T:** Do not use asymptotic confidence intervals in place of parametric bootstrap confidence intervals for registry-informed inverse-probability-weighted (IPW) meta-analysis estimators.
- **WHEN (Context/Regime):** When constructing confidence intervals for overall means and heterogeneity metrics in a publication-bias-adjusted IPW meta-analysis using clinical trial registry data.
- **WHY IT BREAKS:** Asymptotic variance approximations can produce excessively wide, uninformative confidence intervals in finite-sample or selection-skewed scenarios compared to parametric bootstrapping.
- **PROOF:** arXiv paper "Adjusting for publication bias in meta-analysis via inverse probability weighting using clinical trial registries" (2109.12526v1) finds in numerical experiments that asymptotic confidence intervals are much wider than parametric bootstrap intervals in several scenarios while bootstrap intervals maintain empirical coverage close to nominal levels. ([source](http://arxiv.org/abs/2109.12526v1))

### `BIO-019` — meta_analysis_count_outcomes
- **DON'T:** Do not pool unadjusted standard Poisson regression intervention-effect estimates from randomized clinical trials on zero-inflated count endpoints directly into a meta-analysis.
- **WHEN (Context/Regime):** When synthesizing RCTs with excessive-zero count endpoints (e.g., weekly standard drinks or hospital length-of-stay days) and individual participant-level data are unavailable for re-fitting zero-inflated models.
- **WHY IT BREAKS:** Standard Poisson regression misspecifies structural zero inflation, biasing each study's estimated intervention effect and propagating that bias directly into the pooled meta-analysis estimate unless corrected (e.g., via ZIBC).
- **PROOF:** arXiv paper "A Bias Correction Method in Meta-analysis of Randomized Clinical Trials with no Adjustments for Zero-inflated Outcomes" (2009.10265v3) shows ignoring excessive zeros in Poisson regression biases both study-level and pooled meta-analytic effects, and introduces the summary-data ZIBC correction to match zero-inflated Poisson regression. ([source](http://arxiv.org/abs/2009.10265v3))

### `BIO-020` — meta_analysis_heterogeneity
- **DON'T:** Do not ignore conducted-but-unpublished trials in clinical trial registries or rely solely on complex likelihood selection models when estimating pooled effects and heterogeneity (between-study variance, I^2) under selective publication.
- **WHEN (Context/Regime):** When conducting systematic reviews and meta-analyses where non-publication depends on study results (MNAR) and unpublished studies appear in trial registries.
- **WHY IT BREAKS:** Selective publication induces Missing Not At Random (MNAR) distortion in both pooled treatment means and heterogeneity statistics (between-study variance and I^2), while pure likelihood selection models struggle to produce precise parameter estimates and well-behaved confidence intervals without registry information.
- **PROOF:** arXiv paper "Adjusting for publication bias in meta-analysis via inverse probability weighting using clinical trial registries" (2109.12526v1) models publication bias as Missing Not At Random (MNAR) and shows registry-informed IPW estimating equations eliminate bias in overall mean and IPW heterogeneity estimators where likelihood selection models struggle to obtain precise estimates. ([source](http://arxiv.org/abs/2109.12526v1))

### `BIO-021` — meta_analysis_publication_bias
- **DON'T:** Do not rely solely on graphical publication-bias heuristics (funnel plots, trim-and-fill) or leave Copas selection model parameters unspecified when unpublished trial records are available in clinical trial registries.
- **WHEN (Context/Regime):** When conducting publication-bias sensitivity analysis in a clinical meta-analysis where conducted trials are prospectively registered in clinical trial registries.
- **WHY IT BREAKS:** Graphical methods like funnel plots and trim-and-fill are less objective than selection modeling, while standard Copas sensitivity analyses leave selection parameters unspecified—making results hard to interpret and yielding larger bias and worse interval coverage than registry-informed estimation.
- **PROOF:** arXiv paper "Using clinical trial registries to inform Copas selection model for publication bias in meta-analysis" (2005.14396v1) demonstrates in simulations and two re-analyzed meta-analyses that estimating all Copas parameters from clinical trial registry records yields smaller biases and more accurate confidence intervals than existing methods. ([source](http://arxiv.org/abs/2005.14396v1))

### `BIO-022` — network_meta_analysis
- **DON'T:** Do not naively apply pairwise publication-bias adjustments to network meta-analysis (NMA) or omit unpublished clinical trial registry studies when pooling and ranking multiple active interventions.
- **WHEN (Context/Regime):** When conducting a network meta-analysis simultaneously comparing multiple competing therapies under potential publication bias.
- **WHY IT BREAKS:** Standard pairwise bias-correction methods break down under NMA's multi-arm data structure and pooling assumptions, and ignoring unpublished registry trials distorts relative effect estimates, confidence coverage, and therapy rankings.
- **PROOF:** arXiv paper "Publication bias adjustment in network meta-analysis: an inverse probability weighting approach using clinical trial registries" (2402.00239v1) shows pairwise methods do not readily extend to NMA's multi-treatment structure, whereas registry-informed IPW with t-type selection functions improves effect estimates, coverage probabilities, and treatment rankings. ([source](http://arxiv.org/abs/2402.00239v1))

### `BIO-023` — neuroradiology_clinical_trials
- **DON'T:** Do not design comparative MRI perfusion studies in brain tumor patients that require administering an additional or repeated dose of gadolinium-based contrast agent without direct clinical benefit to subjects.
- **WHEN (Context/Regime):** Head-to-head MRI perfusion contrast comparison protocols in Central Nervous System neoplasm (brain tumor) patients that expose participants to an extra gadolinium-based contrast dose solely for study comparison.
- **WHY IT BREAKS:** Repeated use of gadolinium-based contrast triggers FDA safety concerns over cumulative contrast exposure; exposing subjects to an additional contrast dose without direct clinical benefit fails regulatory safety/risk-benefit standards and causes trial termination.
- **PROOF:** NCT02095353 (University of Nebraska: Comparison of Contrast Agents for MRI Perfusion Analysis in Brain Tumor Patients) was terminated due to FDA safety concerns with repeated use of gadolinium-based contrast where subjects received an additional dose with no direct clinical benefit. ([source](https://clinicaltrials.gov/study/NCT02095353))

### `BIO-024` — phase_iii_clinical_trials
- **DON'T:** Do not rely solely on fixed per-trial statistical hypothesis-testing thresholds to claim efficacy across a large volume of Phase III randomized clinical trials without accounting for the population distribution of trial effect sizes.
- **WHEN (Context/Regime):** When evaluating medical product efficacy and controlling false-positive rates across a high-volume portfolio of Phase III randomized clinical trials.
- **WHY IT BREAKS:** Standard single-trial hypothesis testing uses rigid significance thresholds and ignores the underlying population effect-size distribution, leaving no mechanism to control the total cumulative number of false positives generated across many trials.
- **PROOF:** arXiv paper "Towards More Flexible False Positive Control in Phase III Randomized Clinical Trials" (1902.08229v1) shows standard hypothesis testing cannot adapt success thresholds or bound aggregate false positives across large trial volumes, and derives frequentist and Bayesian frameworks using clinicaltrials.gov effect-size distributions. ([source](http://arxiv.org/abs/1902.08229v1))

### `BIO-025` — pragmatic_clinical_trials
- **DON'T:** Do not treat intervention and control arms as independent in a pragmatic clinical trial when the intervention alters the allocation of shared scarce clinical resources.
- **WHEN (Context/Regime):** In pragmatic clinical trials deployed in real-world care settings where intervention and comparison patients compete for the same finite staff, monitoring, or procedural capacity.
- **WHY IT BREAKS:** Diverting scarce resources toward the intervention group degrades care or timeliness for control-group patients (negative spillover), directly harming the control arm and inflating the apparent treatment effect.
- **PROOF:** arXiv paper "Negative Spillover: A Potential Source of Bias in Pragmatic Clinical Trials" (2309.10978v4) documents how negative spillover from scarce resource reallocation may have caused treatment-effect overestimation in trials of patient navigation, AI-based physiological alarms, and elective induction of labor. ([source](http://arxiv.org/abs/2309.10978v4))

### `BIO-026` — pulmonary_vascular_pharmacology
- **DON'T:** Do not administer or test sitaxsentan (including in randomized combination with sildenafil) in patients with Pulmonary Arterial Hypertension or Pulmonary Hypertension.
- **WHEN (Context/Regime):** Clinical treatment or prospective randomized assessment of adding sildenafil to sitaxsentan in Pulmonary Arterial Hypertension or Pulmonary Hypertension.
- **WHY IT BREAKS:** Emerging clinical trial evidence demonstrated hepatic injury associated with sitaxsentan, creating an unacceptable hepatotoxicity safety risk that forced premature trial termination.
- **PROOF:** NCT00795639 (Pfizer SR-PAAS: Sitaxsentan Efficacy And Safety Trial With A Randomized Prospective Assessment Of Adding Sildenafil) was prematurely terminated on Dec 9, 2010 due to new emerging evidence of hepatic injury. ([source](https://clinicaltrials.gov/study/NCT00795639))

### `BIO-027` — survival_imputation_modeling
- **DON'T:** Do not prespecify an inflexible single-shape parametric hazard model or rely on Gaussian posterior approximations when harmonizing mismatched disease assessment schedules under uncertain hazard shapes.
- **WHEN (Context/Regime):** When protocols must specify an endpoint-harmonization imputation model for TTE/PFS data before the true underlying hazard shape is known.
- **WHY IT BREAKS:** A rigid prespecified hazard shape misrepresents time-varying event risks across assessment intervals, while Gaussian approximations fail to faithfully propagate component-model parameter uncertainty into downstream survival estimates.
- **PROOF:** arXiv paper "A Flexible Multiple Imputation Approach to Reduce Assessment Schedule Bias in Clinical Trial and Real-World Progression-Free Survival Data" (2612.45143v1) resolves this by using a piecewise exponential model for time-varying hazards with fully Bayesian multiple imputation to propagate parameter uncertainty without Gaussian approximations. ([source](http://arxiv.org/abs/2612.45143v1))

### `BIO-028` — undeclared_api_adulteration
- **DON'T:** Do not put prescription selective serotonin reuptake inhibitors (fluoxetine) into over-the-counter weight-loss tablets, especially without label disclosure.
- **WHEN (Context/Regime):** Formulating or selling daytime ("AM") appetite-suppressant or fat-burner supplement tablets to consumers without prescription oversight.
- **WHY IT BREAKS:** Undeclared fluoxetine exposes unsuspecting consumers—including patients taking prescribed SSRIs, SNRIs, MAOIs, or triptans—to acute serotonin syndrome, QT prolongation, and severe drug-drug interactions, while making the product an illegal unapproved drug.
- **PROOF:** FDA Food Recall H-0228-2027 (Class I): Ana Salazar Modela Tu Cuerpo recalled Lipofit Extreme Fat Burner 2.0 (60 tablets/box) because the daytime (AM) tablets contained undeclared fluoxetine not listed on the product label. ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=H-0228-2027))

## Tier A — Repeated Empirical Failure Modes & Postmortems (11)

### `BIO-029` — clinical_research_publishing
- **DON'T:** NEVER filter scientific publication or evidence synthesis toward statistically significant findings while excluding comparable-quality null studies.
- **WHEN (Context/Regime):** Making editorial, submission, or literature-review decisions across completed clinical or experimental studies of similar design and execution quality.
- **WHY IT BREAKS:** Significant findings are three times more likely to be published than null results of equal quality; excluding null studies skews the published evidence base toward positive effects and creates systemic pressure on researchers to engage in data dredging to secure publishable significance.
- **PROOF:** Metascience studies of publication bias showing papers with statistically significant results are 3x more likely to be published than null-result papers of similar quality. ([source](https://en.wikipedia.org/wiki/Publication_bias))

### `BIO-030` — clinical_trial_design
- **DON'T:** DO NOT lock a multi-year Phase 3 interventional trial into a rigid protocol without pre-planned adaptive governance to revise comparator or design assumptions when clinical science shifts.
- **WHEN (Context/Regime):** Multi-year Phase 3 prevention trials (such as Magnesium Sulfate prophylaxis in Post-ERCP Pancreatitis) conducted in therapeutic areas where standard-of-care or scientific consensus evolves faster than trial accrual and follow-up.
- **WHY IT BREAKS:** Static Phase 3 designs assume stable background science across the entire enrollment window; when clinical evidence or guidelines advance mid-trial, the fixed comparator, eligibility criteria, or intervention protocol becomes scientifically non-compliant, forcing termination before efficacy can be resolved and stranding accrued patient-years.
- **PROOF:** University Medicine Greifswald terminated the Phase 3 MagPEP trial evaluating Magnesium Sulfate for Post-ERCP Pancreatitis (NCT03749590) because its design fell out of compliance with the current state of science. ([source](https://clinicaltrials.gov/study/NCT03749590))

### `BIO-031` — clinical_trial_operations
- **DON'T:** DO NOT initiate an investigator-initiated Phase 3 clinical trial anchored to a single Principal Investigator without a pre-committed institutional co-PI or succession handoff.
- **WHEN (Context/Regime):** Single-sponsor, investigator-initiated Phase 3 procedural trials hosted at an institution where regulatory and operational ownership rests on one clinician.
- **WHY IT BREAKS:** When the sole Principal Investigator departs the institution and no colleague has prior commitment or incentive to assume sponsorship and execution, subject accrual drops to zero and the trial stalls indefinitely until forced termination.
- **PROOF:** NCT03983941 (IPACK vs. Popliteal Sciatic Nerve Block in ACL Reconstruction, sponsored by Sujana Dontukurthy) was terminated after the PI left the institution, no subjects were enrolled since 2019, and no other PI was interested in taking it over. ([source](https://clinicaltrials.gov/study/NCT03983941))

### `BIO-032` — clinical_trials
- **DON'T:** NEVER substitute a correlated biomarker for a true clinical endpoint on the assumption that statistical correlation guarantees treatment surrogacy.
- **WHEN (Context/Regime):** Designing or evaluating clinical trials where the primary clinical endpoint (such as death) is rare, delayed, or undesired, and markers like qEEG, MRI, PET, cognitive scores, or biochemical assays are used instead.
- **WHY IT BREAKS:** A correlate does not make a surrogate: correlation between a biomarker and a clinical outcome does not guarantee a causal or treatment-invariant link, so an intervention can move the surrogate marker without delivering—or while failing—the true clinical benefit.
- **PROOF:** NIH clinical trial methodology definition and FDA regulatory warning that outcomes correlated with true clinical endpoints frequently fail as valid surrogate replacements. ([source](https://en.wikipedia.org/wiki/Surrogate_endpoint))

### `BIO-033` — digital_health_trials
- **DON'T:** DO NOT hinge a passive digital-monitoring implementation trial's evaluability on active, sustained patient survey completion without a non-survey primary capture mechanism.
- **WHEN (Context/Regime):** Phase 3 / implementation studies deploying passive digital vital-sign monitoring to reduce sleep interruption and improve patient engagement and recovery.
- **WHY IT BREAKS:** Even when physiological sensing is automated via digital vital-sign monitoring, tying trial outcomes to active patient survey compliance reintroduces an unassisted human-engagement bottleneck; poor patient engagement with survey completion, compounded by slow accrual, starves the study of evaluable outcomes and forces early termination.
- **PROOF:** M.D. Anderson Cancer Center terminated Phase II of the PROSPER project evaluating digital vital sign monitoring to decrease sleep interruption and enhance recovery (NCT05456360) due to poor accrual and poor patient engagement with survey completion. ([source](https://clinicaltrials.gov/study/NCT05456360))

### `BIO-034` — epidemiology
- **DON'T:** NEVER evaluate longitudinal performance or survival across a cohort using only surviving entities while excluding entities that failed or exited prior to analysis.
- **WHEN (Context/Regime):** Measuring historical performance, outcomes, or success rates across multi-period cohorts subject to attrition or failure.
- **WHY IT BREAKS:** Concentrating solely on entities that survived selection truncates the failure tail from the dataset, producing overly optimistic performance estimates and falsely attributing coincidental survival to a special causal property.
- **PROOF:** Survivorship bias analyses demonstrating systematically inflated performance estimates when defunct or failed entities are omitted from historical datasets. ([source](https://en.wikipedia.org/wiki/Survivorship_bias))

### `BIO-035` — health_services_trials
- **DON'T:** DO NOT rely on treating clinicians as the sole manual gatekeeper to offer supportive-care or care-navigation trials to eligible patients at the point of care.
- **WHEN (Context/Regime):** Multi-cancer Phase 3 health-services and supportive-care trials (such as nurse-navigator interventions across lung, breast, colorectal, and prostate cancer) where high-volume eligible populations exist in routine oncology clinics.
- **WHY IT BREAKS:** Making point-of-care clinicians responsible for manually introducing the study creates a single-point human bottleneck; when clinicians fail to offer the trial to eligible patients, the recruitment funnel collapses to zero despite abundant eligible disease prevalence.
- **PROOF:** The University of Wisconsin, Madison terminated its Phase 3 trial on the Effect of Cancer Nurse Navigators on Patient Outcomes across lung, breast, colorectal, and prostate cancers (NCT01902823) because clinicians were not offering the study to eligible potential subjects. ([source](https://clinicaltrials.gov/study/NCT01902823))

### `BIO-036` — infection_control
- **DON'T:** NEVER move from performing autopsies or treating prior patients to examining or delivering subsequent patients—especially pregnant women—without disinfecting hands with an antiseptic solution.
- **WHEN (Context/Regime):** Clinical and maternity ward workflows where physicians transition sequentially between autopsies, infected cases, and obstetric or general patient exams.
- **WHY IT BREAKS:** Unwashed hands physically transfer infectious contaminants ('cadaverous particles') from cadavers or prior patients into vulnerable patients, driving severe nosocomial childbed fever outbreaks and an order-of-magnitude increase in maternal mortality.
- **PROOF:** Ignaz Semmelweis's 1847 university maternity ward intervention, where mandatory chlorine hand disinfection after autopsies and between patients reduced childbed fever mortality ten-fold. ([source](https://en.wikipedia.org/wiki/Semmelweis_reflex))

### `BIO-037` — patient_recruitment
- **DON'T:** DO NOT project Phase 3 acute medical-therapy enrollment from historical patient volumes without deducting future adoption of competing surgical interventions that directly resolve the target pathology.
- **WHEN (Context/Regime):** Phase 3 comparative-effectiveness drug trials in acute neurotrauma (e.g., hyperosmolar agents for elevated intracranial pressure) where surgical decompression is an active alternative treatment modality.
- **WHY IT BREAKS:** Rising clinical adoption of an upstream surgical procedure (craniectomy) directly treats or bypasses the physiological state targeted by the medical arms, cannibalizing the eligible patient pool mid-trial and collapsing recruitment below protocol power requirements.
- **PROOF:** The University of Cincinnati terminated its Phase 3 trial comparing Hypertonic Saline vs. Mannitol for Elevated Intracranial Pressure in Traumatic Brain Injury (NCT01111682) in part because more frequent use of craniectomy reduced the pool of potential subjects. ([source](https://clinicaltrials.gov/study/NCT01111682))

### `BIO-038` — patient_recruitment
- **DON'T:** DO NOT extrapolate multi-year Phase 3 trauma or acute-injury sample sizes from static historical incidence rates when background injury epidemiology is declining.
- **WHEN (Context/Regime):** Multi-year Phase 3 acute-care trials in injury-driven conditions (such as Traumatic Brain Injury and elevated intracranial pressure) reliant on steady incident trauma presentations.
- **WHY IT BREAKS:** A secular drop in head-injury incidence permanently contracts the top of the screening funnel before site-level recruitment efforts even operate; when paired with shifting procedural care, site accrual slows below the threshold needed to complete the study.
- **PROOF:** The University of Cincinnati's Phase 3 Hypertonic Saline vs. Mannitol trial in Traumatic Brain Injury (NCT01111682) was terminated early because a significant reduction in head injuries, alongside increased craniectomy use, shrank available subjects below accrual needs. ([source](https://clinicaltrials.gov/study/NCT01111682))

### `BIO-039` — portfolio_strategy
- **DON'T:** DO NOT run concurrent, un-gated Phase 3 trials for the same drug across closely adjacent sub-indications without staging enrollment behind the lead sister study's primary endpoint readout.
- **WHEN (Context/Regime):** Late-stage Phase 3 indication-expansion programs (such as testing ustekinumab in nonradiographic axial spondyloarthritis concurrently with a related axial spondyloarthritis study) where the molecule's safety profile is already established.
- **WHY IT BREAKS:** Because parallel sibling studies test the same drug mechanism across linked pathophysiology, missing key efficacy endpoints in one study immediately invalidates the therapeutic thesis across the entire cluster—triggering sponsor termination of the parallel Phase 3 trial regardless of clean safety, stranding simultaneous Phase 3 capital and patient exposure.
- **PROOF:** Janssen Research & Development, LLC terminated its Phase 3 study of Ustekinumab in Active Nonradiographic Axial Spondyloarthritis (NCT02407223) because ustekinumab failed to achieve key endpoints in a related study, even though its safety profile remained consistent with past ustekinumab studies. ([source](https://clinicaltrials.gov/study/NCT02407223))

## Tier B — Behavioral, Cognitive & Social Failure Mechanics (7)

### `BIO-040` — circadian_oncology_epidemiology
- **DON'T:** Do not treat chronic nighttime shift work or habitual short sleep ("sleep when you're dead") as benign to cancer risk or longevity.
- **WHEN (Context/Regime):** Working chronic nighttime shifts or adopting sustained short-sleep schedules over time.
- **WHY IT BREAKS:** Disrupting endogenous sleep-wake circadian rhythms impairs anticancer immune surveillance and raises risks for bowel, prostate, and breast cancer as well as all-cause mortality.
- **PROOF:** Matthew Walker ("Sleep Is Your Superpower" TED talk) cites the World Health Organization classification of any nighttime shift work as a probable carcinogen and epidemiological studies across millions showing shorter sleep predicts all-cause mortality. ([source](https://www.youtube.com/watch?v=5MuIMqhT8DM))

### `BIO-041` — clinical_research_publishing
- **DON'T:** NEVER withhold a well-executed study from submission merely because a null result contradicts an established finding or seems unnewsworthy.
- **WHEN (Context/Regime):** An investigator obtains a null result in a properly designed experiment, particularly when testing a widely accepted claim.
- **WHY IT BREAKS:** Declining to submit null results (non-response bias)—often because investigators assume they erred, lose interest, or expect peer disinterest—removes falsifying evidence from the record, leaves false positives unchallenged, and makes unpublished studies nearly impossible to recover later.
- **PROOF:** Publication bias non-response findings showing that investigator self-censorship of null results opposing established findings systematically distorts the retrievable scientific record. ([source](https://en.wikipedia.org/wiki/Publication_bias))

### `BIO-042` — medical_epistemology
- **DON'T:** NEVER reject overwhelming empirical clinical mortality reductions solely because the implied mechanism contradicts established medical paradigms or practitioner status norms.
- **WHEN (Context/Regime):** Evaluating reproducible empirical interventions whose observed effects conflict with entrenched beliefs or professional self-image (e.g., before a formal mechanistic theory is established).
- **WHY IT BREAKS:** The Semmelweis reflex—reflexive rejection of paradigm-threatening evidence for non-medical status reasons such as refusing to believe 'a gentleman's hands' can transmit disease—blocks adoption of life-saving protocols for decades until theory catches up.
- **PROOF:** Rejection of Ignaz Semmelweis's 1847 chlorine hand-washing protocol by fellow physicians despite a ten-fold drop in childbed fever mortality, twenty years before germ theory. ([source](https://en.wikipedia.org/wiki/Semmelweis_reflex))

### `BIO-043` — sleep_immunology_nk_cells
- **DON'T:** Do not restrict sleep to 4 hours even for a single night under the assumption that short-term sleep loss leaves immune surveillance intact.
- **WHEN (Context/Regime):** Curtailing sleep duration to 4 hours for even one night.
- **WHY IT BREAKS:** A single 4-hour night triggers a 70% reduction in natural killer (NK) cell activity—the immune agents responsible for identifying and destroying cancerous tumor masses—producing an acute state of immune deficiency.
- **PROOF:** Matthew Walker ("Sleep Is Your Superpower" TED talk) cites a single-night 4-hour sleep-restriction experiment showing a 70% drop in natural killer cell activity, alongside links to bowel, prostate, and breast cancers. ([source](https://www.youtube.com/watch?v=5MuIMqhT8DM))

### `BIO-044` — sleep_neuroscience_memory_encoding
- **DON'T:** Do not pull an all-nighter or skip a night of sleep before attempting to learn new factual material or take an exam.
- **WHEN (Context/Regime):** Prior to encoding new declarative facts or studying for an exam by substituting sleep with wakeful cramming.
- **WHY IT BREAKS:** Sleep before learning is required to clear and prime hippocampal memory circuits like a dry sponge; without sleep, memory circuits become waterlogged and cannot absorb new information, causing a 40% drop in the brain's ability to form new memories.
- **PROOF:** Matthew Walker ("Sleep Is Your Superpower" TED talk) MRI learning study comparing an 8-hour sleep group against a supervised full-night sleep-deprivation group (no naps or caffeine), which measured a 40% deficit in new fact acquisition the following day. ([source](https://www.youtube.com/watch?v=5MuIMqhT8DM))

### `BIO-045` — sleep_pharmacology_architecture
- **DON'T:** Do not rely on sleeping pills to restore deep-sleep memory consolidation or treat age- or Alzheimer's-related deep-sleep decline.
- **WHEN (Context/Regime):** Attempting to recover deep non-REM slow-wave sleep and memory transfer capacity in aging or cognitive-decline contexts.
- **WHY IT BREAKS:** Memory consolidation relies on coordinated deep-sleep slow brainwaves paired with sleep spindles to transfer memories from a vulnerable short-term reservoir to permanent long-term storage; sleeping pills act as blunt instruments that do not generate naturalistic sleep brainwave architecture.
- **PROOF:** Matthew Walker ("Sleep Is Your Superpower" TED talk) states his sleep center avoids sleeping pills for restoring deep-sleep memory consolidation in aging and dementia, pursuing direct current brain stimulation instead. ([source](https://www.youtube.com/watch?v=5MuIMqhT8DM))

### `BIO-046` — sleep_transcriptomics
- **DON'T:** Do not restrict sleep to 6 hours per night for a week assuming genetic/transcriptional regulation remains unaffected.
- **WHEN (Context/Regime):** Sustaining 6 hours of sleep per night across seven consecutive days in otherwise healthy adults.
- **WHY IT BREAKS:** Week-long mild sleep restriction alters and erodes the baseline gene activity profile relative to full sleep in the same individuals, disrupting downstream biological regulation.
- **PROOF:** Matthew Walker ("Sleep Is Your Superpower" TED talk) cites a within-subject human study limiting healthy adults to 6 hours of sleep per night for one week and measuring significant changes in their gene activity profiles compared to adequate sleep. ([source](https://www.youtube.com/watch?v=5MuIMqhT8DM))
