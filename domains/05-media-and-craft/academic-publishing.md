# Academic Research & Peer Review (`63` constraints)

> HARKing, predatory journals, salami slicing, paper mills & replication crises  
> Pillar: [Media, Communication & Craft](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (15)

### `ACAD-001` — academic_integrity_ip (`ENCYC`)
- **DON'T:** DO NOT assume that copying or passing off another person's ideas, expressions, or phrasing is safe from sanctions merely because it avoids legal copyright infringement.
- **WHEN:** Reusing another's thoughts, ideas, or expressions in academic or journalistic writing without attribution where legal copyright thresholds are not met.
- **WHY:** Plagiarism and copyright infringement overlap functionally but are not legally equivalent; passing off non-copyrightable ideas or non-infringing excerpts still violates academic and journalistic integrity, incurring suspension, expulsion, fines, or job loss.
- **PROOF:** Distinction between institutional plagiarism codes and statutory copyright infringement adjudication. ([source](https://en.wikipedia.org/wiki/Plagiarism))

### `ACAD-002` — academic_retractions (`ENCYC`)
- **DON'T:** NEVER scrub or delete a retracted academic article from the published archival record unless it triggers a narrow legal or public-safety exception.
- **WHEN:** When retracting a flawed or misconduct-tainted paper outside the five removal exceptions: defamation, copyright breach, personal privacy violation, court order, or public health risk.
- **WHY:** Removing the article erases the scholarly audit trail; standard archival practice preserves the text visibly marked as retracted so citing researchers recognize its findings are disavowed, restricting full deletion to active legal liability or physical danger.
- **PROOF:** Academic publishing retraction and archival preservation guidelines governing literature integrity ([source](https://en.wikipedia.org/wiki/Retraction_%28publishing%29))

### `ACAD-003` — bibliometrics_integrity (`ENCYC`)
- **DON'T:** DO NOT falsify a developing-country institutional affiliation on manuscript submissions to evade open-access publication fees.
- **WHEN:** When submitting manuscripts to open-access journals that grant geographic article-processing-charge (APC) waivers.
- **WHY:** Misrepresenting institutional geography to avoid publication fees compounds bibliometric collusion with financial fee-evasion fraud, exposing both the submission and its linked citation network to publisher rejection and sanctions.
- **PROOF:** Open-access fee-waiver fraud linked to citation cartels in scholarly publishing investigations ([source](https://en.wikipedia.org/wiki/Citation_cartel))

### `ACAD-004` — financial_fraud_detection (`ENCYC`)
- **DON'T:** DO NOT exempt repeated micro-transfers below single-transaction alert thresholds when auditing financial or payment ledgers.
- **WHEN:** When designing anomaly-detection thresholds and reconciliation controls for automated financial transfers.
- **WHY:** Fraudsters deliberately calibrate transfers to imperceptibly small amounts below single-event escalation limits so cumulative large-sum theft proceeds undetected across many transactions.
- **PROOF:** Financial "salami attack" micro-skimming schemes (structurally analogous to Mátyás Rákosi's 1945–1949 incremental salami tactics) ([source](https://en.wikipedia.org/wiki/Salami_slicing_tactics))

### `ACAD-005` — publishing_ethics_coi (`ENCYC`)
- **DON'T:** DO NOT submit manuscripts to an academic journal without first evaluating its integrity, history, editorial practices, and reputation.
- **WHEN:** When selecting publication venues in an environment where COI standards vary widely and are unevenly applied across journals.
- **WHY:** Journals with weak or compromised COI governance fail to insulate peer review and editorial decisions from sponsor or publisher pressure, tainting the credibility of published articles and violating the author's explicit due-diligence duty under ICMJE guidelines.
- **PROOF:** International Committee of Medical Journal Editors (ICMJE) author-responsibility standard on journal vetting ([source](https://en.wikipedia.org/wiki/Conflicts_of_interest_in_academic_publishing))

### `ACAD-006` — publishing_ghostwriting (`ENCYC`)
- **DON'T:** NEVER disclose a contracted ghostwriter's identity—or treat a publicly credited contributor as a ghostwriter—in breach of publishing confidentiality clauses.
- **WHEN:** When producing memoirs, speeches, articles, scripts, or music under a ghostwriting contract containing anonymity or non-disclosure obligations.
- **WHY:** Ghostwriting agreements legally bind either the writer to anonymity or the credited author and publisher to silence; once credit is publicly established, the attribution enters the public record, ending ghostwriter status and breaching the contractual persona.
- **PROOF:** Ghostwriting confidentiality contracts in publishing, music, and memoirs (contrasted with acknowledged assistants in Andy Warhol's silk-screen studio and Wolfgang Amadeus Mozart's patron commissions) ([source](https://en.wikipedia.org/wiki/Ghostwriter))

### `ACAD-007` — research_ethics_compliance (`ENCYC`)
- **DON'T:** NEVER conduct biomedical or behavioral research involving human subjects without prior IRB/IEC/ERB/REB protocol review and risk-benefit approval.
- **WHEN:** Running clinical trials of new drugs or medical devices, or health/social-science studies (psychology, sociology, anthropology) probing personal behavior, opinions, attitudes, or healthcare delivery.
- **WHY:** Skipping independent protocol review bypasses mandatory verification of voluntary informed consent and physical/psychological harm minimization, exposing subjects to unapproved harm and violating national and international regulations.
- **PROOF:** Institutional Review Board (IRB / IEC / REB) statutory and international ethics review mandates for human-subjects research. ([source](https://en.wikipedia.org/wiki/Institutional_review_board))

### `ACAD-008` — statistical_inference (`ENCYC`)
- **DON'T:** NEVER run multiple hypothesis tests on a single dataset and report only the tests that achieve statistical significance.
- **WHEN:** Evaluating multiple hypotheses on one empirical dataset under conventional significance thresholds (e.g., 5% or 1% alpha).
- **WHY:** Under chance alone, 5% of tests at the 5% significance level (and 1% at the 1% level) produce false positives; omitting non-significant runs hides the true denominator and dramatically understates false-positive risk.
- **PROOF:** 2014 Data Colada paper coining "p-hacking" to document spurious significance inflation in social sciences research. ([source](https://en.wikipedia.org/wiki/Data_dredging))

### `ACAD-009` — statistical_inference (`ENCYC`)
- **DON'T:** DO NOT compare subgroups for mean differences or variable breakdowns without disclosing the total number of subgroup comparisons examined.
- **WHEN:** Slicing a single dataset into subgroups or categorical breakdowns after data collection to locate significant mean differences.
- **WHY:** Almost any dataset with randomness contains spurious subgroup differences; hiding how many subgroup splits were inspected prevents readers from detecting multiple-testing Type I error inflation.
- **PROOF:** Multiple-comparisons data-dredging critique in social science methodology literature (Data Colada, 2014). ([source](https://en.wikipedia.org/wiki/Data_dredging))

### `ACAD-010` — statistical_inference (`ENCYC`)
- **DON'T:** NEVER present correlations or group patterns uncovered via exhaustive variable-combination searching on one dataset as confirmatory hypothesis tests.
- **WHEN:** Applying exhaustive search or data-mining sweeps across variable combinations within a single empirical sample.
- **WHY:** Once enough variable combinations are tested on a dataset containing randomness, it becomes virtually certain that spurious correlations will cross conventional significance thresholds purely by chance.
- **PROOF:** Statistical probability analysis of exhaustive data-mining search on noisy datasets (Data Colada, 2014). ([source](https://en.wikipedia.org/wiki/Data_dredging))

### `ACAD-011` — statistical_inference (`ENCYC`)
- **DON'T:** DO NOT apply unadjusted single-test significance thresholds when performing a series of statistical tests on the same dataset.
- **WHEN:** Running multiple simultaneous statistical inferences on one dataset without FWER adjustment or stricter per-comparison thresholds.
- **WHY:** Each individual test carries its own Type I error probability, causing the family-wise error rate—the probability of making at least one false positive—to grow rapidly as the number of tests increases.
- **PROOF:** Family-wise error rate (FWER) multiplicity principle in statistical inference. ([source](https://en.wikipedia.org/wiki/Multiple_comparisons_problem))

### `ACAD-012` — statistical_inference (`ENCYC`)
- **DON'T:** NEVER estimate or test a subset of parameters selected based on already-observed dataset values without multiplicity compensation.
- **WHEN:** Choosing a subset of parameters or inferences after inspecting observed values within the same dataset.
- **WHY:** Selecting parameters conditional on observed values performs implicit multiple testing over all candidate parameters, invalidating unadjusted significance thresholds and inflating false-positive rates.
- **PROOF:** Multiple-comparisons theory on post-selection parameter estimation and multiplicity control. ([source](https://en.wikipedia.org/wiki/Multiple_comparisons_problem))

### `ACAD-013` — statistical_power (`ENCYC`)
- **DON'T:** DO NOT treat a failure to reject the null hypothesis (H0) as proof that no true effect exists when sample size is small or data variability is high relative to effect size.
- **WHEN:** In frequentist hypothesis testing where statistical power (1 − β) is depressed by small sample size, stringent significance thresholds, or high data variance relative to effect size.
- **WHY:** The Type II error rate β = 1 − power equals the probability of a false negative conditional on H1 being true; inadequate sample size or noisy measurements inflate β, systematically hiding real effects or correlations behind non-significant p-values.
- **PROOF:** Frequentist statistical power law (power = 1 − β conditional on alternative hypothesis H1) ([source](https://en.wikipedia.org/wiki/Power_%28statistics%29))

### `ACAD-014` — statistical_reasoning (`ENCYC`)
- **DON'T:** NEVER equate a DNA or statistical test's low false-positive rate directly with the probability of guilt or innocence while ignoring population prevalence.
- **WHEN:** When evaluating forensic DNA matches or diagnostic test evidence in criminal trials and low-prevalence populations.
- **WHY:** Ignoring the prior base rate (extension neglect) violates Bayes's theorem: when true prevalence in the suspect or screened pool is very low, even a tiny false-positive rate yields mostly false positives, invalidating direct conditional-probability inversions.
- **PROOF:** William C. Thompson and Edward Schumann (1987), prosecutor's fallacy and defense attorney's fallacy in forensic DNA legal proceedings ([source](https://en.wikipedia.org/wiki/Base_rate_fallacy))

### `ACAD-015` — statistical_reasoning (`ENCYC`)
- **DON'T:** DO NOT assume correcting base-rate neglect via Bayes's theorem eliminates all invalid statistical imputations of guilt or liability.
- **WHEN:** When auditing probabilistic expert testimony and statistical liability arguments in courtroom proceedings.
- **WHY:** Scholars note that invalid imputations of guilt or liability under the prosecutor's fallacy encompass flawed statistical inferences that cannot be reduced solely to missing base rates or arithmetic errors in Bayes's theorem.
- **PROOF:** Post-1987 legal-statistics analyses of William C. Thompson and Edward Schumann's prosecutor's fallacy framework ([source](https://en.wikipedia.org/wiki/Base_rate_fallacy))

## Tier A — Empirical Failure Modes & Postmortems (45)

### `ACAD-042` — erratum_to_retraction_escalation (`PRIMARY`)
- **DON'T:** NEVER assume an image error in a published biomedical paper will remain contained as a minor correction or erratum rather than escalating to full retraction.
- **WHEN:** When publishing, peer-reviewing, or citing cancer biology papers containing figure or image anomalies that attract post-publication PubPeer scrutiny.
- **WHY:** Image defects flagged after publication can undermine core figure integrity beyond what a correction can repair, causing editorial notices to be updated to full retraction within months and invalidating any downstream work that relied on the paper.
- **PROOF:** Molecular Cancer paper "Reduced expression of AMPK-β1 during tumor progression enhances the oncogenic capacity of advanced ovarian cancer" (3/6/2014 -> Retracted 8/4/2014; Exact Retraction Reasons: Error in Image; Updated to Retraction; PubPeer linked). ([source](https://doi.org/10.1186/1476-4598-13-49))

### `ACAD-043` — computer_generated_review_attribution_rot (`PRIMARY`)
- **DON'T:** NEVER incorporate computer-generated text or unvetted third-party drafting into literature reviews without independently verifying every citation and attribution.
- **WHEN:** When authoring, editing, or reviewing mini-reviews and policy surveys covering fast-moving technical or environmental domains.
- **WHY:** Computer-aided or computer-generated drafting combined with undisclosed third-party involvement systematically corrupts references and attributions, triggering journal/publisher investigations that invalidate the synthesis and force full retraction.
- **PROOF:** Waste Management & Research paper "Managing the e-waste crisis in Africa: A mini-review of policies, practices, technologies and business model innovations" (12/16/2024 -> Retracted 3/20/2026; Reasons: Computer-Aided Content or Computer-Generated Content; Concerns/Issues about Referencing/Attributions; Concerns/Issues about Third Party Involvement; Investigation by Journal/Publisher). ([source](https://doi.org/10.1177/0734242X241304321))

### `ACAD-044` — third_party_image_plagiarism_latency (`PRIMARY`)
- **DON'T:** NEVER delegate figure preparation or experimental image assembly to third-party manuscript services without independent cross-checking against prior published literature.
- **WHEN:** When preparing or reviewing cell and molecular biology manuscripts involving multi-panel experimental figures or pathway assays.
- **WHY:** Third-party involvement frequently introduces plagiarized images from external publications that evade initial peer review, leaving unreliable conclusions in the literature for years until post-publication PubPeer forensics force a delayed retraction.
- **PROOF:** Cancer Cell International paper "TAZ inhibition promotes IL-2-induced apoptosis of hepatocellular carcinoma cells by activating the JNK/F-actin/mitochondrial fission pathway" (8/14/2018 -> Retracted 3/26/2026; Reasons: Concerns/Issues about Third Party Involvement; Euphemisms for Plagiarism; Plagiarism of Image; Unreliable Results and/or Conclusions; PubPeer linked). ([source](https://doi.org/10.1186/S12935-018-0615-Y))

### `ACAD-045` — non_biomedical_image_duplication_blindspot (`PRIMARY`)
- **DON'T:** DO NOT exempt non-biomedical, social-science, or transportation policy submissions from image-duplication screening and third-party involvement checks.
- **WHEN:** When screening or peer-reviewing quantitative policy, criminology, or public-safety manuscripts that include analytical plots or visual figures.
- **WHY:** Assuming image duplication and third-party misconduct occur only in wet-lab biology creates a review blindspot that lets duplicated figures pass into print, only to fail subsequent journal/publisher investigations even when framed with duplication euphemisms.
- **PROOF:** Transportation Research Record paper "Unraveling the Asymmetric Impact of Pandemic Uncertainty on Maritime Crimes: A Comparative Analysis of Ten Maritime Nations" (7/28/2024 -> Retracted 3/31/2026; Reasons: Concerns/Issues about Third Party Involvement; Duplication of/in Image; Euphemisms for Duplication; Investigation by Journal/Publisher). ([source](https://doi.org/10.1177/03611981241258755))

### `ACAD-046` — author_objection_override_on_duplication (`PRIMARY`)
- **DON'T:** NEVER treat co-author objections or euphemistic characterization of reused figures and datasets as protection against retraction once duplication is confirmed.
- **WHEN:** When a published infectious-disease or experimental study faces a publisher investigation into duplicated data and duplicated images.
- **WHY:** When journal investigations verify overlapping data and image duplication, editorial boards classify both the underlying data and conclusions as unreliable and enforce full retraction years after publication regardless of author objections.
- **PROOF:** PLoS Pathogens paper "Inhibition of anti-viral stress granule formation by coronavirus endoribonuclease nsp15 ensures efficient virus replication" (2/26/2021 -> Retracted 4/8/2026; Reasons: Duplication of Data; Duplication of/in Image; Euphemisms for Duplication; Investigation by Journal/Publisher; Objections by Author(s); Unreliable Data; Unreliable Results and/or Conclusions). ([source](https://doi.org/10.1371/JOURNAL.PPAT.1008690))

### `ACAD-047` — compromised_peer_review_batch_purge (`PRIMARY`)
- **DON'T:** NEVER allow manuscripts to proceed through conflicted or compromised peer-review loops, nor rely on rapid editorial acceptance as proof of vetting.
- **WHEN:** When submitting, editing, or citing papers in finance or economics journals vulnerable to reviewer-author conflicts of interest or compromised review rings.
- **WHY:** Compromised peer review paired with undisclosed conflicts of interest destroys the independence of publication vetting, prompting third-party and publisher investigations that invalidate results across entire clusters of affected papers in coordinated batch retractions even over author objections.
- **PROOF:** Finance Research Letters paper "Managerial decision, anchoring effects and acquisition premiums" (9/17/2023 -> Retracted 12/15/2026 alongside three 2024 FRL papers on the same date; Reasons: Compromised Peer Review; Conflict of Interest; Investigation by Journal/Publisher; Investigation by Third Party; Objections by Author(s); Unreliable Results and/or Conclusions). ([source](https://doi.org/10.1016/j.frl.2023.104480))

### `ACAD-048` — single_coauthor_data_custody_liability (`PRIMARY`)
- **DON'T:** NEVER co-author or publish a multi-investigator study without independent team verification of raw data and figure panels controlled by a single contributor.
- **WHEN:** When submitting high-impact biochemistry or cell-biology manuscripts where one co-author generates and curates critical figures and datasets.
- **WHY:** Even in flagship journals, peer review cannot detect localized data and image fabrication; if one contributor compromises figure integrity, institutional investigations years later assign individual responsibility yet still retract the entire paper and invalidate nearly a decade of citations.
- **PROOF:** Science paper "NUFIP1 is a ribosome receptor for starvation-induced ribophagy" (4/26/2018 -> Retracted 12/17/2026; Reasons: Concerns/Issues about Data; Concerns/Issues about Image; Investigation by Company/Institution; Unreliable Data; Unreliable Results and/or Conclusions; Notes: Gregory Wyant is assigned responsibility for data and image issues; PubPeer linked). ([source](https://doi.org/10.1126/science.aar2663))

### `ACAD-049` — flagship_data_duplication_error_cascade (`PRIMARY`)
- **DON'T:** DO NOT publish or rely on mechanistic biology claims whose underlying datasets contain duplicated entries or unverified data errors masked by duplication euphemisms.
- **WHEN:** When preparing, reviewing, or building follow-on experiments upon high-profile plant or molecular biology datasets prior to raw-data audit.
- **WHY:** Duplication of underlying data combined with data errors undermines the empirical basis of even top-tier peer-reviewed publications, leading PubPeer scrutiny to trigger full retraction rather than an erratum within a few years of release.
- **PROOF:** Nature paper "Release of a ubiquitin brake activates OsCERK1-triggered immunity in rice" (5/15/2024 -> Retracted 12/14/2026; Reasons: Concerns/Issues about Data; Duplication of Data; Error in Data; Euphemisms for Duplication; PubPeer linked). ([source](https://doi.org/10.1038/s41586-024-07418-9))

### `ACAD-050` — thesis_extraction_missing_original_data (`PRIMARY`)
- **DON'T:** NEVER extract a journal manuscript from a dissertation or thesis without preserving and making available the complete original raw data and images.
- **WHEN:** When converting graduate thesis or dissertation chapters into standalone business, technology, or entrepreneurship journal articles.
- **WHY:** Reusing thesis material without verifiable raw records leaves authors unable to substantiate claims during a publisher investigation; the inability to supply original data or images renders the dataset unreliable and forces full retraction.
- **PROOF:** Journal of Innovation and Entrepreneurship paper "Businesses model innovation: a key role in the internationalisation of SMEs in the era of digitalisation" (7/31/2024 -> Retracted 5/7/2026; Reasons: Concerns/Issues about Article; Concerns/Issues about Data; Investigation by Journal/Publisher; Original Data and/or Images not Provided and/or not Available; Taken from Dissertation/Thesis; Unreliable Data). ([source](https://doi.org/10.1186/S13731-024-00391-7))

### `ACAD-051` — authorship_affiliation_sole_retraction_trigger (`PRIMARY`)
- **DON'T:** NEVER list unverified co-authors, inaccurate institutional affiliations, or dubious authorship arrangements even if the experimental text appears intact.
- **WHEN:** When finalizing author lists and institutional affiliations for biomedical or environmental-research submissions.
- **WHY:** Authorship and affiliation integrity is an independent condition of scholarly validity; once post-publication scrutiny on PubPeer flags authorship or affiliation anomalies, journals can retract the entire paper years later on those grounds alone.
- **PROOF:** Environmental Research paper "Biomacromolecules of chitosan – Bacopa saponin based LipL32 gene delivery system for leptospirosis therapy" (7/15/2021 -> Retracted 12/16/2026; Reasons: Concerns/Issues about Authorship/Affiliation; PubPeer linked). ([source](https://doi.org/10.1016/j.envres.2021.111699))

### `ACAD-052` — rogue_editor_conflict_of_interest (`PRIMARY`)
- **DON'T:** NEVER allow a handling editor with an undisclosed conflict of interest to assign reviewers or accept manuscripts without independent editorial-board auditing.
- **WHEN:** When assigning handling editors for regular submissions or special issues where editors hold undisclosed ties or conflicts of interest with submitting authors.
- **WHY:** A rogue editor with an undisclosed conflict of interest bypasses impartial peer review and admits compromised work; third-party investigations later expose the editorial breach, forcing retroactive retractions up to eight years post-publication even over author objections.
- **PROOF:** Characterization and source apportionment of marine aerosols over the East China Sea (Science of The Total Environment, published 10/15/2018, retracted 12/17/2026 for Conflict of Interest, Rogue Editor, Investigation by Third Party, Objections by Author(s), and Unreliable Results and/or Conclusions). ([source](https://doi.org/10.1016/j.scitotenv.2018.10.174))

### `ACAD-053` — compromised_peer_review_authorship_ring (`PRIMARY`)
- **DON'T:** NEVER accept manuscripts without independently verifying reviewer identities and co-author institutional affiliations against official institutional records.
- **WHEN:** During editorial triage and peer-review assignment for computational or multi-author manuscripts using author-suggested reviewers or unverified institutional email domains.
- **WHY:** Paper-mill and manipulation rings pair fabricated or unverified co-authorships and affiliations with compromised peer review to secure unearned acceptance, which invalidates the review record and triggers publisher retraction years later once the network is uncovered.
- **PROOF:** Triamcinolone Acetonide Produced by Bacillus velezensis YEBBR6 Exerts Antagonistic Activity Against Fusarium oxysporum f. sp. Cubense: A Computational Analysis (Molecular Biotechnology, published 8/9/2023, retracted 10/13/2026 for Compromised Peer Review, Concerns/Issues about Authorship/Affiliation, and Unreliable Results and/or Conclusions). ([source](https://doi.org/10.1007/s12033-023-00797-w))

### `ACAD-054` — unverified_authorship_affiliation_claim (`PRIMARY`)
- **DON'T:** NEVER list unverified co-authors, gift authorships, or unapproved institutional affiliations on a manuscript even when the underlying technical calculations are valid.
- **WHEN:** At submission, revision, and proof approval for multi-author engineering and materials-science manuscripts across external or cross-institution teams.
- **WHY:** Journals treat authorship and affiliation misrepresentation as a standalone integrity violation rather than a clerical erratum; post-publication affiliation or authorship challenges trigger rapid retraction within months without needing any flaw in the technical results.
- **PROOF:** Design of a dual-band metamaterial absorber via dispersion parameter engineering (Optical Materials Express, published 3/10/2026, retracted 6/11/2026 solely for Concerns/Issues about Authorship/Affiliation). ([source](https://doi.org/10.1364/OME.589284))

### `ACAD-055` — computational_docking_image_duplication (`PRIMARY`)
- **DON'T:** NEVER exempt computational screening, molecular docking, or in-silico visualization figures from pre-publication image-duplication forensic checks.
- **WHEN:** When preparing or peer-reviewing computational biology, virtual screening, or structural docking papers containing rendered multi-panel binding poses or plots.
- **WHY:** Authors and editors often assume image forensics apply only to wet-lab blots or microscopy, yet duplicated rendered figures in computational screening studies are flagged by third-party PubPeer sleuths and invalidate the screening conclusions years later despite author objections.
- **PROOF:** Blue Biotechnology: Computational Screening of Sarcophyton Cembranoid Diterpenes for SARS-CoV-2 Main Protease Inhibition (Marine Drugs, published 7/13/2021, retracted 12/4/2026 for Duplication of/in Image, Unreliable Image, Investigation by Third Party, Objections by Author(s), and Unreliable Results and/or Conclusions; PubPeer 03EAF6025BDBF51B4DFB2F802A5D08). ([source](https://doi.org/10.3390/md19070391))

### `ACAD-056` — missing_raw_images_long_term_audit (`PRIMARY`)
- **DON'T:** NEVER publish experimental cell-biology or assay figures without archiving immutable, uncropped original images and raw underlying datasets for long-term audit.
- **WHEN:** Whenever publishing wet-lab cell-death, microscopy, or blot figures that remain subject to post-publication forensic scrutiny more than a decade after publication.
- **WHY:** When post-publication image duplication allegations emerge even 14 years later, failing to produce original uncropped source images and raw data removes the only verifiable defense, forcing the journal to deem the results unreliable and retract the paper.
- **PROOF:** In vitro evaluation of Pandanus amaryllifolius ethanol extract for induction of cell death on non-hormone dependent human breast adenocarcinoma MDA-MB-231 cell via apoptosis (BMC Complementary and Alternative Medicine, published 8/22/2012, retracted 6/27/2026 for Duplication of/in Image and Original Data and/or Images not Provided and/or not Available; PubPeer 1F876D49577CDD10BAD3D8956AE860). ([source](https://doi.org/10.1186/1472-6882-12-134))

### `ACAD-057` — cross_paper_image_plagiarism (`PRIMARY`)
- **DON'T:** NEVER reuse, crop, or adapt experimental figure panels from previously published studies without explicit attribution, copyright clearance, and independent validation.
- **WHEN:** When assembling multi-panel molecular genetics or oncology figures across related projects, follow-up studies, or shared laboratory image repositories.
- **WHY:** Cross-publication image reuse is classified as both image duplication and image plagiarism; even a decade later and despite author objections or euphemistic notice framing, external panel appropriation invalidates experimental novelty and compels full retraction.
- **PROOF:** The PU.1-Modulated MicroRNA-22 Is a Regulator of Monocyte/Macrophage Differentiation and Acute Myeloid Leukemia (PLoS Genetics, published 9/12/2016, retracted 7/9/2026 for Plagiarism of Image, Duplication of/in Image, Euphemisms for Plagiarism, Objections by Author(s), and Unreliable Results and/or Conclusions; PubPeer C9A236C37AB07130780A859B845634). ([source](https://doi.org/10.1371/JOURNAL.PGEN.1006259))

### `ACAD-058` — image_duplication_euphemism_rebuttal_failure (`PRIMARY`)
- **DON'T:** DO NOT rely on euphemistic framing such as accidental panel overlap to avoid retracting experimental studies with duplicated figures and compromised underlying data.
- **WHEN:** During post-publication PubPeer investigations or editorial misconduct inquiries involving duplicated panels in preclinical animal or oxidative-stress assays.
- **WHY:** Softened explanations and formal author objections cannot rehabilitate a record once duplicated images establish that the underlying dataset is unreliable, causing investigations to escalate past corrections into full retraction years after publication.
- **PROOF:** Folic acid and melatonin mitigate diabetic nephropathy in rats via inhibition of oxidative stress (Nutrition and Metabolism, published 1/14/2020, retracted 6/3/2026 for Duplication of/in Image, Euphemisms for Duplication, Objections by Author(s), and Unreliable Data; PubPeer 3505D1C385C7D9AF7A6E4A1ED4A41C). ([source](https://doi.org/10.1186/S12986-019-0419-7))

### `ACAD-059` — post_publication_publisher_image_audit (`PRIMARY`)
- **DON'T:** NEVER assume passing peer review protects duplicated signaling-pathway figures from rapid publisher-initiated forensic screening after publication.
- **WHEN:** When submitting cell-migration, invasion, or signaling-pathway papers to biomedical publisher portfolios operating post-publication integrity audits.
- **WHY:** Major publishers continuously run automated and manual image-integrity checks on recently published articles; duplicated figure panels immediately flag the supporting data as unreliable and trigger publisher-driven retraction within one year of publication.
- **PROOF:** Antiphospholipid antibodies inhibit the migration and invasion of trophoblast cells by suppressing the JNK/C-Jun/MMP1 signaling pathway (Journal of Translational Medicine, published 5/23/2025, retracted 5/30/2026 for Duplication of/in Image, Investigation by Journal/Publisher, and Unreliable Data). ([source](https://doi.org/10.1186/S12967-025-06596-Y))

### `ACAD-060` — undisclosed_llm_systematic_review (`PRIMARY`)
- **DON'T:** NEVER submit a systematic review containing undisclosed computer-generated or computer-aided synthesis prose without human verification and explicit disclosure.
- **WHEN:** When authoring or refereeing clinical, reproductive-health, or public-health systematic reviews drafted with generative AI or automated synthesis tools.
- **WHY:** Computer-generated content in evidence syntheses introduces unverified claims, synthetic phrasing artifacts, and compromised study selection that fail post-publication editorial scrutiny, resulting in full retraction within six months of publication.
- **PROOF:** Sexual and reproductive health in disasters: A systematic review of digital health and multipurpose prevention technologies (MRIMS Journal of Health Sciences, published 1/21/2026, retracted 7/8/2026 for Computer-Aided Content or Computer-Generated Content, Concerns/Issues about Article, and Investigation by Journal/Publisher). ([source](https://doi.org/10.4103/MJHS.MJHS_78_25))

### `ACAD-061` — missing_third_party_approval_escalation (`PRIMARY`)
- **DON'T:** NEVER publish human-subjects, clinical, or nursing-intervention studies without verifiable prior authorization from every required third-party institution or data custodian.
- **WHEN:** Before accepting workplace, hospital, or clinical-staff intervention trials that rely on institutional access, third-party datasets, or proprietary assessment tools.
- **WHY:** Publishing without documented third-party approval legally and ethically invalidates the research record regardless of reported outcomes; milder initial editorial notices cannot cure missing authorization and are subsequently upgraded to full retraction.
- **PROOF:** The effect of balint practice on reducing stress, anxiety and depression levels of psychiatric nurses and improving empathy level (BMC Nursing, published 8/13/2024, retracted 6/18/2026 for Lack of Approval from Third Party and Upgrade/Update of Prior Notice(s)). ([source](https://doi.org/10.1186/S12912-024-02189-0))

### `ACAD-062` — review_article_text_plagiarism (`PRIMARY`)
- **DON'T:** NEVER copy or lightly paraphrase unattributed source passages when compiling broad literature review manuscripts across scientific domains.
- **WHEN:** When drafting narrative or synthesis review papers summarizing prior literature in microbiology, ecology, or climate science.
- **WHY:** Treating review articles as mere summaries subject to looser originality standards fails text-similarity audits; copied or minimally altered passages trigger post-publication plagiarism investigations and retraction even when notices use softened overlap language.
- **PROOF:** The invisible architects: microbial communities and their transformative role in soil health and global climate changes (Environmental Microbiome, published 3/25/2025, retracted 7/9/2026 for Plagiarism of/in Article and Euphemisms for Plagiarism). ([source](https://doi.org/10.1186/S40793-025-00694-6))

### `ACAD-063` — physical_property_data_anomaly_scrutiny (`PRIMARY`)
- **DON'T:** NEVER publish multi-parameter optical or radiation-shielding property tables without raw measurement logs and physical-consistency verification across compositions.
- **WHEN:** When submitting experimental or calculated materials-science datasets reporting optical constants and gamma-ray attenuation metrics across glass or alloy series.
- **WHY:** Numeric physical-property tables are audited post-publication by third-party domain sleuths on PubPeer for unphysical trends, internal inconsistencies, or fabricated attenuation curves, invalidating the characterization conclusions and causing retraction years later.
- **PROOF:** Evaluation of optical and gamma ray shielding features for tungsten-based bismuth borate glasses (Optical Materials, published 5/20/2020, retracted 11/26/2025 for Concerns/Issues about Data, Investigation by Third Party, and Unreliable Results and/or Conclusions; PubPeer 54326D08C09D872667D5256BB371F7). ([source](https://doi.org/10.1016/j.optmat.2020.109981))

### `ACAD-016` — academic_authorship (`ENCYC`)
- **DON'T:** DO NOT claim or grant academic authorship solely for writing an entire scholarly manuscript without participating in at least one other research phase.
- **WHEN:** When assigning co-authorship under scholarly publishing standards that require multi-phase intellectual contribution beyond drafting prose.
- **WHY:** Academic authorship establishes accountability for both research integrity and discovery priority; composing the text alone without participating in experimental design, execution, or analysis fails multi-phase authorship criteria and invalidates credit claims during tenure and promotion review.
- **PROOF:** Multi-phase scholarly journal authorship standards governing academic employment, promotion, and tenure evaluation ([source](https://en.wikipedia.org/wiki/Academic_authorship))

### `ACAD-017` — academic_authorship (`ENCYC`)
- **DON'T:** NEVER assume experimental design and data analysis automatically guarantee authorship—or exclude a non-writing analyst—without checking the target journal's writing-contribution mandate.
- **WHEN:** When allocating authorship across research consortia, students, or assistants where data analysts or designers did not draft the manuscript text.
- **WHY:** Disciplinary norms conflict: some fields credit experimental design and data analysis with authorship despite minimal text composition, whereas many scholarly journals strictly require contributing to writing the article itself, causing improper exclusion or editorial rejection.
- **PROOF:** Divergent disciplinary and scholarly journal authorship rules documented in academic publishing norms ([source](https://en.wikipedia.org/wiki/Academic_authorship))

### `ACAD-018` — academic_retractions (`ENCYC`)
- **DON'T:** DO NOT issue a retraction for minor localized errors or deploy retraction as a punitive sanction against authors.
- **WHEN:** When handling post-publication errors in academic articles that do not render the core results and conclusions seriously flawed or essentially incorrect.
- **WHY:** Retraction exists solely to disavow unreliable literature and protect record integrity, not to punish researchers; using retraction for minor typos or disciplinary retaliation distorts the boundary between routine corrections and invalidated science.
- **PROOF:** Academic retraction guidelines distinguishing full disavowal from minor corrections (illustrated by Benjamin Wilson's 1756 paper retracted for serious error) ([source](https://en.wikipedia.org/wiki/Retraction_%28publishing%29))

### `ACAD-019` — academic_retractions (`ENCYC`)
- **DON'T:** DO NOT cite retraction volumes as proof that science reliably self-corrects, nor assume every retraction originates from misconduct.
- **WHEN:** When auditing biomedical and life sciences literature integrity or diagnosing the cause of a specific paper's retraction.
- **WHY:** Although most biomedical and life sciences retractions involve scientific misconduct, treating retractions as automatic self-correction is a documented myth because much misconduct goes unflagged, while honest fundamental mistakes like Benjamin Wilson's 1756 paper also trigger retractions.
- **PROOF:** Biomedical and life sciences retraction analyses alongside Benjamin Wilson's 1756 error-based retraction ([source](https://en.wikipedia.org/wiki/Retraction_%28publishing%29))

### `ACAD-020` — bibliometrics_integrity (`ENCYC`)
- **DON'T:** NEVER form collusive cross-citation pacts to insert excessive or irrelevant citations ("citation stacking") to inflate impact metrics.
- **WHEN:** When compiling reference lists across co-author groups or specialist journals where citations lack strong topical relevance.
- **WHY:** While small specialist fields exhibit natural mutual citation, collusive citation stacking leaves structural anomalies in the citation graph that publishers detect via network analysis, triggering sanctions against implicated authors and journals.
- **PROOF:** Citation cartel detections across mathematics, medicine, and dentistry via citation-graph network analysis ([source](https://en.wikipedia.org/wiki/Citation_cartel))

### `ACAD-021` — bibliometrics_integrity (`ENCYC`)
- **DON'T:** NEVER accuse named journals or authors of running a "citation cartel" without intent proof, and NEVER delay sanctions while waiting to prove subjective intent.
- **WHEN:** When editorial teams or publishers adjudicate suspected citation-stacking anomalies identified in citation networks.
- **WHY:** Proving collusive intent is difficult enough that publishers avoid the formal "citation cartel" label; waiting for proof of intent lets citation inflation persist, whereas acting on objective citation-graph anomalies curbs individual journals and authors without defamation exposure.
- **PROOF:** Publisher enforcement practices against suspected citation stacking detected through citation-graph network analysis ([source](https://en.wikipedia.org/wiki/Citation_cartel))

### `ACAD-022` — evidence_synthesis (`ENCYC`)
- **DON'T:** DO NOT weight small, non-randomized studies on par with large randomized studies when evaluating empirical literature.
- **WHEN:** Reviewing or synthesizing a body of published empirical studies vulnerable to selective positive-result reporting.
- **WHY:** Small and non-randomized studies exhibit disproportionately high susceptibility to error and analytical bias, amplifying false-positive distortion in published literatures unless systematically discounted.
- **PROOF:** Metascience publication-bias controls combining p-curve analysis with disfavoring small and non-randomized studies. ([source](https://en.wikipedia.org/wiki/Publication_bias))

### `ACAD-023` — publication_ethics (`ENCYC`)
- **DON'T:** NEVER partition a single coherent research dataset into multiple fragmented papers ("salami slicing") to multiply publication counts.
- **WHEN:** When preparing manuscripts from a unified research dataset for submission to scholarly journals.
- **WHY:** Splitting one dataset across multiple minimally publishable papers inflates publication metrics while severing statistical and methodological context that would reveal limitations or non-independence if reported together.
- **PROOF:** Academic salami-slicing publication malpractice (named after Mátyás Rákosi's 1945–1949 USSR Eastern Bloc incremental takeover strategy) ([source](https://en.wikipedia.org/wiki/Salami_slicing_tactics))

### `ACAD-024` — publishing_ethics_coi (`ENCYC`)
- **DON'T:** NEVER treat conflict-of-interest (COI) disclosure alone as sufficient to neutralize bias or protect research integrity.
- **WHEN:** When managing financial, sponsor, editorial, or reviewer conflicts of interest in peer-reviewed publishing.
- **WHY:** Disclosing a conflict does not remove the underlying incentive or cognitive skew; disclosed COIs continue to bias study framing, peer evaluation, and editorial decisions, degrading research quality and harming the public good.
- **PROOF:** Academic publishing conflict-of-interest governance studies demonstrating residual harm even after disclosure ([source](https://en.wikipedia.org/wiki/Conflicts_of_interest_in_academic_publishing))

### `ACAD-025` — publishing_ethics_coi (`ENCYC`)
- **DON'T:** DO NOT restrict conflict-of-interest screening solely to manuscript authors while exempting sponsors, peer reviewers, journal staff, and publishers.
- **WHEN:** When establishing or auditing conflict-of-interest policies at scholarly journals and research institutions.
- **WHY:** Conflicts operate at every gatekeeping layer—sponsors, reviewers, editorial staff, and publishers—so author-only COI declarations leave upstream funding pressure and downstream peer-review or publisher biases unchecked.
- **PROOF:** Academic publishing COI standards covering sponsors, authors, journals, journal staff, publishers, and peer reviewers ([source](https://en.wikipedia.org/wiki/Conflicts_of_interest_in_academic_publishing))

### `ACAD-026` — publishing_ghostwriting (`ENCYC`)
- **DON'T:** DO NOT rely on euphemistic "researcher" or "research assistant" credits to mask uncredited ghostwriting in authenticity-driven genres.
- **WHEN:** When attributing lyrics, memoirs, or creative works in high-visibility commercial markets where audiences expect sole-author authenticity.
- **WHY:** While classical patron commissions and visual-art silk-screen workshops openly relied on uncredited or assistant labor, modern authenticity-sensitive genres treat concealed or euphemistically disguised writing as deceptive, triggering reputational backlash when exposed.
- **PROOF:** Hip-hop ghostwriting controversies contrasted with historical patron and studio workshop attribution (Wolfgang Amadeus Mozart; Andy Warhol) ([source](https://en.wikipedia.org/wiki/Ghostwriter))

### `ACAD-027` — replication_methodology (`ENCYC`)
- **DON'T:** NEVER equate validating an analysis on an existing dataset (narrow reproducibility) with independent empirical replication.
- **WHEN:** Auditing or verifying published empirical claims in psychology, medicine, or other natural and social sciences.
- **WHY:** Re-running code or statistical checks on the original dataset only verifies analytical consistency and cannot expose dataset-specific noise, sampling artifacts, or experimental flaws that only new, independent data reveal.
- **PROOF:** Metascience distinction between narrow reproducibility and independent replication established during the 2010s replication crisis. ([source](https://en.wikipedia.org/wiki/Replication_crisis))

### `ACAD-028` — replication_methodology (`ENCYC`)
- **DON'T:** DO NOT treat single or classic published empirical findings as settled scientific knowledge prior to independent replication with new data.
- **WHEN:** Relying on published studies in psychology, medicine, or natural/social sciences as foundational premises for theory, clinical practice, or further research.
- **WHY:** Systematic reexaminations during the replication crisis proved that widely cited classic findings frequently fail to reproduce with independent data, collapsing downstream theories built on unreplicated results.
- **PROOF:** 2010s replication crisis systematic reexaminations of classic studies in psychology and medicine. ([source](https://en.wikipedia.org/wiki/Replication_crisis))

### `ACAD-029` — research_design_reporting (`ENCYC`)
- **DON'T:** DO NOT begin collecting empirical data without first preregistering study methods and planned analyses on an open registry.
- **WHEN:** Designing confirmatory empirical studies intended for peer-reviewed publication where outcome-dependent analytical flexibility could arise.
- **WHY:** Without pre-collection preregistration (e.g., at the Center for Open Science), analytical choices cannot be audited against a priori plans, enabling post hoc dredging and selective suppression of null outcomes.
- **PROOF:** Journal preregistration requirements instituted with the Center for Open Science to curb publication bias and data dredging. ([source](https://en.wikipedia.org/wiki/Publication_bias))

### `ACAD-030` — research_integrity (`ENCYC`)
- **DON'T:** DO NOT equate unaccounted measurement error or uncontrolled experimental parameters with intentional data fabrication without establishing intent to deceive.
- **WHEN:** When triaging anomalous experimental results where researchers failed to control parameters or account for measurement error.
- **WHY:** Intentional fabrication (reporting unconducted experiments or manipulating data for a desired outcome) requires intent to deceive, whereas failing to control parameters or account for measurement error reflects academic incompetence or malpractice; conflating them misclassifies negligence as fraud or obscures genuine deception.
- **PROOF:** Research misconduct adjudication standards distinguishing intentional data fabrication from measurement-error and parameter-control malpractice ([source](https://en.wikipedia.org/wiki/Data_fabrication))

### `ACAD-031` — research_integrity (`ENCYC`)
- **DON'T:** DO NOT rely on internal university investigations as definitive, impartial adjudications of data fabrication allegations.
- **WHEN:** When assessing institutional responses to suspected data fabrication in published faculty research (as distinct from routine student lab/homework cheating).
- **WHY:** Unlike minor student assignment cheating contained internally, faculty misconduct implicates institutional reputation, causing university investigations to be frequently inadequate, opaque, and poorly conducted and undermining institutional self-policing of research integrity.
- **PROOF:** Empirical critiques of university research-misconduct investigations demonstrating inadequate, opaque self-policing ([source](https://en.wikipedia.org/wiki/Data_fabrication))

### `ACAD-032` — research_reporting (`ENCYC`)
- **DON'T:** NEVER present a post hoc hypothesis formulated after inspecting study results in a report's introduction as if it were an a priori hypothesis.
- **WHEN:** Drafting the introduction and theoretical framing of an empirical paper after conducting post hoc analysis or theorizing on observed results.
- **WHY:** Falsely portraying post hoc theorizing as pre-existing prediction disguises exploratory data-fitting as confirmatory testing and corrupts the evidentiary weight of statistical significance.
- **PROOF:** Norbert Kerr's formalization of HARKing (Hypothesizing After the Results are Known) in social psychology. ([source](https://en.wikipedia.org/wiki/HARKing))

### `ACAD-033` — research_reporting (`ENCYC`)
- **DON'T:** DO NOT omit an original a priori hypothesis from a research report after seeing its test results fail.
- **WHEN:** Writing up a study whose pre-test a priori hypothesis was disconfirmed or yielded null results while post hoc patterns appear publishable.
- **WHY:** Deleting failed a priori predictions alongside post hoc hypothesis substitution conceals falsified expectations and systematically overstates theoretical predictive accuracy in the literature.
- **PROOF:** Norbert Kerr's taxonomy of HARKing practices in empirical research reporting. ([source](https://en.wikipedia.org/wiki/HARKing))

### `ACAD-034` — scholarly_publishing (`ENCYC`)
- **DON'T:** NEVER submit manuscripts to fee-charging journals that deviate from standard peer-review procedures, lack editorial transparency, or use aggressive solicitation.
- **WHEN:** Responding to unsolicited submission invitations or facing pressure to publish rapidly, particularly as new scholars or researchers in developing countries.
- **WHY:** Deceptive "write-only" publishers accept virtually any article for payment without genuine peer review; resulting papers typically receive zero citations over the next five years and erode scholarly credibility.
- **PROOF:** Jeffrey Beall's 2012 identification of open-access predatory publishers and a 2022 112-country survey showing most predatory-journal articles receive zero citations in five years. ([source](https://en.wikipedia.org/wiki/Predatory_publishing))

### `ACAD-035` — scholarly_publishing (`ENCYC`)
- **DON'T:** DO NOT knowingly publish in low-quality or fraudulent predatory journals or conferences to satisfy career-advancement quotas.
- **WHEN:** Selecting publication venues under publish-or-perish career pressure without clearing blacklists (Beall's List, Cabell's blacklist) and whitelists.
- **WHY:** Knowingly patronizing fraudulent pay-to-publish venues corrupts the scholarly record, traps research in un-cited write-only outlets, and exposes academic records to blacklist detection.
- **PROOF:** 2022 international survey across 112 countries finding career advancement was the top reason cited by scholars who knowingly used predatory venues. ([source](https://en.wikipedia.org/wiki/Predatory_publishing))

### `ACAD-036` — scientometrics_evaluation (`ENCYC`)
- **DON'T:** DO NOT use Journal Impact Factor (JIF) to compare journals or research output across different academic disciplines.
- **WHEN:** Ranking journals, departments, or interdisciplinary proposals using Clarivate's 2-year mean article citation metric.
- **WHY:** Both total citation volume and citation timing—specifically first-year versus second-year-and-beyond citation accrual—vary widely across disciplines, rendering cross-field JIF comparisons meaningless.
- **PROOF:** Scientometric analysis of Clarivate Web of Science Journal Impact Factor's 2-year citation window across subject areas. ([source](https://en.wikipedia.org/wiki/Impact_factor))

### `ACAD-037` — scientometrics_evaluation (`ENCYC`)
- **DON'T:** NEVER use a journal's Impact Factor as a decision criterion for faculty promotion or grant funding quality assessments.
- **WHEN:** Evaluating individual manuscripts, researchers, or funding proposals based on the publishing venue's JIF score.
- **WHY:** JIF reflects only a 2-year journal-level citation mean rather than individual paper quality; tying career rewards to it distorts good scientific practices while persisting solely because it is easy to calculate.
- **PROOF:** Critiques of university promotion boards and funding bodies misusing Clarivate Web of Science Journal Impact Factor. ([source](https://en.wikipedia.org/wiki/Impact_factor))

### `ACAD-038` — scientometrics_incentives (`ENCYC`)
- **DON'T:** NEVER convert an observed statistical regularity or proxy metric into an institutional target for control or evaluation.
- **WHEN:** Applying administrative or control pressure onto an empirical indicator or statistical regularity as a performance target.
- **WHY:** Once a measure becomes a target, actors optimize directly for the indicator rather than the underlying reality, causing the observed statistical regularity to collapse.
- **PROOF:** Charles Goodhart's 1975 article on United Kingdom monetary policy establishing Goodhart's law. ([source](https://en.wikipedia.org/wiki/Goodhart%27s_law))

## Tier B — Behavioral, Cognitive & Social Mechanics (3)

### `ACAD-039` — cognitive_bias_methodology (`ENCYC`)
- **DON'T:** NEVER design experiments or evidence searches solely to gather data confirming a preferred hypothesis while ignoring alternative hypotheses.
- **WHEN:** When testing hypotheses or reviewing evidence on desired outcomes, emotionally charged topics, or entrenched prior beliefs.
- **WHY:** One-sided testing and selective exposure prevent disconfirming observations from entering the dataset and generate illusory correlations—false perceptions of association between unrelated events—corrupting scientific and financial decisions.
- **PROOF:** 1960s psychological hypothesis-testing experiments and selective-exposure confirmation-bias research ([source](https://en.wikipedia.org/wiki/Confirmation_bias))

### `ACAD-040` — cognitive_bias_methodology (`ENCYC`)
- **DON'T:** DO NOT expect identical ambiguous evidence to resolve polarized disputes, and DO NOT anchor on early-series evidence or retain beliefs after falsification.
- **WHEN:** When interpreting sequential evidence streams or adjudicating polarized scientific, organizational, or political disagreements.
- **WHY:** Biased interpretation and selective recall cause shared ambiguous evidence to intensify disagreement (attitude polarization), overweight initial items in a sequence (irrational primacy effect), and sustain discredited conclusions (belief perseverance) long after supporting evidence is falsified.
- **PROOF:** Empirical psychology findings on attitude polarization, belief perseverance, and the irrational primacy effect ([source](https://en.wikipedia.org/wiki/Confirmation_bias))

### `ACAD-041` — metascience_publishing (`ENCYC`)
- **DON'T:** NEVER withhold or decline to submit empirical study results simply because they yield null findings or fail to replicate an established effect.
- **WHEN:** Completing a methodologically sound study whose null results lead investigators to assume an error, lose interest, or anticipate reviewer disinterest.
- **WHY:** Investigator self-censorship generates non-response bias and creates a 3:1 publication skew toward positive findings, leaving unpublished null evidence virtually impossible to retrieve and distorting scientific consensus.
- **PROOF:** Metascience finding that statistically significant studies are 3x more likely to be published than null-result studies of equivalent design and execution quality. ([source](https://en.wikipedia.org/wiki/Publication_bias))
