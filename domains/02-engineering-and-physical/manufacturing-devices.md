# Manufacturing & Medical Devices (`274` constraints)

> FDA device recalls, DFM/materials failures, tin whiskers, bullwhip & QA traps  
> Pillar: [Engineering, Hardware & Physical World](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (168)

### `MFG-001` — aseptic_vial_fill_finish_inspection (`PRIMARY`)
- **DON'T:** Do not release single-dose sterile injectable vials (Vancomycin HCl 1.25 g in 30 mL vials) without 100% particulate inspection and strict glass-breakage line-clearance protocols around vial washing, filling, and crimping zones.
- **WHEN:** During sterile fill-finish and inspection of 30 mL single-dose vials of Vancomycin Hydrochloride for Injection USP, 1.25 g.
- **WHY:** Vial-to-vial impact, crimping stress, or failure to clear adjacent vials after an in-line glass breakage leaves microscopic or visible glass shards inside sterile parenteral vials; intravenous infusion of glass particulates can cause vascular embolism, phlebitis, tissue granulomas, or fatal organ injury (Class I recall).
- **PROOF:** FDA Drug Recall D-0200-2027 (Class I): Eugia US LLC recalled Vancomycin Hydrochloride for Injection USP, 1.25 g per 30 mL single-dose vial (carton NDC 55150-471-10, vial NDC 55150-471-01) due to the presence of particulate matter identified as glass. ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=D-0200-2027))

### `MFG-002` — chassis_fastener_torque_verification (`PRIMARY`)
- **DON'T:** Do not release front suspension assemblies from production without verifying both the installation presence and proper tightening of the front upper control arm ball joint nut.
- **WHEN:** During front suspension assembly and fastening of the upper control arm to the knuckle on 2024 Ford Ranger and 2024-2025 Ford Bronco vehicles.
- **WHY:** An absent or under-tightened ball joint nut permits the front upper control arm to detach from the knuckle assembly under road loads, resulting in sudden loss of vehicle steering and control.
- **PROOF:** NHTSA Recall 24V770000 (Ford Recall 24S64) recalling 2024 Ford Ranger and 2024-2025 Ford Bronco vehicles for front upper control arm ball joint nuts that were not installed or tightened properly. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V770000))

### `MFG-003` — clinical_it_hl7 (`PRIMARY`)
- **DON'T:** DO NOT schedule or evaluate clinical HL7 study-status notifications against Daylight-Saving-Time-observing local wall-clock time without handling spring-forward clock jumps.
- **WHEN:** In radiological image-processing and clinical messaging systems emitting HL7 study status notifications across a spring-forward Daylight-Saving Time transition.
- **WHY:** A discontinuous forward jump in local wall-clock time breaks local-time-dependent scheduling, windowing, or event comparisons, causing HL7 study status notifications to be delayed or silently dropped.
- **PROOF:** FDA Recall Z-0738-2027 (Change Healthcare Radiology Solutions versions 11.9 through 14.2.2): software design flaw caused delayed or missed HL7 study status notifications during the spring-forward Daylight-Saving Time transition. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfres/res.cfm?id=224171))

### `MFG-004` — dairy_thermal_processing (`PRIMARY`)
- **DON'T:** Do not impose a sub-pasteurization temperature ceiling (such as "never heated over 103°F") in raw-milk cheesemaking without validated lot-level raw-milk Listeria clearance and strict environmental pathogen controls.
- **WHEN:** Manufacturing raw or enzyme-preserved A2/A2 dairy products where marketing specifications cap milk and curd heating below 103°F (39.4°C).
- **WHY:** Keeping milk and curd below 103°F remains inside the mesophilic survival/growth zone—well below pasteurization lethality thresholds—delivering zero thermal log-reduction so any Listeria shed into the raw milk transfers intact into the finished cheese.
- **PROOF:** FDA Food Recall H-0262-2027 (Class II): Family Farmstead Dairy, LLC's Raw Cheddar explicitly labeled "*NEVER HEATED OVER 103Fo" (unpasteurized milk) was recalled because the product could be contaminated with Listeria monocytogenes. ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=H-0262-2027))

### `MFG-005` — distributed_patient_monitoring (`PRIMARY`)
- **DON'T:** DO NOT allow transient network jitter between backend monitoring servers to trigger a persistent, non-auto-recovering WorkStation disconnect.
- **WHEN:** In distributed central patient-monitoring architectures (Master Server, DMS Server, WorkStation) operating over networks subject to transient jitter spikes.
- **WHY:** Coupling backend server-to-server jitter directly to WorkStation session teardown without automatic reconnection drops centralized surveillance across all beds on that DMS node until an operator notices and manually reconnects.
- **PROOF:** FDA Recall Z-0739-2027 (BeneVision CMS / DMS): excessive network jitter between a DMS Server and the Master Server caused affected WorkStations to disconnect from the DMS Server and remain unmonitored until manually reconnected. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfres/res.cfm?id=224189))

### `MFG-006` — distributed_patient_monitoring (`PRIMARY`)
- **DON'T:** DO NOT silently clear active patient monitoring devices from a central WorkStation UI upon disconnect without raising a prominent disconnect alarm and operator prompt.
- **WHEN:** In multi-bed central monitoring WorkStations displaying telemetry streams from bedside patient monitors that continue alarming locally.
- **WHY:** Removing monitored beds from the central display with zero visual/audible alert masks the loss of central telemetry as if those beds were unoccupied, creating an unmonitored blind spot at the central station while clinicians assume coverage.
- **PROOF:** FDA Recall Z-0739-2027 (BeneVision CMS / DMS): upon disconnecting from the DMS Server, the WorkStation cleared its patient monitoring devices without an alarm or prompt, leaving those devices unmonitored at the WorkStation despite bedside alarms continuing. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfres/res.cfm?id=224189))

### `MFG-009` — ev_traction_battery_cell_assembly (`PRIMARY`)
- **DON'T:** Do not integrate high-voltage traction battery cells into EV battery packs without manufacturing controls and inspection that prevent misaligned electrodes.
- **WHEN:** During cell fabrication and pack integration for high-voltage traction batteries used in 2022-2024 Kia EV6 and 2024 Kia EV9 vehicles.
- **WHY:** Misaligned electrodes inside high-voltage traction battery cells create internal cell faults capable of initiating a thermal fire both while driving and while parked.
- **PROOF:** NHTSA Recall 26V431000 (Kia Recall SC375) recalling 2022-2024 Kia EV6 and 2024 Kia EV9 vehicles because high-voltage battery cells may contain misaligned electrodes. ([source](https://www.nhtsa.gov/recalls?nhtsaId=26V431000))

### `MFG-010` — exterior_trim_adhesive_bonding (`PRIMARY`)
- **DON'T:** Do not bond exterior body trim appliques using pressure-sensitive tape without proper adhesion promoter application and surface bonding verification.
- **WHEN:** When assembling exterior trim appliques (such as the 2024 Cybertruck trunk bed trim sail applique) with pressure-sensitive adhesive systems exposed to outdoor weathering and airflow.
- **WHY:** Without proper adhesion promoter and full bond integrity, the pressure-sensitive joint loosens over time so the exterior applique can detach from the vehicle at speed, creating a road hazard for following motorists.
- **PROOF:** NHTSA Recall 24V457000 (Tesla recall SB-24-12-006) recalled 2024 Tesla Cybertruck vehicles because improperly adhered trunk bed trim sail appliques could loosen and detach, remedied by applying adhesion promoter and pressure-sensitive tape or replacing missing panels. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V457000))

### `MFG-011` — fastener_retention_assembly (`PRIMARY`)
- **DON'T:** Never release windshield wiper assemblies without locking or verified retention on wiper arm nuts across production tolerances.
- **WHEN:** Assembly and end-of-line fastening of windshield wiper arms on 2022-2023 Lucid Air vehicles.
- **WHY:** Under-retained wiper arm nuts back off under cyclic wiper load, disconnecting clamping force so the wiper arms fail to sweep the windshield, violating FMVSS 104 and reducing driver visibility.
- **PROOF:** NHTSA Recall 23V521000 (Lucid recall SR-23-02-0): 2022-2023 Lucid Air wiper arm nuts may loosen in service, causing windshield wipers to fail FMVSS 104 ('Windshield Wiping and Washing Systems'). ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V521000))

### `MFG-012` — hv_battery_pack_sealing (`PRIMARY`)
- **DON'T:** Never release high-voltage EV traction battery packs into vehicles with unverified or insufficient enclosure sealant coverage.
- **WHEN:** Sealing high-voltage traction battery enclosures during 2023 Porsche Taycan pack assembly.
- **WHY:** Insufficient sealant leaves ingress paths into the high-voltage enclosure; water/liquid accumulates inside the pack, bridging energized conductors and causing electrical arcing and vehicle fire.
- **PROOF:** NHTSA Recall 23V615000 (Porsche recall APB2): 2023 Porsche Taycan models (Taycan, 4S, GTS, Turbo, Turbo S, Cross Turismo, Sport Turismo) had insufficient high-voltage battery sealant allowing liquid accumulation and electrical arcing. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V615000))

### `MFG-013` — ivd_calibration (`PRIMARY`)
- **DON'T:** DO NOT rely solely on an analyzer's calibration curve-fit pass/fail check to validate IVD calibrator integrity when material nonconformance (e.g., vial cloudiness) can occur.
- **WHEN:** During in vitro diagnostic calibration using liquid calibrator vials susceptible to precipitation or degradation that alters active analyte levels.
- **WHY:** A degraded calibrator with shifted true Lp(a) concentration can still satisfy mathematical curve-fit acceptance criteria; when calibration passes, the biased curve systematically corrupts downstream patient measurements without raising an analyzer error.
- **PROOF:** FDA Recall Z-0702-2027 (Randox Lp(a) Calibrator Series, Catalog LP3404): a limited number of cloudy vials had altered Lp(a) concentrations; impacted calibrators distorted the calibration curve and could still pass calibration rather than failing, impacting patient recovery. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfres/res.cfm?id=224123))

### `MFG-014` — ivd_liquid_handling (`PRIMARY`)
- **DON'T:** DO NOT run automated liquid-handler mixing and aspiration steps on PCR Master Mix without bubble/foam mitigation or foam-aware aspiration verification.
- **WHEN:** During automated IVD enrichment processing on liquid handlers (e.g., Hamilton Microlab STAR) performing sequential mixing and small-volume aspiration of PCR Master Mix.
- **WHY:** Mixing and aspirating PCR Master Mix induces bubble or foam formation; volumetric aspiration through foam or entrained air pockets delivers insufficient liquid Master Mix to target samples, compromising downstream assay reactions.
- **PROOF:** FDA Recall Z-0693-2027 (Hamilton STAR Method Release Version HAM_8_0_0 on Hamilton Microlab STAR Liquid Handlers for F1CDx/F1LCD): bubble or foam formation during PCR Master Mix mixing and aspiration caused occasional incomplete PCR Master Mix transfers to IVD enrichment samples. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfres/res.cfm?id=224219))

### `MFG-016` — medical-devices (`PRIMARY`)
- **DON'T:** DO NOT deploy or clear surface-matching cranial navigation software submodules (such as Universal Atlas 6.0) for surgical navigation on neonates and infants without age-specific registration validation.
- **WHEN:** Image-guided cranial planning and electromagnetic navigation systems relying on surface-matching registration when applied to neonatal or infant cranial anatomy.
- **WHY:** Surface-matching registration algorithms fail to register or produce unusable registration solutions on neonate and infant anatomy, causing intraoperative system unavailability, extended operating room time, or inaccurate spatial navigation that risks damage to critical structures, unintended tissue removal, or surgical outcomes deviating from the plan.
- **PROOF:** FDA Recall Z-0654-2027 (Device Design) for Navigation SW Cranial EM 1.0 Installer utilizing Universal Atlas 6.0 (Model Numbers 22240-06 and 22240-06A). ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfres/res.cfm?id=223865))

### `MFG-017` — medical_device_labeling (`PRIMARY`)
- **DON'T:** DO NOT ship CE-marked device variants sharing base SKU prefixes with US 510(k)-cleared variants into US distribution without hard SKU-suffix and IFU segregation gates.
- **WHEN:** During labeling change control and warehouse fulfillment across jurisdictions (CE vs. US 510(k)) when base part numbers match (TE/S50715-001-C) and only secondary variant codes differ.
- **WHY:** Overlapping base part numbers bypass manual/visual picking checks, putting un-cleared Instructions for Use (IFUs) and altered hardware configurations (such as excluded protection caps) into US clinical workflows.
- **PROOF:** FDA Recall Z-0735-2027 (DSubdNE corkscrew 1.2m wire 4x6 colors 24pcs & PC): CE-marked variants TE/S50715-001-C - A011237 (incl. Protection Cap) and TE/S50715-001 - A011240 (excl. Protection Cap) with different IFUs were shipped to the USA instead of 510(k)-cleared variant TE/S50715-001-C - A018123. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfres/res.cfm?id=224125))

### `MFG-018` — medical_equipment_assembly (`PRIMARY`)
- **DON'T:** DO NOT design or assemble locking casters on mobile procedural consoles without orientation keying (poka-yoke) that prevents reverse-orientation installation.
- **WHEN:** During final assembly of heavy mobile medical consoles equipped with brake-actuated locking casters connected to intravascular procedural catheters.
- **WHY:** Installing directional locking casters in the wrong orientation prevents the brake mechanism from engaging the caster lock; engaging the brake gives false confidence of immobilization while the console can still pivot or roll, transmitting unintended force to an indwelling catheter.
- **PROOF:** FDA Recall Z-0665-2027 (CONSOLE SEISMIQ IVL NORTH AMERICA, Material No. FG-010978): rear casters installed in the incorrect orientation failed to lock when the console brake was engaged, allowing unexpected console pivoting/rolling that could cause unintended catheter movement and blood vessel injury or user injury during transport. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfres/res.cfm?id=224092))

### `MFG-019` — medical_fluidics (`PRIMARY`)
- **DON'T:** DO NOT deploy needle-free luer-activated fluid-pathway valves whose internal piston can remain depressed after male-luer disconnection.
- **WHEN:** In sterile needle-free extension sets and luer-activated access valves cycled by connecting and disconnecting male luer fittings.
- **WHY:** When the internal piston fails to rebound fully to its seated position upon luer removal, the access valve remains mechanically open, breaking the closed-system seal and allowing retrograde backflow and fluid leakage.
- **PROOF:** FDA Recall Z-0574-2027 (CARESITE MICRO NR SMBORE EXT SET 8): the internal piston remained depressed after disconnecting a male luer from the access site, creating a risk of fluid backflow and leakage. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfres/res.cfm?id=223867))

### `MFG-020` — metal_detection_and_process_equipment (`PRIMARY`)
- **DON'T:** Do not rely solely on permanent magnetic traps or ferrous-only metal detectors to catch metallic wear debris when product-contacting equipment uses austenitic stainless steel.
- **WHEN:** During granulation, pellet coating, or encapsulation of Propranolol Hydrochloride 60 mg Extended-Release Capsules using austenitic (300-series) stainless steel equipment.
- **WHY:** Austenitic stainless steel is non-magnetic (or only weakly paramagnetic if cold-worked), so magnetic separators fail to capture shed wear fragments and ferrous-tuned detectors require higher sensitivity or multi-frequency/X-ray inspection; undetected fragments remain inside 100-count ER capsule bottles.
- **PROOF:** FDA Drug Recall D-0194-2027 (Class II): Breckenridge Pharmaceutical, Inc. / Adare Pharmaceuticals Inc. recalled Propranolol Hydrochloride 60 mg Extended-Release Capsules, USP, 100-count bottles due to foreign metal contamination identified as austenitic stainless steel. ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=D-0194-2027))

### `MFG-021` — multi_sku_label_template_control (`PRIMARY`)
- **DON'T:** Do NOT clone a single base "Contains" label template across sibling sauce SKUs that layer multiple compound condiments (Soy Sauce, Oyster Sauce, Worcestershire Sauce, Hondashi).
- **WHEN:** Expanding a commercial sauce line across multiple Asian marinade/stir-fry SKUs that share base fermented sauces and seafood/dairy flavorings.
- **WHY:** Stacking multiple compound condiments multiplies hidden sub-allergen pathways (wheat and soy across soy and Worcestershire sauces), and copy-pasting an unverified "Contains" template propagates the identical allergen omission across every SKU in the line simultaneously.
- **PROOF:** FDA Food Recall H-0266-2027 (Class II): Joonsung Trading, Inc. recalled 0.5-gal Yakisoba Sauce jugs (declaring Soy Sauce, Oyster Sauce, Worcestershire Sauce, Hondashi, and a partial Contains statement starting with Milk) for Undeclared Wheat and omitting Soy in the Contains statement, replicating the same failure seen in Yakiniku (H-0264-2027) and Galbi (H-0265-2027) sauces. ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=H-0266-2027))

### `MFG-022` — multi_strength_bottling_line_clearance (`PRIMARY`)
- **DON'T:** Do not package multiple dosage strengths of a high-potency oncology kinase inhibitor (Dasatinib 50 mg and 100 mg) on the same bottling line without strict physical campaign separation, end-of-run reconciliation, and strength-specific vision/barcoding verification.
- **WHEN:** During bottling of 30-count bottles of Dasatinib Tablets, 100 mg in facilities also packaging 50 mg Dasatinib tablets.
- **WHY:** Inadequate line clearance or residual tablet carryover between 50 mg and 100 mg campaigns allows wrong-strength tablets of the same API into 100 mg bottles, delivering a 50% sub-therapeutic dose to leukemia (CML/ALL) patients and risking loss of cytogenetic/hematologic disease control.
- **PROOF:** FDA Drug Recall D-0193-2027 (Class II): Teva Pharmaceuticals USA, Inc. recalled Dasatinib Tablets, 100 mg, 30 tablets per bottle (NDC 0480-5104-56) after 50 mg Dasatinib tablets were found inside two bottles labeled as Dasatinib 100 mg tablets. ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=D-0193-2027))

### `MFG-023` — orthopedic_implants (`PRIMARY`)
- **DON'T:** DO NOT pre-mount suture-carrying bone anchors onto screwdrivers whose edges are left sharp or un-chamfered along the suture contact zone.
- **WHEN:** In pre-assembled threaded bone-anchor/screwdriver systems where tensioned suture passes against or across the driver shaft during bone insertion.
- **WHY:** Sharp edges on the screwdriver concentrate shear and abrasion directly on the loaded suture during insertion and torquing, severing the suture mid-fixation.
- **PROOF:** FDA Recall Z-0681-2027 (FIXIT Threaded Anchor Mounted on Screwdriver, 4.5 mm / 5.5 mm / 6.5 mm): screwdrivers with sharp edges caused intraoperative suture breakage, increasing operating time and forcing procedure repetition or technique modification. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfres/res.cfm?id=223531))

### `MFG-024` — packaging_line_changeover_clearance (`PRIMARY`)
- **DON'T:** Do NOT run allergen-containing gelato bars (Pistachio Bar Gelato with tree nuts, milk, and egg) and allergen-free/sorbetto SKUs (Chocolate Banana Bar Sorbetto) on shared wrapping lines without complete wrapper roll-stock purge and barcode/vision SKU verification.
- **WHEN:** Changing over frozen novelty flow-wrappers between dairy/nut gelato bars and dairy-free/nut-free sorbetto bars of identical 3 oz geometry.
- **WHY:** Identical bar form factors allow leftover "Sorbetto" film to wrap Pistachio Gelato bars without mechanical jamming, while consumers with milk, egg, or tree-nut allergies specifically choose "Sorbetto" assuming it is safe—creating an immediate triple-allergen Class II recall.
- **PROOF:** FDA Food Recall H-0271-2027 (Class II): Naia, Inc. recalled 3 oz "Naia CHOCOLATE BANANA BAR SORBETTO" (UPC 853900003288) because Pistachio Bar Gelato bars were packaged in wrappers labeled as Chocolate Banana Bar Sorbetto, leaving tree nuts, milk, and egg undeclared. ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=H-0271-2027))

### `MFG-025` — packaging_line_changeover_verification (`PRIMARY`)
- **DON'T:** Do not run consecutive tea or dry-blend SKUs into pre-printed rigid retail tins without full line clearance and automated barcode/vision verification matching the filled blend to the tin label.
- **WHEN:** Filling pre-printed rigid containers (such as 50-teabag tins) on shared packaging lines switching between distinct seasonal or herbal formulations.
- **WHY:** Pre-printed tins already bear a fixed product identity and ingredient statement; any unverified hopper changeover, staged tin mix-up, or residual teabag carryover seals the wrong blend inside an authoritative-looking label, guaranteeing nationwide misbranded distribution.
- **PROOF:** FDA Food Recall (Class II): REPUBLIC OF TEA recalled The Republic of Tea Decaf Comfort and Joy Holiday Spice Blend (2.8 oz, 50-teabag tin, UPC 742676401100) after a packaging error put Cranberry Spice Hibiscus herbal tea inside tins labeled as Decaf Comfort and Joy Holiday Spice Blend. ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=))

### `MFG-026` — packaging_line_clearance (`PRIMARY`)
- **DON'T:** Do not run different capsule products on shared encapsulation, bulk-sorting, or bottling lines without verified line clearance, physical segregation, and automated optical/gravimetric foreign-capsule rejection.
- **WHEN:** During changeover or bulk packaging of Vitamin D (Ergocalciferol Capsules, USP) 1250 mcg in 100-count bottles in facilities that also handle valproic acid capsules.
- **WHY:** Incomplete line clearance or trapped residual capsules in hoppers, slats, or feed chutes allow a potent prescription anticonvulsant and teratogen (valproic acid) to enter an unrelated vitamin bottle, exposing unsuspecting patients (including pregnant patients) to severe off-target CNS, hepatic, and teratogenic toxicity.
- **PROOF:** FDA Drug Recall D-0230-2027 (Class III): Bionpharma Inc. recalled Vitamin D (Ergocalciferol Capsules, USP), 1250 mcg, 100-count bottles (NDC 69452-151-20) due to the presence of foreign capsules identified as valproic acid capsules. ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=D-0230-2027))

### `MFG-027` — parenteral_glass_container_qa (`PRIMARY`)
- **DON'T:** Do not release single-dose injectable glass ampuls without destructive snap-force / neck-score and annealing validation that guarantees clean cleavage rather than glass body shattering upon manual opening.
- **WHEN:** When clinical staff snap open 1 mL single-dose glass ampuls containing Phytonadione Injectable Emulsion, USP, 10 mg/mL for IM, SC, or IV administration.
- **WHY:** Improper neck scoring, uneven glass wall thickness, or residual thermal stress from poor annealing causes bending torque during opening to propagate uncontrolled fractures rather than a clean snap at the score line, shattering the ampul, injuring clinicians, and contaminating the injectable emulsion with glass shards.
- **PROOF:** FDA Drug Recall N/A (Not Yet Classified): Glenmark Pharmaceuticals Inc. recalled Phytonadione Injectable Emulsion, USP, 10 mg/mL, 25 x 1 Single-Dose Ampuls (NDC 68462-758-25) due to defective containers where the glass ampul shatters when being opened. ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=N/A))

### `MFG-028` — pediatric_food_formulation_rheology (`PRIMARY`)
- **DON'T:** Do not release toddler-targeted snack bars formulated from whole-food fruit and vegetable pastes without physical texture, chewability, and saliva-dissolution testing on the finished bar geometry to rule out airway-obstruction hazards.
- **WHEN:** Formulating and scaling multi-pack pediatric finger-food bars (such as wheel-shaped strawberry/pumpkin/beet bars) for young children with immature mastication.
- **WHY:** Safe whole-food ingredients can still bind into an overly dense, cohesive, or slow-dissolving physical matrix in a molded bar/wheel shape; when a child without full molar grinding or mature swallow coordination bites off a piece, the intact bolus can occlude the pediatric airway and trigger a Class I recall.
- **PROOF:** FDA Food Recall H-0250-2027 (Class I): ONCE UPON A FARM PBC recalled Once Upon A Farm Tractor Wheels Strawberry, Pumpkin & Beet (5-bar carton UPC 810003512611 and 10-bar carton UPC 810003512932) due to a potential choking hazard caused by product formulation. ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=H-0250-2027))

### `MFG-029` — safety_critical_restraint_fastening (`PRIMARY`)
- **DON'T:** Never omit torque verification on both the second-row seat belt buckle and lower belt anchor bolts across multi-year vehicle platform runs.
- **WHEN:** Torque fastening of second-row seat belt buckle and lower anchor bolts during 2015-2024 Volvo XC90 assembly.
- **WHY:** Improperly tightened buckle and lower anchor bolts lack structural preload to hold crash deceleration loads, allowing the seat belt buckle/anchor to fail to restrain the occupant during a crash; this defect spanned 10 model years (2015-2024).
- **PROOF:** NHTSA Recall 23V827000 (Volvo recall R10259): Recalling 2015-2024 Volvo XC90 vehicles because second-row seat belt buckle and lower belt anchor bolts may not be tightened properly. ([source](https://www.nhtsa.gov/recalls?nhtsaId=23V827000))

### `MFG-030` — solid_dosage_contamination_control (`PRIMARY`)
- **DON'T:** Do not convey, hopper-feed, or bulk-bottle high-mass tablets such as Ibuprofen 800 mg over unlined or abrasive aluminum chutes, hoppers, or foil-shedding contact surfaces without post-packaging surface particulate inspection and metal control.
- **WHEN:** During post-compression handling, bulk transfer, and 500-count bottling of dense 800 mg Ibuprofen tablets.
- **WHY:** Because the aluminum contamination is localized exclusively on the exterior tablet surface rather than inside the tablet matrix, mechanical abrasion against aluminum equipment surfaces or foil-liner/chute components post-tableting sheds metallic particulates directly onto finished doses, causing patient ingestion of foreign metal.
- **PROOF:** FDA Drug Recall D-0205-2027 (Class II): Golden State Medical Supply Inc. recalled Ibuprofen Tablets, USP 800 mg, 500-count bottles (NDC 51407-841-05) due to presence of aluminum particulate contamination localized on the surface of the tablets. ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=D-0205-2027))

### `MFG-031` — sterile_bag_packaging_qa (`PRIMARY`)
- **DON'T:** Do not apply direct bag-surface printing or release printed 2,500 mL primary sterile peritoneal dialysis flexible bags without validating print-zone film integrity and 100% leak-testing across the printed region.
- **WHEN:** When printing lot/label graphics directly onto the primary flexible container of 2,500 mL single-dose sterile peritoneal dialysis solution bags (2.5% Dextrose, Low Mg/Low Ca).
- **WHY:** Mechanical print-head impact, thermal curing, or localized film thinning in the print area creates micro-perforations in the primary sterile barrier; fluid leaks out and microbes ingress, breaking sterility assurance for peritoneal cavity infusion and risking peritonitis.
- **PROOF:** FDA Drug Recall D-0199-2027 (Class II): NxStage Medical / Fresenius Medical Care recalled DELFLEX Peritoneal Dialysis Solution with 2.5% Dextrose, Low Magnesium/Low Calcium and Attached stay"safe Exchange Set, 2,500 mL Single-Dose Bag (CAT. NO. 054-25322) due to lack of assurance of sterility from complaints of potential leaks from small perforations in the print area on the primary bag. ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=D-0199-2027))

### `MFG-032` — supplement_excipient_label_reconciliation (`PRIMARY`)
- **DON'T:** Do NOT omit tableting processing aids/lubricants (calcium stearate) or trace non-nutritive sweeteners (sucralose) from the ingredients statement of a dietary supplement pouch.
- **WHEN:** Formulating and labeling compressed functional mints or tablets packaged as shelf-stable dietary supplements (containing actives like caffeine, L-theanine, B6, and B12).
- **WHY:** Although lubricants like calcium stearate and high-intensity sweeteners like sucralose serve mechanical compression and palatability roles rather than active supplement claims, omitting excipients from the ingredients statement violates FDA supplement labeling rules and renders the pouch misbranded.
- **PROOF:** FDA Food Recall H-0289-2027 (Class III): Neurogum, Inc. recalled Energy & Focus Peppermint Mints 90-count pouches (Item code NM_EF_MTB90) labeled as a shelf-stable dietary supplement because calcium stearate and sucralose were missing from the ingredients statement. ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=H-0289-2027))

### `MFG-033` — surgical_cad_cam (`PRIMARY`)
- **DON'T:** DO NOT generate Patient-Specific Instrumentation (PSI) guide geometry using the reaming axis instead of the intended drilling axis.
- **WHEN:** In orthopedic surgical-planning CAD/CAM software generating patient-specific guides for glenoid preparation where reaming and drilling axes differ.
- **WHY:** Substituting the reaming vector for the drilling vector shifts the physical guide trajectory away from the planned drill path, directly transferring angular/positional error into glenoid bone preparation and final implant seating.
- **PROOF:** FDA Recall Z-0737-2027 (BPUE001 - Blueprint Software v4.2.2 and v4.3.1): PSI Guides generated using the reaming axis instead of the drilling axis caused inaccurate glenoid preparation and implant positioning, elongated surgery time, and potential need for revision surgery. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfres/res.cfm?id=224162))

### `MFG-034` — surgical_planning_software (`PRIMARY`)
- **DON'T:** DO NOT allow incompatible implant components to remain selectable for mismatched surgical procedures in planning software without hard compatibility constraints.
- **WHEN:** In orthopedic surgical planning applications where multiple implant materials/geometries (e.g., Pyrocarbon Humeral Heads) and procedure types (e.g., HRS Flex) coexist in the selection catalog.
- **WHY:** Without programmatic exclusion rules pairing implant models to cleared procedures, clinicians can plan and implant mechanically mismatched hardware, altering postoperative joint biomechanics and forcing revision surgery.
- **PROOF:** FDA Recall Z-0737-2027 (BPUE001 - Blueprint Software v4.2.2 and v4.3.1): Pyrocarbon Humeral Heads were erroneously selectable with HRS Flex procedures, risking altered joint biomechanics and revision surgery. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfres/res.cfm?id=224162))

### `MFG-035` — thermal_lethality_line_segregation (`PRIMARY`)
- **DON'T:** Do NOT permit poultry patties to enter a cold Ready-to-Eat sandwich assembly line without an enforced thermal-lethality hold-and-release gate separating uncooked chicken from bun-and-cheese assembly.
- **WHEN:** Running high-throughput cold sandwich assembly combining cooked chicken patties with ambient buns and American cheese.
- **WHY:** Once a chicken patty is placed on a bun with cheese and sealed as an RTE refrigerated sandwich, the factory has no subsequent kill step; any undercooked batch that bypasses cook-verification is permanently locked inside finished consumer packaging.
- **PROOF:** FDA Food Recall H-0293-2027 (Class II): Craft Kitchen, LLC had to recall assembled "Spicy Chicken with American cheese (sandwich on a bun)" Ready-to-Eat units after raw or uncooked chicken reached finished packaged sandwiches. ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=H-0293-2027))

