# Pharma Manufacturing & Wet-Lab (`100` distilled walls · `15` Diamond S3)

> Ritonavir polymorphism, HeLa/Mycoplasma contamination, GMP & cold chain  
> Pillar: [Biology, Medicine & Human Dynamics](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (70)

### `LAB-069` — bankruptcy_mdl_jurisdiction_transfer (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely on local state-court venue protections to isolate downstream clinics once a bankrupt compounder's trustee invokes federal MDL transfer.
- **WHEN:** When a compounding supplier enters Chapter 11 bankruptcy amid contamination tort litigation involving downstream administering clinics.
- **WHY:** Under 28 U.S.C. § 1334(b) "related to" bankruptcy jurisdiction, the compounder's bankruptcy trustee can move to transfer state-court personal injury and wrongful death actions against third-party clinics directly into the federal MDL transferee district, as occurred with 20 Virginia state-court actions.
- **PROOF:** In re New England Compounding Pharmacy, Inc. Products Liability Litigation (MDL No. 2419, 28 U.S.C. § 1334(b), 2014-08-12) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAB-083` — fda_preemption_compliance_trap (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT treat Buckman implied preemption of FDA reporting omissions (21 C.F.R. §§ 815.39, 814.84) as legal immunity for shipping non-conforming device hardware.
- **WHEN:** Evaluating civil liability exposure after omitting a PMA Supplement (21 C.F.R. § 815.39) or annual report entry (21 C.F.R. § 814.84) for a device change.
- **WHY:** While private claims premised purely on missed FDA filings or derivative 21 U.S.C. § 351 misbranding/adulteration theories are impliedly preempted, courts cleave those away and allow tort suits to proceed on the PMA spec deviation and § 820.30(g) gap.
- **PROOF:** Purchase ex rel. Purchase-Weatherly v. Advanced Bionics, LLC, W.D. Tenn. (2011-08-04), *695-696 (preemption split between reporting rules vs. design deviation and § 820.30(g)) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAB-084` — controlled_substance_quantitative_assay (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER stop at qualitative presence detection across multi-container bulk samples when statutory culpability is governed by a 'pure weight' rather than 'aggregate weight' standard.
- **WHEN:** Running forensic or QC analytical assays on multi-bag bulk lots (e.g., 20 bags totaling ~9 lbs) under pure-weight thresholds (NY Penal Law §§ 221.55, 221.25, 220.41(4)).
- **WHY:** Confirming qualitative analyte presence in unknown concentrations without performing a valid quantitative pure-weight determination legally forecloses felony-grade threshold proof for anything beyond minute quantities.
- **PROOF:** People v. Davis, New York County Courts (1978-09-05), *1013 (NY State Police chemist unable to quantify pure weight across 20 bags) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAB-086` — unapproved_drug_importation_apa_risk (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER rely on discretionary agency import tolerance to bring unapproved, misbranded foreign injectable drugs (such as sodium thiopental) into the U.S. for state protocols.
- **WHEN:** State agencies (such as correctional departments) import a misbranded, unapproved foreign drug with FDA acquiescence outside an approved NDA/ANDA.
- **WHY:** Importing a misbranded, unapproved new drug implicates FDCA 21 U.S.C. § 381(a) and subjects even FDA's import-enforcement allowance to federal litigation and appeal under the Administrative Procedure Act, 5 U.S.C. § 706(2)(A).
- **PROOF:** Cook v. Food & Drug Administration, D.C. Cir. No. 12-5176 (2013-07-23) (APA 5 U.S.C. § 706(2)(A) and FDCA 21 U.S.C. § 381(a) challenge over state sodium thiopental imports) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAB-095` — nonsterile_preservative_burkholderia (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER rely on 0.13% benzalkonium chloride (BZK) antimicrobial activity alone without validated preservative efficacy and lot-release screening for Burkholderia contaminans, yeast, and mold.
- **WHEN:** When manufacturing and releasing aqueous non-sterile antimicrobial wipes or liquid topical formulations preserved with quaternary ammonium compounds (0.13% BZK in 160-count canisters).
- **WHY:** Burkholderia cepacia complex organisms such as B. contaminans possess intrinsic efflux and outer-membrane resistance to quaternary ammonium biocides, allowing them plus yeasts and molds to survive, form biofilms in water/wipe systems, and cause severe opportunistic bloodstream or pulmonary infections upon dermal use.
- **PROOF:** FDA Class I Recall D-0657-2021 (Sanit Technologies, LLC dba Durisan, Durisan Antimicrobial Solutions 0.13% Benzalkonium Chloride Hand Sanitizing Wipes 160-count canister, UPC 8 52379 00631 8: internal testing found lots contaminated with Burkholderia contaminans and/or yeast and mold). ([source](https://api.fda.gov/drug/enforcement.json?search=recall_number:%22D-0657-2021%22))

### `LAB-099` — api_adulterant_analogue_screening (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER rely solely on parent-compound targeted assays when screening oral supplement blends for PDE-5 inhibitor adulteration.
- **WHEN:** When performing analytical QC or supplier qualification on single-dose oral capsules or blister packs marketed as herbal sexual-enhancement dietary supplements.
- **WHY:** Illicit upstream suppliers spike unapproved structural analogues of sildenafil alongside sildenafil and tadalafil to evade standard single-target retention-time screens; uncharacterized analogues retain vasodilatory potency that triggers life-threatening hypotension with nitrates and classifies the product as an unapproved drug.
- **PROOF:** FDA Class I Drug Recall D-1336-2014 (Schindele Enterprises dba Midwest Wholesale): SEXY MONKEY 2000 mg 1-count blister dietary supplements were found to contain undeclared sildenafil, an analogue of sildenafil, and/or tadalafil. ([source](https://api.fda.gov/drug/enforcement.json?search=recall_number:%22D-1336-2014%22))

### `LAB-144` — medicaid_amp_rebate_cap (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER keep legacy drugs with cumulative CPI-U price hikes active in Medicaid after ARPA Section 9816 without modeling >100% AMP rebates.
- **WHEN:** Managing portfolio pricing, WAC resets, or Medicaid Drug Rebate Program participation for mature branded or specialty SKUs.
- **WHY:** With the 100% Average Manufacturer Price (AMP) rebate cap eliminated on Jan 1, 2024, accumulated CPI-U inflationary penalties can push mandatory Medicaid rebates above 100% of AMP—forcing the manufacturer to lose money on every unit dispensed to Medicaid.
- **PROOF:** Section 9816 of ARPA (2021) eliminated the 100% AMP Medicaid rebate cap effective Jan 1, 2024, creating negative net-revenue exposure on legacy drugs and forcing WAC cuts (e.g., insulins) or branded discontinuations (e.g., Flovent) in favor of authorized generics. ([source](https://www.kff.org/medicaid/what-are-the-implications-of-the-recent-elimination-of-the-medicaid-prescription-drug-rebate-cap/))

### `LAB-154` — cardiac_electrophysiology_safety (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER treat absence of QT/JT prolongation or early afterdepolarizations as sufficient proof of cardiac safety when a lipophilic hERG blocker also accumulates in myocardium and inhibits cardiac INa currents.
- **WHEN:** When running preclinical or thorough-QT electrophysiology risk screens for lipophilic small molecules at supratherapeutic myocardial exposures.
- **WHY:** Use-dependent sodium-channel (INa) blockade slows conduction, widens the QRS, and shortens cardiac wavelength to precipitate lethal non-TdP ventricular fibrillation in the absence of QT prolongation, creating a dangerous blind spot in QT/TdP-only safety screens.
- **PROOF:** In rabbit heart and left-ventricular wedge electrophysiology studies (Br J Pharmacol 2012, PMC3417462), terfenadine accumulated in heart tissue and at 10 uM caused marked QRS widening, cardiac wavelength shortening, inexcitability, and 100% incidence of non-TdP ventricular tachycardia/fibrillation without QT/JT prolongation or TdP via use-dependent INa blockade. ([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC3417462/))

### `LAB-148` — preclinical_immunotoxicology (`DIAMOND-S3` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER clear an immunomodulatory antibody against human cytokine-release risk using only aqueous/soluble-phase PBMC assays without immobilized solid-phase or Fc-cross-linked presentation.
- **WHEN:** When executing preclinical in vitro human whole-blood or PBMC cytokine-release assays for therapeutic IgG antibodies targeting immune receptors.
- **WHY:** Monomeric IgG antibodies in liquid suspension fail to replicate the multivalent receptor cross-linking created in vivo by endothelial surfaces or Fc-gamma receptors, producing complete false negatives in standard soluble PBMC wells for lethal superagonists.
- **PROOF:** Post-incident testing at NIBSC (nibsc.org) proved the exact clinical TGN1412 batch caused no reaction when added in solution to human blood cells, but when dried/coated onto plastic culture wells (solid-phase immobilization), it triggered cytokine release more potently than the strongest laboratory mitogen positive control. ([source](https://nibsc.org/about_us/latest_news/nibsc_and_tgn1412.aspx))

### `LAB-015` — parenteral_presystemic_loss (`DIAMOND-S3` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT assume switching from oral to intravenous (IV) or intramuscular (IM) administration eliminates first-pass metabolism for every drug
- **WHEN:** Delivering drugs susceptible to pulmonary or vascular metabolism via IV or IM injection
- **WHY:** Although the liver is the major site, first-pass metabolism also occurs in the lungs, vasculature, and other metabolically active tissues, reducing active drug concentration prior to reaching the site of action even via parenteral routes.
- **PROOF:** Presystemic first-pass metabolism occurring in lungs, vasculature, and extrahepatic tissues during IV and IM delivery ([source](https://en.wikipedia.org/wiki/First_pass_effect))

### `LAB-001` — adulterated_supplement_api_screening (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT wholesale or retail "sexual enhancement" chocolates (e.g., Rhino-branded 10X chocolate bars) on vendor ingredient claims alone without independent analytical testing (LC-MS/HPLC) for undeclared PDE-5 inhibitors like Tadalafil.
- **WHEN:** Sourcing or distributing over-the-counter "male sexual enhancement" confectionery products packed in retail 12-piece boxes.
- **WHY:** Illicit manufacturers spike "natural" sexual enhancement chocolates with undeclared synthetic PDE-5 inhibitors (Tadalafil) to force acute efficacy; undetected APIs expose consumers—especially those taking nitrates—to life-threatening hypotension and trigger Class I FDA recalls.
- **PROOF:** FDA Food Recall H-0276-2027 (Class I): USA LESS Inc. recalled "Original Rhino Choco VIP 10X Sexual Enhancement Chocolate for Men" (10g, 12 pc packages, UPC 724087947668) due to the presence of the undeclared prescription drug ingredient Tadalafil. ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=H-0276-2027))

### `LAB-047` — device_component_change_control (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER substitute a critical device component such as a feedthrough supplier in deviation from approved PMA Supplement manufacturing and design specifications.
- **WHEN:** When manufacturing Class III or PMA-approved medical devices under an active PMA Supplement specifying component suppliers and design configurations.
- **WHY:** Deviating from manufacturing and design requirements in an approved PMA Supplement (e.g., swapping from the PA & E feedthru to the AstroSeal feedthru) removes federal express-preemption protection under Riegel and exposes the manufacturer to actionable parallel state-law tort claims.
- **PROOF:** Purchase ex rel. Purchase-Weatherly v. Advanced Bionics, LLC (W.D. Tenn., Aug. 4, 2011) — HiRes90K PMA Supplement 30 deviation from PA & E feedthru to AstroSeal feedthru. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAB-048` — cgmp_design_validation_testing (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT release finished medical devices incorporating a modified subassembly without testing finished units under actual or simulated use conditions per 21 C.F.R. § 820.30(g).
- **WHEN:** When a finished device incorporates a new or changed component (such as an alternate feedthrough) subject to FDA Quality System Regulation design validation.
- **WHY:** Omitting actual- or simulated-use testing on finished devices violates the specific mandate of 21 C.F.R. § 820.30(g), which—unlike generic CGMP clauses—establishes a concrete federal requirement supporting non-preempted parallel liability claims.
- **PROOF:** Purchase ex rel. Purchase-Weatherly v. Advanced Bionics, LLC (W.D. Tenn., Aug. 4, 2011) — failure to test finished HiRes90K devices with AstroSeal feedthrus under 21 C.F.R. § 820.30(g). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAB-049` — pharmacy_compounding_new_drug_status (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume pharmacy-compounded formulations are excluded from FDCA "new drug" classification or automatically exempt from adulteration and misbranding enforcement.
- **WHEN:** When compounding human or animal drug preparations under the Federal Food, Drug, and Cosmetic Act (21 U.S.C. §§ 300–399a).
- **WHY:** Compounded drugs qualify as "new drugs" under the FDCA as a matter of law and only receive exemption from adulteration, misbranding, and new-drug-approval mandates if they strictly satisfy every statutory condition in 21 U.S.C. §§ 353a and 360b(a).
- **PROOF:** Medical Center Pharmacy v. Eric Holder, Jr., No. 10-50031 (5th Cir., Feb. 25, 2011) — holding compounded drugs are "new drugs" exempt only upon compliance with 21 U.S.C. §§ 353a and 360b(a). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAB-052` — fdca_enforcement_equitable_restitution (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume FDCA enforcement liability for violative health or enzymatic-extract products is capped at product seizure or prospective injunctive relief.
- **WHEN:** When manufacturing or distributing dietary supplements, topical creams, or enzymatically hydrolyzed extracts found in violation of the FDCA (21 U.S.C. § 301 et seq.).
- **WHY:** District courts possess broad equitable authority under the FDCA to order full consumer restitution against violating manufacturers and responsible corporate officers, converting regulatory noncompliance into retrospective financial disgorgement.
- **PROOF:** United States v. Lane Labs-USA Inc., 427 F.3d 219 (3d Cir., Oct. 21, 2005) — affirming court jurisdiction to order consumer restitution over BeneFin, SkinAnswer, and MGN-3. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAB-053` — analytical_qc_quantitative_assay (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT substitute qualitative analyte-presence testing across multi-bag samples for a quantitative assay when compliance or grading depends on a pure-weight threshold.
- **WHEN:** When a regulatory or statutory standard specifies threshold limits on a "pure weight" (active-ingredient mass) basis rather than an "aggregate weight" basis.
- **WHY:** Qualitative identification confirming an analyte is present in some unknown amount across sampled lots cannot establish that the threshold pure mass was met, legally foreclosing proof of any quantity above minute amounts.
- **PROOF:** People v. Davis (N.Y. County Ct., Sept. 5, 1978) — State Police chemist's qualitative confirmation across 20 bags without quantitative analysis foreclosed conviction under pure-weight Penal Law §§ 221.25/221.55. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAB-068` — compounded_drug_clinic_liability (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume healthcare providers who merely administer third-party compounded injectables are shielded from product-contamination mass-tort suits.
- **WHEN:** When clinical practices or surgical centers purchase and inject compounded sterile drugs supplied by an outside compounding pharmacy.
- **WHY:** In MDL No. 2419, plaintiffs sued not only NECC and its officers and affiliates (including Ameridose, LLC), but also downstream healthcare providers such as Image Guided Pain Management, P.C. and Insight Health Corporation for personal injury and wrongful death.
- **PROOF:** In re New England Compounding Pharmacy, Inc. Products Liability Litigation (MDL No. 2419, JPML, 2014-08-12) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAB-070` — fdca_reconditioning_compliance (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER apply a proprietary or self-devised reconditioning method to flood-damaged FDCA-regulated inventory instead of the FDA-approved method.
- **WHEN:** When FDCA-regulated articles (21 U.S.C. § 301 et seq.) suffer floodwater exposure or external adulteration and are seized by federal authorities.
- **WHY:** District courts reject claimant-proposed reconditioning protocols in favor of the method approved by the FDA, leaving non-conforming seized articles subject to a court-ordered judgment for destruction.
- **PROOF:** United States v. 1,638 Cases of Adulterated Alcoholic Beverages, 624 F.2d 900 (9th Cir. 1980) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAB-071` — adulterated_lot_release_testing (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT attempt to obtain release of reconditioned FDCA-seized goods by substituting statistical sampling or administrative tolerances for FDA-approved clearance.
- **WHEN:** When petitioning a federal court to release flood-adulterated and reconditioned articles from an FDCA seizure.
- **WHY:** In the Nome flood seizure litigation, the district court rejected the claimant's demand to release reconditioned lots via sampling and administrative tolerances, entering judgment for destruction of all 1,638 seized cases.
- **PROOF:** United States v. 1,638 Cases of Adulterated Alcoholic Beverages, 624 F.2d 900 (9th Cir. 1980) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAB-074` — human_compounding_new_drug_rule (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume human pharmacy-compounded drugs sit outside the FDCA "new drug" definition or enjoy unconditional immunity from adulteration and misbranding enforcement.
- **WHEN:** When a compounding pharmacy prepares custom human medications and relies on exemption from FDCA new-drug approval.
- **WHY:** The Fifth Circuit held that compounded drugs are "new drugs" under the FDCA (21 U.S.C. §§ 300–399a); they are exempt from adulteration, misbranding, and new-drug-approval provisions only if they strictly satisfy every statutory condition in 21 U.S.C. § 353a.
- **PROOF:** Medical Center Pharmacy v. Eric Holder, Jr., No. 10-50031 (5th Cir. 2011-02-25) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAB-075` — veterinary_compounding_compliance (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT treat veterinary compounded formulations as exempt from FDCA new-drug, adulteration, or misbranding provisions unless all 21 U.S.C. § 360b(a) conditions are satisfied.
- **WHEN:** When compounding animal drugs for veterinary distribution under the FDCA regulatory framework.
- **WHY:** Because compounded drugs constitute "new drugs" under 21 U.S.C. §§ 300–399a, failing any statutory condition of 21 U.S.C. § 360b(a) strips the veterinary compounding exemption and exposes the pharmacy to full FDCA adulteration, misbranding, and unapproved-new-drug liability.
- **PROOF:** Medical Center Pharmacy v. Eric Holder, Jr., No. 10-50031 (5th Cir. 2011-02-25) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAB-077` — aseptic_processing_ip_obviousness (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT base an aseptic bioprocessing patent moat on broad claims covering sterile-air overpressure in a sterilization tunnel to block contaminant ingress.
- **WHEN:** When filing, licensing, or asserting apparatus and method patents for aseptic sterilization tunnels against packaging competitors.
- **WHY:** In IPR2015-00195 (affirmed by the Federal Circuit), claims 1–10, 14, 16–21, 25, 27, 29, and 32–36 of U.S. Patent No. 6,475,435 B1 directed to a sterile-air overpressurized sterilization tunnel were invalidated as unpatentable for obviousness.
- **PROOF:** Steuben Foods, Inc. v. Nestle USA, Inc., No. 2017-1290 / PTAB IPR2015-00195 (Fed. Cir. 2018-03-13) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAB-080` — generic_suspension_premarket_approval (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER market a copycat drug suspension without independent FDA premarket clearance under 21 U.S.C. § 360b(b) merely because its active ingredient matches an approved drug.
- **WHEN:** Manufacturing an unapproved veterinary or drug suspension (e.g., Equidantin containing nitrofurantoin) as a generic copy of an FDA-approved product (Dantafur).
- **WHY:** Sharing an active ingredient (nitrofurantoin) and clinical indications with an approved reference drug neither confers GRAS/E status nor exempts the product from 'new animal drug' status under 21 U.S.C. § 321(w), subjecting inventory to condemnation and seizure.
- **PROOF:** United States v. Undetermined Quantities of Various Articles of Drug ... Equidantin Nitrofurantoin Suspension (Appeal of Performance Products, Inc.), 675 F.2d 994 (8th Cir. 1982) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAB-081` — unapproved_drug_manufacturing_seizure (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume multi-year unchallenged commercial marketing shields an unapproved drug formulation or its manufacturing raw materials from federal seizure.
- **WHEN:** Operating a production line for a legacy unapproved drug marketed continuously for years (e.g., Equidantin sold since 1970) while holding raw inputs.
- **WHY:** Extended historical distribution without prior FDA enforcement neither grandfathers an unapproved formulation nor protects raw inventory; condemnation under the FDCA extends to both finished drug lots and materials used in manufacture.
- **PROOF:** United States v. Undetermined Quantities of Various Articles of Drug ... Equidantin Nitrofurantoin Suspension (Appeal of Performance Products, Inc.), 675 F.2d 994 (8th Cir. 1982) (Equidantin marketed since 1970) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAB-082` — pma_device_component_substitution (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER substitute a critical sealed component vendor (such as replacing a PA & E feedthru with an AstroSeal feedthru) in deviation from approved PMA Supplement specs.
- **WHEN:** Manufacturing an FDA-approved Class III medical device (e.g., HiRes90K cochlear implant under PMA Supplement 30) during component or supplier substitutions.
- **WHY:** Deviating from the specific manufacturing and design requirements locked in an approved PMA Supplement strips away federal preemption under Riegel, Kemp, and Howard, exposing the manufacturer to non-preempted parallel tort claims.
- **PROOF:** Purchase ex rel. Purchase-Weatherly v. Advanced Bionics, LLC, W.D. Tenn. (2011-08-04), *695-696 (HiRes90K PMA Supplement 30 feedthru deviation) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAB-085` — otc_carcinogen_prop65_exposure (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER overlook state-level carcinogen warning exposure (such as California Proposition 65) across OTC drug supply chains when formulations contain a listed carcinogen.
- **WHEN:** Manufacturing, private-labeling, or retailing generic or brand-name OTC antacid products (e.g., Zantac / generic equivalents) distributed into California.
- **WHY:** Detected carcinogen presence triggers multi-defendant Proposition 65 litigation against brand manufacturers, generic makers, and retailers alike, forcing prolonged FDCA preemption litigation on demurrer and appeal even where generics prevail below.
- **PROOF:** Center for Environmental Health v. Perrigo Co., Cal. Ct. App. A163682 (2023-03-09) (Prop 65 action against brand, generic, and retail sellers of OTC antacids) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `LAB-087` — oral_solid_content_uniformity (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER release narrow-therapeutic-index thyroid tablets (levothyroxine/liothyronine) manufactured from unverified API lots or without validated blend and content uniformity process controls.
- **WHEN:** When formulating or tableting low-dose, narrow-therapeutic-index oral solid dosage forms such as combination Thyroid USP (60 mg / 1 grain) tablets.
- **WHY:** An adulterated API combined with inadequate GMP mixing and tableting controls produces heterogeneous active distribution across tablets, causing individual doses to fall super-potent or sub-potent relative to label claim and triggering hypo- or hyperthyroid toxicity.
- **PROOF:** FDA Class I Recall D-1178-2018 (Westminster Pharmaceuticals LLC, Levothyroxine and Liothyronine Thyroid Tablets USP 60 mg, NDC 69367-156-04: adulterated API and lack of process controls/GMP caused failed content uniformity specifications). ([source](https://api.fda.gov/drug/enforcement.json?search=recall_number:%22D-1178-2018%22))

### `LAB-090` — foreign_label_api_adulteration (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER import or distribute foreign-language-labeled herbal or dietary tablets without analytical chemical screening for undeclared prescription APIs such as sildenafil.
- **WHEN:** When sourcing or distributing non-English-labeled oral tablets marketed outside an approved NDA/ANDA pathway for vitality or wellness indications.
- **WHY:** Undeclared sildenafil (a prescription PDE5 inhibitor) hidden inside foreign-labeled non-drug tablets bypasses clinical screening and English drug-interaction warnings, exposing patients taking nitrates or antihypertensives to life-threatening acute hypotension.
- **PROOF:** FDA Class I Recall D-0563-2018 (A&H Focal Inc., Zhonghua Niubian 2000 mg tablets in foreign-language labeling: FDA analysis detected undeclared sildenafil, making the product an unapproved new drug). ([source](https://api.fda.gov/drug/enforcement.json?search=recall_number:%22D-0563-2018%22))

### `LAB-093` — supplement_withdrawn_api_screening (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER formulate or release multi-botanical weight-loss capsules without targeted LC-MS/HPLC assay clearance against withdrawn synthetic APIs such as sibutramine and phenolphthalein.
- **WHEN:** When manufacturing, private-labeling, or distributing multi-ingredient botanical weight-loss capsules (e.g., 60-count herbal capsule blends) sold as non-prescription supplements.
- **WHY:** Supply-chain spiking with undeclared withdrawn drugs exposes unsuspecting consumers to sibutramine-induced tachycardia, hypertension, and stroke alongside phenolphthalein's genotoxic/carcinogenic and gastrointestinal risks, converting a dietary product into an illegal unapproved drug.
- **PROOF:** FDA Class I Recall D-1221-2014 (Slim Beauty USA, Magic Slim 60-count botanical capsules: FDA analysis identified undeclared sibutramine and phenolphthalein, both withdrawn/not marketed in the US). ([source](https://api.fda.gov/drug/enforcement.json?search=recall_number:%22D-1221-2014%22))

### `LAB-096` — botanical_powder_bioburden_control (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER package and release raw organic botanical root powders into retail plastic bags without validated microbial-reduction treatment and Enterobacter/Cronobacter release testing.
- **WHEN:** When milling, blending, or packaging raw dry botanical powders (such as 1 oz organic goldenseal root powder) intended for oral or mucosal consumer exposure.
- **WHY:** Soil-borne Gram-negative pathogens tolerate dry, low-water-activity botanical matrices for extended periods; without validated kill steps and pathogen screening, Enterobacter cloacae, Cronobacter sakazakii, and Cronobacter dublinensis persist in the powder and can trigger fatal sepsis or meningitis in vulnerable users.
- **PROOF:** FDA Class I Recall D-1584-2020 (Maison Terre, LLC, Goldenseal Root Powder Organic 1 oz clear plastic bag: FDA laboratory analysis found contamination with Enterobacter cloacae, Cronobacter sakazakii, and Cronobacter dublinensis). ([source](https://api.fda.gov/drug/enforcement.json?search=recall_number:%22D-1584-2020%22))

### `LAB-098` — topical_alcohol_impurity_screening (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER formulate topical antimicrobial sprays using unverified ethanol feedstocks without GC-MS screening for methanol, benzene, and acetaldehyde.
- **WHEN:** When compounding or filling topical hydroalcoholic hand sanitizer sprays (e.g., 100 mL retail spray units) from non-USP or inadequately rectified industrial ethanol streams.
- **WHY:** Unpurified or denatured alcohol streams carry co-distilled toxic volatiles—methanol (causing metabolic acidosis and optic nerve toxicity), benzene (carcinogenic aromatic solvent), and acetaldehyde—that absorb transdermally or via spray inhalation during routine dermal application.
- **PROOF:** FDA Class I Drug Recall D-0682-2021 (Scentsational Soaps & Candles Inc): Goose Creek Hand Sanitizer Aloe Watermelon Lemonade Anti-Bacterial Spray (3.38 fl oz / 100 mL) was recalled after testing positive for methanol, benzene, and acetaldehyde contamination. ([source](https://api.fda.gov/drug/enforcement.json?search=recall_number:%22D-0682-2021%22))

### `LAB-100` — weight_loss_adulterant_testing (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT accept encapsulated botanical weight-loss supplements without analytical screening for withdrawn APIs sibutramine and phenolphthalein.
- **WHEN:** When sourcing, encapsulating, or distributing natural-labeled weight-loss or bee-pollen capsule formulations (e.g., 250 mg 60-count bottles) from unverified contract suppliers.
- **WHY:** Spiking capsules with withdrawn prescription monoamine-reuptake inhibitors (sibutramine) and withdrawn stimulant laxatives (phenolphthalein) exposes consumers to unmonitored cardiovascular events, severe hypertension, and carcinogenic toxicity while converting the supplement into an unapproved drug.
- **PROOF:** FDA Class I Drug Recall D-0994-2015 (REFA Enterprises, LLC): FDA laboratory analysis of Forever Beautiful BEE POLLEN 250 mg capsules (60-count bottles) detected undeclared sibutramine and phenolphthalein. ([source](https://api.fda.gov/drug/enforcement.json?search=recall_number:%22D-0994-2015%22))

### `LAB-101` — compounding_blend_uniformity_potency (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER release compounded multi-ingredient high-potency vitamin capsules without quantitative potency assay verification for cholecalciferol.
- **WHEN:** When compounding multi-active solid oral capsules combining microgram-scale fat-soluble vitamins (cholecalciferol) with bulk co-actives and excipients (lipoic acid, ubiquinol, methylcobalamin, choline bitartrate) in 60–180 count vials.
- **WHY:** Weighing errors, inadequate geometric dilution, or powder segregation during dry blending produce extreme localized superpotency of fat-soluble vitamin D3, which accumulates in tissue and causes acute hypercalcemia, nephrocalcinosis, and renal failure upon repeated dosing.
- **PROOF:** FDA Class I Drug Recall D-0669-2016 (Glades Drugs Inc.): Vitamin Supplement (Vial) D3 multi-ingredient USP capsules (60, 120, and 180 count vials) were recalled as a superpotent drug due to extremely high vitamin D3 (cholecalciferol) levels. ([source](https://api.fda.gov/drug/enforcement.json?search=recall_number:%22D-0669-2016%22))

### `LAB-102` — antimicrobial_assay_solvent_substitution (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT release imported alcohol-based antiseptic gels on supplier COA alone without lot-level ethanol potency assay and methanol exclusion.
- **WHEN:** When importing or distributing contract-manufactured antimicrobial hand sanitizer gels (e.g., 70% v/v ethyl alcohol 8 fl oz bottles) produced by third-party foreign manufacturers.
- **WHY:** Dual failure—ethanol concentration falling below the 70% v/v antimicrobial label claim combined with methanol substitution—simultaneously eliminates bactericidal efficacy and introduces acute systemic methanol poisoning risk via dermal and inhalation exposure.
- **PROOF:** FDA Class I Drug Recall D-0780-2021 (Global Sanitizers LLC): FDA testing of MEDICALLY MINDED Hand Sanitizer Gel (70% v/v ethyl alcohol, 8 fl oz) manufactured by Asiaticon, S.A. de C.V. revealed subpotent ethanol content below label claim alongside methanol contamination. ([source](https://api.fda.gov/drug/enforcement.json?search=recall_number:%22D-0780-2021%22))

### `LAB-103` — secondary_packaging_promotional_labeling (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER affix full-panel promotional stickers or instant redeemable coupons over OTC drug cartons without automated vision-verified SKU reconciliation.
- **WHEN:** When applying full-front-panel promotional overlays or Instant Redeemable Coupons (IRCs) onto multi-SKU OTC drug cartons during secondary packaging runs.
- **WHY:** Any misfeed or lane cross-over between cartons and pre-printed promotional overlays obscures the true carton panel and displays mismatched active ingredients on the front label, causing consumers to ingest unintended or contraindicated OTC active ingredients.
- **PROOF:** FDA Class I Drug Recall D-0697-2018 (Bayer HealthCare Pharmaceuticals, Inc.): Alka-Seltzer Plus cartons bearing orange or green Bayer logo backgrounds and full front-panel Instant Redeemable Coupons (IRCs) were recalled due to a label mix-up where front-sticker ingredients might not match the product inside. ([source](https://api.fda.gov/drug/enforcement.json?search=recall_number:%22D-0697-2018%22))

### `LAB-107` — parenteral_glass_vial_inspection (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER release single-dose parenteral glass vials relying solely on bulk solution filtration without inspecting for wall-embedded and free-floating particulates.
- **WHEN:** During fill-finish and 100% visual inspection of aqueous sterile injectables such as 0.25% Bupivacaine HCl (2.5 mg/mL, 30 mL) packaged in glass vials.
- **WHY:** Particulate defects can be partially embedded in the glass container wall as well as free-floating in the drug solution, so upstream sterile filtration cannot remove container-derived or post-fill particles; infused particulates risk vascular occlusion, phlebitis, and granuloma formation.
- **PROOF:** FDA Class I Recall D-380-2014 (Hospira Inc., 0.25% Bupivacaine HCl Injection, USP, 2.5 mg/mL, 30 mL Single-dose, NDC 0409-1159-02, 2013-12-25): visible free-floating and partially embedded particulate matter detected in glass vials. ([source](https://api.fda.gov/drug/enforcement.json?search=recall_number:%22D-380-2014%22))

### `LAB-108` — nonsterile_aqueous_bioburden (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER omit objectionable-organism screening for Burkholderia cepacia and Staphylococcus saprophyticus when releasing non-sterile aqueous OTC respiratory liquids.
- **WHEN:** During microbial release testing and purified-water system control for preserved or unpreserved non-sterile aqueous OTC oral/respiratory liquids (e.g., 59 mL bottles).
- **WHY:** Non-sterile classification does not permit waterborne opportunistic pathogens; Burkholderia cepacia persists in pharmaceutical water systems and biofilms, survives weak preservative systems, and causes severe pulmonary infections and bacteremia in immunocompromised or cystic fibrosis patients.
- **PROOF:** FDA Class I Recall D-1203-2018 (Hellolife / HelloLife, Inc., Respitrol Homeopathic OTC Medicine, 2 fl oz / 59 mL, NDC 49726-003-02, 2018-09-19): non-sterile liquid products contaminated with Staphylococcus saprophyticus and Burkholderia cepacia. ([source](https://api.fda.gov/drug/enforcement.json?search=recall_number:%22D-1203-2018%22))

### `LAB-110` — mucosal_nasal_spray_microbiology (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER release aqueous allergy nasal sprays without passing both yeast/mold and Gram-negative waterborne bacteria (Achromobacter) limits across the filled bottle batch.
- **WHEN:** During microbiological QC and preservative-efficacy validation of multi-dose non-sterile aqueous nasal spray formulations (e.g., 20 mL bottles).
- **WHY:** Achromobacter species and fungi can colonize aqueous raw materials, filling lines, and multi-dose spray assemblies, resisting marginal preservative systems; intranasal atomization delivers viable pathogens directly across compromised nasal mucosa into the sinuses and respiratory tract.
- **PROOF:** FDA Class I Recall D-0289-2026 (Medinatura New Mexico, inc., ClearLife Allergy Nasal Spray Extra Strength, 0.68 fl. oz. / 20 mL, NDC 62795-4006-9, 2026-01-14): contaminated with yeast/mold and Achromobacter. ([source](https://api.fda.gov/drug/enforcement.json?search=recall_number:%22D-0289-2026%22))

### `LAB-111` — solid_oral_adulterant_screening (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER manufacture or bottle OTC vitamin capsules without incoming raw-material identity verification and shared-line cleaning validation against undeclared steroid APIs.
- **WHEN:** During raw-material qualification, powder blending, and encapsulation of oral vitamin/supplement capsules (e.g., B-50 100-count bottles) in contract manufacturing facilities.
- **WHY:** Undeclared synthetic steroids and steroid-like substances introduced via adulterated raw ingredients or inadequate shared-equipment decontamination convert an OTC vitamin into an unapproved new drug, causing severe endocrine suppression, hepatotoxicity, and cardiovascular harm.
- **PROOF:** FDA Class I Recall D-373-2014 (Healthy Life Chemistry Inc dba Purity First, B-50 capsules, 100-count bottles, 2013-12-25): FDA analysis found undeclared steroids and steroid-like substances making the vitamin an unapproved new drug. ([source](https://api.fda.gov/drug/enforcement.json?search=recall_number:%22D-373-2014%22))

### `LAB-112` — lvp_bag_pest_exclusion_inspection (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER rely on downstream terminal sterilization alone for flexible plastic IV bags without sealed primary-container pest exclusion and 100% foreign-matter visual inspection.
- **WHEN:** During form-fill-seal packaging, cleanroom environmental control, and final visual inspection of large-volume parenteral bags (e.g., 250 mL 0.9% Sodium Chloride VIAFLEX bags).
- **WHY:** Terminal sterilization kills microbes but cannot remove macro-biological debris; if cleanroom pest barriers fail during bag filling and 100% inspection misses an intact insect floating inside the translucent container, pyrogens, endotoxins, and foreign-body particulates reach patients.
- **PROOF:** FDA Class I Recall D-0957-2016 (Baxter Healthcare Corp., 0.9% Sodium Chloride Injection, USP, 250 mL VIAFLEX Plastic Container Bag, NDC 0338-0049-02, 2016-06-15): confirmed customer complaints of finding an insect floating in the primary container. ([source](https://api.fda.gov/drug/enforcement.json?search=recall_number:%22D-0957-2016%22))

### `LAB-113` — tablet_compression_weight_control (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER allow rotary tablet presses producing narrow-therapeutic-index opioid combination tablets to run without automated per-tablet weight/thickness rejection gates.
- **WHEN:** During high-speed tablet compression and in-process weight-variation checks for multi-ingredient analgesics such as Hydrocodone Bitartrate/Acetaminophen (10 mg/500 mg).
- **WHY:** Because potency scales directly with compressed mass at fixed blend concentration, die overfill or punch-displacement drift produces oversized tablets that deliver superpotent doses of both hydrocodone and acetaminophen, risking fatal respiratory depression and acute liver failure.
- **PROOF:** FDA Class I Recall D-058-2013 (Watson Laboratories Inc, Hydrocodone Bitartrate and Acetaminophen Tablets USP, 10 mg/500 mg, 500-count bottles, NDC 00591-0540-05, 2012-11-28): potential for oversized and superpotent tablets. ([source](https://api.fda.gov/drug/enforcement.json?search=recall_number:%22D-058-2013%22))

### `LAB-114` — parenteral_stopper_silicone_control (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER release intravenously infused sterile single-dose vials using siliconized stoppers or lubricated fill tubing without verifying absence of free silicone particulate matter.
- **WHEN:** During stopper siliconization qualification, fill-line setup, and sub-visible/visible particulate testing for IV solutions such as cysteine hydrochloride (500 mg/10 mL, 50 mg/mL).
- **WHY:** Excess silicone oil on elastomeric closures or filling-line components migrates and coalesces into visible droplets and particulates in aqueous IV formulations, violating parenteral particulate limits and risking pulmonary or microvascular embolism upon intravenous infusion.
- **PROOF:** FDA Class I Recall D-0118-2024 (Exela Pharma Sciences LLC, ELCYS cysteine hydrochloride injection USP, 500 mg/10 mL single-dose sterile vials, vial NDC 51754-1007-1 / carton NDC 51754-1007-3, 2023-11-29): presence of silicone particulate matter. ([source](https://api.fda.gov/drug/enforcement.json?search=recall_number:%22D-0118-2024%22))

### `LAB-116` — injectable_reserve_stability_particulates (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER treat time-zero release visual inspection as permanent particulate clearance for small-volume injectable vials without periodic post-release inspection of retained reserve samples.
- **WHEN:** During ongoing stability and reserve-sample monitoring of small-volume sterile injectables (e.g., Ketorolac Tromethamine Injection 30 mg/mL in 1 mL single-dose vials).
- **WHY:** Solution-container interactions, API precipitation, or closure extractables can nucleate visible particulates weeks or months after lot release; failing to inspect firm reserve samples allows degraded, particulate-laden vials to remain in hospital IM/IV inventory.
- **PROOF:** FDA Class I Recall D-1296-2020 (Fresenius Kabi USA, LLC, Ketorolac Tromethamine Injection, USP, 30 mg/mL, 1 mL single-dose vials, NDC 63323-162-00 / tray 63323-162-01, 2020-06-17): particulate matter found in reserve sample vials at the firm. ([source](https://api.fda.gov/drug/enforcement.json?search=recall_number:%22D-1296-2020%22))

### `LAB-117` — packaging_bom_latex_labeling_sync (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER approve vial, tray, or package-insert artwork claiming "does not contain natural rubber latex" without lot-level BOM verification against the actual elastomeric stopper batch.
- **WHEN:** During closure material change control and multi-tier labeling artwork synchronization for parenteral vials (e.g., 0.9% Sodium Chloride 20 mL single-dose vials in 25-unit trays).
- **WHY:** If stopper procurement or batch substitution introduces natural rubber latex while primary vial labels, tray labels, and package inserts still print latex-free claims, clinicians rely on the label during routine IV flushes and expose sensitized patients to life-threatening Type I anaphylaxis.
- **PROOF:** FDA Class I Recall D-0299-2019 (Fresenius Kabi USA, LLC, 0.9% Sodium Chloride Injection, USP, 20 mL single-dose vial, NDC 63323-186-20, product codes 918610/918620, 2018-12-12): insert, tray, and vial labels falsely stated stoppers did not contain latex while batches used natural rubber latex stoppers. ([source](https://api.fda.gov/drug/enforcement.json?search=recall_number:%22D-0299-2019%22))

### `LAB-141` — generic_gpo_supply_contracts (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER sign hospital GPO or wholesaler generic supply contracts with uncapped failure-to-supply penalties lacking a cGMP/FDA remediation force-majeure carve-out.
- **WHEN:** Negotiating GPO or Big-Three wholesaler supply agreements for commodity sterile injectables or ophthalmic generics.
- **WHY:** An FDA Warning Letter or plant halt cuts output and freezes ANDA pipeline approvals simultaneously, while GPO failure-to-supply clauses force the manufacturer to reimburse buyers for the price spread of replacement spot purchases—accelerating remediation cash burn into liquidation.
- **PROOF:** Akorn Pharmaceuticals received 2019 FDA Warning Letters (Decatur, IL; Somerset, NJ) after Fresenius exited a $4.3B buyout, triggering GPO/wholesaler failure-to-supply penalties, Chapter 11 bankruptcy in May 2020, and U.S. plant liquidation in early 2023. ([source](https://endpoints.news/while-akorn-works-to-revive-its-fortunes-the-fda-hits-it-with-another-warning-letter/))

### `LAB-142` — outsourcing_503b_bulks_list (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER capitalize a Section 503B outsourcing facility assuming bulk API powder compounding can survive shortage resolution without Bulks List inclusion.
- **WHEN:** Underwriting cleanroom capex for a 503B outsourcing facility compounding from bulk drug substances rather than FDA-approved finished vials.
- **WHY:** Section 503B prohibits bulk-substance compounding unless the API is either on the active shortage list or approved on FDA's 503B Bulks List; FDA can exclude APIs altogether for lacking structural clinical need once branded pens or vials are commercially available.
- **PROOF:** Under 21 U.S.C. § 353b, FDA moved to exclude GLP-1 bulk substances from the 503B bulks list for lacking structural 'clinical need' when approved commercial products exist, cutting off bulk-powder outsourcing capacity. ([source](https://www.fda.gov/news-events/press-announcements/fda-proposes-exclude-semaglutide-tirzepatide-and-liraglutide-503b-bulks-list))

### `LAB-143` — sterile_compounding_cgmp (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER underwrite 503B sterile outsourcing acquisitions on state-pharmacy margins without pricing full FDA/DOJ consent-decree shutdown risk.
- **WHEN:** Acquiring or operating a commercial Section 503B sterile injectable compounding facility supplying hospital systems.
- **WHY:** 503B facilities face full FDA cGMP inspections and federal permanent-injunction consent decrees; prolonged plant suspensions over sterility observations destroy hospital supply contracts and trigger asset write-downs that dwarf thin injectable margins.
- **PROOF:** AmerisourceBergen bought PharMEDium for ~$2.58B in 2015, suspended its Memphis plant in late 2017 after FDA Form 483 findings, signed a May 2019 DOJ/FDA consent decree, and permanently shut PharMEDium down in Jan 2020 with >$323M in pre-tax write-downs; Athenex exited 503B in Dec 2022 before its 2023 Chapter 11 filing. ([source](https://www.beckersasc.com/uncategorized/amerisourcebergen-halts-pharmedium-compounding-operations-5-details/))

### `LAB-145` — section_340b_duplicate_discount (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER distribute outpatient drugs through 340B contract pharmacies without claims-level controls separating 340B units from Medicaid MCO rebates.
- **WHEN:** Setting gross-to-net accruals for outpatient drugs dispensed via 340B covered entities' third-party contract pharmacies.
- **WHY:** Static fee-for-service Medicaid Exclusion File (MEF) lists miss Medicaid Managed Care (MCO) and contract-pharmacy dispensing, causing manufacturers to pay both an upfront 340B ceiling discount and a retroactive Medicaid rebate on the exact same unit despite statutory prohibitions.
- **PROOF:** Although 42 U.S.C. § 256b(a)(5)(A)(i) bars duplicate 340B and Medicaid discounts, fee-for-service Medicaid Exclusion File (MEF) tracking failed to prevent duplicate-discount leakage across contract pharmacies and Medicaid MCOs, prompting manufacturers to adopt 340B Rebate Models. ([source](https://www.edgewortheconomics.com/antitrustprescription-340B-duplicate-discounts))

### `LAB-146` — compounding_503a_inordinate_copy (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER scale a 503A pharmacy post-shortage using mass-marketed telehealth templates that add minor additives to mimic a commercial drug.
- **WHEN:** Operating a telehealth-to-503A patient-specific compounding channel after FDA removes a blockbuster GLP-1 or peptide from shortage.
- **WHY:** Section 503A forbids compounding 'essentially a copy' regularly or in inordinate amounts; standardized telehealth workflows lacking individualized prescriber documentation of a genuine clinical difference (like an excipient allergy) violate federal law.
- **PROOF:** Under 21 U.S.C. § 353a and FDA guidance, 503A pharmacies cannot compound 'essentially a copy' regularly or in inordinate amounts unless an individual prescriber documents a clinically relevant patient-specific 'significant difference' such as an excipient allergy. ([source](https://www.drugtopics.com/view/glp-1-no-longer-on-fda-s-drug-shortage-list))

### `LAB-149` — species_translation_failure (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume non-human primate tolerability predicts human immune safety without verifying 100% target epitope homology, effector-memory receptor expression, and inhibitory Siglec checkpoint conservation.
- **WHEN:** When relying on cynomolgus or rhesus monkey toxicology studies as the primary safety gate for human immune-activating biologics.
- **WHY:** Minor target-epitope divergence (~4%), lack of target expression on primate CD4+ effector-memory T cells, or absence of inhibitory Siglec braking mechanisms in humans can render non-human primates completely blind to fatal human cytokine release.
- **PROOF:** NIBSC (nibsc.org) demonstrated monkey blood cells remained non-responsive even in the modified solid-phase assay that activated human cells; MedCrave (2016) documents up to 4% amino-acid sequence divergence in the CD28 C''D loop in rhesus/cynomolgus monkeys plus evolutionary loss of inhibitory T-cell Siglecs in humans. ([source](https://nibsc.org/about_us/latest_news/nibsc_and_tgn1412.aspx))

### `LAB-150` — pharmacokinetics_accumulation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER escalate MAD doses by large multiples or omit daily vitals, ECGs, and neurological exams during Days 3-9 when SAD pharmacokinetics show supraproportional AUC growth and prolonged half-life.
- **WHEN:** When designing MAD dose increments and inpatient clinical monitoring schedules for CNS-penetrant small molecules after SAD completion.
- **WHY:** Supraproportional AUC scaling and lengthening elimination half-life indicate saturable clearance; jumping 2.5x without intensive mid-week neuro-monitoring lets silent brain accumulation cross into irreversible cytotoxic/vasogenic hemorrhagic necrosis by Day 5.
- **PROOF:** In BIA 10-2474 (NEJM 2016, PMID 27806235; PMC5020770; Toxicology.org), 84 volunteers tolerated 0.25-100 mg SAD and 2.5-20 mg MAD despite supraproportional AUC and longer t1/2 at 40-100 mg and blurred vision at 10 mg MAD; jumping to 50 mg/day with no vitals/ECG/neuro exams on Days 3-9 produced Day 5 bilateral pons/hippocampal hemorrhage (1 brain dead, 2 permanent deficits among 4 consenting active subjects). ([source](https://pubmed.ncbi.nlm.nih.gov/27806235/))

### `LAB-152` — preclinical_toxicology_gaps (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER exempt low-abundance (<3% plasma) metabolites from CNS safety profiling or disregard high-dose primate brainstem axonal dystrophy when the parent drug has a large brain distribution volume.
- **WHEN:** When applying plasma metabolite safety thresholds (MIST) and interpreting nonclinical neuropathology for lipophilic CNS drugs.
- **WHY:** Low peripheral plasma percentages can severely underestimate local brain generation or multi-week tissue persistence of reactive/active metabolites, while dismissing primate brainstem lesions removes the only preclinical signal of human CNS vulnerability.
- **PROOF:** Per PMID 28387940 and PMC5020770, BIA 10-2474 formed 9 metabolites (5 tracked in plasma at ~1%, <3% parent, 3 FAAH-active and persistent at 14 days, with BIA 10-2631 higher in primates) and caused 100 mg/kg/24h cynomolgus medulla oblongata axonal dystrophy that went uninvestigated before human pons/hippocampal necrosis. ([source](https://pubmed.ncbi.nlm.nih.gov/28387940/))

### `LAB-153` — cyp_drug_interactions (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER rely on rapid hepatic first-pass CYP3A4 clearance to maintain cardiac safety if the unmetabolized parent molecule potently blocks hERG or cardiac ion channels.
- **WHEN:** When developing or prescribing oral small-molecule drugs with high first-pass CYP3A4 extraction whose parent compound carries hERG or pro-arrhythmic liability.
- **WHY:** Co-administered CYP3A4 inhibitors (azole antifungals, macrolides) or metabolic impairment abolish first-pass detoxification, causing unmetabolized parent drug to surge orders of magnitude above therapeutic Cmax and trigger fatal Torsades de Pointes or ventricular fibrillation.
- **PROOF:** FDA postmarketing analysis of cisapride from 1993-1999 (Am J Gastroenterol 2001, PMID 11419817) documented 341 patients with arrhythmia events (117 QT prolongation, 107 Torsades de Pointes, 18 VF, 25 cardiac arrest, 15 sudden death) and 80 deaths (23%), mostly in the presence of interacting drugs or cardiac risk factors, leading to US discontinuation. ([source](https://pubmed.ncbi.nlm.nih.gov/11419817/))

### `LAB-130` — elisa_standard_reconstitution (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT pipette up and down when first adding reconstitution buffer to a lyophilized ELISA protein standard vial.
- **WHEN:** When initially adding buffer to reconstitute a lyophilized protein standard vial in an Invitrogen sandwich ELISA kit.
- **WHY:** Pipetting up and down immediately upon wetting the lyophilized cake traps partially dissolved protein inside or along the pipette tip and generates foam, reducing the true top-standard concentration and skewing the entire assay calibration curve.
- **PROOF:** Thermo Fisher Scientific ("How to Run an ELISA Assay – Invitrogen Kit Step-by-Step Tutorial", part 1) explicitly warns: "Handle the protein gently and do not pipette up and down when first adding the buffer. Simply swirl and invert five times or very briefly vortex." ([source](https://www.youtube.com/watch?v=0c2FdQH33hk))

### `LAB-135` — elisa_plate_washing (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT allow ELISA plate wells to dry out after inverting and tapping the plate dry against an absorbent paper towel.
- **WHEN:** Immediately after decanting and blotting the final wash cycle during manual or automated ELISA plate washing.
- **WHY:** Desiccating the polystyrene well bottom denatures the immobilized capture antibody-antigen-detector complex and induces non-specific surface artifacts, causing loss of signal or erratic well-to-well variation upon adding the next reagent.
- **PROOF:** Thermo Fisher Scientific ("How to Run an ELISA Assay – Invitrogen Kit Step-by-Step Tutorial", part 1) explicitly warns after the wash-and-tap step: "Do not allow the wells to dry." ([source](https://www.youtube.com/watch?v=0c2FdQH33hk))

### `LAB-138` — elisa_chromogenic_development (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT incubate the ELISA plate exposed to ambient light during the 30-minute room-temperature chromogenic substrate step.
- **WHEN:** After adding chromogenic substrate to the washed streptavidin-HRP plate for enzymatic color development.
- **WHY:** Ambient light drives non-enzymatic photo-oxidation of the chromogenic substrate over the 30-minute development window, elevating background absorbance in blanks and low standards and distorting protein-proportional quantification.
- **PROOF:** Thermo Fisher Scientific ("How to Run an ELISA Assay – Invitrogen Kit Step-by-Step Tutorial", part 1) instructs incubating the plate with chromogenic substrate "at room temperature in the dark for 30 minutes." ([source](https://www.youtube.com/watch?v=0c2FdQH33hk))

### `LAB-139` — cmc_cdmo_crl_runway (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT submit a BLA/NDA or project commercial launch cash flows without an independent pre-approval inspection (PAI) readiness audit of every third-party CDMO.
- **WHEN:** When a cell/gene therapy or specialty biotech relies on an outsourced CDMO for commercial batch manufacturing under compressed timelines.
- **WHY:** Even when clinical efficacy and safety data are clean, unresolved FDA inspection observations at a third-party CDMO or incomplete CMC modules trigger a Refuse-to-File or Complete Response Letter, freezing approval for 6–12+ months, crashing the stock 30%–70%, and burning remaining runway on batch remediation.
- **PROOF:** Atara Biotherapeutics' Ebvallo received FDA Complete Response Letters due solely to third-party manufacturing facility inspection findings rather than clinical data, triggering 40%–50%+ single-day stock drops and ~50% workforce layoffs; bluebird bio and BMS received a May 2020 ide-cel BLA Refuse-to-File letter over CMC module gaps. ([source](https://investors.atarabio.com/news-events/press-releases/detail/367/atara-biotherapeutics-provides-regulatory-and-business))

### `LAB-140` — cgt_potency_assay_cmc (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT defer validated potency assays and analytical comparability bridging to post-Phase 2 while scaling allogeneic or viral-vector manufacturing processes.
- **WHEN:** When advancing CAR-T, AAV, or allogeneic cell therapies through CBER accelerated regulatory pathways.
- **WHY:** CBER treats product-process identity as inseparable: shifting manufacturing scale or lacking a quantitative lot-release potency assay invalidates clinical comparability, resulting in multi-cycle CRLs or clinical holds that force repeated 66%–75% equity drawdowns while re-running comparability bridging.
- **PROOF:** Mesoblast received multiple FDA Complete Response Letters on remestemcel-L intersecting with potency/CMC assay controls and pre-license plant checks, triggering 66%–75% single-day stock crashes and payroll/executive pay cuts; Ultragenyx's UX111 gene therapy also stalled on a manufacturing CRL. ([source](https://www.biospace.com/fda-blocks-mesoblast-cell-therapy-again-asks-for-more-data))

### `LAB-004` — bioprocessing_bioreactors (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT run un-immobilized suspension cultures in a continuously operated bioreactor when biomass retention is required.
- **WHEN:** Continuous-flow bioreactor operation (e.g., chemostat) where liquid medium continuously exits the vessel as effluent without cell attachment or entrapment.
- **WHY:** Because suspended organisms lack surface anchoring or matrix entrapment, continuous effluent outflow physically sweeps the cells or biocatalysts out of the reactor along with the liquid stream.
- **PROOF:** Continuous stirred-tank / chemostat effluent washout of suspended cultures versus biomass-retaining immobilized reactors (MBBR, packed bed, fibrous bed, membrane). ([source](https://en.wikipedia.org/wiki/Bioreactor))

### `LAB-005` — bioprocessing_bioreactors (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT expect immobilized-cell bioreactors to scale proportionally with bulk vessel liquid volume.
- **WHEN:** Scaling up continuously operated immobilized-cell bioreactors where organisms or enzymes are attached to or entrapped on solid media.
- **WHY:** Immobilized microbes reside only on the surfaces of the vessel or carrier media rather than throughout the bulk liquid volume, bounding total capacity and scale by available surface area.
- **PROOF:** Surface-area scale limitation observed across large-scale immobilized bioreactors (moving-bed biofilm [MBBR], packed-bed, fibrous-bed, and membrane reactors) relative to suspension reactors. ([source](https://en.wikipedia.org/wiki/Bioreactor))

### `LAB-006` — carcinogenic_impurity_chemistry (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT permit deprotonated alkyl/secondary amines (R2N-) to contact nitrosating nitroso (NO+) or nitrite sources during synthesis, formulation, or storage
- **WHEN:** Chemical synthesis, pharmaceutical formulation, or preservation regimes where deprotonated amines coexist with nitrites or nitroso (NO+) donors
- **WHY:** Bonding of a nitroso group (NO+) to a deprotonated amine yields N-nitrosamines (R2N-N=O), potent human carcinogens strongly associated with gastrointestinal, oesophageal, pancreatic, and liver cancers.
- **PROOF:** Toxicological and epidemiological evidence linking N-nitrosamines (R2N-N=O) to gastric, oesophageal, pancreatic, and liver cancers ([source](https://en.wikipedia.org/wiki/Nitrosamine))

### `LAB-008` — chiral_qc_polarimetry (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT treat zero optical rotation in polarimetry as proof that a chiral synthesis or API batch is achiral or isomerically pure
- **WHEN:** Testing optical activity of a batch containing equal amounts of opposing mirror-image enantiomers (a racemate)
- **WHY:** Opposite enantiomers rotate plane-polarized light in opposite directions; a 1:1 racemic mixture cancels out net optical rotation completely, masking chiral impurity or racemization.
- **PROOF:** Equimolar racemates exhibiting zero net rotation of plane-polarized light despite consisting of chiral molecules ([source](https://en.wikipedia.org/wiki/Enantiomer))

### `LAB-011` — heteroatom_stereocenters (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT restrict chiral stereocenter screening and R/S control exclusively to tetrahedral carbon atoms
- **WHEN:** Synthesizing or characterizing APIs and intermediates containing N, P, S, or Si atoms bearing four distinct substituents (counting lone-pair electrons)
- **WHY:** N, P, S, and Si atoms form true R/S stereocenters whenever four distinct substituents (including lone pairs) are attached, generating overlooked enantiomers or diastereomers if only carbon centers are controlled.
- **PROOF:** Stereogenic N, P, S, and Si centers with four distinct substituents including lone-pair electrons generating R/S isomers ([source](https://en.wikipedia.org/wiki/Chirality_%28chemistry%29))

### `LAB-013` — nitrosamine_product_withdrawal (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT manufacture, hold, or dispense unreformulated legacy ranitidine products vulnerable to N-nitrosodimethylamine (NDMA) formation
- **WHEN:** Commercial production, distribution, or dispensing of legacy oral or injectable ranitidine formulations prior to 2024–2025 reformulation approvals
- **WHY:** Presence/formation of the probable human carcinogen NDMA in ranitidine across multiple manufacturers forced sweeping September 2019 recalls and April 2020 US withdrawal alongside EU and Australian suspensions.
- **PROOF:** September 2019 multi-manufacturer NDMA ranitidine recalls and April 2020 US withdrawal plus EU and Australian market suspensions ([source](https://en.wikipedia.org/wiki/Ranitidine))

### `LAB-016` — pharma_clinical_trials (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER dose first-in-human clinical volunteers with a strong CD28-superagonist monoclonal antibody (such as TGN1412 / theralizumab) without mitigating direct T-cell co-receptor activation.
- **WHEN:** First-in-human Phase I administration of a humanized monoclonal antibody engineered to act as a strong agonist (rather than antagonist) of the T-cell CD28 co-receptor.
- **WHY:** Strong agonism of the CD28 T-cell co-receptor mimics B7-family ligand co-stimulation and triggers uncontrolled systemic T-cell activation, driving severe inflammatory reactions and chronic organ failure.
- **PROOF:** March 2006 Parexel London first-in-human Phase I clinical trial of TeGenero's TGN1412 (CD28-SuperMAB, manufactured by Boehringer Ingelheim), which caused severe inflammatory reactions, chronic organ failure, and TeGenero's 2006 bankruptcy. ([source](https://en.wikipedia.org/wiki/Theralizumab))

### `LAB-023` — racemic_solid_state_formulation (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT substitute an equimolar racemic mixture for a single pure enantiomer assuming equivalent bulk physical or chemical properties
- **WHEN:** Formulating, crystallizing, or substituting an equal-part homogeneous mixture of both enantiomers in place of an enantiopure drug substance
- **WHY:** A homogeneous 50:50 racemic mixture differs both chemically and physically from the isolated pure enantiomers, invalidating assumptions of identical physical or chemical behavior.
- **PROOF:** Homogeneous 50:50 racemic mixtures diverging chemically and physically from pure R/S enantiomers ([source](https://en.wikipedia.org/wiki/Chirality_%28chemistry%29))

### `LAB-024` — stability_qualification (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT use infrared (IR) or thermal aging assays as a proxy to clear a product for photostability
- **WHEN:** Qualifying material or drug shelf-life solely under heat or infrared exposure protocols without UV testing
- **WHY:** Photodegradation excludes infrared and heat-driven aging while spanning all ultraviolet wavebands, so passing thermal/IR stress testing leaves UV-initiated oxidation and hydrolysis completely undetected.
- **PROOF:** Exclusion of infrared light and thermal aging from UV-waveband photodegradation mechanisms ([source](https://en.wikipedia.org/wiki/Photodegradation))

### `LAB-027` — toxicology_dose_escalation (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT extrapolate maximum safe human doses directly from historical animal lethality ratios (LD50/ED50)
- **WHEN:** Translating animal LD50/ED50 therapeutic index metrics into human dosing ceilings
- **WHY:** For many drugs, severe and dose-limiting human toxicities occur at sublethal doses well below lethality, causing animal LD50/ED50 ratios to overestimate safe human exposure.
- **PROOF:** Sublethal severe human toxicities restricting maximum clinical drug doses below lethal dose thresholds ([source](https://en.wikipedia.org/wiki/Therapeutic_index))

### `LAB-028` — wetlab_contamination_biofilm (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT dose planktonic bacterial contamination with sub-inhibitory concentrations of antibiotics.
- **WHEN:** Antimicrobial treatment or decontamination of free-swimming planktonic bacteria when local antibiotic concentration falls below the inhibitory threshold.
- **WHY:** Sub-inhibitory antibiotic stress triggers a phenotypic shift in gene regulation across large suites of genes, causing planktonic cells to adhere to surfaces and secrete an extracellular polymeric substance (EPS) hydrogel matrix (polysaccharides, proteins, lipids, DNA) that physically shields the community from antibiotics, toxins, desiccation, bacterivory, and host immune attack.
- **PROOF:** Sub-inhibitory antibiotic exposure drives planktonic-to-biofilm switching and hydrated EPS matrix formation on hospital/industrial surfaces and teeth (dental plaque causing tooth decay and gum disease). ([source](https://en.wikipedia.org/wiki/Biofilm))

### `LAB-029` — wetlab_contamination_mycoplasma (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER use beta-lactam antibiotics or cell-wall-synthesis inhibitors to prevent or eradicate Mycoplasma or Mollicutes contamination.
- **WHEN:** Prophylactic antibiotic dosing or treatment targeting Mycoplasma or any member of class Mollicutes in culture or clinical infection.
- **WHY:** Mycoplasma and all Mollicutes completely lack a peptidoglycan cell wall around their cell membrane, leaving beta-lactam antibiotics—which inhibit peptidoglycan cell-wall synthesis—without a molecular target and rendering the organisms naturally resistant.
- **PROOF:** Universal intrinsic beta-lactam resistance across the genus Mycoplasma and class Mollicutes (including clinically significant species reassigned to other Mollicutes genera in 2018). ([source](https://en.wikipedia.org/wiki/Mycoplasma))

## Tier A — Empirical Failure Modes & Postmortems (30)

### `LAB-054` — vaccine_epitope_selection (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER rank annual influenza vaccine candidate strains using phylogenetic or whole-sequence distance of hemagglutinin and neuraminidase under a monotonic effectiveness assumption.
- **WHEN:** When selecting seasonal influenza vaccine strains against circulating viruses undergoing antigenic drift in viral coat proteins.
- **WHY:** Whole-sequence and phylogenetic comparisons assume immune protection scales monotonically with overall sequence similarity, whereas antigenic drift concentrated in hemagglutinin and neuraminidase epitopes yields a non-monotonic immune response that causes whole-sequence-matched strains to fail clinically.
- **PROOF:** Epitope analysis for influenza vaccine design (q-bio/0408016v1): statistical mechanics epitope modeling explains why phylogenetic and whole-sequence assumptions failed to predict the ineffectiveness of the 2003-2004 United States influenza vaccine. ([source](http://arxiv.org/abs/q-bio/0408016v1))

### `LAB-062` — vaccine_antigen_dose_escalation (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER escalate Leishmania lipophosphoglycan (LPG) immunization doses to amplify protection without assaying CD8+ T-cell PD-1 upregulation and CD137 suppression.
- **WHEN:** When formulating or dose-ranging glycolipid parasite vaccine candidates such as Leishmania mexicana LPG in preclinical animal models.
- **WHY:** Increasing LPG immunization doses drives dose-dependent expression of the inhibitory checkpoint receptor PD-1 while reducing the activation marker CD137 on CD8+ lymphocytes, functionally inactivating the exact effector T-cell compartment required for disease control.
- **PROOF:** Vaccination with Leishmania mexicana LPG induces PD-1 in CD8+ and PD-L2 in macrophages thereby suppressing the immune response: A model to assess vaccine efficacy (1904.12964v1): BALB/c mouse immunization showed higher LPG doses elevated CD8+ PD-1 and reduced CD137 activation. ([source](http://arxiv.org/abs/1904.12964v1))

### `LAB-065` — microfluidic_cooling_crystallization (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume microfluidic cooling crystallisation preserves bulk nucleation induction times when scaling down crystalliser volume.
- **WHEN:** During API solubility measurement, nucleation statistics, or cooling crystallisation screening in surfactant-free microfluidic droplets.
- **WHY:** Reducing the crystalliser volume considerably increases nucleation induction time due to the stochasticity of nucleation at small volumes, creating a fundamental limitation for cooling-based microfluidic crystallisation that delays or prevents nucleation within finite cooling runs.
- **PROOF:** Modular microfluidic platform for solubility measurement, nucleation statistics and polymorph screening of active pharmaceutical ingredients: Irbesartan, Rimonabant, Aripiprazole and Sulfathiazole (cooling crystallisation volume limitation demonstrated on Sulfathiazole in water and acetonitrile) ([source](http://arxiv.org/abs/2212.05819v1))

### `LAB-120` — ocular_proteostasis_pk_modeling (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER model eye lens crystallins as undergoing periodic protein turnover or clearance when assessing long-term stability or drug-target renewal.
- **WHEN:** Evaluating protein half-life, misfolding, or ocular biologics targeting human eye lens crystallin pools.
- **WHY:** Lens crystallin proteins are non-regenerated over an entire human lifespan, meaning damaged molecules are never replaced and instead irreversibly accumulate proteolysis and cross-linking events that cause lens clouding and cataracts.
- **PROOF:** Lynnerup (2008) PLoS One 3:e1529 ("Radiocarbon Dating of the Human Eye Lens Crystallines Reveal Proteins without Carbon Turnover throughout Life") and Toyama & Hetzer (2013) Nat Rev Mol Cell Biol 14:55-61. ([source](https://biology.stackexchange.com/questions/79381/what-is-the-longest-lasting-protein-in-a-human-body))

### `LAB-147` — first_in_human_dosing (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER calculate the first-in-human starting dose for an agonistic or signal-amplifying biologic using animal NOAEL safety-factor division instead of MABEL and human receptor-occupancy modeling.
- **WHEN:** When determining the Phase 1 starting dose for immune agonists, bispecific T-cell engagers, or agents with nonlinear amplification kinetics.
- **WHY:** A large toxicological NOAEL multiple (such as 500x) still saturates target receptors near full occupancy in humans if the preclinical species is pharmacodynamically hypo-responsive or the drug acts via threshold receptor clustering rather than linear dose-toxicity.
- **PROOF:** For TGN1412 (MedCrave 2016), dividing the cynomolgus monkey NOAEL of 50 mg/kg by 500 yielded a 0.1 mg/kg starting dose that triggered multi-organ cytokine storm, whereas MABEL estimates yielded 0.005-0.03 mg/kg and ESG Kd-based receptor-occupancy calculations recommended 0.001 mg/kg (100-fold lower). ([source](https://medcraveonline.com/PPIJ/a-decade-after-the-tgn1412-disaster-what-have-we-learnt-about-safety-predicting-methods-for-new-biological-agents.html))

### `LAB-039` — flow_cytometry_mrd_gating_provenance (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assemble longitudinal patient MRD flow-cytometry panels without sample-locked raw FCS provenance checks that prevent cross-timepoint or cross-cohort plot duplication.
- **WHEN:** Multi-year clinical immunophenotyping and minimal residual disease (MRD) biomarker validation using sequential flow-cytometry plots across pediatric patient follow-up cohorts.
- **WHY:** Duplicating flow-cytometry plots across experimental panels or longitudinal timepoints fabricates biomarker stability and relapse-tracking accuracy; even 18 years post-publication, visual forensics flags the duplicated dot-plots and invalidates the diagnostic index.
- **PROOF:** Retracted paper 'Flow-cytometric monitoring of disease-associated expression of 9-O-acetylated sialoglycoproteins in combination with known CD antigens, as an index for MRD in children with acute lymphoblastic leukaemia: a two-year longitudinal follow-up study' (BMC Cancer, 2008-02-01 -> retracted 2026-07-28) citing Duplication of/in Image, Euphemisms for Duplication, Author Unresponsive, and Unreliable Results and/or Conclusions. ([source](https://doi.org/10.1186/1471-2407-8-40))

### `LAB-043` — genetic_association_tissue_misidentification (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER map disease-resistance mutations onto phenotype cohorts using tissue or cell-line stocks whose species, strain, or tissue origin has not been pedigree-verified.
- **WHEN:** Genotype-to-phenotype association and protein-dysfunction studies linking coding mutations (e.g., serum amyloid A) to tissue-specific pathology.
- **WHY:** An error in the underlying cell lines or tissue specimens breaks the correspondence between sequenced mutation status and pathological amyloid phenotype, rendering the causal resistance association scientifically invalid.
- **PROOF:** Retracted paper 'Resistance to chicken amyloid arthropathy is associated with a dysfunctional mutation in serum amyloid A' (The FASEB Journal, 2022-12-14 -> retracted 2026-06-19) citing Error in Cell Lines/Tissues and Concerns/Issues about Results and/or Conclusions. ([source](https://doi.org/10.1096/fj.202200359RR))

### `LAB-045` — clinical_radiolabeled_adme_sponsor_clearance (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER submit or publish human [14C] radiolabeled ADME, mass-balance, and metabolism datasets for an investigational drug without formal third-party sponsor/owner publication clearance.
- **WHEN:** Clinical pharmacology and human [14C] mass-balance/metabolism studies involving proprietary investigational drug candidates such as polymerase acidic protein inhibitors.
- **WHY:** Publishing human radiolabeled ADME and metabolite-profiling data without authorization from the third-party compound owner or sponsor triggers immediate legal/IP enforcement and total article removal (not merely a standard retraction note) within weeks of release.
- **PROOF:** Retracted paper 'Pharmacokinetics, mass balance and metabolism of [14C] ADC189, a novel inhibitor of the polymerase acidic protein, in humans' (European Journal of Pharmaceutical Sciences, 2026-01-13 -> retracted 2026-03-22) citing Lack of Approval from Third Party and Removed. ([source](https://doi.org/10.1016/J.EJPS.2026.107444))

### `LAB-046` — cell_line_tissue_contamination (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT infer cancer-lineage-specific signaling mechanisms (such as PGRP-S/TTC1-mediated MAPK/ERK progression in hepatocellular carcinoma) from unauthenticated cell lines or tissue specimens.
- **WHEN:** When conducting cellular, molecular, or genetic pathway assays attributed to a specific tumor lineage or tissue origin
- **WHY:** Cell line or tissue contamination alters or replaces the underlying biological matrix, causing protein-interaction and pathway activation readouts (such as MAPK/ERK signaling) to reflect contaminating cells rather than the target carcinoma lineage and invalidating the resulting mechanistic conclusions.
- **PROOF:** Retracted Scientific Reports article 'PGRP-S promotes hepatocellular carcinoma progression via MAPK/ERK pathway by interaction with TTC1' (published 2025-08-04, retracted 2026-05-12; PubPeer ID ED7C3AA1ED404DC3FE173AE9D7C853) retracted for Contamination of Cell Lines/Tissues, Duplication of/in Image, and Unreliable Results and/or Conclusions. ([source](https://doi.org/10.1038/s41598-025-12160-x))

### `LAB-058` — pharma_archive_knowledge_management (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER silo or exclude discontinued drug-program records from cross-document preclinical and clinical retrieval indexes used in target or indication reverse translation.
- **WHEN:** When designing institutional pharmaceutical R&D data architectures across long-horizon molecule portfolios spanning terminated and active programs.
- **WHY:** A large share of pharmaceutical institutional memory resides in discontinued programs; when heterogeneous preclinical and clinical archives remain unlinked, reverse translation becomes practically infeasible and R&D teams repeat failed mechanistic or safety hypotheses.
- **PROOF:** DiscoVerse: Multi-Agent Pharmaceutical Co-Scientist for Traceable Drug Discovery and Reverse Translation (2511.18259v2): Roche repository assessment spanning more than four decades of discontinued and active programs across 180 molecules. ([source](http://arxiv.org/abs/2511.18259v2))

### `LAB-064` — vaccine_challenge_preexposure (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER administer secondary LPG antigen exposure or evaluate vaccine recall across high-inoculum infection cohorts assuming linear booster kinetics.
- **WHEN:** When challenging or re-exposing hosts harboring elevated Leishmania mexicana parasite loads (1 x 10^5 vs 1 x 10^4 promastigotes) with LPG antigen.
- **WHY:** High parasite burden (1 x 10^5 promastigotes) pre-elevates baseline PD-1 on CD8+ T cells while diminishing macrophage PD-L2, so a secondary LPG exposure triggers a significantly steeper dose-dependent surge in CD8+ PD-1 and accelerates functional T-cell exhaustion.
- **PROOF:** Vaccination with Leishmania mexicana LPG induces PD-1 in CD8+ and PD-L2 in macrophages thereby suppressing the immune response: A model to assess vaccine efficacy (1904.12964v1): 1 x 10^5 promastigote infection plus in vitro LPG restimulation significantly amplified CD8+ PD-1 vs 1 x 10^4 controls. ([source](http://arxiv.org/abs/1904.12964v1))

### `LAB-119` — botanical_anthocyanin_formulation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume plant-derived blue extracts contain an intrinsic blue pigment stable across arbitrary pH or processing shifts.
- **WHEN:** Purifying, buffering, or formulating blue colorants extracted from flowering plants (<10% of 280,000 angiosperm species).
- **WHY:** Plants lack true blue pigments and generate blue floral hues by chemically tweaking common red anthocyanin pigments through pH shifts and structural modifications; altering the pH or modification state destabilizes the blue chromophore.
- **PROOF:** Less than 10% of ~280,000 flowering plant species produce blue flowers, all relying on pH-shifted and modified red anthocyanins rather than a true blue pigment. ([source](https://biology.stackexchange.com/questions/56476/why-are-so-few-foods-blue))

### `LAB-121` — peptide_biosynthesis_and_expression (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER attempt to produce D-amino-acid-containing pharmaceutical peptides or bacterial peptidoglycan motifs via standard mRNA-dependent ribosomal translation.
- **WHEN:** Designing recombinant biosynthesis or cell-free expression routes for nonribosomal peptides or bacterial cell-wall D-Ala/D-Glu analogs.
- **WHY:** Ribosomal protein synthesis translates L-amino acids (plus achiral glycine) from mRNA templates, whereas bioactive D-amino-acid nonribosomal peptides and bacterial peptidoglycan D-alanine/D-glutamine residues require mRNA-independent nonribosomal or specialized enzymatic pathways.
- **PROOF:** Nonribosomal peptides with pharmaceutical properties incorporate D-amino acids independently of mRNA, and bacterial peptidoglycan incorporates D-alanine and D-glutamine outside ribosomal L-protein synthesis. ([source](https://biology.stackexchange.com/questions/594/why-are-amino-acids-in-biology-homochiral))

### `LAB-125` — mammalian_embryology_imprinting (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER attempt to derive viable full-term mammalian embryos solely from activated oocytes without a paternal genome.
- **WHEN:** Conducting mammalian parthenogenesis or uniparental embryo culture in mice, swine, non-human primates, or human oocytes.
- **WHY:** Mammals possess parent-of-origin genomic imprinting that inactivates specific maternal or paternal alleles; parthenotes carry double doses of maternally imprinted genes and lack paternally imprinted genes, causing developmental abnormalities and abortive failure such as defective placental folding and interdigitation.
- **PROOF:** Mouse, monkey, and swine parthenogenesis studies yield abnormal or abortive development with defective placental folding/interdigitation due to missing paternally imprinted genes. ([source](https://biology.stackexchange.com/questions/56229/can-a-human-be-made-with-ovum-but-without-sperm))

### `LAB-127` — nucleic_acid_duplex_engineering (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER design parallel-stranded DNA duplexes expecting canonical Watson-Crick hydrogen bonding or undistorted B-DNA geometry.
- **WHEN:** Synthesizing or hybridizing synthetic DNA oligonucleotides in parallel strand orientation (5'->3' aligned with 5'->3').
- **WHY:** In parallel orientation, cytosine and guanine cannot form the three hydrogen bonds of canonical Watson-Crick pairing; the duplex instead distorts into non-canonical Hoogsteen (G:C+, A:T), Donohue (G:C, A:T), or C:C+ base-pairing geometries.
- **PROOF:** "NMR structure of a parallel-stranded DNA duplex at atomic resolution" demonstrates distorted parallel duplex structures stabilized by Hoogsteen, Donohue, and C:C+ pairs rather than 3-H-bond Watson-Crick G:C pairs. ([source](https://biology.stackexchange.com/questions/27839/why-is-dna-antiparallel-can-it-be-parallel))

### `LAB-151` — off_target_pharmacology (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER escalate a covalent or mechanism-based enzyme inhibitor to doses 10-50x above complete human target saturation without broad enzyme-family selectivity profiling and reactive leaving-group evaluation.
- **WHEN:** When selecting maximum MAD/SAD dose ceilings for covalent small molecules targeting conserved superfamilies such as the ~200 human serine hydrolases.
- **WHY:** Beyond 100% target occupancy, higher doses deliver zero additional target pharmacology while driving irreversible covalent adduction of lower-affinity cerebral hydrolases and liberating reactive protein-binding intermediates long after parent plasma clears.
- **PROOF:** In BIA 10-2474 (PMC5020770), complete FAAH inhibition occurred by 5 mg (initial inhibition at 1.25 mg) and persisted >24 h via covalent Ser241 binding after plasma fell below LLOQ, yet dosing reached 50-100 mg where 50-100x in vitro selectivity margins collapsed against other brain serine hydrolases and an imidazole leaving group could form reactive isocyanates. ([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC5020770/))

### `LAB-036` — epigenetic_cell_line_authentication (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER run hypoxia-modulated epigenetic drug-response assays (e.g., decitabine-induced HLA-DR) on acute myeloid leukaemia cell lines without authenticating cell-line identity before treatment.
- **WHEN:** In vitro oncology pharmacology and chromatin-remodeling assays testing hypomethylating agents under controlled oxygen tension in leukemia cell lines.
- **WHY:** Hypoxia and DNA methyltransferase inhibitor responses (such as HLA-DR antigen induction) are strictly lineage- and epigenome-dependent; using a misidentified or erroneous cell line breaks the causal link between drug exposure and transcriptional phenotype, invalidating all mechanistic claims upon post-publication audit.
- **PROOF:** Retracted paper 'Hypoxia impairs decitabine-induced expression of HLA-DR in acute myeloid leukaemia cell lines' (Clinical Epigenetics, 2025-01-17 -> retracted 2026-02-09) retracted explicitly for Error in Cell Lines/Tissues. ([source](https://doi.org/10.1186/S13148-025-01812-4))

### `LAB-063` — immunology_restimulation_assay (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER run in vitro antigen re-stimulation assays at single un-titrated high LPG concentrations when quantifying macrophage or CD8+ T-cell vaccine responses.
- **WHEN:** When benchmarking vaccine-primed CD8+ T cells or macrophages ex vivo using Leishmania lipophosphoglycan (LPG) antigen re-stimulation.
- **WHY:** In vitro LPG re-stimulation directly upregulates inhibitory PD-L2 ligand expression even in macrophages from healthy unimmunized mice alongside PD-1 on CD8+ cells, creating ex vivo checkpoint-mediated suppression that confounds assay readouts of vaccine efficacy.
- **PROOF:** Vaccination with Leishmania mexicana LPG induces PD-1 in CD8+ and PD-L2 in macrophages thereby suppressing the immune response: A model to assess vaccine efficacy (1904.12964v1): in vitro LPG re-stimulation induced dose-dependent PD-L2 in healthy mouse macrophages. ([source](http://arxiv.org/abs/1904.12964v1))

### `LAB-066` — api_polymorph_screening (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT screen API polymorphs at a single fixed cooling rate or rely solely on existing XRD and Raman reference libraries to classify nucleated forms.
- **WHEN:** When conducting solid-state polymorph screening and nucleation statistics for active pharmaceutical ingredients such as Sulfathiazole in aqueous or organic solvents.
- **WHY:** Cooling rate governs both nucleation statistics and polymorphism outcomes through competition between thermodynamics and kinetics, and can generate novel solid forms whose XRD patterns and Raman spectra do not match any previously referenced polymorph.
- **PROOF:** Modular microfluidic platform for solubility measurement, nucleation statistics and polymorph screening of active pharmaceutical ingredients: Irbesartan, Rimonabant, Aripiprazole and Sulfathiazole (three unknown Sulfathiazole forms discovered with XRD patterns and Raman spectra matching no referenced form) ([source](http://arxiv.org/abs/2212.05819v1))

### `LAB-118` — natural_product_pigment_extraction (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER mechanically grind or homogenize structurally blue animal tissues expecting to isolate a soluble blue pigment.
- **WHEN:** Extracting colorants or assaying chromophores from blue animal tissues (e.g., butterfly wings, vertebrate skin iridophores).
- **WHY:** Virtually no animals synthesize blue pigments; the blue appearance arises from coherent light scattering off delicate micro- and nanostructures (such as wing prism arrays or iridophore mirror plates), so grinding destroys the optical geometry and yields gray or brown dust.
- **PROOF:** Morpho butterfly wings and poison dart frog iridophores lose vibrant blue color and turn gray or brown when ground into dust because they contain no blue pigment. ([source](https://biology.stackexchange.com/questions/56476/why-are-so-few-foods-blue))

### `LAB-124` — xray_fiber_diffraction_analytics (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT rely on X-ray fiber diffraction to resolve sparse, irregular, or conformationally heterogeneous DNA modifications or ligands.
- **WHEN:** Analyzing DNA specimens containing epigenetic methyl groups, heterogeneous transcription factors, or non-periodic bound proteins via X-ray diffraction.
- **WHY:** X-ray diffraction selectively resolves highly ordered, repeating crystalline or paracrystalline lattices (such as hydrated DNA helical repeats); sparse or structurally irregular attachments lack periodic repetition and fail to produce a coherent diffraction signature.
- **PROOF:** Hydrated paracrystalline DNA fibers generated Photo 51's characteristic X-shaped helical diffraction pattern while sparse methyl groups and irregular protein factors contributed no coherent signal. ([source](https://biology.stackexchange.com/questions/115488/why-didnt-rosalind-franklins-x-ray-crystallography-photograph-contain-any-hist))

### `LAB-126` — oocyte_artificial_activation (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT culture unfertilized mammalian oocytes expecting spontaneous meiotic exit and cleavage without triggering intracellular Ca2+ oscillations and cyclin B degradation.
- **WHEN:** Performing artificial oocyte activation or parthenote derivation in Metaphase II-arrested mammalian oocytes (including swine protocols).
- **WHY:** High Metaphase Promoting Factor (MPF) activity locks unfertilized mammalian oocytes at Metaphase II until sperm-mimicking stimuli (calcium ionophore, Ca2+ microinjection, or electrical pulses) induce Ca2+ oscillations and targeted cyclin B degradation; in swine, omitting a protein synthesis inhibitor like cycloheximide also limits parthenote development.
- **PROOF:** Swine and mammalian oocyte activation requires Ca2+ oscillation induction (ionophore, microinjection, or electrical stimulation) to degrade cyclin B/MPF, enhanced in swine by cycloheximide treatment. ([source](https://biology.stackexchange.com/questions/56229/can-a-human-be-made-with-ovum-but-without-sperm))

### `LAB-128` — dna_enzymology_and_repair (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT feed parallel-stranded DNA substrates into standard DNA replication, transcription, proofreading, or repair enzyme assays.
- **WHEN:** Running enzymatic polymerization, transcription, proofreading, or DNA repair workflows on non-antiparallel or parallel-stranded DNA constructs.
- **WHY:** DNA polymerases, RNA polymerases, and repair/proofreading enzymes depend on the canonical structural geometry of antiparallel Watson-Crick duplexes and complementary reverse-strand templating; the distorted geometry of parallel Hoogsteen/Donohue pairings disrupts enzyme catalysis and proofreading.
- **PROOF:** Parallel-stranded DNA structural distortion disrupts enzymes that replicate, transcribe, proofread, and repair DNA because their catalytic function depends on canonical antiparallel Watson-Crick structural features. ([source](https://biology.stackexchange.com/questions/27839/why-is-dna-antiparallel-can-it-be-parallel))

### `LAB-129` — elisa_buffer_preparation (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT dilute wash buffer concentrate cold out of storage before warming it to room temperature and mixing to dissolve precipitated salts.
- **WHEN:** When preparing 1X ELISA wash buffer from a concentrated stock prior to running plate washes.
- **WHY:** Undissolved salt precipitates alter the final ionic strength and detergent concentration of the working wash buffer, leaving unbound antibodies or blocking agents in the wells and driving elevated background signal.
- **PROOF:** Thermo Fisher Scientific ("How to Run an ELISA Assay – Invitrogen Kit Step-by-Step Tutorial", part 1) instructs letting the wash buffer concentrate reach room temperature and mixing to dissolve any precipitated salts before diluting in deionized water. ([source](https://www.youtube.com/watch?v=0c2FdQH33hk))

### `LAB-131` — elisa_standard_reconstitution (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT begin serial dilutions of a reconstituted ELISA protein standard before letting the vial sit for at least 10 minutes.
- **WHEN:** Immediately after swirling and inverting five times (or briefly vortexing) a newly wetted lyophilized protein standard vial.
- **WHY:** Sampling the standard before the full 10-minute equilibration leaves undissolved protein aggregates or concentration gradients in the vial, causing the first dilution tube to miss its nominal concentration and systematically biasing all downstream standard points.
- **PROOF:** Thermo Fisher Scientific ("How to Run an ELISA Assay – Invitrogen Kit Step-by-Step Tutorial", part 1) specifies letting the swirled standard sit for at least 10 minutes to ensure complete reconstitution before performing the 1:2 serial dilution. ([source](https://www.youtube.com/watch?v=0c2FdQH33hk))

### `LAB-133` — elisa_plate_storage (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT leave unused pre-coated eight-well ELISA strips unsealed at room temperature after opening the kit foil pouch.
- **WHEN:** When setting up an Invitrogen pre-coated ELISA plate run that requires fewer than all 96 wells on the plate.
- **WHY:** Exposing unused capture-antibody-coated strips to ambient humidity and room temperature degrades the adsorbed capture antibody over time, ruining binding capacity and reproducibility when those strips are used in a later assay.
- **PROOF:** Thermo Fisher Scientific ("How to Run an ELISA Assay – Invitrogen Kit Step-by-Step Tutorial", part 1) specifies removing unneeded eight-well strips right after opening the foil pouch, re-bagging them, and storing them at 2 to 8°C for future use. ([source](https://www.youtube.com/watch?v=0c2FdQH33hk))

### `LAB-030` — clinical_gastroenterology_safety (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT prescribe ranitidine long-term for upper-GI symptoms without excluding gastric malignancy and monitoring for enteric infection
- **WHEN:** Initiating H2 histamine receptor antagonist acid suppression in patients with undiagnosed peptic or reflux symptoms
- **WHY:** Lowering gastric acid alleviates dyspeptic symptoms while masking underlying stomach cancer and increases susceptibility to Clostridioides difficile colitis and pneumonia.
- **PROOF:** Ranitidine safety profile associating H2 acid blockade with masked stomach cancer and increased Clostridioides difficile colitis risk ([source](https://en.wikipedia.org/wiki/Ranitidine))

### `LAB-032` — pharma_clinical_safety (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT administer thalidomide to HIV-positive patients without monitoring HIV viral load and severe systemic toxicities.
- **WHEN:** Thalidomide treatment for HIV-associated complications (aphthous ulcers, HIV-associated wasting syndrome, diarrhea, or Kaposi's sarcoma).
- **WHY:** Thalidomide use in HIV-infected patients has been reported to increase HIV viral load alongside inducing severe adverse events including tumor lysis syndrome, blood clots, and peripheral neuropathy.
- **PROOF:** Clinical reports of increased HIV viral load in patients treated with thalidomide for HIV-associated aphthous ulcers, wasting syndrome, diarrhea, and Kaposi's sarcoma. ([source](https://en.wikipedia.org/wiki/Thalidomide))

### `LAB-033` — pk_pd_index_calculation (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT confuse safety-based therapeutic index (TD50/ED50) with efficacy-based therapeutic index, or equate clinical administered-dose TI with development plasma-exposure TI
- **WHEN:** Evaluating or comparing therapeutic index metrics between preclinical/development plasma-exposure models and clinical approved-indication dosing
- **WHY:** Drug development computes TI from plasma exposure levels whereas clinical TI uses TD50/ED50 doses, and safety-based TI requires a higher ratio while efficacy-based TI requires a lower ratio—inverting interpretation if confused.
- **PROOF:** Opposite optimization directions of safety-based TI (higher preferable) versus efficacy-based TI (lower preferable) and dose vs plasma-exposure calculation bases ([source](https://en.wikipedia.org/wiki/Therapeutic_index))

### `LAB-034` — wetlab_contamination_biofilm (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT apply planktonic-calibrated antibiotic killing or clearance assumptions to surface-adherent microbial colonies.
- **WHEN:** Eradicating bacteria already embedded in a three-dimensional surface-attached biofilm on biotic tissues or abiotic equipment surfaces.
- **WHY:** Biofilm cells are physiologically distinct from planktonic cells of the same organism and sit inside a water-retaining polymeric EPS hydrogel that acts as a physical barrier against toxins, antibiotics, bacterivory, and host immune defenses while sharing nutrients internally.
- **PROOF:** Physiological resistance and EPS barrier behavior of surface-bound biofilm communities versus planktonic cells in hospital, industrial, and oral plaque settings. ([source](https://en.wikipedia.org/wiki/Biofilm))
