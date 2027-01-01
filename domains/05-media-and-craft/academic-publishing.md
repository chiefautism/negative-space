# Academic Research & Peer Review (`88` walls · `16` code-provable [18.2%] · `72` informal-only · `19` Diamond S3)

> HARKing, predatory journals, salami slicing, paper mills & replication crises  
> Pillar: [Media, Communication & Craft](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (41)

### `ACAD-095` — statistical_inference_hypothesis_testing (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER equate a p < 0.05 significance threshold with a 5% false-positive rate in published findings or rely on it for low-prior hypotheses.
- **WHEN:** When evaluating or publishing studies in exploratory fields where true relationships represent a small fraction (e.g. 10%) of tested hypotheses.
- **WHY:** With 1,000 hypotheses (100 true, 900 false) at 80% power and alpha = 0.05, experiments yield 80 true positives alongside 45 false positives, making over one-third of positive results false—and far worse when journals suppress null results or prior probability is near zero.
- **PROOF:** Veritasium ("Is Most Published Research Wrong?") citing John Ioannidis's 2005 "Why Most Published Research Findings Are False" and Daryl Bem's 2011 precognition study (p = 0.01 for 53% hit rate on erotic images). ([source](https://www.youtube.com/watch?v=42QuXLucH3Q))

### `ACAD-153` — power_analysis_replication (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT size a replication study using the observed effect size from an exploratory p<0.05 study as the true population effect
- **WHEN:** An author or replicator plugs an initial published effect size from a small or non-preregistered study directly into a power calculator to design a confirmatory follow-up.
- **WHY:** Conditioning publication on crossing p<0.05 in low-power or data-contingent designs selectively filters for massive upward random-error spikes (Winner's Curse / Type M exaggeration), making a "99%-powered" replication severely underpowered against the true effect (or null).
- **PROOF:** Gelman & Loken (2013, Section 4.3) cite Nosek, Spies & Motyl (2013), who found a large statistically significant link between perceptual judgment and political attitudes, powered a large pre-registered replication at >99% based on that initial effect size, and obtained p = .59 in the replication. ([source](https://sites.stat.columbia.edu/gelman/research/unpublished/p_hacking.pdf))

### `ACAD-154` — causal_inference_selection_bias (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER estimate population risk-factor associations inside hospitalized or symptom-tested clinical cohorts without modeling selection as a collider
- **WHEN:** Researchers analyze thousands of electronic health records restricted to patients tested for or admitted with a disease, assuming large clinical sample size prevents distortion.
- **WHY:** When both the risk factor (e.g., smoking-related illness, age, obesity) and the target infection independently cause hospitalization or testing, restricting analysis to tested/hospitalized patients conditions on a common effect (collider), opening a spurious negative backdoor path (Berkson's paradox) that can attenuate, invent, or reverse true associations.
- **PROOF:** Herbert, Griffith, Hemani & Zuccolo (2020, Significance 17(4):6–7, PMC10016947) document that early hospitalized COVID-19 cohorts showed ~8% smokers vs 26% (China) and 19% (Italy) in the general population, and show in UK Biobank (ages 40–69) that age and obesity correlate at r = +0.02 in the general cohort (N=17,613) but flip to r = -0.12 in the COVID-tested subsample (N=5,871). ([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC10016947/))

### `ACAD-158` — scientific_competition_ppv (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT assume that hot research fields with many independent competing teams produce more reliable solitary p<0.05 findings than uncrowded fields
- **WHEN:** Multiple independent labs race to publish first on a fashionable question and one team announces a single statistically significant p<0.05 breakthrough.
- **WHY:** Globalized parallel testing multiplies the effective denominator of trials across teams (only requiring one team's noise to cross p<0.05) while intense publication pressure simultaneously escalates bias u and rewards rapid extreme claims followed by counter-claims rather than cumulative confirmation.
- **PROOF:** Ioannidis (2005, PLOS Medicine 2(8):e124, Box 1 & Corollary 6) models 100,000 genetic polymorphisms (10 true, R=10^-4, 60% power, α=0.05): a solitary p<0.05 finding has PPV = 12×10^-4 in a single unbiased study, drops to 4.4×10^-4 under bias u=0.10, and collapses 8-fold to 1.5×10^-4 with zero bias when 10 independent teams test the same hypotheses—driving the Proteus phenomenon of extreme claims rapidly followed by opposite refutations. ([source](https://buster.zibmt.uni-ulm.de/static/Dokumente/DPV/DPV-Wiss-False-Research-Findings.pdf))

### `ACAD-159` — meta_analysis_evidence_synthesis (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER pool small inconclusive studies in a meta-analysis expecting aggregation to rescue low pre-study odds and analytic bias into a true finding
- **WHEN:** Reviewers synthesize numerous underpowered, exploratory, or early-phase studies via meta-analysis to "overcome" individual studies' lack of statistical power.
- **WHY:** Unlike combining large, low-bias randomized trials with high pre-study odds, meta-analyzing inconclusive studies compounds bias u across all constituent flexible designs without raising pre-study odds R, yielding a precise-looking summary whose false-positive probability still exceeds 50%.
- **PROOF:** Ioannidis (2005, PLOS Medicine 2(8):e124, Table 4) contrasts a confirmatory meta-analysis of good RCTs (power 0.95, R=2:1, u=0.30, PPV=0.85) against pooling small inconclusive studies with R<=1:3 (more likely false than true), adequately powered exploratory epidemiology (power 0.80, R=1:10, u=0.30, PPV=0.20), and massive discovery testing (power 0.20, R=1:1,000, u=0.80, PPV=0.0010). ([source](https://buster.zibmt.uni-ulm.de/static/Dokumente/DPV/DPV-Wiss-False-Research-Findings.pdf))

### `ACAD-160` — outlier_detection_variance_compression (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER apply aggressive automated outlier deletion like Studentised Residuals before variance-sensitive F-tests for bioassay parallelism without expecting inflated test failures
- **WHEN:** An analyst removes multiple high-residual replicates automatically to "clean" noisy dose-response curves prior to running a system-suitability F-test for parallelism.
- **WHY:** Over-sensitive deletion preferentially strips legitimate high-variance tails alongside any true error, artificially shrinking the residual-variance denominator and tightening confidence intervals—which makes truly parallel curves appear significantly non-parallel under an F-test.
- **PROOF:** Bryan & Segall (Quantics Biostatistics, 1,000 simulated truly parallel 6-dose × 3-replicate bioassays with one ±5σ outlier) found Studentised Residuals (|ESR|>3) deleted D>1 points in 34.1% of assays (vs 3.41% for Grubbs p<0.05), compressing Geomean(PF) from 1.81 to 1.73 and inflating F-test parallelism failures from the nominal 1% to ~6% (94.1% pass) for SR and ~12% (88.2% pass) for Grubbs. ([source](https://www.quantics.co.uk/blog/outliers-2/))

### `ACAD-070` — misconduct_investigation_disclosure (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume university officials who defeat federal § 1983 due process claims in a grant-plagiarism non-renewal are insulated from state-law fraud-by-omission liability.
- **WHEN:** When university administrators investigate intra-institutional grant-plagiarism allegations and execute a faculty contract non-renewal.
- **WHY:** Even when federal constitutional due process claims under 42 U.S.C. § 1983 fail at the pleading stage, omitting or concealing material facts during the plagiarism investigation or non-renewal process keeps state-law fraud-by-omission claims viable against university officials past dismissal on appeal.
- **PROOF:** C. Helm v. Allison Ratterman, No. 17-6367 (6th Cir. June 18, 2019): While affirming dismissal of Dr. Helm's 42 U.S.C. § 1983 due process claims against University of Louisville officials, the Sixth Circuit reversed dismissal of his state-law fraud-by-omission and remaining state-law claims and remanded for further proceedings. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACAD-076` — academic_plagiarism_whistleblower_litigation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on a federal First Amendment damages suit against public university officials or trustees to remedy retaliation after reporting colleague plagiarism.
- **WHEN:** When a faculty member at a US public university reports alleged colleague plagiarism and seeks monetary damages after receiving a terminal contract or non-renewal.
- **WHY:** In federal civil rights litigation against public university actors, Eleventh Amendment immunity shields state university defendants from suit while department chairs can invoke qualified immunity against First Amendment damages claims, leaving the whistleblower without damages relief and forcing a mid-litigation theory change.
- **PROOF:** Feldman v. Ho, 171 F.3d 494 (7th Cir. 1999), citing interlocutory appeal Feldman v. Bahn, 12 F.3d 730 (7th Cir. 1993) (holding some university defendants protected by the Eleventh Amendment and department chair Chung-Wu Ho immune from damages on a First Amendment claim). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACAD-099` — particle_physics_blind_analysis (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT cut, filter, and analyze experimental data unblinded while knowing the expected signal and data-generation pipeline, even at a 5-sigma threshold.
- **WHEN:** When searching for rare or novel signals in complex detector datasets where selection cuts can inadvertently sculpt background noise into peaks.
- **WHY:** Even a 5-sigma bar (1 in 3.5 million false-positive chance) fails when unblinded analysts tune selection cuts toward expected results; expectation bias can manufacture a coherent illusion across multiple labs that vanishes completely under higher-power blinded replication.
- **PROOF:** Veritasium ("Is Most Published Research Wrong?") citing the 2002 Theta-plus pentaquark false discovery, which triggered 11 confirming experiments and papers every other day before higher-power runs found zero trace. ([source](https://www.youtube.com/watch?v=42QuXLucH3Q))

### `ACAD-129` — pod_returnable_chargeback_math (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER set a Print-on-Demand book to Returnable at a 55% wholesale discount without confirmed pre-orders or active bookstore sell-through backing
- **WHEN:** When configuring wholesale discount and returnability flags on IngramSpark or POD trade distribution platforms
- **WHY:** Book returns are billed as full wholesale-price chargebacks rather than zeroed-out reversals; because a sale nets only wholesale minus printing and access fees, a single returned copy destroys the profit of 2.7 to nearly 4 prior sales and pushes balances negative.
- **PROOF:** IngramSpark unit economics on a $16.99 paperback at 55% discount ($7.65 wholesale, $3.15 print cost, ~$2.81 net compensation): a 'Yes-Destroy' return charges back $7.65 (wiping out ~2.7 sales), while 'Yes-Deliver' adds ~$3.00+ shipping ($10.65 total, wiping out ~3.8 sales). ([source](https://podvector.ai/articles/products-and-print-methods/paper-goods-journals-and-books/ingramspark-print-on-demand-pricing))

### `ACAD-155` — epidemiological_confounding (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER infer a biological protective mechanism from replicated observational negative associations without ruling out differential symptom-triggered testing behavior
- **WHEN:** Multiple independent observational cohorts replicate an unexpected negative correlation between a chronic exposure (e.g., smoking) and an acute diagnosis, prompting biological-protection hypotheses.
- **WHY:** Chronic exposure itself masks acute prodromal symptoms—smokers attributing a mild cough to smoking seek fewer diagnostic tests—so repeated non-randomized cohorts faithfully reproduce the exact same ascertainment artifact unless tested against a non-symptomatic proxy (snus) or representative sampling.
- **PROOF:** Peña / Tobrisk-CoV Consortium (2022, Springer Nature) tested nicotine's supposed protection against COVID-19 using Finnish population surveys comparing cigarettes against smokeless snus (high nicotine, no combustion): while pre-vaccination daily smokers showed lower observed COVID-19 risk, snus users had a 68% higher risk of COVID-19 than non-users, refuting nicotine protection. ([source](https://communities.springernature.com/posts/the-covid-19-smoking-paradox-an-unsolved-puzzle))

### `ACAD-161` — forensic_methodology_validation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat closed-set matching studies as empirical proof of a forensic method's false-positive error rate
- **WHEN:** When validating subjective feature-comparison disciplines (firearms, toolmarks, or bitemarks) using test kits where every questioned item has a known source in the reference set
- **WHY:** When examiners infer or know that every questioned specimen matches one of the supplied standards, process-of-elimination matching artificially suppresses inconclusive and false-positive errors by two orders of magnitude relative to real-world open-set casework where the true source may be absent.
- **PROOF:** PCAST 2016 Report Table 2: across four closed-set firearms studies (Brundage 1998, Hamby 2009, Fadul 2013, Stroman 2014), 10,230 comparisons yielded only 2 false positives and 23 inconclusives, whereas the open-set 2014 Ames Laboratory black-box study (218 AFTE examiners, 2,178 different-source comparisons) measured a 1 in 66 false-positive rate (upper 95% bound 1 in 46) and 33.7% inconclusives—roughly 100-fold higher. ([source](https://obamawhitehouse.archives.gov/blog/2016/09/20/pcast-releases-report-forensic-science-criminal-courts))

### `ACAD-133` — spreadsheet_data_forensics (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER trust an .xlsx dataset's visible row sort order without unzipping the workbook and auditing xl/calcChain.xml formula evaluation order.
- **WHEN:** Auditing published Excel datasets containing formulas that appear sorted by condition and participant ID.
- **WHY:** Dragging or moving a row in Excel changes its visible sheet position without rewriting its sequence in xl/calcChain.xml, which preserves the original calculation creation order and exposes rows manually shifted between experimental conditions.
- **PROOF:** In Data Colada [109] on Shu, Mazar, Gino, Ariely, & Bazerman (2012) Study 1 (N=101), unzipping the OSF .xlsx revealed row 70 (Condition 2, ID #7) sat between rows 3 and 4 (Condition 0, IDs #3 and #10) in xl/calcChain.xml, exposing manual cross-condition row tampering where the 8 flagged rows alone produced t(6)=21.92 on commuting claims and t(6)=4.48 (p=.004) on puzzle over-reporting. ([source](https://datacolada.org/109))

### `ACAD-097` — sequential_sampling_p_hacking (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT peek at interim p-values near 0.05, collect just a few more data points, and stop sampling the moment p drops below 0.05.
- **WHEN:** When running data collection without a fixed, pre-committed sample size and inspecting statistical significance mid-experiment.
- **WHY:** Researchers assume extra samples can only strengthen a real effect, but numerical simulations prove random fluctuations drift across 0.05 repeatedly; stopping right when p crosses below 0.05 turns random walks into permanent false positives.
- **PROOF:** Veritasium ("Is Most Published Research Wrong?") detailing sequential optional-stopping simulations on near-threshold p-values. ([source](https://www.youtube.com/watch?v=42QuXLucH3Q))

### `ACAD-098` — statistical_analysis_researcher_degrees_of_freedom (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER combine flexible post-hoc analysis tweaks—such as adding covariates like gender, dropping one of three conditions, and optional stopping—under p < 0.05.
- **WHEN:** When analyzing experimental datasets that fail to reach significance under the initial primary model and exploring alternative cuts of the data.
- **WHY:** Stacking just three common analytical flexibility choices—controlling for gender, dropping one experimental condition, and collecting/stopping flexibly—inflates the cumulative probability of a false positive from 5% to over 60% at p < 0.05.
- **PROOF:** Veritasium ("Is Most Published Research Wrong?") reporting simulation results on combining optional stopping, gender covariate adjustment, and condition dropping. ([source](https://www.youtube.com/watch?v=42QuXLucH3Q))

### `ACAD-149` — experimental_design_stopping_rules (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER peek at interim p-values to decide whether to collect more subjects or stop data collection early without a pre-registered sequential boundary
- **WHEN:** A researcher checks significance at n=10–20 per cell and adds "just 10 more" participants when p sits near 0.06–0.10, assuming extra data can only reduce false positives.
- **WHY:** Optional stopping creates an asymmetric random walk that freezes whenever noise briefly crosses p<=0.05; moreover, as shown in Figure 2 of Simmons et al., p-values under the null routinely wander below 0.05 at small n and bounce back above 0.05 with larger n, invalidating the belief that small-n significance persists at larger n.
- **PROOF:** Simmons, Nelson & Simonsohn (2011, Psychological Science 22(11)) simulated starting at n=10 per cell and testing every 1 additional observation up to n=50: false positives jumped from 5% to 22.1% (17.0% starting at n=20), and adding 10 observations once to n=20 raised false positives to 7.7% (~50% relative jump), while ~70% of surveyed behavioral scientists admitted doing so (John et al., 2011). ([source](https://dmg5c1valy4me.cloudfront.net/wp-content/uploads/2020/09/08145800/simmons-nelson-simonsohn-false_positive_statistics-psycholsci2011.pdf))

### `ACAD-150` — statistical_modeling_covariates (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER report ANCOVA or regression results with post-hoc demographic covariates without simultaneously reporting the unadjusted covariate-free analysis
- **WHEN:** An experimenter collects multiple background items in a randomized study and selects one covariate in ANCOVA "to reduce error variance" after seeing raw group means miss p<0.05.
- **WHY:** Although standard textbooks advise adding covariates to boost precision, choosing among collected covariates post-hoc turns error-variance reduction into degree-of-freedom shopping; combining covariate flexibility with two DVs, +10 observations, and dropping 1 of 3 conditions drives the false-positive rate to 60.7% (21.5% at p<0.01).
- **PROOF:** In Simmons, Nelson & Simonsohn (2011, Table 1, 15,000 simulations), flexibility to include a 50%-split covariate or its treatment interaction inflated p<0.05 false positives from 5% to 11.7%; in Study 2 (N=20 reported), controlling for father's age made listeners to "When I'm Sixty-Four" appear 1.4 years younger by birth date (20.1 vs 21.5 yrs, F(1,17)=4.92, p=.040), whereas without the covariate p=.33. ([source](https://dmg5c1valy4me.cloudfront.net/wp-content/uploads/2020/09/08145800/simmons-nelson-simonsohn-false_positive_statistics-psycholsci2011.pdf))

### `ACAD-152` — interaction_effects_power (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER interpret a statistically significant subgroup interaction in the absence of a main effect as a refined discovery in noisy small-sample data
- **WHEN:** A small or noisy study misses p<0.05 on its primary main effect and pivots to a demographic or condition interaction (e.g., effect holds in subgroup A or reverses between A and B).
- **WHY:** Interactions require substantially larger samples (roughly 4× the variance of main effects) and are rarely adjusted for confounder-by-moderator interactions; in low-power regimes, noise easily mimics opposite subgroup slopes while post-hoc theory readily rationalizes any sign or subgroup pattern.
- **PROOF:** Gelman & Loken (2013) analyze Petersen et al. (2013), who found no main effect of arm circumference on redistribution but reported an arm-circumference × SES interaction without adjusting for age × SES (and dropped 2 US scale items to lift α to .72, using a 2-item α=.65 subscale in Argentina), and Durante et al. (2013), who claimed an implausible ~20-percentage-point ovulation swing in presidential vote split between single and married women. ([source](https://sites.stat.columbia.edu/gelman/research/unpublished/p_hacking.pdf))

### `ACAD-156` — observational_cohort_time_bias (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER start the follow-up clock at cohort entry or admission for exposures defined by post-baseline events like prescriptions, transplants, or hospital discharge
- **WHEN:** An observational cohort study compares patients who ever receive a treatment or surgery during follow-up against untreated patients starting from index diagnosis or admission.
- **WHY:** Because patients cannot experience the endpoint (death, or readmission before discharge) during the waiting period before qualifying as "exposed," crediting that guaranteed event-free "immortal time" to the treated group mechanically depresses treated event rates regardless of true drug efficacy.
- **PROOF:** Oxford CEBM ("Immortal time bias", citing Gail 1972 heart transplants; Suissa 2007 Pharmacoepidemiology & Drug Safety 16:241–249; Lucas et al. 2014 JAMA Surgery 149:875–877) documents how misclassifying pre-transplant wait time, pre-prescription intervals, or inpatient stays (where a 4-week stay leaves only ~2 days at risk for 30-day readmission) manufactures illusory survival and readmission benefits. ([source](https://ora.ox.ac.uk/objects/uuid:c468ddee-de0d-4f92-b5d1-21086f213444/files/r3r074v35p))

### `ACAD-065` — retraction_public_records_exposure (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume postpublication correspondence with academic journals and university officials over retracted papers is shielded from public-records disclosure at a public institution.
- **WHEN:** When a public-university researcher has articles retracted by journals over plagiarism or citation concerns and a watchdog files a public-records request.
- **WHY:** Postpublication communications between a public-university faculty member, university administrators, and academic journals are targeted under state public-records laws (California Public Records Act, Gov. Code § 7920.000 et seq.), and suing the university and watchdog to enjoin disclosure triggers anti-SLAPP motions capable of reversing trial-court protective orders on appeal.
- **PROOF:** Iloh v. Regents of the University of California, No. G061238 (Cal. Ct. App. Aug. 24, 2023): After journals retracted UCI professor Constance Iloh's papers for possible plagiarism or inaccurate citation references, the Center for Scientific Integrity requested her postpublication communications via CPRA and moved to strike her anti-disclosure petition under anti-SLAPP, winning appellate reversal and remand. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACAD-066` — post_award_degree_revocation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a conferred graduate degree is immune from administrative revocation for thesis data fabrication or requires a judicial lawsuit to rescind.
- **WHEN:** When post-graduation evidence emerges that a degree holder fabricated underlying research data in a master's or doctoral thesis.
- **WHY:** Public university governing boards (such as the University of Michigan Board of Regents) retain administrative authority under state law to rescind an already-awarded degree procured by thesis fraud without filing a court proceeding, stripping the academic credential retroactively once fraud is established.
- **PROOF:** Crook v. Baker, 813 F.2d 88 (6th Cir. 1987): University of Michigan Board of Regents rescinded Wilson W. Crook III's already-awarded Master of Science degree after discovering fabricated data in his thesis; Sixth Circuit vacated district court relief and held the Regents had authority to revoke the degree. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACAD-067` — academic_misconduct_due_process (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER revoke a conferred academic degree for thesis fraud without disclosing supporting documents, permitting a written reply, and holding a committee hearing with counsel.
- **WHEN:** When a public university investigates and adjudicates post-award thesis data fabrication charges that can result in degree rescission.
- **WHY:** Although an ad hoc faculty committee need not itself recommend the revocation penalty before intermediate authorities and the governing board act on the fraud finding, omitting document disclosure, reply opportunity, or a formal hearing with counsel invites due process invalidation—whereas providing them defeats § 1983 and injunctive challenges.
- **PROOF:** Crook v. Baker, 813 F.2d 88 (6th Cir. 1987): An Ad Hoc Disciplinary Committee furnished Crook with supporting fraud documents, received his written reply, and held a hearing where he was accompanied by his attorney before the Regents rescinded his M.S. degree; Sixth Circuit held the procedure satisfied due process. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACAD-072` — journalism_fair_use_summary_judgment (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on a fair-use defense for one concededly lifted passage to win summary judgment when the article also exhibits multiple similarities of expression to the source book.
- **WHEN:** When a magazine or news publisher concedes access to a copyrighted book, admits quoting one passage as fair use, and faces claims over additional similar expressions.
- **WHY:** Conceded access paired with an admitted quotation and multiple similarities of expression creates triable factual disputes over where the expressions originated and whether the borrowing exceeded fair use, defeating summary judgment and forcing the publisher into trial.
- **PROOF:** Winwar v. Time, Inc. (S.D.N.Y. Mar. 14, 1949): Time conceded access to "George Sand & Her Times" and admitted taking one passage under fair use while exhibiting additional similarities of expression; District Judge Goddard denied summary judgment so origination and fair use would be determined at trial. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACAD-073` — narrative_vs_scientific_plagiarism (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER invoke the scientific-principle stereotyped-language plagiarism defense to excuse similar phrasing borrowed from an historical narrative or non-technical book.
- **WHEN:** When a journalist or publisher defends against copyright-infringement or plagiarism allegations arising from an historical narrative rather than a scientific treatise.
- **WHY:** Unlike expressions of scientific principles that must necessarily be stated in more or less stereotyped language (where Ricker v. General Electric Co. weakens the plagiarism inference), historical narratives allow broad expressive variety, leaving similarities of expression fully exposed to plagiarism liability.
- **PROOF:** Winwar v. Time, Inc. (S.D.N.Y. Mar. 14, 1949): Court distinguished Ricker v. General Electric Co., 162 F.2d 141 (2d Cir.), holding that Ricker's rule weakening the inference of plagiarism for scientific principles necessarily stated in stereotyped language does not apply to an historical narrative ("George Sand & Her Times"). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACAD-074` — investigative_journalism_prepublication (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER send pre-publication letters repeating third-party fraud accusations to a researcher's employer and ignore counsel's requests for supporting sources before publishing.
- **WHEN:** When an investigative reporter prepares a scientific-misconduct article quoting peer accusations and solicits comment from the researcher and employing university.
- **WHY:** Sending urgent letterhead questions repeating third-party claims of knowing scientific misconduct and fraud to both the researcher and their institution, while failing across three rounds of correspondence to substantiate claims or answer counsel's requests to cite inaccuracies before front-page publication, directly precipitates federal defamation litigation.
- **PROOF:** Croce v. N.Y. Times Co. (S.D. Ohio Nov. 6, 2018): Reporter James Glanz sent Ohio State and Dr. Carlo Croce a 25-paragraph letterhead inquiry quoting Dr. Sanders's scientific-misconduct and fraud accusation, left three rounds of counsel requests for supporting information unanswered, and published front-page articles triggering federal defamation claims. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACAD-075` — editorial_submission_quarantine (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER retain an unoptioned manuscript in company files or circulate a mimeographed synopsis review to staff writers after declining the purchase option.
- **WHEN:** When a publisher or studio reviews a commissioned or submitted story under an option agreement stating that non-exercise confers no right, title, or interest.
- **WHY:** Keeping the unoptioned synopsis and full script in corporate files and distributing a lot-wide mimeographed review across staff writers and producers establishes corporate access and internal dissemination, exposing the publisher or studio to a jury damages award for plagiarism and unauthorized use of literary property.
- **PROOF:** Burtis v. Universal Pictures Co., Inc., 40 Cal. 2d 823 (Cal. 1953): Universal declined a $3,250 purchase option on Burtis's 20,000-word "Manhattan Masquerade" under a "no right, title or interest" clause, retained the synopsis and script in its files, circulated a mimeographed review to all writers and producers on the lot, and suffered a jury damages verdict for unauthorized use of literary property. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACAD-077` — academic_authorship_dispute_litigation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT initiate First Amendment retaliation litigation over false joint-authorship or plagiarism disputes assuming a fast resolution within an academic career timeline.
- **WHEN:** When an untenured assistant professor challenges a spring non-renewal or terminal contract tied to internal accusations of colleague plagiarism or false joint-paper authorship.
- **WHY:** Interlocutory immunity appeals and forced post-immunity theory recasting stretch academic retaliation suits far beyond the underlying appointment; here litigation outlasted the plaintiff's four-year faculty stint by more than double, running from a spring 1990 non-renewal to a March 1999 appellate decision.
- **PROOF:** Feldman v. Ho, 171 F.3d 494 (7th Cir. 1999) (noting First Amendment litigation over Marcus Feldman's spring 1990 non-renewal after four years of teaching lasted twice as long as his University stint, forcing him to recast his claim from plagiarism protection to a colleague's false joint-authorship claim). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ACAD-131` — apc_guest_editor_papermill_delisting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER scale Open-Access APC journal revenue through unvetted external guest-edited special issues without centralized peer-review integrity controls
- **WHEN:** When operating or acquiring APC-funded open-access academic journals dependent on special-issue volume growth
- **WHY:** Paper mills exploit compromised guest editors to flood special issues with fabricated papers for fast APC fees; subsequent Clarivate Web of Science delisting destroys impact-factor demand while mass retractions halt publishing pipelines and trigger massive goodwill impairments.
- **PROOF:** John Wiley & Sons' $298M Hindawi acquisition collapse (2022-2024): paper-mill infiltration forced >11,000 retractions, Clarivate Web of Science delisting of 19+ journals, $35M-$40M annual APC revenue losses ($18M in one quarter), $104M goodwill write-down plus $44M impairment, and brand retirement. ([source](https://retractionwatch.com/2023/04/05/wiley-and-hindawi-to-retract-1200-more-papers-for-compromised-peer-review/))

### `ACAD-132` — zero_embargo_subscription_cliff (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER underwrite academic journal subscription renewals on a 12-month paywall embargo moat for federally funded research papers
- **WHEN:** When pricing hybrid journal library subscriptions or valuing STM publisher backfiles reliant on public-grant research
- **WHY:** The 2022 OSTP Nelson Memo eliminated the 12-month embargo grace period in favor of zero-embargo public availability upon publication, erasing the temporary paywall exclusivity that historically forced university libraries to renew hybrid subscriptions.
- **PROOF:** White House Office of Science and Technology Policy (OSTP) August 2022 Nelson Memo superseding the 2013 Holdren Memo's 12-month embargo rule to require immediate zero-embargo public access across U.S. federal funding agencies. ([source](https://axial.acs.org/publishing/immediate-public-access-to-research-what-it-means-for-authors))

### `ACAD-139` — peer_review_security (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely solely on identity verification of Special Issue guest editors to defend a journal against paper-mill capture.
- **WHEN:** Approving Special Issue proposals and vetting external guest editors in open-access or hybrid publishing workflows.
- **WHY:** Paper mills deploy real researchers whose publication credentials are superficially legitimate—often built on prior mill papers—or impersonate scholars, using broad catch-all Special Issue scopes to bypass permanent editorial boards at scale.
- **PROOF:** After Hindawi retracted >8,000 paper-mill Special Issue articles in 2023 and banned "several hundred" guest editors (Retraction Watch, Dec 19, 2023), Jennifer Byrne warned guest editors can carry convincing CVs padded by paper-mill papers and catch-all topics invite mills, while Adam Day's Papermill Alarm still spotted mill papers after Special Issues resumed. ([source](https://retractionwatch.com/2023/12/19/hindawi-reveals-process-for-retracting-more-than-8000-paper-mill-articles/))

### `ACAD-141` — bibliometric_forensics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a paper is peer-reviewed or from an authentic journal because it appears in Scopus, WHO libraries, or a reputable journal's reference list.
- **WHEN:** Curating literature reviews, building RAG corpora, or verifying references from major citation databases.
- **WHY:** Hijacked journals clone established ISSNs and infiltrate Scopus ("indexjacking"), triggering "citejacking" where legitimate authors and automated aggregators unwittingly cite and legitimize fabricated pseudo-articles.
- **PROOF:** Abalkina, Cabanac, Labbé, & Magazinov (Peer Review Congress, 2022) screened 12 hijacked journals in Dimensions (Jan 2021–Jan 2022) and found 828 of 1,421 citing articles (58.3%) in Norwegian-Register reputable journals across 67 publishers cited hijacked articles (~2/day); Abalkina (FU Berlin, 2022) also found ~400 hijacked-journal papers inside the WHO COVID-19 library. ([source](https://peerreviewcongress.org/abstract/improper-legitimization-of-hijacked-journals-through-citations))

### `ACAD-144` — lab_data_custody (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER co-author or supervise empirical papers in which a single senior collaborator controls questionnaire delivery, raw-data collection, and coding off-site while delivering pre-cleaned spreadsheets alongside expected-findings tables.
- **WHEN:** When a principal investigator or dean claims exclusive external contacts (such as schools) and executes data collection and raw storage alone.
- **WHY:** Organizational separation between hypothesis design and raw data collection eliminates every natural audit trail—allowing blank questionnaires to be discarded while fictitious datasets tuned to pre-written tables of expected findings pass undetected through unsuspecting PhD students and co-authors.
- **PROOF:** Levelt, Noort & Drenth Committees 'Flawed Science' Final Report (Nov 28, 2012): Diederik Stapel committed established fraud across 55 publications (34 at Tilburg, 13 NWO Pioneer-funded) and tainted 3 Tilburg PhD dissertations by claiming exclusive school access, dumping questionnaires, and typing synthetic datasets directly against expected-result tables. ([source](https://www.tilburguniversity.edu/sites/default/files/download/Final%20report%20Flawed%20Science_2.pdf))

### `ACAD-157` — biological_reagent_provenance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on cell-line provenance names or existing literature citations without STR-profiling stocks and cross-checking ICLAC registries before publication
- **WHEN:** A lab acquires established cell lines from peers or cites foundational cell-culture literature published years after STR authentication standards were introduced.
- **WHY:** Fast-growing cross-contaminants like HeLa silently overgrow stocks, while unflagged primary papers remain unlabelled after unmasking—so downstream researchers unknowingly compare identical clones against themselves or import misattributed tissue findings across non-biomedical fields incapable of spotting culture errors.
- **PROOF:** Horbach & Halffman (2017, PLOS ONE 12(10):e0186281) tracked 451 unauthenticated ICLAC cell lines across 32,755 primary papers (57% published since 2000; 58 in Feb 2017; >36% US) cited by >500,000 secondary papers (>40,000 in 2016 alone, spilling into psychiatry and engineering), finding 20/22 post-2001 ALVA-31 papers kept using it after it was proved to be PC-3 (including comparing ALVA-31 vs PC-3 as "distinct" types) and 13/15 recent papers on thymic F2-4E5/P1-1A3 lines still treated liver carcinoma as thymus. ([source](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0186281))

### `ACAD-162` — forensic_methodology_validation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT conceal empirical false-association rates behind disclaimers that a method cannot yield "personal identification"
- **WHEN:** When an expert witness testifies that questioned and known samples are "microscopically indistinguishable" while claiming mismatches are a "limitation of the science" rather than errors
- **WHY:** Reframing false associations as mere "limitations" while omitting measured false-association frequencies lets prosecution experts imply strong probative weight without providing jurors any empirical probability of coincidental match.
- **PROOF:** PCAST 2016 critique of DOJ's 2016 hair-examination supporting document and the 2002 FBI mitochondrial DNA study of 170 hair cases: in 9 of 80 cases (11%, or ~1 in 9) where FBI examiners declared hairs microscopically indistinguishable, mtDNA proved they originated from different individuals. ([source](https://obamawhitehouse.archives.gov/blog/2016/09/20/pcast-releases-report-forensic-science-criminal-courts))

### `ACAD-105` — scientific_data_forensics_digit_analysis (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT vet suspect quantitative papers solely on theoretical biological plausibility while skipping terminal-digit distribution checks on decimal measurements.
- **WHEN:** When auditing experimental datasets or high-volume publications under suspicion of manual data fabrication or sculpting.
- **WHY:** Genuine messy experimental measurements produce a nearly flat 0–9 distribution in the final decimal digit, whereas human fabricators subconsciously overuse or avoid specific digits—leaving unmistakable statistical fingerprints even when the biological narrative looks plausible.
- **PROOF:** 台灣民政府影片 ("orz.35.The Algorithm's Mirror: How a Dropout Hacked the Academic Black Box") on Gang's terminal-digit randomness audits exposing dozens of high-profile sculpted-data papers. ([source](https://www.youtube.com/watch?v=AKxEGNcH7n0))

### `ACAD-106` — scientific_data_forensics_consistency (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER overlook cross-checking decimal strings across independent biological or experimental variables when screening high-output papers for fabrication.
- **WHEN:** When reviewing quantitative tables or datasets from labs rushing to hit publication quotas across multiple unrelated assays.
- **WHY:** Researchers fabricating data under quota pressure frequently copy-paste raw numbers between unrelated metrics—producing identical decimal sequences across independent variables like test-subject weight and specific gene expression that cannot occur by chance.
- **PROOF:** 台灣民政府影片 ("orz.35.The Algorithm's Mirror: How a Dropout Hacked the Academic Black Box") showing Gang's cross-scale consistency check catching identical decimal strings shared between subject weight and gene expression. ([source](https://www.youtube.com/watch?v=AKxEGNcH7n0))

### `ACAD-107` — scientific_image_forensics_peer_review (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on naked-eye inspection alone to verify experimental blots, mouse scans, or figure panels for manipulation during peer review.
- **WHEN:** When screening manuscripts containing dense image panels, western/protein blots, or animal scans before acceptance or retraction review.
- **WHY:** Human reviewers routinely miss localized regions that have been cloned, spliced, or mirrored to appear distinct across panels, whereas automated AI visual models scan hundreds of images in seconds and expose manipulations missed by elite journals.
- **PROOF:** 台灣民政府影片 ("orz.35.The Algorithm's Mirror: How a Dropout Hacked the Academic Black Box") documenting Gang's AI visual screening of mouse scans and blots that forced retractions across flagship Nature journals and penalized Tongji University's Dean of Life Sciences. ([source](https://www.youtube.com/watch?v=AKxEGNcH7n0))

### `ACAD-134` — digital_file_forensics (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT accept an OS file-catalog timestamp on an .xlsx file as proof of creation date when it precedes the workbook's internal XML last-modified date.
- **WHEN:** Validating disputed Excel evidence files in research misconduct investigations or civil discovery.
- **WHY:** Saving an .xlsx file updates both the internal Excel timestamp and the OS catalog date, whereas copying updates only the OS catalog date; therefore an OS timestamp older than the internal Excel save date is causally impossible without manual filesystem backdating.
- **PROOF:** In Data Colada [136] citing Julian Ackert's 42-page forensic report (Document #222) in Gino v. Harvard, Gino's "Cover-Up File" showed an internal Excel last-modified date of September 23, 2023 alongside a macOS catalog date of July 17, 2010 (13 years earlier), while macOS Unified Logs recorded a black USB drive (Serial #21013403D7FFA005) overwriting the file at 5:32 PM on September 23, 2023. ([source](https://datacolada.org/136))

### `ACAD-135` — behavioral_survey_forensics (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on OSF-posted analysis spreadsheets without cross-matching row-level free-text participant fingerprints against original Qualtrics raw exports.
- **WHEN:** Auditing published behavioral datasets that combine numeric scale scores with open-ended participant text responses.
- **WHY:** Post-collection tampering of numeric dependent variables leaves idiosyncratic participant essays untouched, producing measurable coherence inversions between text and ratings as well as ungrounded rows absent from raw survey logs.
- **PROOF:** In Data Colada [114] citing Harvard's forensic Exhibits 4 and 5 in Gino v. Harvard, matching essays/reflections ("Gross", "Slimy") in Gino, Kouchaki, & Casciaro (2020) Study 3a against the original Qualtrics export exposed 168 altered observations, and matching Gino, Galinsky, & Kouchaki (2015) Study 4 uncovered 25 unmatched rows yielding p < 1 in 1.1 billion while the original Qualtrics data showed p > .86. ([source](https://datacolada.org/114))

### `ACAD-142` — metadata_forensics (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER trust publication years or author rosters in Scopus or on a journal site without cross-checking Crossref DOI creation timestamps and topic scope.
- **WHEN:** Auditing non-English or specialized journals in Scopus and Web of Science for hijacking or post-publication authorship fraud.
- **WHY:** Hijackers exploit language barriers (e.g., Chinese titles), backdate newly minted papers into historical issues, inject paying co-authors after initial DOI registration, and publish off-discipline articles directly into Scopus profiles.
- **PROOF:** Abalkina (Oct 30, 2026) documented >150 cloned papers indexed in Scopus under Power System Technology (nearly 1 in 5 papers in 2025), 2026-indexed papers already cited in 2025, a Journal of Ballistics paper assigned to a 2019 Scopus issue whose Crossref record was created in 2024, and single-author Crossref papers rewritten to 3 authors on the hijacked site and Scopus. ([source](https://abalkina.com/hijacked-journals-in-scopus-here-we-go-again/))

### `ACAD-145` — lab_data_custody (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER accept an author's local spreadsheet or OSF upload as the authoritative raw dataset when original survey-platform archives (e.g., Qualtrics) still exist.
- **WHEN:** When auditing behavioral experiments for post-hoc manipulation or investigating anomalous response patterns across experimental conditions.
- **WHY:** Manual row edits in Excel leave structural fingerprints—participant IDs falling out of sequence when sorted by condition and ID, or qualitative text contradicting numeric ratings—that only become undeniable when sequestered Qualtrics platform exports are diffed line-by-line against OSF files.
- **PROOF:** Harvard Business School Investigation Committee Report on Francesca Gino (Case RI21-001, March 7, 2023; unsealed 2024): Maidstone Consulting Group compared sequestered Qualtrics archives against OSF/hard-drive files across 4 papers (2012 PNAS, 2014/2015 Psych Science, 2020 JPSP), proving manual edits including 30 'Harvard' year-in-school anomalies and out-of-sort rows flipping a null result to significant. ([source](https://datacolada.org/wp-content/uploads/Harvard-Report-on-Gino.pdf))

## Tier A — Empirical Failure Modes & Postmortems (43)

### `ACAD-101` — experimental_power_replication (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT trust headline effect sizes from underpowered studies with small samples or insensitive measures as representative of true physical or psychological effects.
- **WHEN:** When designing confirmatory studies or translating published preclinical/behavioral findings into follow-on research or applications.
- **WHY:** Underpowered studies miss true effects most of the time and only clear p < 0.05 when random noise exaggerates the effect size, causing independent replications to collapse (effect sizes halved and failure rates of 64% to 89%).
- **PROOF:** Veritasium ("Is Most Published Research Wrong?") citing the Reproducibility Project (only 36% of 100 psychology studies replicated with half the original effect size) and cancer biology verification (only 6 of 53 landmark studies reproduced even with original authors' help). ([source](https://www.youtube.com/watch?v=42QuXLucH3Q))

### `ACAD-128` — medical_research_translation (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER adopt the effect size magnitude reported in an initial significant medical study as the true clinical or biological effect.
- **WHEN:** Translating newly published statistically significant medical findings into guidelines, press coverage, or trial sizing.
- **WHY:** Empirical meta-research shows most claimed statistically significant effects in traditional medical research are either outright false positives or substantially exaggerated in magnitude, causing downstream trials and clinical expectations to fail.
- **PROOF:** John Ioannidis (EQUATORNetwork talk) noted that empirical evaluations consistently show most claimed statistically significant effects in traditional medical research are either false positives or substantially inflated in magnitude. ([source](https://www.youtube.com/watch?v=KEAAHJDNCMQ))

### `ACAD-123` — meta_research_bias_calibration (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat 89%–95% rates of statistically significant findings in an empirical literature as evidence that most claims are true.
- **WHEN:** Surveying applied research, epidemiology, biological, or psychological/psychiatric literatures to judge field-wide reliability.
- **WHY:** Positive-result rates rise monotonically down the hierarchy of sciences—reaching ~95% in psychology/psychiatry and ~90% in applied research—indicating intense selective reporting rather than near-universal true hypotheses.
- **PROOF:** John Ioannidis (EQUATORNetwork talk) cited Daniele Fanelli's PLOS ONE cross-disciplinary analysis (~95% significant in psychology/psychiatry, ~90% in applied research) and a survey of 389 major epidemiological studies where 89% highlighted significant relative risks. ([source](https://www.youtube.com/watch?v=KEAAHJDNCMQ))

### `ACAD-147` — peer_review_editorial (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume closed peer review at flagship journals detects experimental fabrication faster or more reliably than open preprint release paired with reproducible synthesis recipes.
- **WHEN:** When evaluating extraordinary claims in condensed-matter physics or chemistry that depend on synthesizable recipes or specialized high-pressure apparatus.
- **WHY:** Closed peer review inspects curated plots without raw instrument traces or independent synthesis, allowing fabricated claims to survive years of editorial friction; conversely, public recipes let independent labs grow pure controls and settle the claim in weeks.
- **PROOF:** Neil Catton comparative postmortem (Sept 2026): LK-99's July 22, 2023 preprint was refuted in under four weeks (Nature Aug 16, 2023) via open replication and Cu2S/pure-crystal isolation, whereas Ranga Dias's peer-reviewed Nature hydride claims (Oct 2020 & March 2023) took over three years from first paper to University of Rochester's March 2024 misconduct finding. ([source](https://neilcatton.com/writing/room-temperature-superconductor-lk99-replication))

### `ACAD-148` — peer_review_editorial (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT maintain editorial retraction standards that require proving intentional misconduct before withdrawing a paper whose core experimental claim is chemically or physically falsified.
- **WHEN:** When post-publication replications prove a flagship study's data resulted from technical contamination or flawed inference, yet the authors refuse voluntary retraction.
- **WHY:** Restricting involuntary retractions solely to proven fabrication, falsification, or plagiarism leaves demonstrably false flagship papers—and the public myths built around them—un-retracted in the citation graph for over a decade until guidelines expand to cover fatal scientific error.
- **PROOF:** GFAJ-1 Arsenic-Life Science Retraction (2010–2025, Little Big Science Sept 2, 2025): although two 2012 Science papers proved GFAJ-1 DNA contained phosphorus rather than arsenic, the 2010 NASA-press-conference study lacked proven intentional fraud and was only retracted 15 years later after 2019 guideline reforms permitted retraction for 'flawed science.' ([source](https://www.lbscience.org/en/2025/09/02/the-new-life-form-that-never-was/))

### `ACAD-111` — publication_bias_diagnostics (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT rely on a funnel plot alone as bulletproof proof that a meta-analysis or research literature is free from publication bias.
- **WHEN:** When auditing a systematic review or meta-analysis for missing negative studies or file-drawer distortion.
- **WHY:** Although statistical diagnostics like funnel plots help surface asymmetry from unpublished null trials, none of these tests are bulletproof, so an apparently clean plot can still mask suppressed negative trial data or selective outcome reporting.
- **PROOF:** Science Literacy ("5.3 Evaluating Evidence - What Can Go Wrong in Science?", part 1) noting that while statistical tests like the funnel plot exist to detect publication bias, none are bulletproof. ([source](https://www.youtube.com/watch?v=Jgm0P7fsl08))

### `ACAD-127` — meta_analysis_methodology (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT expect cumulative meta-analysis to converge on the truth when non-significant primary results are distorted or left unpublished.
- **WHEN:** Running systematic reviews or cumulative meta-analyses over published biomedical or clinical studies.
- **WHY:** Mertonian self-correction fails when wrong evidence is produced or inconvenient null data is hidden or spun; pooling biased publications locks in spurious associations instead of converging toward the true effect.
- **PROOF:** John Ioannidis (EQUATORNetwork talk) contrasted Robert Merton's cumulative self-correction model against his nutritional and tumor-marker audits, showing suppressed null results distort the pooled published record. ([source](https://www.youtube.com/watch?v=KEAAHJDNCMQ))

### `ACAD-042` — erratum_to_retraction_escalation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume an image error in a published biomedical paper will remain contained as a minor correction or erratum rather than escalating to full retraction.
- **WHEN:** When publishing, peer-reviewing, or citing cancer biology papers containing figure or image anomalies that attract post-publication PubPeer scrutiny.
- **WHY:** Image defects flagged after publication can undermine core figure integrity beyond what a correction can repair, causing editorial notices to be updated to full retraction within months and invalidating any downstream work that relied on the paper.
- **PROOF:** Molecular Cancer paper "Reduced expression of AMPK-β1 during tumor progression enhances the oncogenic capacity of advanced ovarian cancer" (3/6/2014 -> Retracted 8/4/2014; Exact Retraction Reasons: Error in Image; Updated to Retraction; PubPeer linked). ([source](https://doi.org/10.1186/1476-4598-13-49))

### `ACAD-044` — third_party_image_plagiarism_latency (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER delegate figure preparation or experimental image assembly to third-party manuscript services without independent cross-checking against prior published literature.
- **WHEN:** When preparing or reviewing cell and molecular biology manuscripts involving multi-panel experimental figures or pathway assays.
- **WHY:** Third-party involvement frequently introduces plagiarized images from external publications that evade initial peer review, leaving unreliable conclusions in the literature for years until post-publication PubPeer forensics force a delayed retraction.
- **PROOF:** Cancer Cell International paper "TAZ inhibition promotes IL-2-induced apoptosis of hepatocellular carcinoma cells by activating the JNK/F-actin/mitochondrial fission pathway" (8/14/2018 -> Retracted 3/26/2026; Reasons: Concerns/Issues about Third Party Involvement; Euphemisms for Plagiarism; Plagiarism of Image; Unreliable Results and/or Conclusions; PubPeer linked). ([source](https://doi.org/10.1186/S12935-018-0615-Y))

### `ACAD-045` — non_biomedical_image_duplication_blindspot (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT exempt non-biomedical, social-science, or transportation policy submissions from image-duplication screening and third-party involvement checks.
- **WHEN:** When screening or peer-reviewing quantitative policy, criminology, or public-safety manuscripts that include analytical plots or visual figures.
- **WHY:** Assuming image duplication and third-party misconduct occur only in wet-lab biology creates a review blindspot that lets duplicated figures pass into print, only to fail subsequent journal/publisher investigations even when framed with duplication euphemisms.
- **PROOF:** Transportation Research Record paper "Unraveling the Asymmetric Impact of Pandemic Uncertainty on Maritime Crimes: A Comparative Analysis of Ten Maritime Nations" (7/28/2024 -> Retracted 3/31/2026; Reasons: Concerns/Issues about Third Party Involvement; Duplication of/in Image; Euphemisms for Duplication; Investigation by Journal/Publisher). ([source](https://doi.org/10.1177/03611981241258755))

### `ACAD-046` — author_objection_override_on_duplication (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat co-author objections or euphemistic characterization of reused figures and datasets as protection against retraction once duplication is confirmed.
- **WHEN:** When a published infectious-disease or experimental study faces a publisher investigation into duplicated data and duplicated images.
- **WHY:** When journal investigations verify overlapping data and image duplication, editorial boards classify both the underlying data and conclusions as unreliable and enforce full retraction years after publication regardless of author objections.
- **PROOF:** PLoS Pathogens paper "Inhibition of anti-viral stress granule formation by coronavirus endoribonuclease nsp15 ensures efficient virus replication" (2/26/2021 -> Retracted 4/8/2026; Reasons: Duplication of Data; Duplication of/in Image; Euphemisms for Duplication; Investigation by Journal/Publisher; Objections by Author(s); Unreliable Data; Unreliable Results and/or Conclusions). ([source](https://doi.org/10.1371/JOURNAL.PPAT.1008690))

### `ACAD-048` — single_coauthor_data_custody_liability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER co-author or publish a multi-investigator study without independent team verification of raw data and figure panels controlled by a single contributor.
- **WHEN:** When submitting high-impact biochemistry or cell-biology manuscripts where one co-author generates and curates critical figures and datasets.
- **WHY:** Even in flagship journals, peer review cannot detect localized data and image fabrication; if one contributor compromises figure integrity, institutional investigations years later assign individual responsibility yet still retract the entire paper and invalidate nearly a decade of citations.
- **PROOF:** Science paper "NUFIP1 is a ribosome receptor for starvation-induced ribophagy" (4/26/2018 -> Retracted 12/17/2026; Reasons: Concerns/Issues about Data; Concerns/Issues about Image; Investigation by Company/Institution; Unreliable Data; Unreliable Results and/or Conclusions; Notes: Gregory Wyant is assigned responsibility for data and image issues; PubPeer linked). ([source](https://doi.org/10.1126/science.aar2663))

### `ACAD-050` — thesis_extraction_missing_original_data (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER extract a journal manuscript from a dissertation or thesis without preserving and making available the complete original raw data and images.
- **WHEN:** When converting graduate thesis or dissertation chapters into standalone business, technology, or entrepreneurship journal articles.
- **WHY:** Reusing thesis material without verifiable raw records leaves authors unable to substantiate claims during a publisher investigation; the inability to supply original data or images renders the dataset unreliable and forces full retraction.
- **PROOF:** Journal of Innovation and Entrepreneurship paper "Businesses model innovation: a key role in the internationalisation of SMEs in the era of digitalisation" (7/31/2024 -> Retracted 5/7/2026; Reasons: Concerns/Issues about Article; Concerns/Issues about Data; Investigation by Journal/Publisher; Original Data and/or Images not Provided and/or not Available; Taken from Dissertation/Thesis; Unreliable Data). ([source](https://doi.org/10.1186/S13731-024-00391-7))

### `ACAD-053` — compromised_peer_review_authorship_ring (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER accept manuscripts without independently verifying reviewer identities and co-author institutional affiliations against official institutional records.
- **WHEN:** During editorial triage and peer-review assignment for computational or multi-author manuscripts using author-suggested reviewers or unverified institutional email domains.
- **WHY:** Paper-mill and manipulation rings pair fabricated or unverified co-authorships and affiliations with compromised peer review to secure unearned acceptance, which invalidates the review record and triggers publisher retraction years later once the network is uncovered.
- **PROOF:** Triamcinolone Acetonide Produced by Bacillus velezensis YEBBR6 Exerts Antagonistic Activity Against Fusarium oxysporum f. sp. Cubense: A Computational Analysis (Molecular Biotechnology, published 8/9/2023, retracted 10/13/2026 for Compromised Peer Review, Concerns/Issues about Authorship/Affiliation, and Unreliable Results and/or Conclusions). ([source](https://doi.org/10.1007/s12033-023-00797-w))

### `ACAD-055` — computational_docking_image_duplication (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER exempt computational screening, molecular docking, or in-silico visualization figures from pre-publication image-duplication forensic checks.
- **WHEN:** When preparing or peer-reviewing computational biology, virtual screening, or structural docking papers containing rendered multi-panel binding poses or plots.
- **WHY:** Authors and editors often assume image forensics apply only to wet-lab blots or microscopy, yet duplicated rendered figures in computational screening studies are flagged by third-party PubPeer sleuths and invalidate the screening conclusions years later despite author objections.
- **PROOF:** Blue Biotechnology: Computational Screening of Sarcophyton Cembranoid Diterpenes for SARS-CoV-2 Main Protease Inhibition (Marine Drugs, published 7/13/2021, retracted 12/4/2026 for Duplication of/in Image, Unreliable Image, Investigation by Third Party, Objections by Author(s), and Unreliable Results and/or Conclusions; PubPeer 03EAF6025BDBF51B4DFB2F802A5D08). ([source](https://doi.org/10.3390/md19070391))

### `ACAD-058` — image_duplication_euphemism_rebuttal_failure (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on euphemistic framing such as accidental panel overlap to avoid retracting experimental studies with duplicated figures and compromised underlying data.
- **WHEN:** During post-publication PubPeer investigations or editorial misconduct inquiries involving duplicated panels in preclinical animal or oxidative-stress assays.
- **WHY:** Softened explanations and formal author objections cannot rehabilitate a record once duplicated images establish that the underlying dataset is unreliable, causing investigations to escalate past corrections into full retraction years after publication.
- **PROOF:** Folic acid and melatonin mitigate diabetic nephropathy in rats via inhibition of oxidative stress (Nutrition and Metabolism, published 1/14/2020, retracted 6/3/2026 for Duplication of/in Image, Euphemisms for Duplication, Objections by Author(s), and Unreliable Data; PubPeer 3505D1C385C7D9AF7A6E4A1ED4A41C). ([source](https://doi.org/10.1186/S12986-019-0419-7))

### `ACAD-063` — physical_property_data_anomaly_scrutiny (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER publish multi-parameter optical or radiation-shielding property tables without raw measurement logs and physical-consistency verification across compositions.
- **WHEN:** When submitting experimental or calculated materials-science datasets reporting optical constants and gamma-ray attenuation metrics across glass or alloy series.
- **WHY:** Numeric physical-property tables are audited post-publication by third-party domain sleuths on PubPeer for unphysical trends, internal inconsistencies, or fabricated attenuation curves, invalidating the characterization conclusions and causing retraction years later.
- **PROOF:** Evaluation of optical and gamma ray shielding features for tungsten-based bismuth borate glasses (Optical Materials, published 5/20/2020, retracted 11/26/2025 for Concerns/Issues about Data, Investigation by Third Party, and Unreliable Results and/or Conclusions; PubPeer 54326D08C09D872667D5256BB371F7). ([source](https://doi.org/10.1016/j.optmat.2020.109981))

### `ACAD-079` — peer_review_plagiarism_escalation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT escalate suspected referee plagiarism of a rejected manuscript without dated correspondence sent exclusively to the original handling editor who processed that submission.
- **WHEN:** When your rejected manuscript's exact proof or distinctive phrasing appears later in a third party's publication and you suspect the blind referee.
- **WHY:** Under blind refereeing, only the original handling editor knows the referee's identity; approaching any other editor or sending allegations without dated electronic/printed correspondence prevents verification and risks the editor dismissing you as a troublemaker or shielding a colleague.
- **PROOF:** Academia.SE Q3124 (+95 answer / 155 question): "What to do if a referee plagiarises the result after rejecting a paper?" — details a math manuscript rejected after 15 months whose exact proof wording later appeared in a book, and warns that blind refereeing leaves only the original handling editor able to identify the referee (though an editor who disbelieves you or protects a friend can still label you a "bad, crazy person"). ([source](https://academia.stackexchange.com/questions/3124/what-to-do-if-a-referee-plagiarises-the-result-after-rejecting-a-paper))

### `ACAD-083` — unpublished_priority_disputes (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT escalate to the Editor-in-Chief without a formal appeal—and DO NOT conceal the rumor when resubmitting elsewhere—after a rejection citing an unseen, unpublished competing manuscript.
- **WHEN:** When an Associate Editor rejects your paper because one referee claims an earlier-submitted, unpublished manuscript elsewhere covers a similar idea.
- **WHY:** Writing to the EiC without an actual appeal fails to overturn the decision, while omitting the rumored overlap when resubmitting leaves the next journal blind-sided if the same referee or competing manuscript surfaces again without your record of independent derivation.
- **PROOF:** Academia.SE Q107067 (+133 answer / 114 question): "Editor rejected manuscript claiming it is similar to a not-yet-published manuscript (that I haven't seen). How to proceed?" — advises placing independence on record with the AE without futilely writing the EiC, revising, and disclosing the rumored unobtainable submission to the next editor. ([source](https://academia.stackexchange.com/questions/107067/editor-rejected-manuscript-claiming-it-is-similar-to-a-not-yet-published-manuscr))

### `ACAD-085` — ai_assisted_peer_review (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER ignore a suspected AI-generated peer review even when the editorial decision is a fair revision, and NEVER frame your alert to the editor as a protest of the decision.
- **WHEN:** When one of your returned referee reports exhibits signs of being LLM-generated from the abstract while another fair review results in a revision decision.
- **WHY:** Staying silent leaves editors unaware that a referee may have leaked your unpublished IP into a third-party AI tool's training pipeline in breach of confidentiality, whereas protesting the revision decision distracts from the integrity report and antagonizes the editor.
- **PROOF:** Academia.SE Q204370 (+125 answer / 104 question): "What should I do if I suspect one of the journal reviews I got is AI-generated?" — highlights that pasting a manuscript into a 3rd-party AI breaches reviewer confidentiality and risks training-data IP leakage, while editors rarely audit reviews for AI unless explicitly alerted alongside a non-protesting revision commitment. ([source](https://academia.stackexchange.com/questions/204370/what-should-i-do-if-i-suspect-one-of-the-journal-reviews-i-got-is-ai-generated))

### `ACAD-087` — proof_presentation_and_appeals (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT resubmit a rejected mathematical paper unchanged to a new journal on the assumption that a referee who falsely claimed your proof is wrong was a uniquely incompetent outlier.
- **WHEN:** When a journal rejects your paper because a referee misread your theorem statements or claimed valid proofs were wrong or trivial.
- **WHY:** Editorial appeals after rejection almost never succeed, and if an attentive specialist referee failed to follow your proof's correctness and significance, future readers and subsequent referees will misread the same presentation bottlenecks unless you substantially clarify the exposition.
- **PROOF:** Academia.SE Q75798 (+207 answer / 95 question): "Referee says the proof is wrong, but it is not, what to do?" — warns that appeals rarely reverse rejections and that a shallow or misunderstanding referee is a direct proxy for post-publication readers, mandating major exposition rewrites before resubmission. ([source](https://academia.stackexchange.com/questions/75798/referee-says-the-proof-is-wrong-but-it-is-not-what-to-do))

### `ACAD-091` — peer_review_intellectual_property (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT disclose an independent, non-trivial superior solution directly inside an anonymous referee report expecting credit beyond an anonymous acknowledgment.
- **WHEN:** When refereeing a journal submission that solves an important problem with a complex, mediocre method and you discover a much simpler, higher-performing alternative.
- **WHY:** Anonymous referee reports confer no authorship or priority; embedding a complete breakthrough (e.g., a 5-line solution with a half-page proof) in the report forfeits your own publishable credit in exchange for at most an unattributed acknowledgment.
- **PROOF:** academia.SE 'During review, I found a superior solution. What now?' (+81 Q / +63 A): referee found a 5-line / half-page-proof alternative to a 1-page / 5-page-proof method; top answer advises withholding the new ideas from the referee report. ([source](https://academia.stackexchange.com/questions/48074/during-review-i-found-a-superior-solution-what-now))

### `ACAD-093` — peer_review_priority_disputes (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT block acceptance or claim separate publishable credit for a simpler solution if the authors reproduce it merely by responding to your standard technical criticisms.
- **WHEN:** When you omit your own solution from a referee report, critique the submission's weaknesses, and the authors' revised version independently arrives at your better solution.
- **WHY:** If ordinary constructive criticism enables the authors to derive the improvement themselves, your parallel insight added no critical distinct value beyond standard refereeing, so pursuing a competing paper or blocking acceptance creates an unjustified priority clash.
- **PROOF:** academia.SE 'During review, I found a superior solution. What now?' (+63 top answer): states that if responding to criticism leads the authors to replicate the better solution, the referee 'did not add critical value' and should recommend accepting the modified version. ([source](https://academia.stackexchange.com/questions/48074/during-review-i-found-a-superior-solution-what-now))

### `ACAD-094` — peer_review_publication_timing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT publish a separate paper on a superior solution conceived during peer review without verifying preprint status and getting external guidance on submission timing.
- **WHEN:** When your refereeing produces a publishable revised manuscript that still does not replicate your superior solution and you prepare your own solution for publication.
- **WHY:** When the original authors have not circulated a public preprint, publishing an improvement inspired while refereeing their confidential manuscript risks violating peer-review confidentiality and creating an ethical dispute over priority timing.
- **PROOF:** academia.SE 'During review, I found a superior solution. What now?' (+63 top answer): instructs seeking other opinions on publication timing if the revised paper lacks the superior solution, noting it is ideal only if the authors already circulated a preprint. ([source](https://academia.stackexchange.com/questions/48074/during-review-i-found-a-superior-solution-what-now))

### `ACAD-100` — observational_data_multiverse_analysis (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat a single research group's statistical model on a complex observational dataset as the unique, self-evident truth of the data.
- **WHEN:** When drawing causal or correlational conclusions from rich observational datasets where covariate selection and model specification are discretionary.
- **WHY:** Data does not speak for itself; legitimate analytical decisions about covariates and models can swing findings on the exact same dataset from null effect to a 3x risk ratio, making single-team point estimates brittle and misleading.
- **PROOF:** Veritasium ("Is Most Published Research Wrong?") citing the 29-team many-analysts study on whether dark-skinned soccer players receive more red cards (ranging from no significant effect to 3x more likely on identical data). ([source](https://www.youtube.com/watch?v=42QuXLucH3Q))

### `ACAD-108` — research_integrity_institutional_infrastructure (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER outsource scientific fraud enforcement to MCN-backed social media vigilantes instead of embedding automated forensic tools directly into journal review.
- **WHEN:** When designing systemic safeguards against academic paper mills, image manipulation, and data fabrication at scale.
- **WHY:** Commercial talent networks (MCNs) inject traffic-farming incentives into fraud policing, invite retaliatory weaponization of forensic tools against critics, and leave enforcement vulnerable to social platforms shadow-banning high-stakes accusations to dodge legal liability.
- **PROOF:** 台灣民政府影片 ("orz.35.The Algorithm's Mirror: How a Dropout Hacked the Academic Black Box") describing Gang signing with an MCN, facing retaliatory AI counter-accusations, and getting shadow-banned by commercial platforms despite state media praise. ([source](https://www.youtube.com/watch?v=AKxEGNcH7n0))

### `ACAD-109` — clinical_trial_publication_bias (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT evaluate a drug's efficacy from published pharmaceutical trials alone without checking ClinicalTrials.gov or AllTrials for unpublished negative studies.
- **WHEN:** When conducting a medical literature review, systematic synthesis, or clinical evidence evaluation involving industry-sponsored drug trials.
- **WHY:** Pharmaceutical companies publish positive clinical trial results far more often than negative ones compared to independent or government-funded studies, creating a skewed public record where ineffective or harmful drugs appear beneficial because null trials remain unpublished.
- **PROOF:** Science Literacy ("5.3 Evaluating Evidence - What Can Go Wrong in Science?", part 1) citing Dr. Ben Goldacre's Bad Pharma, the AllTrials project, and NIH's ClinicalTrials.gov registry on pharma companies withholding negative trials. ([source](https://www.youtube.com/watch?v=Jgm0P7fsl08))

### `ACAD-113` — bayesian_prior_evidence_evaluation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT interpret a statistically significant p-value or evidence review in isolation from prior biological or physical probability before recommending further research.
- **WHEN:** When evaluating p-values or systematic reviews for interventions whose proposed mechanisms lack biological or physical plausibility.
- **WHY:** Ignoring prior probability causes reviewers to take statistical noise seriously—even leading a rigorous Cochrane Collaboration review on homeopathy to recommend further research despite zero biological basis—which wastes scarce research time and funding on wildly implausible hypotheses.
- **PROOF:** Science Literacy ("5.3 Evaluating Evidence - What Can Go Wrong in Science?", part 2) citing the Cochrane Collaboration evidence review on a homeopathic remedy that concluded further research was warranted despite having no possible biological basis. ([source](https://www.youtube.com/watch?v=Jgm0P7fsl08))

### `ACAD-114` — early_stage_research_interpretation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat preliminary peer-reviewed findings or early extreme effects in a young, popular research field as settled science or high-probability wins.
- **WHEN:** When citing exploratory medical or psychological papers, small-sample experiments, or hot emerging subfields to justify practice changes or downstream bets.
- **WHY:** Under the Proteus phenomenon, early extreme effects in trendy young fields frequently reverse or vanish later; small sample sizes, small true effect sizes, and exploratory flexibility create high false-positive rates, and only 8% of drugs entering clinical trials make it past Phase 3.
- **PROOF:** Science Literacy ("5.3 Evaluating Evidence - What Can Go Wrong in Science?", part 2) citing John Ioannidis's 2005 PLoS ONE paper ("Why Published Research Findings Are False"), the Proteus phenomenon, and the 8% Phase 3 clinical trial survival rate. ([source](https://www.youtube.com/watch?v=Jgm0P7fsl08))

### `ACAD-115` — meta_analysis_quality_auditing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat a published meta-analysis as gold-standard evidence without auditing whether it is methodologically sound, non-redundant, and free of regional journal quality failures.
- **WHEN:** When relying on published clinical meta-analyses to settle medical guidelines, policy decisions, or literature consensus.
- **WHY:** Ioannidis's audit of meta-analyses found that only 3% were both decent and clinically useful, while 20% were flawed beyond repair, 13% were misleading, 17% were decent but useless, and 27% were redundant and unnecessary, with a majority of those problematic reviews concentrated in Chinese journals with severe quality issues.
- **PROOF:** Science Literacy ("5.3 Evaluating Evidence - What Can Go Wrong in Science?", part 3) citing John Ioannidis's evaluation of meta-analyses (only 3% decent and clinically useful vs. 20% flawed beyond repair, 13% misleading, 27% redundant) and severe documented issues in Chinese journals. ([source](https://www.youtube.com/watch?v=Jgm0P7fsl08))

### `ACAD-118` — literature_retraction_hygiene (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume peer-reviewed publication guarantees ongoing validity without checking Retraction Watch, and do not mistake rising retraction counts for surging fraud rates.
- **WHEN:** When citing surprising or foundational peer-reviewed papers in academic reviews, meta-analyses, or science journalism.
- **WHY:** Serious misconduct in peer review runs near a 2% baseline and flawed or fraudulent studies are routinely retracted post-publication; failing to check Retraction Watch risks propagating discredited findings, while misreading rising absolute counts (which reflect greater vigilance rather than higher per-journal rates) distorts institutional risk assessments.
- **PROOF:** Science Literacy ("5.3 Evaluating Evidence - What Can Go Wrong in Science?", part 4) citing Retraction Watch data showing rising absolute retractions vs. flat per-journal retraction rates, alongside an estimated ~2% serious scientific misconduct rate. ([source](https://www.youtube.com/watch?v=Jgm0P7fsl08))

### `ACAD-120` — epidemiological_evidence_evaluation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER accept or headline single-study observational relative risks around 0.3 or 3.0 for everyday dietary ingredients as causal.
- **WHEN:** Evaluating observational nutrition studies claiming one extra serving of a common food triples or cuts cancer risk by two-thirds.
- **WHY:** In PubMed literature, 40 of 50 random cookbook ingredients (80%) show statistically significant cancer risk shifts—and when an ingredient lacks hits, studies test constituent biochemicals like vanillin—while wine, tomatoes, tea, and potatoes show significant effects in both directions.
- **PROOF:** John Ioannidis (EQUATORNetwork talk) checked 50 everyday cookbook ingredients in PubMed and found 40 associated with significant cancer risk increases or decreases (typical RR 0.3 or 3), with wine, tomatoes, tea, and potatoes appearing on both protective and harmful sides. ([source](https://www.youtube.com/watch?v=KEAAHJDNCMQ))

### `ACAD-121` — scientific_replication_auditing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat a published replication in psychology or behavioral science as independent validation unless run by an unrelated team.
- **WHEN:** Assessing whether a psychological or psychiatric finding has been genuinely replicated before citing or applying it.
- **WHY:** Only 4% of psychology literature is ever replicated (96% goes untouched), and 80% of that 4% is conducted by the original publishing team—leaving independent replication under 1% and allowing perpetuated fallacies to pass as confirmed.
- **PROOF:** John Ioannidis (EQUATORNetwork talk, summarizing 12 empirical meta-research papers in Perspectives on Psychological Science) reported a 4% replication rate in psychology, with 80% of those replications carried out by the original authors' team. ([source](https://www.youtube.com/watch?v=KEAAHJDNCMQ))

### `ACAD-122` — biomedical_manuscript_peer_review (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER accept a biomarker paper's positive abstract conclusion without checking every p-value across all tables, figures, and main text.
- **WHEN:** Peer-reviewing, editing, or reporting on prognostic tumor marker and biomedical association studies.
- **WHY:** Even nominally negative biomarker papers (only 4.2%–9.4% of cohorts) routinely spin non-prognostic sub-analyses, non-significant trends, or methodological 'apologies' into positive abstract claims despite zero significant primary p-values.
- **PROOF:** John Ioannidis (EQUATORNetwork talk) cited a tumor marker audit (~2,000 papers/year; meta-analysis and 2005 cohort with only 9.4% and 4.2% negative) including one paper with 127 p-values nowhere near 0.05 whose abstract still concluded it was 'clearly a very important biomarker'. ([source](https://www.youtube.com/watch?v=KEAAHJDNCMQ))

### `ACAD-126` — replication_design_interpretation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume a matching replication proves a discovery or a failed replication disproves it without auditing both studies for error.
- **WHEN:** Interpreting paired discovery and replication studies during evidence synthesis or peer review.
- **WHY:** A binary discovery-replication pair admits 'perpetuated fallacy' (both discovery and replication wrong) and 'false non-replication' (discovery right, replication flawed), so uncritical acceptance either locks in error or discards real findings.
- **PROOF:** John Ioannidis (EQUATORNetwork talk) laid out the six discovery-by-replication paradigms, explicitly distinguishing self-correction from perpetuated fallacies (wrong discovery + wrong replication) and false non-replications (correct discovery + wrong replication). ([source](https://www.youtube.com/watch?v=KEAAHJDNCMQ))

### `ACAD-130` — audiobook_return_royalty_clawback (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER model audiobook unit economics on ACX/Audible without deducting unitemized return clawbacks from short-window listener exchanges
- **WHEN:** When forecasting royalty margins or narrating/publishing audiobooks under subscription-credit return policies
- **WHY:** Credit-based audiobook platforms historically shifted full return/exchange costs onto authors via opaque net statements—wiping out 15%-50%+ of income on fully listened books—and still claw back creator royalties on returns made within 7 days of purchase.
- **PROOF:** The 2020 'Audiblegate' crisis documented by The Guardian and Authors Guild (>12,000 signatories), where Audible's 365-day exchange policy caused 15%-50%+ hidden royalty losses before Audible shifted in Nov 2020 to absorb returns only after 7 days (leaving <=7-day return clawbacks intact). ([source](https://www.theguardian.com/books/2020/nov/26/audible-adjusts-terms-after-row-over-easy-exchanges-that-cut-royalties-amazon))

### `ACAD-137` — peer_review_auditing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume flagship general medical journals have cleaner underlying trial data than specialty journals merely because their retraction rate is lower.
- **WHEN:** Weighting journal prestige during systematic reviews, meta-analyses, or editorial integrity benchmarking.
- **WHY:** Identical proportions of statistically abnormal baseline distributions appear in elite general medical journals and specialty titles alike, indicating that lower flagship retraction rates reflect slower or weaker enforcement rather than cleaner data.
- **PROOF:** Carlisle (2017, PMID 28580651) compared 1,453 RCTs in JAMA and NEJM against 3,634 RCTs in six anaesthesia journals: baseline mean distributions did not differ (p = 0.30), yet JAMA/NEJM's retraction rate (6/1,453 or 1 in 242) was one-quarter that of anaesthesia journals (66/3,634 or 1 in 55, RR = 0.23, p = 0.00022). ([source](https://pubmed.ncbi.nlm.nih.gov/28580651/))

### `ACAD-138` — image_forensics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat rotated, stretched, or intra-panel cloned images as isolated figure errors while leaving companion numeric tables and line graphs unverified.
- **WHEN:** Evaluating the overall trustworthiness of biomedical papers flagged for deliberate image manipulation.
- **WHY:** Photographic blots and micrographs retain pixel artifacts that expose tampering, whereas numeric tables and line graphs do not; deliberate image doctoring signals that underlying wet-lab experiments may never have been performed.
- **PROOF:** Bik, Casadevall, & Fang's screen of 20,621 biomedical papers (Retraction Watch, Apr 19, 2016; The Publication Plan, Nov 29, 2022) found 782 (~3.8%–4%) with duplicated images—including 196 with alterations—estimating ~50% (~2% overall) were deliberate and warning that uncheckable numeric tables and line graphs leave no visual trace of manipulation. ([source](https://retractionwatch.com/2016/04/19/one-in-25-papers-contains-inappropriately-duplicated-images-screen-finds/))

### `ACAD-140` — retraction_forensics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT use publisher mass-retraction notices as ground-truth labels to classify whether a paper failed from data fraud or peer-review capture.
- **WHEN:** Training scientometric classifiers or auditing root causes from publisher retraction notices.
- **WHY:** To retract thousands of mill articles rapidly while avoiding legal exposure or tipping off mill operators, publishers strip specific forensic causes and emit uniform boilerplate claiming only that the publication process was undermined.
- **PROOF:** In its December 2023 whitepaper covered by Retraction Watch (Dec 19, 2023), Hindawi explicitly stated it "intentionally limited the specific details of what is under investigation in the retraction notice" using standardized boilerplate across >8,000 retracted papers to restrict intelligence shared with bad actors. ([source](https://retractionwatch.com/2023/12/19/hindawi-reveals-process-for-retracting-more-than-8000-paper-mill-articles/))

### `ACAD-146` — research_integrity_governance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume co-authors will audit single-node survey custody before tenure, or that tenure shields a faculty member from termination under federal 42 CFR Part 93 misconduct standards.
- **WHEN:** When one investigator exclusively controls survey deployment, RA supervision, and raw files across multi-institution collaborations spanning multiple years.
- **WHY:** Co-authors routinely attest to papers whose Qualtrics surveys they could never access, allowing tampering to span eight years; once external forensic sleuths trigger a PHS-aligned investigation, sole custodianship becomes decisive evidence enabling unprecedented tenure revocation.
- **PROOF:** HBS Investigation Report (2023) & Pesquisa FAPESP (July 2025): Data Colada alerted HBS in fall 2021; HBS's 1,282-page report found Gino was the sole person involved in all 4 tampered studies while co-authors lacked Qualtrics access, resulting in unpaid leave (2023), a $25M lawsuit, and Harvard revoking her tenure in 2025—the first since the 1940s. ([source](https://revistapesquisa.fapesp.br/en/historic-punishment/))

### `ACAD-151` — peer_review_open_data (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume that publicly posting raw data and study materials protects readers or reviewers against undisclosed condition dropping or p-hacking
- **WHEN:** A journal adopts open-data and open-materials mandates as its primary defense against selective reporting without requiring exhaustive pre-analysis variable and condition disclosure.
- **WHY:** Audit costs are prohibitive—reviewers rarely load raw files to rediscover which covariate swung p from 0.33 to 0.040—and without binding provenance or exhaustive variable/condition statements, dropped arms and pilot runs vanish silently from the public repository too.
- **PROOF:** Simmons, Nelson & Simonsohn (2011, Table 3 & p. 1365) show that in Study 2, 34 undergraduates were actually assigned across three songs ("When I'm Sixty-Four", "Kalimba", and "Hot Potato") and answered 11 survey items, yet any norm allowing authors to redact a failed condition from the paper equally allows redacting it from the posted "original" dataset and materials. ([source](https://dmg5c1valy4me.cloudfront.net/wp-content/uploads/2020/09/08145800/simmons-nelson-simonsohn-false_positive_statistics-psycholsci2011.pdf))

### `ACAD-136` — spreadsheet_data_forensics (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT skip inspecting cell fill colors, gray highlighting, and earlier workbook drafts in multi-version dataset audits before concluding anomalies were accidental.
- **WHEN:** Reviewing archived analysis workbooks across multiple project versions during institutional misconduct inquiries.
- **WHY:** Manipulators frequently mark candidate rows with cell shading in intermediate spreadsheets before altering binary indicators or dependent variables, leaving a direct visual audit trail of targeted records across file revisions.
- **PROOF:** In Data Colada [114], Harvard's forensic Exhibit 4 for Gino & Wiltermuth (2014) Study 4 reproduced an earlier 2012 Excel workbook ("created and last saved by Dr. Gino") containing gray-highlighted rows that matched the exact cells flipped from 0s to 1s in reported_guessed_correctly, turning a non-significant Remote Associates Task effect statistically significant. ([source](https://datacolada.org/114))

### `ACAD-143` — journal_verification (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat an indexing database helpdesk confirmation or top search-engine rank as proof that a journal domain is authentic.
- **WHEN:** Verifying regional, print-only, or discontinued journals before submission or database indexing.
- **WHY:** Hijackers register expired journal domains or clone print-only titles with aggressive SEO, causing bibliographic database links and even database support staff to vouch for counterfeit websites unless audited via WHOIS, ISSN records, and archive overlap.
- **PROOF:** Abalkina (FU Berlin, May 2, 2022) documented a scholar who emailed Scopus four times to verify a journal and received four false confirmations that it was legitimate, while hijacked sites like Waffen- und Costumekunde published psychology papers; the Retraction Watch Checker methods require WHOIS, ISSN portal, template, and archive-overlap audits. ([source](https://www.fu-berlin.de/en/featured-stories/research/2022/hijacked-journals/index.html))

## Tier B — Behavioral, Cognitive & Social Mechanics (4)

### `ACAD-088` — blind_review_anonymity (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER answer an author who asks whether you reviewed their paper with a rule-citing refusal like "I am not allowed to tell you" if you want to remain anonymous.
- **WHEN:** When an author casually asks you in person after publication whether you served as an anonymous referee on their paper.
- **WHY:** Citing a confidentiality prohibition leaks one bit of information—implying you actually have a secret to keep and confirming your identity—whereas a uniform policy refusal ("I never tell people whether I did or did not review their papers") or clear humor reveals zero information.
- **PROOF:** Academia.SE Q87393 (+117 answer / 88 question): "What to answer an author asking me if I reviewed his/her paper?" — explains that saying "I am not allowed to tell you" immediately confirms you were the reviewer, recommending instead a blanket policy statement or obvious non-serious deflection. ([source](https://academia.stackexchange.com/questions/87393/what-to-answer-an-author-asking-me-if-i-reviewed-his-her-paper))

### `ACAD-084` — dual_use_ethics_review (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT attempt to persuade authors to abandon harmful or unethical dual-use research (such as autonomous armed-drone targeting) through iterative peer-review dialogue or paper shepherding.
- **WHEN:** When assigned to review a manuscript whose core application violates fundamental ethical boundaries (e.g., autonomous lethal military drone targeting without ethical discussion).
- **WHY:** Authors who submit fully developed systems are too invested to be talked out of their premise during review; writing a detailed technical critique legitimizes and advances the work instead of prompting the editor to reject it on ethical grounds.
- **PROOF:** Academia.SE Q144863 (+103 answer / 111 question): "Ethical concerns regarding the review of a paper on autonomous armed drones" — cites a shepherd's failed multi-round attempt to convince invested authors, concluding reviewers must withdraw and send a formal rejection letter to the editor citing broader ethics without a detailed technical review. ([source](https://academia.stackexchange.com/questions/144863/ethical-concerns-regarding-the-review-of-a-paper-on-autonomous-armed-drones))

### `ACAD-103` — academic_publishing_replication_incentives (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume an unpublishable null replication will overturn an established false positive or be received as an objective correction by the field.
- **WHEN:** When attempting to publish a direct replication that fails to reproduce a sensational or widely cited positive study.
- **WHY:** Journals rarely publish null results, and when a replication fails to hit significance, peers and original authors frequently dismiss the failure by accusing the replicators of incompetence ("just not doing it right") rather than questioning the original finding.
- **PROOF:** Veritasium ("Is Most Published Research Wrong?") describing three researchers' failed replication of Daryl Bem's precognition experiment and journal resistance to null replications. ([source](https://www.youtube.com/watch?v=42QuXLucH3Q))

### `ACAD-104` — academic_peer_review_misconduct_governance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely solely on traditional acquaintance-network peer review or internal university investigative committees to detect or sanction research fraud.
- **WHEN:** When evaluating high-stakes papers from elite institutions or adjudicating whistleblower allegations of fabricated data inside a university.
- **WHY:** Reviewers often belong to the same elite social circles where trust is the default, while internal university committees face strong institutional incentives to protect reputation and grant funding—resulting in ignored or silenced whistleblowers until external automated audits force action.
- **PROOF:** 台灣民政府影片 ("orz.35.The Algorithm's Mirror: How a Dropout Hacked the Academic Black Box") detailing how PhD dropout Gang bypassed closed peer review and university committees to expose fabricated papers at elite Chinese institutions including Tongji University. ([source](https://www.youtube.com/watch?v=AKxEGNcH7n0))