### `MFG-036` — unit_dose_blister_sealing_and_controlled_substances (`PRIMARY`)
- **DON'T:** Do not release unit-dose blister cards of Schedule II controlled substances (Oxycodone HCl 5 mg) without automated in-line seal-integrity/vision verification and calibrated heat/pressure seal controls to prevent weak or nonexistent cavity seals.
- **WHEN:** During lidding/sealing of 10 x 10 unit-dose blister cards packaging Oxycodone Hydrochloride Tablets, USP, 5 mg.
- **WHY:** Weak or absent lidding-to-blister seals fail to retain tablets during transit and hospital handling, causing loose Schedule II opioid tablets to drop out of labeled unit-dose cavities—destroying dose traceability, exposing tablets to moisture, risking missed doses, and creating accidental ingestion or diversion hazards.
- **PROOF:** FDA Drug Recall D-0195-2027 (Class II): American Health Packaging recalled Oxycodone Hydrochloride Tablets, USP, 5 mg, 100 tablets per carton (10 x 10 unit-dose blister cards; carton NDC 68084-354-01, blister card NDC 68084-354-11) due to defective container card seals (weak/nonexistent seals) allowing tablets to fall out of their cavities. ([source](https://www.accessdata.fda.gov/scripts/ires/index.cfm?Product=D-0195-2027))

### `MFG-041` — infant_teether_string_geometry (`PRIMARY`)
- **DON'T:** NEVER manufacture or ship infant pull-string teething toys with silicone strings narrower or longer than mandatory toy standard dimensional limits.
- **WHEN:** When designing sensory or teething toys containing flexible silicone pull cords intended for infants or toddlers (e.g., Model NO. PX40).
- **WHY:** Silicone strings narrower and longer than permitted by the mandatory toy standard can reach the back of a child's throat and become lodged there, creating an acute respiratory distress and deadly choking hazard.
- **PROOF:** CPSC Recall #27161: Majabike 7-in-1 Montessori Baby Teething Toy Set (Model NO. PX40) ([source](https://www.cpsc.gov/Recalls/2027/Majabike-Recalls-Montessori-Baby-Teething-Toy-Sets-Due-to-Risk-of-Serious-Injury-or-Death-from-Choking-Hazard-Violate-Mandatory-Standard-for-Toys))

### `MFG-042` — rotating_tool_date_code_traceability (`PRIMARY`)
- **DON'T:** NEVER release high-RPM circular saw blades onto the market without a permanent stamped week/year date code near the arbor hole.
- **WHEN:** When manufacturing 10-inch 60T or 80T carbide-tooth circular saw blades for table saws and miter saws across multi-week production runs.
- **WHY:** When carbide teeth detach during use and strike operators in the head, face, or eye, any blades lacking a stamped date code near the arbor hole cannot be isolated from the defective manufacturing window (Week <= 37), forcing a blanket recall of over one million undated and affected blades.
- **PROOF:** CPSC Recall #27141: Black & Decker DEWALT 10-inch Circular Saw Blades DWA11060, DWA11080, DWA110CMB (35 detachment reports, 1 permanent vision loss) ([source](https://www.cpsc.gov/Recalls/2027/Black-Decker-Recalls-Over-One-Million-of-Certain-DEWALT-10-Circular-Saw-Blades-Due-to-Risk-of-Serious-Injury-from-Puncture-and-Laceration-Hazards))

### `MFG-043` — youth_atv_suspension_and_brake_light (`PRIMARY`)
- **DON'T:** NEVER ship youth electric ATVs without compliant mechanical suspension systems and functional rear brake lights.
- **WHEN:** When designing or importing 36V 500W electric youth all-terrain vehicles for U.S. consumer distribution.
- **WHY:** Failing mechanical suspension requirements compromises vehicle stability while omitting brake lights reduces visibility of the youth ATV to other vehicles, creating a deadly crash hazard in violation of the federal mandatory ATV safety standard.
- **PROOF:** CPSC Recall #27144: Guangdong Global Lihua Anrli 36V 500W Electric Youth ATVs (Wayfair SKU ARCI1106); duplicated in CPSC Recall #27148 (Funride SKU FNOI1002) ([source](https://www.cpsc.gov/Recalls/2027/Guangdong-Global-Lihua-Technology-Group-Recalls-Anrli-Youth-All-Terrain-Vehicles-ATVs-Due-to-Risk-of-Serious-Injury-or-Death-from-Crash-Hazard-Violate-Mandatory-Standard-for-ATVs))

### `MFG-044` — atv_cpsc_action_plan_gate (`PRIMARY`)
- **DON'T:** DO NOT manufacture, import, sell, or distribute newly assembled or unassembled ATVs in the United States without an approved CPSC ATV action plan.
- **WHEN:** Before manufacturing, importing, selling, or distributing any newly assembled or unassembled youth or adult ATV model in U.S. retail channels.
- **WHY:** Federal ATV regulations mandate a CPSC-approved ATV action plan covering free rider training, safety information dissemination, and age recommendations; omitting this plan renders the product non-compliant upon entry and triggers a mandatory recall with free pick-up and transportation.
- **PROOF:** CPSC Recall #27148: Right Way Light Funride 36V 500W Electric Youth ATVs (Wayfair SKU FNOI1002) ([source](https://www.cpsc.gov/Recalls/2027/Right-Way-Light-Recalls-Funride-Youth-All-Terrain-Vehicles-ATVs-Due-to-Risk-of-Serious-Injury-or-Death-from-Crash-Hazard-Violate-Mandatory-Standard-for-ATVs))

### `MFG-045` — pool_swim_jet_vgba_entrapment (`PRIMARY`)
- **DON'T:** DO NOT manufacture pool swim jets with spoked intake-pulling housings that fail Virginia Graeme Baker Act (VGBA) entrapment protection standards or omit service-life markings.
- **WHEN:** When engineering motorized pool swim jets that draw water through body/rear inlets behind a circular front opening with an eight-spoke plastic wheel insert.
- **WHY:** Non-compliant suction-side geometry and spoked wheel inserts allow swimmers' hair to be pulled into the jet and caught, creating an entrapment and drowning hazard, while omitting VGBA markings, service-life statements, and installation/maintenance manuals violates statutory safety disclosures.
- **PROOF:** CPSC Recall #27152: iGarden P-Series Swim Jets (Models P100, P160, P200, P230, P1100; 1 hair-entrapment report) ([source](https://www.cpsc.gov/Recalls/2027/iGarden-Recalls-Swim-Jets-Due-to-Entrapment-and-Drowning-Hazards-Violate-Virginia-Graeme-Baker-Pool-Spa-Safety-Act))

### `MFG-046` — aluminum_bicycle_weld_headtube_fracture (`PRIMARY`)
- **DON'T:** DO NOT release welded aluminum-alloy full-suspension mountain bike frames without validating fatigue and fracture resistance near the head tube weld.
- **WHEN:** When fabricating aluminum-alloy full-suspension mountain bicycle frames (e.g., small and medium frame sizes) subjected to front-end riding loads.
- **WHY:** A hairline fracture can initiate and propagate near the weld until the head tube separates from the frame, causing catastrophic loss of steering/front-wheel integrity and serious fall injury or death.
- **PROOF:** CPSC Recall #27154: Propain Spindrift 5 AL Aluminum-Alloy Full-Suspension Mountain Bicycles (3 frame-cracking reports, 1 bruising injury) ([source](https://www.cpsc.gov/Recalls/2027/Propain-Recalls-Spindrift-5-AL-Mountain-Bicycles-Due-to-Risk-of-Serious-Injury-or-Death-from-Fall-Hazard%E2%80%AF))

### `MFG-047` — convertible_highchair_seat_tray_gap (`PRIMARY`)
- **DON'T:** NEVER sell convertible multi-mode high chairs without an attached restraint system or with a seat-to-tray opening large enough to admit a child's body.
- **WHEN:** When designing or manufacturing convertible 4-in-1 high chairs that transition between toddler chairs and elevated tray-equipped feeding chairs.
- **WHY:** Without an attached restraint system to keep the child seated upright, a child can slide downward feet-first through the gap between the seat and the tray until their torso passes while their head catches in the opening, causing fatal neck or head entrapment and fall injuries.
- **PROOF:** CPSC Recall #27112 (Harppa 4-in-1 convertible high chairs, Model BHC001; recalled for missing attached restraint system and head entrapment opening between seat and tray) ([source](https://cpsc.gov/Recalls/2027/Harppa-Expands-Recall-of-Convertible-High-Chairs-Due-to-Risk-of-Serious-Injury-or-Death-from-Fall-and-Entrapment-Hazards-Violate-Mandatory-Standard-for-High-Chairs))

### `MFG-048` — climbing_aider_rope_termination (`PRIMARY`)
- **DON'T:** NEVER ship multi-step climbing stick aiders whose step-plate support ropes rely on terminations or rope assemblies that can pull apart or snap under climber weight.
- **WHEN:** When manufacturing load-bearing two-step or three-step tree-climbing stick aiders connected by synthetic support cords (e.g., 3.5 mm rope).
- **WHY:** Cyclic stepping loads and shock loading during tree ascents cause inadequately terminated or undersized support ropes connecting the step plates to pull apart or break mid-climb, dropping the user from elevation onto tree hardware or the ground.
- **PROOF:** CPSC Recall #27117 (Hunt Arsenal MAXX STEP Double and Triple Climbing Stick Aiders, Models 1352 and 1353, serials ending in 26; 23 reports of support rope breaking or pulling apart, including 1 fall requiring leg stitches) ([source](https://cpsc.gov/Recalls/2027/Hunt-Arsenal-Recalls-Climbing-Stick-Aiders-Due-to-Risk-of-Serious-Injury-or-Death-from-Fall-Hazard))

### `MFG-049` — safety_stirrup_upstand_entrapment (`PRIMARY`)
- **DON'T:** NEVER size a breakaway riding stirrup's foot opening or release-arm supporting upstand such that the boot remains wedged even after the hinged release arm opens.
- **WHEN:** When designing hinged safety-release equestrian stirrups, especially scaled-down junior sizes where foot clearance around the upstand is tight.
- **WHY:** During a fall, the outer hinged release arm can actuate and swing open as intended, yet the stationary upstand supporting the hinge combined with a tight foot opening still traps the rider's boot, causing the rider to be dragged by the horse with ankle, wrist, and soft-tissue injuries.
- **PROOF:** CPSC Recall #27115 (LeMieux Junior Vector Balance Stirrups; 13 reports of rider's foot remaining caught after the hinged release arm opened, resulting in riders being pulled by horses and sustaining bruising, scrapes, and wrist/hip/ankle injuries) ([source](https://cpsc.gov/Recalls/2027/LeMieux-Recalls-Childrens-Horseback-Riding-Stirrups-Due-to-Risk-of-Serious-Injury-from-Fall-Hazard))

### `MFG-050` — friction_doorframe_mount_creep (`PRIMARY`)
- **DON'T:** NEVER rely solely on an unbacked expansion-pressure system to hold a body-weight-loaded doorframe training mount in place without positive mechanical safety clamps.
- **WHEN:** When manufacturing doorframe-mounted hangboard or pull-up holders subjected to repeated dynamic body-weight hanging loads across varying trim widths.
- **WHY:** Expansion-based clamping mechanisms lose preload pressure over time due to doorframe compression, vibration, and cyclic loading, allowing the mount to tilt forward abruptly when body weight is applied and detach from the doorway.
- **PROOF:** CPSC Recall #27105 (YY Vertical VerticalBase Hangboard Doorway Mount Holders, ASIN B0FNS2SNSX; 3 reports of assembly tilting forward under body weight or users falling, including 1 injury; remedied with replacement safety clamps) ([source](https://cpsc.gov/Recalls/2027/YY-Vertical-Recalls-VerticalBase-Hangboard-Doorway-Mount-Holders-Due-to-Risk-of-Serious-Injury-or-Death-from-Fall-Hazard))

### `MFG-051` — magnetic_toy_limb_liberation (`PRIMARY`)
- **DON'T:** NEVER house high-powered magnets inside separable toy limbs or pull-apart joints without permanent encapsulation that prevents magnet liberation under child pull forces.
- **WHEN:** When manufacturing articulated or modular magnetic toys (such as stick-figure robots) containing small, high-flux magnets in extremities.
- **WHY:** When children pull the toy's arms or legs apart, unretained high-powered magnets are liberated from the sockets and can be swallowed; once ingested, multiple magnets or a magnet and metal object attract across intestinal walls, causing perforations, bowel twisting, blockage, sepsis, and death.
- **PROOF:** CPSC Recall #27096 (CHE-US Magnetic Robot Toys, package code X004N3MGCB; high-powered magnets in hands and feet liberated when arms and legs were pulled apart) ([source](https://cpsc.gov/Recalls/2027/CHE-US-Recalls-Magnetic-Robot-Toys-Due-to-Risk-of-Serious-Injury-or-Death-from-Magnet-Ingestion-Violate-Mandatory-Standard-for-Toys))

### `MFG-052` — adhesive_magnet_closure_retention (`PRIMARY`)
- **DON'T:** NEVER rely solely on adhesive bonding to secure magnetic closure strips holding high-powered magnets onto flexible polymer dry bags or pouches.
- **WHEN:** When manufacturing watertight flexible plastic bags or pouches that use magnetic top-closure strips exposed to flexing, moisture, and peel forces.
- **WHY:** Repeated opening, flexing, and moisture degrade the adhesive bond between the closure strip and the bag body, causing the strip to detach and release loose magnets that pose a fatal intestinal-perforation ingestion hazard.
- **PROOF:** CPSC Recall #27093 (Fidlock GmbH Hermetic Dry Bags, lot 2409140930201; adhesive closure strips detached, allowing closure magnets to fall out) ([source](https://cpsc.gov/Recalls/2027/Fidlock-GmbH-Recalls-Hermetic-Dry-Bags-Due-to-Risk-of-Serious-Injury-or-Death-from-Magnet-Ingestion-Hazard))

### `MFG-053` — offroad_ev_airborne_brake_lockup (`PRIMARY`)
- **DON'T:** NEVER allow off-road electric vehicle braking or traction firmware to engage or latch brakes while wheel-load and speed telemetry indicate the vehicle is airborne.
- **WHEN:** When developing brake-by-wire, regenerative braking, or stability control firmware for electric recreational off-highway vehicles (ROVs) traversing jumps or rough terrain.
- **WHY:** If braking control logic misinterprets airborne free-wheel deceleration or suspension unload as a braking or slip condition, it locks the wheels mid-air; upon touchdown, the stationary locked tires hit the ground at vehicle speed, causing violent directional loss and crash hazard.
- **PROOF:** CPSC Recall #27091 (Vanderhall MY 2024-2026 Brawley GTS Electric ROVs, VINs ending 5927-6152; 6 reports of braking system unexpectedly locking while airborne, fixed via firmware v8.1.2) ([source](https://cpsc.gov/Recalls/2027/Vanderhall-Recalls-Brawley-GTS-Electric-Recreational-Off-Highway-Vehicles-ROVs-Due-to-Risk-of-Serious-Injury-or-Death-from-Crash-Hazard))

### `MFG-054` — generator_tank_vent_valve_misassembly (`PRIMARY`)
- **DON'T:** NEVER permit assembly of fuel-tank vapor vent or rollover valves without poka-yoke orientation keying and post-assembly flow verification.
- **WHEN:** When assembling sealed gasoline fuel tanks on dual-fuel portable generators exposed to ambient heat and engine vibration.
- **WHY:** Installing a directional vapor-vent valve incorrectly seals off tank venting and traps expanding gasoline vapors, building excessive internal tank pressure that violently ejects the fuel cap or sprays liquid gasoline onto the operator, creating acute fire and burn hazards.
- **PROOF:** CPSC Recall #27087 (Cummins Onan P5000iDF EFI Dual Fuel Portable Generators; 11 reports of fuel discharging and fuel cap ejecting unexpectedly from incorrectly installed vent valves, including 1 operator splashed in the face with fuel) ([source](https://cpsc.gov/Recalls/2027/Cummins-Recalls-Portable-Generators-Due-to-Risk-of-Serious-Injury-from-Fire-and-Burn-Hazards))

### `MFG-055` — playset_torso_pass_head_trap (`PRIMARY`)
- **DON'T:** NEVER manufacture children's playset panels or elevated structures with openings large enough to pass a child's torso yet too narrow to pass a child's head.
- **WHEN:** When designing rigid plastic or composite cutouts, guardrails, and panel gaps in indoor/outdoor children's slide playsets.
- **WHY:** A child can enter an opening feet-first or torso-first only to have their wider skull catch behind the rigid perimeter, suspending or wedging the child by the neck and causing strangulation or severe neck abrasions.
- **PROOF:** CPSC Recall #27066 (Arlopu Slide Playsets, Models KT-CS17 and LY-31; 1 reported entrapment incident resulting in abrasions on a child's neck; remedied with redesigned panels) ([source](https://cpsc.gov/Recalls/2027/Arlopu-Recalls-Slide-Playsets-Due-to-Risk-of-Serious-Injury-and-Death-from-Head-and-Neck-Entrapment-Hazards))

### `MFG-056` — playset_detachable_net_strangulation_loop (`PRIMARY`)
- **DON'T:** NEVER attach playset basketball nets with hooks or openable loops that can unhook from the rim to form a free loop large enough to encircle a child's head.
- **WHEN:** When incorporating miniature basketball hoops onto low-height toddler or child slide playsets accessible from platforms or the ground.
- **WHY:** If a flexible net partially unhooks from a rim attachment point, the detached segment hangs down as a closed cord loop larger than a child's head circumference, creating an immediate neck entanglement and strangulation hazard during play.
- **PROOF:** CPSC Recall #27066 (Arlopu Slide Playsets, Model KT-CS17; basketball nets could come unhooked from the rim and form a loop large enough for a child's head, remedied by redesigned basketball hoops) ([source](https://cpsc.gov/Recalls/2027/Arlopu-Recalls-Slide-Playsets-Due-to-Risk-of-Serious-Injury-and-Death-from-Head-and-Neck-Entrapment-Hazards))

### `MFG-057` — telescoping_ladder_rung_lock_retraction (`PRIMARY`)
- **DON'T:** NEVER ship telescoping ladders with spring-pin rung locks lacking positive full-engagement indicators and lubrication maintenance instructions
- **WHEN:** Manufacturing adjustable multi-position or telescoping ladders that rely on movable locking pins inserted into hollow rung holes on each leg rail
- **WHY:** Dry or binding locking pins can hang up in a partially seated state without obvious visual feedback; once weight is applied to the rail, the unseated pin slips free and the ladder telescopes violently downward under load.
- **PROOF:** CPSC Recall #27067 (Little Giant ladders with Rapid Locks: Adjustable Fortress 2.0, Conquest 2.0, Dark Horse 2.0, Epic, King Kombo XT, Leveler, MegaLite, MegaLite+, Multi, Quantum, Vector); 39 lock-malfunction reports, 25 retraction incidents, 19 injuries including 3 traumatic brain/skull/vision/hearing injuries. ([source](https://www.cpsc.gov/Recalls/2027/Little-Giant-Recalls-Ladders-with-Rapid-Locks-Due-to-Risk-of-Serious-Injury-from-Fall-Hazard))

### `MFG-058` — toy_high_powered_magnet_retention (`PRIMARY`)
- **DON'T:** NEVER encapsulate small high-powered magnets inside plastic toy cubes whose seams or walls can split under play impact
- **WHEN:** Designing children's modular building blocks or cubes containing high-flux discrete magnets small enough to be swallowed
- **WHY:** When a cube cracks or pops open, loose high-powered magnets become accessible for ingestion; once two or more magnets (or metal objects) are swallowed, they attract across adjacent intestinal walls, causing tissue necrosis, perforation, volvulus, obstruction, sepsis, and death.
- **PROOF:** CPSC Recall #27076 (Magnetopia Magnetic Building Cubes and Blocks, models MAT-030 to MAT-040, T009, T025, T076, T078 in sets of 60–200 cubes). ([source](https://www.cpsc.gov/Recalls/2027/Magnetopia-Recalls-Magnetic-Building-Cubes-and-Blocks-Due-to-Risk-of-Serious-Injury-or-Death-from-Magnet-Ingestion-Hazard))

### `MFG-059` — youth_atv_speed_limiter_bypass (`PRIMARY`)
- **DON'T:** NEVER bundle an end-user speed-adjusting module that allows a youth ATV to exceed the mandatory age-tier top speed cap
- **WHEN:** Manufacturing or importing gas-powered youth ATVs (e.g., 110cc vehicles intended for riders aged 6 years and older) governed by federal ATV standards
- **WHY:** Even if the base drivetrain can be restricted, including an adjustable speed-control module lets operators dial maximum speed above the statutory youth limit, creating high-energy crash hazards beyond a young rider's braking and handling envelope and violating mandatory CPSC ATV standards.
- **PROOF:** CPSC Recall #27074 (U.S. Titan Imports Inc. X-Pro Eagle 110cc gas-powered youth ATVs for children 6+ years old); recalled for violating the mandatory federal ATV safety standard. ([source](https://cpsc.gov/Recalls/2027/U-S-Titan-Recalls-X-Pro-Youth-All-Terrain-Vehicles-ATVs-Due-to-Risk-of-Serious-Injury-or-Death-from-Crash-Hazard-Violate-Mandatory-Standard-for-ATVs))

### `MFG-060` — rov_seatbelt_retractor_lockup (`PRIMARY`)
- **DON'T:** NEVER allow unrestricted high-velocity seat belt retraction through a rigid seat guide slot without speed-damping geometry
- **WHEN:** Integrating automatic-retracting seat belts routed through seat-mounted guide slots in recreational off-road vehicles (ROVs)
- **WHY:** Unchecked snap-back velocity during belt release slams the webbing to the full-retract stop at excessive speed, tripping or jamming the retractor mechanism permanently in the locked-retracted state so occupants cannot pull the belt back out to buckle up.
- **PROOF:** CPSC Recall #27064 (Vanderhall North America Model Year 2024–2026 Brawley GTS Electric ROVs, VINs ending 005927–006152); 11 reports of permanent full-retraction lockup, remedied by installing a guide-slot insert to slow retraction speed. ([source](https://www.cpsc.gov/Recalls/2027/Vanderhall-North-America-Recalls-All-Model-Year-2024-2026-Brawley-Electric-Recreational-Off-road-Vehicles-Due-to-Injury-and-Crash-Hazards))

### `MFG-061` — glass_carafe_metal_utensil_microcrack (`PRIMARY`)
- **DON'T:** NEVER supply replaceable thin-walled glass French press carafes without explicit anti-metal-stirrer warnings and a non-marring plastic stirrer
- **WHEN:** Designing hot-beverage brewers (French presses) with replaceable glass carafes subjected to thermal cycling and manual stirring or plunging
- **WHY:** Stirring with metal spoons scores and micro-chips the interior glass surface; under subsequent boiling-water thermal stress and plunger pressure, those surface flaws propagate into sudden catastrophic carafe shatter, spilling scalding liquid onto the user.
- **PROOF:** CPSC Recall #27055 (Bodum USA 5.9 million 8-cup and 12-cup Bistro, Brazil, Caffettiera, Chambord, Crema, Java, Jesper, and Kenya French Press coffee makers); 70 breakage incidents and 48 burn injuries. ([source](https://cpsc.gov/Recalls/2027/Bodum-USA-Recalls-5-9-Million-French-Press-Coffee-Makers-with-Replaceable-Glass-Carafes-Due-to-Risk-of-Serious-Burn-Injury))

### `MFG-062` — sealed_gas_boiler_condensate_dish_overpressure (`PRIMARY`)
- **DON'T:** NEVER place an unreinforced condensate dish inside a sealed-cabinet gas boiler where delayed-ignition pressure pulses can crack it
- **WHEN:** Designing sealed-enclosure residential condensing gas boilers that route condensate through an internal collection dish adjacent to the combustion path
- **WHY:** A delayed ignition pulse cracks the internal condensate dish, breaching combustion containment and allowing unburned fuel gas to accumulate inside the sealed cabinet; subsequent ignition causes an enclosure deflagration that blows the metal front cover off and leaks fire and CO.
- **PROOF:** CPSC Recall #27051 (Ariston NTI FTVN/TFTN and HTP EFTU residential gas boilers); 34 broken condensate dishes, 3 blown-off front covers, and 1 technician jaw fracture. ([source](https://cpsc.gov/Recalls/2027/NTI-and-HTP-Brand-Gas-Boilers-Recalled-Due-to-Risk-of-Serious-Injury-or-Death-from-Fire-Carbon-Monoxide-CO-Poisoning-and-Impact-Hazards-Manufactured-by-Ariston-formerly-NTI-Boilers))

### `MFG-063` — minoxidil_child_resistant_closure_omission (`PRIMARY`)
- **DON'T:** NEVER package 5% topical minoxidil foam, spray, or serum solutions in standard non-child-resistant pump or spray bottles
- **WHEN:** Bottling topical minoxidil products (foam, spray-pump, or dropper/serum dispensers) regulated under the Poison Prevention Packaging Act (PPPA)
- **WHY:** Standard pump-foam and spray-pump closures require no dual-action child-resistant release torque or push-down lock, allowing toddlers to open or actuate the dispenser and ingest cardiovascular-active minoxidil at toxic or lethal doses.
- **PROOF:** CPSC Recall #27058 (RootStim 5% Minoxidil Foam 6 fl. oz. UPC 810169130594, Spray 2 fl. oz. UPC 810169301005, and Serum 4 fl. oz. UPC 810169301012); recalled for violating the Poison Prevention Packaging Act. ([source](https://cpsc.gov/Recalls/2027/RootStim-Recalls-Minoxidil-Hair-Regrowth-Treatment-Bottles-Due-to-Risk-of-Serious-Injury-or-Death-from-Child-Poisoning-Violate-Mandatory-Standard-for-Child-Resistant-Packaging))

### `MFG-064` — high_chair_passive_restraint_omission (`PRIMARY`)
- **DON'T:** NEVER ship a convertible high chair with a feeding tray that lacks a fixed passive crotch restraint between seat and tray
- **WHEN:** Engineering infant high chairs (including convertible chair-and-table designs) equipped with a front feeding tray
- **WHY:** Without a rigid passive crotch post/restraint bridging the seat pan and underside of the tray, an infant whose active harness is loose or unbuckled can slide feet-first through the gap between tray and seat, resulting in fatal neck entrapment or an elevated fall.
- **PROOF:** CPSC Recall #27040 (Costway convertible high chairs converting to table-and-chair sets); recalled for violating the mandatory federal high chair safety standard. ([source](https://www.cpsc.gov/Recalls/2027/Costway-Recalls-Convertible-High-Chairs-Due-to-Risk-of-Serious-Injury-or-Death-from-Entrapment-and-Fall-Hazards-Violate-Mandatory-Standard-for-High-Chairs))

### `MFG-065` — pcp_air_rifle_uncommanded_bolt_discharge (`PRIMARY`)
- **DON'T:** NEVER design a pre-charged pneumatic (PCP) select-fire air rifle trigger/sear assembly that can release during bolt closure prior to full cocking
- **WHEN:** Designing semi-auto/full-auto pre-charged pneumatic (PCP) pellet rifles with manual bolt cycling and rotary magazine feeds
- **WHY:** If the trigger/sear geometry fails to positively intercept the hammer/striker when the bolt is released short of full cock, releasing the bolt snaps the action forward into an immediate uncommanded discharge while the user's hand is still on the charging mechanism.
- **PROOF:** CPSC Recall #27025 (HatsanUSA Blitz and Blitz 777 select-fire PCP air rifles in .22, .25, and .30 calibers sold Feb 2020–Mar 2026); 1 accidental misfire reported, remedied via full trigger assembly replacement. ([source](https://cpsc.gov/Recalls/2027/HatsanUSA-Recalls-Blitz-Air-Rifles-Due-to-Risk-of-Serious-Injury-or-Death-from-Projectile-Hazard))

### `MFG-066` — double_wall_glass_loose_infill_fracture (`PRIMARY`)
- **DON'T:** NEVER seal loose hard mineral or crystal chips inside the void between inner and outer layers of thin glass drinkware
- **WHEN:** Manufacturing decorative double-walled glass drinking cups containing loose solid stones, crystals, or particulates between glass shells
- **WHY:** During normal tilting, setting down, or thermal expansion, loose hard crystal chips rattle against and point-load the thin inner glass wall from the concealed cavity, fracturing glass shards directly into the user's beverage and creating ingestion/laceration hazards.
- **PROOF:** CPSC Recall #27026 (Loving Thyself Rocks Crystal Glass Cups, 3.5 x 3 inches, sold with 25 stone-chip varieties); 1 report of broken glass appearing inside the cup while drinking. ([source](https://cpsc.gov/Recalls/2027/Loving-Thyself-Rocks-Recalls-Crystal-Glass-Cups-Due-to-Risk-of-Serious-Injury-from-Ingestion-and-Laceration-Hazards))

### `MFG-067` — bicycle_front_axle_locknut_vibration_backoff (`PRIMARY`)
- **DON'T:** NEVER rely on unretained front hub/axle lock nuts without positive anti-loosening retention on off-road gravel bicycles
- **WHEN:** Assembling front wheel retention hardware on multi-terrain gravel and road bicycles exposed to sustained cyclic road/gravel vibration
- **WHY:** Cyclic lateral and impact loads on gravel terrain gradually back off insufficiently locked front hub/axle lock nuts, allowing front-wheel clamping preload to drop until the wheel wobbles or dislodges completely mid-ride.
- **PROOF:** CPSC Recall #27017 (Decathlon America Van Rysel GRVL AF bicycles: models 8911304, 8911305, 8911308, and 8929130). ([source](https://www.cpsc.gov/Recalls/2027/Decathlon-America-Recalls-Van-Rysel-GRVL-AF-Bicycles-Due-to-Risk-of-Serious-Injury-or-Death-from-Crash-Hazard))

### `MFG-068` — walk_behind_mower_debris_ignition_pocket (`PRIMARY`)
- **DON'T:** NEVER leave unshielded cavities or airflow dead-zones around hot motor and exhaust housings on walk-behind trimmer mowers
- **WHEN:** Designing deck shrouds, motor mounts, and cutter-head cowlings on gas walk-behind string trimmer mowers operating in tall dry vegetation
- **WHY:** High-velocity shredded grass and dry chaff pack into unbaffled pockets adjacent to hot engine/exhaust surfaces, where prolonged conductive and radiant heat dries and auto-ignites the compacted debris during operation.
- **PROOF:** CPSC Recall #27016 (DR Power Equipment Pilot and Premier walk-behind trimmer mowers, models T4X1076DMN/DMNR/DMNSD, T4X1176DMN/DMN-1/DMNR, TR43076DMN/DMNR); 19 fire incidents and 2 burn injuries. ([source](https://www.cpsc.gov/Recalls/2027/DR-Power-Equipment-Recalls-Pilot-and-Premier-Trimmer-Mowers-Due-to-Risk-of-Serious-Injury-or-Death-from-Fire-and-Burn-Hazards))

### `MFG-069` — propane_fireplace_lava_rock_spalling_ignition (`PRIMARY`)
- **DON'T:** NEVER supply unvetted or moisture-retaining lava rocks with propane conversion burners installed inside wood/charcoal fire pits
- **WHEN:** Packaging decorative lava rocks as burner media for outdoor propane conversion inserts operating over direct gas flames
- **WHY:** Improperly selected or contaminated porous lava rocks trap moisture or combustible residues and suffer extreme localized thermal gradients over concentrated propane jets, causing the rocks to ignite and violently explode into shrapnel.
- **PROOF:** CPSC Recall #27021 (Snow Peak Takibi propane insert and lava rocks, model ST-332-US for Pack & Carry Fireplace L ST-032 and XL ST-034); 1 report of lava rocks exploding with property damage, remedied by replacing only the lava rocks. ([source](https://www.cpsc.gov/Recalls/2027/Snow-Peak-Recalls-Propane-Fireplace-Inserts-and-Lava-Rocks-Due-to-Risk-of-Serious-Injury-or-Death-from-Burn-and-Fire-Hazards))

### `MFG-070` — magnet_retention_non_toy_medals (`PRIMARY`)
- **DON'T:** NEVER retain high-powered magnets in consumer challenge medals or commemorative hardware using joints or adhesives that can separate during routine handling.
- **WHEN:** When incorporating high-powered magnets into non-toy consumer awards or promotional merchandise accessible to households with children.
- **WHY:** High-powered magnets that detach from the medal body violate the mandatory safety standard for magnets and become ingestible; if two or more magnets or a magnet and metal object are swallowed, magnetic attraction across digestive tissue causes intestinal perforations, twisting, blockage, blood poisoning, and death.
- **PROOF:** CPSC Recall #27022 (2026-10-08): The Conqueror Avengers Infinity Gauntlet medals violated the mandatory safety standard for magnets, with three firm-received reports of high-powered magnets detaching. ([source](https://www.cpsc.gov/Recalls/2027/The-Conqueror-Recalls-Avengers-Medals-Due-to-Risk-of-Serious-Injury-or-Death-from-Magnet-Ingestion-Violate-Mandatory-Standard-for-Magnets))

### `MFG-071` — water_bead_toy_expansion_limit (`PRIMARY`)
- **DON'T:** NEVER fill squeezable or translucent children's toys with superabsorbent water beads whose hydrated expansion exceeds the mandatory toy safety size limit.
- **WHEN:** When manufacturing gel- or liquid-filled squishy novelty toys (such as dumpling or squeeze-ball toys) containing internal water beads for squeezing or throwing.
- **WHY:** Squeezing, biting, or shell failure liberates the water beads; if a child ingests an oversized expanding bead, it creates choking and intestinal obstruction hazards inside the body, causing severe discomfort, vomiting, dehydration, and risk of death while violating the mandatory toy safety standard.
- **PROOF:** CPSC Recall #27003 (2026-10-01): ABC Trading recalled Squishy Dumpling (model 3655) and Crazy Squib Ball (model 3984) toys after internal water beads expanded larger than permitted under the mandatory toy standard. ([source](https://www.cpsc.gov/Recalls/2027/ABC-Trading-Recalls-Squishy-Toys-Due-to-Risk-of-Serious-Injury-or-Death-from-Water-Bead-Ingestion-Violate-Mandatory-Standard-for-Toys))

### `MFG-072` — cargo_ebike_two_bolt_seatpost_clamp (`PRIMARY`)
- **DON'T:** NEVER field a two-bolt saddle-seat post clamping assembly whose front bolt lacks sufficient fatigue and wear margin for cargo electric bike rider loads.
- **WHEN:** When specifying two-bolt aluminum seat post clamps for heavy-frame cargo electric bikes (e.g., Family, Shorty, Cargo L/XL, and Tender 1000/1500 configurations).
- **WHY:** Repeated riding loads and saddle-post connection wear concentrate stress on the front bolt of the two-bolt clamp; fracture or damage to that front bolt causes the saddle to suddenly come loose on the post, creating an acute rider fall hazard.
- **PROOF:** CPSC Recall #27004 (2026-10-01): Gazelle USA recalled Urban Arrow cargo electric bikes with two-silver-bolt seat posts after receiving nine reports of damage or wear to the saddle-seat post connection and front bolt breakage risk. ([source](https://www.cpsc.gov/Recalls/2027/Gazelle-USA-Recalls-Urban-Arrow-Cargo-Electric-Bikes-Due-to-Fall-Hazard))

### `MFG-073` — grill_brush_wire_bristle_detachment (`PRIMARY`)
- **DON'T:** NEVER construct grill-cleaning scrub brushes with small metal wire bristles retained in a manner that allows bristles to shed onto grates during scraping.
- **WHEN:** When manufacturing handheld or long-handle steel-fiber and stainless-steel wire-bristle brushes (including multi-head or scraper models) for BBQ grill grate cleaning.
- **WHY:** Mechanical scraping against hot, rough grill grates detaches small wire bristles from the brush head; loose bristles cling to the grate or transfer onto cooked food, creating an ingestion hazard that can cause serious internal injuries requiring surgery.
- **PROOF:** CPSC Recall #27010 (2026-10-01): Walmart recalled over 4.4 million Expert Grill metal wire bristle brushes (models EX5607031616002, EX5607031616003, XG1310700206, XG1136178597003, and XG1410700124) due to bristle detachment and ingestion risk. ([source](https://www.cpsc.gov/Recalls/2027/Walmart-Recalls-Over-4-4-Million-Expert-Grill-Brushes-Due-to-Ingestion-Hazard))

### `MFG-074` — returned_device_failure_analysis (`PRIMARY`)
- **DON'T:** NEVER conclude an infusion pump system did not over-deliver solely because an isolated bench leak test on a returned reservoir passes.
- **WHEN:** During post-market failure analysis of closed-loop insulin infusion complaints where the pump unit and original infusion set were not returned.
- **WHY:** Testing an open/used reservoir's O-rings, stopper groove, and transfer guard with a fresh infusion set and reference test pump only isolates passive reservoir leaks and leaves active Auto Mode delivery commands, motor drive faults, and original set-interface failures completely unverified.
- **PROOF:** FDA MAUDE MDR 2032227-2020-110177: patient experienced 40 mg/dL and 56 mg/dL blood glucose with insulin squirting from the set in Auto Mode; lab passed DOP114-811 basal/bolus and pre-fill leak tests on the returned reservoir using a new infusion set and reference Paradigm pump, while the incident pump had not been returned. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10000010))

