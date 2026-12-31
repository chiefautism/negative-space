# Oil & Gas, Offshore & Pipelines (`79` constraints)

> Well blowouts, H2S olfactory fatigue, CUI corrosion, water hammer & hydrates  
> Pillar: [Engineering, Hardware & Physical World](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (66)

### `OIL-001` — blowout_preventer_mechanics (`PRIMARY`)
- **DON'T:** Do NOT assume a closed-in drill pipe stays straight and centered inside a subsea Blowout Preventer (BOP) when high internal-to-external differential pressure develops, nor assume standard blind shear rams can sever pipe under those conditions.
- **WHEN:** Shutting in an offshore oil/gas well during a kick when annular preventers/pipe rams seal the annulus while reservoir flow pressurizes a top-closed drill pipe.
- **WHY:** Even heavy drill pipe contains minute, invisible bends whose outward side has slightly greater length and surface area; high internal-vs-external differential pressure exerts a larger force on the longer side ("effective compression"), buckling the pipe off-center beyond the cutting reach of blind shear ram blades.
- **PROOF:** US CSB investigation of the April 20, 2010 Deepwater Horizon (Macondo Prospect) blowout: sealing the annular space while reservoir pressure built inside the top-closed drill pipe created differential pressure that buckled the pipe off-center via effective compression, pushing it outside the blind shear ram blades' reach and causing an 87-day, 5-million-barrel spill. ([source](https://www.youtube.com/watch?v=FCVCOWejlag))

### `OIL-005` — live_leak_intervention_hazards (`PRIMARY`)
- **DON'T:** Do NOT strip insulation from, poke with pike poles or hooks, erect scaffolding underneath, or attempt a temporary clamp on a leaking, corroded high-temperature hydrocarbon pipe while the process unit remains online without an isolation valve.
- **WHEN:** Responding to a hydrocarbon leak on an insulated, high-temperature (e.g., 640°F) refinery line that has no upstream shut-off valve and suspected wall thinning.
- **WHY:** A corroded pipe wall near failure has minimal mechanical margin; poking or pulling insulation moves the pipe and can puncture the weakened wall directly above workers and scaffolding, causing an immediate uncontrolled release and ignition of hot combustible vapor.
- **PROOF:** US CSB investigation of the August 6, 2012 Chevron Richmond Refinery crude unit fire: operators found a leak on an 8-inch insulated 640°F light gas oil line (Number 4 sidecut) with no shut-off valve to the distillation tower; while keeping the unit running to install a clamp, firefighters used a pike pole and hooks to pull insulation while workers erected scaffolding below, puncturing the thinned pipe and triggering a massive vapor cloud fire. ([source](https://www.youtube.com/watch?v=QiILbGbk8Qk))

### `OIL-006` — mechanical_integrity_inspection_tracking (`PRIMARY`)
- **DON'T:** Do NOT leave a pipe segment uninspected in subsequent turnaround cycles or fail to execute a documented replacement recommendation after enhanced inspection reveals accelerated corrosion thinning.
- **WHEN:** Tracking piping segments previously flagged with accelerated wall thinning during enhanced corrosion inspections.
- **WHY:** Dropping a known degraded segment from follow-up inspections and failing to close out replacement recommendations allows progressive wall loss to continue unmonitored until rupture.
- **PROOF:** US CSB Chevron Richmond Refinery (2012) investigation: after Chevron's 2002 Salt Lake City failure, an enhanced inspection at Richmond identified accelerated thinning in the exact Number 4 sidecut segment that would fail in 2012 and recommended replacement, yet replacement never occurred and that segment was never inspected again. ([source](https://www.youtube.com/watch?v=QiILbGbk8Qk))

### `OIL-031` — deepwater_riser_collapse (`PRIMARY`)
- **DON'T:** DO NOT leave a deepwater marine riser connected between the seafloor wellhead and a burning mobile offshore drilling unit during an uncontrolled blowout.
- **WHEN:** Deepwater exploratory drilling or temporary well abandonment in ~5,000 feet of water when hydrocarbons enter the marine riser and ignite onboard.
- **WHY:** Hydrocarbons travel up the 5,000-foot marine riser to fuel the surface fire until the rig capsizes and sinks; as the rig descends, the attached riser collapses and fractures near the seafloor, converting a surface fire into an uncontrolled subsea oil and gas discharge.
- **PROOF:** In re Oil Spill by the Oil Rig "Deepwater Horizon" in the Gulf of Mexico (E.D. La. 2016) — Macondo Well blowout where hydrocarbons traveled up the 5,000-foot marine riser to fuel the fire and the riser collapsed and fractured near the seafloor as the rig capsized and sank. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-032` — opa_moratorium_economic_loss (`PRIMARY`)
- **DON'T:** DO NOT rely on Oil Pollution Act (OPA) strict liability to recover offshore economic losses caused by a post-spill federal drilling moratorium.
- **WHEN:** Claimants seeking economic-loss damages under 33 U.S.C. § 2702(a), (b)(2)(E) against a blowout responsible party after post-spill federal offshore drilling or permitting moratoria.
- **WHY:** Under Judge Barbier's OPA Test Case ruling, a responsible party is not liable under 33 U.S.C. § 2702(a), (b)(2)(E) for economic losses resulting from the federal government's post-spill offshore drilling moratorium, resulting in dismissal of moratoria/permitoria claims.
- **PROOF:** In re Oil Spill by the Oil Rig "Deepwater Horizon" in the Gulf of Mexico (E.D. La. 2016) — Order granting BP's motion to dismiss OPA Test Case Moratoria/Permitoria economic-loss claims under 33 U.S.C. § 2702(a), (b)(2)(E). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-033` — hurricane_jackup_wreckage_drift (`PRIMARY`)
- **DON'T:** DO NOT assume standard hurricane make-fast and evacuation procedures prevent a jack-up rig from shearing off its legs and drifting across subsea pipeline corridors.
- **WHEN:** Self-elevating jack-up drilling units stationed in Gulf of Mexico blocks during major hurricanes where subsea pipelines traverse nearby lease blocks.
- **WHY:** Extreme hurricane forces can shear the barge free just below the hull, leaving leg stubs on site while the 16.1-million-pound hull drifts ~100 miles across pipeline corridors and sinks undetected for six months despite NOAA, USCG, and survey searches, creating hidden allision hazards for pipelines and vessels.
- **PROOF:** In re the Complaint of ENSCO Offshore Co. (S.D. Tex. 2014) — ENSCO 74 broke free of its legs in South Marsh 149 during Hurricane Ike, drifted ~100 miles across East Cameron pipeline blocks, remained lost for six months despite NOAA and USCG searches, and caused the M/V SATILLA allision. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-034` — pipeline_allision_proof_burden (`PRIMARY`)
- **DON'T:** DO NOT file maritime allision claims against a storm-displaced rig owner based solely on the wreck's general drift trajectory across pipeline blocks.
- **WHEN:** Offshore pipeline operators asserting damage claims in a rig owner's 46 U.S.C. § 30501 limitation-of-liability proceeding after a hurricane breaks the rig loose.
- **WHY:** If the pipeline operator cannot produce evidence proving the drifting rig actually made physical contact with and damaged its specific pipeline segments, the rig owner can move for summary judgment to defeat allision liability.
- **PROOF:** In re the Complaint of ENSCO Offshore Co. (S.D. Tex. 2014) — ENSCO moved for summary judgment against Sea Robin Pipeline Co. on the ground that Sea Robin could not prove ENSCO 74 allided with its pipelines in East Cameron Blocks 300, 315, 317, and 334. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-035` — offshore_pipeline_anti_indemnity (`PRIMARY`)
- **DON'T:** DO NOT assume unmanned offshore gas transmission pipeline platforms are automatically exempt from state oilfield anti-indemnity statutes.
- **WHEN:** Interstate natural gas transmission pipeline operators contracting maintenance (e.g., painting or sandblasting) on Gulf of Mexico platforms receiving producer gas.
- **WHY:** Even when a transmission company owns no wells and conducts no drilling or completion, unmanned platforms tied directly to transporting gas from offshore wells or plant tailgates may still fall under Louisiana's oilfield anti-indemnity statute, causing summary judgment upholding indemnity clauses to be reversed.
- **PROOF:** Transcontinental Gas Pipe Line Corp. v. Transportation Insurance (5th Cir. 1992) — Fifth Circuit reversed summary judgment for Transco and remanded to determine whether Louisiana's anti-indemnity statute barred indemnity in a painting/sandblasting contract for unmanned Gulf platforms. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-036` — offshore_snubbing_vicarious_liability (`PRIMARY`)
- **DON'T:** DO NOT rely on ultrahazardous-activity strict liability to hold an offshore platform owner vicariously liable for a contractor's snubbing accident, nor exercise step-by-step supervision if preserving contractor immunity.
- **WHEN:** High-pressure well-snubbing operations performed by an independent contractor on a fixed offshore gas platform under Fifth Circuit and Louisiana law.
- **WHY:** Courts treat snubbing as a form of drilling rather than an ultrahazardous activity as a matter of law; therefore, the platform owner avoids vicarious liability for contractor injuries unless the principal exercises direct, step-by-step supervision over how the contractor accomplishes the work.
- **PROOF:** Romero v. Mobil Exploration (W.D. La. 1989) — Summary judgment granted to Mobil on claims arising from Otis Engineering's snubbing operation because snubbing is a form of drilling, is not ultrahazardous as a matter of law, and Mobil lacked step-by-step operational control. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-037` — reboiler_relief_vent_isolation (`PRIMARY`)
- **DON'T:** DO NOT cut off or isolate an active hydrocarbon fractionation reboiler from its pressure-relief vent path.
- **WHEN:** Operation or maintenance of pressurized hydrocarbon fractionation units (such as propylene fractionation reboilers) connected to pressure-relief vent systems.
- **WHY:** Isolating a reboiler from its pressure-relief vent eliminates its overpressure protection path, allowing internal pressure to climb unchecked until the equipment ruptures and triggers a catastrophic plant explosion.
- **PROOF:** Higgins v. Williams Energy Partner, L.P. (La. Ct. App. 2018) — June 13, 2013 Williams Olefins Geismar plant explosion caused when a reboiler in the propylene fractionation area was improperly cut off from its pressure-relief vent, over-pressurized, and ruptured. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-038` — daywork_owner_bop_mud_liability (`PRIMARY`)
- **DON'T:** DO NOT assume a day-work drilling contractor's on-site toolpusher and driller shield the well owner from blowout liability when the owner controls BOP and drilling-mud specifications.
- **WHEN:** Gas well completion operations under a day-work drilling contract where the well owner retains responsibility for specifying blowout preventers and drilling mud.
- **WHY:** When completion gas goes out of control and ignites, the well owner can be held directly negligent—despite the drilling contractor staffing every eight-hour tower with a driller and toolpusher—for failing to specify an adequate blowout preventer or furnish drilling mud of proper weight and consistency.
- **PROOF:** Pan American Petroleum Corp. v. Like (Wyo. 1963) — $186,748.95 verdict against well owner Pan American after a completion gas blowout and fire injured contractor driller Like on theories that Pan American failed to specify an adequate BOP and proper drilling mud. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-039` — above_water_creek_pipeline_span (`PRIMARY`)
- **DON'T:** DO NOT route a crude oil gathering pipeline across an active creek channel suspended just above the water surface on bank H-braces instead of burying it beneath the channel bed.
- **WHEN:** Small-diameter crude oil gathering lines crossing flood-prone creeks where bank supports hold the pipe just above normal water level.
- **WHY:** An unburied span suspended one foot above the creek on H-braces set 12 feet back from the waterline sits directly in the hydrodynamic impact zone of rising floodwaters, leading to line rupture and long-range crude oil contamination across downstream rivers, wildlife refuges, and lakes.
- **PROOF:** Total Petroleum, Inc. v. United States (Ct. Cl. 1987) — 4-inch gathering line suspended one foot above Caddo Creek on bank H-braces ruptured during a 1984 flood, spilling ~1,000 barrels of crude oil through the Washita River and Tishomingo National Wildlife Refuge into Lake Texoma. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-040` — cwa_act_of_god_cleanup_bar (`PRIMARY`)
- **DON'T:** DO NOT expect Clean Water Act "act of God" cleanup-cost reimbursement when an unburied, flood-exposed pipeline crossing ruptures during severe flooding.
- **WHEN:** Pipeline operators suing under 33 U.S.C. § 1321(i)(1) to recover spill cleanup costs after an unusually heavy flood ruptures an above-water pipeline crossing.
- **WHY:** Because the line's exposed above-water placement contributes to its vulnerability to flood rupture, the discharge is not caused "solely by an act of God" as a matter of law, resulting in summary judgment denying federal cleanup-cost recovery.
- **PROOF:** Total Petroleum, Inc. v. United States (Ct. Cl. 1987) — Court of Claims granted summary judgment to the United States under 33 U.S.C. § 1321(i)(1), rejecting Total Petroleum's act-of-God claim for cleanup costs from its ruptured Caddo Creek gathering line. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-041` — maritime_economic_loss_rule (`PRIMARY`)
- **DON'T:** DO NOT expect to recover pure economic losses in maritime limitation proceedings when a sunken rig damages a third party's subsea pipeline rather than your own physical property.
- **WHEN:** Third-party offshore producers suffering revenue or throughput interruptions after a hurricane-displaced jack-up rig sinks onto midstream subsea pipelines owned by other companies.
- **WHY:** Under the maritime economic-loss rule, claimants lacking physical damage to their own property are precluded from recovering purely economic losses caused by wreckage settling atop pipelines owned by third parties (such as midstream pipeline operators), warranting summary judgment dismissal.
- **PROOF:** In Re the Complaint of Pride Offshore, Inc. (S.D. Tex. 2011) — Court granted Pride Offshore's summary judgment motion under the economic-loss rule against Century Exploration after Hurricane Ike sank the PRIDE WYOMING onto pipelines owned by Williams Companies and Tennessee Gas Pipeline Company. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-042` — unburied_coastal_pipeline_strike (`PRIMARY`)
- **DON'T:** DO NOT allow a shallow-water coastal natural gas pipeline designated for burial to remain exposed on the seabed in active commercial fishing waters.
- **WHEN:** Natural gas pipelines routed in shallow nearshore coastal waters (~0.5 mile offshore) frequented by commercial fishing vessels.
- **WHY:** An unburied high-pressure gas line sitting exposed on the seafloor where it was supposed to be buried can be struck and ruptured when a fishing vessel backs over it, releasing gas that engulfs the vessel in a fatal fireball.
- **PROOF:** Gough v. Natural Gas Pipeline Co. of America (5th Cir. 1993) — Fishing vessel F/V Northumberland backed over an unburied natural gas pipeline ~0.5 mile off the Texas coast near Sabine Pass, triggering a fireball that killed 11 of 14 crewmen. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-043` — limitation_nonpreclusion_chart_fault (`PRIMARY`)
- **DON'T:** DO NOT assume an earlier limitation-proceeding finding that a pipeline owner was solely at fault binds a later jury against assigning contributory fault to a vessel captain who ignored navigation charts.
- **WHEN:** General maritime law personal-injury and emotional-distress suits following a coastal pipeline strike after an earlier limitation-of-liability ruling.
- **WHY:** An earlier sole-fault finding against the pipeline owner in a limitation proceeding is not automatically binding in the captain's subsequent damages suit; a jury may still assess 35% contributory fault where the captain fished the waters repeatedly without consulting navigation charts, and emotional-distress damages remain conditioned on physical impact and remittitur.
- **PROOF:** Gough v. Natural Gas Pipeline Co. of America (5th Cir. 1993) — Fifth Circuit affirmed 35% contributory fault against Captain Gough despite an earlier limitation-proceeding finding that NGP was solely at fault, and ordered remittitur of his $2 million award. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-044` — intermediate_casing_cementing (`PRIMARY`)
- **DON'T:** DO NOT continue deep drilling past intermediate casing when cement circulation fails to reach the planned top without resolving the uncemented upper annulus.
- **WHEN:** Drilling deeper (~8,350 ft) after attempting to circulate cement from bottom of ~3,600 ft intermediate casing to ground surface where circulation stalls at 1,140 ft below surface.
- **WHY:** Failure of cement circulation to rise above 1,140 ft below ground surface leaves the upper interval behind the intermediate casing uncemented; encountering large natural gas volumes at ~8,350 ft caused a blowout requiring $109,136.93 in extra well-control labor.
- **PROOF:** Anderson-Prichard Oil Corp. v. Parker (10th Cir. 1957-05-16): intermediate casing (~3,600 ft) cement circulation stopped 1,140 ft below ground surface prior to a natural gas blowout at ~8,350 ft. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-045` — drilling_contract_risk_allocation (`PRIMARY`)
- **DON'T:** NEVER assume operator-obligated casing cementing automatically shifts blowout-control costs onto the operator when the written drilling contract allocates condition risks to the contractor.
- **WHEN:** Operating under a written drilling contract where casing installation and cementing belong to the operator, yet natural gas causes a blowout during drilling.
- **WHY:** Even after bringing the well under control and completing it as a producer, disputes over whether blowout conditions fell within contractor-assumed risk create contested liability between $109,136.93 in contractor blowout services and a $157,789.79 operator counterclaim, inviting directed-verdict appeals.
- **PROOF:** Anderson-Prichard Oil Corp. v. Parker (10th Cir. 1957-05-16): defendant sought a directed verdict claiming plaintiff assumed the risk of blowout conditions despite defendant's cementing obligation. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-046` — iadc_footage_contract_revisions (`PRIMARY`)
- **DON'T:** NEVER rely on standard July 1998 IADC footage drilling contract risk-allocation defaults without auditing how party-negotiated revisions alter total-well-loss exposure.
- **WHEN:** Contracting as a drilling contractor under the standard-form IADC footage drilling contract (July 1998 revision) as modified by custom party revisions.
- **WHY:** Custom revisions to standard IADC footage clauses can shift blowout and total-loss responsibility onto the contractor; after the Kenaf Industries Unit No. 1 Well blew out, a bench trial rejected the contractor's claims and held it liable for nearly $2 million.
- **PROOF:** Cleere Drilling Co. v. Dominion Exploration & Production, Inc., 351 F.3d 642 (5th Cir. 2003): contractor held liable for almost $2 million under party-revised July 1998 IADC footage contract. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-047` — blowout_loss_categorization (`PRIMARY`)
- **DON'T:** DO NOT treat blowout and total-well-loss damages as a single undifferentiated liability bucket when drafting or litigating revised IADC drilling contracts.
- **WHEN:** Adjudicating or reserving post-blowout damages across multiple loss types between contractor and operator under a revised IADC footage drilling contract.
- **WHY:** Contractual responsibility splits independently across several distinct categories of resulting losses and damages, causing appellate courts to fracture monolithic trial awards—affirming in part, reversing in part, vacating in part, and remanding.
- **PROOF:** Cleere Drilling Co. v. Dominion Exploration & Production, Inc., 351 F.3d 642 (5th Cir. 2003): Northern District of Texas judgment on multiple categories of blowout losses affirmed in part, reversed in part, vacated in part, and remanded. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-048` — blowout_counterclaim_exposure (`PRIMARY`)
- **DON'T:** DO NOT initiate contractor collection litigation over blowout-damaged wells without modeling operator total-loss counterclaim liability exceeding the drilling fee.
- **WHEN:** A drilling contractor sues the operator for unpaid footage fees or blowout-control services following a well blowout under a written drilling contract.
- **WHY:** Filing affirmative claims invites devastating operator counterclaims that can eclipse the contractor's recovery: Dominion counterclaimed to win nearly $2 million while Cleere's claims were rejected, and Parker faced a $157,789.79 counterclaim against a $191,990.58 drilling fee.
- **PROOF:** Cleere Drilling Co. v. Dominion Exploration & Production, Inc., 351 F.3d 642 (5th Cir. 2003) (plaintiff-counterdefendant lost claims and suffered ~$2M counterclaim judgment); Anderson-Prichard Oil Corp. v. Parker (10th Cir. 1957) ($157,789.79 counterclaim). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-049` — ocs_workers_compensation_jurisdiction (`PRIMARY`)
- **DON'T:** NEVER file a state workers' compensation suit or rely on the Davis twilight-zone doctrine for offshore drilling injuries on the Outer Continental Shelf.
- **WHEN:** A worker is injured during offshore drilling operations on the Outer Continental Shelf (e.g., 30 miles offshore in the Gulf of Mexico).
- **WHY:** Federal law (43 U.S.C.A. § 1331 et seq.) extends the Longshoremen's and Harbor Workers' Compensation Act (33 U.S.C.A. § 901 et seq.) as the exclusive remedy on the OCS, allowing employers and insurers to defeat state-court jurisdiction ratione materiae and secure dismissal.
- **PROOF:** Crooks v. American Mutual Liability Insurance Co., 175 So.2d 875 (La. Ct. App. 3d Cir. 1965): Louisiana compensation suit for injury 30 miles offshore dismissed for lack of subject-matter jurisdiction. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-050` — ocs_pipeline_federal_jurisdiction (`PRIMARY`)
- **DON'T:** DO NOT assume Outer Continental Shelf natural-resource pipeline transport disputes escape federal district court original jurisdiction under OCSLA.
- **WHEN:** A case or controversy arises out of or in connection with OCS operations for exploring, developing, removing, or transporting natural resources by pipeline.
- **WHY:** 43 U.S.C.A. § 1333(b) expressly confers original jurisdiction on U.S. district courts over OCS pipeline-transport controversies, with statutory venue fixed in the judicial district where any defendant resides or may be found or in the nearest adjacent state's judicial district.
- **PROOF:** 43 U.S.C.A. § 1333(b) as quoted in Crooks v. American Mutual Liability Insurance Co., 175 So.2d 875 (La. Ct. App. 3d Cir. 1965). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-051` — refinery_piping_statute_of_repose (`PRIMARY`)
- **DON'T:** NEVER assume personal-injury claims against an EPC contractor for defective refinery piping and heat-exchanger installations remain viable until an explosion occurs.
- **WHEN:** Workers are injured in a petroleum refinery fire or explosion allegedly caused by negligent design, manufacture, and installation of process units (e.g., pre-heater/heat exchanger 6E-10 and associated valves and piping) beyond a 10-year repose window.
- **WHY:** Ten-year real-property improvement statutes of repose such as Mississippi Code Annotated § 15-1-41 (1972) bar suits against the design-build contractor via summary judgment, even when plaintiffs contest legislative shortening of the period or raise Fourteenth Amendment challenges.
- **PROOF:** Smith v. Fluor Corp., 514 So.2d 1227 (Miss. 1987): consolidated injury suits over December 26, 1983 Amerada Hess Black Creek Petroleum Refinery explosion barred at summary judgment under MCA § 15-1-41. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-052` — process_equipment_improvement_classification (`PRIMARY`)
- **DON'T:** DO NOT rely on 'defectively manufactured' product-liability phrasing to exempt installed refinery heat exchangers, valves, and piping from real-property improvement repose statutes.
- **WHEN:** Pleading claims or evaluating contractor exposure for refinery explosions involving permanently installed process equipment (such as pre-heater/heat exchanger 6E-10 and associated valves and piping).
- **WHY:** Even where injured refinery workers explicitly allege negligent and defective 'manufacture' alongside design and installation of unit 6E-10 and its valves and piping, the trial court still treated the installation as an improvement to real property barred by MCA § 15-1-41.
- **PROOF:** Smith v. Fluor Corp., 514 So.2d 1227 (Miss. 1987): allegations that Fluor 'negligently and defectly designed, manufactured and installed' unit 6E-10 and associated valves/piping were dismissed on summary judgment. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-053` — gas_pipeline_explosion_liability (`PRIMARY`)
- **DON'T:** DO NOT assume pleading negligence, manufacturing defect, failure to warn, and express warranty across the pipeline supply chain guarantees surviving summary judgment after a gas pipeline explosion.
- **WHEN:** A roustabout/backhoe contractor's employee is injured when a gas pipeline system on which he is working explodes and sues the pipe manufacturer, supply distributor, and drilling company.
- **WHY:** Even when an injured pipeline worker joins the material manufacturer (Ciba-Geigy), supply house (Misco-United Supply), and drilling operator (Graves Drilling) under four distinct tort and warranty theories, a trial court can enter summary judgment for every defendant, forcing an all-out appeal.
- **PROOF:** Mays v. Ciba-Geigy Corp., 233 Kan. 38, 661 P.2d 348 (Kan. 1983): trial court entered summary judgment in favor of each defendant following a gas pipeline system explosion injuring a Doc's Backhoe and Roustabout Service employee. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-054` — h2s_liability_insurance_coverage (`PRIMARY`)
- **DON'T:** NEVER assume Workers' Compensation death benefits or Employers Liability insurance will shield an oilfield operator from intentional-tort defense costs after an H2S fatality.
- **WHEN:** When an oilfield worker is killed by hydrogen sulfide byproduct fumes on a job lacking proper training, safety equipment, procedures, or preventive measures.
- **WHY:** Even after the deceased worker's estate collects Workers' Compensation death benefits, it can sue the employer for Parret intentional tort and ultrahazardous activity, prompting the carrier to disclaim defense and indemnity via declaratory judgment because standard Workers' Comp and Employers Liability policies exclude intentional torts.
- **PROOF:** CompSource Oklahoma v. L & L Construction, Inc., 207 P.3d 415 (Okla. Civ. App. 2008) (Terry L. DeBuhr killed by H2S byproducts; co-defendant A-Mac Oilfield Pipe Inspection, Inc.; estate sued under Parret v. Unicco Service Co. after receiving workers' comp death benefits, and CompSource sought declaratory judgment denying duty to defend or indemnify). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-055` — sour_gas_severance_taxation (`PRIMARY`)
- **DON'T:** DO NOT classify reservoir hydrogen sulfide converted into elemental sulfur as an untaxed non-mineral or purely manufactured byproduct outside oil-and-gas severance tax.
- **WHEN:** When sour gas containing dissolved/gaseous H2S is produced from soil or water and catalytically converted into disparate elemental sulfur for sale or commercial use.
- **WHY:** Because H2S exists in situ as a gas rather than a solid mineral, its extraction falls within statutory excise taxes on producing or severing oil or gas (e.g., Fla. Stat. § 211.02(1)), and downstream catalytic conversion into sulfur—analogous to refining gasoline from crude—does not exempt the severed H2S from gas severance taxation.
- **PROOF:** Ago, Florida Attorney General Report (May 3, 1984) (advising Fla. Dept. of Revenue that H2S gas severed from soil or water and catalytically converted to sulfur is taxable under Part I, Ch. 211, § 211.02(1), Fla. Stat.). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-056` — blowout_litigation_discovery (`PRIMARY`)
- **DON'T:** NEVER assume internal kickback investigations or dual-capacity witnesses can be shielded from pretrial discovery during multi-party gas-well blowout litigation.
- **WHEN:** When well operators, working-interest owners, and third-party equipment suppliers litigate catastrophic gas-well blowout causation across consolidated suits.
- **WHY:** Appellate courts can issue writs of mandamus vacating trial-court protective orders that block discovery into internal kickback probes and dual-capacity experts, exposing vendor-operator procurement irregularities and technical evaluations to over a hundred adverse parties.
- **PROOF:** Axelson, Inc. v. McIlhany, 798 S.W.2d 550 (Tex. 1990) (Key Well 1-11 blowout in Wheeler County, uncontrolled for >1 year; >100 parties including Apache, El Paso Exploration, Sooner Pipe & Supply, Hydril, Babcock & Wilcox, and Axelson; Texas Supreme Court conditionally granted mandamus vacating orders denying discovery of a kickback investigation and dual-capacity witnesses). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-057` — offshore_hurricane_rig_drift (`PRIMARY`)
- **DON'T:** NEVER treat standard jack-up rig hurricane lockdown and evacuation procedures as sufficient to protect nearby offshore pipeline corridors from adrift-rig impacts.
- **WHEN:** When a self-elevating jack-up drilling unit is stationed on the Gulf of Mexico shelf during a major hurricane near subsea transmission pipeline blocks.
- **WHY:** Extreme storm surge and wave loading can shear a jack-up barge free of its legs just below the hull, sending a 16.1-million-pound vessel drifting roughly 100 miles across multiple OCS pipeline blocks before sinking—crossing subsea lines, causing multi-block pipeline damage claims, and leaving an unlocated submerged wreck hazard.
- **PROOF:** In re the Complaint of ENSCO Offshore Co. (S.D. Tex. Mar. 26, 2014) (ENSCO 74 at South Marsh 149 broke free of its legs below the barge during Hurricane Ike despite hurricane procedures, drifted ~100 miles across East Cameron Blocks 300, 315, 317, and 334 over Sea Robin's pipeline, sank in High Island 241A, and was struck 6 months later by M/V SATILLA). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-058` — subsea_pipeline_allision_forensics (`PRIMARY`)
- **DON'T:** NEVER defer post-hurricane subsea pipeline corridor surveys or wreck-drift reconstruction when an adjacent offshore drilling rig goes missing after a storm.
- **WHEN:** When a storm-displaced offshore rig disappears across pipeline blocks and remains unlocated for months before third-party vessel allision reveals its resting site.
- **WHY:** Without timely physical or acoustic evidence linking the missing rig's drift track to specific pipeline damage, the rig owner can move for summary judgment in a maritime limitation-of-liability action (46 U.S.C. § 30501 et seq.) arguing the pipeline operator cannot prove the rig actually allided with its line.
- **PROOF:** In re the Complaint of ENSCO Offshore Co. (S.D. Tex. Mar. 26, 2014) (ENSCO 74 was missing for six months despite NOAA, USCG, and C & C Technologies searches until M/V SATILLA allided with it on March 6, 2009; ENSCO moved for summary judgment claiming Sea Robin Pipeline Co. could not prove ENSCO 74 allided with its pipeline in East Cameron Blocks 300, 315, 317, and 334). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-059` — pipeline_row_railroad_crossings (`PRIMARY`)
- **DON'T:** NEVER mobilize construction of a parallel hazardous-liquids pipeline across railroad rights-of-way relying solely on revocable license agreements from an earlier line.
- **WHEN:** When routing a new parallel pipeline (such as an anhydrous ammonia line) alongside an existing petroleum products pipeline across active railroad easements.
- **WHY:** Revocable license agreements executed for the original pipeline do not confer vested crossing rights for a second parallel line, exposing a multi-million-dollar build to stoppage by the railroad and forcing emergency eminent-domain injunction litigation to preserve crossing access.
- **PROOF:** Mid-America Pipe Line Co. v. Missouri Pacific Railroad (D. Kan. Feb. 8, 1969) (Mid-America crossed railroad easements under 1960 revocable license agreements for its petroleum products line, then had to litigate a K.S.A. 17-618 eminent-domain injunction across seven Kansas crossings to complete its $13,300,000 parallel anhydrous ammonia pipeline). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-060` — pipeline_water_crossing_design (`PRIMARY`)
- **DON'T:** NEVER maintain an unburied crude-oil gathering line on bank H-braces just one foot above a creek surface instead of burying it below channel scour depth.
- **WHEN:** When a legacy gathering pipeline spans a navigable or flood-prone creek (30–40 feet wide, 10 feet deep) upstream of wildlife refuges and reservoirs.
- **WHY:** With only one foot of vertical freeboard and H-braces set 12 feet back from the waterline, heavy floodwaters submerge and hydrodynamically load the exposed span until it ruptures, releasing ~1,000 barrels of crude downstream into sensitive rivers, refuges, and border lakes.
- **PROOF:** Total Petroleum, Inc. v. United States (Ct. Cl. Apr. 17, 1987) (1921 4-inch gathering line spanning Caddo Creek 1 foot above water on H-braces 12 feet inland ruptured in fall 1984 floodwaters, spilling ~1,000 barrels of crude into Washita River, Tishomingo National Wildlife Refuge, and Lake Texoma). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-061` — spill_cleanup_act_of_god_defense (`PRIMARY`)
- **DON'T:** DO NOT rely on the Clean Water Act's "act of God" cleanup-cost reimbursement defense when floodwaters rupture a vulnerable, low-clearance aerial pipeline crossing.
- **WHEN:** When an operator sues under 33 U.S.C. § 1321(i)(1) to recover oil-spill remediation costs following an unusually heavy flood on an aging above-water crossing.
- **WHY:** Statutory reimbursement requires the discharge to be caused "solely" by an act of God; mounting an unburied gathering line one foot over a creek channel contributes foreseeable structural vulnerability, defeating the defense on summary judgment as a matter of law.
- **PROOF:** Total Petroleum, Inc. v. United States (Ct. Cl. Apr. 17, 1987) (Court of Claims granted summary judgment to the United States as a matter of law, rejecting Total Petroleum's 33 U.S.C. § 1321(i)(1) act-of-God claim to recover cleanup costs for the 1,000-barrel Caddo Creek spill). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-062` — eor_residue_gas_h2s_contamination (`PRIMARY`)
- **DON'T:** NEVER permit residential or lessor domestic tap-offs on oilfield residue gas return lines in fields slated for secondary-recovery operations.
- **WHEN:** When secondary recovery methods (such as CO2/miscible flooding in a unitized oil field) alter produced-gas composition routed into field residue lines.
- **WHY:** Secondary recovery can sharply elevate carbon dioxide and hydrogen sulfide concentrations in field residue gas to lethal inhalation and explosion levels, and scrubbing distributed field residue lines to domestic-grade safety is technically and economically infeasible—forcing even the operator to abandon residue gas inside its own buildings.
- **PROOF:** Chevron U.S.A. Inc. v. Stoker, 666 S.W.2d 379 (Tex. App.—Eastland 1984) (secondary recovery in the SACROC Unit drove CO2 and H2S in field residue lines to undisputed unsafe levels risking explosion or death by inhalation; Chevron found no feasible method to make the residue system safe for domestic taps and converted its own buildings to electricity). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-063` — lease_free_gas_cutoff_injunction (`PRIMARY`)
- **DON'T:** DO NOT rely on advisory conversion notices to lessors as a substitute for explicit lease cutoff rights when discontinuing H2S-contaminated free domestic gas.
- **WHEN:** When oil-and-gas lessors have historically drawn free surplus gas from field residue lines and contaminant levels rise into the lethal or explosive range.
- **WHY:** Even with undisputed evidence that continued delivery creates a serious risk of explosion or death by inhalation and years of prior warning notices, an operator lacking clean contractual disconnection protection can be hit with a temporary injunction restraining it from shutting off the hazardous supply.
- **PROOF:** Chevron U.S.A. Inc. v. Stoker, 666 S.W.2d 379 (Tex. App.—Eastland 1984) (despite SACROC's March 1980 warnings and undisputed danger of explosion or death by inhalation from rising CO2/H2S in residue gas, lessors obtained a trial-court temporary injunction restraining Chevron from discontinuing free gas delivery). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-064` — offshore_pipeline_anti_indemnity_law (`PRIMARY`)
- **DON'T:** NEVER assume contractor indemnity clauses on unmanned Gulf of Mexico gas transmission platforms are exempt from the Louisiana Oilfield Anti-Indemnity Act.
- **WHEN:** When an interstate gas transmission pipeline contracts for offshore platform maintenance (such as painting and sandblasting) on platforms unrelated to drilling wells.
- **WHY:** Even when the pipeline owns or operates zero wells and acts solely as a common-carrier transporter picking up gas at remote tailgates or offshore producers, appellate courts will reverse summary judgment exempting the contract unless detailed platform-level facts prove the work does not "pertain to a well" under Louisiana law.
- **PROOF:** Transcontinental Gas Pipe Line Corp. v. Transportation Insurance (5th Cir. Feb. 20, 1992) (Fifth Circuit reversed summary judgment for Transco and remanded, holding the record was insufficient to rule as a matter of law that Louisiana's anti-indemnity statute did not bar indemnity in APS's painting/sandblasting contract for Transco's unmanned Gulf platforms). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-065` — workover_diesel_engine_gas_ignition (`PRIMARY`)
- **DON'T:** NEVER operate an unguarded diesel pump engine in areas where natural gas fumes can accumulate during oil-well circulation or workover operations.
- **WHEN:** When a diesel-powered pump circulates an oil well or operates downwind/adjacent to hydrocarbon vapor release zones on a workover location.
- **WHY:** A diesel engine can ingest concentrated ambient natural gas fumes through its air intake and trigger a flash fire injuring the workover crew—exposing both well operators and engine manufacturers to jury causation liability rather than exoneration by directed verdict.
- **PROOF:** Wiltz v. Mobil Oil Exploration & Producing North America, Inc., 938 F.2d 47 (5th Cir. 1991) (Detroit Diesel Allison diesel engine powering a well-circulation pump near Bayou Latenatche, Louisiana ingested concentrated natural gas fumes causing a flash fire that injured the workover crew; Fifth Circuit reversed a directed verdict for DDA on legal causation). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-066` — deepwater_negative_pressure_testing (`PRIMARY`)
- **DON'T:** NEVER accept a negative pressure test as a pass when drill pipe pressure builds (e.g., 1,000-1,400 psi) even if the kill line reads 0 psi with zero flow.
- **WHEN:** Conducting a negative pressure test to verify well barriers before displacing heavy drilling mud with seawater during deepwater temporary abandonment.
- **WHY:** Both lines communicate with the same wellbore; a viscous spacer or closed valve can plug the narrower kill line and mask live reservoir inflow, while a 1,400 psi drill pipe buildup proves hydrocarbons are leaking past the bottom cement barrier.
- **PROOF:** Failure Point Docs & Fractograph Deepwater Horizon Macondo postmortem: drill pipe climbed to 1,400 psi while the kill line sat at 0 psi for 30 minutes; the Chemical Safety Board later proved the crew's invoked 'bladder effect' does not exist. ([source](https://www.youtube.com/watch?v=Wki1OngdIB0))

### `OIL-067` — wellbore_barrier_verification (`PRIMARY`)
- **DON'T:** DO NOT treat a passing positive pressure test (e.g., holding 2,500 psi outward) as proof that production casing cement or the shoe track isolates the pay zone.
- **WHEN:** Testing casing and wellhead integrity prior to underbalancing the wellbore for temporary abandonment.
- **WHY:** A positive pressure test pushes pressure outward against the steel casing and upper seals, checking casing integrity only and providing zero verification that cement below the float collar blocks inward reservoir pressure.
- **PROOF:** Failure Point Docs Deepwater Horizon Macondo postmortem: Macondo's positive pressure test held at roughly 2,500 psi on April 20, yet failed to expose the porous, unsealed cement below the float collar. ([source](https://www.youtube.com/watch?v=IEmQOz4967U))

### `OIL-068` — drilling_fluid_displacement_spacers (`PRIMARY`)
- **DON'T:** NEVER pump thick, untested leftover lost-circulation material (e.g., 420+ barrels of 16 ppg paste) downhole as a displacement spacer ahead of seawater.
- **WHEN:** Separating synthetic oil-based drilling mud from incoming seawater during wellbore displacement and negative pressure testing.
- **WHY:** Unqualified sticky LCM paste distorts fluid column density, leaks past annular preventers forcing re-sealing, and physically plugs narrow kill-line flow paths so gauges read zero pressure while the main well is pressurized.
- **PROOF:** Fractograph & Failure Point Docs Macondo postmortem: BP pumped over 420 barrels of leftover 16-ppg LCM to avoid onshore hazardous-waste disposal; 50 barrels leaked past the annular preventer and investigators concluded the gummy paste likely plugged the narrow kill line. ([source](https://www.youtube.com/watch?v=Wki1OngdIB0))

### `OIL-069` — foamed_cement_zonal_isolation (`PRIMARY`)
- **DON'T:** DO NOT cancel a wireline cement bond log (CBL) and release the logging crew based on surface pump indications after pumping nitrified foam cement into a fragile formation.
- **WHEN:** Completing production casing cementing across high-pressure hydrocarbon zones with narrow pore-pressure/fracture-gradient margins before temporary abandonment.
- **WHY:** Foamed cement seals only if nitrogen bubbles stay evenly suspended under downhole heat and pressure; if nitrogen breaks out, the plug cures porous like a sponge, and skipping acoustic CBL verification leaves empty gas channels undetected until mud is displaced.
- **PROOF:** Fractograph & Failure Point Docs Macondo postmortem: Halliburton lab stability tests on the 14.5 ppg nitrified foam slurry failed and final instability data was never delivered before pumping, yet BP cancelled the $128,000 Schlumberger CBL at 7:30 a.m. on April 20. ([source](https://www.youtube.com/watch?v=Wki1OngdIB0))

### `OIL-070` — production_casing_centralization (`PRIMARY`)
- **DON'T:** NEVER run a long-string production casing with fewer centralizers than hydraulic modeling specifies (e.g., 6 instead of 21) to avoid waiting for deck inventory.
- **WHEN:** Running final production casing from the pay zone back toward the subsea wellhead across hydrocarbon sands prone to channeling.
- **WHY:** Insufficient centralizers let the steel casing lean off-center against the borehole wall, creating narrow eccentric gaps where pumped cement fails to displace mud evenly and leaves direct vertical hydrocarbon leak paths along the annulus.
- **PROOF:** Fractograph & Failure Point Docs Macondo postmortem: Halliburton modeling called for 21 centralizers on the 9-7/8 by 7-inch casing, but BP ran only the 6 on deck to avoid a one-day, ~$1M delay. ([source](https://www.youtube.com/watch?v=Wki1OngdIB0))

### `OIL-071` — wellbore_conditioning_cementing (`PRIMARY`)
- **DON'T:** DO NOT skip a full bottoms-up mud circulation before pumping production casing cement across gas-bearing zones.
- **WHEN:** Conditioning a deepwater wellbore at total depth immediately before pumping primary production casing cement.
- **WHY:** Skipping full bottoms-up circulation leaves trapped gas pockets and contaminated mud in the shoe track and annulus, which contaminate or channel through the curing cement slurry and destroy zonal isolation.
- **PROOF:** Fractograph Deepwater Horizon Macondo postmortem: on the evening of April 19, crews skipped a full bottoms-up mud circulation that would have swept gas pockets out of the hole before pumping the nitrified foam slurry. ([source](https://www.youtube.com/watch?v=Wki1OngdIB0))

### `OIL-072` — kick_detection_pit_monitoring (`PRIMARY`)
- **DON'T:** NEVER perform simultaneous mud-pit transfers (e.g., offloading mud to a supply vessel or cleaning pits) or bypass flow meters for sheen tests while displacing heavy mud with seawater.
- **WHEN:** Executing active mud-to-seawater displacement where kick detection relies on comparing flow-in versus flow-out and monitoring pit volumes.
- **WHY:** Simultaneous tank transfers and bypassed flow meters scramble pit-volume baselines and eliminate real-time return rate visibility, allowing expanding hydrocarbons to displace heavy mud and climb miles up the riser undetected.
- **PROOF:** Failure Point Docs & Fractograph Macondo postmortem: crews offloaded used mud to the Damon Bankston, cleaned pits for a rig move, and bypassed the Sperry-Sun flow meter for a sheen test, obscuring the kick until mud erupted onto the rig floor. ([source](https://www.youtube.com/watch?v=IEmQOz4967U))

### `OIL-073` — well_control_pressure_diagnostics (`PRIMARY`)
- **DON'T:** NEVER dismiss upward drill-pipe pressure creep (e.g., +246 psi) when mud pumps are shut down for a static check during displacement.
- **WHEN:** Stopping mud pumps briefly during mud-to-seawater displacement for surface fluid checks or sheen tests.
- **WHY:** With pumps dead still, drill-pipe pressure should remain flat; steady upward pressure creep proves lighter formation fluids are entering the wellbore and reducing hydrostatic head, signaling an active kick before gas crosses the BOP.
- **PROOF:** Fractograph Deepwater Horizon Macondo postmortem: when pumps were shut off at 9:08 p.m. for a sheen test, drill-pipe pressure crept upward by 246 psi and went unrecognized 22 minutes before methane surged into the riser. ([source](https://www.youtube.com/watch?v=Wki1OngdIB0))

### `OIL-074` — surface_blowout_diversion (`PRIMARY`)
- **DON'T:** NEVER route a high-rate blowout or surging riser gas kick into the rig's mud-gas separator instead of venting overboard downwind through the 14-inch diverter line.
- **WHEN:** Responding to mud erupting onto the drill floor and high-volume methane surging out of a subsea marine riser.
- **WHY:** A mud-gas separator is sized only for minor gas pockets; blowout volumes instantly overwhelm it and dump a dense explosive methane cloud onto the main deck and into diesel generator air intakes, causing engine overspeed and explosions.
- **PROOF:** Fractograph & Failure Point Docs Macondo postmortem: flow was routed into the mud-gas separator rather than the 14-inch overboard diverter; the separator overwhelmed within seconds and vented raw methane straight into Engine Room Three's open air intakes, detonating at 9:49 p.m. ([source](https://www.youtube.com/watch?v=Wki1OngdIB0))

### `OIL-075` — offshore_gas_detection_safety_systems (`PRIMARY`)
- **DON'T:** NEVER keep a drilling rig's central general alarm panel in inhibited mode or leave automatic gas-shutoff valves in bypass to avoid false alarms waking off-shift crew.
- **WHEN:** Operating an offshore drilling rig with sleeping quarters, active shaker houses, and diesel generator rooms adjacent to hydrocarbon-handling decks.
- **WHY:** Inhibiting the central alarm prevents stacked combustible gas detections from automatically sounding shipwide horns or tripping engine-intake shutoffs, burning critical evacuation minutes while generators ingest explosive gas.
- **PROOF:** Fractograph & Failure Point Docs testimony of Chief Electronics Technician Mike Williams: the general alarm panel was kept in inhibited mode (delaying the shipwide horn ~12 minutes until after ignition) and a subsea supervisor admitted automatic gas-shutoff valves ran in fleet-wide bypass for five years. ([source](https://www.youtube.com/watch?v=Wki1OngdIB0))

### `OIL-076` — subsea_bop_blind_shear_ram_limits (`PRIMARY`)
- **DON'T:** DO NOT rely on a seafloor BOP blind shear ram (or deadman/autoshear) as a guaranteed cut-and-seal failsafe once uncontrolled blowout flow begins.
- **WHEN:** Designing subsea well-control barrier stacks or delaying primary well-control intervention until high-rate blowout forces act on the drill string.
- **WHY:** Extreme blowout flow and axial loads induce elastic buckling that pushes the drill pipe off-center against the wellbore wall outside the blind shear ram's cutting blades, defeating the guillotine even when nitrogen accumulators fire.
- **PROOF:** Failure Point Docs & Fractograph (citing Det Norske Veritas forensic examination): the 400-ton Cameron BOP blind shear ram fired, but elastic buckling pushed the drill pipe ~3 inches off-center outside the blade path so it could not shear and seal. ([source](https://www.youtube.com/watch?v=IEmQOz4967U))

### `OIL-077` — subsea_emergency_disconnect_systems (`PRIMARY`)
- **DON'T:** DO NOT wait until after topside explosions and fire engulf the derrick to trigger the subsea Emergency Disconnect System (EDS) from the bridge.
- **WHEN:** Facing an uncontained hydrocarbon blowout on a dynamically positioned semi-submersible rig latched via marine riser to a subsea BOP.
- **WHY:** Deck explosions and rig fires sever electrical multiplex cables and hydraulic umbilical lines running down the riser, cutting bridge-to-seafloor command continuity so the lower marine riser package stays latched over the live well.
- **PROOF:** Fractograph & Failure Point Docs Macondo postmortem: DPO Andrea Fleytas pressed the EDS button at 9:56 p.m. (7 minutes after the 9:49 p.m. blasts); the panel flashed without releasing because fire/blast severed umbilical continuity. ([source](https://www.youtube.com/watch?v=Wki1OngdIB0))

### `OIL-002` — flare_and_overpressure_relief (`ENCYC`)
- **DON'T:** DO NOT vent flammable gas from equipment safety valves during unplanned overpressuring—or purge gas during startups and shutdowns—directly to atmosphere without routing to a flare stack, flare boom, ground flare, or flare pit.
- **WHEN:** Petroleum refineries, chemical plants, natural gas processing plants, and onshore/offshore oil and gas extraction rigs experiencing unplanned equipment overpressuring or transient plant/partial-plant startups and shutdowns.
- **WHY:** Safety-valve blowdowns and startup/shutdown purges release concentrated flammable gas volumes that form unconfined ignitable clouds unless immediately oxidized in an elevated or ground flare combustion device.
- **PROOF:** Gas flare emergency safety-valve relief and startup/shutdown combustion architecture in petroleum refineries, chemical plants, gas processing plants, and offshore rigs. ([source](https://en.wikipedia.org/wiki/Gas_flare))

### `OIL-003` — h2s_toxicology_and_confined_spaces (`ENCYC`)
- **DON'T:** NEVER enter oxygen-free organic environments (swamps, sewers, natural gas deposits, or well-drawn water systems) without H2S monitoring and respiratory protection, or introduce ignition sources.
- **WHEN:** Anaerobic environments containing organic matter/sulfates, natural gas deposits, or well-drawn water where sulfate-reducing microorganisms are active.
- **WHY:** Anaerobic digestion by sulfate-reducing microorganisms generates colorless, flammable H2S gas; inhaled in high amounts (or via salt ingestion), H2S inhibits cellular respiration similarly to hydrogen cyanide, causing rapid organ damage, breathing difficulties, convulsions, and death.
- **PROOF:** Hydrogen sulfide (H2S) cyanide-like inhibition of cellular respiration and flammability. ([source](https://en.wikipedia.org/wiki/Hydrogen_sulfide))

### `OIL-004` — industrial_gas_explosions (`ENCYC`)
- **DON'T:** DO NOT operate unbarriered electrical circuits or non-intrinsically safe equipment in industrial zones where hydrogen, light hydrocarbons, or evaporated gasoline/ethanol can leak into air.
- **WHEN:** Industrial environments handling hydrogen, methane, propane, butane, or volatile liquid fuels (evaporated gasoline or ethanol) capable of mixing with air.
- **WHY:** Without intrinsic safety barriers limiting electrical/thermal energy, stray ignition energy triggers rapid combustion of the premixed fuel-air cloud, producing an industrial gas explosion.
- **PROOF:** Industrial gas explosion mechanism involving hydrogen, natural gas/methane, propane, butane, and evaporated gasoline or ethanol. ([source](https://en.wikipedia.org/wiki/Gas_explosion))

### `OIL-007` — pipeline_hydraulic_transients (`ENCYC`)
- **DON'T:** DO NOT close pipeline discharge-end valves rapidly under significant fluid flow without surge-damping protection (accumulators, expansion tanks, surge tanks, or blowoff valves).
- **WHEN:** Flowing liquid (or gas) pipelines operating at significant velocity where an end-of-line valve shuts suddenly or forces an abrupt change in fluid direction.
- **WHY:** Rapidly arresting fluid momentum converts kinetic energy into a high-amplitude pressure wave (estimated via the Zhukovsky/Joukowsky equation) that propagates along the pipe, exceeding structural wall ratings and causing severe vibration, rupture, or collapse.
- **PROOF:** Hydraulic shock (water hammer / fluid hammer) causing severe vibration, pipe rupture, and pipe collapse. ([source](https://en.wikipedia.org/wiki/Hydraulic_shock))

### `OIL-008` — pipeline_leak_ignition (`ENCYC`)
- **DON'T:** DO NOT operate spark-producing overhead-line electric trains or unisolated ignition sources across corridors traversing damaged natural gas liquid (NGL) pipelines during stagnant or vapor-trapping weather conditions.
- **WHEN:** Corridors where an undetected leak from a damaged NGL pipeline coincides with unique meteorological conditions that prevent dispersion and allow flammable gas pockets to form along railway lines.
- **WHY:** Escaped NGL vapors accumulate as an unignited explosive pocket along the ground/rail bed instead of dispersing; electrical arcs from overhead railway catenary lines ignite the trapped gas cloud simultaneously, causing a catastrophic blast wave and thermal flash.
- **PROOF:** 1989 Ufa train disaster (Ulu-Telyak, Kuybyshev Railway): sparks from overhead lines on two passing passenger trains ignited a pooled NGL leak pocket, killing 575 people (one-third instantly, the remainder from severe burns and brain damage) and injuring 800. ([source](https://en.wikipedia.org/wiki/Ufa_train_disaster))

### `OIL-009` — pipelines_and_process_equipment (`ENCYC`)
- **DON'T:** NEVER allow moisture ingress or water-absorbing insulation to remain unsealed on carbon or low-alloy steel process equipment operating between 10 and 350 °F (-12 and 177 °C).
- **WHEN:** Insulated carbon or low-alloy steel refinery/process equipment at 10-350 °F (-12 to 177 °C) where water can be absorbed or collected alongside oxygen.
- **WHY:** Water absorbed by or trapped in the insulation contacts the steel surface together with oxygen, driving severe localized external corrosion beneath the insulation.
- **PROOF:** Corrosion under insulation (CUI) in carbon and low-alloy steels. ([source](https://en.wikipedia.org/wiki/Corrosion_under_insulation))

### `OIL-010` — pipelines_and_process_equipment (`ENCYC`)
- **DON'T:** DO NOT assume austenitic stainless steels or duplex stainless steels are immune to corrosion under insulation when operated between 140 and 400 °F (60 and 204 °C).
- **WHEN:** Insulated austenitic stainless steel or duplex stainless steel equipment operating at 140-400 °F (60-204 °C) with moisture and oxygen access.
- **WHY:** Water collected in the insulation exposes the underlying alloy surface to aqueous oxygen-driven corrosion, producing severe localized external attack (CUI).
- **PROOF:** Corrosion under insulation (CUI) in austenitic and duplex stainless steels. ([source](https://en.wikipedia.org/wiki/Corrosion_under_insulation))

### `OIL-011` — sour_gas_and_h2s_cracking (`ENCYC`)
- **DON'T:** DO NOT expose stressed piping or equipment carrying H2S sour gas to water without sulfide-stress-cracking (SSC) mitigation.
- **WHEN:** Piping, wellheads, and gas-handling equipment transporting H2S-containing natural gas (from ppm levels up to tens of percent or 90% H2S) in the presence of liquid water or moisture.
- **WHY:** Hydrogen sulfide reacts in the presence of water to induce sulfide stress cracking (SSC) in stressed metallic piping and equipment alongside extreme H2S toxicity, causing structural failure.
- **PROOF:** Sulfide stress cracking (SSC) of sour-gas piping and process equipment in the presence of water. ([source](https://en.wikipedia.org/wiki/Sour_gas))

### `OIL-012` — sour_service_metallurgy (`ENCYC`)
- **DON'T:** NEVER expose susceptible steels or unrated alloys to wet H2S-bearing natural gas or crude oil streams.
- **WHEN:** Susceptible alloys, especially steels, contacting wet H2S in natural gas or crude oil processing/production environments.
- **WHY:** Steel reacts with H2S to form metal sulfides (MeS) and atomic hydrogen (H•); because sulfur acts as a hydrogen recombination poison, H• cannot readily recombine into H2 on the metal surface and instead diffuses into the metal matrix, causing hydrogen embrittlement (SSC).
- **PROOF:** Sulfide stress cracking (SSC) via sulfur-poisoned hydrogen recombination in wet H2S service. ([source](https://en.wikipedia.org/wiki/Sulfide_stress_cracking))

### `OIL-013` — sour_service_metallurgy (`ENCYC`)
- **DON'T:** DO NOT assume ambient or sub-ambient operating temperatures protect wet H2S steel equipment from sulfide stress cracking.
- **WHEN:** Susceptible steels in wet H2S environments operating at or slightly below ambient temperature.
- **WHY:** Because sulfide stress cracking is a form of hydrogen embrittlement rather than an elevated-temperature mechanism, alloys are most susceptible to cracking at or slightly below ambient temperature.
- **PROOF:** Maximum susceptibility of Sulfide stress cracking (SSC) at or slightly below ambient temperature. ([source](https://en.wikipedia.org/wiki/Sulfide_stress_cracking))

### `OIL-014` — sour_service_metallurgy (`ENCYC`)
- **DON'T:** NEVER operate susceptible carbon steel alloys at high temperature and high hydrogen partial pressure, or evaluate that regime using wet-H2S atomic-hydrogen corrosion criteria.
- **WHEN:** Carbon steel alloys exposed to high temperature and high hydrogen partial pressure.
- **WHY:** Unlike SSC, High Temperature Hydrogen Attack (HTHA) does not require corrosion-derived atomic hydrogen; hydrogen diffuses into carbon steel and reacts with alloy carbon to form methane, creating internal pressure buildup in metal lattice voids that causes embrittlement and cracking.
- **PROOF:** High Temperature Hydrogen Attack (HTHA) decarburization and methane void-pressure embrittlement in carbon steel. ([source](https://en.wikipedia.org/wiki/Sulfide_stress_cracking))

### `OIL-015` — stress_corrosion_cracking (`ENCYC`)
- **DON'T:** DO NOT place cold-worked, assembly-stressed, or crevice-loaded ductile metal alloys into elevated-temperature SCC-susceptible chemical service without annealing or surface stress-relief treatment.
- **WHEN:** Ductile metal alloys retaining residual tensile stresses from fabrication (e.g., cold working), assembly constraints, or crevice loads when operated at elevated temperature in specific corrosive environments.
- **WHY:** Unrelieved tensile stresses concentrate at crevices or fabrication defects and drive rapid crack propagation once exposed to an SCC-active medium, triggering sudden brittle-like rupture of normally ductile equipment unless relieved by annealing or surface treatments.
- **PROOF:** Residual-stress and crevice-load Stress Corrosion Cracking (SCC) causing premature failure of chemical process equipment. ([source](https://en.wikipedia.org/wiki/Stress_corrosion_cracking))

### `OIL-016` — stress_corrosion_cracking (`ENCYC`)
- **DON'T:** DO NOT dismiss trace concentrations of active chemical species as benign to stressed alloys, and DO NOT extrapolate pure-metal corrosion immunity to alloyed equipment.
- **WHEN:** Alloyed chemical process equipment operating under tensile stress at elevated temperature in the presence of small concentrations of environment-specific active chemicals.
- **WHY:** SCC is highly chemically specific and disproportionately attacks alloys rather than pure metals; even very small concentrations of specific active chemicals initiate rapid, unexpected catastrophic cracking under tensile load.
- **PROOF:** Chemical-specificity and trace-concentration Stress Corrosion Cracking (SCC) vulnerability of alloys relative to pure metals. ([source](https://en.wikipedia.org/wiki/Stress_corrosion_cracking))

### `OIL-017` — tank_pool_fire_hazards (`ENCYC`)
- **DON'T:** DO NOT allow firefighters or bystanders to remain within range of an open-top storage tank fire burning multi-boiling-point hydrocarbons (crude oil, kerosene, diesel) above a water bottom.
- **WHEN:** Open-top tank pool fires involving liquid fuel mixtures of diverse-boiling-point chemical species (crude oil, kerosene, some diesel oils) resting over an underlying layer of water.
- **WHY:** Heat conducted downward through the multi-component fuel eventually superheats and flashes the underlying water layer to steam, triggering an unpredictable, sudden boilover that violently expels burning fuel outward and escalates fire intensity.
- **PROOF:** Industrial boilover phenomenon causing sudden violent expulsion of burning fuel and firefighter/bystander fatalities. ([source](https://en.wikipedia.org/wiki/Boilover))

### `OIL-018` — tank_pool_fire_hazards (`ENCYC`)
- **DON'T:** DO NOT pour or apply water directly onto an active liquid-fuel pool fire.
- **WHEN:** Any active liquid hydrocarbon pool fire, from industrial open-top fuel fires to small burning oil pans.
- **WHY:** Water poured onto the burning liquid surface rapidly vaporizes beneath/within the hot fuel layer, causing a slopover that violently ejects blazing fluid and sharply expands the flame plume.
- **PROOF:** Slopover phenomenon (rapid flame growth and sudden expulsion of blazing liquid fuel, analogous to dousing a chip pan fire). ([source](https://en.wikipedia.org/wiki/Boilover))

### `OIL-019` — tank_pool_fire_hazards (`ENCYC`)
- **DON'T:** DO NOT allow a water layer to remain beneath non-burning viscous fuel whose temperature exceeds the boiling point of water.
- **WHEN:** Unignited storage tanks or vessels holding viscous fuel above 100 °C (the boiling point of water) sitting on top of a water bottom.
- **WHY:** Thermal energy from the superheated viscous fuel boils the trapped underlying water layer beneath the high-viscosity liquid cap, producing violent steam-driven frothing and overflow (frothover) even without fire.
- **PROOF:** Frothover phenomenon in heated viscous-fuel vessels and tanks. ([source](https://en.wikipedia.org/wiki/Boilover))

## Tier A — Empirical Failure Modes & Postmortems (7)

### `OIL-079` — deepwater_casing_design (`PRIMARY`)
- **DON'T:** DO NOT select a continuous long-string production casing over a two-stage liner-and-tieback solely to save rig time and completion cost in a fragile, narrow-margin formation.
- **WHEN:** Completing an exploratory deepwater well where pore-pressure and fracture-gradient margins have collapsed after heavy mud losses.
- **WHY:** A continuous long-string casing relies on a single primary cement barrier pathway from pay zone to wellhead under tighter equivalent circulating density constraints, forfeiting the redundant mechanical barrier of a liner top packer and tieback seal.
- **PROOF:** Failure Point Docs & Fractograph Macondo postmortem: after stopping drilling at 18,360 ft due to collapsed drilling margin, BP chose a 9-7/8 by 7-inch long-string casing over the liner-and-tieback preferred by internal reviews to save time and millions of dollars. ([source](https://www.youtube.com/watch?v=IEmQOz4967U))

### `OIL-020` — pipeline_cathodic_protection (`ENCYC`)
- **DON'T:** DO NOT rely solely on passive galvanic sacrificial-anode cathodic protection for long steel pipelines; power the protection system with an external DC electrical source.
- **WHEN:** Long steel fuel or water pipelines where passive sacrificial-anode galvanic voltage is insufficient to polarize the full pipe length.
- **WHY:** Passive galvanic anodes lack sufficient driving potential and current capacity over long pipeline runs, leaving distant steel segments unprotected against electrochemical corrosion and susceptible forms of stress corrosion cracking.
- **PROOF:** Impressed-current external DC cathodic protection requirement for long steel pipelines where passive galvanic anodes fail to deliver adequate current. ([source](https://en.wikipedia.org/wiki/Cathodic_protection))

### `OIL-021` — pipeline_hydraulic_transients (`ENCYC`)
- **DON'T:** DO NOT assume hydraulic shock is confined to liquids or rely solely on rough Zhukovsky (Joukowsky) estimates instead of the method of characteristics when designing surge protection for critical pipelines.
- **WHEN:** Gas or liquid pipeline networks subject to sudden valve closures or abrupt flow-direction reversals where accurate transient peak-pressure sizing is required.
- **WHY:** Gases can also suffer momentum-change pressure waves, and simplified Zhukovsky approximations miss reflected wave interactions captured by the method of characteristics, risking undersized accumulators, surge tanks, or blowoff valves.
- **PROOF:** Hydraulic shock (water hammer / fluid hammer) affecting compressible gases as well as liquids, where rough Zhukovsky calculations under-resolve transient dynamics compared to the method of characteristics. ([source](https://en.wikipedia.org/wiki/Hydraulic_shock))

### `OIL-022` — pipelines_and_process_equipment (`ENCYC`)
- **DON'T:** DO NOT rely on high steady-state operating temperatures to keep insulated refinery or process equipment dry across shutdowns or thermal cycles.
- **WHEN:** High-temperature insulated refinery and process plant equipment undergoing thermal cycling.
- **WHY:** During cool-down phases of thermal cycling, moisture condenses back onto the core metal beneath the insulation and corrodes the steel until it is flashed off when the plant returns to operation.
- **PROOF:** Thermal-cycling moisture condensation mechanism in Corrosion under insulation (CUI). ([source](https://en.wikipedia.org/wiki/Corrosion_under_insulation))

### `OIL-023` — sour_service_metallurgy (`ENCYC`)
- **DON'T:** DO NOT deploy H2S-contacting equipment without qualifying materials to the sector-specific sour-service standard (NACE MR0175/ISO 15156 for production; NACE MR0103/ISO17945 for refining).
- **WHEN:** Equipment exposed to H2S-containing streams in oil and gas production versus oil and gas refining environments.
- **WHY:** Unqualified alloys in H2S service suffer sulfide corrosion and atomic hydrogen diffusion leading to sulfide stress cracking unless rated under the governing production or refining sour-service standard.
- **PROOF:** NACE MR0175/ISO 15156 and NACE MR0103/ISO17945 sour-service rating requirements for Sulfide stress cracking. ([source](https://en.wikipedia.org/wiki/Sulfide_stress_cracking))

### `OIL-024` — tank_pool_fire_hazards (`ENCYC`)
- **DON'T:** DO NOT assume a water-immiscible liquid fuel is immune to boilover solely because it lacks a wide multi-species boiling-point mixture.
- **WHEN:** Pool fires of single-component or narrow-boiling-range water-immiscible liquid fuels sitting over water.
- **WHY:** While full deep-tank boilover requires diverse boiling points, any water-immiscible liquid fuel over water can still undergo a thin-layer boilover when heat reaches the fuel-water interface.
- **PROOF:** Thin-layer boilover phenomenon arising from any water-immiscible liquid fuel over a water layer. ([source](https://en.wikipedia.org/wiki/Boilover))

### `OIL-025` — welding_and_fabrication_metallurgy (`ENCYC`)
- **DON'T:** DO NOT use oxy-acetylene or other oxy-fuel torches to weld very reactive metals such as titanium; use gas tungsten arc welding (GTAW) instead.
- **WHEN:** Welding very reactive metals like titanium (as opposed to carbon steel, alloy steels, cast iron, aluminum, or magnesium).
- **WHY:** Oxy-fuel flames (~3,773 K for acetylene/oxygen) create an unshielded combustion-gas weld pool rather than the inert arc-welded environment required by reactive metals such as titanium, failing to produce sound welds.
- **PROOF:** Supersedence of oxy-acetylene welding by gas tungsten arc welding (GTAW) for very reactive metals such as titanium. ([source](https://en.wikipedia.org/wiki/Oxy%E2%80%93fuel_welding_and_cutting))

## Tier B — Behavioral, Cognitive & Social Mechanics (6)

### `OIL-078` — contractor_well_control_governance (`PRIMARY`)
- **DON'T:** DO NOT execute a critical barrier test or temporary abandonment sequence without written pass/fail criteria posted in the driller's doghouse and a forced stop-work trigger on conflicting gauges.
- **WHEN:** Running late-stage temporary abandonment procedures across multiple contractors on a behind-schedule rig burning ~$1M/day.
- **WHY:** Without explicit written failure thresholds in the doghouse and an enforced pause when lines disagree, confirmation bias and intense day-rate schedule pressure push crews to invent physical rationalizations rather than halt operations.
- **PROOF:** Failure Point Docs & Fractograph Macondo postmortem: 38-43 days behind schedule (~$1M/day burn rate), late BP abandonment edits left no written anomaly criteria in the doghouse, letting Donald Vidrine and the night crew rationalize 1,400 psi and start pumping seawater. ([source](https://www.youtube.com/watch?v=IEmQOz4967U))

### `OIL-026` — pipeline_emergency_response (`ENCYC`)
- **DON'T:** DO NOT dismiss a sustained loud roar, seismic ground shaking, and >1,000-ft fireball near a large-diameter natural gas transmission line as an earthquake or aircraft crash without immediately checking pipeline rupture indicators.
- **WHEN:** Emergency response to a sudden loud roar, magnitude ~1.1 ground shock wave, and >1,000-ft fireball in an area traversed by a 30-inch (76 cm) steel natural gas pipeline.
- **WHY:** High-pressure natural gas pipeline explosions generate seismic shock waves and acoustic signatures indistinguishable to residents and first responders from an earthquake or plane crash, delaying identification as a gas pipeline rupture for nearly an hour.
- **PROOF:** San Bruno pipeline explosion (1-hour misidentification of 30-inch PG&E steel natural gas pipeline rupture). ([source](https://en.wikipedia.org/wiki/San_Bruno_pipeline_explosion))

### `OIL-027` — sour_gas_and_h2s_cracking (`ENCYC`)
- **DON'T:** DO NOT treat "acid gas" and "sour gas" as interchangeable terms or apply CO2-only acid-gas tolerances to H2S-bearing gas streams.
- **WHEN:** Natural gas streams containing acidic components where CO2-rich gas must be distinguished from H2S-bearing gas (from >4 ppm up to 90% H2S).
- **WHY:** Although both CO2 and H2S produce acid gas, only H2S defines sour gas; treating an H2S stream under CO2-only acid-gas assumptions overlooks lethal H2S toxicity and sulfide stress cracking in wet steel piping.
- **PROOF:** Sour gas vs. acid gas classification failure: CO2 alone forms an acid gas, whereas sour gas specifically contains hydrogen sulfide (H2S) causing acute toxicity and sulfide stress cracking. ([source](https://en.wikipedia.org/wiki/Sour_gas))

### `OIL-028` — sour_gas_and_h2s_cracking (`ENCYC`)
- **DON'T:** DO NOT assume natural gas below 100 ppm H2S is "sweet" or exempt from sour-gas controls across all upstream operations and regulatory regimes.
- **WHEN:** Transitioning between pipeline specs (>100 ppm H2S), upstream Texas Commission on Environmental Quality operations (>24 ppm H2S), and general STP sour-gas criteria (~4 ppm / 5.7 mg/m3 H2S).
- **WHY:** Regulatory and engineering definitions of sour gas span a 25x range (4 ppm vs 24 ppm vs 100 ppm), so gas meeting a 100 ppm pipeline threshold can still breach 24 ppm upstream emission/permitting rules and >4 ppm sour-gas limits.
- **PROOF:** Divergent sour-gas H2S thresholds: ~4 ppm (5.7 mg/m3) at STP, >24 ppm for TCEQ upstream permitting/controls, and >100 ppm for Texas Railroad Commission sour-gas pipelines (with some Canadian wells reaching 90% H2S). ([source](https://en.wikipedia.org/wiki/Sour_gas))

### `OIL-029` — sour_service_metallurgy (`ENCYC`)
- **DON'T:** DO NOT conflate sulfide stress cracking (SSC) with stress corrosion cracking (SCC) during failure analysis or corrosion-control design.
- **WHEN:** Material selection, root-cause failure analysis, or mitigation engineering for alloys exposed to H2S environments.
- **WHY:** SSC is a cathodic cracking mechanism driven by atomic hydrogen embrittlement inside the metal matrix, whereas stress corrosion cracking is an anodic cracking mechanism; confusing the two misidentifies the cracking driver.
- **PROOF:** Cathodic hydrogen embrittlement mechanism of Sulfide stress cracking (SSC) vs. anodic Stress corrosion cracking. ([source](https://en.wikipedia.org/wiki/Sulfide_stress_cracking))

### `OIL-030` — stress_corrosion_cracking (`ENCYC`)
- **DON'T:** DO NOT clear tensile-stressed metal alloys in chemical process service based on a bright, shiny, uncorroded external surface appearance.
- **WHEN:** Normally ductile metal alloys subjected to tensile stress in chemically specific, only mildly corrosive environments (especially at elevated temperature).
- **WHY:** SCC-active environments produce minimal general surface corrosion, leaving parts bright and shiny while microscopic cracks grow rapidly through the stressed alloy until sudden catastrophic failure occurs without visible rust warning.
- **PROOF:** Stress corrosion cracking (SCC) undetected-failure trap in bright, shiny alloy equipment. ([source](https://en.wikipedia.org/wiki/Stress_corrosion_cracking))
