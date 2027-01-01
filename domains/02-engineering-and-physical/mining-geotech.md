# Mining, Tailings Dams & Geotech (`70` walls · `21` code-provable [30.0%] · `49` informal-only · `17` Diamond S3)

> Brumadinho/Aberfan, soil liquefaction, firedamp, Lake Peigneur & subsidence  
> Pillar: [Engineering, Hardware & Physical World](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (45)

### `GEO-086` — embankment_piping (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER compact fine-grained silt cores inside steep narrow rock key trenches without arching stress checks
- **WHEN:** Designing earthfill dam cutoff key trenches and low-permeability embankment cores in steep canyon abutments
- **WHY:** Differential settlement between compressible core fill and rigid steep trench walls transfers overburden weight onto the rock walls via soil arching; total normal stress in the core can fall below reservoir hydrostatic pressure, splitting the soil via hydraulic fracturing.
- **PROOF:** USBR & Independent Panel Report (Casagrande, Seed et al.) on the June 5, 1976 Teton Dam failure: differential settlement in the steep, narrow right-abutment key trench caused soil arching that lowered normal stresses in Zone 1 silt below reservoir pressure, triggering hydraulic fracturing on first filling. ([source](https://www.usbr.gov/pn/snakeriver/dams/uppersnake/teton/1976failure.pdf))

### `GEO-088` — tailings_static_liquefaction (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER certify upstream saturated tailings dams using drained limit-equilibrium Factor of Safety alone
- **WHEN:** Evaluating stability of loose, saturated, contractive tailings storage facilities raised via upstream construction
- **WHY:** Drained limit-equilibrium analysis evaluates peak frictional resistance and ignores rapid pore-pressure generation during undrained shear; loose contractive tailings lose nearly all shear strength once perturbed, causing catastrophic strain-softening despite high nominal FoS.
- **PROOF:** Brumadinho Dam I Expert Panel (Robertson et al., 2019) & Fundão Review Panel (Morgenstern et al.): both facilities were deemed safe by traditional static Factor of Safety methods, which missed state-parameter (ψ) undrained brittleness and strain-softening requiring NorSand/CASM modeling. ([source](https://eu-opensci.org/index.php/ejeng/article/view/63170/13104))

### `GEO-096` — tailings_liquefaction (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER assume drained effective-stress shear strength is conservative over undrained strength in preconsolidated clay foundations subjected to embankment raises
- **WHEN:** Raising tailings dams or heavy rockfill embankments over stiff, overconsolidated glaciolacustrine silt or clay foundation strata
- **WHY:** Designers often assume overconsolidated clays dilate under shear (generating negative pore pressure so undrained > drained strength), but once embankment overburden exceeds the clay's geological preconsolidation pressure, it transitions to a normally consolidated contractive state where undrained shear generates positive pore pressure and collapses far below drained strength.
- **PROOF:** Mount Polley Independent Expert Panel Report (Jan 30, 2015): The Upper GLU layer was preconsolidated before dam construction but became normally consolidated under the ~40 m Perimeter Embankment; engineers disregarded undrained strength assuming dilative behavior, causing sudden undrained shear failure. ([source](https://www.mountpolleyreviewpanel.ca/sites/default/files/report/ReportonMountPolleyTailingsStorageFacilityBreach.pdf))

### `GEO-118` — evaporite_mine_hydrogeology (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT deploy yielding-pillar salt extraction beneath a glacially scoured buried bedrock valley containing a pressurized basal aquifer without modeling upward rubble-chimney collapse.
- **WHEN:** Accelerating floor-to-ceiling convergence forces abandonment of a yielding-pillar room and subtle pavement bumps appear over the footprint days prior to collapse.
- **WHY:** Yielding pillars shift overburden stress onto brittle shale and carbonate caprock; once a room fails, a 300-ft-wide rubble chimney breaches upward through limestone into glacial sand and gravel, draining the basal aquifer and dissolving surrounding salt pillars.
- **PROOF:** Retsof Salt Mine, March 12 - May 25, 1994 (USGS Circular 1182 & OFR 2013-1174): four months after abandoning yielding-pillar room 2-Yard South, a M3.6 roof collapse initiated 5,000-7,000 gpm inflow, jumping to 18,000 gpm / 22M gpd after limestone caprock and room 11-Yard West failed (April 6-8), creating 600-800 ft sinkholes, dropping Route 20A bridge 11 ft, and flooding 6,000+ acres (42,000 acre-ft) in 21 months. ([source](https://pubs.usgs.gov/circ/circ1182/pdf/14Retsof.pdf))

### `GEO-078` — sovereign_concession_constitutionality (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER sink multi-billion-dollar mine CapEx or underwrite a mineral stream on an executive concession renewal without verifying domestic constitutional procurement and legislative ratification validity.
- **WHEN:** When committing project finance, stream deposits, or construction CapEx to greenfield or renewed mining concessions in politically contested jurisdictions.
- **WHY:** A host-country Supreme Court can retroactively invalidate a duly passed concession law on constitutional or procedural bidding grounds, instantaneously zeroing out revenue while keeping massive sunk CapEx trapped under care-and-maintenance and years-long ISDS arbitration.
- **PROOF:** In November 2023, Panama's Supreme Court unanimously ruled Law 406 unconstitutional following protests over lack of competitive bidding, shutting down First Quantum Minerals' ~$10B Cobre Panamá mine (~5% of Panama GDP), triggering ~$20B ISDS claims and forcing streamer Franco-Nevada to write down >$1B (~$1.17B) to near zero in SEC disclosures. ([source](https://www.mining.com/franco-nevadas-panama-arbitration-set-for-2026-hearing/))

### `GEO-089` — tailings_static_liquefaction (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat surface radar, inclinometers, or survey monuments as reliable early warnings for static liquefaction
- **WHEN:** Designing monitoring and emergency evacuation triggers for brittle contractive tailings dams
- **WHY:** Brittle static liquefaction initiates deep within saturated contractive zones and transitions almost instantaneously into a domino-effect flowslide without ductile pre-failure creep, rendering deformation-based evacuation alarms fatally late.
- **PROOF:** Brumadinho Expert Panel (Robertson, de Melo, Williams, Wilson): main slope collapse occurred in under 10 seconds releasing ~9.7 million m³ of mud with virtually zero advance warning, as deep-seated brittle static liquefaction bypassed plastic yielding phases logged by surface instruments. ([source](https://bdrb1investigationstacc.z15.web.core.windows.net/assets/Feijao-Dam-I-Expert-Panel-Report-ENG.pdf))

### `GEO-095` — mine_inundation_and_seals (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER seal unmonitored, non-inerted abandoned coal panels with 20 psi low-density block walls or leave conductive cables and metal spanning the seal
- **WHEN:** Sealing mined-out coal panels that accumulate explosive methane-air mixtures, especially during winter storms prone to positive-polarity upward lightning
- **WHY:** Confined methane deflagrations in long sealed entries generate blast overpressures far exceeding legacy 20 psi static ratings (requiring >=120 psi if unmonitored), while winter positive-polarity upward lightning strikes can couple high-voltage transients onto abandoned pump cables or metallic conductors bridging into the sealed gob.
- **PROOF:** WV OMSHS Sago Mine Executive Summary (Jan 2, 2006): Explosion of up to 400,000 cu ft of methane behind 10 Omega-block seals built to the 20 psi standard destroyed every seal, trapping and killing 12 miners via CO; Lake Lynn tests verified blast pressures far above 20 psi and investigators linked ignition to winter lightning transients. ([source](https://minesafety.wv.gov/PDFs/sago/Sagoreport/for%20web%201-20-07/Sago%20Report_by%20Section/Section%201_Exec%20Summary.pdf))

### `GEO-107` — tailings_dam_geotechnics (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat zero precursor displacement on surface radar, inclinometers, or drone surveys as proof of stability in iron-rich saturated tailings.
- **WHEN:** When monitoring upstream-raised tailings dams with high iron content (>50% Fe, ~26 kN/m3 unit weight) via slope radar, inclinometers, or visual inspections.
- **WHY:** Iron oxidation forms inter-particle bonding that makes loose, contractive, saturated tailings macroscopically stiff, masking slow internal creep; once creep and modest seasonal suction loss (~15 kPa) snap those brittle bonds, the tailings instantaneously transition into undrained static liquefaction with near-zero warning.
- **PROOF:** Expert Panel on the Technical Causes of the Failure of Feijao Dam I (Dec 12, 2019): radar, inclinometers, piezometers, and a drone flight 7 days earlier showed zero distress (InSAR showed <36 mm/yr vertical and 10-30 mm horizontal creep), yet the dam collapsed in under 10 seconds on Jan 25, 2019, releasing 9.7 Mm3 (~75% of stored tailings) in under 5 minutes. ([source](https://bdrb1investigationstacc.z15.web.core.windows.net/assets/Feijao-Dam-I-Expert-Panel-Report-ENG.pdf))

### `GEO-108` — tailings_dam_design (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER step back the crest alignment of an upstream tailings dam to flatten its overall slope angle without remapping underlying pond slimes.
- **WHEN:** When modifying upper raises of an upstream-constructed tailings dam to straighten crest alignment or reduce average downstream slope steepness.
- **WHY:** Flattening the geometric slope appears to raise limit-equilibrium safety factors, yet stepping upper raises inward shifts heavy structural shell loads closer to the decant pond and directly onto weaker, finer-grained saturated slimes, establishing a shallow brittle failure surface.
- **PROOF:** Feijao Dam I Expert Panel Report (Dec 2019): a setback constructed after the Third Raising straightened the crest and reduced the overall slope angle, but moved the upper raises closer to the decant pond and over weak, interbedded fine tailings, creating the shallow crest-initiated flowslide path in Jan 2019. ([source](https://bdrb1investigationstacc.z15.web.core.windows.net/assets/Feijao-Dam-I-Expert-Panel-Report-ENG.pdf))

### `GEO-109` — tailings_hydrogeology (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume static liquefaction cannot trigger without a rising phreatic water table, blasting vibration, or seismic shaking.
- **WHEN:** When evaluating dormant or decommissioned tailings dams during intense wet-season rainfall while internal piezometer heads remain flat or slowly declining.
- **WHY:** In high-stress, brittle dams, rainwater infiltration destroys matric suction in the unsaturated upper shell (~15 kPa strength drop) without raising the phreatic surface; combined with ongoing creep strain, that slight loss of cap confinement sheds shear load into the saturated contractive core and triggers global undrained liquefaction.
- **PROOF:** Feijao Dam I Expert Panel Report (Dec 2019): tailings disposal ended July 2016, piezometers showed slowly falling or constant water levels, and zero earthquakes or blasting occurred on Jan 25, 2019, yet intense wet-season rainfall since Oct 2018 caused up to 15 kPa suction loss in the unsaturated cap that combined with internal creep to trigger global collapse. ([source](https://bdrb1investigationstacc.z15.web.core.windows.net/assets/Feijao-Dam-I-Expert-Panel-Report-ENG.pdf))

### `GEO-120` — evaporite_mine_hydrogeology (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely solely on drawdown radius maps around a flooded mine without tracking hydraulic-gradient reversals across adjacent saline subcrops and dissolved-gas exsolution in wells.
- **WHEN:** Deep confined-aquifer heads drop 50-400 ft near a mine inundation while distant uncollapsed domestic wells begin venting flammable methane or hydrogen sulfide.
- **WHY:** Steep drawdown cones reverse regional hydraulic gradients, pulling brackish bedrock subcrop water miles into previously potable aquifers while depressurization exsolves microbial methane from groundwater, channeling explosive gas through dewatered well casings into dwellings.
- **PROOF:** Retsof Salt Mine, 1994-1996 (USGS OFR 2013-1174): aquifer drawdowns of 400 ft at the collapse, 110 ft at Sonyea, and 50 ft at Fowlerville (8 miles north) reversed the gradient across the Bertie Limestone subcrop, salinizing 5 Fowlerville wells (2,600-13,000 uS/cm vs 1,300 uS/cm background) and venting microbial methane into homes while thermogenic gas burned 20-ft flames until Jan 1996. ([source](https://pubs.usgs.gov/of/2013/1174/pdf/ofr2013-1174.pdf))

### `GEO-090` — tailings_static_liquefaction (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER deposit upstream sand-tailings raises over soft compressible clay-like slimes or uncompacted foundations
- **WHEN:** Managing tailings deposition zoning and upstream dam raising sequences with co-disposed sand tailings and fine slimes
- **WHY:** Overburden from upstream sand raises squeezes soft, saturated, low-permeability slimes laterally outward beneath the outer sand shell, imposing extensional strain that triggers undrained static liquefaction in the overlying loose sand dyke.
- **PROOF:** Independent Tailings Review Panel on Samarco's Fundão Dam (Mariana, 2015; Morgenstern et al.): stacked upstream raises induced high shear stresses causing lateral extrusion and squeezing of low-permeability slimes beneath coarser sand dykes, triggering a liquefaction flowslide. ([source](https://blogdopedlowski.com/wp-content/uploads/2016/08/fundao-finalreport.pdf))

### `GEO-097` — tailings_liquefaction (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT stage an unbuttressed angle-of-repose downstream rockfill slope (1.3H:1V) above weak foundation strata as a temporary embankment-raising expedient
- **WHEN:** Temporarily steepening downstream tailings dam slopes due to rockfill shortages or schedule pressure while deferring final 2.0H:1V flattening
- **WHY:** Concentrating a ~40 m embankment's vertical load over a narrow 1.3H:1V footprint transmits intense shear stress directly into weak foundation clays without toe buttressing, triggering brittle undrained foundation collapse before scheduled slope flattening can be constructed.
- **PROOF:** Mount Polley Expert Panel Report (Jan 30, 2015, Exec Summary): Raising the Perimeter Embankment to nearly 40 m with an unbuttressed 1.3H:1V downstream slope instead of the originally proposed 2.0H:1V profile 'pulled the trigger' on undrained shear failure in the undetected Upper GLU layer. ([source](https://www.mountpolleyreviewpanel.ca/sites/default/files/report/ReportonMountPolleyTailingsStorageFacilityBreach.pdf))

### `GEO-041` — msha_warrantless_inspection_authority (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER refuse warrantless entry to an MSHA inspector or demand a search warrant before allowing a Mine Act inspection.
- **WHEN:** When federal MSHA inspectors arrive unannounced at an underground mine (at least 4 times/year) or surface mine (at least 2 times/year) under 30 U.S.C. § 813(a).
- **WHY:** Section 103(a) of the 1977 Mine Act grants MSHA a statutory right of entry with a strict ban on advance notice, and the U.S. Supreme Court upheld these warrantless mine inspections as reasonable under the Fourth Amendment, reversing a district court judgment that had invalidated the statute.
- **PROOF:** Donovan v. Dewey, 452 U.S. 594 (1981) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GEO-042` — mine_recall_safety_training_eligibility (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat an operator's bypassing of laid-off miners who lack current MSHA Section 115 training on a recall list as unlawful Section 105(c)(1) discrimination.
- **WHEN:** When coal mine operators recall laid-off miners and pass over top-listed individuals lacking current 40-hour underground, 24-hour surface, or 8-hour annual refresher training.
- **WHY:** Section 115 of the Mine Act prohibits any miner from working in a mine without required generic health and safety training, and the D.C. Circuit affirmed FMSHRC in holding that the Secretary of Labor unreasonably interpreted Section 105(c)(1) by treating compliance-based recall bypasses as unlawful discrimination.
- **PROOF:** Brock ex rel. Williams v. Peabody Coal Co. (D.C. Cir. 1987) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GEO-043` — mine_health_rulemaking_withdrawal (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat MSHA's withdrawal of a proposed toxic-substance permissible exposure limit (PEL) or air-quality rule as legally durable without a reasoned APA explanation.
- **WHEN:** When MSHA proposes comprehensive Mine Act Section 101 health standards under 30 U.S.C. § 811(a)(6)(A) (e.g., chemical PELs and respiratory programs) and later withdraws them.
- **WHY:** Under the Administrative Procedure Act, 5 U.S.C. § 706(2)(A), withdrawing a proposed health rule covering hazardous substances without an adequate administrative explanation is arbitrary and capricious; the D.C. Circuit granted the UMWA's petition and remanded MSHA's withdrawal of its 1989 Air Quality rule covering over 600 chemical substances.
- **PROOF:** International Union v. United States Department of Labor (D.C. Cir. 2004) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GEO-044` — msha_post_explosion_subpoena_jurisdiction (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a mineral-processing or chemical facility can defeat post-explosion MSHA subpoenas duces tecum via threshold jurisdictional or privilege objections.
- **WHEN:** When MSHA investigates an explosion at a metals or mineral-processing works facility and serves administrative subpoenas duces tecum on the operator and employees.
- **WHY:** Federal courts enforce MSHA investigative subpoenas before final merits adjudication of facility coverage; following the July 5, 1999 explosion at Kaiser Aluminum's Gramercy Works facility, the Fifth Circuit affirmed district court enforcement of MSHA's subpoenas over Kaiser's lack-of-jurisdiction and document-privilege challenges.
- **PROOF:** In re Kaiser Aluminum & Chemical Co., 214 F.3d 586 (5th Cir. 2000) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GEO-046` — coal_dust_filter_tampering_inference (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on an 'abnormal white center' (AWC) on a coal mine respirable dust filter alone as conclusive proof of intentional operator tampering before FMSHRC.
- **WHEN:** When MSHA issues tampering citations against a coal mine operator based on abnormal white center patterns observed on respirable dust sample filters.
- **WHY:** Both the ALJ and the Federal Mine Safety and Health Review Commission ruled that the Secretary of Labor failed to prove either generally that an AWC warrants an inference of intentional tampering or specifically that Keystone Coal Mining Corp. intentionally tampered with its dust samples, forcing MSHA to seek appellate reversal.
- **PROOF:** Secretary of Labor v. Keystone Coal Mining Corp., 151 F.3d 1096 (D.C. Cir. 1998) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GEO-047` — msha_section_103k_order_vacatur (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume MSHA's narrowing and eventual termination of a Section 103(k) mine closure order insulates the underlying order from an operator's vacatur challenge.
- **WHEN:** When an MSHA inspector issues a 30 U.S.C. § 813(k) closure order (e.g., after a miner's illness is attributed by a doctor to CO poisoning), narrows it to one piece of equipment, and later terminates it.
- **WHY:** Termination of a modified § 103(k) order does not prevent an operator from contesting whether MSHA erroneously issued the order in the first place; M-Class Mining pursued vacatur even after MSHA terminated its modified order, and FMSHRC vacated the order, forcing the Secretary of Labor to petition the D.C. Circuit.
- **PROOF:** Secretary of Labor v. M-Class Mining, LLC (D.C. Cir. 2021) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GEO-048` — mine_access_road_nonexclusive_right_of_way (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume MSHA citations for missing berms or guardrails on a non-exclusive right-of-way access road will survive FMSHRC review of Mine Act Section 3(h)(1) coverage.
- **WHEN:** When MSHA cites a mineral processing operator under 30 U.S.C. § 803 for lacking guardrails or berms along an access road held under a third-party lessor's non-exclusive right-of-way grant.
- **WHY:** Even where an ALJ upholds MSHA jurisdiction over a cement plant's leased access road under Section 3(h)(1) of the Mine Act, FMSHRC can reverse the ALJ and reject MSHA jurisdiction over non-exclusive right-of-way roads granted by third-party lessors, triggering appellate litigation over Mine Act boundaries.
- **PROOF:** Secretary of Labor, MSHA v. National Cement Co. of California, Inc., 494 F.3d 1066 (D.C. Cir. 2007) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GEO-053` — deliberate_intent_safety_citation_exposure (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on workers' compensation immunity to win early summary judgment when post-crash mine citations document missing safety gear.
- **WHEN:** Defending a West Virginia civil tort suit alleging a specific unsafe working condition and subjective realization after an underground transport wreck.
- **WHY:** MSHA citations for empty sanders and state mining violations for inoperative sanding devices substantiate the existence of a specific unsafe working condition, enabling appellate courts to reverse summary judgment entered in favor of the mine operator.
- **PROOF:** Beard v. Beckley Coal Mining Co., 396 S.E.2d 447 (W. Va. 1990), reversing the Raleigh County Circuit Court's summary judgment for Beckley Coal Mining Company on a specific unsafe working condition and subjective realization claim. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GEO-054` — underground_shift_portal_to_portal (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER compute a statutory eight-hour underground work shift starting at the interior tunnel heading instead of portal-to-portal.
- **WHEN:** Scheduling tunnel crews under underground-workings hour statutes such as Utah R.S.U. 1933 Sec. 49-3-2 requiring surface-to-surface computation.
- **WHY:** The statutory eight-hour limit is computed from the time workers go underground until they return to the surface, so excluding ingress and egress travel time inside a long bore exposes contractors to misdemeanor criminal prosecution by state industrial commissions.
- **PROOF:** Thompson v. Industrial Commission (Utah Supreme Court, 1940-07-23), where Thompson-Markham Co. clocked 8-hour shifts at the place of employment inside a 15,000-foot Deer Creek Reservoir tunnel and faced threatened prosecution under Sec. 49-3-2, R.S.U. 1933. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GEO-055` — civil_water_tunnel_mine_statute_scope (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume non-mining civil water-conveyance tunnel contracts are exempt from state underground mine labor-hour enforcement.
- **WHEN:** Constructing long federal water or reclamation tunnels (such as 15,000-foot bores) in states whose labor code covers all underground mines or workings.
- **WHY:** State industrial commissions threaten misdemeanor prosecution under statutes covering 'all underground mines or workings,' forcing contractors into costly prohibition litigation to determine whether constitutional mine-safety authority reaches civil water tunnels.
- **PROOF:** Thompson v. Industrial Commission (Utah Supreme Court, 1940-07-23), involving Thompson-Markham Company's federal contract to construct a 15,000-foot water conveyance tunnel from Deer Creek Reservoir in Utah County to Salt Lake County. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GEO-056` — continuous_hoist_pump_operator_cap (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER keep underground hoistmen or pumpmen on continuous equipment underground beyond eight hours and thirty minutes without an imminent emergency.
- **WHEN:** Staffing continuous underground hoists or dewatering pumps under Utah Sec. 49-3-2 where regular miners face a strict eight-hour portal-to-portal cap.
- **WHY:** Although the statute carves out an exception for continuous hoist and pump operators, it strictly caps their total underground time at 8 hours 30 minutes; any longer shift absent imminent danger to life or property is a statutory misdemeanor.
- **PROOF:** Thompson v. Industrial Commission (Utah Supreme Court, 1940-07-23), quoting Sec. 49-3-2, R.S.U. 1933 (as amended by Chapter 59, Laws of Utah, 1937). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GEO-057` — idle_quarry_permit_aml_reclamation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on a renewed but unoperated non-coal surface mining permit to block state entry for abandoned-mine reclamation.
- **WHEN:** Holding a non-coal quarry license over historic strip-mine spoil banks (culm, silt, rock, coal) where quarry extraction has never commenced.
- **WHY:** When the permitted quarry never begins operation, environmental agencies can invoke abandoned-mine reclamation statutes such as PA Act Sec. 16(a)(1) and SMCRA Sec. 407 to enter and reclaim the legacy spoil banks despite paper permit renewals.
- **PROOF:** Beltrami Enterprises, Inc. v. Commonwealth, 159 Pa. Commw. 72, 632 A.2d 989 (1993), where DER notified holders of an unoperated 1986 non-coal permit over the 340-acre Kelayres Strip Mine spoil banks of its intent to enter and reclaim under 32 P.S. Sec. 5116(a)(1) and SMCRA Sec. 407. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GEO-058` — abandoned_strip_mine_spoil_feedstock_risk (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT acquire or lease abandoned strip-mine spoil banks as quarry rock feedstock assuming state reclamation entry yields eminent-domain compensation.
- **WHEN:** Purchasing or leasing legacy strip-mine acreage adjacent to a highwall to process culm and rock spoil piles under Pennsylvania reclamation law.
- **WHY:** When state environmental authorities notice entry to reclaim the abandoned mine under 32 P.S. Sec. 5116(a)(1) and SMCRA Sec. 407, trial courts can sustain agency objections and dismiss the operator's petition for appointment of eminent-domain viewers.
- **PROOF:** Beltrami Enterprises, Inc. v. Commonwealth, 159 Pa. Commw. 72, 632 A.2d 989 (1993), where the Court of Common Pleas of Schuylkill County sustained DER's objections to the appellants' petition for appointment of viewers after DER noticed reclamation of the Kelayres Strip Mine spoil banks. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GEO-059` — quarry_warrantless_msha_inspection (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER refuse warrantless federal mine inspectors entry to a surface stone or gravel quarry by demanding a Fourth Amendment search warrant.
- **WHEN:** Operating a stone and gravel quarry subject to Department of Labor inspection demands under 30 U.S.C. Sec. 813 of the Federal Mine Safety and Health Act.
- **WHY:** Because 30 U.S.C. Sec. 813 expressly authorizes warrantless inspections for compliance and imminent dangers, refusal triggers federal summary judgment and a permanent injunction under Sec. 818(a)(1) compelling warrantless access.
- **PROOF:** Marshall v. Halquist Stone Co. (E.D. Wisconsin, 1981-04-28), granting summary judgment to the Secretary of Labor and permanently enjoining Halquist Stone Company from refusing warrantless inspections of its Waukesha County stone and gravel quarry. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GEO-060` — stone_quarry_statutory_mine_definition (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat surface stone and gravel quarries as outside the pervasively-regulated-industry exception applied to underground coal mines.
- **WHEN:** Challenging warrantless federal safety inspections of an aggregate quarry under Marshall v. Barlow's, Inc. as distinct from underground coal mining.
- **WHY:** Congress incorporated the 1966 Metal and Nonmetallic Mine Safety Act into the 1977 Federal Mine Safety and Health Act (30 U.S.C. Sec. 802(h)(1)), placing surface stone and gravel quarries inside the statutory 'mine' regime where warrantless inspections survive Fourth Amendment scrutiny.
- **PROOF:** Marshall v. Halquist Stone Co. (E.D. Wisconsin, 1981-04-28), rejecting Halquist's attempt to invoke Marshall v. Barlow's, Inc. against 30 U.S.C. Sec. 802(h)(1) and Sec. 813 warrantless inspections. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `GEO-079` — resource_nationalism_equity_seizure (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume legacy mining-convention tax stabilization clauses prevent a host state from enforcing retroactive equity dilution and physical bullion seizures.
- **WHEN:** When operating producing gold or base-metal mines in frontier jurisdictions undergoing regime changes or mining-code overhauls.
- **WHY:** Sovereign authorities hold physical leverage over borders, customs permits, personnel, and on-site doré inventories; they can halt exports and seize bullion to force distressed renegotiation long before international ICSID tribunals can issue enforceable awards.
- **PROOF:** Mali's August 2023 Mining Code (Law No. 2023-040) lifted combined state and local investor equity participation up to 35% and stripped tax exemptions, culminating in operational shutdowns at Barrick's Loulo-Gounkoto complex, detention of senior staff, state seizure of gold stocks, and ICSID arbitration before a multi-hundred-million-dollar settlement. ([source](https://www.afronomicslaw.org/category/analysis/barrick-mining-corporation-v-republic-mali-loulo-gounkoto-mining-complex-icsid))

### `GEO-080` — sovereign_export_tax_assessment (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER export unrefined mineral concentrates through offshore trading affiliates without stress-testing against punitive sovereign export bans and retroactive tax assessments exceeding mine equity.
- **WHEN:** When exporting mineral concentrates or doré from developing-market jurisdictions under scrutiny for under-declared export values.
- **WHY:** Tax authorities can freeze concentrate exports while compounding multi-decade retroactive valuation claims with statutory penalties and interest that exceed national GDP, paralyzing cash flow until the operator surrenders equity ownership or joint-venture control.
- **PROOF:** In July 2017, the Tanzania Revenue Authority served Acacia Mining (Bulyanhulu and Buzwagi mines) with a $190B tax, penalty, and interest assessment ($40B alleged unpaid taxes plus $150B penalties/interest covering 2000–2017) alongside concentrate export bans, collapsing equity value and forcing majority owner Barrick to buy out minorities and form the Twiga Minerals JV. ([source](https://www.internationaltaxreview.com/article/2a68raha94goaj1qeqb59/acacias-190-billion-tanzania-tax-bill-sends-shockwaves-through-mining-sector))

### `GEO-081` — mineral_royalty_tax_stacking (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER model host-country gross mineral royalties as automatically deductible against corporate income tax in mine-level after-tax cash flow projections.
- **WHEN:** When underwriting mine feasibility NPVs, sensitivity tables, or sliding-scale royalty regimes in copper and bulk-commodity jurisdictions.
- **WHY:** Disallowing deductibility of revenue-based mineral royalties from Corporate Income Tax stacks a gross-revenue tax directly on top of net-income tax, creating double taxation that wipes out equity margins during commodity downturns even when operating cash flow is thin.
- **PROOF:** Zambia's prior Mineral Royalty Tax (MRT) regime disallowed deducting MRT when computing Corporate Income Tax (CIT), subjecting copper miners to double taxation and >100% effective marginal tax burdens in low-margin cycles and stalling exploration investment until Zambia re-introduced MRT deductibility. ([source](https://bowmanslaw.com/insights/zambia-re-introduces-the-deductibility-of-the-mineral-royalty-for-corporate-income-tax-assessment-purposes/))

### `GEO-082` — smcra_self_bonding_collapse (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on unsecured corporate balance-sheet self-bonding to cover surface-mining reclamation liabilities whose eligibility disappears during commodity downturns.
- **WHEN:** When managing reclamation financial assurance for capital-intensive surface coal or hardrock mines under SMCRA or state bonding rules.
- **WHY:** Self-bonding qualification depends on financial-ratio and credit-rating thresholds that fail right when commodity prices collapse, triggering mandatory emergency replacement with cash trusts, letters of credit, or third-party surety bonds that drain revolver liquidity into bankruptcy.
- **PROOF:** Entering 2015–2016 Chapter 11 restructurings, Peabody Energy, Arch Coal, and Alpha Natural Resources carried $2.4B–$3.6B in combined SMCRA self-bonded reclamation liabilities that became worthless unsecured promises, prompting state regulators to mandate replacement with surety/LOC collateral and permanently reshape successor capital structures. ([source](https://ieefa.org/resources/ample-evidence-least-12-states-coal-companies-are-no-position-meet-their-cleanup))

### `GEO-083` — ore_grade_continuity_write_down (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER commit underground mine development CapEx on wide-spaced resource drilling in structurally complex gold deposits without dense infill verification of orebody continuity.
- **WHEN:** When transitioning structurally complex, high-grade vein or shear-hosted gold projects from inferred/indicated resource models into underground shaft sinking and mill construction.
- **WHY:** Interpolating sparse surface drill intercepts across folded, discontinuous shoots systematically overstates mineralized tonnage and continuity; once underground headings expose barren internal waste, unit mining costs explode and trigger immediate impairment and insolvency.
- **PROOF:** After reporting 1.129M oz of indicated mineral resources in 2013 at its Phoenix Gold Project (F2 Gold System, Red Lake), Rubicon Minerals' underground drilling revealed far more erratic, discontinuous mineralization than modeled, forcing development suspension, drastic resource cuts, SEC/SEDAR write-downs, and CCAA creditor protection. ([source](https://www.sec.gov/Archives/edgar/data/1057791/000105779113000068/ex992.pdf))

### `GEO-085` — streaming_offshore_transfer_pricing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER route international mineral streams through low-tax offshore subsidiaries without pricing arm's-length onshore parent capital-raising and structuring markups defensible against tax-authority transfer-pricing clawbacks.
- **WHEN:** When structuring cross-border royalty and metal-streaming vehicles that finance foreign mines via offshore subsidiaries using onshore public-market capital.
- **WHY:** Domestic revenue authorities attack offshore streaming structures by attributing stream profits to onshore executive management and equity/debt capital raising, triggering multi-year retroactive reassessments, compounding interest, and punitive transfer-pricing penalties.
- **PROOF:** The Canada Revenue Agency pursued Wheaton Precious Metals (formerly Silver Wheaton) over 2005+ Cayman Islands subsidiary streaming income for hundreds of millions in back taxes and penalties, settling in December 2018 only after raising the Canadian parent's service-fee markup from 20% to 30% (including capital-raising costs) to keep foreign stream income untaxed in Canada. ([source](https://www.wheatonpm.com/news/news-details/2018/Wheaton-Precious-Metals-Reaches-Settlement-on-Canadian-Tax-Dispute-Regarding-Foreign-Income/default.aspx))

### `GEO-087` — embankment_piping (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT place dispersive low-plasticity core soils directly against unsealed abutment joints without filters
- **WHEN:** Preparing fractured rock dam abutments and specifying defensive downstream filter zones for embankment cores
- **WHY:** Water bypassing through unsealed open rock fissures directly contacts non-plastic, dispersive silt; without a downstream graded filter to arrest migrating particles, backward erosion piping accelerates unchecked until the embankment breaches.
- **PROOF:** 1976 Teton Dam Investigation (USBR / Independent Panel): unsealed open joints in the right-abutment rock/talus lacked slush-grouting and downstream graded filters, letting pressurized water pipe and dissolve the low-plasticity Zone 1 windblown silt into a catastrophic breach. ([source](https://damfailures.org/sites/default/files/wp-pdf/IR_Interior_Teton.pdf))

### `GEO-092` — pillar_retreat_geomechanics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER accept an empirical ARMPS Stability Factor below 0.75-1.5 for deep-cover barrier pillar retreat by back-calibrating against a single surviving panel
- **WHEN:** Designing retreat or barrier-slabbing pillar layouts under deep overburden (1,500-2,200 ft) adjacent to previously mined longwall gobs
- **WHY:** A local surviving panel often stands due to unmodeled overburden arching or narrow panel geometry rather than intrinsic pillar capacity; calibrating ARMPS or LaModel to that panel institutionalizes sub-critical safety factors that fail to account for concentrated side-abutment loads transferred from adjacent longwall gobs, triggering violent massive pillar collapses.
- **PROOF:** MSHA Crandall Canyon Investigation Report (2008): Agapito Associates calibrated LaModel and ARMPS against 1st North Left where retreat mining survived at ARMPS SF = 0.37, set SF = 0.40 as a lower limit, and justified Main West barrier retreat at SF = 0.53 under 2,200 ft cover, triggering the Aug 6, 2007 collapse killing 6 miners. ([source](https://www.msha.gov/sites/default/files/Data_Reports/CrandallCanyonIRComplete_0.pdf))

### `GEO-094` — rib_and_roof_support (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER gate pattern rib bolting strictly on seam-height thresholds (>=7-9 ft) or high ARMPS pillar stability factors when slickensided shale partings exist
- **WHEN:** Retreating section loading points and belt tailpieces outby into older crosscuts with 6-7 ft seams containing embedded shale partings or slickensides
- **WHY:** Global ARMPS stability evaluates core pillar strength and ignores skin-level vertical slabbing along low-friction slickensided bedding planes; furthermore, retreating the belt tailpiece outby moves crews into older, weathered crosscuts whose straight rib walls were left unbolted beneath height-only bolting triggers.
- **PROOF:** Virginia DMME Fatal Rib Fall Report (Deep Mine 41, March 16, 2015): ARMPS exceeded NIOSH stability factors at 700 ft cover and mining height (72-84 in) fell below the 9-ft plan threshold with bolts only at pillar corners, yet slickensides detached a 90 x 45 x 15-18 in (1.4-ton) straight-wall rib slab that killed a foreman near the moved belt. ([source](https://energy.virginia.gov/coal/coal-mine-safety/documents/AccidentsandFatalities/031615Fatality.pdf))

### `GEO-101` — tbm_face_stability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT use compressed-air face access in granular low-fines soil without auxiliary support, and NEVER set slurry TBM pressures ignoring ungrouted urban boreholes or submerged-wall blockages
- **WHEN:** Calibrating Mixshield slurry TBM pressure envelopes or conducting compressed-air cutterhead interventions beneath urban buildings and reclaimed sand
- **WHY:** Constant compressed air penetrates granular pores without supporting effective soil-skeleton stresses—over-pressuring and drying the crown while under-balancing the invert; meanwhile, ungrouted boreholes create open blowout conduits that trigger sudden slurry loss and face collapse, and submerged-wall blockages decouple feed and suction lines causing violent pressure surges.
- **PROOF:** CEDD Hong Kong GEO Report No. 249 (Shirlaw, 2009, Sec 3.6-3.10): Documents compressed air's failure to support soil-skeleton effective stress (drying/raveling saprolite at the crown while admitting water at the invert), slurry blowouts along ungrouted boreholes/wells followed by ground collapse, filter-cake loss from cement/saline water, and Mixshield pressure spikes from submerged-wall blockages. ([source](https://www.cedd.gov.hk/filemanager/eng/content_458/er249links.pdf))

### `GEO-111` — tailings_dam_geotechnics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER raise saturated sand tailings embankments over compressible slimes inside a setback zone that breaches minimum sand-slime separation.
- **WHEN:** When setting back a sand-tailings dam crest for downstream structural repairs or when drain defects allow saturation to encroach on soft slime zones.
- **WHY:** Increasing vertical overburden compresses the underlying soft slimes and squeezes them sideways ("lateral extrusion" like toothpaste); the overlying sand shell must conform to this outward movement, reducing horizontal confining stress, pulling the sand looser, and triggering undrained static liquefaction.
- **PROOF:** Fundao Tailings Dam Review Panel Report via CIM Magazine (Nov 4, 2016, Morgenstern, Vick, Viotti, Watts): setting back the left sand-dam alignment for downstream repairs violated the 200 m sand-slime separation design and faulty drains left sands saturated; lateral extrusion of compressed slimes unloaded horizontal stress on overlying sands, causing the Nov 5, 2015 flowslide that killed 19 people. ([source](https://magazine.cim.org/en/environment/the-genesis-of-a-disaster/))

### `GEO-112` — underground_mine_ventilation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER install an underground gassy coal mine's main ventilation fan inside the mine at the base of the upcast shaft instead of on the surface.
- **WHEN:** When designing primary ventilation layouts for methane-bearing underground coal mines, particularly single-drift mines without redundant egress.
- **WHY:** Locating the main fan underground places the primary airflow driver inside the explosive methane zone; an initial in-mine blast destroys or isolates the fan and disables post-explosion re-ventilation and gas sampling, turning rescue entry blind and impossible while secondary blasts follow.
- **PROOF:** Royal Commission on the Pike River Coal Mine Tragedy (Vol. 1 Overview, 2012): placing the main fan underground and damage to the surface backup fan prevented rapid re-ventilation after the Nov 19, 2010 methane explosion (29 fatalities, 3 additional explosions over 9 days, zero safe entry window for Mines Rescue). ([source](https://pikeriver.royalcommission.govt.nz/Volume-One---Overview))

### `GEO-113` — underground_rock_mechanics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER approve deep-cover retreat barrier-pillar mining using default numerical model inputs or analyses that omit adjacent mined-out gob abutment loads.
- **WHEN:** When evaluating retreat mining or slabbing of coal barrier pillars under >2,000 ft overburden adjacent to existing longwall gob panels.
- **WHY:** Adjacent mined-out longwall gobs transfer severe lateral side-abutment loads onto remnant barrier pillars; evaluating isolated pillar geometry or verifying only that complex finite-element/boundary-element inputs match program defaults conceals overstress until violent, cascading pillar bursts implode the section.
- **PROOF:** MSHA Crandall Canyon Investigation Report (2008, p. 17-22): neither the operator's consultant nor MSHA District 9 modeled the adjacent north longwall gob side-abutment load in ARMPS, and the LAMODEL review merely compared inputs to software defaults; the Aug 6, 2007 pillar burst registered magnitude 3.9 and trapped 6 miners. ([source](https://www.msha.gov/sites/default/files/Data_Reports/CrandallCanyonIRComplete_0.pdf))

### `GEO-119` — evaporite_mine_hydrogeology (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume a flooded evaporite mine reaches geochemical equilibrium once aquifer heads recover, nor dismiss sporadic deep-well chloride spikes as sampling artifacts.
- **WHEN:** Overlying confined aquifers recover to pre-collapse heads above a brine-filled salt mine while surface surveys record continuing plastic overburden subsidence.
- **WHY:** Viscous halite creeps plastically into flooded cavities for centuries, displacing 1.20-density saturated brine (10x seawater salinity) upward through rubble chimneys and carbonate fracture zones into potable aquifers; density stratification in unpurged wells masks rising plumes for years.
- **PROOF:** Retsof Salt Mine, 1996-2013 (USGS OFR 2013-1174): after flooding finished Jan 15, 1996 with 16 billion gal of saturated brine, plastic halite "mine squeeze" pushed ~25-70 gpm of brine upward through rubble chimneys; early salinity spikes were dismissed until improved 2002 sampling confirmed upward migration, requiring $1M/yr desalination pumping to mitigate up to 13 billion gal of displaced brine risk. ([source](https://pubs.usgs.gov/of/2013/1174/pdf/ofr2013-1174.pdf))

### `GEO-093` — pillar_retreat_geomechanics (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on freestanding steel roof jacks, wire ropes, and chain-link fencing for rib protection during bounce-zone mine rescue or rehabilitation
- **WHEN:** Re-entering or cleaning collapsed entries in bump-prone coal pillars where high horizontal stress and lateral rib ejection remain active
- **WHY:** Freestanding hydraulic or steel roof jacks are engineered for vertical roof convergence rather than high-velocity lateral kinetic impulse; a local seismic coal bounce converts unanchored jacks, wire ropes, and fencing into lethal projectiles blown across the entry, while plugged drill steel invalidates borehole gas readings by drawing ambient surface air.
- **PROOF:** MSHA Crandall Canyon Investigation Report (pp. 10, 108): On Aug 16, 2007, a 1.6 Richter coal bounce near crosscut 127 blew steel roof jacks, chain-link fencing, and wire ropes across No. 1 entry, killing 3 rescuers and injuring 6; separately, mud-plugged drill steel caused a false 20.6% O2 surface sample vs 7.4% actual mine air. ([source](https://www.msha.gov/sites/default/files/Data_Reports/CrandallCanyonIRComplete_0.pdf))

### `GEO-099` — tailings_liquefaction (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT attempt to remediate observed instability on an upstream tailings wall by dumping unengineered surcharge material onto the slope while continuing tailings deposition
- **WHEN:** Responding to bulging, seepage, or wall distress on legacy upstream fine-tailings facilities built without detailed geotechnical designs
- **WHY:** Dumping uncompacted material onto a saturated, marginally stable tailings wall adds driving shear weight and undrained pore pressure without foundation keying or internal drainage, accelerating static liquefaction rather than stabilizing the slope—especially when ongoing slurry deposition keeps raising the phreatic surface.
- **PROOF:** DWS / University of Pretoria & Wits Technical Investigation (released Nov 28, 2025 via SAnews): Jagersfontein operators knew of southern-wall structural instability since 2019 and dumped large volumes of material to buttress it while raising and depositing tailings on conceptual designs without registered engineer supervision, leading to the Sept 11, 2022 ~5.9M m3 mudflow. ([source](https://www.sanews.gov.za/south-africa/jagersfontein-tailings-dam-owner-ignored-structural-instability-warning))

### `GEO-114` — mine_rescue_ground_support (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER terminate lateral rib-containment wire ropes in burst-prone mine rescue entries by wrapping them around the lead yielding prop without rock anchoring.
- **WHEN:** When advancing emergency rescue headings through burst-prone coal pillars using yielding props, chain-link fencing, and horizontal tensioned wire ropes.
- **WHY:** Wrapping wire ropes solely around the most inby prop without anchoring into solid rib/roof strata leaves the advancing face edge unrestrained in tension; a subsequent coal bounce concentrates lateral shock right at that unanchored transition just behind the miner, collapsing the support curtain onto rescuers.
- **PROOF:** MSHA Crandall Canyon Investigation Report (2008, p. 63-64): during rescue recovery, wire ropes across Rocprops were wrapped around the most inby prop without anchoring; on Aug 16, 2007, a coal bounce struck precisely at that unanchored end just outby the continuous miner, killing 3 rescuers and injuring 6. ([source](https://www.msha.gov/sites/default/files/Data_Reports/CrandallCanyonIRComplete_0.pdf))

## Tier A — Empirical Failure Modes & Postmortems (24)

### `GEO-068` — seismic_soil_liquefaction_mechanisms (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER assume well-compacted or drained saturated granular soils are immune to seismic liquefaction solely because high excess pore fluid pressure cannot develop.
- **WHEN:** Evaluating liquefaction susceptibility of saturated soils, foundations, or earth structures under seismic shaking in drained or dense states.
- **WHY:** Conventional shear-compaction pore-pressure criteria miss a second buoyancy-controlled liquefaction mechanism ('shake and sink') that operates without elevated pore fluid pressure, enabling liquefaction and sinking in well-compacted soils, under drained conditions, and in repeated events.
- **PROOF:** Theory, simulations, and experiments in 'Shake and sink: liquefaction without pressurization' demonstrated seismically triggered buoyancy-driven liquefaction without high pore fluid pressure in well-compacted and drained saturated soils. ([source](http://arxiv.org/abs/1802.04391v1))

### `GEO-098` — tailings_liquefaction (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER certify inactive upstream fine-tailings dams using drained stability analyses or surface-displacement alarms, nor drill boreholes into critical contractive zones without stability checks
- **WHEN:** Evaluating dormant or marginally stable bonded iron-ore upstream tailings dams (low OCR) or planning intrusive CPTu/drilling near critical slip bands
- **WHY:** Bonded, loose saturated tailings exhibit brittle strain-softening under consolidated-undrained loading while showing virtually zero precursory surface creep; both wet-season matric suction loss and localized drilling-induced disturbance along a high-static-shear fine-tailings band can initiate progressive undrained rupture missed by standard drained limit-equilibrium manuals.
- **PROOF:** Oathes & Boulanger (Geotechnics 2025, 5(2):41): FLAC PM4SiltR/PM4Sand viscoplastic modeling of the 86 m Feijao Dam 1 showed marginal undrained stability (SSRM FS = 1.06) with negligible pre-failure deformation before the Jan 25, 2019 collapse, demonstrating that wetting creep or localized borehole B1-SM-13/B1-SM-3 strength loss along the critical band triggers progressive failure. ([source](https://www.mdpi.com/2673-7094/5/2/41))

### `GEO-102` — deep_excavation_support (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER model undrained excavation in soft marine clay with effective-stress Mohr-Coulomb parameters ('Method A'), and DO NOT swap plate stiffeners for C-channels or omit strut splays without BS 5950 buckling checks
- **WHEN:** Designing multi-level strutted diaphragm-wall excavations (>30 m deep) through thick soft marine clays with curved waling beams
- **WHY:** Effective-stress Mohr-Coulomb modeling in undrained mode suppresses excess pore-pressure generation, inflating modeled shear strength and halving predicted wall bending moments; concurrently, replacing plate stiffeners with C-channels and omitting splays induces asymmetrical waler-web sag and catastrophic connection buckling once wall deflections escalate.
- **PROOF:** Nicoll Highway Collapse COI Analysis (Tunnels & Tunnelling): Method A overestimated marine clay undrained shear strength by ~50% and underestimated wall bending moments by 2x; omitting curved-wall strut splays raised loads by ~30%, and C-channel stiffeners yielded ~50% of required BS 5950 capacity, buckling strut S338 at level 9 (April 20, 2004; 4 killed, >400 mm deflection). ([source](https://www.tunnelsandtunnelling.com/analysis/factors-in-the-nicoll-highway-collapse/))

### `GEO-115` — reservoir_slope_geomechanics (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER rely on partial reservoir drawdown or bypass tunnels to arrest an accelerating dip-slope landslide whose basal clay aquiclude retains pore pressure.
- **WHEN:** Slope monuments or inclinometers record accelerating creep from 0.5-1.2 in/day toward 8 in/day across reservoir elevation cycles and autumn rainfall.
- **WHY:** Low-permeability basal clay traps high pore pressure during drawdown while removing water from the submerged toe strips passive buttressing weight; extrapolating linearly from small precursor slides masks abrupt 3D lateral-boundary yield thresholds.
- **PROOF:** Vajont Dam, 1960-1963 (Boon, Houlsby & Utili DEM study; ASDSO): after a 700,000 m3 precursor slide at elev. 645 m (Nov 4, 1960), drawing the reservoir down to 700.4 m (82 ft below crest) did not halt the Oct 9, 1963 collapse—over 400x larger—after slope creep accelerated to ~8 in/day by Oct 4. ([source](https://warwick.ac.uk/fac/sci/eng/research/grouplist/ground/geo/publications/geotechnique_vajoint_pre-print.pdf))

### `GEO-103` — urban_cavern_tunneling (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER interpret encountering stiffer Class III rock in a cavern crown surrounded by Class IV weathered rock as a benign safety margin without checking for steep-sided differential-weathering ridges
- **WHEN:** Excavating wide-span (18 m) NATM caverns through transitional saprolite and steeply dipping foliated gneiss beneath pressurized urban water mains
- **WHY:** A competent Class III rock core flanked by weak Class IV rock and near-vertical foliation forms an unanchored wedge/ridge whose entire 15,000-20,000-ton weight bears onto lattice-girder 'elephant feet' footings; a minor utility-pipe leak lubricating the rear discontinuity triggers instantaneous footing shear, cavern collapse, and lethal tunnel air-blast suction.
- **PROOF:** Pinheiros Metro Line 4 Forensic Back-Analysis (Tunnels & Tunnelling, Jan 12, 2007): Geologists logged Class III rock (RMR 44-48) in the crown flanked by Class IV rock (RMR 34-36), overlooking an undetected differential-weathering ridge lubricated by a cracked 700 mm pipe; 15,000-20,000 tons collapsed (0.85 m lattice girders + 35 cm shotcrete failed), killing 7 via air-blast suction. ([source](https://www.tunnelsandtunnelling.com/analysis/a-unique-metro-accident-in-brazil/))

### `GEO-110` — tailings_remedial_drainage (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER drill pressurized horizontal drains into the saturated toe of a high-stress upstream tailings dam without accounting for hydraulic fracturing and fines washout.
- **WHEN:** When retrofitting deep horizontal drains through starter-dam toe berms into loose, fine-grained saturated tailings under high overburden stress.
- **WHY:** Drilling water circulation across the transition from low-permeability berm fill into loose contractive tailings can lose return pressure, wash out fines, collapse the borehole around drill rods, and trigger localized mudflow piping that destabilizes the exact toe zone intended for reinforcement.
- **PROOF:** Feijao Dam I Expert Panel Report (Dec 2019): on June 11, 2018, drilling Deep Horizontal Drain DHP 15 to 83 m through the Starter Dam toe caused borehole pressure loss across the berm-tailings interface, loss of water recirculation, borehole collapse trapping the drill rod, mudflow of fines, and seepage 15 m away near the spillway, forcing grouting and abandonment. ([source](https://bdrb1investigationstacc.z15.web.core.windows.net/assets/Feijao-Dam-I-Expert-Panel-Report-ENG.pdf))

### `GEO-061` — hybrid_fem_mpm_tailings_runout (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER trigger the FEM-to-MPM handoff outside the narrow window between critical liquefaction depth and excessive mesh distortion.
- **WHEN:** Sequential hybrid Finite Element Method (FEM) to Material Point Method (MPM) modeling of seismic tailings dam liquefaction and runout.
- **WHY:** Transferring before liquefaction reaches a critical depth fails to fully trigger the failure mechanism in FEM, whereas transferring too late allows severe Lagrangian mesh distortion to corrupt stresses and kinematic fields before particle mapping.
- **PROOF:** Simulation of the 1978 Mochikoshi tailings dam failure in 'A hybrid Finite Element and Material Point Method for modeling liquefaction-induced tailings dam failures' demonstrated runout accuracy depends on hitting this optimal transfer window. ([source](http://arxiv.org/abs/2412.08040v1))

### `GEO-062` — post_liquefaction_residual_strength (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER model tailings dam flow-slide runout using only the initial liquefaction-induced strength reduction without subsequent strain-softening.
- **WHEN:** Predicting runout distance of liquefied tailings dams subjected to seismic flow failures in continuum/MPM simulations.
- **WHY:** Stopping strength degradation at the initial liquefaction threshold leaves excessive shear resistance in the mobilized tailings mass, systematically underpredicting runout distance compared to actual flow-slide behavior.
- **PROOF:** Back-analysis of the 1978 Mochikoshi tailings dam failure in 'A hybrid Finite Element and Material Point Method for modeling liquefaction-induced tailings dam failures' matched historical runout distances only when additional post-liquefaction strain-softening was included. ([source](http://arxiv.org/abs/2412.08040v1))

### `GEO-064` — tailings_dam_numerical_modeling (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER rely on standalone FEM for post-breach runout or standalone MPM for liquefaction initiation in tailings dam failure simulations.
- **WHEN:** Simulating the full lifecycle of a saturated tailings dam failure from seismic liquefaction triggering through large-deformation debris flow runout.
- **WHY:** Pure Lagrangian FEM suffers severe mesh distortion once large deformations begin, destroying numerical accuracy, whereas standalone MPM suffers from inaccurate stress distributions and boundary condition limitations that impair prediction of initial liquefaction triggering.
- **PROOF:** Comparative modeling of the 1978 Mochikoshi Tailings Dam failure in 'Modeling liquefaction-induced runout of a tailings dam using a hybrid finite element and material point method approach' established that sequential FEM-to-MPM hybridization is required to avoid each method's phase-specific breakdown. ([source](http://arxiv.org/abs/2404.15860v1))

### `GEO-067` — dam_breach_flood_uncertainty (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER assume near-dam breach parameters govern downstream inundation uncertainty or omit tailings yield-stress rheology variation in far-field breach modeling.
- **WHEN:** Running tailings dam-breach flood-hazard, maximum flow depth, and arrival-time uncertainty analyses across complex downstream terrain (e.g., HEC-RAS).
- **WHY:** Global sensitivity shifts spatially along the flow path: breach development parameters dominate near the dam, whereas non-Newtonian tailings yield stress governs flow depth and arrival time farther downstream, causing miscalibrated evacuation zones if rheology is fixed.
- **PROOF:** Global sensitivity maps in 'Metamodel-based methodology for uncertainty propagation and global sensitivity analysis of tailings dam-breach flows' (HEC-RAS v6.6 benchmark) revealed breach-parameter dominance near the dam shifting to yield-stress dominance farther downstream. ([source](http://arxiv.org/abs/2607.19296v1))

### `GEO-069` — heterogeneous_pore_pressure_liquefaction (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER evaluate Terzaghi's effective stress liquefaction criterion using single-point pore pressure measurements in low-permeability granular layers under dynamic loading.
- **WHEN:** Assessing shear-forced liquefaction onset in fluid-saturated granular or porous layers with relatively low internal permeability under dynamic loading.
- **WHY:** Low internal permeability causes spatially heterogeneous pore pressure fields during dynamic shearing, making point values unrepresentative of layer-scale failure; global loss of shear resistance instead occurs when the average pore pressure along a continuous internal surface equals applied normal stress.
- **PROOF:** Theoretical derivation and numerical simulations in 'A General Criterion for Liquefaction in Granular Layers with Heterogeneous Pore Pressure' proved failure requires average pore pressure along a continuous surface—not local point values—to match applied normal stress. ([source](http://arxiv.org/abs/1312.6422v1))

### `GEO-070` — probabilistic_liquefaction_hazard_mapping (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER rely solely on single-scenario conditional liquefaction maps or swap modal and mean magnitudes without checking unconditional ground-failure return-period maps.
- **WHEN:** Using regional or national liquefaction hazard maps for building-code screening, preliminary site assessment, or land-use risk policy.
- **WHY:** Single-scenario conditional maps (e.g., 2,475-year design event) suppress spatial hazard deviations that emerge under full unconditional return-period formulations, while substituting modal for mean earthquake magnitude systematically shifts computed liquefaction hazard across space.
- **PROOF:** Nationwide ~90 m U.S. National Liquefaction Hazard Maps (convolved with the 2023 NSHM) in 'U.S. National Liquefaction Hazard Maps and their Implications for Engineering Practice and Policy' demonstrated significant spatial deviations suppressed by conditional maps and sensitivity to modal vs. mean magnitude. ([source](http://arxiv.org/abs/2608.19137v1))

### `GEO-071` — upstream_tailings_dam_seismic_im (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER select earthquake records for dynamic upstream tailings dam deformation analysis using classical intensity measures that ignore structural frequency filtering.
- **WHEN:** Performing ground-motion selection for finite-element dynamic liquefaction and residual displacement analyses of upstream tailings dam cross-sections.
- **WHY:** Classical intensity measures fail to capture the spectral energy in the frequency band that the tailings dam embankment does not filter out, causing records with similar classical IM values to span outcomes from negligible deformation to global liquefaction failure.
- **PROOF:** Dynamic FEM analyses of an upstream tailings dam in 'A high-fidelity seismic intensity measure to assess dynamic liquefaction in tailings' showed classical IMs poorly predict residual displacements compared to an IM targeting unfiltered embankment frequency content. ([source](http://arxiv.org/abs/2204.11393v2))

### `GEO-074` — unfiltered_spectral_intensity_estimation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER estimate seismic displacement demand of a tailings dam from the full unfiltered power spectrum of an input seismic record.
- **WHEN:** When using power-spectral properties of ground-motion records for a priori screening prior to time-history deformation runs.
- **WHY:** The dam structure filters out portions of the seismic frequency content; displacement demand depends specifically on the intensity of frequency content not filtered by the dam, so unfiltered spectral metrics mispredict which records drive settlement.
- **PROOF:** arXiv paper "Screening of seismic records to perform time-history dynamic analyses of tailings dams: a power-spectral based approach" (2020-09-14) isolates only the intensity of frequency content not filtered by the dam to predict displacement demand. ([source](http://arxiv.org/abs/2009.06426v2))

### `GEO-076` — constitutive_model_misattribution (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER assume that changing the tailings constitutive model eliminates the validity of power-spectral displacement screening or fixes poor record selection.
- **WHEN:** When calibrating analytical or numerical dynamic deformation models of large tailings dams subjected to strong earthquakes.
- **WHY:** Validation across analytical and numerical models demonstrates that the semi-analytical spectral demand screening relationship is insensitive to the constitutive model used, meaning input spectral content rather than constitutive complexity governs screening.
- **PROOF:** arXiv paper "Screening of seismic records to perform time-history dynamic analyses of tailings dams: a power-spectral based approach" (2020-09-14) validates with analytical and numerical models that the spectral screening tool is insensitive to the constitutive model used. ([source](http://arxiv.org/abs/2009.06426v2))

### `GEO-077` — scalar_im_proxy_for_crest_settlement (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT treat compliance with Arias intensity, CAV, source-to-site distance, and duration alone as a guarantee of bounded crest settlement.
- **WHEN:** When specifying ground-motion selection criteria to represent in-situ seismicity for large tailings dams under strong earthquakes.
- **WHY:** Scalar time-domain and source IMs omit how the dam's dynamic filtering interacts with record frequency content, allowing compliant records to cause drastically different crest settlements up to global failure.
- **PROOF:** arXiv paper "Screening of seismic records to perform time-history dynamic analyses of tailings dams: a power-spectral based approach" (2020-09-14) reports that records compliant with IMs including PGA, AI, CAV, distance, and duration still produce insignificant damage up to global failure. ([source](http://arxiv.org/abs/2009.06426v2))

### `GEO-091` — tbm_tunneling_hydrogeology (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT raise TBM chamber face pressure blindly without monitoring piezometric hydraulic-fracture limits
- **WHEN:** Adjusting slurry or EPB chamber support pressures to counter groundwater inflows in weak strata
- **WHY:** Excessive face pressure can hydraulically fracture surrounding low-confinement ground, opening artificial recharge conduits around the shield that precipitate sudden pressure loss, water inrush, and shield jamming in squeezing ground.
- **PROOF:** TBM hydrogeological forensic protocols: analyzing piezometric drawdown and water chemistry identifies whether inrush recharge pathways were natural faults or induced hydraulic fractures triggered by over-pressurization of the excavation face. ([source](https://www.researchgate.net/publication/322128724_Effects_of_Water_Inrush_from_Tunnel_Excavation_Face_on_the_Deformation_and_Mechanical_Performance_of_Shield_Tunnel_Segment_Joints))

### `GEO-075` — unscreened_brute_force_dynamic_runs (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT default to brute-force suites of hundreds of full dynamic time-history runs before running a priori spectral record screening.
- **WHEN:** When evaluating seismic demand distributions for large upstream-raised tailings dams under compute and schedule constraints.
- **WHY:** Running hundreds of IM-compliant nonlinear time-history analyses is computationally expensive and time-consuming, whereas semi-analytical power-spectral screening predicts which records yield target displacement demand with far fewer runs.
- **PROOF:** arXiv paper "Screening of seismic records to perform time-history dynamic analyses of tailings dams: a power-spectral based approach" (2020-09-14) shows brute-force suites require large run counts that are expensive and time-consuming compared to semi-analytical spectral screening. ([source](http://arxiv.org/abs/2009.06426v2))

### `GEO-105` — rockburst_seismicity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER size dynamic rockburst support solely from split-tube lab bolt drop-tests, leave freshly blasted deep headings unshotcreted, or fire toe-only stope blasts that strand shrinking sill pillars
- **WHEN:** Advancing headings or stopes in high-horizontal-stress (k = 1.5-2.0) brittle rock (>200 MPa UCS) with yielding tendon support
- **WHY:** Lab drop-test rigs force ideal load transfer onto yielding bolts, whereas in-situ bursts eject small fragments past tendons or strip threads/plates below rated capacity; delaying rapid-set shotcrete or over-scaling past the blast break strips confinement and accelerates strainbursts, while toe-only stope shots isolate stressed 'coiled spring' crown pillars.
- **PROOF:** JSAIMM Deep Hard Rock Rockburst Review (SciELO, 2024): Notes field thread/plate failures occur below split-tube lab drop-test loads when small fragments eject around tendons; rapid shotcrete before bolting preserved shaft confinement, while toe-only blasting of a 30,000 t stope at 1,355 m depth created a sill pillar that triggered an Mw 1.5 crown burst (mitigated by underhand mining beneath 2 MPa cemented backfill). ([source](https://www.scielo.org.za/j/jsaimm/a/7n4JskJfNSpkwtVPzQBGr5x/?lang=en))

### `GEO-106` — rockburst_seismicity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER advance deep longwall or development faces within 100 m of major reverse faults without accounting for coseismic shear strain energy spikes and fault-cohesion degradation
- **WHEN:** Planning longwall face advance or roadway development approaching mapped thrust or reverse fault zones (<100 m) at >1,000 m depth
- **WHY:** As mining distance Dm to a fault shrinks, excavation-induced stress redistribution concentrates shear strain energy (Es) directly at the working face and reduces normal clamping stress across the fault; lower fault cohesion amplifies coseismic slip energy release by orders of magnitude, unleashing regional fault-slip bursts across hundreds of meters of roadway.
- **PROOF:** Scientific Reports Fault-Slip Study (PMC12044057, PyLith 4.0.0 FEM on Yuejin F16 fault): Approaching <100 m from the F16 reverse fault on LW25110 triggered a 9e7 J (M 2.7) coal burst damaging 362 m of roadway (with Polish >1,150 m fault-slip reaching 2.84e9 J, M 4.2); decreasing face distance Dm and lower fault cohesion sharply concentrate coseismic shear strain energy Es at the face. ([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC12044057/))

### `GEO-116` — dam_abutment_geology (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT blast open exploratory tunnels into swelling mica schist dam abutments or found concrete gravity wings on water-slaking conglomerate without deep rock coring.
- **WHEN:** West-abutment borings stop at 14-16 ft, crews blast a 30-ft open tunnel into expanding schist ("heavy ground"), and hillside talus remains unstripped before concrete pours.
- **WHY:** Blasting fractures fissile schist and atmospheric exposure triggers swelling, priming a dormant paleolandslide; once reservoir permeation collapses the east abutment, the sudden 40-ft drawdown and central-block tilt shear open the opposing slaking sandstone abutment.
- **PROOF:** St. Francis Dam, March 12, 1928 (Geo-Institute 2025 / Rogers 1995): east abutment sat on a dormant Pelona schist paleolandslide penetrated by a blasted 30-ft open drift and west abutment on friable sandstone; reservoir level began dropping at ~8 PM via uplift before the 11:57 PM east-abutment failure left only the central tombstone block. ([source](https://www.geoinstitute.org/news/jazz-age-geotechnical-engineering-part-6-case-study-st-francis-dam-failure))

### `GEO-084` — nugget_effect_stope_dilution (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER project mill-head gold grades directly from unadjusted block models in extreme nugget-effect epithermal deposits without tight stope-dilution controls and bulk-sample reconciliation.
- **WHEN:** When designing underground stopes, grade-control sampling grids, and mill-feed reconciliation protocols for coarse-gold or nugget-effect epithermal deposits.
- **WHY:** Extreme nugget effects skew small-core assays while stope overbreak adds zero-grade wall rock; even modest unmodeled dilution sharply depresses mill head grade and recoverable ounces per tonne, compressing operating margins beneath fixed-cost debt service.
- **PROOF:** At Pretium Resources' high-grade epithermal Brucejack Mine (Valley of the Kings, British Columbia), extreme nugget-effect gold distribution made ore-grade reconciliation, unexpected mining dilution, and strict stoping discipline critical operational variables required to prevent mill-head grades from diverging below reserve block models. ([source](https://cmic-footprints.laurentian.ca/sites/default/files/mcleish_2016smc_mcgill_university_phd_british_columbia_canada_other_mineral_deposit_types_epithermal_au.pdf))

### `GEO-100` — tbm_face_stability (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT operate an Earth Pressure Balance (EPB) TBM with a partially full, unpressurized working chamber when tunneling through erratically weathered granite
- **WHEN:** Driving large-diameter urban EPB TBMs where fresh granite corestones abruptly transition into cohesionless, saturated decomposed granite pockets
- **WHY:** Incomplete feldspar kaolinitisation leaves decomposed granite granular and cohesionless beneath sound granite arches; an unpressurized EPB chamber over-excavates hidden soft pockets under the rock bridge, creating subsurface cavities that progressively ravel upward and erupt as delayed fatal sinkholes weeks after the shield has passed.
- **PROOF:** Babendererde, Hoek, Marinos & Cardoso (2004): Two 8.7 m Herrenknecht EPB TBMs on Metro do Porto Line C suffered 3 surface collapses in the first 400 m; the fatal Jan 12, 2001 collapse killing a resident occurred nearly 1 month after TBM passage (Dec 16-18, 2000), fixed only by adding a pressurized bentonite-slurry Active Support System. ([source](https://static.rocscience.cloud/assets/resources/learning/hoek/2004-Geological-Risk-in-the-Use-of-TBMs-in-Heterogeneous-Rock-Masses.pdf))

### `GEO-117` — subterranean_borehole_inundation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT spud or advance an offshore or lacustrine oil borehole above a productive salt dome without reconciling surface triangulation coordinates against underground mine maps.
- **WHEN:** A floating drilling barge advances a 14-in borehole under a state mineral lease overlapping active multi-level salt workings and the drill tip jams at mine depth.
- **WHY:** Freshwater lake inflow through even a 14-in borehole rapidly dissolves surrounding halite walls exponentially, converting the puncture into a widening vortex that swallows surface rigs, barges, and lakeside land while reversing connecting canals.
- **PROOF:** Lake Peigneur / Jefferson Island Salt Mine, Nov 20, 1980 (Louisiana Endowment for the Humanities / 64 Parishes): Texaco and Wilson Brothers mis-triangulated a State Lease 124 rig and punctured the Diamond Crystal salt mine, draining the 10-ft freshwater lake into a 150-ft waterfall, reversing the Delcambre Canal, swallowing 65 acres, and driving $45M + $12M legal settlements. ([source](https://64parishes.org/entry/lake-peigneur-drilling-accident))

## Tier B — Behavioral, Cognitive & Social Mechanics (1)

### `GEO-104` — deep_excavation_support (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave unverified diaphragm-wall panel joints or improvised boulder-bypass overcuts ungrouted when excavating deep shafts beneath water-bearing sand and gravel
- **WHEN:** Constructing deep (26 m) slurry-trench diaphragm walls through boulder-bearing alluvial strata adjacent to historic masonry structures
- **WHY:** Bypassing an obstructed grab panel leaves a localized unsealed hydraulic window in the diaphragm wall; under dewatering gradients, groundwater jets through the gap and progressively pipes fine sand out from beneath adjacent foundations until an unseen subterranean cavity triggers sudden building collapse.
- **PROOF:** ENR Forensic Trial Report on Cologne Historical Archive Collapse (March 3, 2009): Prosecutors linked the collapse into the 26 m deep North-South subway excavation pit to faulty construction of a diaphragm wall panel allowing groundwater piping beneath the 6-story archive, killing 2 and causing ~$1.1 billion in structural and archival damage. ([source](https://www.enr.com/articles/43934-trial-begins-in-2009-fatal-collapse-in-cologne-germany))