### `MFG-075` — implantable_lead_mechanical_fixation (`PRIMARY`)
- **DON'T:** DO NOT ship or certify pacemaker lead anchoring sleeves whose suture-retention interface permits axial slip under venous traction.
- **WHEN:** In permanent transvenous RV or RA pacing leads secured at the venous entry site during the first 5 weeks post-implant before tissue ingrowth stabilizes the lead.
- **WHY:** A loose anchoring sleeve fails to lock the lead body axially against repetitive cardiac and upper-extremity motion, allowing the distal electrode to migrate backward out of the right ventricle into the superior vena cava and causing simultaneous pacing and sensing failure.
- **PROOF:** FDA MAUDE MDR 2649622-2020-08298: five weeks post-implant, a drug-eluting RV pacemaker lead exhibited pacing failure, sensing failure, and dislodgement; X-ray confirmed the lead had pulled up into the superior vena cava (SVC) due to a loose anchoring sleeve. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10000036))

### `MFG-076` — explant_damage_triage (`PRIMARY`)
- **DON'T:** NEVER attribute post-explant mechanical deformities on returned pacing leads to manufacturing or pre-explant failure without ruling out extraction trauma.
- **WHEN:** During returned-goods laboratory inspection of permanent pacemaker leads explanted for acute (day-1) dislodgement, high thresholds, and loss of capture.
- **WHY:** Surgical traction and tools used during lead explantation introduce visible mechanical damage onto otherwise defect-free leads; conflating explant trauma with manufacturing defects corrupts root-cause CAPA while acute dislodgement alone explains high impedance and loss of capture.
- **PROOF:** FDA MAUDE MDR 2649622-2020-08301: an RV lead dislodged 1 day post-implant with high thresholds, loss of capture, and high impedance; returned-lead analysis found no manufacturing anomalies and attributed visible defects to apparent explant damage. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10000055))

### `MFG-077` — biofouling_artifact_screening (`PRIMARY`)
- **DON'T:** DO NOT evaluate electrical continuity or surface anomalies on explanted low-voltage pacing electrodes before accounting for biological encapsulation.
- **WHEN:** When performing returned-product failure analysis on permanent pacemaker leads explanted weeks after implantation for loss of capture.
- **WHY:** Explanted distal low-voltage electrodes arrive coated in blood and adherent body tissue; uncleaned biological deposits alter surface inspection and contact resistance measurements, masking whether loss of capture stemmed from chamber pull-out or an intrinsic electrode defect.
- **PROOF:** FDA MAUDE MDR 2649622-2020-08302: an RV lead pulled out of the RV chamber approximately 6 weeks post-implant causing complete loss of capture; returned analysis found no device anomalies, with the distal low-voltage electrode covered in blood and body tissue. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10000068))

### `MFG-078` — active_fixation_helix_protection (`PRIMARY`)
- **DON'T:** NEVER omit protective distal tip shrouding or torque-limiting insertion controls on active-fixation pacemaker leads with exposed helices.
- **WHEN:** During manufacturing packaging, introducer passage, and surgical implantation of permanent right atrial active-fixation pacing electrodes.
- **WHY:** An unprotected distal helix is susceptible to extrinsic bending forces during implant handling; once deformed at implant, the helix fails to maintain stable myocardial contact and electrical coupling, producing immediate post-operative variable sensing and undersensing.
- **PROOF:** FDA MAUDE MDR 2649622-2020-08307: post-operatively an RA lead exhibited variable and undersensing; returned full-lead analysis confirmed the helix was extrinsically bent with visual evidence of damage at implant. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10000109))

### `MFG-079` — generator_changeout_lead_verification (`PRIMARY`)
- **DON'T:** NEVER clear an indwelling pacemaker lead for reuse during a low-battery generator replacement based solely on gross visual inspection in the pocket.
- **WHEN:** During pulse generator end-of-life replacement procedures when the patient has a history of unexplained irregular heart rhythms or suspected lead degradation.
- **WHY:** Micro-fractures in internal conductors or hairline insulation cracks inside the lead body are visually indistinguishable at the pocket exposure site; connecting a new generator to a compromised lead perpetuates intermittent pacing and sensing arrhythmias despite an apparently intact exterior.
- **PROOF:** FDA MAUDE MW5005538: after a Sensia S.R. pacemaker replacement for low battery, the patient continued experiencing irregular heart rhythms dating back to 2000-2001; the physician suspected a fractured or cracked lead even though it looked in OK condition during the procedure. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1000014))

### `MFG-080` — implantable_pump_geartrain_contamination (`PRIMARY`)
- **DON'T:** DO NOT close an implantable infusion pump motor-stall investigation as no-fault-found based solely on telemetry logs and absence of EMI exposure.
- **WHEN:** When a programmable implantable drug pump logs unprovoked motor stalls in the absence of electromagnetic interference (EMI) or external magnetic fields.
- **WHY:** Microscopic manufacturing or drug-pathway residue inside the sealed motor gear train creates intermittent mechanical binding that leaves no external fault trace in pump logs; only destructive teardown of the gear train exposes the physical contaminant.
- **PROOF:** FDA MAUDE MDR 3004209178-2020-07710: an implantable baclofen pump (2000 mcg/mL at 1008.2 mcg/day) logged repeated motor stalls with no EMI exposure and no initial cause determined until destructive analysis identified residue in the motor gear train. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10000153))

### `MFG-081` — transient_motor_stall_escalation (`PRIMARY`)
- **DON'T:** NEVER defer explant or classify a logged implantable drug-pump motor stall as resolved simply because the motor self-recovers before surgery.
- **WHEN:** In programmable implantable infusion pumps delivering critical continuous therapy such as intrathecal baclofen when logs show a prior motor stall followed by spontaneous resumption.
- **WHY:** Mechanical gear-train binding from internal residue can transiently free up and resume pumping hours later, creating a false recovery; because the physical obstruction remains inside the sealed pump, a second stall will recur and precipitate life-threatening drug withdrawal.
- **PROOF:** FDA MAUDE MDR 3004209178-2020-07710: pump logs showed a motor stall at 10:30 AM and spontaneous recovery at 3:00 AM the next day, prompting consideration to hold off replacement; the patient subsequently developed baclofen withdrawal requiring oral hospital management and the pump alarmed and stalled again before replacement. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10000153))

### `MFG-082` — lead_insulation_cut_sensitivity (`PRIMARY`)
- **DON'T:** DO NOT ship permanent pacing leads with outer insulation formulations or thickness profiles that lack nick-resistance against surgical handling tools.
- **WHEN:** During surgical pocket closure, anchoring, or tunneling of permanent transvenous RV pacemaker leads exposed to sharp instruments or tight ligatures.
- **WHY:** Even a localized extrinsic cut through the outer polymer jacket allows conductive blood ingression into the inner lead structure, creating shunt paths and intermittent conductor noise that manifest electrically as short sensing intervals and elevated impedance.
- **PROOF:** FDA MAUDE MDR 3008973940-2020-00981: an RV lead exhibited noise with short intervals and increased impedance requiring explant; returned-lead analysis revealed an extrinsic cut breaching the outer insulation with blood ingression and visual evidence of damage at implant. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10000155))

### `MFG-083` — pediatric_lead_axial_strain_relief (`PRIMARY`)
- **DON'T:** NEVER design or implant multi-decade permanent pacing leads without sufficient axial slack and tensile strain relief to accommodate somatic patient growth.
- **WHEN:** In permanent cardiac leads implanted in pediatric or growing patients expected to remain indwelling over multi-year or multi-decade lifespans.
- **WHY:** As skeletal and thoracic dimensions expand over years, a lead anchored at both the venous pocket and cardiac chamber undergoes continuous axial tension until conductor fatigue or tensile overload fractures the wire, yielding high and undefined impedance readings.
- **PROOF:** FDA MAUDE MDR 2649622-2020-08309: an 0157 RA lead implanted in 2002 exhibited high and undefined impedance readings approximately 18 years later; X-ray confirmed that as the patient grew, the lead stretched to the point of fracture, requiring capping and replacement. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10000159))

### `MFG-084` — perforation_low_impedance_signature (`PRIMARY`)
- **DON'T:** NEVER assume cardiac lead dislodgement or perforation always presents with high impedance or limit diagnostic fault-trees to open-circuit alarms.
- **WHEN:** During post-market telemetry monitoring and diagnostic algorithm design for active-fixation atrial leads (such as 5076-58) beyond the acute implant window.
- **WHY:** When a lead tip perforates thin atrial wall tissue and dislodges, the electrode exits the higher-resistivity myocardial interface into lower-resistivity blood or pericardial fluid, producing an unexpected drop to low impedance alongside mechanical dislodgement.
- **PROOF:** FDA MAUDE MDR 3008973940-2020-00983: approximately 2 years after implant of a W2DR01 IPG and 5076-58 RA lead, the patient experienced cardiac perforation while the RA lead exhibited low impedance and dislodgement, necessitating explant and replacement. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10000183))

### `MFG-085` — coupled_hardware_fault_silent_alarm (`PRIMARY`)
- **DON'T:** NEVER couple an infusion pump's audible alarm driver to the same hardware power or logic rail that fails during a hardware low-level fault.
- **WHEN:** In closed-loop or continuous insulin infusion pumps when an unrecoverable hardware low-level fault occurs during active basal or bolus insulin therapy.
- **WHY:** If a hardware low-level fault silences the audible buzzer simultaneously, the patient receives no acoustic warning of pump malfunction or misdelivery, delaying intervention until severe hypoglycemia (such as 30 mg/dL) causes hospitalization.
- **PROOF:** FDA MAUDE MDR 2032227-2020-110287: a patient using a 640G insulin infusion pump was hospitalized with 30 mg/dL blood glucose after the device alarmed a hardware low-level fault while making no audible sound. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10000366))

### `MFG-086` — cross_market_platform_mdr_surveillance (`PRIMARY`)
- **DON'T:** NEVER exclude non-US marketed medical device SKUs from US 21 CFR Part 803 MDR evaluation and CAPA when they share core platform architecture with US-cleared models.
- **WHEN:** In global medical device quality systems where an OUS-only model (such as 640G) shares hardware or software lineage with a US-marketed sibling (such as Paradigm Real-Time).
- **WHY:** FDA Medical Device Reporting rules treat serious injuries on architecturally similar foreign devices as reportable events; omitting OUS field failures triggers FDA Warning Letters, mandatory retrospective MDR reviews, and cross-platform recall actions.
- **PROOF:** FDA MAUDE MDR 2032227-2020-110287: filed under retrospective review and remediation for an FDA Warning Letter (updated H9: Z-0958-2020) on a non-US 640G insulin pump because the device is similar to the US-marketed Paradigm Real-Time pump. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10000366))

### `MFG-087` — cardiac_lead_sensing_diagnostics (`PRIMARY`)
- **DON'T:** NEVER leave an implanted RV pacing lead unmitigated in service after intermittent short V-V intervals and chest pain are logged without ruling out impending sensing failure.
- **WHEN:** Post-implant follow-up or remote telemetry review of an RV/RA pacemaker electrode when non-physiological short V-V intervals appear alongside patient chest pain.
- **WHY:** Early sensing chatter or intermittent conductor/insulation micro-disruptions manifesting as short V-V intervals can progress to complete ventricular under-sensing, failing to detect lethal arrhythmias and precipitating unmitigated ventricular fibrillation and cardiac arrest.
- **PROOF:** FDA MAUDE 2649622-2020-08317 (MPRI RV/RA pacemaker electrode): patient experienced chest pain and short ventricular-to-ventricular intervals while the lead remained in use, later suffering ventricular fibrillation, cardiac arrest, and RV under-sensing. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10000367))

### `MFG-088` — pacing_lead_polarity_fallback (`PRIMARY`)
- **DON'T:** NEVER treat an automatic pacing polarity switch triggered by high impedance as a durable long-term hardware remediation when capture thresholds are simultaneously rising.
- **WHEN:** Field telemetry or clinical interrogation of a permanent pacemaker electrode showing rising impedance, out-of-range high impedance, an automated polarity switch, and elevated capture thresholds.
- **WHY:** Automatic polarity switching only bypasses a compromised ring or outer conductor path temporarily; concurrent threshold elevation and impedance spikes indicate progressive structural or electrode-interface failure that forces eventual surgical capping and replacement.
- **PROOF:** FDA MAUDE 2649622-2020-08318 (MPRI permanent pacemaker electrode): RV lead exhibited rising impedance, high impedance, polarity switch, and threshold increase before ultimately requiring surgical capping and replacement. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10000368))

### `MFG-089` — infusion_pump_telemetry_persistence (`PRIMARY`)
- **DON'T:** NEVER store infusion pump event timestamps and fault logs in memory structures that corrupt upon extended power loss without battery-backed integrity protection.
- **WHEN:** Designing non-volatile diagnostic history and event-timestamp logging (e.g., THDS-readable logs) for wearable insulin infusion pumps subject to prolonged customer storage without power.
- **WHY:** Extended unpowered periods trigger power-loss alarms (such as A47) that corrupt stored history files, rendering post-market quality engineers unable to verify reported event dates or reconstruct motor error sequences during RMA root-cause investigation.
- **PROOF:** FDA MAUDE 2032227-2020-110293 (Medtronic Puerto Rico Operations insulin infusion pump): device returned for a motor error alarm logged A47 power-loss alarms in its THDS history download, which corrupted the file and prevented confirming the reported event date. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10000394))

### `MFG-090` — medical_device_rma_inspection (`PRIMARY`)
- **DON'T:** NEVER clear a returned infusion pump as defect-free solely because automated fluidic bench tests pass without performing structural visual inspection of load-bearing polymer housings.
- **WHEN:** Post-market failure analysis of returned insulin infusion pumps flagged for motor error alarms that pass displacement, rewind, occlusion, prime, and excessive no-delivery bench tests.
- **WHY:** Automated fluidic bench tests verify drivetrain delivery under controlled fixtures while missing external mechanical fractures (such as cracked belt clip slots and cracked reservoir compartments) that compromise mechanical alignment or housing integrity during field use.
- **PROOF:** FDA MAUDE 2032227-2020-110293 (Medtronic insulin infusion pump): returned pump passed displacement, rewind, basic/standard occlusion, prime/A33, and excessive no-delivery tests, yet visual inspection revealed a cracked belt clip slot and cracked reservoir housing. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10000394))

### `MFG-091` — implantable_pump_dose_commissioning (`PRIMARY`)
- **DON'T:** NEVER initialize a newly implanted replacement infusion pump and catheter at the escalated drug rate programmed prior to explanting an occluded catheter.
- **WHEN:** Surgical replacement of an implantable programmable infusion pump (delivering morphine/baclofen) and catheter following poor pain control, spasticity, and an occluded catheter confirmed by dye study.
- **WHY:** Clinicians frequently escalate programmed flow rates to compensate for worsening symptoms caused by progressive catheter occlusion; transferring that elevated rate directly to a patent replacement catheter delivers a sudden toxic bolus, precipitating acute overdose, stroke, and vision loss.
- **PROOF:** FDA MAUDE 6000030-2008-00715 (Rice Creek Mfg programmable implanted pump): after a dye study confirmed catheter occlusion (unable to aspirate), a replacement pump and catheter were implanted and turned on at the prior high dose, causing patient stroke and vision loss. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1000040))

### `MFG-092` — catheter_failure_analysis_sampling (`PRIMARY`)
- **DON'T:** NEVER extrapolate a passing bench test on a short proximal catheter stub to exonerate the full implanted catheter system when in-vivo aspiration failed prior to explant.
- **WHEN:** Post-market laboratory investigation of an implantable infusion system where only a proximal connector segment is returned after an in-vivo catheter dye study failed aspiration.
- **WHY:** Occlusions, kinks, or positional obstructions frequently occur distal to the proximal connector or depend on in-situ reclining/anatomical geometry; testing only a 3.2 cm proximal stub yields false-negative acceptable results that mask actual delivery failure.
- **PROOF:** FDA MAUDE 6000030-2008-00715 (Rice Creek Mfg implanted pump): in-vivo catheter dye study confirmed occlusion with inability to aspirate, yet final device analysis tested only 3.2 cm of proximal catheter with pump connector and reported acceptable testing. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=1000040))

### `MFG-093` — hemodynamic_lead_failure_triage (`PRIMARY`)
- **DON'T:** NEVER rely on lead reprogramming alone to restore pacing in a hemodynamically unstable patient when loss of capture coincides with a sudden impedance spike.
- **WHEN:** Acute clinical presentation of bradycardia, nausea, and hemodynamic instability with pacemaker interrogation showing high thresholds, loss of capture, and an impedance spike on the RV lead.
- **WHY:** A simultaneous impedance spike and total loss of capture indicates an open circuit, conductor fracture, or severe interface separation rather than physiological threshold drift; pulse-width or voltage reprogramming cannot bridge a broken circuit and delays mandatory explant.
- **PROOF:** FDA MAUDE 2649622-2020-08319 (MPRI RV/RA pacemaker electrode): patient presented unstable with bradycardia and nausea alongside high thresholds, no capture, and a spike in impedance; initial reprogramming failed and the lead was explanted and replaced. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10000429))

### `MFG-094` — pacemaker_noise_oversensing_inhibition (`PRIMARY`)
- **DON'T:** NEVER permit unattenuated high-frequency lead noise on an atrial sensing channel to continuously inhibit scheduled pacing without noise-reversion safety fallback.
- **WHEN:** Sensing front-end and firmware algorithm design for permanent pacemaker atrial leads exposed to intermittent mechanical or electrical noise artifacts.
- **WHY:** When analog/digital sensing filters misclassify non-physiological lead noise as intrinsic P-waves, demand-mode pacing logic inhibits therapy delivery, inducing prolonged pacing inhibition until the defective lead is surgically abandoned and replaced.
- **PROOF:** FDA MAUDE 2124215-2020-09301 (Boston Scientific permanent pacemaker electrode): right atrial lead exhibited oversensed noise that directly caused pacing inhibition, requiring surgical abandonment and replacement. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10000631))

### `MFG-095` — myocardial_perforation_diagnostics (`PRIMARY`)
- **DON'T:** NEVER assume high pacing thresholds and loss of capture paired with abdominal discomfort reflect benign exit block without imaging for myocardial lead perforation.
- **WHEN:** Post-implant follow-up of a right ventricular pacemaker electrode exhibiting elevated pacing thresholds, loss of capture, and new abdominal discomfort.
- **WHY:** Dislodged lead tips can mechanically perforate the right ventricular wall and migrate toward the diaphragm, producing extracardiac abdominal symptoms while losing myocardial capture; failing to image delays perforation intervention.
- **PROOF:** FDA MAUDE 2124215-2020-09305 (Boston Scientific RV pacemaker electrode): lead showed high thresholds and loss of capture after hospital admission for abdominal discomfort; X-ray confirmed the RV lead dislodged, perforated the heart, and sat near the diaphragm. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10000632))

### `MFG-096` — lead_dislodgement_impedance_masking (`PRIMARY`)
- **DON'T:** NEVER use stable pacing impedance as proof that a newly implanted lead has maintained myocardial wall contact when intrinsic signal amplitude drops and capture fails.
- **WHEN:** Post-implant electrical assessment of a recently placed RV lead showing loss of capture and decreased intrinsic R-wave amplitude alongside normal, stable pacing impedance.
- **WHY:** Lead micro-dislodgement or local myocardial tissue changes preserve a conductive blood-pool/tissue path (keeping impedance stable) while decoupling the electrode tip from excitable myocardium, causing persistent capture failure even after attempted repositioning.
- **PROOF:** FDA MAUDE 2124215-2020-09215 (Boston Scientific RV lead): newer implanted RV lead exhibited loss of capture and decreased intrinsic amplitude while pace impedance remained stable; repositioning failed to resolve threshold loss and the lead required removal and replacement. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10000636))

### `MFG-097` — implantable_ipg_capacitor_leakage (`PRIMARY`)
- **DON'T:** NEVER omit leakage-current screening and long-term dielectric stability qualification on low-voltage capacitors even in low-power, non-CRT bradycardia pacemakers.
- **WHEN:** Component selection, incoming QA, and power-budget validation for implantable non-CRT pulse generators using low-voltage capacitors on battery-coupled rails.
- **WHY:** Compromised low-voltage capacitors develop a persistent high-current leakage path that drains primary lithium batteries far above quiescent design budgets, causing premature battery depletion and early surgical explant despite normal pacing load.
- **PROOF:** FDA MAUDE 2124215-2020-09189 (Boston Scientific non-CRT pacemaker): QA lab analysis of returned device confirmed a high-current condition associated with low-voltage capacitors that caused increased power consumption and premature battery depletion requiring explant. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10000652))

### `MFG-098` — icd_capacitor_power_architecture (`PRIMARY`)
- **DON'T:** NEVER tie low-voltage fast-charge capacitors directly to an implantable defibrillator battery rail without leakage isolation or early-drift fault detection.
- **WHEN:** Power electronics design for ICD high-voltage charging stages that rely on low-voltage capacitors connected to the primary battery to facilitate fast charge times.
- **WHY:** Time-dependent dielectric degradation in a battery-connected low-voltage capacitor creates continuous parasitic current drain that exhausts battery capacity faster than projected, triggering low-voltage alerts (Code 1003) and forcing premature device explant.
- **PROOF:** FDA MAUDE 2124215-2020-09176 (Boston Scientific ICD): QA analysis confirmed Code 1003 low-voltage alert caused by a compromised low-voltage capacitor connected to the battery for HV fast-charging, creating high current drain and premature depletion. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10000653))

### `MFG-099` — postmarket_advisory_lot_scoping (`PRIMARY`)
- **DON'T:** NEVER restrict field safety advisories or Code 1003 battery-drain screening strictly to older legacy product subsets when newer builds retain the susceptible capacitor topology.
- **WHEN:** Post-market quality engineering and field corrective action scoping after identifying time-dependent low-voltage capacitor leakage in legacy implantable device families (e.g., Cognis/Teligen).
- **WHY:** Excluding non-advisory serial ranges from monitoring creates blind spots where unflagged devices experience identical capacitor high-current drain and Code 1003 premature battery depletion, necessitating unplanned explants.
- **PROOF:** FDA MAUDE 2124215-2020-09176 (Boston Scientific ICD): unit suffered the exact Cognis/Teligen compromised low-voltage capacitor Code 1003 premature battery depletion despite explicitly not being included in the advisory population. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10000653))

### `MFG-100` — arrhythmia_detection_impedance_gating (`PRIMARY`)
- **DON'T:** NEVER allow ICD atrial tachyarrhythmia counters (ATR) to store or act on rapid sensed events without cross-checking for out-of-range lead impedance (> 3000 ohms).
- **WHEN:** Firmware arrhythmia discrimination and diagnostic episode storage on ICDs paired with bipolar or unipolar right atrial pacing leads.
- **WHY:** A fractured or poorly seated lead with impedance exceeding 3000 ohms generates high-frequency make-break electrical noise that the sensing amplifier misreads as rapid atrial depolarization, polluting device diagnostics with false Atrial Tachy Response (ATR) episodes.
- **PROOF:** FDA MAUDE 2124215-2020-09216 (Boston Scientific RA lead with ICD): lead exhibited high out-of-range impedance > 3000 ohms, oversensing, and noise, causing the ICD to store false Atrial Tachy Response (ATR) episodes until surgical explant. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10000655))

### `MFG-101` — implantable_battery_longevity_estimation (`PRIMARY`)
- **DON'T:** NEVER surface uncalibrated battery longevity projections to clinicians without flagging multi-month estimate divergence against real-time loaded voltage vs. remaining capacity checks.
- **WHEN:** Firmware fuel-gauge telemetry and programmer longevity display for implantable pulse generators and ICDs experiencing parasitic capacitor leakage.
- **WHY:** Compromised low-voltage capacitors draw elevated parasitic current that invalidates nominal discharge models, producing erratic differing longevity estimates over consecutive months before Code 1003 triggers when battery voltage drops below projected capacity.
- **PROOF:** FDA MAUDE 2124215-2020-07679 (Boston Scientific ICD): device produced differing longevity estimates over three consecutive months and logged Code 1003 (voltage too low for projected capacity) due to a compromised low-voltage capacitor draining the battery. ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10000666))

