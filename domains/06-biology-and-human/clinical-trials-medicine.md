# Clinical Trials & Medicine (`61` constraints)

> Terminated Phase 3 trials, FDA drug recalls, surrogate endpoints & biases  
> Pillar: [Biology, Medicine & Human Dynamics](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (28)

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

## Tier A — Empirical Failure Modes & Postmortems (26)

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

## Tier B — Behavioral, Cognitive & Social Mechanics (7)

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
