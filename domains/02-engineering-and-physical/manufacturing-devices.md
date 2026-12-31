# Manufacturing & Medical Devices (`73` constraints)

> FDA device recalls, DFM/materials failures, tin whiskers, bullwhip & QA traps  
> Pillar: [Engineering, Hardware & Physical World](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (69)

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

## Tier A — Empirical Failure Modes & Postmortems (4)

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