### `MFG-102` — hermetic_enclosure_hydrogen_control (`PRIMARY`)
- **DON'T:** NEVER seal an implantable pulse generator case without controlling excess internal hydrogen accumulation near internal capacitors.
- **WHEN:** When manufacturing hermetically sealed active implantable pulse generators expected to sustain multi-year battery longevity.
- **WHY:** Excess hydrogen trapped inside the sealed device case compromises internal capacitors, creating a high current drain that causes premature battery depletion and forces early surgical explant (~3.5 years post-implant).
- **PROOF:** FDA MAUDE 2124215-2020-09218 (Boston Scientific Accolade pacemaker declared explant ~3.5 years post-implant after excess hydrogen in the device case compromised capacitors and caused high current drain). ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10000700))

### `MFG-103` — advisory_lot_scoping (`PRIMARY`)
- **DON'T:** NEVER exclude manufacturing lots outside a field advisory boundary from root-cause screening for hydrogen-induced capacitor depletion.
- **WHEN:** When scoping post-market surveillance, CAPA investigations, or field safety advisories to a specific product sub-population or serial range.
- **WHY:** Devices excluded from the formal advisory population can still harbor the identical excess-hydrogen capacitor compromise, causing high current drain and premature battery depletion between routine follow-ups.
- **PROOF:** FDA MAUDE 2124215-2020-09320 (Boston Scientific Accolade pacemaker explicitly outside the hydrogen-induced premature depletion advisory population still failed from excess hydrogen compromising its capacitors). ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10000670))

### `MFG-104` — dhr_release_validation (`PRIMARY`)
- **DON'T:** NEVER treat a clean Device History Record and passing end-of-line specs as proof against latent component defects in field failures.
- **WHEN:** When conducting post-market quality assurance investigations on returned implants that met all release specifications at manufacture.
- **WHY:** Factory release tests only verify initial specification compliance and cannot detect time-dependent capacitor degradation in vivo; relying on zero DHR non-conformances or rework falsely absolves component-level failures.
- **PROOF:** FDA MAUDE 2124215-2020-09163 (Boston Scientific ICD DHR showed zero process non-conformances, scrap, or rework, yet returned-device analysis proved a compromised low-voltage capacitor caused high current drain and Code 1003). ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10000676))

### `MFG-105` — power_rail_capacitor_isolation (`PRIMARY`)
- **DON'T:** NEVER connect low-voltage fast-charge capacitors directly to an implantable battery bus without isolating parasitic leakage faults.
- **WHEN:** When designing implantable cardioverter defibrillator (ICD) high-voltage charging circuits that buffer battery energy with low-voltage capacitors.
- **WHY:** A compromised low-voltage capacitor wired to the battery sustains a continuous high-current drain while battery voltage initially still supports full device function, masking degradation until a Code 1003 alert forces surgical replacement.
- **PROOF:** FDA MAUDE 2124215-2020-09163 (compromised low-voltage capacitor used for fast high-voltage charging and connected to the ICD battery caused high current drain, triggering Code 1003 and surgical explant under Patient Code 3191). ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10000676))

### `MFG-106` — battery_telemetry_diagnostics (`PRIMARY`)
- **DON'T:** NEVER rely solely on terminal battery voltage thresholds while ignoring year-long upward trends in device power consumption telemetry.
- **WHEN:** When defining premature-depletion detection criteria and remote telemetry monitoring thresholds for active implantable devices.
- **WHY:** Hydrogen-induced capacitor compromise manifests as an accelerating multi-month rise in standby power consumption before sudden functional loss; monitoring only terminal low-voltage trips misses the early monotonic drain signature.
- **PROOF:** FDA MAUDE 2124215-2020-09306 (downloaded Boston Scientific pacemaker telemetry confirmed power consumption had been increasing over the past year and was projected to keep rising, prompting explant before adverse patient effects). ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10000683))

### `MFG-107` — wearable_pcb_corrosion_sealing (`PRIMARY`)
- **DON'T:** NEVER manufacture wearable infusion pump keypads with unsealed traces vulnerable to corrosion on critical therapy-control buttons.
- **WHEN:** When designing and sealing membrane or PCB keypad traces on body-worn insulin infusion pumps exposed to daily environmental handling.
- **WHY:** Trace corrosion simultaneously disables essential navigation and confirmation keys (ACT, UP, ESCAPE), stripping the user of manual dosing control and precipitating severe hyperglycemia (400 mg/dL) when automated delivery modes are off.
- **PROOF:** FDA MAUDE 2032227-2020-110321 (Medtronic insulin pump returned with unresponsive ACT, UP, and ESCAPE buttons caused by corroded keypad traces after patient experienced 400 mg/dL blood glucose while not using AutoMode). ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10000777))

### `MFG-108` — hardware_input_fault_detection (`PRIMARY`)
- **DON'T:** NEVER ship a drug-delivery pump whose keypad traces can corrode into total non-responsiveness without raising a button-error alarm.
- **WHEN:** When implementing hardware self-diagnostics and firmware alarm states for safety-critical wearable medical pump interfaces.
- **WHY:** Without electrical trace-integrity or input-fault detection, corroded traces fail silently with no button-error alarm, leaving both the patient and bench diagnostics unalerted until manual control loss causes metabolic crisis.
- **PROOF:** FDA MAUDE 2032227-2020-110321 (Medtronic insulin pump exhibited zero response on ACT, UP, and ESCAPE keys due to corroded traces, yet logged no button error alarm during testing). ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10000777))

### `MFG-109` — automated_bench_test_decoupling (`PRIMARY`)
- **DON'T:** NEVER gate core post-market functional tests behind physical front-panel keypad actuation without an independent diagnostic test interface.
- **WHEN:** When architecting manufacturing QA and post-market failure-analysis test protocols for electromechanical infusion pumps.
- **WHY:** Any field keypad failure locks out the entire mechanical and fluidic verification suite—blocking occlusion, displacement, current, and rewind tests—making it impossible to verify whether pump delivery hardware also malfunctioned.
- **PROOF:** FDA MAUDE 2032227-2020-110321 (corroded non-responsive keypad buttons prevented the QA lab from running displacement, operating currents, A21 error, rewind, basic occlusion, occlusion, prime A33, and excessive no-delivery tests). ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10000777))

### `MFG-110` — cable_lead_structural_inspection (`PRIMARY`)
- **DON'T:** NEVER rely on DC resistance continuity testing alone to rule out structural severance in multi-layer coil pacemaker leads.
- **WHEN:** When qualifying or performing failure analysis on implantable coaxial/coil electrode leads constructed with ductile inner conductor coils.
- **WHY:** The outer lead body can be completely severed into two segments while a stretched inner cathode coil bridges the break and passes DC continuity resistance checks, masking catastrophic mechanical separation without visual and X-ray inspection.
- **PROOF:** FDA MAUDE 2124215-2020-09202 (Boston Scientific RA lead returned severed into two segments still tested electrically continuous on resistance testing, while X-ray showed a stretched cathode inner coil near the tip). ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10000682))

### `MFG-111` — implantable_actuator_sealing (`PRIMARY`)
- **DON'T:** NEVER leave active-fixation pacemaker helix housings susceptible to blood ingress that dries inside the retraction mechanism.
- **WHEN:** When designing and assembling retractable active-fixation helix tip mechanisms for cardiac pacing electrodes.
- **WHY:** Blood entering the helix housing dries and fouls the helical deployment assembly, preventing reliable fixation or repositioning after wound closure and producing oversensing and high pacing thresholds that necessitate lead replacement.
- **PROOF:** FDA MAUDE 2124215-2020-09202 (returned Boston Scientific RA lead with post-closure oversensing, high thresholds, and unsuccessful repositioning had a retracted helix with dried blood inside the helix housing). ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10000682))

### `MFG-112` — bench_test_boundary_conditions (`PRIMARY`)
- **DON'T:** NEVER treat passing static bench electrical and microscopic tests as proof that an explanted lead did not fail during connection.
- **WHEN:** When designing post-market return test protocols for pacing leads that exhibited out-of-range high impedance during generator upgrades.
- **WHY:** Dry static bench measurements of lead resistance, insulation integrity, and pin microscopy fail to reproduce transient intraoperative connection or header-interface high-impedance conditions that force surgical lead explant.
- **PROOF:** FDA MAUDE 2124215-2020-09319 (Boston Scientific RA lead showed out-of-range high pacing impedance when connected during upgrade requiring temporary pacing and replacement, yet passed all lab electrical, insulation, and microscopic tests). ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10000680))

### `MFG-113` — leadless_implant_threshold_margin (`PRIMARY`)
- **DON'T:** NEVER deploy single-use leadless pacemaker fixation systems that require repeated multi-site repositioning attempts without mitigating wall-perforation risk.
- **WHEN:** When engineering catheter delivery stiffness, fixation tines, and electrode contact reliability for single-use transcatheter leadless IPGs.
- **WHY:** High capture thresholds across multiple attempted cardiac locations force repeated deployment and repositioning cycles, escalating mechanical wall trauma into myocardial perforation, pericardial effusion, and cardiac tamponade requiring pericardiocentesis.
- **PROOF:** FDA MAUDE 9612164-2020-01687 (Medtronic Micra MC1AVR1-DELSYS exhibited high thresholds in multiple locations during implant while the patient suffered cardiac perforation, pericardial effusion, and cardiac tamponade requiring drainage and device replacement). ([source](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/detail.cfm?mdrfoi__id=10000754))

