# Food Safety, Agriculture & Ecology (`164` walls · `1` code-provable [0.6%] · `163` informal-only · `18` Diamond S3)

> Monoculture collapse, FDA food recalls, botulism & invasive species  
> Pillar: [Biology, Medicine & Human Dynamics](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (73)

### `AGRI-252` — fisheries_stock_assessment (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER use commercial fleet catch-per-unit-effort (CPUE) as a linear proxy for total stock biomass in schooling or range-contracting fisheries.
- **WHEN:** Commercial trawl CPUE stays stable or rises while survey spatial occupancy shrinks, catch age-structure truncates, or fishing effort concentrates into shrinking inshore or shelf pockets.
- **WHY:** Hyperstability occurs because schooling fish aggregate into dense remaining patches as geographic range contracts; fleets with modern fish-finding gear maintain high catch rates per tow right up to total stock collapse, masking plummeting biomass until spawning stock is exhausted.
- **PROOF:** 1992 Northern Atlantic cod collapse (NAFO Divisions 2J3KL, Newfoundland, Canada); DFO reliance on commercial CPUE masked severe biomass decline until the July 1992 emergency moratorium displaced tens of thousands of fishers and processing workers (Hutchings & Myers 1994). ([source](http://depts.washington.edu/fish437/resources/Week%202/Hutchings%20&%20Myers%201994.pdf))

### `AGRI-021` — raw_dairy_pathogen_control (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not treat a 60-day or 3+ month aging period for raw-milk cheddar as a pathogen kill step capable of eliminating Listeria monocytogenes.
- **WHEN:** Producing or releasing unpasteurized-milk cheddar cheese relying on salt, starter cultures, enzymes, and ≥3 months of aging as the microbial control barrier.
- **WHY:** Listeria monocytogenes is halotolerant, acid-tolerant, and psychrotrophic; it can survive cheddar curd salting, lactic acidification, and multi-month cave/cold maturation when present in raw milk or the aging environment, persisting into finished retail blocks.
- **PROOF:** FDA Food Recall H-0262-2027 (Class II): Family Farmstead Dairy, LLC recalled FAMILY FARMSTEAD brand Raw Cheddar (Mild, Aged 3+ Months, A2/A2, 100% Grass Fed, 8 oz, made from unpasteurized milk, salt, cultures, and enzymes) due to potential Listeria monocytogenes contamination. ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=H-0262-2027))

### `AGRI-083` — fifra_tort_preemption_limits (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume FIFRA labeling approval, EPA coloration-rule compliance, or an applicator's failure to wear label-mandated PPE preempts state-law defective-design pesticide claims
- **WHEN:** Assessing product-liability exposure for EPA-registered seed-treatment pesticides whose physical formulation creates non-label safety hazards
- **WHY:** Federal preemption under FIFRA and 40 C.F.R. § 153.155(b) shields compliant labeling requirements rather than physical product-design defects such as soil-matching dye choice, leaving manufacturers exposed to state-law design-defect, implied-warranty, and recklessness suits even when users omit mandated PPE.
- **PROOF:** Wuebker v. Wilbur-Ellis Co., 418 F.3d 883 (8th Cir. 2005): Eighth Circuit reversed summary judgment for the manufacturer, holding that FIFRA (7 U.S.C. §§ 136-136y) and EPA regulation 40 C.F.R. § 153.155(b) did not preempt state-law defective-design, implied-warranty, and recklessness claims despite the plaintiff's failure to wear label-instructed protective gear. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AGRI-090` — seafood_chemical_adulteration (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume persistent environmental DDT and dieldrin residues in wild-caught smoked fish fall outside FDCA section 201(s) food-additive enforcement.
- **WHEN:** When commercial fish processors smoke or distribute Great Lakes chubs containing environmental residues of DDT and dieldrin.
- **WHY:** Federal enforcement under the Federal Food, Drug, and Cosmetic Act treats DDT and dieldrin residues in smoked chubs as raising statutory "food additive" liability under section 201(s), placing Great Lakes fish harvests under statutory adulteration exposure and potential elimination from the food supply.
- **PROOF:** United States v. Ewig Bros. Co., Inc. and United States v. Vita Food Products of Illinois, Inc., 502 F.2d 715 (7th Cir. Aug. 28, 1974) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AGRI-162` — agricultural_zoning_wood_manufacturing (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER manufacture and sell finished wood products like chairs on agricultural-zoned farmland, even from timber milled on that farm.
- **WHEN:** Operating an on-farm sawmill in an agricultural zone and looking to add value by turning farm-harvested hardwood lumber into finished goods.
- **WHY:** While cutting timber and milling boards fall under permitted agricultural/forestry use, assembling boards into finished furniture for sale is classified as commercial manufacturing, which agricultural zoning prohibits and penalizes.
- **PROOF:** Joel Salatin (Polyface Farms) in 'Why Small Farmers Are Disappearing' (American Thought Leaders) noting they can legally cut and mill oak and black walnut from their 700-acre forest into boards but cannot legally build and sell chairs. ([source](https://www.youtube.com/watch?v=kruxrHuQcGE))

### `AGRI-232` — distillery_unicap_tax_accounting (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER model craft-whiskey cash taxes as if grain, oak barrels, rickhouse storage, utilities, and depreciation are deductible in the year paid.
- **WHEN:** When forecasting working capital and federal income taxes for a distillery laying down 4-to-8-year aged spirits.
- **WHY:** IRC § 263A UNICAP locks overhead and production cash outflows inside balance-sheet inventory for years, creating taxable phantom income on current unaged-spirits sales while deferring deductions until matured barrels sell.
- **PROOF:** Under IRS IRC § 263A Uniform Capitalization (UNICAP) rules, producers must capitalize direct production costs plus allocable indirect overhead (storage, insurance, utilities, depreciation) into aging inventory basis until sale. ([source](https://www.irs.gov/pub/irs-lbi/producer-263A-computation.pdf))

### `AGRI-233` — bonded_rickhouse_ad_valorem_tax (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER site multi-year aging rickhouses in jurisdictions taxing stored barrels ad valorem without modeling compounding annual property taxes on illiquid appreciation.
- **WHEN:** When selecting rickhouse locations and projecting carrying costs for multi-year bourbon or whiskey maturation.
- **WHY:** Unlike point-of-sale excise taxes, ad valorem barrel taxes hit the exact same maturing inventory every year as its appraised value increases, draining cash for 4 to 10 years before the liquid generates revenue.
- **PROOF:** Kentucky historically levied an annual state property tax of $0.05 per $100 of fair market value plus local rates on maturing spirits in bonded rickhouses before enacting phase-out legislation as barrel counts surged. ([source](https://www.kentuckylawjournal.org/blog/aging-peacefully-kentuckys-bourbon-barrel-tax-phaseout))

### `AGRI-234` — cbma_excise_tax_cliff_controlled_group (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER split brands across affiliated LLCs to multiply CBMA reduced excise tax tiers or price unit margins at $2.70 per proof gallon past 100,000 proof gallons.
- **WHEN:** When structuring multi-entity beverage holdings or scaling distilled-spirits removals beyond 100,000 proof gallons per calendar year.
- **WHY:** TTB controlled-group rules aggregate affiliated producers onto a single tier cap, and crossing 100,000 proof gallons abruptly increases federal excise tax by $10.64 per proof gallon, erasing gross margin on value-priced bottles.
- **PROOF:** Under permanent Craft Beverage Modernization Act rates on TTB.gov, spirits federal excise tax jumps nearly 5x from $2.70/proof gallon on the first 100,000 proof gallons to $13.34 up to 22.13M ($13.50 standard), subject to controlled-group aggregation. ([source](https://www.ttb.gov/regulated-commodities/beverage-alcohol/cbma/craft-beverage-modernization-and-tax-reform-cbmtra))

### `AGRI-240` — slaughterhouse_risk_exclusion (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT select banned-offal exclusions by abattoir trimming ease and low commercial value while leaving higher-infectivity tissues in food
- **WHEN:** Drafting food-chain tissue exclusions for an emerging zoonotic pathogen before experimental organ-infectivity bioassays are complete
- **WHY:** Letting abattoir cost and commercial tissue value dictate which organs stay in the human food supply leaves infectious lymph nodes, peripheral nerves, and unsplit calf tissues circulating while giving consumers and ministers false confidence that risk has been engineered out.
- **PROOF:** EEA Environmental Issue Report No. 22, Part 15 ("Mad cow disease 1980s–2000", citing BSE Inquiry 1999e para. 85): the Nov 1989 Specified Bovine Offal (SBO) ban chose tissues easiest to remove with lowest commercial value and exempted calves under 6 months to avoid carcass-splitting costs, after ~30,000 mid-incubation infected cattle had already been eaten; public BSE expenditure hit £4.2B (1996–2001). ([source](https://www.eea.europa.eu/en/analysis/publications/environmental_issue_report_2001_22/issue-22-part-15.pdf/@@download/file))

### `AGRI-242` — quarantine_reporting_incentives (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT mandate total crop destruction and permanent land quarantine without pairing them with grower indemnity and transition support
- **WHEN:** Enforcing biosecurity reporting and eradication rules for soil-borne pathogens that permanently devalue infected farmland
- **WHY:** When positive detection triggers uncompensated crop destruction and multi-decade land obsolescence, growers face existential incentives to conceal outbreaks or walk away from unquarantined fields—allowing floodwater, tools, and migrating labor to spread spores far faster than regulators can trace.
- **PROOF:** FAO Food Outlook (Nov 2019, pp. 13–14): because Fusarium TR4 lacks any fungicide cure and ruins banana land for decades, "farms are abandoned without reporting and without being adequately quarantined," driving unreported spread across 17 countries including Colombia (Aug 2019), affecting 70% of plantations in Guangdong/Hainan and wiping out a 1,500-ha Mozambique farm within 4 years. ([source](https://openknowledge.fao.org/server/api/core/bitstreams/8c53fac1-1ecc-4014-b675-7773ab2dbd0c/content))

### `AGRI-247` — ruminant_internal_medicine (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT withhold aggressive IV fluid resuscitation because a grain-overloaded cow has a distended, fluid-splashing rumen, and DO NOT combine oral antacids with IV sodium bicarbonate or attempt lavage in standing severe cases
- **WHEN:** Cattle within 2–48 hours of acute grain/apple/bread-dough engorgement showing fluid-splashing left flank, ruminal pH <=5, sluggish palpebral reflex, and heart rate >120 bpm
- **WHY:** L- and D-lactate accumulation creates a steep osmotic gradient that pulls intravascular water into the rumen, mimicking fluid fullness locally while causing lethal hemoconcentration and shock systemically; meanwhile, standing tube lavage risks fatal aspiration pneumonia and leaves compacted grain fermenting in the ventral sac.
- **PROOF:** Constable (Merck Veterinary Manual, reviewed Jun 2022 / updated Sept 2026) documents that hyperosmolar ruminal lactate draws fluid into the rumen causing 10%–12% systemic dehydration and anuria (requiring up to 60 L/450 kg IV electrolytes/1.3% NaHCO3), warns oral/intraruminal antacids are undesirable alongside IV NaHCO3, and specifies rumenotomy over tube lavage in standing severe cattle to avoid aspiration and incomplete grain removal. ([source](https://www.merckvetmanual.com/digestive-system/diseases-of-the-ruminant-forestomach/grain-overload-in-ruminants))

### `AGRI-257` — aquatic_trophic_cascade (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT introduce pelagic-grazing macroinvertebrates like opossum shrimp (Mysis) to boost salmonid fisheries without modeling diel vertical migration overlap and benthic recruitment bottlenecks of non-target piscivores.
- **WHEN:** Introduced forage invertebrates migrate to surface waters only at night to graze zooplankton while hiding in deep dark bottom layers during the day where juvenile target salmonids cannot feed.
- **WHY:** Instead of feeding pelagic salmon, nocturnal mysids outcompete them for large zooplankton while sinking to the lakebed by day—eliminating a deep-water recruitment bottleneck for previously suppressed non-native piscivores (like lake trout), which then explode, extirpate the target salmon, starve terrestrial predators, and shift primary productivity.
- **PROOF:** Ellis, Stanford, Goodman et al. (2011, PNAS, PMID 21199944) documented Flathead Lake, Montana: invasive Mysis diluviana unlocked a deep-water food bottleneck for lake trout (present at low density for 80 years prior), extirpating kokanee salmon, imperiling native bull and westslope cutthroat trout, starving bald eagles, and triggering a 21% step rise (+55 mg C m^-2 d^-1) in primary productivity over a 27-year time series. ([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC3024674/))

### `AGRI-259` — biocontrol_viral_coevolution (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT design single-agent viral biocontrol programs assuming initial >99% lethality will remain evolutionarily stable without continuous multi-agent or genetic follow-up.
- **WHEN:** A vector-transmitted biocontrol virus kills hosts so rapidly that transmission windows shrink, while surviving hosts exhibit heritable resistance traits.
- **WHY:** Rapid host mortality penalizes hyper-virulent viral strains in vector-borne transmission; natural selection simultaneously favors attenuated viral variants that keep hosts infectious longer and selects for host genetic resistance, eroding control efficacy and forcing sequential introductions of new agents.
- **PROOF:** 1950 CSIRO release of myxoma virus against European rabbits (Oryctolagus cuniculus) in Australia: initial ~99.8% mortality eroded rapidly via co-evolution of rabbit genetic resistance and attenuated field virus strains that prolonged host survival for vector spread, forcing later releases of Rabbit Haemorrhagic Disease Virus (RHDV) (CSIRO / PestSmart). ([source](https://www.csiro.au/en/research/animals/pests/biological-control-of-rabbits))

### `AGRI-001` — appliance-thermodynamics (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT install or operate a standard freezer in an unheated garage or room where ambient temperatures drop below 10°C (50°F) without verifying its operating manual.
- **WHEN:** Siting a residential or commercial freezer in an unheated outbuilding, basement, or garage exposed to ambient air below 10°C (50°F).
- **WHY:** Cold ambient air thickens compressor oil, increasing viscosity until the compressor lubricates poorly, loses cooling capacity, or suffers mechanical damage—threatening internal freezer temperatures.
- **PROOF:** "How long can I store a food in the pantry, refrigerator, or freezer?" warns: 'if the environmental temperature drops below 10°C (50°F), oil might be too viscous and work less well or damage the compressor [7], so please refer to the operating manual before deciding on an unheated garage.' ([source](https://cooking.stackexchange.com/a/21069))

### `AGRI-004` — cold-chain-storage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT apply 0°F (-18°C) freezer storage-life tables or indefinite-safety assumptions to one-star (-6°C) freezers or no-frost units with >3°C (5°F) defrost swings.
- **WHEN:** Storing frozen proteins or perishables in freezers set warmer than -18°C (0°F) or equipped with aggressive automatic defrost cycles.
- **WHY:** Higher baseline temperatures (-6°C) and defrost air warming exceeding 3°C (5°F) allow partial thawing and accelerated enzymatic/microbial degradation, invalidating standard shelf-life charts.
- **PROOF:** "How long can I store a food in the pantry, refrigerator, or freezer?" states safe storage at 0°F (-18°C) assumes temperature stays within 3°C (5°F) during defrost cycles, warning that above -18°C 'these times may not apply. Especially the safe storage time in one-star freezers (-6°C) is much reduced.' ([source](https://cooking.stackexchange.com/a/21069))

### `AGRI-005` — compound_ingredient_allergen_labeling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT declare a compound fermented condiment such as "Soy Sauce" as a bare ingredient on a refrigerated sauce label without breaking out wheat (or verifying a wheat-free tamari source) in the ingredient list and allergen declaration.
- **WHEN:** Formulating and labeling refrigerated sauces or marinades containing brewed soy sauce in 0.5-gal to 1-gal foodservice jugs.
- **WHY:** Traditional brewed soy sauce contains wheat, which is not self-evident from the common name "Soy Sauce"; listing "Soy Sauce" without its wheat sub-ingredient leaves wheat undeclared to wheat-allergic consumers and triggers an FDA Class II recall.
- **PROOF:** FDA Food Recall H-0264-2027 (Class II): Joonsung Trading, Inc. recalled 1-gal refrigerated Yakiniku Marinade Sauce jugs whose label declared "Ingredient: Sugar, Black Pepper, Garlic Powder, Soy Sauce, Hondash. Contains Milk and Tuna" due to Undeclared Wheat. ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=H-0264-2027))

### `AGRI-018` — pesticide_residue_persistence (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not assume commercial washing, blanching, or IQF freezing reduces field-applied insecticides such as chlorfenapyr and lufenuron below FDA/EPA pesticide residue tolerances on imported whole-pod legumes.
- **WHEN:** Processing and packaging imported frozen whole edamame (e.g., from China) into retail or foodservice poly bags for U.S. distribution.
- **WHY:** Chlorfenapyr and lufenuron are chemically stable in frozen storage and adhere to waxy pod surfaces; standard pre-freeze washing, blanching, and freezing do not degrade or strip them below U.S. Maximum Residue Limits, leaving finished frozen packs adulterated.
- **PROOF:** FDA Food Recall H-0242-2027 (Class III): SIMPLOT GLOBAL FOOD LLC recalled frozen Simplot Simple Goodness Whole Edamame (40 oz poly bags, 6 bags/15 lb case, UPC 071179003239, SKU 10071179003236, Product of China) for containing chlorfenapyr and lufenuron residues above tolerance levels. ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=H-0242-2027))

### `AGRI-022` — rte_sandwich_pathogen_control (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT assemble "Created Fresh" bulk ready-to-eat breakfast sandwiches from externally supplied pre-baked biscuits without lot-level Listeria monocytogenes clearance on the incoming biscuit lot.
- **WHEN:** Assembling short-shelf-life, bulk 40-count chilled ready-to-eat breakfast sandwiches from outsourced pre-cooked bakery and protein components.
- **WHY:** Fresh sandwich assembly is a cold, non-thermal combine step with no terminal listericidal kill step; any Listeria monocytogenes present on an incoming pre-baked biscuit survives directly into the finished RTE bulk pack and creates a Class I hazard.
- **PROOF:** FDA Food Recall H-0273-2027 (Class I): FRESHPOINT CENTRAL FLORIDA, INC. recalled Bulk 40 CT "Created Fresh" Breakfast Sandwich Sausage Egg (Item #010851, Best by 03/25) because the sandwiches were assembled using supplier biscuits recalled for possible Listeria monocytogenes contamination. ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=H-0273-2027))

### `AGRI-074` — herbicide_volatilization_drift (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume avoiding direct overspray prevents broadleaf crop injury when applying dicamba-based herbicides such as Banvel or Marksman near fruits or vegetables
- **WHEN:** Applying plant-growth-regulator herbicides containing dicamba near broadleaf fruit or vegetable farms under warm temperatures or wind
- **WHY:** High temperatures, wind, and application mechanics drive two distinct off-target escape vectors—physical droplet spray drift during application and post-application volatilization—causing dicamba to contact neighboring broadleaf crops and induce leaf cupping plus stem curling and twisting.
- **PROOF:** Kleiss v. Cassida, 297 Ill. App. 3d 165, 696 N.E.2d 1271 (Ill. App. Ct. 1998): spraying dicamba herbicides (Banvel and Marksman) on neighboring fields damaged 185 acres of grain, fruit, and vegetable crops via off-target leaf cupping and stem curling/twisting. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AGRI-077` — food_contamination_insurance_exclusions (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on a standard all-risk commercial property insurance policy to indemnify food-processing production losses caused by pathogenic bacterial contamination
- **WHEN:** Structuring risk transfer or commercial property coverage for meat, poultry, or ready-to-eat food manufacturing facilities
- **WHY:** Despite the broad "all-risk" label, embedded contamination exclusions in commercial property policies can strip coverage for the entire multi-million-dollar loss from ruined production runs unless specialized contamination or recall coverage is separately secured.
- **PROOF:** HoneyBaked Foods, Inc. v. Affiliated FM Insurance Co., 757 F. Supp. 2d 738 (N.D. Ohio 2010): insurer Affiliated FM denied HoneyBaked's ~$8 million bacterial-contamination loss under policy exclusions, and the federal court granted summary judgment in part for the insurer. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AGRI-078` — pesticide_drift_statutory_notice (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER file a civil crop-damage lawsuit over agricultural chemical drift without first serving strict statutory notice by certified mail where required by state pesticide law
- **WHEN:** Seeking civil property damages for off-target agricultural herbicide drift in jurisdictions with statutory pesticide-damage notice prerequisites
- **WHY:** Courts enforce statutory certified-mail notice mandates strictly even when the plaintiff pleads a general civil property-damage claim rather than an administrative enforcement action under the agricultural code, resulting in complete dismissal regardless of underlying drift merits.
- **PROOF:** Laufer v. Doe, 2020 ND 159 (N.D. July 22, 2020): North Dakota Supreme Court affirmed dismissal of a farmer's herbicide-drift property-damage suit because he failed to notify the applicator by certified mail under N.D.C.C. § 4.1-33-18(1). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AGRI-079` — aerial_applicator_drift_coverage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume deleting specific exclusions from an aerial crop-dusting insurance policy narrows remaining chemical-drift exclusions or guarantees state-mandated drift coverage
- **WHEN:** Procuring or reviewing aircraft chemical-applicator liability policies filed with state agriculture departments to satisfy statutory drift-coverage licensing requirements
- **WHY:** Removing unrelated policy exclusions does not contract the plain scope of a surviving chemical-drift exclusion; even when the policy was accepted for commercial crop-dusting licensing, the surviving exclusion still bars indemnification when off-target drift damages third-party crops.
- **PROOF:** Ryan v. Mountain States Helicopter, Inc., 107 Idaho 150, 686 P.2d 95 (Idaho Ct. App. 1984): appellate court vacated summary judgment for the aerial applicator, holding that deleting certain policy exclusions left a remaining exclusion intact and chemical-drift damage uncovered despite Idaho licensing proof-of-insurance rules. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AGRI-080` — pesticide_warehouse_fire_remediation_liability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on upstream pesticide manufacturers or wholesale distributors as a financial backstop for soil and groundwater remediation after an insolvent retailer warehouse fire
- **WHEN:** Regulating retail agricultural chemical storage facilities or allocating emergency environmental cleanup liability when a dealer holds insufficient assets or insurance
- **WHY:** Fire at an agricultural retail warehouse releases stored pesticides into air, soil, and groundwater, and when the retailer is financially unable to remediate, statutory cost-recovery claims against upstream manufacturers and distributors fail and are enjoined, stranding remediation costs with public agencies.
- **PROOF:** Tessman Seed & Chemical Co. v. State (Minn. Ct. App. Mar. 26, 1991): after a fire at Lund's Farmer Seed and Nursery caused $470,000 in pesticide cleanup costs and the retailer could not pay, the court permanently enjoined the State from recovering remediation costs or penalties from five manufacturers and one distributor under Minn.Stat. § 18B.01, subd. 23. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AGRI-081` — legacy_orchard_land_conversion (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER convert former commercial fruit-orchard acreage into residential housing without comprehensive pre-development environmental soil testing and remediation
- **WHEN:** Developing, subdividing, or permitting residential neighborhoods on land with historical mid-twentieth-century commercial orchard operations
- **WHY:** Historical orchard pesticide and chemical residues persist in surface and subsurface soils for decades after agricultural operations cease, exposing residential developers, intervening landowners, and approving municipalities to toxic-tort and environmental cleanup litigation once homes are occupied.
- **PROOF:** Bonnieview Homeowners Ass'n v. Woodmont Builders, L.L.C., 655 F. Supp. 2d 473 (D.N.J. 2009): residential subdivision built on land where a fruit orchard operated in the mid-twentieth century suffered persistent environmental contamination, triggering multi-party federal litigation by homeowners against builders, prior owners, and the township. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AGRI-082` — seed_treatment_visual_contrast_safety (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER formulate a hopper-box seed-treatment pesticide in a color matching regional soils where applicators handle treated seed directly during planting
- **WHEN:** Designing dry or hopper-box agricultural seed-treatment formulations poured onto seeds at the planter box immediately before field planting
- **WHY:** Matching local soil coloration defeats human visual hazard detection on bare skin and clothing during field refilling, preventing applicators from recognizing dermal contamination or washing off toxic residue promptly even when label warnings mandate protective gear.
- **PROOF:** Wuebker v. Wilbur-Ellis Co., 418 F.3d 883 (8th Cir. 2005): farmer became seriously ill after applying Agrox Premiere hopper-box seed treatment whose coloration matched local soil, preventing users from distinguishing toxic pesticide from dirt on their skin. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AGRI-091` — fishery_supply_chain_risk (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER base a commercial fish-processing supply chain on Great Lakes chubs without accounting for basin-wide DDT and dieldrin adulteration exposure.
- **WHEN:** When sourcing freshwater fish from regional basins impacted by persistent organochlorine contamination for interstate food distribution.
- **WHY:** Because environmental DDT and dieldrin accumulate across the entire regional watershed, statutory adulteration classification threatens not merely isolated lots but all Great Lakes fish with sweeping administrative authority to remove the entire regional catch from the food supply.
- **PROOF:** United States v. Ewig Bros. Co., Inc. and United States v. Vita Food Products of Illinois, Inc., 502 F.2d 715 (7th Cir. Aug. 28, 1974), Nos. 73-1008, 73-1454 ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AGRI-092` — poultry_salmonella_quarantine (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume uninfected healthy eggs across affiliated poultry farms are exempt from USDA APHIS restrictions once Salmonella infestation is suspected.
- **WHEN:** When multi-farm egg producers face USDA APHIS communicable-disease suspicion of selling Salmonella-infested eggs.
- **WHY:** USDA APHIS regulations enacted to prevent the spread of communicable diseases in poultry impose movement restrictions and egg diversion even on healthy eggs across multiple company farms (such as three Rose Acre Indiana facilities), disrupting normal table-egg marketing across unaffected flocks.
- **PROOF:** Rose Acre Farms, Inc. v. United States, U.S. Court of Federal Claims (Feb. 22, 2007) (three Indiana farms restricted under USDA APHIS Salmonella regulations) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AGRI-093` — agricultural_takings_liability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat USDA APHIS Salmonella egg-diversion mandates as automatically compensable Fifth Amendment regulatory takings without proving severe Penn Central impact.
- **WHEN:** When poultry producers sue the United States for multi-million-dollar losses ($6M+ claimed) caused by federal Salmonella egg-diversion regulations.
- **WHY:** The Federal Circuit reversed a plaintiff takings victory and required rigorous determination of actual economic impact balanced against public vs. private interests under Penn Central, leaving egg producers exposed to uncompensated diversion losses where the government establishes minimal net loss or valid public-health police-power action.
- **PROOF:** Rose Acre Farms, Inc. v. United States, 53 Fed.Cl. 504 (2002), 55 Fed.Cl. 643 (2003), rev'd, 373 F.3d 1177 (Fed. Cir. 2004), on remand Fed. Cl. (Feb. 22, 2007) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AGRI-163` — on_farm_inspected_kitchen_wastewater (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT budget or build an on-farm inspected food kitchen assuming a composting toilet or porta-potty will pass health compliance.
- **WHEN:** Planning an inspected on-farm kitchen to process and sell value-added prepared foods such as chicken pot pies.
- **WHY:** Health and food-safety codes reject composting toilets and porta-potties for inspected commercial kitchens, forcing an approved, certified septic field that immediately adds ~$50,000 in mandatory wastewater infrastructure costs before production can start.
- **PROOF:** Joel Salatin (Polyface Farms) in 'Why Small Farmers Are Disappearing' (American Thought Leaders) citing a $50,000 certified septic system requirement blocking them from making chicken pot pies in an inspected kitchen. ([source](https://www.youtube.com/watch?v=kruxrHuQcGE))

### `AGRI-164` — farm_apprentice_minor_tool_compliance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow farm apprentices or workers under age 18 to operate any power tools—not even a cordless drill—on a farm operation.
- **WHEN:** Training teenage apprentices (ages 15–17) in routine farm maintenance, fencing, or shelter construction.
- **WHY:** Labor regulations strictly prohibit minors under 18 from running powered tools regardless of how low-power or routine the tool (such as a cordless drill) is, creating immediate regulatory infractions and liability exposure for the farm.
- **PROOF:** Joel Salatin (Polyface Farms) in 'Why Small Farmers Are Disappearing' (American Thought Leaders) reporting that labor regulations barred 15- and 16-year-old apprentices from using even a cordless drill. ([source](https://www.youtube.com/watch?v=kruxrHuQcGE))

### `AGRI-225` — exclusive_produce_offtake_trap (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER grant a single produce marketer exclusive national offtake rights paired with open-ended marketing, freight, and commission deductions off gross sales.
- **WHEN:** Signing an exclusive marketing and distribution agreement as a capital-intensive CEA grower selling fresh produce through an established packer.
- **WHY:** The exclusive distributor sets market pricing and nets marketing fees and freight off top-line proceeds before remitting cash, insulating itself from farm COGS. Cross-default and insolvency termination clauses also give the sole buyer leverage to walk or buy distressed farms at bankruptcy discounts.
- **PROOF:** AppHarvest's 2022 10-K shows substantially all $14.592M net sales flowed through exclusive marketer Mastronardi Produce, which deducted commissions and logistics before payout and later acquired assets in Chapter 11. ([source](https://www.sec.gov/Archives/edgar/data/1807707/000180770723000030/apph-20221231.htm))

### `AGRI-230` — novel_ingredient_recall_liability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER commercialize novel plant-protein or botanical food ingredients on vendor certificates alone without independent toxicological vetting and full-lot recall coverage.
- **WHEN:** Formulating retail or D2C packaged foods with novel proteins or unestablished agricultural ingredients distributed at national scale.
- **WHY:** Adverse-event clusters trigger mandatory/voluntary recalls, distributor recall handling fees ($3,000+ base plus disposal), and class-action product liability claims that wipe out brand equity far faster than supplier indemnification can be recovered.
- **PROOF:** Daily Harvest recalled French Lentil + Leek Crumbles in June 2022 over tara flour linked to hundreds of liver/gallbladder illnesses, reaching a tentative $23M class-action settlement in May 2024; distributors add $3,000+ recall admin fees. ([source](https://www.aboutlawsuits.com/daily-harvest-settlement-23-million/))

### `AGRI-235` — winery_cbma_tax_credit_eligibility (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER claim CBMA small-winery tax credits on purchased bulk wine unless your winery met statutory fermentation or valid transfer-in-bond assignment rules.
- **WHEN:** When a custom-crush or negociant winery blends and bottles purchased bulk wine for commercial removal from bond.
- **WHY:** Negociants frequently assume bottling bulk wine qualifies for the $1.00/gallon small-producer credit, but failing the TTB fermentation or transfer-in-bond rules triggers retroactive full-rate excise assessments plus interest and penalties.
- **PROOF:** CBMA winery credits ($1.00/gal on first 30,000 wine gallons, $0.90 next 100,000, $0.535 next 620,000) require meeting the "produced by fermentation" standard and single-taxpayer aggregation rules, with miscalculations triggering TTB back taxes, interest, and penalties. ([source](https://gatewaynapa.com/cbma-tax-credits-wineries-alcohol-importers-ttb-compliance-guide/))

### `AGRI-237` — food_safety_test_and_hold (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat delayed non-food-contact swabs or total coliform counts as release gates while shipping finished ready-to-eat lots unheld
- **WHEN:** Operating ready-to-eat production lines with multi-day microbiological assay turnaround times and shared distribution chains
- **WHY:** When multi-day environmental results arrive after product ships and food-contact surfaces go unsampled, months of adulterated inventory reach hospitals and consumers before corrective cleaning occurs, converting an operational lapse into multi-state fatalities and corporate criminal liability.
- **PROOF:** FDA Form 483 Observations 1–3 (Broken Arrow, May 22, 2015) & DOJ Plea Agreements (2020): Blue Bell sampled only non-food-contact surfaces and coliforms without root-cause analysis or lot holds, distributing L. monocytogenes-positive 3oz Institutional Chocolate cups (lot 041516Q) from Apr 2014 to Mar 2015; pleaded guilty and paid $17.25M criminal penalties plus $2.1M False Claims Act settlement. ([source](https://www.justice.gov/archives/opa/pr/blue-bell-creameries-agrees-plead-guilty-and-pay-1935-million-ice-cream-listeria))

### `AGRI-239` — food_safety_compliance_liability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT accept supplier-transmitted Certificates of Analysis (COAs) without direct laboratory chain-of-custody and hold-until-verified release
- **WHEN:** Procuring ready-to-eat nut pastes or high-risk dry ingredients that undergo no downstream thermal kill step in customer factories
- **WHY:** When supplier agreements rely on vendor-controlled COA transmission without direct lab reporting or positive-test quarantine, commercial margin pressure induces falsified re-documentation ("Just ship it"), triggering nationwide poisonings and multi-decade executive felony sentences.
- **PROOF:** DOJ Prosecution & 11th Circuit Affirmance (United States v. Parnell, 2015 sentencing / 2018 & 2025 appeals): PCA shipped Salmonella-positive peanut paste to Kellogg and others with falsified COAs during the 2008–2009 outbreak (714 confirmed cases across 46 states, ~22,000 estimated illnesses, 9 deaths); CEO Stewart Parnell received 28 years in federal prison (67 felony counts), broker Michael Parnell 20 years, and QA manager Mary Wilkerson 5 years. ([source](https://www.justice.gov/archives/opa/pr/former-peanut-company-president-receives-largest-criminal-sentence-food-safety-case-two))

### `AGRI-241` — clonal_monoculture_pathology (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rebuild a pathogen-wiped monoculture export chain by switching wholesale onto a single resistant clonal cultivar
- **WHEN:** Re-establishing vegetatively propagated or seedless perennial commodity crops after a race-specific disease collapse
- **WHY:** Asexual clonal propagation strips out the genetic heterogeneity that buffers populations against pathogen evolution, ensuring that when a new pathogen race breaches the replacement clone's single resistance gene profile, the entire global supply chain fails synchronously.
- **PROOF:** FAO Food Outlook (Nov 2019): after Fusarium wilt Race 1 destroyed Gros Michel export production by the 1950s ($2.3B current-equivalent trade loss), the industry switched entirely to clonal Cavendish; now Tropical Race 4 (TR4) attacks Cavendish directly, causing estimated annual losses of $253M in Taiwan, $121M in Indonesia, $14M in Malaysia, and a projected 160,000-ha / 240,000-worker global loss by 2028. ([source](https://openknowledge.fao.org/server/api/core/bitstreams/8c53fac1-1ecc-4014-b675-7773ab2dbd0c/content))

### `AGRI-244` — basin_hydrology_planning_traps (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER greenlight irreversible river-basin water extractions on the premise that a planned future interbasin diversion will offset the deficit
- **WHEN:** Approving arid-zone agricultural expansion whose water budget exceeds sustainable terminal-lake inflow without funded replacement supply
- **WHY:** Irrigated acreage and regional employment lock into the over-allocated extraction regime decades before the promised offset canal is built; if political, fiscal, or environmental opposition cancels the offset project, the terminal basin collapses irreversibly with no viable retreat.
- **PROOF:** World Bank Case Study (Tarr & Trushin, 2004/2017): Soviet planners predicted in the 1960s that expanding Uzbekistan irrigated land (1.2M ha in 1913 to 4.2M ha in 1990) would desiccate the Aral Sea and studied a 2,550-km Ob River diversion (27B m³/yr, $12–15B in 2003 USD), then cancelled it in 1986—leaving Aral inflow at 2–5B m³/yr vs 40B m³/yr evaporation, losing 75% volume and exposing >4M ha of seabed. ([source](https://documents1.worldbank.org/curated/en/433771484052748191/pdf/111790-WP-PUBLIC-Did-the-Desire-for-Cotton-Self-Sufficiency-Lead-to-the-Aral-Sea-Environmental-Disaster-CASESTUD.pdf))

### `AGRI-245` — transboundary_water_governance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT manage a multi-state closed river basin through unilateral national quotas after central allocation authority dissolves
- **WHEN:** Coordinating shared headwater reservoirs and downstream irrigation withdrawals across newly fragmented political jurisdictions
- **WHY:** Upstream headwater controllers and downstream irrigation states optimize opposing seasonal release schedules, ignoring basin-wide environmental minimums and accelerating downstream salinization and toxic dust generation until binding interstate compacts restore joint allocation.
- **PROOF:** UN Chronicle ("Dry Tears of the Aral", 1999/2017): after 1991 independence across the 690,000 km² Aral basin, upstream headwater states (Tajikistan, Kyrgyzstan) and downstream cotton/grain states (Uzbekistan, Kazakhstan, Turkmenistan) locked into competing withdrawals, leaving 3.5 million residents facing salt-dust storms, anemia, and collapsed fisheries until the 1995 Nukus framework. ([source](https://www.un.org/en/chronicle/article/dry-tears-aral))

### `AGRI-249` — equine_toxicology (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow horses access to trace cattle/poultry feed containing monensin or assume an acutely asymptomatic horse survived low-dose ionophore cross-contamination
- **WHEN:** Equine barns receiving bulk grain from multi-species feed mills, sharing augers/buckets with cattle or poultry rations, or horses showing unexplained sweating, poor performance, or arrhythmias
- **WHY:** Monensin acts as a Na+/H+ antiporter that floods cardiomyocytes with intracellular calcium; horses are 10–40x more sensitive than cattle, so sub-lethal exposure that causes no immediate colic can silently necrose myocardium and trigger fatal arrhythmias or sudden heart failure weeks later under exercise.
- **PROOF:** Mercer & Carnevale (Merck Veterinary Manual, reviewed Sept 2022 / updated Sept 2025) report equine monensin LD50 is 2–3 mg/kg (vs 20 mg/kg in dogs and 20–80 mg/kg in cattle), noting that while cattle/poultry use monensin safely to prevent coccidiosis and lactic acidosis, feed-mill mixing errors or low-dose equine ingestion cause delayed cardiac failure and sudden death with no antidote. ([source](https://www.merckvetmanual.com/pharmacology/antibacterial-agents/ionophores-use-in-animals))

### `AGRI-250` — ovine_toxicology (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rule out chronic copper toxicosis in sheep based on safe current feed tests, normal serum copper, or non-elevated post-crisis liver copper, and NEVER feed sheep cattle/swine/goat rations (>25 ppm Cu or Cu:Mo >10:1)
- **WHEN:** Sheep found dead or showing icterus, red/brown urine, and brown blood following routine shearing, transport, weather extremes, or multi-species mineral access
- **WHY:** Ovine hepatocytes avidly store copper with minimal biliary excretion for up to 18 months without symptoms; stress abruptly ruptures lysosomes, dumping massive copper into red blood cells (15–20x plasma rise) while depleting hepatic stores and outlasting the original culprit feed, fooling both serum and liver copper assays.
- **PROOF:** dvm360 Proceedings (Aug 2009) reports sheep accumulate copper in hepatocyte lysosomes for up to 18 months on feeds >25 ppm Cu or Cu:Mo >10:1 before shearing/transport triggers a 15–20x RBC copper surge, Heinz-body hemolysis, and "gun-metal blue" kidneys; AST/GGT rise 9 weeks early, whereas serum Cu (>2.0 ppm) is transient, post-release liver Cu drops, and current feed often tests normal. ([source](https://www.dvm360.com/view/copper-toxicity-sheep-and-goats-proceedings))

### `AGRI-251` — ruminant_nutrition_medicine (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT dismiss feedlot ruminal acidosis simply because ruminal or serum lactate concentrations measure normal (0–5 mM), and DO NOT treat moderate ruminal lactate itself as purely toxic in high-nitrate rations
- **WHEN:** Feedlot cattle showing depressed chewing activity, erratic dry-matter intake, diarrhea, and increased laminitis at ruminal pH 5.0–5.4 with borderline blood pH
- **WHY:** Subacute ruminal acidosis is driven by volatile fatty acid accumulation (150–225 mM) and impaired ruminal wall VFA/bicarbonate exchange rather than D-lactic acidemia, so lactate assays read normal while subclinical rumenitis progresses; conversely, moderate lactate protects ruminants on high-nitrate forage by donating electrons to detoxify nitrite.
- **PROOF:** Hernández et al. (ScientificWorldJournal 2014, PMC4247954, Table 1 & Section 3) contrast acute acidosis (pH <5.0, lactate 50–120 mM, VFA <100 mM) against subacute ruminal acidosis (pH 5.0–5.4, normal lactate 0–5 mM, elevated VFA 150–225 mM), and show physiological lactate acts as an essential electron donor reducing nitrite to ammonia to prevent nitrate toxicity. ([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC4247954/))

### `AGRI-253` — fisheries_stock_assessment (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT attribute stock declines to cold-water anomalies, salinity shifts, or seal predation to defer TAC reductions when demographic age-truncation and realized growth rates indicate overexploitation.
- **WHEN:** Age-at-maturity drops, older spawning cohorts vanish from survey trawls, and fishing mortality exceeds realized population growth rate (r) during an environmental anomaly.
- **WHY:** Blaming exogenous oceanography or natural predators rationalizes keeping Total Allowable Catches elevated on a stressed, age-truncated population whose reproductive buffer has been stripped, turning a survivable environmental fluctuation into irreversible recruitment failure.
- **PROOF:** 1994 retrospective analysis of Northern cod (Gadus morhua) off Newfoundland and Labrador by Hutchings & Myers showed overexploitation—not water temperature, salinity shifts, or seal predation cited by DFO—drove the 1992 collapse. ([source](http://legacy.fishsource.org/system/resource/data_path/1993/Myers_et_al_Newfoundland_cod.pdf))

### `AGRI-254` — deep_sea_seamount_fisheries (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER open deep-water seamount fisheries under basin-wide TACs without tiny spatial box catch limits and move-on triggers around spawning aggregations.
- **WHEN:** Target species occur at 1,000-1,200 m depth on isolated seamounts, exhibit high longevity and late maturity, and form dense sex-segregated pre-spawning schools that merge seasonally.
- **WHY:** Long-lived, slow-maturing deep-sea fish accumulate decades of biomass in tiny, predictable seamount coordinates; a basin-wide TAC lets trawlers strip entire reproductive aggregations from one pinnacle after another before biological growth parameters or stock abundance are even measured.
- **PROOF:** 2001-2002 Azores exploratory fishery for orange roughy (Hoplostethus atlanticus) at 1,000-1,200 m (ICES CM 2002/M:26) recorded 342.99 t roughy (total 373.06 t across 94 species) and had to halt fishing in mid-January on a spawning ground once the 300 t 5-NM^2 box limit was hit (precautionary TAC 2,000 t; 5 NM move-on rule after 1 t non-target bycatch). ([source](https://www.ices.dk/sites/pub/CM%20Doccuments/2002/M/M2602.PDF))

### `AGRI-255` — pelagic_fishery_governance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT manage an industrial upwelling fishery using only an aggregate annual catch cap and open-access licensing once fishmeal reduction plant capacity exceeds sustainable yield.
- **WHEN:** Reduction-plant throughput capacity far surpasses annual biological catch, multiple ministries split fishing policy, and firms race to fill a single aggregate annual TAC before the second closed season triggers.
- **WHY:** Excess processing capital creates intense political and financial pressure to override scientific caps and triggers an Olympic race-to-fish; without enforceable firm-by-firm quotas, overharvesting strips age-class resilience right before an El Nino upwelling shutdown collapses primary productivity.
- **PROOF:** 1972 Peruvian anchoveta (Engraulis ringens) collapse: Peru held 60% of world fishmeal exports by 1964 under open access until 1968 and fragmented authority across 6 bodies (Finance, Agriculture, IMARPE, Navy, Labor, Congress), with plant capacity dwarfing catch and a 9.5M metric ton aggregate quota lacking firm-by-firm caps before the 1972 El Nino crash. ([source](https://cmast.ncsu.edu/cmast-sites/synergy/anchovy/ashanch.html))

### `AGRI-258` — biocontrol_niche_mismatch (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT release generalist toxic vertebrate predators as agricultural biocontrol unless both microhabitat/phenological overlap with the target pest and native-predator toxin resistance are verified.
- **WHEN:** The target beetle feeds high on crop stalks or emerges seasonally out of reach of a ground-dwelling amphibian whose life stages all carry potent cardiotoxic alkaloids absent from the recipient continent.
- **WHY:** Spatiotemporal and vertical niche mismatch leaves the target crop pest untouched while all life stages of the introduced amphibian carry bufadienolide alkaloids lethal to evolutionarily naive native reptiles, marsupials, and crocodiles—triggering apex-predator collapses across an uncontainable continental invasion.
- **PROOF:** 1935 Queensland introduction of Rhinella marina (Bufo marinus) to control sugarcane beetles (Dermolepida albohirtum): failed to control the beetle, spread across Australia's tropics and sub-tropics to Western Australia, and poisoned native vertebrate predators via bufadienolide alkaloids across all life stages; 8 years of subsequent immunological biocontrol R&D failed to yield a population-reduction tool (Shanmuganathan et al., 2010). ([source](https://openresearch-repository.anu.edu.au/items/415d8ab9-0fbc-4cc6-8eb5-87b3285f54c9))

### `AGRI-260` — non_target_predator_biocontrol (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT release generalist predatory snails or molluscs to control fast-breeding invasive land snails on islands or mainland corridors harboring slow-reproducing endemic gastropods.
- **WHEN:** The introduced predator exhibits broad prey preference, tracks slime trails of small native arboreal or terrestrial snails, and shows jump-dispersal or climate-driven range expansion potential.
- **WHY:** Because fast-reproducing invasive target snails outpace predation or grow too large, the carnivorous biocontrol agent switches to slow-maturing, predator-naive endemic species—causing irreversible island extinctions while continuing human-mediated jump dispersal across mainland habitats.
- **PROOF:** 1955 introduction of the carnivorous rosy wolfsnail (Euglandina rosea) to Hawaii to control giant African land snails (Lissachatina fulica) failed to suppress the target pest while driving an estimated 8 endemic Hawaiian snail species (including Achatinella) to extinction and expanding via climate and jump dispersal in North America (Mills & McKinney 2024, Sustainability). ([source](https://www.mdpi.com/2071-1050/16/5/1929))

### `AGRI-261` — avian_pest_eradication (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT launch mass eradication of seasonally omnivorous birds based on winter grain-foraging visibility while ignoring summer insectivore suppression and procurement-quota feedbacks.
- **WHEN:** Policy targets granivorous birds seen eating winter/harvest seeds while central planners simultaneously raise grain-extraction quotas in counties reporting the highest bird-kill totals.
- **WHY:** Sparrows shift to insects like locusts and rice borers during the summer growing season; wiping out the avian predator unleashes explosive herbivorous insect swarms just as planners confiscate extra grain on the false assumption that fewer birds equal larger surpluses, compounding ecological crop failure into mass famine.
- **PROOF:** 1958-1960 Chinese Four Pests campaign (Eyal Frank et al., UChicago EPIC / NBER 2025): ~2 billion sparrows were killed; resulting locust and rice-borer outbreaks plus procurement feedback accounted for ~20% of the Great Famine's crop-output drop, ~2 million deaths, and ~400,000 lost births, forcing Mao to drop sparrows for bedbugs in 1960 and import 250,000 sparrows from the Soviet Union. ([source](https://climate.uchicago.edu/news/how-the-persecution-of-sparrows-killed-2m-people/))

### `AGRI-003` — baking-chemistry (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat applesauce (pectin) as a mechanism-equivalent drop-in substitute for oil in cakes or pie crusts expecting identical crumb and tenderness.
- **WHEN:** Formulating or modifying low-fat cake or pastry recipes by replacing liquid fat with applesauce.
- **WHY:** Lipids form a hydrophobic coating around starch and glutenin/gliadin proteins to physically block hydration and gluten formation, whereas hydrophilic pectin only sequesters free water—altering hydration dynamics and failing to protect flour identically.
- **PROOF:** "Why can applesauce be used in place of oil?" stresses: 'Oil is a lipid. Lipids bind to starch... and are hydrophobic... Pectin, on the other hand, is a gelling agent, and specifically a polysaccharide... pectin competes with the flour for water' rather than shielding flour molecules. ([source](https://cooking.stackexchange.com/a/6875))

### `AGRI-006` — fats-and-oils (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT reuse home deep-frying oil beyond 3–4 uses (or 5–6 max if pristine) or without filtering and checking color/odor against fresh oil.
- **WHEN:** Filtering and reusing batch deep-frying oil across multiple cooking sessions.
- **WHY:** Sub-filterable food breakdown products and thermal degradation progressively depress the oil's smoke point until it smokes and scorches at frying temperatures while imparting off-flavors that are hard to detect without a fresh reference sample.
- **PROOF:** "Frying Oil Reuse" warns: 'even when you filter, the result is obviously not "pure" oil; the more you reuse it, the lower the smoke point gets, and eventually it will actually start to smoke at deep-fry temperatures... For home use, I'd recommend no more than 3 or 4 reuses. Check the oil... Best to compare it against a sample of the same "fresh" oil'. ([source](https://cooking.stackexchange.com/a/3016))

### `AGRI-007` — fermentation_safety (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT attempt room-temperature brine lacto-fermentation of meat using vegetable fermentation protocols.
- **WHEN:** Preserving meat in salt brine or liquid at ambient temperature outside specialized cured-sausage protocols.
- **WHY:** Unlike salted vegetables where benign Lactobacilli reliably dominate the ecological niche at room temperature, meat creates a protein-rich microenvironment in which Lactobacilli do not safely outcompete dangerous foodborne pathogens, causing spoilage and food poisoning.
- **PROOF:** Cooking StackExchange (botulism/fermentation): "Assumption 4 is false. You can't lacto ferment meat. There is only the edge case of cured sausages, and their fermentation process is very far from the lactofermentation of vegetables... Whenever you leave some food sitting out, you create a new microenvironment which gets colonized by its own ecosystem of microorganisms." ([source](https://cooking.stackexchange.com/a/121208))

### `AGRI-008` — food-safety (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave hot cooked food sitting at room temperature to "cool down" before refrigerating unless actively chilling it in an ice or cold-water bath.
- **WHEN:** Cooling freshly cooked dishes prior to cold storage in modern electric refrigerators.
- **WHY:** Modern refrigerators are engineered to handle hot loads without spoiling adjacent food; holding hot food on the counter keeps it lingering in bacterial growth temperatures, which is the leading driver of US foodborne illness.
- **PROOF:** "Is it safe to put hot food in the fridge?" cites USDA, FDA, and state health authorities (e.g., Alaska Food Safety Program): 'The food will spoil if it is not quickly cooled! The leading cause of foodborne illness in the United States is improper cooling, such as leaving cooked foods at room temperature'. ([source](https://cooking.stackexchange.com/a/29857))

### `AGRI-009` — food-safety (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT use visual patty color (brown vs. pink) to determine whether a ground beef burger has been cooked safely.
- **WHEN:** Evaluating doneness and pathogen destruction in minced/ground beef patties where surface bacteria are mixed throughout the interior.
- **WHY:** Premature browning turns ground beef brown before hitting 160°F (71°C), leaving interior pathogens alive, while meat acidity or dyes can keep fully pasteurized meat pink—decoupling color from internal temperature.
- **PROOF:** "Are rare burgers safe?" states burgers must hit 160°F (71°C) for guaranteed safety and warns: 'A variety of circumstances from acid levels in the meat to the application of dyes may cause meat to appear "pink" but be perfectly safe, ground beef may also appear to be brown, but may not be safe at all. Pink is not necessarily a good standard.' ([source](https://cooking.stackexchange.com/a/83220))

### `AGRI-011` — food-safety (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume cooking, chilling, or refreezing restores safety to meat once it has spent more than four cumulative hours in the 41–135°F (5–57°C) danger zone.
- **WHEN:** Handling meat (especially ground meat) across thawing, holding, cooking, and refreezing cycles.
- **WHY:** Time spent between 41–135°F (5–57°C) accumulates across every thaw/warm cycle rather than resetting upon refreezing; exceeding four total hours adulterates the meat permanently so neither subsequent freezing nor cooking can make it safe.
- **PROOF:** "How dangerous is it to refreeze meat that has been thawed?" quotes The Professional Chef (Culinary Institute of America): 'Foods left in the danger zone for a period longer than four hours are considered adulterated. Additionally, one should be fully aware that the four-hour period is cumulative... once the four-hour period has been exceeded, heating, cooling, or any other cooking method cannot recover foods.' ([source](https://cooking.stackexchange.com/a/1810))

### `AGRI-107` — cacio_e_pepe_cheese_emulsion (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER pour freshly boiled pasta water directly into grated Pecorino Romano cheese without letting the water cool in a separate cup or bowl for 1 to 2 minutes first.
- **WHEN:** When hydrating freshly grated Pecorino Romano with starchy pasta water to build the sludgy sauce base for traditional three-ingredient Cacio e Pepe.
- **WHY:** Excessively hot pasta water shocks the Pecorino Romano proteins into clumping into a stringy mass and drives the fat to separate out, ruining the smooth sludgy emulsion before it even hits the pasta.
- **PROOF:** Ethan Chlebowski, 'Why traditional Cacio e Pepe is so hard to perfectly execute (part 1)': demonstrates mixing reserved pasta water into grated Pecorino Romano and toasted black pepper only after cooling the water for 1 to 2 minutes, noting that if the cheese turns stringy at this stage, the water was too hot. ([source](https://www.youtube.com/watch?v=10lXPzbRoU0))

### `AGRI-114` — woody_breast_syndrome_inspection (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER buy a commercial broiler chicken breast that feels rigid, hard, or swollen under a finger press, or shows weird coloring or muscle striations instead of uniform color and pliability.
- **WHEN:** When inspecting packaged commercial broiler chicken breasts at the store before purchase to prevent unpalatable texture.
- **WHY:** Rigidity, hardness, swelling, and abnormal striations or discoloration are physical symptoms of woody breast syndrome—a muscle abnormality in fast-growing broilers that makes the cooked breast unpleasantly woody and fibrous regardless of how carefully it is cooked.
- **PROOF:** Ethan Chlebowski, '5 Mistakes Most People make when cooking Chicken Breast. (part 1)': explains woody breast syndrome in faster-growing commercial broilers and demonstrates pressing raw breasts with a finger to reject rigid, hard, swollen, or striated/discolored meat in favor of pliable, slightly soft, uniformly colored breasts. ([source](https://www.youtube.com/watch?v=R_uq216pA4Y))

### `AGRI-115` — chicken_breast_pull_temperature_control (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat pulling chicken breast at 155°F internal temperature as a standalone guarantee of juiciness while ignoring breast thickness and total cook time.
- **WHEN:** When cooking boneless, skinless chicken breast and relying on a target pull temperature like 155°F to prevent dry meat.
- **WHY:** Focusing solely on a lower internal pull temperature ignores the underlying physics of moisture loss over time; as Ethan Chlebowski's side-by-side test proved, a 155°F-pulled breast can still finish noticeably drier with 10% less retained juices than a 165°F-pulled breast if cook time and thickness are not controlled.
- **PROOF:** Ethan Chlebowski, 'Perfect Chicken Breast at home (According to Food Science) (part 1)': retracts his earlier generic 155°F pull tip after showing an experiment in which a breast pulled at 155°F turned out much drier and retained 10% less juices than a breast pulled at 165°F. ([source](https://www.youtube.com/watch?v=lAn4CXk1sQw))

### `AGRI-118` — bay_leaf_thermal_extraction (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT steep whole bay leaves in cold or room-temperature water for 10 to 15 minutes expecting aromatic extraction; always use boiling or active cooking heat.
- **WHEN:** Infusing brines, pickling liquids, stocks, or cooking water with whole dried bay leaves.
- **WHY:** Heat is required to volatilize and release the bay leaf's aromatic compounds and mild bitterness; 10 to 15 minutes in unheated plain water produces virtually plain water with no flavor transfer, whereas boiling water extracts distinct aromatic and bitter notes.
- **PROOF:** Ethan Chlebowski ("Do bay leaves actually do anything?"), demonstrating a direct side-by-side tasting of a bay leaf steeped 10–15 minutes in plain room-temperature water versus boiling water. ([source](https://www.youtube.com/watch?v=3-Iksy2CNmg))

### `AGRI-168` — winemaking_secondary_aeration (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER stir or introduce air into fermenting wine once it has been racked into secondary fermentation and bulk aging.
- **WHEN:** During secondary fermentation, aging, or bottling after the initial 3-5 day aerobic primary fermentation phase.
- **WHY:** Introducing oxygen once ethanol is present destroys volatile aromatics—leaving flat, tasteless wine—and initiates aerobic oxidation of alcohol into vinegar.
- **PROOF:** Charles (DIY Fermentation) in 'Primary vs Secondary Fermentation', contrasting aerobic stirring in days 1-3 with air-locked secondary aging where stirring in air turns wine into flat garbage or vinegar. ([source](https://www.youtube.com/watch?v=7YniweAGIgk))

### `AGRI-170` — winemaking_primary_vessel_geometry (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT run vigorous primary fermentation in a narrow-necked glass carboy instead of a wide-surface-area bucket.
- **WHEN:** During active primary fermentation (days 1-10) when yeast rapidly converts must sugars into alcohol and CO2.
- **WHY:** A carboy's constricted neck traps rising foam and blocks rapid CO2 bubble dissipation across the surface, causing pressure buildup and violent foam-over eruptions.
- **PROOF:** Quality Home Winemaking in 'Primary vs. Secondary Fermentation: Explained!', contrasting wide primary buckets that dissipate CO2 bubbles against constricted carboy necks that erupt. ([source](https://www.youtube.com/watch?v=HdMP3I9_hh4))

### `AGRI-171` — winemaking_fruit_cap_management (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave a floating fruit cap unsubmerged on top of the must without punching it down daily during primary fermentation.
- **WHEN:** Primary fermentation of fruit wines or musts containing floating solid fruit pulp or skins.
- **WHY:** Floating fruit left exposed above the liquid dries out, grows mold, and spoils the batch while failing to extract full tannins and fruit flavors into the wine.
- **PROOF:** Quality Home Winemaking in 'Primary vs. Secondary Fermentation: Explained!', warning that skipping daily cap punch-downs lets the top fruit dry out, collect mold, and spoil. ([source](https://www.youtube.com/watch?v=HdMP3I9_hh4))

### `AGRI-174` — winemaking_premature_primary_racking (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rack wine out of primary fermentation before the hydrometer reading drops close to 1.000 (nearly dry).
- **WHEN:** Determining the transfer point from primary bucket to secondary carboy during active sugar conversion.
- **WHY:** Racking too early separates the yeast from vital nutrients and biomass remaining in the primary must before most sugars are fermented, causing fermentation to stall.
- **PROOF:** Quality Home Winemaking in 'Primary vs. Secondary Fermentation: Explained!', explaining that racking before gravity approaches ~1.000 deprives yeast of must components and stalls fermentation. ([source](https://www.youtube.com/watch?v=HdMP3I9_hh4))

### `AGRI-183` — winemaking_primary_nutrient_and_oxygen (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT fill a primary fermenter to the rim without oxygen headspace, skip yeast nutrient, or omit daily stirring during the first 3-5 days.
- **WHEN:** During the aerobic bloom phase in the first 3-5 days of primary wine fermentation.
- **WHY:** Yeast require dissolved oxygen and supplemental nutrients to multiply and build biomass; sealing a brim-full bucket without stirring or nutrients starves the colony and stalls fermentation.
- **PROOF:** HowToDoneRight in 'Wine Fermentation Problems Solved', emphasizing yeast nutrient and stirring days 1-5 with adequate oxygen headspace so yeast can bloom rather than stall. ([source](https://www.youtube.com/watch?v=LpZppqIAXno))

### `AGRI-185` — winemaking_carboy_degassing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER crank a drill-mounted wine whip at full speed inside a narrow-neck secondary carboy when degassing freshly fermented wine.
- **WHEN:** When degassing post-primary wine directly inside a narrow-neck glass or plastic carboy instead of an open bucket.
- **WHY:** Rapidly agitating CO2-saturated wine beneath a tiny neck opening causes sudden gas nucleation that erupts as a pressurized wine fountain out of the carboy top, wasting batch volume and flooding the workspace.
- **PROOF:** NorthernBrewerTV ('How to Degas Wine After Primary Fermentation', part 2) warns that getting too overpowering with a drill inside a narrow-neck carboy produces a 'wine fountain coming out of the top of your carboy'. ([source](https://www.youtube.com/watch?v=w9G9zpYfMxA))

### `AGRI-187` — winemaking_degassing_endpoint (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT stop degassing after a brief stir while bubbles are still large and meringue-like; continue for 15-30 minutes with a drill whip in a bucket or up to an hour in a carboy or by hand until fine dish-soap foam appears.
- **WHEN:** When degassing wine after primary fermentation in either a 7.9-gallon bucket or a narrow-neck carboy.
- **WHY:** Stopping while heavy meringue-like bubbles remain leaves dissolved CO2 in solution, leaving a tart, tangy carbonic-acid bite that degrades both wine flavor and longevity.
- **PROOF:** NorthernBrewerTV ('How to Degas Wine After Primary Fermentation', part 1) specifies stirring 15-30 min by drill in a bucket (or ~1 hour in a carboy or by hand) until large meringuey bubbles shift to frothed-up dish-soap bubbles and carbonic acid odor clears. ([source](https://www.youtube.com/watch?v=w9G9zpYfMxA))

### `AGRI-188` — winemaking_degassing_fining (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT add fining agents to freshly fermented wine before thoroughly degassing dissolved CO2 out of solution.
- **WHEN:** When transferring wine into secondary fermentation and preparing to dose kit fining agents for clarification.
- **WHY:** Remaining dissolved CO2 interferes with the fining process and prevents suspended particulates from settling cleanly, stopping the fining agent from clearing the wine.
- **PROOF:** NorthernBrewerTV ('How to Degas Wine After Primary Fermentation', part 2) states that getting all the gas out before adding the fining agent is essential 'so the fining agent can do its job'. ([source](https://www.youtube.com/watch?v=w9G9zpYfMxA))

### `AGRI-194` — winemaking_must_sulfiting (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT pitch cultured wine yeast immediately after adding crushed Campden tablets to freshly pressed grape must; cover the bucket and wait 24 hours first.
- **WHEN:** When dosing freshly crushed and pressed grape juice in a brewing bucket with 1 crushed Campden tablet per gallon.
- **WHY:** Pitching yeast immediately skips the 24-hour covered rest window required for the Campden tablet to kill off harmful wild bacteria carried in on the grape skins.
- **PROOF:** LearnHow2 ('How to Make Wine from Grapes at Home', part 1, Steps 5-7) adds 1 crushed Campden tablet per gallon to kill bacteria on grape skins and leaves the bucket covered for 24 hours before pitching the yeast starter. ([source](https://www.youtube.com/watch?v=zglgFHAPg7E))

### `AGRI-195` — winemaking_bottling_siphoning (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT siphon finished wine into bottles with the tubing outlet held above the liquid surface.
- **WHEN:** When siphoning completely fermented wine from demijohns into cleaned, sterilized bottles.
- **WHY:** Allowing wine to splash through air from an elevated siphon tube introduces bubbles and air into the wine, which can introduce spoilage bacteria and ruin the bottled batch.
- **PROOF:** LearnHow2 ('How to Make Wine from Grapes at Home', part 1, Step 24) instructs placing the siphon tube low in the bottle below the liquid level to avoid air bubbles that introduce bacteria and spoil the wine. ([source](https://www.youtube.com/watch?v=zglgFHAPg7E))

### `AGRI-198` — hydroponic_nutrient_mixing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER mix concentrated Part A (calcium/magnesium) and Part B (sulfate/phosphate) nutrient stock solutions together before diluting them separately in the main water reservoir.
- **WHEN:** When preparing or topping off two-part hydroponic nutrient solutions in commercial or hobbyist mixing tanks.
- **WHY:** Concentrated calcium reacts immediately with sulfates or phosphates to form insoluble chemical precipitates that fall out of solution, locking up the minerals so plants cannot absorb them and starving the crop despite normal-looking input weights.
- **PROOF:** Commercial hydroponic agronomist interviewed by Farming with Neelam ("Why Do Hydroponic Plants Turn Yellow?") explaining why Tank A and Tank B stocks must always be dissolved separately in reservoir water. ([source](https://www.youtube.com/watch?v=47mfb_uL2aQ))

### `AGRI-199` — nft_dissolved_oxygen_thermal (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow hydroponic nutrient solution temperature in an NFT system to rise above 30 degrees Celsius during summer operation.
- **WHEN:** When running shallow-channel Nutrient Film Technique (NFT) systems in warm climates or summer greenhouses.
- **WHY:** Above 30°C, the water's dissolved oxygen-holding capacity drops sharply, depriving submerged roots of oxygen until the roots suffocate, die back, and cause rapid crop collapse.
- **PROOF:** Farming with Neelam ("Why Do Hydroponic Plants Turn Yellow?") documenting summer plant die-off in her personal NFT system traced to >30°C water temperature and oxygen depletion. ([source](https://www.youtube.com/watch?v=47mfb_uL2aQ))

### `AGRI-201` — hydroponic_ec_ph_coupling (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat an in-range EC reading (e.g., 1.5 EC) as proof that plants are receiving available nutrition when reservoir pH is off-target.
- **WHEN:** When diagnosing yellowing or stalling hydroponic crops whose digital EC meter still matches target conductivity.
- **WHY:** EC only measures total dissolved salts rather than individual ion availability, whereas pH governs root absorption; if pH stays high for 3 to 4 days, plants suffer nutrient lockout, turn yellow, and deteriorate even at ideal EC.
- **PROOF:** Commercial hydroponic agronomist in Farming with Neelam ("Why Do Hydroponic Plants Turn Yellow?") explaining why plants turn yellow at normal 1.5 EC if pH remains high for 3 to 4 days. ([source](https://www.youtube.com/watch?v=47mfb_uL2aQ))

### `AGRI-203` — hydroponic_nutrient_formulation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT formulate or dose hydroponic nutrients by raw bulk weight alone without verifying crop-specific inter-nutrient ratios such as calcium-to-magnesium.
- **WHEN:** When mixing custom Part A/B fertilizer batches or switching crop species in a hydroponic system.
- **WHY:** Hitting a target total weight while letting even one element sit too low or too high throws off ion competition and crop-specific calcium-magnesium balance, directly triggering nutrient deficiencies and crop failure.
- **PROOF:** Commercial hydroponic agronomist in Farming with Neelam ("Why Do Hydroponic Plants Turn Yellow?") warning beginners against dosing by weight instead of element ratio. ([source](https://www.youtube.com/watch?v=47mfb_uL2aQ))

### `AGRI-209` — multi_crop_ph_compatibility (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT blindly set a shared multi-plant reservoir to 7.0 pH or mix outlier acid-loving crops like blueberries (pH 4.5–5.0) with neutral-pH plants.
- **WHEN:** When populating a shared Tower Garden or single-reservoir hydroponic system with multiple plant species.
- **WHY:** While roughly 70% of crops tolerate ~7.0 pH, acid-loving species like blueberries require pH 4.5–5.0; forcing both onto one reservoir locks out nutrients for either the outlier or the rest of the garden, requiring outlier species to be excluded.
- **PROOF:** Humble Growth Hydroponics ("Hydroponics 101") advising growers to list every plant's target pH before planting and cut out outlier crops like blueberries (4.5–5.0 pH) from shared towers. ([source](https://www.youtube.com/watch?v=0EklopLQqyk))

### `AGRI-236` — post_pasteurization_sanitation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on Clean-In-Place (CIP) circulation alone to sanitize bolted or flat-gasketed post-pasteurization food-contact joints
- **WHEN:** Cleaning ready-to-eat dairy freezers, fillers, and flavor tanks that incorporate compressed elastomer seals or custom weld modifications
- **WHY:** CIP fluids cannot penetrate tight mechanical compression interfaces between bolted faceplates and flat gaskets or rough non-continuous in-house splash-guard welds, allowing microbial biofilm to survive inside crevices and continuously re-seed every "certified clean" post-pasteurization batch.
- **PROOF:** FDA Form 483 Observation 12 for Blue Bell Creameries Broken Arrow, OK (May 22, 2015): Freezer 1 was logged "clean" following CIP wash and sanitization on Mar 20, 2015, yet disassembling the front faceplate on Mar 22, 2015 revealed black mold-like organic residue trapped on the flat white gasket sealing the faceplate to the freezer body. ([source](https://www.fda.gov/files/about%20fda/published/Blue-Bell-Creameries--Inc.--Brenham--TX-483-Response-dated-5-22-15.pdf))

## Tier A — Empirical Failure Modes & Postmortems (86)

### `AGRI-238` — supplier_audit_blindspots (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on state inspection registries or single-facility audits as proof of oversight across a supplier's full processing footprint
- **WHEN:** Qualifying multi-site ingredient suppliers, peanut roasters, or co-manufacturers operating across multiple state jurisdictions
- **WHY:** Margin-stressed suppliers can run unregistered satellite plants completely invisible to state and federal inspection schedules while state regulators and corporate executives ignore internal whistleblower warnings until an interstate outbreak forces external intervention.
- **PROOF:** PCA 10-Year Sentencing Retrospective (Food Safety News, Sept 22, 2025; 2008–2009 outbreak): whistleblower Kenneth Kendrick reported rat infestations and water leaks at PCA's Plainview, TX facility in 2006, revealing a second unregistered PCA plant operating outside regulatory oversight until STOP Foodborne Illness routed him to FDA investigators in 2009 after 714 confirmed illnesses and 9 deaths. ([source](https://www.foodsafetynews.com/2025/09/ten-years-later-how-the-pca-sentencing-changed-food-safety-justice-or-didnt/))

### `AGRI-097` — detritivore_bed_management (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT spare dense millipede populations in greenhouse or emergent seedling beds on the assumption that detritivores only eat dead matter.
- **WHEN:** Managing high-density millipede populations in vegetable beds or enclosed greenhouse seedling trays.
- **WHY:** Although millipedes aid decomposition in compost piles, high-density populations switch to live plant tissue, stripping outer stem layers and damaging leaves and plant apices of emergent seedlings far outweighing any soil-detritus benefit.
- **PROOF:** Gardening.SE #1776 ("Are millipedes good or bad for the garden?"): practitioner synthesis noting millipedes strip outer young stem layers, leaves, and plant apices in greenhouses and vegetable patches when numbers are high. ([source](https://gardening.stackexchange.com/questions/1776/are-millipedes-good-or-bad-for-the-garden))

### `AGRI-102` — beneficial_insect_identification (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT spare shiny bright-orange, ladybug-shaped beetles on cucurbit vines under the assumption they are beneficial aphid predators.
- **WHEN:** Scouting pumpkin or cucurbit leaves where glossy orange, black-eyed hemispherical beetles coincide with leaf chewing.
- **WHY:** The red pumpkin beetle (Aulacophora foveicollis) mimics a ladybug's rounded silhouette while lacking black-spotted red elytra, so misidentifying and tolerating it as a biocontrol ally leaves an aggressive herbivorous pest free to devour foliage.
- **PROOF:** Gardening.SE #38156 ("Are these bright orange bugs with beady black eyes ladybugs?"): bright-orange beetles initially spared on pumpkin leaves for aphid control were identified as destructive red pumpkin beetles (Aulacophora foveicollis). ([source](https://gardening.stackexchange.com/questions/38156/are-these-bright-orange-bugs-with-beady-black-eyes-ladybugs))

### `AGRI-106` — ant_aphid_mutualism (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat an aphid outbreak solely on the foliage while an active ant column is tending the infested plant.
- **WHEN:** Applying organic or biological pest control to potted or garden plants with visible ant trails running to aphid colonies.
- **WHY:** Mutualistic ants actively farm aphids for honeydew and replenish colonies wiped off stems or leaves, rendering foliar-only aphid eradication futile until the ant nest itself is destroyed.
- **PROOF:** Gardening.SE #4166 ("Ants and aphids - which should I fight first"): distinct ant trails up an aphid-infested pot plant indicate ant farming, where tackling aphids first fails because ants immediately replace the lost aphids. ([source](https://gardening.stackexchange.com/questions/4166/ants-and-aphids-which-should-i-fight-first))

### `AGRI-039` — fermentation_safety (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT equate the absence of Clostridium botulinum conditions with overall safety in ambient-temperature food ferments.
- **WHEN:** Designing or evaluating non-strictly-anaerobic fermentation jars or ambient-temperature food preservation setups.
- **WHY:** C. botulinum requires strict anaerobic conditions (such as canning or immersion under oil), whereas dozens of other food-poisoning bacteria readily colonize poorly controlled aerobic or semi-anaerobic microenvironments and are harder to exclude than C. botulinum.
- **PROOF:** Cooking StackExchange (botulism/fermentation): "it looks as if you are equating the absence of botulism bacteria with food safety. This is certainly not the case! There are dozens of different kinds of bacteria which can cause food poisoning, most of which are more difficult to guard against than botulism bacteria... your fermentation can go wrong and create the wrong microorganisms, but they will not be c.b." ([source](https://cooking.stackexchange.com/a/121208))

### `AGRI-141` — soil_fertility_nutrient_budgeting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume that chopping and dropping crop residues in place preserves a closed nutrient cycle after harvesting edible crops.
- **WHEN:** Managing vegetable beds where edible roots, tubers, or fruits are harvested and removed from the garden for consumption.
- **WHY:** Although roughly 70% of a potato's dry weight is photosynthetic starch from air and water, the remaining fraction carries essential soil-mined nutrients such as calcium out of the ecosystem; without supplementing with compost or mineral-rich weed feeds (like potassium-rich dock soaks), topsoil steadily depletes.
- **PROOF:** Huw Richards ("Why I Stopped Weeding the Garden | The BEST Weed Control Tip") contrasts woodland trees—whose fallen leaves create a closed cycle—with harvested garden potatoes, noting that even when all crop residues are chopped and dropped, taking tubers to the kitchen exports soil-derived minerals like calcium. ([source](https://www.youtube.com/watch?v=_Jm9FjpWO-0))

### `AGRI-143` — farmers_market_pricing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT price your farmers market produce—especially top-selling crops—so low that customers never complain about the price.
- **WHEN:** Setting retail prices for high-quality, farm-direct vegetables and top-selling staples at a farmers market.
- **WHY:** Farmers market shoppers are not seeking grocery-chain discount pricing—they pay for superior quality, the farm-stand experience, and the grower's story; underpricing top sellers leaves substantial margin on the table for the exact same production and market labor.
- **PROOF:** Market Gardener Institute / JM Fortier ("Farmers Market 101 | Our SECRETS To Sell More At Market") states that in 20 years of markets, "if no one complains about the price it's not pricey enough," advising ceiling/premium prices on top sellers because it takes no extra labor to sell the same harvest at higher echelon pricing. ([source](https://www.youtube.com/watch?v=i5xFxalePrY))

### `AGRI-144` — farmers_market_product_positioning (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT vend only generic commodity vegetables at a multi-vendor farmers market without at least one signature specialty item.
- **WHEN:** Entering or competing in a farmers market where multiple growers already sell standard fresh local vegetables.
- **WHY:** When every stand offers the same everyday produce, shoppers have no specific anchor or reputation drawing them to your booth; lacking a standout signature item prevents word-of-mouth recall and forfeits your competitive edge over neighboring vendors.
- **PROOF:** Market Gardener Institute / JM Fortier ("Farmers Market 101 | Our SECRETS To Sell More At Market") highlights differentiating a crowded vegetable market with signature items unavailable in grocery chains—such as specialty mushrooms, world-class salad mix lasting 10 days in the fridge, fresh eggs, or heirloom tomatoes. ([source](https://www.youtube.com/watch?v=i5xFxalePrY))

### `AGRI-153` — commercial_crop_diversification_pacing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT plant a wide catalog of commercial vegetable crops all at once in your first seasons before mastering a small core.
- **WHEN:** Selecting the crop list for early seasons on a new commercial market garden.
- **WHY:** Each vegetable species has distinct seeding, spacing, pest, fertility, and harvest protocols; spreading attention across dozens of unfamiliar crops causes growers to miss critical steps, incur excessive labor and seed expenses, and harvest only a fraction of what was planted.
- **PROOF:** JM Fortier (Market Gardener Institute, "5 Common Farming Mistakes Every New Farmer Should AVOID") warns that trying to grow all crops at once is a "recipe for disaster" resulting in lots of planting, minimal harvesting, and wasted expense; he recommends mastering a few crops first and adding only 5–10 new crops per year. ([source](https://www.youtube.com/watch?v=kqkOiiy2sYU))

### `AGRI-154` — soil_fertility_program_design (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER fertilize commercial vegetable crops blindly with generic YouTube recipes or heavy compost applications alone.
- **WHEN:** Formulating pre-plant and side-dress fertility programs for commercial vegetable beds across different crops.
- **WHY:** Compost alone does not supply enough immediately available nutrients for high-volume, long-duration heavy feeders, while uncalibrated generic recipes ignore native soil type and mineral balance—producing stunted yields, nutrient lockouts, or wasted amendment spend.
- **PROOF:** JM Fortier (Market Gardener Institute, "5 Common Farming Mistakes Every New Farmer Should AVOID") cautions against copying random YouTube fertility recipes or relying solely on heavy compost, advising an agronomist-guided program that pairs compost and organic fertilizers according to soil type, crop field days, and biomass volume (heavy vs. light feeders). ([source](https://www.youtube.com/watch?v=kqkOiiy2sYU))

### `AGRI-155` — market_driven_crop_planning (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT plan farm crop production around personal growing preferences before quantifying weekly demand for each sales channel.
- **WHEN:** Drafting annual crop plans, succession planting dates, and bed allocations for a commercial market farm.
- **WHY:** Growing crops simply because you enjoy cultivating them without mapped weekly buyer commitments across markets, CSAs, restaurants, and grocers produces unsellable harvest gluts on low-demand items and shortages on reliable revenue crops.
- **PROOF:** JM Fortier (Market Gardener Institute, "5 Common Farming Mistakes Every New Farmer Should AVOID") stresses planning backward from exact weekly channel targets—such as 25 bunches of carrots for farmers market + 50 for CSA + 10 for a restaurant = 75 bunches/week—before building the crop plan and planting schedule. ([source](https://www.youtube.com/watch?v=kqkOiiy2sYU))

### `AGRI-158` — mobile_poultry_pasture_rotation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER leave a mobile laying house parked in one spot inside a netted paddock longer than 2 days or keep the perimeter net static past 4 days.
- **WHEN:** Managing large flocks of unvaccinated, unmedicated laying hens (e.g., 1,000 layers) on pasture inside portable electric netting.
- **WHY:** Leaving the mobile coop or perimeter oval stationary beyond the 2-day house move and 4-day whole-circle move concentrates manure, triggers fly breeding and foul odor, and undermines pasture sanitation that replaces wormers and pharmaceuticals.
- **PROOF:** Joel Salatin (Polyface Farms) in 'Why Small Farmers Are Disappearing' (American Thought Leaders) describing their 1,000-layer Millennium Feathernet rotation yielding zero smell and no flies without medication. ([source](https://www.youtube.com/watch?v=kruxrHuQcGE))

### `AGRI-159` — poultry_functional_genetics_selection (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT select farm-hatched poultry breeding stock based on feather color, body size, or cosmetic traits instead of longevity and health.
- **WHEN:** Breeding and hatching replacement laying hens on-farm over multiple years to sustain an unmedicated pasture flock.
- **WHY:** Selecting breeders by visual appearance or size rather than whether older birds remain healthy and actively laying weeds out disease resistance and durability, trapping the flock in dependence on medications and outside stock.
- **PROOF:** Joel Salatin (Polyface Farms) in 'Why Small Farmers Are Disappearing' (American Thought Leaders) detailing 12 years of hatching their own layers using 'functional genetics' focused strictly on age, health, and productivity. ([source](https://www.youtube.com/watch?v=kruxrHuQcGE))

### `AGRI-161` — mobile_poultry_housing_fabrication (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT build mobile pasture poultry shelters using hoop-house designs that place structural cross-bracing down at ground level.
- **WHEN:** Designing or fabricating tractor-towed portable roosting houses that are moved across pasture every 2 days with 1,000+ birds.
- **WHY:** Hoop houses lack upper structural rigidity and force bracing down onto the floor plane, creating low bars that snag or run over chickens during tractor moves and create constant trip hazards for workers inside the house; overhead framing on pipe skids eliminates both hazards.
- **PROOF:** Joel Salatin (Polyface Farms) in 'Why Small Farmers Are Disappearing' (American Thought Leaders) explaining why they replaced hoop houses with overhead-braced pipe-skid shelters designed by Daniel Salatin. ([source](https://www.youtube.com/watch?v=kruxrHuQcGE))

### `AGRI-165` — degraded_land_startup_financing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT borrow money to finance silos and conventional cropping to pay the mortgage during the first decade on cheap, degraded farmland.
- **WHEN:** Purchasing an inexpensive, worn-out, gullied farmstead and transitioning it toward regenerative/compost-based production.
- **WHY:** Degraded soil cannot generate immediate cash flow to service heavy debt on silos and crop inputs; relying on borrowed capital forces destructive short-term extraction, whereas off-farm income pays the mortgage and buys the multi-year runway needed for ecological recovery.
- **PROOF:** Joel Salatin (Polyface Farms) in 'Why Small Farmers Are Disappearing' (American Thought Leaders) explaining how his parents worked off-farm accounting and teaching jobs to pay the mortgage during a decade of experimentation on a worn-out rock pile. ([source](https://www.youtube.com/watch?v=kruxrHuQcGE))

### `AGRI-166` — gullied_land_conventional_rehabilitation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER follow conventional adviser prescriptions to plow, apply chemical fertilizer, plant corn, and graze woodlots on worn-out, gullied slopes.
- **WHEN:** Rehabilitating cheap, heavily eroded, rocky hill land after taking advice from standard public or private agricultural consultants.
- **WHY:** Tilling, row-cropping corn, relying on synthetic fertilizers, and turning livestock into woodlots on already gullied, worn-out ground accelerates erosion and capital burn instead of rebuilding organic matter through compost and managed pasture.
- **PROOF:** Joel Salatin (Polyface Farms) in 'Why Small Farmers Are Disappearing' (American Thought Leaders) recounting how public and private advisers urged chemical fertilizer, plowing, corn, and woodlot grazing on their gullied rock-pile farm in 1961, which his father rejected. ([source](https://www.youtube.com/watch?v=kruxrHuQcGE))

### `AGRI-205` — nft_system_crop_compatibility (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT plant tall fruiting crops inside an indoor vertical NFT system; use DWC or an outdoor net house instead.
- **WHEN:** When selecting crops for indoor vertical Nutrient Film Technique channels versus Deep Water Culture or net houses.
- **WHY:** Vertical NFT racks lack the vertical canopy height, root volume, and temperature conditions required for fruiting crops, causing plants to outgrow the rack and fail to fruit properly compared to shallow-rooted leafy greens and herbs.
- **PROOF:** Commercial hydroponic agronomist in Farming with Neelam ("Why Do Hydroponic Plants Turn Yellow?") explaining why the commercial farm restricts vertical NFT to leafy greens/herbs and moves fruiting crops to DWC or net houses. ([source](https://www.youtube.com/watch?v=47mfb_uL2aQ))

### `AGRI-211` — hydroponic_reservoir_sizing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT continue running a reservoir whose water volume drops by more than 20% per day without upsizing the tank or reducing plant count.
- **WHEN:** When mature or rapidly transpiring hydroponic crops draw down the nutrient reservoir daily.
- **WHY:** Losing over 20% of reservoir water in a single day rapidly concentrates leftover salts around the roots, causing EC spikes, burnt leaf tips, and pH instability between top-offs.
- **PROOF:** Everything Hydroponics ("Hydroponic Troubleshooting") setting the >20% daily reservoir level drop threshold for upsizing the tank or thinning plants to prevent salt buildup and tip burn. ([source](https://www.youtube.com/watch?v=H0KBoAK4Fdo))

### `AGRI-226` — cea_hybrid_labor_paradox (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER model indoor farm labor as an automated lights-out factory cost curve without budgeting for dual-tier agricultural and engineering payrolls.
- **WHEN:** Underwriting vertical farm unit economics on the thesis that robotics and light recipes eliminate traditional agricultural labor.
- **WHY:** Biological facilities require both manual seeding/harvest/pack labor and expensive automation engineers, plant pathologists, and food-safety staff. Any pathogen outbreak or automated transplanter glitch wipes out full crop batches and destroys labor-to-yield economics.
- **PROOF:** AeroFarms ($300M+ raised) and Bowery Farming (~$700M raised, Chapter 7 Nov 2024) suffered persistent hybrid labor overhead and biological contamination events (mildew, Phytophthora) that crushed labor-to-yield ratios. ([source](https://foodlore.blog/why-vertical-farms-go-bankrupt/))

### `AGRI-227` — cpg_distributor_net_deductions (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat UNFI or KeHE gross purchase orders as cash-collectible revenue without reserving 25% to 45% for off-invoice distributor deductions.
- **WHEN:** Scaling an emerging food or beverage CPG brand through national natural/specialty distributors operating on net-of-deduction remittance terms.
- **WHY:** Distributors unilaterally deduct cash discounts, portal BI fees, spoilage allowances, slotting, free fills, and operational chargebacks before wiring payment. Booking cash receipts as revenue hides structural margin bleed until liquidity collapses.
- **PROOF:** CPG postmortems document UNFI/KeHE deductions averaging 25%-35% of gross sales and spiking to 40%-45% during launches, alongside UNFI's 2% cash discount, 1%-3% spoilage allowances, and 60-day initial launch PO payment holds. ([source](https://www.confidotech.com/blogs/manage-deductions-and-disputes-for-unfi))

### `AGRI-228` — mcb_bridge_buying_drain (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER run open-ended distributor promotions or Manufacturer Chargebacks without capping promo windows and auditing MCBs against retail POS scan data.
- **WHEN:** Executing temporary price reductions (TPRs) or distributor off-invoice promos through UNFI or KeHE billed back as Manufacturer Chargebacks.
- **WHY:** Distributors forward-buy ("bridge-buy") heavy stock right before promo end dates and charge back the full warehouse volume even after retail prices reset, while KeHE adds an 8% processing fee on top of total MCB dollars.
- **PROOF:** KeHE bills MCBs bi-weekly with an 8% administrative processing fee ($65 minimum per DC) and ~2% Connect BI fee, while UNFI/KeHE bridge-buying inflates MCB claims beyond actual retail scan-through. ([source](https://www.confidotech.com/resources/launching-into-kehe-deductions-and-cash-application))

### `AGRI-229` — free_fill_chargeback_squeeze (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT budget retail free-fill authorizations at raw manufacturing COGS when launching new SKUs across UNFI or KeHE distribution centers.
- **WHEN:** Authorizing free-fill cases (typically one free case per SKU per DC) to secure new retail or warehouse authorizations during chain rollouts.
- **WHY:** Distributors often process free-fill cases through standard inventory systems and convert them into MCB chargebacks at wholesale list value rather than zero-dollar samples, starving cash flow right when initial PO payments are held.
- **PROOF:** CPG launch breakdowns report UNFI per-SKU per-DC setup fees of $500-$1,000+ paired with 60-day launch PO holds and free fills billed back downstream as MCB deductions against early invoices. ([source](https://grocerynerd.substack.com/p/grocery-update20-retailer-and-wholesaler))

### `AGRI-231` — cpg_promo_stacking_margin_floor (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER commit to overlapping retailer ads, distributor MCBs, and cash discounts without modeling net unit contribution at worst-case promo depth.
- **WHEN:** Negotiating annual promotional calendars with grocery category managers and UNFI/KeHE teams to defend retail velocity thresholds.
- **WHY:** Stacking 15%-25% temporary price reductions atop 20%-25% distributor margins, cash discounts, spoilage allowances, and 8% MCB admin fees turns incremental "high-velocity" promotional units cash-negative while distorting P&L visibility.
- **PROOF:** CPG gross-to-net audits show baseline deductions (2% cash discount, 2% BI fee, 1%-3% spoilage) plus stacked promos and KeHE's 8% MCB fee consume 25%-45% of gross revenue, distorting reported P&L margins. ([source](https://stellifyaccountingservices.com/blog/retailer-deductions-chargebacks/))

### `AGRI-246` — classical_biocontrol_ecology (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT release an exotic toxic generalist predator for crop biocontrol without verifying microhabitat overlap and non-target predator susceptibility
- **WHEN:** Evaluating imported vertebrate predators to suppress native insect pests in open agricultural ecosystems
- **WHY:** If the pest inhabits upper crop stalks while the predator forages on the ground, pest suppression fails completely; meanwhile the toxic invader poisons naive native apex predators and consumes beneficial insectivores, degrading ecosystem resilience and worsening secondary pest damage.
- **PROOF:** Australian Cane Toad Biocontrol Postmortem (1935 Queensland introduction; ResearchGate analysis): imported from Hawaii to suppress native grey-backed cane beetles (Dermolepida albohirtum), ground-dwelling Rhinella marina could not reach beetles feeding high on sugar cane stalks while rapidly multiplying across Australia, poisoning native quolls, goannas, and snakes and eating beneficial predators of other crop pests. ([source](https://www.researchgate.net/publication/344503827_A_famous_failure_Why_were_cane_toads_an_ineffective_biocontrol_in_Australia))

### `AGRI-248` — ruminant_internal_medicine (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT declare grain-overloaded cattle cured when appetite returns at day 3–4 or omit parenteral thiamine and bacterial rumenitis prophylaxis
- **WHEN:** Feedlot or dairy cattle recovering from transient ruminal pH <=5.0 acidosis or abrupt transition onto finely ground corn/barley/wheat rations
- **WHY:** Acidic chemical rumenitis destroys the mucosal barrier and enriches thiaminase-producing bacteria, so cattle that survive the initial shock often suffer delayed thiamine-deficiency polioencephalomalacia, fatal fungal rumen wall invasion at days 3–5, or portal Fusobacterium translocation producing lethal liver abscesses weeks later.
- **PROOF:** Constable (Merck Veterinary Manual 2022/2026) reports that unadapted cattle can die from 10 kg of ground grain, notes ruminal thiaminase overproduction requires 5–10 mg/kg IM/IV thiamine q3h, and warns of fatal mycotic rumenitis relapse in 3–5 days; Bowen (OSU Small Ruminant Team, 2021) documents delayed Fusobacterium necrophorum hepatic abscesses and chronic laminitis weeks to months later. ([source](https://www.merckvetmanual.com/digestive-system/diseases-of-the-ruminant-forestomach/grain-overload-in-ruminants))

### `AGRI-029` — cookware-maintenance (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT dry-heat a non-stick pan without adding a small amount of oil first.
- **WHEN:** Preheating PTFE/non-stick coated pans prior to cooking.
- **WHY:** Dry preheating subjects the polymer coating to rapid thermal stress without a heat-conducting oil film, shortening the usable lifespan of the non-stick surface.
- **PROOF:** "Do you heat the pan first, then add oil? Or put the oil in and heat up with the pan?" specifies: 'if it's a non-stick pan you do add a little oil to the pan first before heating. Most manufacturers usually recommend this to extend the life of the non-stick coating.' ([source](https://cooking.stackexchange.com/a/2723))

### `AGRI-032` — culinary-technique (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT add olive oil to boiling pasta water—either for flavor or to stop cold pasta salad from sticking.
- **WHEN:** Boiling spaghetti or preparing chilled pasta for cold pasta salad.
- **WHY:** Boiling water wastes expensive extra-virgin olive oil and strips its raw aromatic fruit nuances without removing the free surface starch that causes cold pasta to clump; only cold running water rinses off that starch.
- **PROOF:** "When you cook spaghetti, do you add olive oil to the boiling water?" explains: 'we don't add oil to the boiling water. I'm not aware of any good reason to waste extra-virgin olive oil that way! Some oil is always added at the end... raw, so that it retains its fruit nuances and texture. If you are doing cold pasta salad and want to avoid sticky pasta, adding oil in advance won't help. You have instead to wash pasta under cold water to wash the starch away'. ([source](https://cooking.stackexchange.com/a/3987))

### `AGRI-051` — thermal-cooking (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT add oil to a cold uncoated (regular) pan and heat them together before pan-frying.
- **WHEN:** Preheating uncoated metal cookware (stainless steel, cast iron, carbon steel) before adding food.
- **WHY:** Prolonged empty heating degrades and burns fats faster, and impatient cooks drop cold food into under-heated oil, causing proteins to bond to the bare metal into a sticky mess instead of gliding over hot, low-viscosity oil.
- **PROOF:** "Do you heat the pan first, then add oil? Or put the oil in and heat up with the pan?" notes for regular pans: 'heat them dry until you can feel the heat radiating from the surface... Add your oil at this point. You'll actually need to use less oil because the same amount will spread across a greater surface area due to its decreased viscosity as it heats... the longer fats heat without anything else in the pan, the quicker they'll break down and burn.' ([source](https://cooking.stackexchange.com/a/2723))

### `AGRI-052` — thermal-food-safety (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT place large quantities of hot cooked food into a refrigerator inside a single deep container.
- **WHEN:** Refrigerating bulk pots, stews, or large-volume hot batches directly after cooking.
- **WHY:** A large, deep thermal mass has a low surface-area-to-volume ratio, trapping core heat in the bacterial proliferation zone long after the exterior cools; dividing into shallow containers is required for rapid heat transfer.
- **PROOF:** "Is it safe to put hot food in the fridge?" quotes the Florida Department of Health: 'Hot food can be placed directly in the refrigerator if you divide large quantities into small, shallow containers.' ([source](https://cooking.stackexchange.com/a/29857))

### `AGRI-054` — potato_solanine_toxicity (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER cook or eat potato sprouts, eyes, or green-tinted potato flesh, even after peeling away the outer skin.
- **WHEN:** When storing or preparing potatoes that have developed shoots/sprouts or green pigmentation under the skin.
- **WHY:** Potatoes naturally produce the toxin solanine, which concentrates to dangerous poisoning levels inside sprouts, eyes, and green-tinted flesh rather than just the outer peel.
- **PROOF:** New York Times health guide solanine poisoning guidance cited in cooking.SE #1260 (distinguishing safe non-green de-sprouted flesh from toxic green parts and shoots). ([source](https://cooking.stackexchange.com/questions/1260/is-it-safe-to-eat-potatoes-that-have-sprouted))

### `AGRI-055` — hot_food_refrigeration_cooling (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave cooked hot food sitting at room temperature to cool down before refrigerating, and DO NOT chill large batches in a single deep container.
- **WHEN:** Immediately after cooking perishable hot dishes, especially large batch volumes when an ice or cold water bath is not used.
- **WHY:** Leaving cooked food at room temperature delays cooling through the bacterial growth range, and improper cooling is cited as the leading cause of foodborne illness in the United States; large volumes must be split into small, shallow containers or ice-bathed to cool rapidly.
- **PROOF:** Alaska Food Safety and Sanitation Program Myth #10 ("improper cooling, such as leaving cooked foods at room temperature") and Florida Department of Health shallow-container guidance via USDA/FDA. ([source](https://cooking.stackexchange.com/questions/8919/is-it-safe-to-put-hot-food-in-the-fridge))

### `AGRI-057` — freezer_temperature_rating_limits (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume frozen food remains safe indefinitely in a one-star (-6°C) compartment or a defrost freezer whose air swings over 3°C (5°F) above -18°C.
- **WHEN:** When storing frozen proteins or prepared foods long-term in sub-three-star freezers (> -18°C / 0°F) or aggressive auto-defrost units.
- **WHY:** Indefinite frozen safety only holds when food stays closely at or below 0°F (-18°C) within 3°C (5°F); higher one-star temperatures (-6°C) or defrost cycles that warm product surfaces sharply reduce safe storage life.
- **PROOF:** Freezer star-rating and defrost-cycle temperature-tolerance bounds in cooking.SE #21068 food preservation reference. ([source](https://cooking.stackexchange.com/questions/21068/how-long-can-i-store-a-food-in-the-pantry-refrigerator-or-freezer))

### `AGRI-058` — cumulative_danger_zone_adulteration (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER reset the four-hour food-safety clock when thawing, refreezing, or reheating meat that has previously entered the temperature danger zone.
- **WHEN:** Across multiple thaw-refreeze, transit, prep, or holding cycles whenever meat enters 41–135°F (5–57°C).
- **WHY:** The four-hour limit in the 41–135°F (5–57°C) danger zone is strictly cumulative across every temperature excursion; once four total hours are exceeded, the food is adulterated and cannot be recovered by subsequent freezing, cooling, or cooking.
- **PROOF:** The Professional Chef (Culinary Institute of America) cumulative four-hour adulteration rule quoted in cooking.SE #1363. ([source](https://cooking.stackexchange.com/questions/1363/how-dangerous-is-it-to-refreeze-meat-that-has-been-thawed))

### `AGRI-060` — deep_fry_oil_smoke_point_degradation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT continue reusing deep-frying oil beyond 5–6 batches or after darkening/off-odors appear, even if you filter out all visible solids.
- **WHEN:** When filtering, storing, and reheating used cooking oil for repeated home deep-frying cycles.
- **WHY:** Mechanical filtering cannot remove dissolved or microscopic food impurities and thermal breakdown products, which progressively lower the oil's smoke point with each reuse until it begins smoking at standard deep-frying temperatures and imparts off-flavors.
- **PROOF:** Practitioner smoke-point degradation analysis and 3–4 (max 5–6) reuse limit in cooking.SE #3014. ([source](https://cooking.stackexchange.com/questions/3014/frying-oil-reuse))

### `AGRI-061` — perpetual_soup_thermal_cooling_lag (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT run a daily "never-ending" soup pot by topping up, reheating, and chilling the entire bulk pot overnight in a refrigerator.
- **WHEN:** When storing and reusing large volumes of cooked soup across multiple days in a standard domestic refrigerator.
- **WHY:** A large pot of hot soup has high thermal mass and cools slowly in a refrigerator, taking several hours per cycle to drop below 40°F (4°C); daily reheat-and-chill cycles repeatedly push the entire batch through the bacterial danger zone.
- **PROOF:** Bulk pot thermal cooling-time analysis for perpetual soup in cooking.SE #20978. ([source](https://cooking.stackexchange.com/questions/20978/never-ending-soup-is-it-actually-safe))

### `AGRI-063` — frozen_roast_thermal_gradient (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT dry-roast large cuts of frozen meat or whole poultry without thawing first.
- **WHEN:** When cooking thick frozen roasts or whole birds (such as turkey requiring a 180°F internal temperature) using dry-heat roasting rather than braising or slow-cooking.
- **WHY:** Because thermal conduction from the surface to a frozen core takes drastically longer, the exterior meat stays at high roasting heat long past doneness and becomes severely overcooked and tough before the center reaches 180°F.
- **PROOF:** Whole-turkey 180°F internal-vs-exterior thermal lag failure reported in cooking.SE #18191. ([source](https://cooking.stackexchange.com/questions/18191/is-it-bad-to-cook-frozen-meat-without-thawing-it))

### `AGRI-064` — industrial_smoked_bacon_curing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT eat standard supermarket-packaged smoked bacon raw without cooking, even when its appearance and flavor resemble cured charcuterie.
- **WHEN:** When preparing commercial packet smoked bacon that lacks explicit ready-to-eat curing certification.
- **WHY:** Unlike traditionally dry-cured meats such as Parma ham or Schwarzwälder Schinken that undergo validated preservation for raw consumption, modern commercial smoked bacon is processed rapidly and is neither cured nor tested to be safe without cooking.
- **PROOF:** Comparison of rapid commercial packet bacon processing vs. validated Parma ham/Schwarzwälder Schinken curing in cooking.SE #13958. ([source](https://cooking.stackexchange.com/questions/13958/is-it-safe-to-eat-smoked-bacon-without-grilling))

### `AGRI-065` — egg_cuticle_bloom_washing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT wash fresh homestead or unwashed chicken eggs before placing them into sealed refrigerated long-term storage.
- **WHEN:** When preserving freshly laid eggs in a sealed container at 35–40°F for multi-month storage.
- **WHY:** Washing strips the egg shell's natural protective "bloom" sealing layer, eliminating the physical barrier that blocks air permeation and airborne bacterial entry, whereas unwashed eggs preserve edibility for up to 7 months (despite runny whites).
- **PROOF:** Mother Earth News 7-month egg storage experiment and 140-day/multi-month practitioner replication in cooking.SE #7663. ([source](https://cooking.stackexchange.com/questions/7663/how-long-can-i-keep-eggs-in-the-refrigerator))

### `AGRI-066` — fridge_door_spoilage_zone (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT store milk, eggs, or other spoilage-sensitive foods in refrigerator door shelves.
- **WHEN:** When storing milk, eggs, or highly perishable items in a home refrigerator subject to regular door-opening cycles.
- **WHY:** Refrigerator door compartments experience severe thermal fluctuations and routinely spike up to 59°F (15°C) during normal use, pushing milk and eggs into the microbial danger zone above 40°F (4.4°C) and sharply reducing shelf life.
- **PROOF:** Cooking.SE +33 answer on refrigerator temperature zones documenting door shelf temperature spikes up to 59°F (15°C) that significantly decrease milk and egg shelf life. ([source](https://cooking.stackexchange.com/questions/4529/what-temperatures-should-i-keep-my-refrigerator-and-freezer-set-at))

### `AGRI-067` — cold_storage_airflow_blockage (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT jam-pack a refrigerator or freezer so tightly that air cannot circulate around stored items.
- **WHEN:** When loading a refrigerator or freezer full to stabilize internal temperature against door-opening thermal loss.
- **WHY:** While thermal mass in a full compartment dampens temperature swings, packing items without airflow gaps blocks air circulation around stored goods, hampering cooling efficiency.
- **PROOF:** Cooking.SE +33 answer on refrigerator and freezer thermal mass vs. airflow circulation efficiency. ([source](https://cooking.stackexchange.com/questions/4529/what-temperatures-should-i-keep-my-refrigerator-and-freezer-set-at))

### `AGRI-068` — fridge_thermal_stratification_frost (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT place frost-sensitive produce or liquids against the back wall or bottom shelf of a refrigerator set near 35°F (1.6°C).
- **WHEN:** When operating a refrigerator close to freezing (32°F–35°F / 0°C–1.6°C) with items damaged by ice crystal formation.
- **WHY:** Internal refrigerator temperatures vary sharply by zone: the back wall is coldest due to direct proximity to the cooling element and the bottom is coldest because warm air rises, creating localized freezing pockets that frost adjacent items.
- **PROOF:** Cooking.SE +33 answer explaining internal refrigerator stratification (cooling element at the back, warm air rising leaving the bottom coldest) causing localized frost formation. ([source](https://cooking.stackexchange.com/questions/4529/what-temperatures-should-i-keep-my-refrigerator-and-freezer-set-at))

### `AGRI-069` — fridge_thermostat_danger_zone (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT set a refrigerator thermostat to 40°F (4.4°C) when storing milk, raw meat, or high-risk perishables.
- **WHEN:** When calibrating refrigerator storage temperature for raw meat, dairy, and other temperature-sensitive foods.
- **WHY:** Normal door-opening usage causes significant temperature variance inside the cabinet; setting the baseline at 40°F (4.4°C) hugs the upper food-safety threshold and risks frequent excursions into the bacterial danger zone.
- **PROOF:** Cooking.SE +33 answer contrasting the 35°F (1.6°C) ideal setpoint against hugging the 40°F (4.4°C) danger zone under normal usage variance. ([source](https://cooking.stackexchange.com/questions/4529/what-temperatures-should-i-keep-my-refrigerator-and-freezer-set-at))

### `AGRI-070` — risotto_surface_starch_loss (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT wash or rinse rice grains prior to cooking when preparing risotto or starch-thickened creamy rice dishes.
- **WHEN:** When cooking risotto or similar rice preparations that depend on released starch to emulsify and thicken the sauce.
- **WHY:** Washing strips loose surface starch off the rice grains; in risotto, that external starch is the primary thickening agent that builds the dish's creamy texture, so pre-rinsing removes the source of creaminess.
- **PROOF:** Cooking.SE +38 answer on rice washing noting that risotto depends on unwashed surface starch for its creaminess. ([source](https://cooking.stackexchange.com/questions/73475/why-should-or-shouldnt-we-wash-rice-before-cooking))

### `AGRI-071` — fried_rice_surface_starch_clumping (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER cook unwashed white rice when preparing Chinese fried rice or dishes requiring distinct, non-clumping grains.
- **WHEN:** When cooking white rice intended for Chinese fried rice or any dish requiring separated, individual grain texture.
- **WHY:** Milled white rice carries substantial loose surface starch; without pre-cooking rinsing, that excess starch hydrates into a thickish paste during cooking and glues the rice grains together instead of keeping them distinct.
- **PROOF:** Cooking.SE +38 answer explaining that unwashed white rice forms a thickish paste from loose surface starch, preventing distinct grains in Chinese fried rice. ([source](https://cooking.stackexchange.com/questions/73475/why-should-or-shouldnt-we-wash-rice-before-cooking))

### `AGRI-072` — fortified_rice_nutrient_washout (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT wash fortified white rice before cooking when retaining its added vitamins and minerals matters.
- **WHEN:** When preparing commercially fortified white rice in contexts where added micronutrient content must be preserved.
- **WHY:** Fortification minerals and vitamins are applied during processing such that rinsing the grains prior to cooking strips and washes away the added nutrients before the rice is cooked.
- **PROOF:** Cooking.SE +38 answer on rice fortification stating that washing fortified rice removes added nutrients. ([source](https://cooking.stackexchange.com/questions/73475/why-should-or-shouldnt-we-wash-rice-before-cooking))

### `AGRI-094` — greenhouse_whitefly_control (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on a single soap-solution spray or water rinse to eliminate Greenhouse Whitefly (Trialeurodes vaporariorum) on herbs.
- **WHEN:** Treating herb, tomato, or cucurbit foliage showing clouds of 1–2 mm white flies and leaf-underside eggs.
- **WHY:** Spraying disturbs flying adults into dispersing temporarily while soap suppression lasts only about one day, leaving immobile scale larvae attached to leaf undersides to repopulate, drain sap, and vector plant viruses.
- **PROOF:** Gardening.SE #761 ("How do I get rid of white flies on my basil?"): practitioner trial on basil and Potentilla seedlings confirmed soap sprays suppressed Trialeurodes vaporariorum for only ~1 day before infestations returned from underside scale larvae. ([source](https://gardening.stackexchange.com/questions/761/how-do-i-get-rid-of-white-flies-on-my-basil))

### `AGRI-095` — aquatic_larvicide_application (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT pour cooking vegetable oil into fountains or bird baths as a DIY surface barrier against mosquito larvae.
- **WHEN:** Controlling floating mosquito larvae in stagnant ornamental fountains, ponds, or bird baths without chemical pesticides.
- **WHY:** Unlike horticultural spray oil or mineral oil that spreads into a microscopically thin anoxic sheen, vegetable oil beads up on the water surface—leaving open air for larval breathing tubes—and turns rancid.
- **PROOF:** Gardening.SE #1039 ("How do I keep mosquitos out of my fountain?"): user application of vegetable oil beaded up on the surface, fouled the water cosmetically and went rancid, whereas mineral/horticultural oils or Bti dunks target surface-breathing larvae cleanly. ([source](https://gardening.stackexchange.com/questions/1039/how-do-i-keep-mosquitos-out-of-my-fountain))

### `AGRI-096` — nocturnal_seedling_diagnostics (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT stop nocturnal seedling-predator inspections at 9–10 PM or attribute stem chewing solely to visible slugs.
- **WHEN:** Diagnosing mass overnight loss of young vegetable seedlings in densely planted, mulched, or damp garden beds.
- **WHY:** Millipedes hide just beneath the soil surface by day and emerge later at night (around 12:30 AM) than early-evening slug sweeps; removing only slugs leaves garden debris and damp breeding pockets intact for subterranean millipedes to chew seedlings to the ground.
- **PROOF:** Gardening.SE #1750 ("How do I deal with millipedes eating my vegetable seedlings?"): 9–10 PM patrols caught only 1–2 slugs while 100+ seedlings were chewed to the ground, and a 12:30 AM inspection caught ~10 millipedes actively feeding. ([source](https://gardening.stackexchange.com/questions/1750/how-do-i-deal-with-millipedes-eating-my-vegetable-seedlings))

### `AGRI-098` — wildlife_crop_deterrence (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER deploy talk-radio deterrents in sweet corn more than 1–2 weeks before harvest, and NEVER substitute music stations or crushed garlic.
- **WHEN:** Protecting ripening sweet corn patches from nocturnal raccoons without installing physical exclusion fencing.
- **WHY:** Raccoons ignore crushed garlic (which deters rabbits) and music broadcasts immediately, and although all-night talk radio mimics human presence temporarily, intelligent raccoons habituate within ~2 weeks once they realize no humans are present and resume bending stalks to strip cobs.
- **PROOF:** Gardening.SE #3122 ("How do I prevent raccoons from eating my corn?"): crushed garlic failed to save a single corn cob from stalk-bending raccoons, and practitioner timing rules restrict all-night talk radio to the final 1–2 weeks pre-harvest. ([source](https://gardening.stackexchange.com/questions/3122/how-do-i-prevent-raccoons-from-eating-my-corn))

### `AGRI-099` — tomato_irrigation_physiology (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT flood drought-stressed tomatoes with heavy water surges or apply high fertilizer once fruits begin ripening.
- **WHEN:** Managing sun-exposed, maturing tomato vines after dry spells or during sharp day-night temperature swings.
- **WHY:** Sudden water uptake or late-season fertilization forces rapid internal expansion of ripening fruit faster than the skin can stretch, splitting the epidermis into open wounds that admit mold spores and trigger on-vine rot.
- **PROOF:** Gardening.SE #20535 ("Why are my tomatoes cracking and what can I do?"): heavy rescue watering ("watering the hell out of them") on sun-baked Zone 7 tomatoes still produced pre-ripening skin cracks followed by mold entry and vine rot. ([source](https://gardening.stackexchange.com/questions/20535/why-are-my-tomatoes-cracking-and-what-can-i-do))

### `AGRI-103` — orchard_borer_management (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT ignore 2–3 cm black-and-white beetles on stone-fruit branches merely because the canopy shows no immediate visible damage.
- **WHEN:** Inspecting apricot or other stone-fruit trees in arid Mediterranean or Middle Eastern orchards during egg-laying season.
- **WHY:** Capnodis tenebrionis (Peach Flatheaded Rootborer) adults strip cortex, leafstalks, and fruit buds while larvae bore through roots to kill saplings and cause mass defoliation; failing to irrigate during oviposition preserves eggs in dry soil.
- **PROOF:** Gardening.SE #1132 ("Is this beetle on my apricot tree a pest?"): 2–3 cm black-and-white beetles on an asymptomatic Mediterranean apricot tree were identified as Capnodis tenebrionis, a destructive stone-fruit rootborer whose eggs are destroyed by oviposition-period irrigation. ([source](https://gardening.stackexchange.com/questions/1132/is-this-beetle-on-my-apricot-tree-a-pest))

### `AGRI-104` — urban_garden_pest_attribution (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT attribute overnight defoliation of non-fruiting herbs to rats solely from nearby droppings without nocturnal verification.
- **WHEN:** Investigating stripped leaves and buds on balcony ornamentals or herbs (e.g., Holy Basil, Money Plant) visited by multiple urban species.
- **WHY:** Rats rarely consume non-fruiting foliage unless starved and typically visit balconies for pet food, birdseed, or food scraps, causing misguided controls against rats while squirrels or pigeons actually strip the leaves.
- **PROOF:** Gardening.SE #27092 ("Keeping rats from eating my plants"): practitioner dissection showed rat droppings near stripped Holy Basil and Money Plant likely reflected food-scrap foraging while squirrels or pigeons were probable foliage culprits requiring night watch confirmation. ([source](https://gardening.stackexchange.com/questions/27092/keeping-rats-from-eating-my-plants))

### `AGRI-105` — livestock_browse_exclusion (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT expect unlimited free-choice hay to prevent free-ranging goats from devouring ornamental shrubs and flowering garden plants.
- **WHEN:** Allowing domestic goats out of their pen into yards containing flowering perennials, shrubs, or young trees.
- **WHY:** Unlike grazing sheep or cattle, goats are evolutionary browsers (closer to deer) that seek dietary variety and preferentially target woody shoots, stems, and flowers over grass hay regardless of caloric fullness.
- **PROOF:** Gardening.SE #4757 ("Keeping goats from eating my plants"): goats supplied with unlimited free-choice hay in their pen still heavily targeted yard flowering plants because browsers preferentially select woody shoots and stems over hay. ([source](https://gardening.stackexchange.com/questions/4757/keeping-goats-from-eating-my-plants))

### `AGRI-108` — cacio_e_pepe_skillet_heat_control (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave the skillet burner on when pouring the Pecorino cheese-and-water paste over the pasta, and NEVER raise the burner above very low heat while creaming the sauce.
- **WHEN:** When combining slightly underdone spaghetti and the pre-mixed Pecorino Romano paste in the finishing skillet for Cacio e Pepe.
- **WHY:** Active or medium-to-high skillet heat overheats the delicate cheese emulsion on contact, causing the cheese to stick to the pan and split its fat into a greasy, stringy mess instead of a creamy coating.
- **PROOF:** Ethan Chlebowski, 'Why traditional Cacio e Pepe is so hard to perfectly execute (part 1)': instructs transferring slightly underdone bronze-cut spaghetti to a skillet, shutting the heat completely off before pouring in the cheese mixture to toss, and only then turning heat to very low to slowly cream the sauce with extra pasta water as needed. ([source](https://www.youtube.com/watch?v=10lXPzbRoU0))

### `AGRI-112` — chicken_breast_procurement_composition (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT pay $9 per pound for boneless, skinless chicken breast expecting the unseasoned meat itself to taste noticeably richer than $3 per pound chicken breast.
- **WHEN:** When sourcing boneless, skinless chicken breast at the grocery store and deciding whether premium pricing buys superior inherent meat flavor.
- **WHY:** Boneless, skinless chicken breast contains only 1–3% fat and 74% water across price tiers, so the bare flesh does not taste radically different from bird to bird; real taste and aroma come from salt, spices, and cooking method (such as grilling or frying), not price per pound.
- **PROOF:** Ethan Chlebowski, '5 Mistakes Most People make when cooking Chicken Breast. (part 1)': cites the 100 g composition (74% water, 23% protein, 1–3% fat, 1% minerals) and notes that whether a breast costs $3/lb or $9/lb, plain sous-vided breast with nothing added tastes equally bland and boring. ([source](https://www.youtube.com/watch?v=R_uq216pA4Y))

### `AGRI-113` — chicken_breast_muscle_fiber_sizing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT buy oversized, large chicken breasts from faster-grown commercial birds when you want a tender, delicate bite.
- **WHEN:** When selecting packaged boneless, skinless chicken breasts at retail for pan-searing, grilling, or slicing where tenderness matters.
- **WHY:** Larger breasts develop thicker, coarser, long ropey muscle fibers throughout the meat, creating a noticeably more fibrous chew compared to smaller breasts whose finer muscle fibers yield a consistently tender texture.
- **PROOF:** Ethan Chlebowski, '5 Mistakes Most People make when cooking Chicken Breast. (part 1)': contrasts large breasts from faster-grown lower-cost birds—where long ropey muscle fibers can literally be pulled apart—against packages of smaller chicken breasts that consistently deliver a more tender, delicate bite. ([source](https://www.youtube.com/watch?v=R_uq216pA4Y))

### `AGRI-116` — chicken_breast_thickness_cook_time (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT sear or grill whole, full-thickness chicken breasts intact without thinning them out first when aiming for fast, juicy weeknight results.
- **WHEN:** When pan-searing or grilling boneless, skinless chicken breast over high heat without extended brining or sous-vide equipment.
- **WHY:** Leaving the breast thick forces a much longer total cook time for heat to reach the center, increasing firmness and moisture loss instead of letting high-heat searing build crust and reach 155°F rapidly in under 10 minutes.
- **PROOF:** Ethan Chlebowski, 'Perfect Chicken Breast at home (According to Food Science) (part 1)': puts 'first and most importantly thin out the breast' at the top of his 95%-of-the-time blueprint ahead of salting, high-heat searing, and removing at 155°F, achieving juicy chicken in under 10 minutes with no sous-vide or day-long brining. ([source](https://www.youtube.com/watch?v=lAn4CXk1sQw))

### `AGRI-117` — dried_bay_leaf_freshness (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT cook with dried bay leaves older than 6 to 12 months—or any leaf that gives off no eucalyptus, clove, pine, or floral scent when sniffed—even if stored away from light, heat, and open air.
- **WHEN:** Pulling dried bay leaves from a spice cabinet to season soups, stews, brines, pickles, or rice dishes.
- **WHY:** Aromatic compounds in herbs are even more volatile than water and evaporate continuously over 6 to 12 months even under ideal dark, cool, airtight storage, leaving stale leaves devoid of aroma and contributing only flat bitterness or nothing at all.
- **PROOF:** Ethan Chlebowski ("Do bay leaves actually do anything?"), citing Harold McGee's On Food and Cooking and advising cooks to sniff bay leaves and discard any that smell like nothing. ([source](https://www.youtube.com/watch?v=3-Iksy2CNmg))

### `AGRI-124` — deep_frying_burner_responsiveness (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely blindly on a sluggish electric stove's dial settings to hold a tight 300–350°F frying recovery window without switching to a fast-responding induction or portable gas burner if swings persist.
- **WHEN:** Managing oil temperature drops and recovery between frying batches on a standard electric range.
- **WHY:** Thermal lag on electric elements delays heat recovery right after cold food enters the oil and then overshoots past 400°F once heated, making it far harder to stay inside the 300–400°F frying band than with responsive induction or gas heat.
- **PROOF:** Ethan Chlebowski ("10 Deep Frying Mistakes most home cooks make"), advising home cooks who struggle with electric-stove temperature lag to use a small induction or portable gas burner. ([source](https://www.youtube.com/watch?v=ANtMFKfV3kE))

### `AGRI-125` — wok_deep_frying_vessel_selection (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT fry in a narrow or straight-sided pot lacking generous overhead rim volume when a flared carbon-steel wok gives a 9-inch frying surface with only 2 inches of oil depth.
- **WHEN:** Choosing a home frying vessel to submerge 2–3 pieces of chicken, battered fish, or fries while controlling oil volume and boil-over risk.
- **WHY:** Straight-sided pots require significantly more oil volume to match the same 9-inch surface area and lack a wok's wide flared rim, which acts as a critical third fail-safe to contain sudden steam-expansion bubble-overs before hot oil spills over the side.
- **PROOF:** Ethan Chlebowski ("10 Deep Frying Mistakes most home cooks make"), comparing a carbon-steel wok filled 2 inches deep (~9-inch diameter) against straight-sided pots and Dutch ovens. ([source](https://www.youtube.com/watch?v=ANtMFKfV3kE))

### `AGRI-131` — frying_oil_reuse_economics (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT discard neutral high-smoke-point frying oil after a single session if you kept frying temperatures below 400°F and skimmed burnt debris.
- **WHEN:** Cleaning up after home deep-frying in peanut oil or another neutral high-smoke-point frying fat.
- **WHY:** Throwing out temperature-controlled (<400°F), skimmed oil after one cook multiplies ingredient cost per batch and creates needless kitchen waste, whereas straining clean un-scorched oil preserves it across multiple frying sessions.
- **PROOF:** Ethan Chlebowski ("10 Deep Frying Mistakes most home cooks make"), identifying single-use oil disposal alongside straight-sided pots as an avoidable driver of home frying cost and waste. ([source](https://www.youtube.com/watch?v=ANtMFKfV3kE))

### `AGRI-133` — poultry_breast_size_muscle_fibers (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT buy packages of oversized chicken breasts from faster-grown, lower-cost birds when you want a tender, uniform bite.
- **WHEN:** When selecting boneless, skinless chicken breast packages at the grocery store for seared or sliced dishes.
- **WHY:** Larger breasts from fast-grown commercial birds contain thicker, long ropey muscle fibers that pull apart into stringy strands and vary noticeably from package to package, whereas smaller breasts have finer muscle fibers that yield a more tender, delicate bite.
- **PROOF:** Ethan Chlebowski ('5 Mistakes Most People make when cooking Chicken Breast. [part 1]'): cites his expensive chicken breast test showing long ropey fibers you can literally pull apart in large breasts versus finer fibers and consistent texture in smaller-breast packages. ([source](https://www.youtube.com/watch?v=R_uq216pA4Y))

### `AGRI-134` — woody_breast_tactile_screening (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER buy a raw chicken breast without pressing it first—reject any fillet that feels rigid, hard, or swollen.
- **WHEN:** When inspecting packaged commercial broiler chicken breasts at the grocery store prior to purchase.
- **WHY:** Fast-growing commercial broilers can develop woody breast syndrome, a muscle abnormality that ruins cooked texture; unlike normal breasts that feel pliable and slightly soft, affected fillets feel rigid, hard, or swollen even when raw.
- **PROOF:** Ethan Chlebowski ('5 Mistakes Most People make when cooking Chicken Breast. [part 1]'): demonstrates testing chicken breasts with his finger at the store to catch woody breast syndrome in fast-growing commercial broiler chickens. ([source](https://www.youtube.com/watch?v=R_uq216pA4Y))

### `AGRI-136` — chicken_breast_thickness_searing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT cook whole unthinned chicken breasts directly over high heat; always thin out the breast before searing.
- **WHEN:** When pan-searing or grilling boneless, skinless chicken breast at home for a sub-10-minute cook.
- **WHY:** Leaving a chicken breast thick extends the total cook time required for the center to reach target temperature, increasing protein firmness and juice loss before the exterior finishes; thinning first minimizes total cook time.
- **PROOF:** Ethan Chlebowski ('Perfect Chicken Breast at home (According to Food Science) [part 1]'): lists thinning out the breast as the first and most important step in his under-10-minute high-heat home blueprint. ([source](https://www.youtube.com/watch?v=lAn4CXk1sQw))

### `AGRI-137` — chicken_breast_high_heat_pull_target (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT continue cooking thinned, high-heat-seared chicken breast past 155°F internal temperature when aiming to minimize firmness.
- **WHEN:** When executing Ethan Chlebowski's high-heat searing workflow on thinned, salted boneless chicken breast.
- **WHY:** Cooking a thinned breast past 155°F over high heat increases muscle firmness and prolongs thermal exposure unnecessarily, whereas pulling at 155°F minimizes firmness and keeps total cook time under 10 minutes.
- **PROOF:** Ethan Chlebowski ('Perfect Chicken Breast at home (According to Food Science) [part 1]'): specifies removing thinned, salted, high-heat-seared chicken breast at 155°F specifically to minimize firmness and total cook time. ([source](https://www.youtube.com/watch?v=lAn4CXk1sQw))

### `AGRI-140` — soil_ecology_weed_nutrient_cycling (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT pull and cart away deep-rooted weeds like dandelions from garden beds and rely solely on compost to replace them.
- **WHEN:** Clearing deep-rooted indicator weeds such as dandelions, thistles, or nettles from vegetable beds or raised planters.
- **WHY:** Deep-rooted weeds mine scarce subsoil minerals like calcium into their foliage; pulling and exporting them off-site permanently strips those reclaimed nutrients from the bed even if replaced with compost, whereas chopping and dropping them on the surface or steeping them into a liquid weed soak returns the mined minerals to topsoil.
- **PROOF:** Huw Richards ("Why I Stopped Weeding the Garden | The BEST Weed Control Tip") explains that dandelions indicate low calcium and mine subsoil calcium into their leaves; pulling and removing them while adding only compost creates a nutrient imbalance instead of rebalancing topsoil calcium. ([source](https://www.youtube.com/watch?v=_Jm9FjpWO-0))

### `AGRI-142` — farmers_market_merchandising (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER leave half-empty display tables spread wide as inventory sells down during a farmers market.
- **WHEN:** Mid-market and late-market hours once initial morning shoppers have thinned out your produce tables.
- **WHY:** Sparse, picked-over displays break the visual signal of color, brightness, and abundance that pulls foot traffic from afar; failing to shrink the table footprint and re-stack remaining produce into tall piles makes the booth look depleted and stalls remaining sales.
- **PROOF:** Market Gardener Institute / JM Fortier ("Farmers Market 101 | Our SECRETS To Sell More At Market") reports from 20 years of market experience that they start with big tables and actively shorten the tables as they sell out to keep making bigger, denser piles ("pile high and watch it fly"). ([source](https://www.youtube.com/watch?v=i5xFxalePrY))

### `AGRI-148` — farmers_market_booth_layout (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER place your payment station at the entrance or middle of the market booth where paying customers block browsing shoppers.
- **WHEN:** Arranging tables, produce displays, and the POS/cash checkout point for a farmers market stand.
- **WHY:** Positioning checkout mid-table traps browsing shoppers behind stationary buyers waiting to pay, creating visible bottlenecks that deter new foot traffic and push impatient shoppers toward competing vendors nearby.
- **PROOF:** Market Gardener Institute / Angie ("Farmers Market 101 | Our SECRETS To Sell More At Market") explains that lineups are a major frustration in multi-vendor markets and stresses putting the pay station at the end of a fluid display so customers browse, pick produce along the table, pay, and clear space. ([source](https://www.youtube.com/watch?v=i5xFxalePrY))

### `AGRI-157` — pastured_turkey_grit_nutrition (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT supply pasture-raised turkeys with fine chicken-sized grit or skimp on rock volume when they are foraging heavily on grass.
- **WHEN:** Raising meat turkeys on green pasture forage where birds consume roughly three times as much grass as chickens.
- **WHY:** Turkeys strip heavy volumes of fibrous green vegetation and require large, marble-sized stones in open pans (up to 50 lb/day for a flock) to physically grind forage in their gizzards; inadequate grit size or volume impairs pasture digestion.
- **PROOF:** Joel Salatin (Polyface Farms) in 'Why Small Farmers Are Disappearing' (American Thought Leaders) showing pastured turkeys eating 3x more grass than chickens and consuming 50 lb/day of marble-sized rocks in pans. ([source](https://www.youtube.com/watch?v=kruxrHuQcGE))

### `AGRI-160` — live_poultry_manual_handling (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER hold a live chicken high up against your chest or arm with its legs unrestrained and its breast unsupported.
- **WHEN:** Picking up, inspecting, or carrying live chickens by hand inside a coop or pasture paddock.
- **WHY:** Holding a chicken high up leaves its feet braced or free to scratch your arms and torso and agitates the bird; placing your middle finger between its legs while resting its breast in your palm suspends the claws in open air and keeps the hen calm.
- **PROOF:** Joel Salatin (Polyface Farms) in 'Why Small Farmers Are Disappearing' (American Thought Leaders) demonstrating the proper two-leg middle-finger grip with the bird's breast resting in the palm. ([source](https://www.youtube.com/watch?v=kruxrHuQcGE))

### `AGRI-167` — poultry_respiratory_health_grading (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT overlook mild nasal drip ('snot') on chickens' beaks as harmless when evaluating flock health or pricing live market birds.
- **WHEN:** Assessing flock respiratory health or buying and selling live chickens in local/direct-to-consumer poultry markets.
- **WHY:** Nasal discharge on a chicken's beak is an immediate indicator of subtherapeutic pneumonia and chronic respiratory compromise, degrading bird vigor and market price compared to dry-beaked stock that fetches premium buyer trust.
- **PROOF:** Joel Salatin (Polyface Farms) in 'Why Small Farmers Are Disappearing' (American Thought Leaders) describing Venezuelan markets where indigenous birds with nasal drip had subtherapeutic pneumonia while completely dry-beaked birds commanded top prices. ([source](https://www.youtube.com/watch?v=kruxrHuQcGE))

### `AGRI-172` — winemaking_primary_maceration_duration (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave fruit pulp and gross lees sitting in primary fermentation beyond the 5-10 day flavor-extraction window.
- **WHEN:** Late primary fermentation once sugar fermentation and fruit flavor extraction are complete after 5-10 days.
- **WHY:** Leaving gross lees and decomposing fruit pulp in the wine past primary causes autolytic breakdown that imparts rotten, yeasty, or meaty off-flavors to the finished batch.
- **PROOF:** Quality Home Winemaking in 'Primary vs. Secondary Fermentation: Explained!', explaining that fruit sitting past 5-10 days and unremoved gross lees or pulp impart yeasty, rotten, or meaty off-flavors. ([source](https://www.youtube.com/watch?v=HdMP3I9_hh4))

### `AGRI-176` — winemaking_secondary_headspace_topping (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave large air headspace in a secondary carboy, and DO NOT top off that headspace with plain water.
- **WHEN:** After racking wine into a secondary glass carboy for multi-month aging and clarification.
- **WHY:** Excessive headspace exposes a large surface area to oxygen and Acetobacter, while topping off with water dilutes flavor and drops alcohol strength below protective levels.
- **PROOF:** Quality Home Winemaking in 'Primary vs. Secondary Fermentation: Explained!', warning that excess carboy headspace is the enemy in secondary and advising topping up with a similar mild wine like Moscato rather than water. ([source](https://www.youtube.com/watch?v=HdMP3I9_hh4))

### `AGRI-177` — winemaking_secondary_racking_cadence (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave homemade fruit wine sitting un-racked on settled lees in secondary past roughly 30-day intervals.
- **WHEN:** During multi-month secondary clarification and aging of fruit wines after fine sediment settles to the bottom.
- **WHY:** Skipping periodic 30-day racks into a fresh, sanitized carboy keeps the wine sitting on dead lees, slowing natural clarification and risking off-flavor carryover from settled sediment.
- **PROOF:** Quality Home Winemaking in 'Primary vs. Secondary Fermentation: Explained!', advising racking homemade fruit wines into a fresh, clean, sanitized carboy roughly every 30 days to clarify and separate settled lees. ([source](https://www.youtube.com/watch?v=HdMP3I9_hh4))

### `AGRI-186` — winemaking_bucket_degassing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT run a drill-powered wine wand at full throttle even inside an open 7.9-gallon bucket during initial degassing.
- **WHEN:** When degassing wine in a wide 7.9-gallon bucket while heavy dissolved CO2 is still foaming out of solution.
- **WHY:** Even with the larger bucket surface area, high drill speeds trigger violent foaming and splashing that throws wine over the bucket rim onto the floor, wasting finished wine.
- **PROOF:** NorthernBrewerTV ('How to Degas Wine After Primary Fermentation', part 1) cautions not to 'crank open the drill' or get enthusiastic with the wine whip even in a 7.9-gallon bucket because wine will end up all over the floor. ([source](https://www.youtube.com/watch?v=w9G9zpYfMxA))

### `AGRI-190` — winemaking_stabilization_fining (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER dump dry metabisulfite or fining-agent packets straight into a secondary carboy without first dissolving them in about half a cup of water and stirring for two minutes.
- **WHEN:** When adding kit chemical packets (metabisulfite or fining agents) to degassed wine in the secondary fermentor.
- **WHY:** Adding dry chemical packets un-dissolved or failing to stir for two minutes prevents metabisulfite and fining agents from dispersing evenly throughout the full carboy volume.
- **PROOF:** NorthernBrewerTV ('How to Degas Wine After Primary Fermentation', parts 1-2) instructs dissolving metabisulfite and fining packets in half a cup of water before pouring into the carboy and mixing for two minutes to establish them throughout the wine. ([source](https://www.youtube.com/watch?v=w9G9zpYfMxA))

### `AGRI-192` — winemaking_airlock_diagnostics (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume fermentation has failed or dump a silent batch because the airlock isn't bubbling without first checking the lid seal, airlock grommet, and handle mounts and swirling the bucket.
- **WHEN:** When a primary fermentation bucket sits for days (e.g., day 7) with zero visible airlock bubbling.
- **WHY:** Gas often escapes silently past a loose lid rim, a missing or poorly seated airlock grommet, or leaky bucket-handle penetrations, or stalls lightly until a gentle swirl restarts visible bubbling within an hour.
- **PROOF:** HowToDoneRight ('Wine Fermentation Problems Solved', part 3) demonstrates a 2-gallon bucket with zero airlock bubbles due to lid/handle/grommet leaks and shows a day-7 silent bucket bubbling within an hour after swirling. ([source](https://www.youtube.com/watch?v=LpZppqIAXno))

### `AGRI-196` — winemaking_cap_management (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave floating grape solids sitting dry above the liquid surface during multi-day primary fermentation.
- **WHEN:** During the ~6-day primary fermentation of crushed grapes in a brewing bucket as gas lifts the grapes to the top.
- **WHY:** Fermenting gas pushes the grape solids above the wine surface into a floating cap; failing to press them back below the liquid and stir daily isolates the skins from the active must.
- **PROOF:** LearnHow2 ('How to Make Wine from Grapes at Home', part 1, Step 12) notes that grapes rise to the top of the bucket and must be pressed below the surface and stirred every single day. ([source](https://www.youtube.com/watch?v=zglgFHAPg7E))

### `AGRI-207` — hydroponic_reservoir_sanitation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT run a recirculating hydroponic reservoir continuously beyond 1.5 months without draining and refilling it with fresh water.
- **WHEN:** When maintaining a recirculating commercial or hobbyist nutrient tank (e.g., 2,000 L RO-water NFT reservoir) through repeated top-offs.
- **WHY:** Topping off water and nutrients over more than six weeks allows unabsorbed salts, mineral precipitates, and biofilm buildup to accumulate in the tank, skewing ion balance and fouling the recirculating system.
- **PROOF:** Commercial hydroponic agronomist in Farming with Neelam ("Why Do Hydroponic Plants Turn Yellow?") reporting their 2,000 L RO reservoir (0.1 EC base) requires complete water replacement every 1.5 months to clear buildup. ([source](https://www.youtube.com/watch?v=47mfb_uL2aQ))

### `AGRI-213` — hydroponic_photoperiod_thermal_control (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT maintain long photoperiods (>14 hours) or hot grow-room temperatures once plants grow overly bushy too fast or send up premature flower offshoots.
- **WHEN:** When vegetative hydroponic crops exhibit rapid oversized growth or early flower offshoot formation.
- **WHY:** Excessive lighting duration combined with high ambient heat pushes plants into premature reproductive bolting or runaway canopy size; failing to cut lights down to 12–14 hours and add darkness ruins vegetative leaf quality and overloads the system.
- **PROOF:** Everything Hydroponics ("Hydroponic Troubleshooting") identifying rapid overgrowth and flower offshoots as cues to reduce lighting to 12–14 hours, increase darkness, and cool hot grow environments. ([source](https://www.youtube.com/watch?v=H0KBoAK4Fdo))

### `AGRI-217` — hydroponic_lower_leaf_diagnostics (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume yellowing on lower hydroponic leaves is merely a foliar or fertilizer shortage without inspecting the roots, water temperature, and oxygenation.
- **WHEN:** Diagnosing yellowing foliage appearing first on the lower canopy of hydroponically grown plants.
- **WHY:** Lower-leaf yellowing frequently signals active root disease driven by warm water and inadequate dissolved oxygen rather than simple nutrient absence, so adding fertilizer without fixing root-zone oxygen and temperature fails to save the crop.
- **PROOF:** Everything Hydroponics ('Hydroponic Troubleshooting - Vital Tips for Overcoming Common Issues') warns that yellow leaves—especially on lower plant parts—can indicate root disease, requiring immediate root inspection, water temperature monitoring, and oxygenation. ([source](https://www.youtube.com/watch?v=H0KBoAK4Fdo))

### `AGRI-218` — kratky_initial_nutrient_dosing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT load a passive Kratky reservoir at full target nutrient concentration (such as 1500 ppm) on day one; start at half strength (e.g., 750 ppm for a 1500 ppm target).
- **WHEN:** Mixing and filling the initial nutrient solution for a non-circulating Kratky hydroponic container.
- **WHY:** As water evaporates and is consumed over the grow cycle without replenishment, dissolved salts concentrate steadily in the remaining liquid—doubling an initial 1500 ppm mix to roughly 3000 ppm at the bottom of the container and ruining the plant.
- **PROOF:** Humble Growth Hydroponics ('Top 5 Kratky Hydroponic Mistakes You Can Avoid') recounts starting at 1500 ppm only to watch evaporation concentrate the bottom solution to 3000 ppm and ruin the plant, establishing a rule of loading half strength (750 ppm for a 1500 ppm target). ([source](https://www.youtube.com/watch?v=UBPCGwkyUZ8))

### `AGRI-219` — kratky_water_to_air_ratio (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT fill or maintain a Kratky hydroponic container with an excessive water-to-air ratio that deprives developing roots of an air gap.
- **WHEN:** Setting initial water levels or topping up a passive Kratky vessel as plants establish and grow.
- **WHY:** The Kratky method relies on exposing increasing air space above the waterline as the plant matures; keeping far more water than air suffocates the oxygen-absorbing upper roots and reliably triggers root rot.
- **PROOF:** Humble Growth Hydroponics ('Top 5 Kratky Hydroponic Mistakes You Can Avoid') states that every single case of root rot encountered in their Kratky setups came from having way more water than air. ([source](https://www.youtube.com/watch?v=UBPCGwkyUZ8))

### `AGRI-220` — kratky_emergency_h2o2_oxygenation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave an overfilled or miscalculated Kratky jar stagnant while waiting for slow evaporation to expose air roots; dose 10 mL per gallon of 3% hydrogen peroxide.
- **WHEN:** Realizing a passive Kratky container has too little air space before natural evaporation drops the water level.
- **WHY:** Waiting passively for water drawdown leaves submerged roots starved of dissolved oxygen during the lag period, allowing anaerobic rot to take hold, whereas 10 mL/gal of 3% H2O2 releases concentrated oxygen bubbles on the roots and cleans the vessel.
- **PROOF:** Humble Growth Hydroponics ('Top 5 Kratky Hydroponic Mistakes You Can Avoid') recommends adding 10 milliliters per gallon of 3% hydrogen peroxide whenever a Kratky miscalculation requires immediate oxygenation and cleaning before evaporation occurs. ([source](https://www.youtube.com/watch?v=UBPCGwkyUZ8))

### `AGRI-224` — kratky_clear_jar_crop_selection (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT grow slow-maturing or large crops in uncovered clear glass Kratky jars used for root visibility; restrict clear display jars strictly to fast-growing leafy greens and herbs.
- **WHEN:** Keeping an uncovered clear mason jar Kratky showcase in a kitchen or living space where roots remain visible.
- **WHY:** Because clear glass admits light into the nutrient solution, slow crops sit long enough for algae to establish and overtake the jar, whereas fast-turnaround leafy greens and herbs mature and finish before algae gets an opportunity to bloom.
- **PROOF:** Humble Growth Hydroponics ('Top 5 Kratky Hydroponic Mistakes You Can Avoid') advises that if you want a clear kitchen showcase jar to see the roots, you should grow fast-maturing leafy greens and herbs that outpace algae, reserving 5-gallon buckets or opaque tubs for anything bigger. ([source](https://www.youtube.com/watch?v=UBPCGwkyUZ8))

### `AGRI-243` — soilborne_pathogen_persistence (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on chemical fungicides or shifting plantations onto virgin soils as durable controls for xylem-invading soil fungi
- **WHEN:** Managing clonal perennial plantations exposed to Fusarium wilt spores moving via irrigation water, soil on equipment, and corms
- **WHY:** Thick-walled chlamydospores survive decades in soil without a host and evade fungicides once inside vascular xylem, while shifting farms onto virgin land merely exports inoculum via corms, vehicles, and runoff until clean arable land runs out.
- **PROOF:** ASM.org (Lovett, June 2021) & FAO Food Outlook (Nov 2019): Fusarium oxysporum f. sp. cubense forms thick-walled soil chlamydospores and colonizes inside plant xylem out of reach of fungicides; a single 2015 Queensland TR4 detection required destroying every banana plant on the property, and FAO notes shifting to clean land is creating acute scarcity of pathogen-free soils. ([source](https://asm.org/articles/2021/june/clone-wars-how-fusarium-fungi-control-the-banana-i))

## Tier B — Behavioral, Cognitive & Social Mechanics (5)

### `AGRI-256` — emergency_cull_welfare_policy (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT impose a short 3-week phase-in feed ban without welfare-disposal eligibility or species-validated feed substitutes when prohibiting an entire commercial feeding regime.
- **WHEN:** Emergency disease legislation gives operators under one month to abandon specialized feed infrastructure while denying welfare-slaughter compensation on the grounds that a grace period exists.
- **WHY:** A 3-week window is too short to finish or market livestock (which requires ~5 months) yet legally disqualifies farmers from Livestock Welfare Disposal compensation, while recommending high-fibre ruminant feeds like brewers' grain for monogastric pigs creates nutritional failure and bank-credit paralysis.
- **PROOF:** UK Parliamentary Ombudsman HC 165 (2007): Defra's 3 May 2001 swill ban (effective 24 May 2001, 3-week phase-in) excluded ~93 swill feeders (82,000-130,000 pigs) from the Livestock (Welfare) Disposal Scheme while suggesting ruminant-only brewers' grain; by mid-2002, 42 of 92 tracked operators had exited pig keeping. ([source](https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/250386/0165.pdf))

### `AGRI-056` — ground_meat_color_vs_temp (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER judge the food-safety doneness of ground beef or burgers by checking whether the interior is pink versus brown.
- **WHEN:** When cooking or evaluating minced or ground meat burgers, where surface contamination is mixed throughout the patty.
- **WHY:** Mincing distributes surface bacteria throughout the entire interior, while meat acidity or added dyes can leave thoroughly cooked beef pink and other conditions can turn ground beef brown before reaching the 160°F (71°C) USDA safe internal threshold.
- **PROOF:** USDA 160°F (71°C) ground-beef internal temperature standard and meat-color artifact analysis in cooking.SE #83219. ([source](https://cooking.stackexchange.com/questions/83219/are-rare-burgers-safe))

### `AGRI-062` — sensory_spoilage_test_and_ambient_caps (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER use a sight or "smell test" to clear perishable food left out over 2 hours (or 1 hour above 90°F / 32°C), nor trim surface mold off soft foods.
- **WHEN:** When evaluating potentially hazardous foods (meat, dairy, unshelled/US shell eggs, cooked foods) exposed to 40–140°F (4–60°C), especially in warm >90°F environments.
- **WHY:** Dangerous pathogens and heat-resistant toxins produce no reliable odor or visible spoilage, while surface mold extends invisible roots deep into soft foods; ambient exposure above 90°F (32°C) halves the safe window from 2 cumulative hours (including grocery transit) to 1 hour.
- **PROOF:** USDA Danger Zone 2-hour / 1-hour (>90°F) cumulative exposure and invisible mold-root guidelines cited in cooking.SE #34670. ([source](https://cooking.stackexchange.com/questions/34670/how-do-i-know-if-food-left-at-room-temperature-is-still-safe-to-eat))

### `AGRI-150` — farmers_market_price_negotiation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER bargain or drop posted prices for shoppers trying to nickel-and-dime you at the farmers market stand.
- **WHEN:** Handling customers who ask for discounts or attempt to negotiate down listed prices at a retail farm stand.
- **WHY:** Caving to ad-hoc haggling undercuts your farm's quality positioning, creates unfairness among paying customers in earshot, and trains shoppers to contest posted prices rather than respecting your margin.
- **PROOF:** Market Gardener Institute ("Farmers Market 101 | Our SECRETS To Sell More At Market") explicitly rejects haggling when asked about customers nickel-and-diming ("I don't bargain, you don't bargain, the price is the price"). ([source](https://www.youtube.com/watch?v=i5xFxalePrY))

### `AGRI-222` — hydroponic_grow_light_height (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT hang grow lights overly high above young hydroponic plants out of beginner trepidation instead of maintaining roughly 12 inches (12–18 inches) above the canopy.
- **WHEN:** Positioning LED or indoor grow lights over seedlings and vegetative plants in a hydroponic setup.
- **WHY:** Beginners commonly fear light burn and mount fixtures too far away, starving the plants of photon intensity and causing mysteriously stunted, slow growth instead of the intended vigorous development; fixtures should sit ~12 inches above plant tops and be raised as they grow.
- **PROOF:** Humble Growth Hydroponics ('Top 5 Kratky Hydroponic Mistakes You Can Avoid') notes that beginner trepidation—not overzealousness—is the usual lighting mistake, recounting stalled growth until moving lights down to ~12 inches (within a 12–18 inch working range) above plant tops. ([source](https://www.youtube.com/watch?v=UBPCGwkyUZ8))