### `MFG-136` — solid_wood_cross_grain_joinery (`PRIMARY`)
- **DON'T:** NEVER rigidly join perpendicular wood grains together across a board's width with glue, nails, screws, dowels, mortise-and-tenon, or tongue-and-groove without expansion allowance.
- **WHEN:** Attaching cross-grain trim to hide end grain or fastening solid wood rails across the width of a solid panel or tabletop.
- **WHY:** Solid wood stays dimensionally stable along its length but expands and contracts forcefully across its width to reach ambient moisture equilibrium; locking the moving width against a non-moving longitudinal piece builds irresistible tension until the joint fails or the wood splits.
- **PROOF:** Rob Cosman (RobCosman.com, "Furniture Building For Beginners - How to Deal with Wood Movement") demonstrates perpendicular Douglas fir pieces and warns that any rigid cross-grain joint—glued, nailed, screwed, doweled, mortise-and-tenon, or tongue-and-groove—will eventually break under seasonal movement. ([source](https://www.youtube.com/watch?v=vHkZG-HDelQ))

### `MFG-137` — hardwood_finish_moisture_control (`PRIMARY`)
- **DON'T:** DO NOT rely on surface finishes or sealers to stop solid wood furniture components from expanding or contracting seasonally.
- **WHEN:** Building solid wood boxes, lids, or panels (such as a 6-inch-plus solid lid) expected to remain flush across humid summer and dry winter environments.
- **WHY:** A surface finish only slows the rate of moisture absorption or loss rather than blocking it completely; the wood still equilibrates with seasonal humidity, causing flush-built components like a 6-inch box lid to shrink visibly in winter and overhang in summer.
- **PROOF:** Rob Cosman (RobCosman.com, "Furniture Building For Beginners - How to Deal with Wood Movement") shows a finished box with a lid just over 6 inches wide that was built flush yet visibly shrank back in dry winter air after protruding past the box edge in summer. ([source](https://www.youtube.com/watch?v=vHkZG-HDelQ))

### `MFG-147` — torrefied_wood_structural_limits (`PRIMARY`)
- **DON'T:** DO NOT use torrefied (thermally modified) wood for small pieces or thin structural segments that must bear mechanical loads.
- **WHEN:** Choosing torrefied lumber (such as torrefied maple) for its zero-movement stability and lack of table-saw blade pinch.
- **WHY:** Cooking wood in an oxygen-free chamber alters its cell structure so it stops absorbing moisture and stays dead flat even when ripped to 1/8-inch strips, but the thermal modification simultaneously weakens the wood fibers, leaving small segments brittle.
- **PROOF:** Rob Cosman (RobCosman.com, "Strategies to minimize wood movement") verifies by ripping a 7/8-inch torrefied maple board into a 1/8-inch strip that stayed flat for months without pinching the saw, yet warns the process weakens the wood for small parts. ([source](https://www.youtube.com/watch?v=zbVs4LHMBDI))

### `MFG-149` — firmware_acpi_compatibility (`PRIMARY`)
- **DON'T:** DO NOT assume x86 motherboard ACPI AML tables return valid hardware initialization values to non-Windows operating systems.
- **WHEN:** When bringing up Linux or BSD kernels and device drivers on x86 motherboards such as AMD Threadripper platforms.
- **WHY:** Vendor ACPI AML (such as AMI0010/AMI0020) can check the OS _OSI string and unconditionally return 0 unless the OS identifies as "Windows 2015", breaking device initialization and forcing kernel-level AML overrides.
- **PROOF:** HN practitioner contras1970 quoting FreeBSD commit 277918494930ec3fb0c7fdbd4d35060a3bc6d181 by Warner Losh (imp@FreeBSD.org) in "System76 on US Manufacturing and Open Hardware", documenting a Threadripper board's AMI00[12]0 AML returning non-zero only for "Windows 2015". ([source](https://news.ycombinator.com/item?id=18342744))

### `MFG-160` — fdm_polymer_creep_selection (`PRIMARY`)
- **DON'T:** NEVER use PLA for load-bearing brackets or bolted joints inside a 45°C+ heated printer enclosure
- **WHEN:** Building structural printer parts (such as Voron chassis brackets or M5-bolted assemblies) exposed to chamber heat
- **WHY:** PLA appears strongest at room temperature for days, creating false confidence, but even 1.5–2 hours at 45–46°C triggers severe thermal creep that collapses part geometry and destroys fastener preload.
- **PROOF:** My Tech Fun (Igor) 6-day creep test comparing PLA, PETG, ASA, and Nylon: PLA held steady for 4 days at room temperature, then rapidly collapsed from 16.30 mm to 39.40 mm in 2 hours at 45–46°C while M5 bolts went completely loose. ([source](https://www.youtube.com/watch?v=88pk2cNOeGE))

### `MFG-161` — fdm_polymer_creep_selection (`PRIMARY`)
- **DON'T:** DO NOT use standard 3D-printed Nylon for parts under continuous bending loads or M5 bolted clamping torque
- **WHEN:** Designing functional mechanical mounts, clips, or clamped joints that must hold tension over days or weeks
- **WHY:** Although Nylon looks tough and springs back visually right after short-term unloading, it undergoes massive cold flow under sustained stress, losing fastener preload and retaining severe permanent set.
- **PROOF:** My Tech Fun (Igor) creep and torque-retention test: Gembird Nylon bent so rapidly under an M24 nut that the load fell off within 24 hours, M5 bolts torqued to 2.5 Nm loosened more than 90 degrees by day 2, and 26.77 mm of permanent deformation remained after 6 days. ([source](https://www.youtube.com/watch?v=88pk2cNOeGE))

### `MFG-162` — fdm_polymer_creep_selection (`PRIMARY`)
- **DON'T:** DO NOT substitute PETG for ASA in bolted structural parts inside warm enclosures when dimensional stability matters
- **WHEN:** Printing enclosed 3D printer frame components or M5-clamped mounts exposed to ambient and 45°C operating heat
- **WHY:** PETG exhibits higher progressive creep and permanent deformation than ASA under sustained clamping and bending loads, accelerating fastener loosening and alignment drift inside heated enclosures.
- **PROOF:** My Tech Fun (Igor) 6-day creep comparison of Prusa PETG vs Prusa ASA (5 top/bottom layers, 4 walls, 40% infill): PETG crept noticeably more than ASA by day 2 and diverged further at 45–46°C (20.67 mm vs 17.69 mm, and 14.69 mm vs 13.33 mm permanent set). ([source](https://www.youtube.com/watch?v=88pk2cNOeGE))

### `MFG-167` — asa_bed_adhesion (`PRIMARY`)
- **DON'T:** NEVER force-pry ASA parts off a 100°C PEI build plate expecting glue stick alone to guarantee harmless release
- **WHEN:** Removing finished ASA prints from a PEI-coated spring steel sheet heated to 100°C, even when glue stick was applied
- **WHY:** ASA can weld to PEI past a glue stick layer at 100°C, concentrating removal shear at the bed interface so strongly that prying either fractures the printed part or tears pieces out of the PEI coating.
- **PROOF:** CNC Kitchen (Stefan) ASA printbed test on a glue-stick-coated Prusa PEI sheet at 100°C: parts bonded so aggressively that removal snapped a printed part and ripped a chunk directly out of the PEI surface. ([source](https://www.youtube.com/watch?v=M0tYr2JH_Do))

### `MFG-168` — fdm_structural_orientation (`PRIMARY`)
- **DON'T:** NEVER orient load-bearing ASA hooks or brackets upright so primary tensile stress pulls perpendicular to the layer lines
- **WHEN:** Orienting functional ASA hooks, hangers, or structural brackets in the slicer for loads exceeding a few kilograms
- **WHY:** ASA suffers roughly a 40% tensile drop across layer boundaries in standard test bars and up to a two-thirds capacity collapse in real hook geometries (16 kg vs 48 kg), causing sudden brittle delamination between layers.
- **PROOF:** CNC Kitchen (Stefan) ASA load testing: hooks printed flat on the bed held 48 kg before failing, whereas upright-printed hooks snapped cleanly between layers at just 16 kg (and upright tensile bars held only 60% of flat load). ([source](https://www.youtube.com/watch?v=M0tYr2JH_Do))

### `MFG-169` — fdm_post_processing (`PRIMARY`)
- **DON'T:** DO NOT rely on acetone vapor smoothing to cure Z-axis inter-layer weakness in upright-printed ASA parts
- **WHEN:** Post-processing upright-printed structural ASA parts in acetone vapor to try to recover isotropic tensile strength
- **WHY:** Acetone vapor only welds the outer skin and blunts exterior layer-line stress risers (taking longer than ABS), leaving internal layer interfaces weak so the part still fractures cleanly between layers.
- **PROOF:** CNC Kitchen (Stefan) ASA hook test: vapor-smoothing an upright hook in acetone only raised failure load slightly by smoothing surface layer notches, and the hook still broke cleanly between the layers. ([source](https://www.youtube.com/watch?v=M0tYr2JH_Do))

### `MFG-175` — fdm_abs_bed_thermal_control (`PRIMARY`)
- **DON'T:** DO NOT crank the heated bed up to 120°C to force ABS bed adhesion instead of using an enclosure around 40°C ambient with a ~105°C bed.
- **WHEN:** When printing ABS parts with tight bottom-layer dimensional tolerances or low overhangs close to the build plate.
- **WHY:** At 120°C, the bottom layer sticks well, but the first few layers immediately above the bed stay too soft and contract unevenly as upper layers cool, creating elephant's foot distortion and causing nearby low overhangs to curl upward.
- **PROOF:** Made with Layers (Thomas Sanladerer) in "Things you should know about ABS", demonstrating elephant's foot and low-overhang curling when running 120°C beds vs ~105°C in a 40°C enclosure. ([source](https://www.youtube.com/watch?v=YCdvL87bv0w))

### `MFG-177` — fdm_abs_hotend_hardware (`PRIMARY`)
- **DON'T:** NEVER print ABS—especially when pushing nozzle temperatures up to ~265°C for better print quality—using a non-all-metal (PTFE-lined) hotend.
- **WHEN:** When configuring a filament printer's hotend hardware and temperature profile for ABS extrusion.
- **WHY:** ABS benefits from higher nozzle temperatures (up to ~265°C) to improve flow and interlayer quality, which exceeds safe operating limits for PTFE-lined hotends and degrades the liner and print reliability.
- **PROOF:** Made with Layers (Thomas Sanladerer) in "Things you should know about ABS", warning that ABS should only be printed with an all-metal hotend when pushing up to 265°C. ([source](https://www.youtube.com/watch?v=YCdvL87bv0w))

### `MFG-178` — fdm_abs_fume_ventilation (`PRIMARY`)
- **DON'T:** NEVER stay in the same room with a running ABS printer or operate an ABS enclosure without active ventilation during and after the print.
- **WHEN:** When printing ABS in a home office, workshop, or indoor workspace, particularly at elevated nozzle temperatures up to 265°C.
- **WHY:** Higher ABS extrusion temperatures increase particle emissions and toxic fumes, depositing cooked butadiene residue all over the hotend and extruder and exposing occupants in unventilated rooms to hazardous airborne emissions.
- **PROOF:** Made with Layers (Thomas Sanladerer) in "Things you should know about ABS", noting cooked butadiene deposits accumulating on hotends/extruders and warning against remaining in the same room without ventilation. ([source](https://www.youtube.com/watch?v=YCdvL87bv0w))

### `MFG-181` — fdm_abs_outdoor_uv_selection (`PRIMARY`)
- **DON'T:** NEVER print outdoor sun-exposed structural parts in natural or colored standard ABS instead of UV-resistant ASA or soot-pigmented black ABS.
- **WHEN:** When manufacturing functional brackets, braces, or outdoor fixtures that will sit in direct sunlight for months or years.
- **WHY:** Standard unstabilized ABS is not UV resistant; solar UV radiation yellows and degrades the polymer chains, causing embrittlement, cracking, and structural fracture, whereas carbon-soot black ABS blocks UV below the surface skin.
- **PROOF:** Made with Layers (Thomas Sanladerer) in "Things you should know about ABS", contrasting UV-cracked standard ABS against a soot-pigmented black ABS apple-tree brace that stayed structurally like-new outdoors for 5–6 years. ([source](https://www.youtube.com/watch?v=YCdvL87bv0w))

### `MFG-182` — fdm_abs_asa_heated_chamber (`PRIMARY`)
- **DON'T:** DO NOT attempt high-strength functional ABS or ASA prints in a passive, non-heated enclosed printer (such as an unheated Bambu Lab or K1 Max) expecting full layer fusion.
- **WHEN:** When printing load-bearing or heat-resistant functional parts in ABS or ASA that require strong Z-axis interlayer bonding.
- **WHY:** Without an actively heated chamber (e.g., 65°C chamber with a 110°C bed boost), ambient heat inside a passive enclosure is too low to keep deposited layers warm enough to thermally fuse together, causing weak layer adhesion and part failure.
- **PROOF:** Build Prime in "STOP FAILING Your ASA/ABS Prints!", contrasting failed layer adhesion on non-heated enclosed printers (Bambu Lab, K1 Max) against successful fusion on a QIDI Plus 4 at 65°C chamber and 110°C bed. ([source](https://www.youtube.com/watch?v=t75nUT2FaMo))

### `MFG-183` — fdm_abs_asa_part_cooling (`PRIMARY`)
- **DON'T:** NEVER leave active part cooling fans enabled when printing functional ABS or ASA parts where interlayer strength matters.
- **WHEN:** When slicing ABS or ASA profiles for structural components in OrcaSlicer or other slicers adapted from PLA defaults.
- **WHY:** Airflow from the part cooling fan rapidly quenches the previously deposited layer before the next hot pass arrives, preventing polymer chains from fusing across the layer boundary and ruining Z-axis layer adhesion.
- **PROOF:** Build Prime in "STOP FAILING Your ASA/ABS Prints!" and Made with Layers (Thomas Sanladerer) in "Things you should know about ABS", both specifying disabling part cooling fans to preserve layer fusion. ([source](https://www.youtube.com/watch?v=t75nUT2FaMo))

### `MFG-185` — fdm_cf_nylon_creep_preload (`PRIMARY`)
- **DON'T:** NEVER use unannealed Carbon Fiber PA6 (Nylon 6) for bolted joints under pretension or continuous structural/thermal loads, even at 25%–50% of rated tensile strength.
- **WHEN:** When designing 3D-printed machine frames, motor/extruder mounts, or hot-zone brackets fastened with torqued bolts or constant mechanical loads.
- **WHY:** Unannealed PA6 exhibits severe viscoelastic creep well inside its elastic limit, causing the plastic to slowly flow away under constant clamping torque or heat so bolts lose pretension daily and brackets permanently warp within hours.
- **PROOF:** CNC Kitchen (Stefan) in "Everyone gets this Wrong when 3D Printing Carbon Fiber Nylon", documenting a CF-PA6 CPU cooler bracket collapsing within hours (crashing his PC), VORON 0 screws needing daily retightening, and M4 0.8 Nm / 25%-load spring creep tests. ([source](https://www.youtube.com/watch?v=u8dIpwd6tzo))

### `MFG-186` — fdm_cf_nylon_pre_drying (`PRIMARY`)
- **DON'T:** NEVER print Carbon Fiber PA6 or PA12 straight from ambient storage without deep pre-drying (e.g., 80°C for ~20 hours).
- **WHEN:** Before loading Carbon Fiber Nylon (PA6 or PA12) spools for high-temperature (~280°C) functional extrusion.
- **WHY:** PA6 absorbs up to 3% water by weight (nearly a shot glass per spool) and PA12 absorbs up to 0.5%; printing wet filament vaporizes trapped moisture in the melt zone and severely compromises print consistency and mechanical performance.
- **PROOF:** CNC Kitchen (Stefan) in "Everyone gets this Wrong when 3D Printing Carbon Fiber Nylon", pre-drying Sunlu CF-PA6 and CF-PA12 spools at 80°C for 20 hours in a Sunlu E2 dryer before testing. ([source](https://www.youtube.com/watch?v=u8dIpwd6tzo))

### `MFG-187` — fdm_cf_nylon_nozzle_abrasion (`PRIMARY`)
- **DON'T:** NEVER extrude Carbon Fiber PA6 or PA12 (~280°C) through a standard non-hardened (e.g., brass) nozzle.
- **WHEN:** When setting up an FFF printer's hotend for fiber-reinforced polyamide filaments (carbon or glass fiber).
- **WHY:** Rigid carbon fibers suspended in the molten polymer act as an abrasive slurry at ~280°C and rapidly erode soft brass nozzle orifices, enlarging the bore and destroying extrusion tolerances and flow control.
- **PROOF:** CNC Kitchen (Stefan) in "Everyone gets this Wrong when 3D Printing Carbon Fiber Nylon", specifying a ~280°C hotend and hardened steel nozzle because carbon fibers eat up standard nozzles in no time. ([source](https://www.youtube.com/watch?v=u8dIpwd6tzo))

### `MFG-188` — fdm_cf_nylon_humidity_derating (`PRIMARY`)
- **DON'T:** NEVER size load-bearing CF-PA6 parts for normal ambient humidity using dry fresh-off-the-bed or datasheet stiffness and strength numbers (e.g., 140–170 MPa / 0.7 mm deflection).
- **WHEN:** When selecting between CF-PA6 and CF-PA12 for structural brackets or high-load parts operating outside a desiccated or desert environment.
- **WHY:** Once removed from the printer, CF-PA6 absorbs ~3% ambient moisture (reached in 3 days at 75% RH / 35°C), slashing bending stiffness to roughly one-third (2 mm vs 0.7 mm deflection) and dropping tensile strength to 56%—below conditioned CF-PA12.
- **PROOF:** CNC Kitchen (Stefan) in "Everyone gets this Wrong when 3D Printing Carbon Fiber Nylon", measuring CF-PA6 dropping from 140 MPa / 0.7 mm flex dry to 56% tensile strength and ~2 mm flex after 75% RH conditioning, underperforming conditioned CF-PA12. ([source](https://www.youtube.com/watch?v=u8dIpwd6tzo))

### `MFG-189` — fdm_cf_nylon_annealing_moisture_limit (`PRIMARY`)
- **DON'T:** DO NOT assume post-print annealing will moisture-proof CF-PA6 stiffness or preserve its dry tensile strength in humid service.
- **WHEN:** When heat-treating (annealing) Carbon Fiber PA6 parts intended for outdoor, humid, or non-climate-controlled structural applications.
- **WHY:** Although annealing increases crystallinity in PA6, moisture uptake still plasticizes the conditioned part so it retains only 41% of its dry reference stiffness and gains only marginal tensile strength over unannealed conditioned PA6.
- **PROOF:** CNC Kitchen (Stefan) in "Everyone gets this Wrong when 3D Printing Carbon Fiber Nylon", testing annealed-then-conditioned CF-PA6 coupons at 75% RH and finding only 41% stiffness retention and marginal strength recovery. ([source](https://www.youtube.com/watch?v=u8dIpwd6tzo))

### `MFG-190` — fdm_polymer_annealing_distortion (`PRIMARY`)
- **DON'T:** DO NOT anneal unreinforced PLA parts expecting tight dimensional tolerances, and DO NOT anneal thin spring-like CF-Nylon geometries assuming zero visible warp.
- **WHEN:** When oven-annealing semi-crystalline or printable polymers to increase heat resistance or relieve internal printing stresses.
- **WHY:** Released internal printing stresses warp unreinforced PLA by over 10% (shrinking in XY and expanding in Z); while fiber reinforcement keeps normal CF-PA6/PA12 parts under 0.5% deformation, slender spring-shaped geometries still visibly warp.
- **PROOF:** CNC Kitchen (Stefan) in "Everyone gets this Wrong when 3D Printing Carbon Fiber Nylon", comparing >10% XY-shrink/Z-expand warping in annealed PLA vs <0.5% in normal CF-PA6/PA12 parts and visible distortion on creep-testing springs. ([source](https://www.youtube.com/watch?v=u8dIpwd6tzo))

### `MFG-191` — fdm_layer_orientation_anisotropy (`PRIMARY`)
- **DON'T:** NEVER load FDM 3D-printed structural parts across Z-axis layer lines using horizontal XY strength ratings (vertical strength drops to 29%-55% of horizontal).
- **WHEN:** Designing and orienting load-bearing hooks, brackets, or structural parts printed in PLA, PETG, or ASA on an FFF/FDM printer.
- **WHY:** Inter-layer weld strength along the Z-axis is far weaker than continuous extruded filament strands in XY, causing standing parts under tension to delaminate and snap at roughly half (PLA/PETG) or under one-third (ASA) of their horizontal load capacity.
- **PROOF:** CNC Kitchen (Stefan) Prusament PLA/PETG/ASA hook tensile tests, where standing-printed hooks failed at 40 kg (PLA, 55%), 25 kg (PETG, 46%), and 17 kg (ASA, 29%) versus 73 kg, 55 kg, and 57 kg when printed lying flat. ([source](https://www.youtube.com/watch?v=ycGDR752fT0))

### `MFG-192` — asa_unheated_chamber_cooling (`PRIMARY`)
- **DON'T:** DO NOT print load-bearing ASA or ABS parts in an open-air unheated printer with part cooling fans enabled (e.g., 20% fan at 260°C nozzle).
- **WHEN:** Printing functional ASA or ABS components that must carry mechanical loads across Z-axis layers rather than purely decorative parts.
- **WHY:** Cool ambient air and forced part cooling rapidly quench newly deposited ASA roads before polymer chains diffuse across the layer boundary, collapsing Z-axis adhesion to 29% of horizontal strength (17 kg vs 57 kg).
- **PROOF:** CNC Kitchen (Stefan) Prusament ASA vertical hook test on an Original Prusa i3 Mk3s: open-air prints with 20% fan snapped at 17 kg, whereas printing in a ~30°C basement enclosure raised failure load by ~20% to 20 kg. ([source](https://www.youtube.com/watch?v=ycGDR752fT0))

### `MFG-194` — petg_strain_rate_impact_failure (`PRIMARY`)
- **DON'T:** DO NOT assume PETG's high ductility in slow static pulls prevents brittle fracture under sudden shock or impact loading.
- **WHEN:** Selecting filament for crash-prone or shock-loaded parts after observing PETG stretch without snapping during slow hand-bend or static pull tests.
- **WHY:** Thermoplastics exhibit strong strain-rate dependence: PETG's ability to yield and stretch slowly at low strain rates vanishes under high-speed impact, yielding only modest energy absorption (8.6 kJ/m²) compared to ASA (18 kJ/m²).
- **PROOF:** CNC Kitchen (Stefan) Prusament static hook pull vs. pendulum impact test: PETG stretched continuously in the slow 55 kg pull test yet absorbed only 14% impact energy (8.6 kJ/m²), less than half of ASA's 30% (18 kJ/m²). ([source](https://www.youtube.com/watch?v=ycGDR752fT0))

### `MFG-195` — fdm_thermal_deflection_cliff (`PRIMARY`)
- **DON'T:** DO NOT expose mechanically loaded PLA parts to >= 60°C or PETG parts to >= 80°C expecting a gradual, wide thermal softening margin.
- **WHEN:** Deploying load-bearing PLA or PETG brackets, mounts, or fixtures in warm enclosures, sun-exposed housings, or elevated ambient temperatures.
- **WHY:** Under sustained mechanical load, both PLA and PETG lose structural integrity across a narrow 5°C cliff above softening onset—collapsing completely by 65°C for PLA and 85°C for PETG, unlike ASA which held up to 110°C-120°C.
- **PROOF:** CNC Kitchen (Stefan) thermocouple-monitored convection oven loaded-jig test, where Prusament PLA began yielding at 60°C and failed completely by 65°C, and PETG began yielding at 80°C and failed completely by 85°C. ([source](https://www.youtube.com/watch?v=ycGDR752fT0))

### `MFG-198` — pla_sudden_brittle_rupture (`PRIMARY`)
- **DON'T:** DO NOT use PLA in structural hooks or retainers where progressive plastic deformation is needed as a warning before total fracture.
- **WHEN:** Designing clips, hangers, or load-bearing parts with PLA based on its superior 73 kg peak static load capacity.
- **WHY:** Despite holding the highest peak static load among the three common polymers, PLA fails abruptly in a brittle fracture once overloaded, giving almost no visible stretch or progressive yield margin before catastrophic detachment.
- **PROOF:** CNC Kitchen (Stefan) static hook tensile test showing Prusament PLA reached 73 kg with minimal yielding before snapping "quite suddenly" and "brutally," whereas PETG stretched continuously without snapping through. ([source](https://www.youtube.com/watch?v=ycGDR752fT0))

### `MFG-199` — asa_thermal_shrinkage_step_defect (`PRIMARY`)
- **DON'T:** DO NOT print ASA parts with solid horizontal floors adjoining thin perimeter walls unenclosed without accounting for higher cooling contraction.
- **WHEN:** Printing ASA housings, decks, or enclosures containing solid infill floors transitioning into thin outer shells at room temperature.
- **WHY:** ASA contracts substantially more as it cools than PLA or PETG, so dense floor layers exert higher inward thermal pull on outer perimeters than adjacent hollow sections, creating an abrupt dimensional step along the exterior wall.
- **PROOF:** CNC Kitchen (Stefan) Prusament ASA 3DBenchy inspection, highlighting a visible horizontal step artifact on the hull wall at the exact height of the interior deck floor due to higher cooling shrinkage than PLA or PETG. ([source](https://www.youtube.com/watch?v=ycGDR752fT0))

### `MFG-202` — lathe_runout_inspection (`PRIMARY`)
- **DON'T:** NEVER rely on naked-eye inspection or a fingernail drag test to verify a 3-inch shaft journal is true before finish cuts or high-speed service.
- **WHEN:** When truing a freshly turned steel pump shaft in a four-jaw chuck on a manual engine lathe prior to finish turning or 3,600 RPM assembly.
- **WHY:** The human eye cannot resolve gaps below 0.003–0.004 in and a clean fingernail only detects steps around 0.0005 in, leaving 0.003 in of gradual radial runout completely invisible and destroying pump bearings within 10 hours at 3,600 RPM.
- **PROOF:** The Forgotten Machinist ('Origins of the Dial Indicator') demonstrates a 3-inch steel pump shaft in a four-jaw chuck that looked glass-smooth by eye and fingernail yet swung 0.003 in on a dial test indicator—enough to destroy 3,600 RPM pump bearings in 10 hours. ([source](https://www.youtube.com/watch?v=RhBiXrRE8fQ))

### `MFG-203` — dial_indicator_cosine_error (`PRIMARY`)
- **DON'T:** NEVER set a lever dial test indicator stylus at a steep angle such as 30° or 45° to the workpiece instead of parallel to the surface.
- **WHEN:** When indicating chucks, tramming milling heads, or sweeping internal bores and rotating journals with a swiveling lever dial test indicator.
- **WHY:** Setting the indicator finger off-parallel introduces cosine error that distorts needle deflection by over 13% at 30° and over 29% at 45°, causing a mystery 0.0003-in error or leading the machinist to over-correct chuck jaws and send an out-of-round spindle into high-speed service.
- **PROOF:** The Forgotten Machinist ('Origins of the Dial Indicator') documents how a lever test indicator stylus cocked at 30° introduces >13% cosine error (>29% at 45°), causing a mystery 0.0003-in error and chuck-jaw over-correction. ([source](https://www.youtube.com/watch?v=RhBiXrRE8fQ))

### `MFG-204` — dial_indicator_contamination (`PRIMARY`)
- **DON'T:** NEVER expose an unsealed mechanical dial indicator casing to abrasive cast iron dust, grinding grit, or coolant mist.
- **WHEN:** When sweeping workpieces near surface grinders, dry cast-iron machining operations, or coolant-flooded lathes using older or unsealed dial gauges.
- **WHY:** Fine abrasive cast iron dust and grinding grit penetrate unsealed casings and jam the internal hairspring coils, destroying constant flank torque so gear-tooth backlash goes uncontrolled and every runout reading becomes a lie.
- **PROOF:** The Forgotten Machinist ('Origins of the Dial Indicator') reports that early unsealed dial indicators admitted cast iron dust and coolant mist, jamming hairspring coils and causing uncontrolled gear backlash that falsified runout readings. ([source](https://www.youtube.com/watch?v=RhBiXrRE8fQ))

### `MFG-205` — indicator_backlash_preload (`PRIMARY`)
- **DON'T:** NEVER take runout readings with a dial or lever indicator that has sloppy pivot clearance, a dead anti-backlash hairspring, or zero stylus preload.
- **WHEN:** When setting up a dial test indicator on a lathe spindle or inspecting miniature arbors across reversing extension and retraction strokes.
- **WHY:** Without an Invar hairspring loading gear teeth against one flank and a one-third-turn preload on the needle, excessive pivot clearance lets the arm wander under its own inertia and gear backlash produces different readings on every pass.
- **PROOF:** The Forgotten Machinist ('Origins of the Dial Indicator') contrasts 18th-century Ferdinand Berthoud depthing levers—whose sloppy iron pivots wandered and gave inconsistent passes without an anti-backlash spring—with 1/3-turn preload and Invar hairspring flank loading. ([source](https://www.youtube.com/watch?v=RhBiXrRE8fQ))

### `MFG-212` — aerospace_journal_roundness_limit (`PRIMARY`)
- **DON'T:** NEVER pass bearing journals, master rod bearings, or crankshaft journals into radial aircraft engine assembly if out-of-roundness exceeds 0.0002 in.
- **WHEN:** When inspecting supercharger impeller splines, master rod bearings, and counterweighted crankshaft journals for high-altitude radial aircraft engines.
- **WHY:** Under extreme thermal and mechanical loads at 25,000 ft, even a single bearing journal exceeding 2/10,000 of an inch out-of-round will seize the aircraft engine in flight.
- **PROOF:** The Forgotten Machinist ('Origins of the Dial Indicator') cites WWII Pratt & Whitney Double Wasp and Wright Duplex Cyclone radial engines where exceeding 0.0002-in journal tolerance caused engine seizure at 25,000 ft. ([source](https://www.youtube.com/watch?v=RhBiXrRE8fQ))

### `MFG-214` — kiln_refire_safety (`PRIMARY`)
- **DON'T:** NEVER refire a ceramic piece in a kiln after it has held beverages or gone through a dishwasher.
- **WHEN:** When considering a corrective glaze refire on an already-finished mug or vessel.
- **WHY:** Absorbed water and dishwasher moisture trapped inside the previously used ceramic body flash into steam in the kiln, causing the pot to explode and destroy surrounding ware.
- **PROOF:** Sarah (Three Little Potters, "How to Fix a Glaze Fail") warns that refiring a cup you have already drunk tea from or put through the dishwasher will make it explode and destroy many things in the kiln. ([source](https://www.youtube.com/watch?v=O-IBF4u1P3U))

### `MFG-217` — glaze_refire_adhesion (`PRIMARY`)
- **DON'T:** DO NOT rely on microwaving a vitrified pot for 60 seconds and quick-dipping it in mixed glaze to build a refire coat.
- **WHEN:** When attempting to dip an already-fired, vitrified ceramic cup into a standard liquid glaze for a second firing.
- **WHY:** Vitrified clay cannot absorb water like porous bisqueware, so 60 seconds of microwave pre-heating fails to draw enough slurry onto the wall, leaving thin bare patches where the glaze runs right off.
- **PROOF:** Sarah (Three Little Potters, "How to Fix a Glaze Fail") tested microwaving a glazed cup for 60 seconds before quick-dipping in Triplet Chameleon glaze and showed it still left thin patches and refused to stick compared to bisque dipping. ([source](https://www.youtube.com/watch?v=O-IBF4u1P3U))

### `MFG-218` — ceramic_dust_safety (`PRIMARY`)
- **DON'T:** NEVER sand an already-glazed ceramic piece to remove drips or roughen the surface without wearing a mask.
- **WHEN:** When grinding glaze runs off a pot's foot or abrading a glossy fired surface to improve reglaze adhesion.
- **WHY:** Abrading fired vitrified glaze releases fine airborne glass and silica dust particles directly into your breathing zone, creating serious respiratory health hazards.
- **PROOF:** Sarah (Three Little Potters, "How to Fix a Glaze Fail") explicitly instructs viewers sanding Randy's purple glaze drips or roughing up fired glaze for adhesion to put on a mask to avoid messing with their health. ([source](https://www.youtube.com/watch?v=O-IBF4u1P3U))

### `MFG-221` — glaze_refire_selection (`PRIMARY`)
- **DON'T:** DO NOT choose standard mixed dipping glazes for vertical refire repairs when Stroke & Coat or high-clay glazes are available.
- **WHEN:** When selecting a corrective glaze to adhere to vertical walls of an already-fired, glossy piece without sliding off.
- **WHY:** Mixed dipping glazes lack binder adhesion and immediately dribble and pull away from vitrified glass, whereas Stroke & Coat (glue-like base) and high-clay glazes cling evenly and can even fire at cooler bisque temperatures.
- **PROOF:** Sarah (Three Little Potters, "How to Fix a Glaze Fail") contrasts Triplet Chameleon (a mixed glaze that dripped and pulled away on the teapot) against Speckled Graple Stroke & Coat and high-clay Midnight glaze, calling mixed glazes the worst for refires. ([source](https://www.youtube.com/watch?v=O-IBF4u1P3U))

### `MFG-223` — kiln_firing_schedule (`PRIMARY`)
- **DON'T:** DO NOT fire rapidly through peak temperature or omit a 30-minute top soak when using stiff, high-viscosity glazes.
- **WHEN:** When firing thick, high-surface-tension glazes ("like cold honey") over bodies that outgas during vitrification.
- **WHY:** Fast firing prevents gas bubbles from escaping before the melt seals, and skipping a 30-minute top-temperature soak denies stiff molten glaze the time needed to relax and heal over burst bubble sites, leaving permanent pinholes.
- **PROOF:** Dr. Ali Ghafary ("21 - Glaze Defects Masterclass: Pinholes, Crawling, Blisters, Craters") explains that firing too fast traps escaping gas and recommends testing a 30-minute soak at top temperature so stiff, cold-honey-viscosity glazes can heal over pinholes. ([source](https://www.youtube.com/watch?v=SSZ-swcmSgY))

### `MFG-224` — glaze_application_thickness (`PRIMARY`)
- **DON'T:** NEVER pile glaze excessively thick onto bisqueware in an attempt to achieve stronger color or opacity.
- **WHEN:** When dipping, pouring, or brushing liquid glaze onto porous bisque-fired pots.
- **WHY:** Excessive glaze thickness physically traps escaping gases into blisters and pinholes while simultaneously cracking as it dries; those drying cracks then serve as tear lines where high molten surface tension pulls the glaze into bare crawled patches.
- **PROOF:** Dr. Ali Ghafary ("21 - Glaze Defects Masterclass: Pinholes, Crawling, Blisters, Craters") identifies overly thick application as a dual cause of both trapped gas defects (pinholes/blisters) and drying-crack-initiated crawling. ([source](https://www.youtube.com/watch?v=SSZ-swcmSgY))

### `MFG-225` — bisqueware_surface_prep (`PRIMARY`)
- **DON'T:** NEVER apply glaze over bisqueware that has dust or skin oils from bare-handed handling on its surface.
- **WHEN:** When picking up and glazing stored or handled bisque-fired ceramic pieces.
- **WHY:** Dust and finger oils block mechanical and chemical bonding between glaze and clay, causing molten glaze with high surface tension to bead up like water on a waxed car and crawl away into ugly bare spots.
- **PROOF:** Dr. Ali Ghafary ("21 - Glaze Defects Masterclass: Pinholes, Crawling, Blisters, Craters") names dust and finger oils on bisque ware as the #1 most common culprit behind crawling. ([source](https://www.youtube.com/watch?v=SSZ-swcmSgY))

### `MFG-226` — glaze_recipe_formulation (`PRIMARY`)
- **DON'T:** DO NOT formulate a glaze recipe with excessive raw clay content without controlling drying shrinkage.
- **WHEN:** When developing or adjusting raw glaze batch recipes applied to bisqueware.
- **WHY:** Too much raw clay shrinks heavily as the applied glaze coat dries, opening micro-cracks across the raw surface that become starting points for molten surface tension to pull the glaze back into crawled islands.
- **PROOF:** Dr. Ali Ghafary ("21 - Glaze Defects Masterclass: Pinholes, Crawling, Blisters, Craters") warns that glaze recipes containing too much raw clay shrink heavily while drying, creating cracks that trigger crawling in the kiln. ([source](https://www.youtube.com/watch?v=SSZ-swcmSgY))

### `MFG-227` — glaze_fit_thermal_expansion (`PRIMARY`)
- **DON'T:** DO NOT pair a glaze that shrinks less than the clay body during cooling, especially on vessels with sharp rims.
- **WHEN:** When matching glaze thermal expansion to a clay body on functional ware with rims or sharp edges.
- **WHY:** When the clay contracts more than the glaze during cooling, it squeezes the glaze under extreme compression until razor-sharp chunks of glaze violently pop off the surface—a defect known as shivering.
- **PROOF:** Dr. Ali Ghafary ("21 - Glaze Defects Masterclass: Pinholes, Crawling, Blisters, Craters") warns that shivering—when glaze shrinks less than the body—is far more dangerous than crazing because chunks of glaze literally pop off sharp edges like rims. ([source](https://www.youtube.com/watch?v=SSZ-swcmSgY))

### `MFG-228` — glaze_fit_thermal_expansion (`PRIMARY`)
- **DON'T:** DO NOT allow a glaze to shrink more than its underlying clay body as the kiln cools down.
- **WHEN:** When fitting a glaze recipe to a clay body that must survive thermal and mechanical stress.
- **WHY:** Fired ceramic is strong in compression but shockingly weak in tension; a glaze that shrinks more than the clay gets stretched tight during cooling until it fractures into a network of crazing cracks, weakening the piece.
- **PROOF:** Dr. Ali Ghafary ("21 - Glaze Defects Masterclass: Pinholes, Crawling, Blisters, Craters") explains that good glaze fit puts the glaze in slight compression, whereas higher glaze shrinkage puts it under tension and causes crazing. ([source](https://www.youtube.com/watch?v=SSZ-swcmSgY))

### `MFG-230` — bisque_overfiring_porosity (`PRIMARY`)
- **DON'T:** NEVER over-fire a bisque batch hot enough to excessively shrink the clay body and eliminate its open porosity.
- **WHEN:** Running the initial bisque firing on raw stoneware vessels such as mugs before glaze dipping.
- **WHY:** Over-bisqued clay vitrifies prematurely and seals its pores so liquid glaze cannot draw into the ceramic surface; the glaze sits loosely on top and fails catastrophically in the glaze firing.
- **PROOF:** Oak Creek Pottery ruined an entire batch of mugs by firing the first bisque too hot, causing the clay to shrink, lose porosity, and prevent glaze from absorbing into the ceramic wall. ([source](https://www.youtube.com/watch?v=rq02ITA39qI))

### `MFG-232` — kiln_loading_moisture_control (`PRIMARY`)
- **DON'T:** NEVER load freshly glazed bisqueware or washed-and-reglazed pottery into the kiln before both clay and glaze are completely dry.
- **WHEN:** Loading dipped ware or pieces whose poorly adhered glaze was washed off and reapplied prior to a glaze firing.
- **WHY:** Water retained in porous bisque or damp glaze flashes to steam during kiln ramp-up, ruining glaze-to-clay interaction and risking steam explosions even in already-bisqued pottery.
- **PROOF:** Stories N' Stoneware (Annie Gietz) emphasizes letting washed-off pieces dry before reglazing and ensuring glazed pottery dries completely before kiln loading to prevent glaze flaws and explosions. ([source](https://www.youtube.com/watch?v=iJu4CR28JRE))

### `MFG-235` — runny_glaze_hold_kiln_furniture (`PRIMARY`)
- **DON'T:** NEVER fire or refire runny layered glazes (such as Blue Rutile with an overcoat) using a 10-minute peak hold without placing ware on stilts.
- **WHEN:** Adding a peak-temperature hold to heal pinholes on thickly layered or fluid cone 5/6 glaze combinations.
- **WHY:** Peak holds increase glaze fluidity enough to heal pinholes, which simultaneously accelerates downward glaze flow on fluid combinations like layered Blue Rutile, risking severe shelf runs that fuse pots to kiln furniture.
- **PROOF:** Stories N' Stoneware (Annie Gietz) placed every refired Blue Rutile + overcoat piece on stilts before running a 10-minute peak hold specifically to stop runny glaze from welding to her kiln shelves. ([source](https://www.youtube.com/watch?v=iJu4CR28JRE))

### `MFG-237` — kiln_cooling_unloading_safety (`PRIMARY`)
- **DON'T:** DO NOT open fully or unload a fired kiln while internal temperatures remain elevated around 388°F.
- **WHEN:** Checking and venting an electric kiln after a ~2000°F firing cycle prior to unloading ware.
- **WHY:** Opening or unloading hot ware prematurely subjects ceramic vessels to thermal shock cracking and exposes the operator to severe radiant and contact burn hazards.
- **PROOF:** Oak Creek Pottery checked his 2000°F bisque firing, found it still at 388°F, vented it partially, and waited several hours for it to cool down toward room temperature before unloading. ([source](https://www.youtube.com/watch?v=rq02ITA39qI))

### `MFG-238` — kiln_element_diagnostics (`PRIMARY`)
- **DON'T:** NEVER ignore an underfired top-shelf bisque zone by only rotating ware downward without testing the upper kiln heating elements before glaze firing.
- **WHEN:** Noticing color or maturity differences between top-shelf and bottom-shelf bisqueware prior to loading a glaze firing.
- **WHY:** An abnormally cool top shelf is a direct symptom of a broken or failing top element; reloading a glaze batch without electrical testing leaves the upper zone underfired and ruins the entire glaze load.
- **PROOF:** Oak Creek Pottery noticed his top-shelf bisque mugs were underfired vs. the bottom shelf, merely moved them down for the glaze fire, and ruined the whole glaze batch before testing and finding a broken top element. ([source](https://www.youtube.com/watch?v=rq02ITA39qI))

### `MFG-242` — food_safety_underfired_glaze (`PRIMARY`)
- **DON'T:** NEVER sell or serve beverages in mugs whose glaze came out underfired, unmelted, or defective on the surface.
- **WHEN:** Evaluating finished ceramic drinkware after an underfired or failed glaze firing cycle.
- **WHY:** Incompletely melted or unvitrified glaze fails to form a sealed, chemically durable glass barrier, creating porous food-contact surfaces that trap contaminants and are unsafe for drinking.
- **PROOF:** Oak Creek Pottery destroyed his ruined glaze-fired mugs rather than selling them, stating explicitly that the defective underfired mugs are not safe to use or drink with. ([source](https://www.youtube.com/watch?v=rq02ITA39qI))

### `MFG-244` — glaze_bubble_healing_underfire (`PRIMARY`)
- **DON'T:** DO NOT underfire or cut short the peak melt duration of glazes formulated with gas-evolving ingredients such as whiting.
- **WHEN:** Firing glazes containing carbonate fluxes like whiting that outgas while dissolving into molten glass.
- **WHY:** As whiting dissolves, escaping gas forms bubbles throughout the melt; firing too cold or too briefly freezes popped bubble rings in place before the glass has enough fluidity and time to heal smooth.
- **PROOF:** Phil Bernberg (Washington Street Studios) notes that whiting releases substantial gas while dissolving and that insufficient firing leaves popped bubble rings frozen on the surface as an underfiring fault. ([source](https://www.youtube.com/watch?v=zO-X-0BnPRc))

### `MFG-246` — ceramics_kiln_firing_schedule (`PRIMARY`)
- **DON'T:** DO NOT fire rapidly to a target pyrometric cone expecting the final glaze temperature to match a slower firing.
- **WHEN:** Ramping a kiln up to a target cone during a glaze firing cycle.
- **WHY:** Heating at a very rapid rate to reach a given pyrometric cone drives the actual kiln temperature 20–30° higher than a slower climb, which provides enough extra fluidity to overfire the glaze and cause runs and drips.
- **PROOF:** Washington Street Studios ("Understanding Pottery Chapter 19 Glaze Defects", part 2) states that rapid heating to a cone reaches 20–30° higher final temperature than slower heating, enough to make glaze run. ([source](https://www.youtube.com/watch?v=zO-X-0BnPRc))

### `MFG-247` — ceramics_kiln_soak_hold (`PRIMARY`)
- **DON'T:** DO NOT add an extended peak-temperature hold at the end of a glaze firing without accounting for the added cone work.
- **WHEN:** Programming a high-temperature soak or hold at the end of a glaze firing.
- **WHY:** Cones measure heat work (both temperature and time), so holding at peak temperature effectively increases the firing by extra cones, pushing the glaze into overfiring, runs, and boiling blisters.
- **PROOF:** Washington Street Studios ("Understanding Pottery Chapter 19 Glaze Defects", part 2) explains that holding at high temperature adds effective cones because cones respond to combined temperature and time. ([source](https://www.youtube.com/watch?v=zO-X-0BnPRc))

### `MFG-249` — ceramics_bisque_firing_earthenware (`PRIMARY`)
- **DON'T:** DO NOT under-bisque earthenware clay bodies whose glaze firing will be near or at the bisque temperature.
- **WHEN:** Bisque-firing low-fire earthenware clay prior to a glaze firing at roughly the same cone or temperature.
- **WHY:** Unburned clay impurities left behind by an inadequate bisque outgas during the glaze firing in vertical bubble streams that freeze into pinholes, and low-fire glaze cycles lack the extra heat work above bisque needed to finish cleaning the clay first.
- **PROOF:** Washington Street Studios ("Understanding Pottery Chapter 19 Glaze Defects", part 3) explains that inadequate bisque causes pinholes mostly on earthenware because cone 6 or 10 firings act as an extended bisque while earthenware glaze firings do not. ([source](https://www.youtube.com/watch?v=zO-X-0BnPRc))

### `MFG-251` — ceramics_bisqueware_surface_prep (`PRIMARY`)
- **DON'T:** DO NOT apply glaze directly onto bisqueware that has dust, shop oil, or bare-hand finger oils on its surface.
- **WHEN:** Handling and prepping bisqueware immediately before dipping, pouring, or brushing glaze.
- **WHY:** Even trace finger oils or fine dust prevent the dried glaze layer from bonding tightly to the clay, so when the glaze melts in the kiln, surface tension pulls the liquid glaze onto itself and curls it back into bare crawling patches.
- **PROOF:** Washington Street Studios ("Understanding Pottery Chapter 19 Glaze Defects", part 4) notes that dust, oil, or even oil from fingers weakens the glaze-to-clay bond enough to make molten glaze curl back and crawl. ([source](https://www.youtube.com/watch?v=zO-X-0BnPRc))

### `MFG-253` — ceramics_glaze_formulation_shrinkage (`PRIMARY`)
- **DON'T:** DO NOT load glaze recipes with excessive fluffy, high-water-retention materials such as zinc oxide or overly fine particles.
- **WHEN:** Formulating or modifying raw glaze recipes where raw materials control drying shrinkage.
- **WHY:** Bulky, fluffy, or overly fine raw materials trap large amounts of water and shrink laterally as they dry, opening drying cracks whose sideways movement shears the underlying clay-to-glaze bond and triggers crawling during firing.
- **PROOF:** Washington Street Studios ("Understanding Pottery Chapter 19 Glaze Defects", part 4) identifies fluffy zinc oxide and excessive fine particles as drivers of sideways drying shrinkage, cracking, and crawling. ([source](https://www.youtube.com/watch?v=zO-X-0BnPRc))

### `MFG-254` — ceramics_bisque_overfiring_absorption (`PRIMARY`)
- **DON'T:** DO NOT overfire bisqueware to the point where the clay loses rapid capillary water absorption before glazing.
- **WHEN:** Firing bisqueware intended for traditional wet glaze application via dipping or pouring.
- **WHY:** Overfired bisque lacks the porosity to suck water straight down into the clay wall; instead, water evaporates from the surface, causing the glaze layer to shrink sideways, crack, and detach from the clay before melting into crawled patches.
- **PROOF:** Washington Street Studios ("Understanding Pottery Chapter 19 Glaze Defects", part 4) explains that overfired bisque cannot pull glaze water down quickly, letting surface evaporation cause sideways shrinkage and crawling. ([source](https://www.youtube.com/watch?v=zO-X-0BnPRc))

### `MFG-255` — ceramics_glaze_thickness_crawling (`PRIMARY`)
- **DON'T:** DO NOT apply an overly thick coat of glaze that dries via lateral evaporation instead of downward suction into the bisque.
- **WHEN:** Applying wet glaze onto bisqueware by dipping, pouring, or multi-coat layering.
- **WHY:** Excessively thick glaze cannot be pulled cleanly downward by bisque suction alone, so evaporation drives sideways shrinkage and cracking that break the hidden glaze-clay bond and cause molten surface tension to retract the glaze into thick-rimmed bare spots.
- **PROOF:** Washington Street Studios ("Understanding Pottery Chapter 19 Glaze Defects", parts 3–4) links thick glaze application to sideways drying shrinkage, weakened subsurface bonding, and crawled patches with piled-up edges. ([source](https://www.youtube.com/watch?v=zO-X-0BnPRc))

### `MFG-272` — drug_device_combination_classification (`PRIMARY`)
- **DON'T:** NEVER classify a drug-device combination product as a medical device if its primary intended purpose is achieved as a drug.
- **WHEN:** Evaluating combination products such as drug-eluting cardiac, peripheral, or urinary stents or silver/iodine-impregnated dressings under Section 201(h)(1).
- **WHY:** FD&C Act Section 201(h)(1) explicitly excludes products that achieve their primary purpose as a drug; early-career engineers frequently misclassify these combinations as pure devices and route them into the wrong regulatory framework.
- **PROOF:** NextGenMedTech ('USFDA Medical Device Submission Explained | 510(k), De Novo & PMA | Complete Introduction', part 3) highlights that early-career practitioners routinely get confused by combination products (cardiac/peripheral/urinary stents, silver or iodine-impregnated dressings) and must check the 'doesn't achieve purpose as a drug' clause. ([source](https://www.youtube.com/watch?v=sB46aiZG8lw))

### `MFG-273` — samd_excluded_software_functions (`PRIMARY`)
- **DON'T:** DO NOT classify standalone healthcare software as Software as a Medical Device (SaMD) when it only performs data storage, administrative support, or electronic patient record functions.
- **WHEN:** Assessing standalone software running independently of medical hardware to determine whether CDRH medical device regulations apply.
- **WHY:** While standalone diagnostic software (e.g., cancer diagnosis) is regulated as SaMD, Section 201(h)(1) excludes storage, administrative, and EHR functions; misclassifying excluded software triggers unnecessary FDA device filings.
- **PROOF:** NextGenMedTech ('USFDA Medical Device Submission Explained | 510(k), De Novo & PMA | Complete Introduction', part 3) contrasts diagnostic SaMD (e.g., cancer diagnosis) against excluded software functions like data storage, administrative support, and electronic patient records. ([source](https://www.youtube.com/watch?v=sB46aiZG8lw))

### `MFG-007` — electronic-components (`ENCYC`)
- **DON'T:** DO NOT use non-solid aluminum electrolytic capacitors whose liquid electrolyte composition has not been chemically validated against internal corrosion and gas evolution under load.
- **WHEN:** High-volume PC and power electronics (motherboards, video cards, power supplies) incorporating sealed, non-solid aluminum electrolytic capacitors.
- **WHY:** A faulty electrolyte formulation corrodes the internal capacitor structure while generating gas; because the aluminum can is sealed, gas pressure builds until the capacitor case physically ruptures, causing premature board-level failure.
- **PROOF:** The 1999–2007 Capacitor Plague across major electronics brands (motherboards, video cards, power supplies), traced to Taiwanese-manufactured capacitors with faulty electrolyte composition. ([source](https://en.wikipedia.org/wiki/Capacitor_plague))

### `MFG-008` — electronics-metallurgy (`ENCYC`)
- **DON'T:** NEVER use pure or almost-pure tin solder across closely spaced solder pads in electrical assemblies without whisker-suppression controls (alloying additions like copper, nickel, or lead; controlled annealing; or conformal coatings).
- **WHEN:** Electrical devices with adjacent exposed metal solder pads operating under residual or mechanical compressive stress over multi-year service lives.
- **WHY:** Compressive stress drives crystalline metal whisker extrusion from pure tin over time; conductive hair-like tendrils grow across the gap between adjacent solder pads and bridge them, causing delayed electrical short circuits.
- **PROOF:** Documented tin-whisker short circuits in early 20th-century vacuum-tube electronics built with pure or almost-pure tin solder. ([source](https://en.wikipedia.org/wiki/Whisker_%28metallurgy%29))

### `MFG-015` — materials-compliance (`ENCYC`)
- **DON'T:** DO NOT replace tin-lead solder with lead-free tin solder to meet hazardous-substance mandates (such as EU RoHS) without concurrently re-engineering annealing schedules, copper/nickel alloying, or conformal coatings.
- **WHEN:** Transitioning consumer or industrial electronics manufacturing from traditional tin-lead solders to lead-free tin solders under environmental regulations (e.g., EU RoHS lead ban effective 2006).
- **WHY:** Lead traditionally acts as a metallurgical inhibitor that slows whisker growth in tin-based solders; stripping lead out without compensatory mitigation restores rapid whisker growth under compressive stress, reintroducing short-circuit failures across solder pads.
- **PROOF:** Post-2006 EU RoHS lead ban in consumer electronics forced an industry-wide re-focus on whisker formation and mitigation in lead-free solders. ([source](https://en.wikipedia.org/wiki/Whisker_%28metallurgy%29))

## Tier A — Empirical Failure Modes & Postmortems (106)

### `MFG-114` — cross_grain_fastening (`PRIMARY`)
- **DON'T:** NEVER substitute solid lumber for plywood in a plan and screw it straight through circular pre-drilled holes into perpendicular cross rails without slotting the rail holes.
- **WHEN:** Attaching a solid wood tabletop to perpendicular wooden cross rails or stretchers designed originally for dimensionally stable sheet goods.
- **WHY:** Solid lumber expands and contracts across the grain with seasonal humidity shifts while perpendicular cross rails remain fixed in longitudinal length; round screw holes lock the two axes together, forcing the top to split or warp unless routed slots let screws slide laterally.
- **PROOF:** Fine Woodworking #242 coffee table plan adaptation requiring routed countersunk/counterbored slots (LeeValley method) when replacing plywood top with solid lumber. ([source](https://woodworking.stackexchange.com/questions/843/how-can-i-attach-a-solid-table-top-to-perpendicular-cross-rails))

### `MFG-115` — anisotropic_grain_joinery (`PRIMARY`)
- **DON'T:** DO NOT rigidly fasten or glue cross-grain assemblies across boards containing crotch or burl figure without floating grooves, one-end anchoring, or sliding buttons.
- **WHEN:** Joining boards with radial or tangential grain against longitudinal grain, or machining crotch and burl stock where grain direction shifts up to 90 degrees within one board.
- **WHY:** Longitudinal wood movement is negligible while radial and tangential movement is substantial, and wildly shifting grain in crotches or burls creates unpredictable multi-axis expansion vectors; rigid fixing guarantees internal stress buildup that will inevitably crack or distort the joint.
- **PROOF:** Woodworking.SE #908 practitioner analysis of radial-to-tangential cross-grain joins and up-to-90-degree localized grain reversals in crotch and burl lumber. ([source](https://woodworking.stackexchange.com/questions/908/what-general-considerations-do-i-need-to-take-into-account-for-wood-movement))

### `MFG-116` — lumber_acclimation (`PRIMARY`)
- **DON'T:** NEVER machine and glue up lumber conditioned only in an unheated garage for indoor furniture, nor rely on surface finishes to halt post-glue moisture equilibration.
- **WHEN:** Building indoor furniture panels in a garage or workshop whose ambient relative humidity differs from the heated/conditioned destination room.
- **WHY:** Wood exchanges moisture through even finished surfaces until it reaches Equilibrium Moisture Content with its final room; lumber milled flat at garage humidity (e.g., 12% MC) rapidly desorbs or absorbs moisture once brought indoors, driving uneven shrinkage and severe panel buckling within weeks.
- **PROOF:** Failure case of a 2'x3' 6/4 pine dresser top planed from 2x4s at 12% MC in a garage that warped and buckled within weeks of moving indoors. ([source](https://woodworking.stackexchange.com/questions/25/how-can-i-minimize-warp-due-to-wood-movement-when-gluing-up-a-panel))

### `MFG-117` — raw_material_qualification (`PRIMARY`)
- **DON'T:** DO NOT buy "regularized" or S4S dimensional store lumber for millimeter-accuracy assemblies without verifying its moisture content with a moisture meter against target EMC.
- **WHEN:** Sourcing construction-grade or home-center surfaced lumber for tight-tolerance furniture or precision joinery.
- **WHY:** Dimensional lumber is surfaced straight before full drying; if the stock is still green or above Equilibrium Moisture Content—especially plainsawn cuts from fast-grown small trees—subsequent drying induces differential tangential/radial shrinkage that twists and bows previously straight beams.
- **PROOF:** Woodworking.SE #1582 diagnostic showing commercial dimensional lumber is milled straight while green/wet and warps downstream during natural drying. ([source](https://woodworking.stackexchange.com/questions/1582/how-can-i-deal-with-wood-from-diy-stores-that-is-crooked-and-may-or-may-not-be-d))

### `MFG-118` — breadboard_joinery (`PRIMARY`)
- **DON'T:** NEVER attach a breadboard end with a continuous cross-width glue line, glued biscuits across the full span, or tightly fitted pegs and screws at the outer ends.
- **WHEN:** Mounting a perpendicular breadboard end across the end grain of a wide solid-wood tabletop using mortise-and-tenon, biscuit, dowel, or tongue-and-groove joints.
- **WHY:** The main tabletop expands and contracts substantially across its width while the perpendicular breadboard remains fixed along its grain length; a continuous glue line or un-slotted outer pins restrain that cross-grain movement and concentrate tensile stress until the tabletop cracks along the grain.
- **PROOF:** Popular Woodworking and AlLadd.com breadboard joint rules mandating center-only positive attachment with elongated outer peg mortises or sliding dovetails. ([source](https://woodworking.stackexchange.com/questions/2054/how-does-one-properly-mount-a-breadboard-end))

### `MFG-119` — monolithic_slab_drying (`PRIMARY`)
- **DON'T:** NEVER leave the center pith intact or wedge another rigid piece of wood inside a hollowed green tree round while drying thick monolithic cross-sections.
- **WHEN:** Seasoning full-cross-section tree rounds or thick green slabs (around 12 inches thick) destined for tabletops or workbenches.
- **WHY:** The outer circumference dries and shrinks radially and tangentially far faster than the moist interior (which dries at roughly 1 year per inch of thickness); retaining the center pith or plugging a cored center blocks inward contraction, guaranteeing deep radial splitting and checking.
- **PROOF:** Case of a 4-foot diameter, 1-foot thick green western cedar round where exterior-first drying (~1 year/inch) and locked center pith induce firewood-like radial checking. ([source](https://woodworking.stackexchange.com/questions/2112/how-can-i-keep-a-cedar-tree-round-from-checking))

### `MFG-120` — clearance_tolerancing (`PRIMARY`)
- **DON'T:** NEVER hand-plane solid-wood drawer sides to a zero-clearance tight fit in their case openings when building during dry winter months.
- **WHEN:** Fitting solid-wood drawers onto wooden runners during low-humidity winter conditions without using dimensionally stable MDF or plywood sides.
- **WHY:** Solid drawer sides fitted tightly at winter moisture content absorb ambient moisture during humid summer months and expand vertically across the grain; without roughly 1/8" of vertical movement allowance, the swollen drawer height exceeds the runner-to-runner opening and binds the drawer shut.
- **PROOF:** Woodworking.SE #349 drawer-fitting analysis establishing ~1/8" clearance requirements between top and bottom wooden runners to absorb summer humidity swelling. ([source](https://woodworking.stackexchange.com/questions/349/planning-for-wood-movement-in-drawers))

### `MFG-121` — pocket_screw_constraints (`PRIMARY`)
- **DON'T:** NEVER drive rigid pocket-hole screws through both opposing long aprons into a solid planked tabletop to secure the base.
- **WHEN:** Fastening a solid-wood planked tabletop to long aprons that run perpendicular to the expansion axis of the top planks.
- **WHY:** Unlike mild-steel nails that can yield slightly in shear, rigid pocket-hole screws placed along both opposing long aprons lock the tabletop's cross-grain width at two boundaries; seasonal expansion or contraction then forces either the screws to bend/snap or the tabletop planks to bow, pull free, and split.
- **PROOF:** Woodworking.SE #3685 structural breakdown contrasting rigid dual-apron pocket-hole screw trios against compliant table buttons, Z-clips, or bendable mild-steel nails. ([source](https://woodworking.stackexchange.com/questions/3685/do-pocket-hole-screws-allow-for-proper-expansion-and-contraction-in-planked-tabl))

### `MFG-122` — outdoor_panel_assembly (`PRIMARY`)
- **DON'T:** NEVER glue vertical solid-wood side planks into a continuous wide panel and rigidly screw them across the grain to top and bottom horizontal frames in an outdoor planter.
- **WHEN:** Building exterior boxes or planters with vertical solid boards screwed across the grain into horizontal top and bottom 2x4 frames.
- **WHY:** When vertical boards are edge-glued into a single wide panel and screwed rigidly to horizontal rails, cumulative cross-grain expansion from outdoor moisture cycles acts perpendicular to the fixed longitudinal frame and literally tears the planter joinery apart, whereas unglued gapped slats absorb movement individually.
- **PROOF:** Woodworking.SE #4029 cedar planter box review showing vertical slats only survive when spaced apart rather than glued into a monolithic cross-grain panel. ([source](https://woodworking.stackexchange.com/questions/4029/is-this-cedar-planter-box-design-asking-for-problems-w-wood-movement))

### `MFG-123` — asymmetric_surface_sealing (`PRIMARY`)
- **DON'T:** NEVER pour a thick epoxy resin flood coat over only the top and edges of a wide solid-wood slab while leaving the underside raw and unsealed.
- **WHEN:** Applying a rigid, thick cured epoxy coating over large solid-wood slabs (e.g., 42" x 84" x 1.25" red cedar) exposed to ambient humidity fluctuations.
- **WHY:** An unsealed underside admits and releases atmospheric moisture much faster than the epoxy-encapsulated top face, creating a sharp moisture gradient across the slab thickness that cups/bows the panel and builds interfacial stress sufficient to split or delaminate the rigid cured epoxy layer.
- **PROOF:** 42" x 84" x 1.25" red cedar tabletop epoxy-finishing analysis requiring multiple underside sealing coats (e.g., lacquer) to prevent unilateral moisture warp and epoxy cracking. ([source](https://woodworking.stackexchange.com/questions/2808/epoxy-resin-and-wood-movement))

### `MFG-124` — edge_lamination_process (`PRIMARY`)
- **DON'T:** NEVER laminate construction-grade softwood 2x4s with knots, center pith, non-parallel mating edges, or un-alternated growth-ring orientations into a wide panel.
- **WHEN:** Edge-gluing cheap framing softwoods (pine, spruce, fir) into wide tabletops or structural slabs.
- **WHY:** Knots and pith cause erratic local shrinkage, imperfectly parallel mating joints leave internal compliance for boards to shift, and aligning growth rings in the same direction sums individual cupping forces across all strips, twisting opposing corners of the laminated panel out of plane.
- **PROOF:** Severe wind/opposing-corner warp failure of a tabletop glued from seven construction 2x4s lacking pith exclusion, perfectly parallel glue edges, and alternating end-grain orientation. ([source](https://woodworking.stackexchange.com/questions/3222/how-can-i-fix-warping-on-board-made-of-glued-2x4s))

### `MFG-125` — wet_contact_joinery (`PRIMARY`)
- **DON'T:** NEVER repair moisture-failed planter corner joints by simply re-gluing them without adding an internal plastic soil barrier or switching to compliant nail fasteners.
- **WHEN:** Constructing or repairing wooden planters or containers holding damp soil subjected to repeated watering cycles.
- **WHY:** Direct contact between wet soil and interior wood surfaces drives extreme, localized moisture swelling at the corner joints; rigid wood glue cannot accommodate the cyclic cross-grain dimensional swing and pops open repeatedly unless soil moisture is isolated by a drained plastic liner or resisted by ductile nails.
- **PROOF:** Woodworking.SE #1048 failure diagnosis of a warped $5 yard-sale planter box whose glued corners failed from direct wet-dirt contact rather than ambient weather. ([source](https://woodworking.stackexchange.com/questions/1048/can-corner-joints-on-a-planter-box-that-are-warped-and-coming-apart-be-fixed))

### `MFG-126` — hybrid_core_cladding (`PRIMARY`)
- **DON'T:** NEVER butt and glue solid-wood planks edge-to-edge on top of a plywood core without leaving inter-plank expansion slop or omitting plank-to-plank glue.
- **WHEN:** Cladding a dimensionally stable plywood substrate with solid-wood planks (e.g., 5" wide yellow pine boards) for indoor or outdoor tabletops.
- **WHY:** Plywood exhibits negligible expansion in both axes while solid pine expands across its width (~1/16" per 5" plank over a 5% moisture swing using a 0.0029 factor); gluing planks to each other over an immobile substrate accumulates movement across the full panel and shears the bond or buckles the surface, whereas unglued shiplap with ~1/16" gap absorbs movement per board.
- **PROOF:** Melissa Table construction analysis (5/8" reclaimed pine shiplap over 3/4" plywood core) calculating 5" x 5% MC x 0.0029 = 0.0725" (~1/16") required shiplap gap per plank. ([source](https://woodworking.stackexchange.com/questions/3703/how-can-i-create-a-planked-wood-table-top-with-a-plywood-core))

### `MFG-127` — regional_emc_calibration (`PRIMARY`)
- **DON'T:** NEVER enforce North American workshop relative-humidity or wood moisture-content targets (e.g., 40% RH) blindly when fabricating domestic furniture in damper regional climates.
- **WHEN:** Setting workshop dehumidification or drying targets for furniture destined for homes in humid regions such as the British Isles or damp European interiors.
- **WHY:** Published North American MC/RH figures reflect drier domestic climates and can be less than half the equilibrium moisture content of naturally damper British or Irish homes; artificially drying shop stock to US benchmarks guarantees the finished furniture will rapidly absorb moisture and swell or warp after delivery.
- **PROOF:** Woodworking.SE #4096 Central European / British Isles workshop calibration finding that matching US MC benchmarks instead of local domestic humidity can leave wood at half its equilibrium MC. ([source](https://woodworking.stackexchange.com/questions/4096/what-is-the-proper-humidity-for-a-shop-and-how-should-i-achieve-it))

### `MFG-128` — pressure_treated_drying (`PRIMARY`)
- **DON'T:** DO NOT dry chemical-wet pressure-treated lumber stacked flat without stickers or assume it requires a year-long green-wood drying schedule.
- **WHEN:** Staging freshly purchased, chemical-saturated pressure-treated pine outdoors before joinery or finishing.
- **WHY:** Treatment moisture is induced free water rather than bound intracellular moisture; without stickered outdoor airflow it remains trapped in the stack, whereas with airflow it dissipates in roughly two weeks rather than requiring a year-long seasoning cycle.
- **PROOF:** Woodworking StackExchange ("Does pressure treated lumber need to reach a proper moisture content before use?", 4-vote answer): distinguishes bound cellular moisture from induced chemical moisture and specifies outdoor stickering with airflow clears induced moisture in a couple of weeks. ([source](https://woodworking.stackexchange.com/questions/631/does-pressure-treated-lumber-need-to-reach-a-proper-moisture-content-before-use))

### `MFG-129` — wet_lumber_fastening (`PRIMARY`)
- **DON'T:** DO NOT leave bolted or nailed assemblies built from wet pressure-treated lumber uninspected without post-drying fastener re-tightening.
- **WHEN:** Assembling outdoor structures such as benches by nailing or bolting freshly delivered, chemical-wet pressure-treated lumber directly.
- **WHY:** Although induced treatment moisture does not block immediate nailed or bolted framing, the wet boards are heavier during assembly and contract as excess moisture evaporates, loosening mechanical joints unless fasteners are re-tightened after drying.
- **PROOF:** Woodworking StackExchange ("Does pressure treated lumber need to reach a proper moisture content before use?", 4-vote answer): notes nailed or bolted builds can proceed without waiting only if the builder accounts for heavier stock and tightens fasteners once the lumber dries further. ([source](https://woodworking.stackexchange.com/questions/631/does-pressure-treated-lumber-need-to-reach-a-proper-moisture-content-before-use))

### `MFG-130` — rough_cut_stress_relief (`PRIMARY`)
- **DON'T:** DO NOT perform final precision milling immediately after rough-cutting dried lumber without waiting up to one day for tension release.
- **WHEN:** Machining dried, shop-acclimated lumber from rough cuts down to final project dimensions where assembly tolerances cannot absorb warp.
- **WHY:** Rough-cutting and initial milling relieve internal stresses inside the board, causing latent tension to deform the workpiece almost immediately or within about 24 hours and ruining final dimensional accuracy if finish cuts are executed right away.
- **PROOF:** Woodworking StackExchange ("Proper sequence of acclimating wood for building", 4-vote answer): states that internal tensions released by rough cutting manifest from almost immediately up to a day or so. ([source](https://woodworking.stackexchange.com/questions/629/proper-sequence-of-acclimating-wood-for-building))

### `MFG-131` — shop_acclimation_window (`PRIMARY`)
- **DON'T:** DO NOT hold rough-cut or acclimated boards for weeks beyond ~7 days pre-mill and ~1 day post-rough-cut expecting additional stability.
- **WHEN:** Scheduling shop acclimation and post-rough-cut rest intervals for already-dried lumber prior to final dimensioning and joinery.
- **WHY:** Initial shop humidity equilibration completes within roughly a week (modulated by species, cut, and assembly tolerance) and internal cutting stresses surface within a day; waiting much longer adds no stabilization and only exposes milled stock to ongoing weather-driven wood movement.
- **PROOF:** Woodworking StackExchange ("Proper sequence of acclimating wood for building", 4-vote answer): caps pre-mill acclimation at up to ~1 week and post-rough-cut tension expression at ~1 day, noting longer waits only encounter normal weather-driven wood movement. ([source](https://woodworking.stackexchange.com/questions/629/proper-sequence-of-acclimating-wood-for-building))

### `MFG-132` — injection_molding_resin_qc (`PRIMARY`)
- **DON'T:** DO NOT use recycled plastic pellets instead of virgin resin for injection-molded production enclosures.
- **WHEN:** When staging raw polymer pellets for quality-sensitive or structural injection molding production runs.
- **WHY:** Recycled plastic loses mechanical integrity and becomes brittle during reprocessing, causing molded enclosures to crack or suffer quality defects off the press.
- **PROOF:** nktbuilds Shenzhen injection molding factory walkthrough with supplier representative Coco, who explained they stage brand-new virgin plastic pellets rather than recycled plastic because recycled resin turns brittle and causes defects. ([source](https://www.youtube.com/watch?v=HQP9-Z2PS4M))

### `MFG-133` — additive_to_injection_scaling (`PRIMARY`)
- **DON'T:** DO NOT keep scaling Multi Jet Fusion (MJF) 3D printing toward 10,000 units instead of cutting injection-molding tooling.
- **WHEN:** When hardware production volume moves past a few hundred initial units toward 10,000-unit scale.
- **WHY:** While MJF works economically for a couple hundred units, per-part print costs do not amortize and become prohibitively expensive at 10,000 units compared to injection molding.
- **PROOF:** nktbuilds hardware production breakdown contrasting MJF suitability at a couple hundred units against unsustainable per-part costs at 10,000 units, forcing the transition to injection molding. ([source](https://www.youtube.com/watch?v=HQP9-Z2PS4M))

### `MFG-134` — injection_molding_low_volume_sourcing (`PRIMARY`)
- **DON'T:** DO NOT skip quoting injection molding for 250-unit annual runs by assuming every molder enforces 100,000+ part minimums.
- **WHEN:** When transitioning low-to-medium volume parts (around 250 units/year) out of 3D printing or evaluating molding partners.
- **WHY:** Large molders enforce steep MOQs that block small runs, whereas low-volume partners profitably run 250 parts/year—assuming uniform high MOQs traps teams in expensive per-unit 3D printing.
- **PROOF:** Zach Allen (CEO of Plastic Designs Incorporated) on Print Farm Academy explaining that while some molders impose massive volume requirements, PDI profitably runs customer orders as low as 250 parts per year. ([source](https://www.youtube.com/watch?v=VYKvrX65G_U))

### `MFG-135` — injection_molding_tooling_capex (`PRIMARY`)
- **DON'T:** DO NOT assume injection-molding tooling always costs tens or hundreds of thousands of dollars before scoping a $3,500-$5,000 entry mold.
- **WHEN:** When budgeting initial capital expenditure to transition a 3D-printed part (e.g., $0.85/part) into production tooling.
- **WHY:** Assuming every mold requires $50k-$100k+ causes teams to abandon injection molding prematurely or over-budget, when low-capex $3,500-$5,000 molds are viable depending on part requirements and production partner.
- **PROOF:** Zach Allen (CEO of Plastic Designs Incorporated) on Print Farm Academy citing real production molds built as cheaply as $3,500 and ~$5,000, contrasted against Print Farm Academy's $35,000 tooling spend to replace $0.85 3D-printed parts. ([source](https://www.youtube.com/watch?v=VYKvrX65G_U))

### `MFG-138` — framed_solid_panel_joinery (`PRIMARY`)
- **DON'T:** NEVER enclose a solid wood panel on all four sides inside a tight-fitting solid hardwood frame without leaving seasonal expansion and contraction space.
- **WHEN:** Designing framed solid wood tabletops, cabinet doors, or box panels that span across the grain of the center stock.
- **WHY:** Because the solid center panel moves across its width while the surrounding frame stiles remain fixed in length, a tight four-sided frame alternates between leaving sunken gaps during dry winter shrinkage and buckling or splitting the frame during humid summer expansion.
- **PROOF:** Rob Cosman (RobCosman.com, "Strategies to minimize wood movement") points to a sample panel and explains that trapping it inside a solid hardwood frame all the way around causes it to sit flush in some seasons, sink in during others, and risk failure as it moves. ([source](https://www.youtube.com/watch?v=zbVs4LHMBDI))

### `MFG-139` — table_saw_reaction_wood_ripping (`PRIMARY`)
- **DON'T:** NEVER rip boards with visible wavy, swirling, or twisted grain on a table saw expecting flat stock or a stress-free cut.
- **WHEN:** Selecting rough hardwood boards, jointing one reference edge, and ripping them to width on a table saw for flat furniture components.
- **WHY:** Wavy and twisted grain traps substantial internal reaction stress inside the board; once the saw kerf severs the fibers after jointing, that stored tension releases and pinches the spinning blade mid-cut while warping the ripped pieces out of flat.
- **PROOF:** Rob Cosman (RobCosman.com, "Strategies to minimize wood movement") holds up a wavy-grained mahogany-lookalike board and warns from shop experience that jointing an edge and ripping it on the table saw will cause the kerf to bind on the blade. ([source](https://www.youtube.com/watch?v=zbVs4LHMBDI))

### `MFG-140` — lumber_grain_orientation_selection (`PRIMARY`)
- **DON'T:** DO NOT use flat-sawn lumber for an unsupported single-piece solid wood top when flatness stability is critical.
- **WHEN:** Selecting stock for a wide solid wood top or lid that will not be mechanically restrained at its ends by dovetails or structural joinery.
- **WHY:** In flat-sawn lumber, curved annual growth rings naturally attempt to straighten out as the board dries or shifts moisture content, driving pronounced cupping across the width, whereas quartersawn stock with grain perpendicular to the face resists cupping.
- **PROOF:** Rob Cosman (RobCosman.com, "Strategies to minimize wood movement") contrasts flat-sawn and quartersawn sample blocks, noting that flat-sawn ring lines want to straighten and cup, making quartersawn mandatory unless end joinery like dovetails holds the piece flat. ([source](https://www.youtube.com/watch?v=zbVs4LHMBDI))

### `MFG-141` — thickness_planer_stress_balancing (`PRIMARY`)
- **DON'T:** NEVER plane all excess thickness off a single face of a jointed board when milling 4/4 lumber down to thin stock such as 7/16-inch drawer sides.
- **WHEN:** Dimensioning roughly 1-inch (4/4) rough-sawn lumber (such as poplar) after flattening one reference face on the jointer.
- **WHY:** Removing material exclusively from one side leaves unbalanced internal drying stresses and differing moisture gradients between the untouched outer skin and newly exposed core, causing the thin finished board to cup or warp shortly after planing.
- **PROOF:** Rob Cosman (RobCosman.com, "Strategies to minimize wood movement") demonstrates on a 4/4 poplar board that planing down to 7/16 inch requires alternating passes on both faces to isolate the center section rather than taking all waste off one side. ([source](https://www.youtube.com/watch?v=zbVs4LHMBDI))

### `MFG-142` — rough_lumber_resawing_stability (`PRIMARY`)
- **DON'T:** NEVER resaw a 4/4 board straight down the middle to yield two final-dimension 7/16-inch parts for immediate assembly.
- **WHEN:** Trying to split 1-inch rough lumber in half to maximize yield for thin, precision-fitted drawer sides or panels.
- **WHY:** Opening the center of the board abruptly releases locked-in internal stresses and exposes fresh interior wood on only one face of each half, causing immediate cupping or twist unless the split halves are left oversized and allowed to sit and acclimate.
- **PROOF:** Rob Cosman (RobCosman.com, "Strategies to minimize wood movement") warns against splitting 4/4 poplar down the center for two 7/16-inch drawer sides, advising instead to take a balanced center section or let split pieces sit to acclimate before final milling. ([source](https://www.youtube.com/watch?v=zbVs4LHMBDI))

### `MFG-143` — milled_stock_air_acclimation (`PRIMARY`)
- **DON'T:** NEVER lay freshly milled boards flat directly on a workbench or stacked tight without stickers while acclimating in the shop.
- **WHEN:** Storing rough-milled or semi-dimensioned boards between initial flattening and final planing to let internal stresses and moisture settle.
- **WHY:** Trapping the underside of a board against a benchtop or another board blocks airflow and moisture exchange on one face while the exposed top face dries or absorbs humidity freely, creating a moisture differential that immediately cups the stock.
- **PROOF:** Rob Cosman (RobCosman.com, "Strategies to minimize wood movement") demonstrates standing milled drawer stock on edge up high or stacking boards separated by uniform-thickness stickers (sometimes clamped) so air circulates evenly around all four faces. ([source](https://www.youtube.com/watch?v=zbVs4LHMBDI))

### `MFG-144` — two_stage_milling_acclimation (`PRIMARY`)
- **DON'T:** NEVER mill rough lumber straight to final thickness and cut joinery on the same day for precision furniture components.
- **WHEN:** Milling critical solid wood parts such as drawer sides from rough-sawn hardwood where dead-flat stability is required.
- **WHY:** Planing away the outer shell alters the board's internal stress balance and moisture equilibrium gradually; parts dimensioned and joined immediately will warp, twist, or rock after assembly as delayed movement settles in over days or weeks.
- **PROOF:** Rob Cosman (RobCosman.com, "Strategies to minimize wood movement") details a two-stage workflow: mill rough stock close to size (plus extra spare boards), let it sit stickered or on edge for a couple of weeks to acclimate, then finish-mill and cull any movers. ([source](https://www.youtube.com/watch?v=zbVs4LHMBDI))

### `MFG-145` — drawer_box_twisted_stock_culling (`PRIMARY`)
- **DON'T:** NEVER use a twisted board that rocks corner-to-corner on a flat surface for thin drawer sides, even though mild cupping can be pulled flat.
- **WHEN:** Inspecting milled thin drawer stock (such as 13.5 x 4.5 x 3/8-inch drawer sides) right before cutting dovetails and assembling the drawer.
- **WHY:** Tight, glued front and back dovetails can force mild cross-width cupping flat, but diagonal corner-to-corner twist cannot be neutralized by end joinery and transmits wind directly into the assembled box, destroying squareness and drawer fit.
- **PROOF:** Rob Cosman (RobCosman.com, "Strategies to minimize wood movement") contrasts a mildly cupped 3/8-inch drawer side (which tight glued dovetails hold flat) with a board that rocks corner-to-corner, stating twisted stock must stay nowhere near a precision drawer. ([source](https://www.youtube.com/watch?v=zbVs4LHMBDI))

### `MFG-146` — post_acclimation_twist_remediation (`PRIMARY`)
- **DON'T:** DO NOT re-joint and re-plane a board that twisted after initial rough milling and trust it in a finished piece of furniture.
- **WHEN:** Re-inspecting stickered or edge-stored boards a couple of weeks after initial rough milling prior to final dimensioning.
- **WHY:** Although re-jointing and planing temporarily restores flat surfaces, a board that twisted once harbors persistent grain or stress defects that repeatedly reassert themselves over time, causing the twist to return and compromise finished joinery.
- **PROOF:** Rob Cosman (RobCosman.com, "Strategies to minimize wood movement") advises culling any board that moved badly during acclimation—relegating twisted stock to short offcuts or shelving it rather than risking an entire piece of fine furniture. ([source](https://www.youtube.com/watch?v=zbVs4LHMBDI))

### `MFG-148` — hardwood_lumber_overage_purchasing (`PRIMARY`)
- **DON'T:** NEVER buy close to exact project board-footage (such as 11 board feet for a 10 board-foot build); always purchase roughly 40% extra hardwood (13–14 boards for 10 needed).
- **WHEN:** Sourcing rough hardwood lumber for a furniture build where straight grain, clean appearance, and post-milling flatness are required.
- **WHY:** Buying minimal overage strips away your ability to cull wavy-grained boards or boards that twist during two-stage acclimation, forcing you to build critical parts out of unstable stock that binds on saws and warps finished joinery.
- **PROOF:** Rob Cosman (RobCosman.com, "Strategies to minimize wood movement") states his shop factors roughly a 40% waste factor on hardwood builds—buying 13 or 14 boards when 10 are needed—specifically so misbehaving boards can be rejected after milling. ([source](https://www.youtube.com/watch?v=zbVs4LHMBDI))

### `MFG-150` — contract_manufacturing_economics (`PRIMARY`)
- **DON'T:** DO NOT expect standard US automated contract manufacturers to take small production runs in the hundreds of units.
- **WHEN:** When trying to source domestic automated manufacturing for an early hardware batch of 100s of units before reaching 100k-unit scale.
- **WHY:** Automation economics dictate running machines at ~100% or 0% capacity; running at 0% keeps capacity free for massive volume orders, whereas a 100-unit startup ties up machines, adds maintenance risk, and either goes bankrupt or moves to China next round.
- **PROOF:** HN veteran bsder in "Hardware startups should consider local manufacturing", explaining why US factories decline runs of 100s of units because the opportunity cost of losing a 100% volume order from an occupied or maintenance-bound machine exceeds the profit. ([source](https://news.ycombinator.com/item?id=8846202))

### `MFG-151` — enclosure_prototyping_materials (`PRIMARY`)
- **DON'T:** DO NOT rely on consumer hobbyist FDM printers (MakerBot-class) to fabricate functional instrument or device enclosures.
- **WHEN:** When producing low-volume prototype device cases that require structural engineering polymers or production-like hardness.
- **WHY:** Hobbyist desktop printers lack durable engineering materials like nylon; outsourcing nylon prints or casting high-durometer liquid silicone rubber inside a silicone negative mold pulled from a 3D-printed positive delivers near-plastic rigidity without tooling cost.
- **PROOF:** HN veteran bsder in "Hardware startups should consider local manufacturing", recommending outsourcing nylon 3D prints or building silicone negative molds from 3D-printed positives to cast liquid silicone rubber parts nearly as hard as plastics. ([source](https://news.ycombinator.com/item?id=8846202))

### `MFG-152` — supply_chain_bom_sourcing (`PRIMARY`)
- **DON'T:** DO NOT evaluate US vs. China manufacturing for a multi-hundred-component BOM solely on direct factory labor or unit assembly price.
- **WHEN:** When sourcing a medium-complexity consumer hardware product containing roughly 250 distinct BOM components.
- **WHY:** In the US, component makers sit behind multiple middleman layers that each extract margin and many specialized parts cannot be sourced locally at all, whereas Chinese manufacturing cities co-locate component suppliers in immediate proximity.
- **PROOF:** HN veteran rebootthesystem in "Hardware startups should consider local manufacturing", contrasting sourcing a 250-component BOM in the US (distributor profit layers and unavailable components) against China's manufacturing cities. ([source](https://news.ycombinator.com/item?id=8846202))

### `MFG-153` — factory_quality_assurance (`PRIMARY`)
- **DON'T:** DO NOT accept a contract manufacturer's ISO9001 certificate or written QA sampling policy without physically inspecting execution on the line.
- **WHEN:** When qualifying an ISO9001-certified factory before committing production volume or trusting factory-side inspection.
- **WHY:** Having a documented random-selection and testing policy on paper does not mean operators follow it; failing to inspect the factory and observe live testing lets unscreened defects ship straight to customers.
- **PROOF:** HN veteran kweks in "Hardware startups should consider local manufacturing", warning that even with ISO9001 factories you must inspect the plant and verify their random-selection and testing procedures in practice rather than just reading the policy. ([source](https://news.ycombinator.com/item?id=8846202))

### `MFG-154` — regulatory_compliance_verification (`PRIMARY`)
- **DON'T:** DO NOT trust a supplier's CE compliance claim or accept their PDF test report and certificate without verifying the approval number directly with the accredited lab.
- **WHEN:** When sourcing pre-certified modules (e.g., Espressif-based boards) or OEM hardware where the supplier claims existing CE certification.
- **WHY:** Suppliers routinely fabricate completely fake test lab reports and fake compliance certificates; without contacting the claimed accredited lab with the approval number (or having your own lab audit the accreditation and hardware), you can ship illegal, non-compliant devices.
- **PROOF:** HN veteran asdefghyk in "Ask HN: How does one go about bringing a hardware product to market?", warning that products often come with completely fake lab reports and certificates unless you contact the accredited testing lab to confirm the approval number, company, and product match. ([source](https://news.ycombinator.com/item?id=30586175))

### `MFG-155` — small_batch_enclosure_manufacturing (`PRIMARY`)
- **DON'T:** DO NOT assume buying an off-the-shelf enclosure and CNC-machining custom cutouts ("semi-custom") is inexpensive in small production quantities.
- **WHEN:** When designing enclosures and power architectures for low-volume hardware runs before injection-molding scale is reached.
- **WHY:** Machining custom cutouts into stock enclosures still triggers high setup and per-part machining fees at low volumes, leaving both full-custom and semi-custom cases costly alongside small-batch off-the-shelf power supplies.
- **PROOF:** HN veteran buescher in "Ask HN: How does one go about bringing a hardware product to market?", explaining that small-volume enclosures are expensive either as full-custom builds or as semi-custom stock cases with machined holes, and small-qty off-the-shelf power supplies are also relatively expensive. ([source](https://news.ycombinator.com/item?id=30586175))

### `MFG-156` — hardware_bom_costing (`PRIMARY`)
- **DON'T:** DO NOT conceptualize or estimate a hardware product's BOM cost without explicitly quoting every cable harness and board-to-board connector.
- **WHEN:** When doing early-stage unit-economics estimation and mechanical/electrical packaging for multi-board or sensor-connected hardware.
- **WHY:** Engineers mentally design systems around PCBs and enclosures while forgetting interconnects, causing severe BOM cost shock later when custom cable harnesses and industrial connectors account for a disproportionate share of assembly cost.
- **PROOF:** HN veteran buescher in "Ask HN: How does one go about bringing a hardware product to market?", observing that builders repeatedly get hung up on cable harness and connector costs because they conceptualize the design in their mind without them. ([source](https://news.ycombinator.com/item?id=30586175))

### `MFG-157` — hardware_production_engineering (`PRIMARY`)
- **DON'T:** DO NOT rely on working at a product development consultancy to learn how to bring a hardware product all the way into volume production.
- **WHEN:** When gaining hardware commercialization experience or choosing where to learn Design for Manufacturing and component substitution.
- **WHY:** Consultancies rarely own sustained factory ramp, ongoing parts substitution during component shortages, and post-launch yield fixes, leaving engineers blind to critical production realities only learned inside companies that ship physical products.
- **PROOF:** HN veteran buescher in "Ask HN: How does one go about bringing a hardware product to market?", advising builders to work at a company that actually makes products because consultancies will not teach you production bring-up or real-world parts substitution. ([source](https://news.ycombinator.com/item?id=30586175))

### `MFG-158` — rapid_prototyping_3d_printing (`PRIMARY`)
- **DON'T:** DO NOT order bulk copies of a first-revision 3D-printed snap-fit part just to amortize steep flat-rate shipping fees (such as $50 shipping on a $5 print).
- **WHEN:** When ordering initial 3D-printed mechanical prototypes with snap-fit features from rapid-prototyping bureaus.
- **WHY:** First-revision 3D-printed snap-fit clearances and tolerances almost never fit properly on the initial print, so buying extra units to lower per-piece shipping cost only sends more unusable plastic straight to the trash.
- **PROOF:** HN practitioner michaelt in "Launch HN: Jiga (YC W21) – Faster custom parts for hardware products", describing bureaus quoting $5 for 5 prints plus $50 shipping and noting that ordering more copies for efficiency is futile because the first print of a snap-fit part won't fit and ends up in the trash anyway. ([source](https://news.ycombinator.com/item?id=26066276))

### `MFG-159` — contract_manufacturer_vetting (`PRIMARY`)
- **DON'T:** DO NOT commit production orders to a custom-parts manufacturer based on enterprise client references alone without running a live test order first.
- **WHEN:** When onboarding a new CNC, sheet-metal, or custom fabrication shop for production hardware components.
- **WHY:** Quoting, lead times, and execution fluctuate with geometry, process, material, local labor rates, and live shop-floor backlog, so skipping an initial test run leaves critical tolerances and delivery schedules unverified.
- **PROOF:** HN practitioner grmmph in "Launch HN: Jiga (YC W21) – Faster custom parts for hardware products", explaining that even for suppliers serving enterprise firms like IAI, they vet manufacturers by working with them beforehand and taking them on a test run. ([source](https://news.ycombinator.com/item?id=26066276))

### `MFG-163` — fdm_mechanical_creep_testing (`PRIMARY`)
- **DON'T:** NEVER measure thin or compliant 3D-printed creep specimens directly with a handheld micrometer without a rigid locking jig
- **WHEN:** Recording baseline and multi-day dimensional readings across compliant 3D-printed plastic arms during creep experiments
- **WHY:** The clamping force of the micrometer spindle elastically deflects thin plastic arms as you measure them, corrupting both the baseline zero and subsequent time-series creep deltas.
- **PROOF:** My Tech Fun (Igor) creep test setup: direct micrometer anvil contact visibly compressed the test specimen arms and skewed readings, forcing him to print a rigid locking holder to keep geometry fixed during measurement. ([source](https://www.youtube.com/watch?v=88pk2cNOeGE))

### `MFG-164` — fdm_mechanical_creep_testing (`PRIMARY`)
- **DON'T:** DO NOT change the dial setting on an uncalibrated click torque wrench mid-experiment or trust its printed scale without repeatability checks
- **WHEN:** Comparing bolt preload retention across multiple 3D-printed plastic test blocks over multi-day intervals
- **WHY:** An uncalibrated wrench can have large absolute scale error while remaining repeatable (<0.1 Nm) at one fixed stop; adjusting or re-dialing it between baseline and follow-up tests breaks preload parity across specimens.
- **PROOF:** My Tech Fun (Igor) bolted creep test: after verifying on a torque meter that his uncalibrated click wrench had <0.1 Nm repeatability, he set it to ~2.5 Nm and locked that setting untouched for all 6 days of testing. ([source](https://www.youtube.com/watch?v=88pk2cNOeGE))

### `MFG-165` — fdm_filament_handling (`PRIMARY`)
- **DON'T:** NEVER run an overfilled filament spool wound flush to its outer rim without adding side guards or cardboard flanges
- **WHEN:** Printing from generously wound 1 kg filament spools mounted on an open spool holder where windings reach the rim edge
- **WHY:** With zero flange lip remaining above the outer windings, springy coils regularly spill off the spool side during feeds and retractions and wrap tightly around the holder axle, jamming extrusion.
- **PROOF:** CNC Kitchen (Stefan) review of Plastika Trček ASA: filament repeatedly jumped off the completely full spool and tangled in the spool holder until he fitted two cardboard discs around the roll. ([source](https://www.youtube.com/watch?v=M0tYr2JH_Do))

### `MFG-166` — asa_printing_parameters (`PRIMARY`)
- **DON'T:** DO NOT run ASA with 0% part cooling on overhanging geometry or crank cooling above 20–30% on structural parts
- **WHEN:** Tuning part cooling fan speed for functional ASA prints with bridges and overhangs up to 65°
- **WHY:** Zero cooling lets overhangs and bridges sag under gravity, whereas excessive fan airflow chills the deposited bead too fast and weakens ASA's already-sensitive inter-layer fusion.
- **PROOF:** CNC Kitchen (Stefan) ASA cooling fan sweep (0% to 30%): fan settings below 20% caused overhangs and bridges to droop, while 20% was the compromise before extra cooling further degraded layer adhesion and pushed bridge strands. ([source](https://www.youtube.com/watch?v=M0tYr2JH_Do))

### `MFG-170` — fdm_fume_safety_ventilation (`PRIMARY`)
- **DON'T:** DO NOT print ASA inside an occupied office or unventilated living space assuming it lacks ABS-style fumes
- **WHEN:** Setting up an unvented desktop 3D printer running ASA at 235–275°C in a personal office or occupied room
- **WHY:** ASA shares styrene chemistry with ABS and releases similar pungent fumes and odors during extrusion, creating indoor air quality discomfort that forces mid-project printer relocation.
- **PROOF:** CNC Kitchen (Stefan) Plastika Trček ASA review: the ASA produced an odor very similar to ABS while printing, forcing him to relocate the printer out of his office into another room. ([source](https://www.youtube.com/watch?v=M0tYr2JH_Do))

### `MFG-171` — polymer_uv_weathering (`PRIMARY`)
- **DON'T:** NEVER use standard ABS for outdoor 3D-printed parts exposed to direct sunlight
- **WHEN:** Selecting a high-temperature styrene-based filament for outdoor fixtures, automotive exterior parts, or sun-exposed mounts
- **WHY:** UV radiation in direct sunlight attacks and degrades the butadiene rubber phase in standard ABS, causing previously tough parts to turn brittle and crack prematurely outdoors.
- **PROOF:** CNC Kitchen (Stefan) ASA vs ABS comparison: notes that ABS cannot handle direct sunlight well and becomes brittle over time, whereas acrylic-modified ASA resists UV degradation for outdoor and automotive use. ([source](https://www.youtube.com/watch?v=M0tYr2JH_Do))

### `MFG-172` — abs_filament_formulation (`PRIMARY`)
- **DON'T:** DO NOT assume all ABS filaments print with one profile or that extruded injection-molding ABS grades can be tuned to print cleanly
- **WHEN:** Sourcing industrial or generic ABS filament spools without verifying whether the resin blend is formulated for FFF extrusion
- **WHY:** Industrial ABS spans dozens of monomer ratios plus mold-flow and mold-release additives designed for injection molding; once extruded into filament, wrong blends refuse to bond or print reliably regardless of slicer tuning.
- **PROOF:** Made with Layers (Thomas Sanladerer) ABS breakdown: explains that manufacturers often extrude injection-molding ABS blends loaded with flow/release additives, leaving no good way to print those specific spools. ([source](https://www.youtube.com/watch?v=YCdvL87bv0w))

### `MFG-173` — abs_thermal_chamber_control (`PRIMARY`)
- **DON'T:** NEVER print ABS or ABS-like structural parts in an unenclosed, cold ambient environment
- **WHEN:** Printing ABS, m-ABS, HIPS, PC-ABS, or similar styrene-based filaments on an open-frame printer without chamber heat retention
- **WHY:** Rapid ambient cooling drops the previous layer's temperature before the next pass arrives, preventing polymer chains from fusing across layers and inducing thermal contraction warping and horizontal layer-line cracking.
- **PROOF:** Made with Layers (Thomas Sanladerer) ABS overview: cold open-air printing caused ABS to warp and crack along layer lines from poor fusion, leading him to print all ABS-likes exclusively in an enclosed chamber. ([source](https://www.youtube.com/watch?v=YCdvL87bv0w))

### `MFG-174` — abs_mechanical_expectations (`PRIMARY`)
- **DON'T:** DO NOT choose ABS or non-PC ABS-likes expecting higher mechanical strength than standard filaments like PLA
- **WHEN:** Specifying filament for a high-strength functional part where heat resistance is not the limiting requirement
- **WHY:** Despite ABS's reputation as a tough industrial plastic, FFF-printed ABS and ABS-likes (excluding PC blends) generally yield lower mechanical strength than most other common printing plastics, especially if chamber conditions are imperfect.
- **PROOF:** Made with Layers (Thomas Sanladerer) ABS properties breakdown: explicitly warns that parts printed in ABS and ABS-likes (except perhaps polycarbonate) are typically weaker than most other 3D-printing plastics. ([source](https://www.youtube.com/watch?v=YCdvL87bv0w))

### `MFG-176` — fdm_abs_small_feature_cooling (`PRIMARY`)
- **DON'T:** DO NOT print small ABS cross-sections (such as a Benchy chimney) with a minimum layer time below roughly 25 seconds.
- **WHEN:** When printing ABS models that contain narrow towers, chimneys, or small-cross-section details with part cooling fans disabled.
- **WHY:** Without active part cooling, rapid consecutive passes pump too much thermal energy into a small area in too short a time, preventing the prior layer from solidifying enough to hold its geometry and causing meltdown artifacts.
- **PROOF:** Made with Layers (Thomas Sanladerer) in "Things you should know about ABS", citing ~25-second minimum layer times to prevent meltdown artifacts on a Benchy chimney. ([source](https://www.youtube.com/watch?v=YCdvL87bv0w))

### `MFG-179` — fdm_abs_extrusion_speed (`PRIMARY`)
- **DON'T:** DO NOT run ABS using stock PLA base print speeds without manually capping base speed (around 60 mm/s at normal layer heights).
- **WHEN:** When adapting a tuned PLA slicer profile for ABS by disabling part cooling and raising nozzle/bed temperatures.
- **WHY:** Molten ABS does not flow as easily as PLA at equivalent volumetric rates, so leaving aggressive PLA base speeds unadjusted outruns the melt zone and degrades extrusion consistency.
- **PROOF:** Made with Layers (Thomas Sanladerer) in "Things you should know about ABS", advising manually lowering base speed to ~60 mm/s for normal layer heights rather than running PLA speeds. ([source](https://www.youtube.com/watch?v=YCdvL87bv0w))

### `MFG-180` — fdm_abs_filament_storage (`PRIMARY`)
- **DON'T:** DO NOT store ABS spools in uncontrolled humid spaces (such as a shed during summer) under the assumption that only nylon absorbs moisture.
- **WHEN:** When storing opened ABS filament between prints in warm or humid ambient environments.
- **WHY:** Even though ABS is less hygroscopic than nylon or PETG, ambient humidity uptake causes polymer degradation and steam bubbling during extrusion, producing rough surfaces and weak prints.
- **PROOF:** Made with Layers (Thomas Sanladerer) in "Things you should know about ABS", warning that ABS stored in a summer shed absorbs moisture, bubbles, and yields horrible prints. ([source](https://www.youtube.com/watch?v=YCdvL87bv0w))

### `MFG-184` — fdm_abs_asa_large_layer_time (`PRIMARY`)
- **DON'T:** DO NOT print supports at slow model-quality speeds or allow long perimeters to exceed your target maximum layer time (e.g., ~60s at up to 90 mm/s) on large ABS/ASA prints.
- **WHEN:** When printing large-footprint ABS or ASA parts with supports where the nozzle takes a long path before returning to the start of the previous layer.
- **WHY:** Slow supports and unthrottled long perimeters waste layer time so the prior ABS/ASA pass cools below its optimal fusion window before the head returns, yielding weak interlayer bonds across large cross-sections.
- **PROOF:** Build Prime in "STOP FAILING Your ASA/ABS Prints!", showing OrcaSlicer layer-time throttling at 60s (allowing speed-ups to 90 mm/s) and printing supports at maximum speed to avoid cooling the main part. ([source](https://www.youtube.com/watch?v=t75nUT2FaMo))

### `MFG-193` — asa_cosmetic_vs_strength_tradeoff (`PRIMARY`)
- **DON'T:** DO NOT tune ASA print profiles solely from cosmetic overhang and chimney tests using cooling fans without re-testing Z-layer tensile strength.
- **WHEN:** Calibrating slicer fan speeds on ASA parts that pass visual overhang and small-detail benchmarks like 3DBenchy.
- **WHY:** Using a 20% part cooling fan hides thermal sag on steep overhangs and small chimneys, creating a false sense of print quality while silently starving inter-layer bonding and causing premature structural delamination under load.
- **PROOF:** CNC Kitchen (Stefan) Prusament ASA 3DBenchy and overhang evaluation vs. vertical hook test, demonstrating that 20% fan made 55°-65° overhangs and the chimney look clean while vertical hook strength dropped to 17 kg. ([source](https://www.youtube.com/watch?v=ycGDR752fT0))

### `MFG-196` — fdm_strength_vs_stiffness_selection (`PRIMARY`)
- **DON'T:** DO NOT conflate peak breaking strength with material stiffness (bending modulus) when selecting PLA, ASA, or PETG for deflection-critical parts.
- **WHEN:** Choosing filament for rigid frames, arms, or precision mounts using only ultimate tensile or breaking-load numbers.
- **WHY:** Strength only measures stress at failure, whereas stiffness resists elastic deformation; PETG carries nearly the same static hook load as ASA (55 kg vs 57 kg) yet exhibits only 1900 MPa bending modulus versus PLA's 3300 MPa, causing excessive flex in service.
- **PROOF:** CNC Kitchen (Stefan) 3-point bending and hook force-plot slope tests on Prusament filaments, measuring bending moduli of 3300 MPa (PLA), 2300 MPa (ASA), and 1900 MPa (PETG) despite PETG and ASA having similar static hook failure loads (55 kg vs 57 kg). ([source](https://www.youtube.com/watch?v=ycGDR752fT0))

### `MFG-197` — drone_frame_polymer_selection (`PRIMARY`)
- **DON'T:** DO NOT choose PETG for weight-sensitive rigid impact frames (such as quadcopter frames) over PLA or properly enclosed ASA.
- **WHEN:** Selecting between PLA, PETG, and ASA for lightweight structural airframes or robotic arms that require both stiffness and crash survivability.
- **WHY:** PETG delivers neither PLA's high stiffness-to-weight and static strength-to-weight ratio nor ASA's superior impact toughness, resulting in a heavier, flex-prone frame that still performs poorly in high-speed crashes.
- **PROOF:** CNC Kitchen (Stefan) quadcopter frame material evaluation concluding that PETG is unsuitable due to its unfavorable density-to-strength/stiffness ratio (55 kg / 1900 MPa) and modest 8.6 kJ/m² impact resistance compared to PLA (73 kg / 3300 MPa) and ASA (18 kJ/m²). ([source](https://www.youtube.com/watch?v=ycGDR752fT0))

### `MFG-200` — filament_vendor_formulation_variance (`PRIMARY`)
- **DON'T:** DO NOT assume print settings, strength, or thermal test results from one brand's PLA, PETG, or ASA apply identically to another manufacturer's filament.
- **WHEN:** Switching filament suppliers or substituting lower-cost spools into validated slicer profiles or load-bearing production parts.
- **WHY:** Even under identical generic resin names (PLA, PETG, ASA), manufacturers vary base resin grades, pigments, and additives, causing batch-to-batch color shifts, altered printability, and divergent mechanical or thermal failure thresholds.
- **PROOF:** CNC Kitchen (Stefan) explicit caveat in the Prusament benchmark that raw polymers, compositions, and additives vary across vendors (driving $10 vs $50 PLA differences) and alter printability and mechanical performance. ([source](https://www.youtube.com/watch?v=ycGDR752fT0))

### `MFG-201` — filament_density_yield_costing (`PRIMARY`)
- **DON'T:** DO NOT compare filament spool cost or expected part yield between ASA and PLA/PETG by spool weight in grams alone without checking length and density.
- **WHEN:** Estimating material cost per part or comparing 850 g ASA spools against standard 1 kg PLA or PETG spools during procurement.
- **WHY:** ASA's ~15% lower density prevents 1 kg from fitting on a standard spool, so comparing price per kilogram overstates ASA's cost per printed volume when both 850 g ASA and 1 kg PETG spools deliver ~330 meters of filament.
- **PROOF:** CNC Kitchen (Stefan) Prusament pricing and density breakdown showing an 850 g ASA spool and a 1 kg PETG spool both contain ~330 m of filament (both €0.09/m) because ASA is 15% less dense. ([source](https://www.youtube.com/watch?v=ycGDR752fT0))

### `MFG-206` — indicator_mounting_rigidity (`PRIMARY`)
- **DON'T:** NEVER trust dial indicator readings taken from an unlocked, flexible, or inadequately anchored indicator stand.
- **WHEN:** When mounting a plunger or lever dial indicator onto a lathe bed or mill table before sweeping a rotating shaft or bore.
- **WHY:** A measuring instrument is only as dependable as the standard that mounts it; any flex or play in an unlocked articulated base absorbs spindle movement instead of transferring it through the rack and pinion, masking true workpiece runout.
- **PROOF:** The Forgotten Machinist ('Origins of the Dial Indicator') emphasizes the 50-year shop-floor lesson that a gauge is only as dependable as its mount, requiring the articulated magnetic base to grab the lathe bed solidly before preloading and sweeping. ([source](https://www.youtube.com/watch?v=RhBiXrRE8fQ))

### `MFG-207` — indicator_overtravel_protection (`PRIMARY`)
- **DON'T:** NEVER sweep rough, uncalibrated, or heavily eccentric setups using a geared lever test indicator that lacks an internal friction slip clutch.
- **WHEN:** When indicating raw chucked stock or cramped internal bores where sudden step changes or excessive runout can exceed the 0.030-in lever travel.
- **WHY:** Without bidirectional ratcheting and a friction slip clutch to absorb sudden spindle contact or overtravel, high-ratio step-up gears and 120-diametral-pitch rack teeth strip or bend under shock.
- **PROOF:** The Forgotten Machinist ('Origins of the Dial Indicator') cites Henry Lowe's patent No. 1,144,367 (later Starrett No. 711 Last Word), where an internal friction slip clutch and bidirectional ratcheting saved delicate gear teeth from overtravel damage. ([source](https://www.youtube.com/watch?v=RhBiXrRE8fQ))

### `MFG-208` — sub_tenth_comparator_selection (`PRIMARY`)
- **DON'T:** NEVER rely on a standard geared rack-and-pinion dial indicator when verifying laboratory tolerances down to 20 millionths of an inch (0.000020 in).
- **WHEN:** When inspecting ultra-precision gauge blocks or lab-grade parts within a narrow 0.002-in travel window requiring 0.000020-in resolution.
- **WHY:** Gear trains with 120-diametral-pitch racks, intermediate pinions, and sapphire bearings introduce mechanical transmission losses and finite backlash that swamp 20-millionth-inch deviations; only gearless jeweled cantilever flexures avoid backlash.
- **PROOF:** The Forgotten Machinist ('Origins of the Dial Indicator') notes that laboratory comparators like the Carl Mahr Millimess abandon gear racks entirely in favor of a jeweled cantilever suspension with 0.002-in travel to achieve backlash-free 0.000020-in verification. ([source](https://www.youtube.com/watch?v=RhBiXrRE8fQ))

### `MFG-209` — static_micrometer_vs_dynamic_runout (`PRIMARY`)
- **DON'T:** NEVER substitute a static screw micrometer for a dial indicator to check dynamic concentricity or inspect high-volume production shafts.
- **WHEN:** When verifying rotating shaft wobble on a lathe or inspecting thousands of small parts such as 0.003-in watch balance-staff pivots at production speed.
- **WHY:** A screw micrometer only reports where a static linear dimension stops and is far too slow for production lines, failing to show how metal moves dynamically while turning and bottling up shop-floor throughput.
- **PROOF:** The Forgotten Machinist ('Origins of the Dial Indicator') highlights Waltham American Watch Company foreman John Logan's 1883 finding that screw micrometers were too slow for 0.003-in balance staffs to 0.0001-in tolerance and cannot show dynamic motion like a dial indicator. ([source](https://www.youtube.com/watch?v=RhBiXrRE8fQ))

### `MFG-210` — tactile_gauge_interchangeability (`PRIMARY`)
- **DON'T:** NEVER rely on feeler gauges, dry caliper drag, or thumb-friction feel to qualify interchangeable parts across a manufacturing run.
- **WHEN:** When producing interchangeable assemblies such as watch staffs, bronze bushings, or high-pressure steam and ordnance components at scale.
- **WHY:** Every craftsman carries a different sense of touch in his fingertips, turning dimensional accuracy into unique hand-fitted 'arranged marriages' marked with matching Roman numerals that cannot interchange across assemblies.
- **PROOF:** The Forgotten Machinist ('Origins of the Dial Indicator') recounts pre-indicator workshops chiseling Roman numerals onto hand-lapped arbors and bronze bushes, and John Logan rejecting feeler gauges at Waltham because human feel destroyed interchangeability. ([source](https://www.youtube.com/watch?v=RhBiXrRE8fQ))

### `MFG-211` — chalk_and_scriber_truing (`PRIMARY`)
- **DON'T:** NEVER true rotating lathe stock by holding soft chalk, listening for a steel scriber scratch, or eyeballing a pointer through a loupe.
- **WHEN:** When centering a part in a four-jaw chuck or truing a spindle on an engine lathe prior to machining.
- **WHY:** Blind tap-and-try chalking burns roughly 45 minutes per part in frustration while leaving unmeasured eccentricity that tears finished machine components to scrap before they ever leave the shop floor.
- **PROOF:** The Forgotten Machinist ('Origins of the Dial Indicator') documents how pre-indicator chalk, scriber, and loupe truing wasted 45 minutes per part and sent unmeasured eccentric parts to scrap. ([source](https://www.youtube.com/watch?v=RhBiXrRE8fQ))

### `MFG-213` — indicator_arm_stiffness_calibration (`PRIMARY`)
- **DON'T:** NEVER use a multiplying lever indicator whose slender needle arm flexes under its own weight or sweeps across uncalibrated hand-scribed tick marks.
- **WHEN:** When checking concentricity of miniature staffs, escape wheel arbors, or small turned pins on a bench or bow lathe.
- **WHY:** Unstiff slender arms sag and deflect under gravity while arbitrary hand-scribed marks bear no standardized ratio to linear displacement, making magnified 10x–20x needle swings completely unrepeatable and uncalibrated.
- **PROOF:** The Forgotten Machinist ('Origins of the Dial Indicator') describes 18th-century horological depthing tools (compass aux engrenages, Ferdinand Berthoud 1763) failing because slender brass arms bent under their own weight over uncalibrated hand-scribed arcs. ([source](https://www.youtube.com/watch?v=RhBiXrRE8fQ))

### `MFG-215` — kiln_shelf_protection (`PRIMARY`)
- **DON'T:** DO NOT refire a glazed ceramic piece directly on a bare kiln shelf without placing it on a kiln cookie.
- **WHEN:** When refiring a glaze-failed piece, especially in someone else's kiln or on high-value kiln shelves.
- **WHY:** Refired glazes run off the bottom of the pot significantly more than during the first firing, fusing onto bare kiln shelves and ruining expensive shelf surfaces unless caught by a sacrificial cookie.
- **PROOF:** Sarah (Three Little Potters, "How to Fix a Glaze Fail") notes that refired glaze tends to run onto the kiln shelf worse than the first firing—requiring sanding on Randy's purple vase—and warns to always use a cookie or avoid refiring in precious or shared kilns. ([source](https://www.youtube.com/watch?v=O-IBF4u1P3U))

### `MFG-216` — kiln_load_economics (`PRIMARY`)
- **DON'T:** DO NOT run a large 100-piece-capacity electric kiln partially empty just to rescue one or two glaze-failed pieces.
- **WHEN:** When deciding whether to refire a couple of disappointing pots in a full-size studio kiln costing $18-$20 per cycle.
- **WHY:** Eight out of ten refired pieces yield no real improvement, so running an under-filled large kiln burns $18-$20 in electricity and wears down heating elements for an ~80% failure rate.
- **PROOF:** Sarah (Three Little Potters, "How to Fix a Glaze Fail") reports that 8 out of 10 refires see no real benefit and refuses to run her 100+ piece kiln ($18-$20 electricity per glaze firing plus element wear) unless it is completely full. ([source](https://www.youtube.com/watch?v=O-IBF4u1P3U))

### `MFG-219` — glaze_refire_color_shift (`PRIMARY`)
- **DON'T:** DO NOT try to fix or shift the color of a refired piece using a pale, low-colorant glaze such as ivory.
- **WHEN:** When reglazing an already-vitrified vessel where only a thin layer of new glaze can physically adhere.
- **WHY:** Because far less glaze clings to vitrified ware than to porous bisque, a light glaze lacks sufficient colorant density in that thin film to cover or alter the fired base, leaving the pot looking unchanged.
- **PROOF:** Sarah (Three Little Potters, "How to Fix a Glaze Fail") explains that applying more Heath A2V Ivory on a refire would look identical after firing due to insufficient colorant, whereas darker or very bright glazes produce visible change. ([source](https://www.youtube.com/watch?v=O-IBF4u1P3U))

### `MFG-220` — glaze_refire_application (`PRIMARY`)
- **DON'T:** DO NOT use normal sweeping brush strokes when painting repair glaze onto an already-glazed vitrified pot.
- **WHEN:** When brushing corrective liquid glaze over a non-porous fired glaze layer prepped with glue or hairspray.
- **WHY:** Standard brushing drags and wipes the wet slurry off the slick glass substrate, leaving wide gaps and thin streaks instead of building a coat thick enough to fuse cleanly.
- **PROOF:** Sarah (Three Little Potters, "How to Fix a Glaze Fail") demonstrates on the papaya-on-tiger's-eye cup that you must dab rather than brush the glaze on during a refire because brushing refuses to stick and leaves gaps. ([source](https://www.youtube.com/watch?v=O-IBF4u1P3U))

### `MFG-222` — glaze_defect_diagnostics (`PRIMARY`)
- **DON'T:** DO NOT modify your glaze recipe to fix pinholes or blisters before test-firing the glaze on an already-fired inert tile.
- **WHEN:** When troubleshooting recurring bubbles, pinholes, blisters, or craters on fired ceramic ware.
- **WHY:** Outgassing from unburned organics or decomposing carbonates in the clay body produces the exact same glaze bubbles as glaze-born gas; changing the glaze formula without an inert-tile control test wastes firings fixing the wrong source.
- **PROOF:** Dr. Ali Ghafary ("21 - Glaze Defects Masterclass: Pinholes, Crawling, Blisters, Craters") prescribes firing the suspect glaze on an already-fired inert tile: if the bubbles vanish, the clay body—not the glaze—was the culprit. ([source](https://www.youtube.com/watch?v=SSZ-swcmSgY))

### `MFG-229` — bisque_firing_schedule (`PRIMARY`)
- **DON'T:** DO NOT fast-fire bisqueware; use a slow-fire, slow-cool schedule to cone 04 on standard stoneware like B-Mix.
- **WHEN:** Bisque firing raw greenware containing organic or mineral impurities prior to glazing.
- **WHY:** Rushing the bisque ramp leaves unburned impurities trapped inside the clay body, which then off-gas during the subsequent glaze firing and erupt through the molten glaze as pinholes and surface defects.
- **PROOF:** Stories N' Stoneware (Annie Gietz) notes that fast-firing bisqueware fails to burn out impurities and recommends a slow-fire, slow-cool cone 04 bisque on B-Mix to avoid glaze pinholing. ([source](https://www.youtube.com/watch?v=iJu4CR28JRE))

### `MFG-231` — high_impurity_clay_bisque (`PRIMARY`)
- **DON'T:** DO NOT push bisque firing temperatures too high even when trying to burn heavy impurities out of dark brown or black clay bodies.
- **WHEN:** Raising the bisque cone on impurity-rich brown or black stoneware clays compared to standard B-Mix.
- **WHY:** Dark clays require extra heat to burn out impurities, but exceeding the upper bisque window closes surface porosity enough that glaze slips off or refuses to adhere cleanly during application.
- **PROOF:** Stories N' Stoneware (Annie Gietz) warns that while her impurity-heavy chocolate-brown/black clay required a higher bisque temperature, firing bisque too high stops glaze from adhering properly. ([source](https://www.youtube.com/watch?v=iJu4CR28JRE))

### `MFG-233` — clay_glaze_fit_compatibility (`PRIMARY`)
- **DON'T:** DO NOT apply standard glazes onto a finicky high-impurity brown or black clay body in production without first proving clay-glaze fit.
- **WHEN:** Glazing an iron- or impurity-heavy dark clay body with glazes proven only on cleaner bodies like B-Mix.
- **WHY:** Chemical and off-gassing incompatibility between an impurity-heavy clay body and an unsuited glaze produces persistent pinholing regardless of a firing schedule that fires cleanly on other clays.
- **PROOF:** Stories N' Stoneware (Annie Gietz) found her brown-black clay only fired cleanly with two or three glazes (like Amaco Blue Rutile) and pinholed with others that worked fine on B-Mix. ([source](https://www.youtube.com/watch?v=iJu4CR28JRE))

### `MFG-234` — glaze_firing_hold_clear_glaze (`PRIMARY`)
- **DON'T:** DO NOT program a peak-temperature hold on slow-fire glaze schedules when firing Amaco clear glaze over sgraffito work.
- **WHEN:** Setting up a slow-fire cone 5/6 glaze firing for clear-glazed sgraffito stoneware.
- **WHY:** Clear glaze reacts poorly to peak-temperature soaks in certain kiln atmospheres, degrading surface quality rather than improving clarity over carved sgraffito work.
- **PROOF:** Stories N' Stoneware (Annie Gietz) specifies she runs no hold on her normal slow-fire glaze schedules because Amaco clear over sgraffito does not play well with holds in her kiln and atmosphere. ([source](https://www.youtube.com/watch?v=iJu4CR28JRE))

### `MFG-236` — glaze_refire_thermal_limit (`PRIMARY`)
- **DON'T:** DO NOT refire glazed pottery more than one additional time to fix unresolved pinholes or glaze defects.
- **WHEN:** Deciding whether to re-glaze and refire stoneware that still shows pinholes after an initial corrective refire.
- **WHY:** Repeated full cone 5/6 heating and cooling cycles subject already-vitrified ceramic bodies to cumulative thermal stress, causing ware to crack or break in the kiln.
- **PROOF:** Stories N' Stoneware (Annie Gietz) caps corrective glaze refires at one extra firing, noting that pushing past a single refire if defects persist can break the pottery. ([source](https://www.youtube.com/watch?v=iJu4CR28JRE))

### `MFG-239` — glaze_bucket_suspension_mixing (`PRIMARY`)
- **DON'T:** NEVER dip bisqueware into standing buckets of glaze without first thoroughly remixing settled solids back into suspension.
- **WHEN:** Preparing stored liquid glaze buckets that have sat undisturbed prior to dipping bisque ware.
- **WHY:** Dense mineral fluxes, silica, and colorants sink to the bottom over time leaving water at the top; dipping before remixing applies thin, water-heavy coats devoid of proper glass-forming solids.
- **PROOF:** Oak Creek Pottery found water floating over settled glaze solids in all six unused glaze buckets and had to thoroughly mix each bucket before dipping mugs. ([source](https://www.youtube.com/watch?v=rq02ITA39qI))

### `MFG-240` — glaze_bucket_cross_contamination (`PRIMARY`)
- **DON'T:** NEVER move a glaze mixer from one glaze bucket to another without rinsing the mixer completely clean in between.
- **WHEN:** Stirring multiple distinct studio glaze buckets sequentially during a glazing session.
- **WHY:** Residual glaze, metallic oxides, or fluxes clinging to mixer blades permanently alter the chemical composition and fired color of the next bucket, spoiling future batches.
- **PROOF:** Oak Creek Pottery explicitly warns to rinse out the mixer between stirring each of his six glaze buckets because you cannot cross-contaminate one glaze into another. ([source](https://www.youtube.com/watch?v=rq02ITA39qI))

### `MFG-241` — layered_glaze_drying_and_foot_cleanup (`PRIMARY`)
- **DON'T:** NEVER dip a second glaze layer before the base glaze dries (24 hours) and before wiping streaky glaze droplets off the waxed foot.
- **WHEN:** Double-dipping contrasting glazes over bisqueware whose bottoms are coated with wax resist.
- **WHY:** Dipping over a still-wet base coat disrupts coating thickness and adhesion, while residual glaze streaks left beading on wax resist melt during firing and glue vessels onto kiln shelves.
- **PROOF:** Oak Creek Pottery waited 24 hours for the storm gray base layer to dry and wiped streaky glaze droplets off the waxed bottoms with a damp sponge before dipping the green tea top layer. ([source](https://www.youtube.com/watch?v=rq02ITA39qI))

### `MFG-243` — glaze_defect_root_cause_isolation (`PRIMARY`)
- **DON'T:** DO NOT assume a post-firing glaze defect was caused solely by the glaze firing or glaze recipe when troubleshooting failures.
- **WHEN:** Diagnosing surface faults, pinholes, or melt defects discovered after unloading a glaze kiln.
- **WHY:** Upstream errors in clay body, forming, drying, bisque firing, or application remain invisible until after the glaze fire, causing potters who only tweak the final firing schedule to chase the wrong variable.
- **PROOF:** Phil Bernberg (Washington Street Studios) explains that glaze defects rarely appear before the glaze fire even when caused earlier by clay body, shaping, drying, bisque, recipe, or application, and often involve multiple causes. ([source](https://www.youtube.com/watch?v=zO-X-0BnPRc))

### `MFG-245` — unverified_glaze_recipe_testing (`PRIMARY`)
- **DON'T:** DO NOT deploy unverified circulating glaze recipes onto production ware without testing whether all raw ingredients dissolve cleanly at your firing cone.
- **WHEN:** Mixing and applying a newly adopted external glaze recipe before validating full glass melt on test tiles.
- **WHY:** Poorly balanced published recipes fail to flux completely at target temperature, leaving islands of undissolved raw material suspended in the glaze and ruining gloss surfaces with granular matte defects.
- **PROOF:** Phil Bernberg (Washington Street Studios) warns that many circulating glaze recipes are faulty and leave undissolved raw-material particles floating in the glass, creating an unintended granular or matte surface. ([source](https://www.youtube.com/watch?v=zO-X-0BnPRc))

### `MFG-248` — ceramics_glaze_defect_diagnostics (`PRIMARY`)
- **DON'T:** DO NOT misdiagnose sharp-edged popped glaze craters paired with downward glaze flow as underfiring defects.
- **WHEN:** Inspecting fired pots showing popped craters, blisters, and slumped glaze on vertical walls or bowls.
- **WHY:** Sharp crater edges combined with visible glaze movement prove the glaze became overly molten and exceeded its materials' thermal decomposition limit, causing gas boiling; refiring hotter will worsen boiling and running rather than healing it.
- **PROOF:** Washington Street Studios ("Understanding Pottery Chapter 19 Glaze Defects", part 2) distinguishes overfired boiling craters (sharp edges plus wall runs/sliding) from underfired bubbles that lack movement and sharp edges. ([source](https://www.youtube.com/watch?v=zO-X-0BnPRc))

### `MFG-250` — ceramics_clay_body_contamination (`PRIMARY`)
- **DON'T:** DO NOT rely on a normal bisque firing schedule alone to burn out heavily contaminated or dirty clay bodies.
- **WHEN:** Firing unrefined or impurity-heavy clay bodies through a standard bisque cycle before glazing.
- **WHY:** A standard bisque cycle cannot volatilize excessive impurity loads in dirty clay, leaving residual gas-forming pockets that erupt in streams of bubbles through the molten glaze and solidify as pinhole channels.
- **PROOF:** Washington Street Studios ("Understanding Pottery Chapter 19 Glaze Defects", part 3) warns that clay can be so dirty that almost any normal bisque will fail to remove the impurities causing pinholes. ([source](https://www.youtube.com/watch?v=zO-X-0BnPRc))

### `MFG-252` — ceramics_glaze_application_wetting (`PRIMARY`)
- **DON'T:** DO NOT skip wiping bisqueware with a damp sponge immediately before glazing, even if it was cleaned earlier.
- **WHEN:** Staging previously cleaned, dry bisqueware right before dipping or applying wet glaze.
- **WHY:** Applying wet glaze to bone-dry bisque reduces uniform interfacial wetting, whereas a fresh damp-sponge water film attracts the water in the glaze slurry and promotes complete, tight contact across the clay surface to prevent crawling.
- **PROOF:** Washington Street Studios ("Understanding Pottery Chapter 19 Glaze Defects", part 4) recommends damp-sponging bisqueware right before glazing even after prior cleaning so the surface water film attracts and wets the glaze. ([source](https://www.youtube.com/watch?v=zO-X-0BnPRc))

### `MFG-256` — ceramics_glaze_bond_inspection (`PRIMARY`)
- **DON'T:** DO NOT judge a dried glaze application as securely bonded simply because the top surface looks smooth and intact.
- **WHEN:** Visually inspecting dried, unfired glazed bisqueware before loading it into the glaze kiln.
- **WHY:** Detachment caused by oil, dust, overfired bisque, or lateral shrinkage occurs invisibly at the hidden interface beneath the glaze coat, so relying on outward smoothness sends compromised ware into the kiln where it parts and crawls.
- **PROOF:** Washington Street Studios ("Understanding Pottery Chapter 19 Glaze Defects", part 4) warns that subsurface bond failure is invisible from the outside, making a bad bond look like a great glaze application before firing. ([source](https://www.youtube.com/watch?v=zO-X-0BnPRc))

### `MFG-257` — pre_amendment_device_modification (`PRIMARY`)
- **DON'T:** DO NOT rely on a pre-May 28, 1976 pre-amendment exemption or an acquired 510(k) clearance without filing a new 510(k) if the device has been significantly changed.
- **WHEN:** Modifying or updating a pre-amendment medical device or a 510(k)-cleared product line whose marketing rights were acquired from another firm.
- **WHY:** The 510(k) submission exemption for pre-amendment or acquired cleared devices only holds if the device has not been significantly changed since distribution prior to May 28, 1976 or prior clearance; shipping a significantly modified version without a new 510(k) constitutes marketing an uncleared device.
- **PROOF:** David R. Dills (GlobalCompliance Panel, 'Bullet Proof 510(k) - Latest FDA Proposed Changes to the Process') explaining that pre-amendment (pre-May 28, 1976) and acquired 510(k) devices lose exemption status if the device in question has been significantly changed. ([source](https://www.youtube.com/watch?v=Dh-OkD0LET8))

### `MFG-258` — pre_amendment_chain_of_title (`PRIMARY`)
- **DON'T:** DO NOT claim a May 28, 1976 pre-amendment 510(k) exemption unless the exact same firm legally distributed the device in the US supply chain before that date or formally acquired its marketing rights.
- **WHEN:** Evaluating whether a legacy medical device can enter or remain in the US market without filing a 510(k) premarket notification.
- **WHY:** Pre-amendment 510(k) exemption does not transfer by product similarity alone; if the firm neither distributed the device in the US supply chain before May 28, 1976 nor legally acquired the rights to market that pre-amendment or cleared device from the original firm, FDA treats it as an unexempted new device requiring submission.
- **PROOF:** David R. Dills (GlobalCompliance Panel, 'Bullet Proof 510(k) - Latest FDA Proposed Changes to the Process') detailing the strict 'same firm in the US prior to May 28, 1976' or formally acquired marketing-rights prerequisite for pre-amendment exemptions. ([source](https://www.youtube.com/watch?v=Dh-OkD0LET8))

### `MFG-259` — class_iii_pma_vs_510k_pathway (`PRIMARY`)
- **DON'T:** DO NOT attempt to clear a Class III life-supporting or life-sustaining medical device (such as heart valves, implants, or implanted stimulators) through a 510(k) instead of a PMA.
- **WHEN:** Determining the FDA premarket submission pathway for high-risk Class III devices (roughly 5-10% of the medical device market) that support or sustain human life.
- **WHY:** Life-supporting and life-sustaining Class III devices cannot rely on substantial equivalence under the 510(k) program; they legally require a full Premarket Approval (PMA), so filing a 510(k) wastes submission fees and review cycles on an ineligible pathway.
- **PROOF:** David R. Dills (GlobalCompliance Panel, 'Bullet Proof 510(k)') and leanRAQA ('Medical Device 101: FDA Medical Device Classification') both noting that Class III life-supporting/life-sustaining devices like heart valves, implants, and implanted stimulators require a PMA. ([source](https://www.youtube.com/watch?v=Dh-OkD0LET8))

### `MFG-260` — premarket_clearance_letter_gate (`PRIMARY`)
- **DON'T:** DO NOT begin commercial marketing or distribution of a 510(k) medical device before receiving the formal clearance letter from the FDA.
- **WHEN:** Preparing to launch a 510(k)-subject device after compiling substantial equivalence summaries and submitting the premarket notification to the FDA.
- **WHY:** Under the Safe Medical Devices Act of 1990, submitting a 510(k) and safety/effectiveness summary does not authorize commercialization; you are legally barred from marketing the device until the FDA issues its clearance letter, and premature launch triggers regulatory enforcement for unapproved marketing.
- **PROOF:** BioPractice ('FDA's Premarket Requirements for Medical Devices') highlighting that the Safe Medical Devices Act of 1990 mandated an explicit letter from the FDA before marketing any 510(k) device. ([source](https://www.youtube.com/watch?v=ZrRsLlZOdLY))

### `MFG-261` — device_vs_drug_chemical_action_boundary (`PRIMARY`)
- **DON'T:** DO NOT file a product through the medical device 510(k) or PMA pathway if it achieves its primary intended purpose through chemical action in or on the body or depends on being metabolized.
- **WHEN:** Classifying a borderline therapeutic or diagnostic product that cures, mitigates, treats, or prevents disease for initial FDA premarket submission.
- **WHY:** By statutory definition, a medical device must not achieve its primary intended purpose via chemical action within or on the body or rely on metabolism; products that do are drugs, biologics, or combination products, causing device-center submissions to be rejected or reassigned.
- **PROOF:** BioPractice ('FDA's Premarket Requirements for Medical Devices') citing the statutory medical device definition excluding chemical action and metabolized mechanisms. ([source](https://www.youtube.com/watch?v=ZrRsLlZOdLY))

### `MFG-262` — qsr_design_controls_preproduction (`PRIMARY`)
- **DON'T:** DO NOT restrict Quality System Regulation (21 CFR 820) compliance to factory-floor production while omitting formal Design Controls during pre-production development and testing.
- **WHEN:** Building quality management processes for designing, developing, testing, and manufacturing a medical device under FDA QSR and ISO 13485-harmonized rules.
- **WHY:** Since June 1998 (following the June 1997 QSR rollout), pre-production QA—codified as Design Controls—has been mandatory under 21 CFR 820; skipping design controls during R&D and testing leaves the device history and design validation non-compliant during FDA inspections.
- **PROOF:** BioPractice ('FDA's Premarket Requirements for Medical Devices') tracing pre-production QA from the Safe Medical Devices Act into mandatory 21 CFR 820 Design Controls effective June 1998. ([source](https://www.youtube.com/watch?v=ZrRsLlZOdLY))

### `MFG-263` — unclassified_pre_amendment_device_trap (`PRIMARY`)
- **DON'T:** DO NOT assume an 'unclassified' pre-amendment medical device is unregulated or exempt from FDA general controls and 510(k) clearance.
- **WHEN:** Conducting a regulatory pathway analysis for a legacy or niche product category that lacks a specific FDA device classification regulation.
- **WHY:** Unclassified devices lack product-specific regulations primarily because they existed before specific rules took effect, not because they are deregulated; FDA general controls (registration, listing, basic QMS) still apply to every unclassified product, and the bulk of them still require a 510(k).
- **PROOF:** leanRAQA ('Medical Device 101: FDA Medical Device Classification | 5 Minute MedTech Brief') warning that general controls apply to unclassified products and the bulk of unclassified devices still require 510(k)s. ([source](https://www.youtube.com/watch?v=l9iqgrdLlfc))

### `MFG-264` — class_i_non_exempt_510k_check (`PRIMARY`)
- **DON'T:** DO NOT assume a Class I low-risk medical device is automatically exempt from filing a 510(k) premarket notification without verifying its specific regulation.
- **WHEN:** Scoping premarket regulatory requirements for low-risk Class I devices (45-50% of the market) alongside handheld instruments, bandages, or gloves.
- **WHY:** Although Class I devices are generally 510(k)-exempt, not all Class I product codes carry an exemption; assuming blanket exemption without checking coordinating controls leads to shipping a non-exempt Class I device without required 510(k) clearance.
- **PROOF:** leanRAQA ('Medical Device 101: FDA Medical Device Classification | 5 Minute MedTech Brief') noting explicitly that while Class I controls are generally 510(k)-exempt, 'not all' Class I devices are exempt. ([source](https://www.youtube.com/watch?v=l9iqgrdLlfc))

### `MFG-265` — class_ii_special_controls_layering (`PRIMARY`)
- **DON'T:** DO NOT treat a Class II 510(k) submission as satisfied by general controls alone without addressing all applicable Special Controls.
- **WHEN:** Preparing a 510(k) submission and compliance package for moderate-risk Class II devices (40-45% of the market, such as infusion pumps, surgical masks, powered wheelchairs, or blood glucose test systems).
- **WHY:** Class II devices carry a mandatory layer of Special Controls on top of General Controls—including special labeling, product-specific guidance documents, recognized consensus standards, or postmarket surveillance studies; omitting any applicable special control blocks clearance or creates postmarket violations.
- **PROOF:** leanRAQA ('Medical Device 101: FDA Medical Device Classification | 5 Minute MedTech Brief') detailing the Special Controls layer required on top of General Controls for Class II devices. ([source](https://www.youtube.com/watch?v=l9iqgrdLlfc))

### `MFG-266` — contract_manufacturer_fda_registration_listing (`PRIMARY`)
- **DON'T:** DO NOT register and list only your own company facility with the FDA while leaving a contract manufacturer unregistered or failing to renew registrations and listings annually.
- **WHEN:** Setting up or maintaining outsourced medical device production under FDA general controls across any device class (including Class I, II, III, and unclassified).
- **WHY:** FDA general controls mandate establishment registration and device listing not only for the brand owner/manufacturer, but also for any contract manufacturer used, and both are mandatory annual activities; an unregistered or lapsed contract manufacturer renders the manufactured supply chain non-compliant.
- **PROOF:** leanRAQA ('Medical Device 101: FDA Medical Device Classification | 5 Minute MedTech Brief') emphasizing that both the company and its contract manufacturer must register and list annually with the FDA. ([source](https://www.youtube.com/watch?v=l9iqgrdLlfc))

### `MFG-267` — qsr_exempt_complaint_and_record_floor (`PRIMARY`)
- **DON'T:** DO NOT skip implementing a formal complaint procedure and quality record procedure even when a device is exempt from most of 21 CFR 820 Quality System Regulation.
- **WHEN:** Building a minimal quality management system for low-risk Class I devices that qualify for partial exemptions from 21 CFR 820 QSR.
- **WHY:** Even in the only exemption category that excuses a manufacturer from most of 21 CFR 820, FDA still strictly requires a documented complaint procedure and quality record procedure regardless of exemption status, alongside general labeling and Medical Device Reporting (MDR) obligations.
- **PROOF:** leanRAQA ('Medical Device 101: FDA Medical Device Classification | 5 Minute MedTech Brief') explaining that QSR-exempt products must still maintain a complaint procedure and a quality record procedure regardless. ([source](https://www.youtube.com/watch?v=l9iqgrdLlfc))

### `MFG-268` — fda_statutory_definitions (`PRIMARY`)
- **DON'T:** NEVER invent or substitute your own product or regulatory definitions when dealing with the US FDA.
- **WHEN:** Preparing medical device classifications, quality records, or pre-market submissions for CDRH.
- **WHY:** FDA strictly enforces its own statutory definitions; inventing internal wording causes regulatory scope mismatches, invalidates compliance rationales, and fails CDRH review.
- **PROOF:** NextGenMedTech ('USFDA Medical Device Submission Explained | 510(k), De Novo & PMA | Complete Introduction', part 1) states that practitioners working with the FDA must follow official definitions strictly and 'cannot come with your definitions.' ([source](https://www.youtube.com/watch?v=sB46aiZG8lw))

### `MFG-269` — medical_device_threshold_scoping (`PRIMARY`)
- **DON'T:** DO NOT confuse generic devices with regulated medical devices or skip verifying Section 201(h)(1) applicability first.
- **WHEN:** Beginning a regulatory assessment as a manufacturer or QA/RA consultant for a new product before picking a submission pathway.
- **WHY:** Proceeding straight to 510(k), De Novo, or PMA planning without stepping through the medical device definition leads teams to misapply CDRH regulations to non-medical products or miss device jurisdiction.
- **PROOF:** NextGenMedTech ('USFDA Medical Device Submission Explained | 510(k), De Novo & PMA | Complete Introduction', parts 2 & 3) warns that people confuse generic devices with medical devices and must walk step-by-step through Section 201(h)(1) as the mandatory starting point. ([source](https://www.youtube.com/watch?v=sB46aiZG8lw))

### `MFG-270` — qa_regulatory_evidence_discipline (`PRIMARY`)
- **DON'T:** NEVER make verbal or unsupported QA or regulatory status claims without attaching traceable statutory evidence.
- **WHEN:** Documenting whether a product is a medical device or defending compliance decisions during QA and regulatory reviews.
- **WHY:** In FDA-regulated Quality Assurance and Regulatory Affairs, unsupported assertions carry zero weight; without citing the governing section such as FD&C Act 201(h)(1), decisions cannot survive audit scrutiny.
- **PROOF:** NextGenMedTech ('USFDA Medical Device Submission Explained | 510(k), De Novo & PMA | Complete Introduction', part 2) emphasizes that in regulatory or QA 'you cannot say anything. You need to provide the evidence for that,' specifically grounding device status in FD&C Act Section 201(h)(1). ([source](https://www.youtube.com/watch?v=sB46aiZG8lw))

### `MFG-271` — postmarket_complaint_surveillance (`PRIMARY`)
- **DON'T:** DO NOT treat pre-market clearance or US launch authorization as the end of FDA device obligations.
- **WHEN:** Commercializing a CDRH-regulated medical device in the US market once customer and clinical use begins.
- **WHY:** Multiple field complaints routinely emerge only after market launch; failing to run continuous post-market surveillance leaves safety signals unmanaged and violates ongoing FDA post-market controls.
- **PROOF:** NextGenMedTech ('USFDA Medical Device Submission Explained | 510(k), De Novo & PMA | Complete Introduction', part 2) notes that even after market launch 'there are multiple complaints which came in the market itself,' requiring ongoing post-market surveillance. ([source](https://www.youtube.com/watch?v=sB46aiZG8lw))

### `MFG-274` — eqms_primary_regulation_linking (`PRIMARY`)
- **DON'T:** NEVER cite paraphrased slide summaries or sorted internal notes as your regulatory reference inside an eQMS.
- **WHEN:** Recording device definitions, regulatory justifications, or classification links in an Electronic Quality Management System (eQMS).
- **WHY:** Simplified summaries do not constitute the binding regulation; auditors require direct traceability to the official FDA text (such as Title 21, Chapter 9, Subchapter II, Section 321 / 201(h)(1)) to verify compliance.
- **PROOF:** NextGenMedTech ('USFDA Medical Device Submission Explained | 510(k), De Novo & PMA | Complete Introduction', part 4) explicitly notes that a simplified slide 'is not like you cannot say this is the link of the actual regulation' and demonstrates linking directly to Title 21 Chapter 9 Subchapter II Section 321 (201(h)(1)) for eQMS records. ([source](https://www.youtube.com/watch?v=sB46aiZG8lw))

### `MFG-037` — component-manufacturing (`ENCYC`)
- **DON'T:** NEVER manufacture or source specialty chemical components (such as electrolytic capacitor formulations) from an informally copied competitor trade-secret recipe acquired via employee defection without full analytical chemistry verification.
- **WHEN:** Sub-tier component suppliers attempting to replicate an incumbent manufacturer's proprietary chemical formulation through personnel turnover.
- **WHY:** Incomplete or erroneous transcription of a secret chemical formula corrupts stabilizing chemical balances; the resulting electrolyte corrodes internal metals and evolves gas, triggering delayed mass case-rupture failures across downstream OEM hardware.
- **PROOF:** 2003 investigation by The Independent tracing the 1999–2007 Capacitor Plague to an incorrectly copied Rubycon Corporation electrolyte formula carried from a departing scientist to Luminous Town Electric in China and then by defecting team members to Taiwan. ([source](https://en.wikipedia.org/wiki/Capacitor_plague))

### `MFG-038` — consumer-hardware (`ENCYC`)
- **DON'T:** DO NOT build an expensive, connected proprietary hardware appliance locked to single-serving consumable packets when the factory-prepped packet can be squeezed or actuated just as easily by bare human hands.
- **WHEN:** Hardware-plus-consumable subscription devices ($399–$699 class) where upstream packaging already pre-processes the raw input (e.g., pre-chopped produce pouches).
- **WHY:** Because the consumable already performs the hard mechanical preparation upstream, the expensive Wi-Fi press provides no irreducible physical utility over manual squeezing; once users or media expose hand-squeezing parity, negative publicity destroys demand, forces premature price cuts, and collapses the business despite large venture funding.
- **PROOF:** Juicero (backed by $120M VC) launched its Wi-Fi Juicero Press at $699 in March 2016, cut price to $399 in January 2017 (12–18 months early) amid slow sales, and ceased operations in 2017 after journalists and consumers showed its juice packets could be squeezed just as easily by hand. ([source](https://en.wikipedia.org/wiki/Juicero))

### `MFG-039` — supply-chain-dynamics (`ENCYC`)
- **DON'T:** DO NOT let upstream suppliers and factories set production and inventory levels solely from immediate downstream order variability without visibility into actual end-customer point-of-sale demand.
- **WHEN:** Multi-tier manufacturing and distribution chains experiencing modest shifts in consumer demand (such as a 5% point-of-sale demand fluctuation).
- **WHY:** Each tier upstream buffers and extrapolates from the order stream of the tier immediately below it rather than true end-demand, causing order variability and inventory swings to amplify progressively at every stage further up the supply chain (the Forrester / bullwhip effect).
- **PROOF:** Jay Forrester's Industrial Dynamics (1961) and Stanford University supply-chain research documenting amplified upstream order and inventory variability driven by modest point-of-sale demand fluctuations. ([source](https://en.wikipedia.org/wiki/Bullwhip_effect))

### `MFG-040` — supply-chain-operations (`ENCYC`)
- **DON'T:** NEVER run sales or marketing promotions to liquidate excess finished-goods inventory without explicitly notifying upstream manufacturing and production planning.
- **WHEN:** Vertically or multi-functionally siloed manufacturing firms using promotional discounts to clear a SKU-level inventory glut while factories schedule output from observed unit sales.
- **WHY:** Uninformed manufacturing planners misinterpret the promotion-induced spike in sales volume as organic growth in baseline consumer demand and ramp up factory production of the exact overstocked SKU, worsening the inventory glut.
- **PROOF:** Stanford University supply-chain study on Volvo: sales and marketing ran a promotion to clear excess green-car inventory without informing manufacturing, which read the sales surge as growing demand and ramped up green-car production. ([source](https://en.wikipedia.org/wiki/Bullwhip_effect))
