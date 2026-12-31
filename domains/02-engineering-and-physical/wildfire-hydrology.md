# Wildfire, Forestry & Hydrology (`114` constraints)

> Fire-suppression fuel loads, levee effect, Flint lead chemistry & subsidence  
> Pillar: [Engineering, Hardware & Physical World](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (68)

### `HYDRO-011` — embankment_dam_spillway_capacity (`PRIMARY`)
- **DON'T:** Do NOT allow reservoir water to overtop an unprotected earthen embankment dam (never build or operate an earthen dam without spillways sized to keep reservoir level below the embankment crest).
- **WHEN:** When designing or operating an earthen embankment dam during extreme watershed inflows approaching maximum reservoir elevation.
- **WHY:** Once reservoir water flows over an unprotected earthen embankment crest, rapid surface erosion cuts down through the fill and almost certainly triggers a catastrophic breach and dam failure.
- **PROOF:** In Practical Engineering's 'What Really Happened at the Oroville Dam Spillway?', Grady explains that no dam can hold all possible simultaneous inflows and that water overtopping an unprotected earthen embankment (such as the 770-foot Oroville Dam) will almost certainly cause a breach and failure, requiring both a service spillway and an emergency spillway. ([source](https://www.youtube.com/watch?v=jxNM4DGBRMU))

### `HYDRO-012` — emergency_spillway_erosion_control (`PRIMARY`)
- **DON'T:** Do NOT discharge an untested, unlined emergency overflow spillway directly onto a natural soil-and-vegetation hillside (especially upslope of critical infrastructure such as electrical transmission towers).
- **WHEN:** When reservoir elevation exceeds an auxiliary emergency weir crest (e.g., 1 foot above maximum operating level) because service spillway discharges are constrained during extreme storms.
- **WHY:** Overflow across an unarmored natural hillside strips away the top layer of soil and vegetation and concentrates into narrow channels rather than uniform sheet flow, rapidly accelerating soil and rock erosion into unstable vertical headcuts that incise back toward the weir and threaten adjacent infrastructure.
- **PROOF:** In Practical Engineering's summary of the Oroville Dam forensic report, when Lake Oroville rose over its untested concrete emergency weir onto the natural hillside on February 11, 2017, flow immediately stripped soil and vegetation, channelized, and carved rapidly advancing erosive headcuts threatening adjacent electrical transmission towers. ([source](https://www.youtube.com/watch?v=jxNM4DGBRMU))

### `HYDRO-018` — reservoir_flood_control_operations (`PRIMARY`)
- **DON'T:** Do NOT keep a flood-control reservoir filled to full pool capacity throughout the wet season without retaining an empty flood-buffer reserve volume.
- **WHEN:** When operating a multi-purpose storage and hydropower reservoir ahead of and during wet-season storm inflows.
- **WHY:** Without empty reserve capacity to impound sudden upstream storm inflows and meter discharges gradually, incoming floodwaters cannot be buffered, increasing downstream flood damage.
- **PROOF:** In Practical Engineering's 'What Really Happened at the Oroville Dam Spillway?', Grady notes that Lake Oroville must keep a reserve volume empty during the wet season specifically so it can store major upstream floodwaters and release them gradually over time. ([source](https://www.youtube.com/watch?v=jxNM4DGBRMU))

### `HYDRO-019` — spillway_chute_inspection_and_operation (`PRIMARY`)
- **DON'T:** Do NOT continue blind full-gate flood releases after spotting an unusual flow pattern mid-chute on a concrete spillway, and do NOT immediately resume full discharge after discovering chute damage without incremental gate testing.
- **WHEN:** During active floodwater releases when anomalous surface flow appears partway down a concrete spillway chute while heavy storm inflow remains in the forecast.
- **WHY:** An unusual mid-chute flow pattern can signal missing concrete slabs and severe subsurface scour undermining the chute; unmonitored full-gate releases rapidly accelerate structural destruction, whereas pausing to inspect and testing gate openings incrementally measures erosion progression while managing reservoir rise.
- **PROOF:** In Practical Engineering's summary of the 600-page forensic report on the February 2017 Oroville Dam Crisis, operators spotted an unusual mid-chute flow pattern on February 7, closed the gates to inspect, discovered missing concrete slabs and a gigantic eroded hole beneath the chute, and then reopened gates incrementally to test how fast erosion would progress. ([source](https://www.youtube.com/watch?v=jxNM4DGBRMU))

### `HYDRO-046` — flood_control_hydraulics (`PRIMARY`)
- **DON'T:** NEVER design flood-control works solely to shield lower-lying lands without modeling upstream hydraulic damming and backwater flooding.
- **WHEN:** When siting levees, channels, or flood barriers in watersheds with higher-elevation properties upstream of protected lowlands.
- **WHY:** Structures built to protect lower-lying lands can act as a hydraulic dam during heavy storm events, creating a backwater rise that floods upper-lying lands and imposes inverse condemnation liability on state and flood-control districts.
- **PROOF:** Akins v. State of California, 61 Cal. App. 4th 1 (1998): flood control works protecting lower-lying lands created a hydraulic dam and backwater effect that flooded upper-lying lands, yielding inverse condemnation liability for 25 plaintiffs. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-047` — levee_gap_closure_planning (`PRIMARY`)
- **DON'T:** DO NOT construct or operate a flood-protection levee with an intentional gap unless an enforceable flood-watch closure plan is in place.
- **WHEN:** When maintaining levee systems containing engineered gaps or openings across territory that relies on the levee for storm flood protection.
- **WHY:** During severe storm events, an unclosed levee gap breaches the entire protective perimeter and inundates the sheltered basin, establishing inverse condemnation liability for the system's operational failure.
- **PROOF:** Akins v. State of California, 61 Cal. App. 4th 1 (1998): liability for flooding in Strawberry Manor was predicated in part on defendants' failure to have a flood watch plan to close a gap built into a levee. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-048` — dam_covenants_and_indentures (`PRIMARY`)
- **DON'T:** NEVER treat a historical dam-maintenance indenture as a personal obligation or extinguished by a prior owner's breach when acquiring dammed land.
- **WHEN:** When acquiring or operating legacy dams governed by recorded indentures specifying ongoing maintenance of a dam and fixed impoundment depth (e.g., 14-20 feet).
- **WHY:** Express depth and dam-maintenance clauses in an indenture can operate as perpetual covenants running with the land, binding successor owners over a century later and remaining enforceable by subsequent landowners despite breaches predating their purchase.
- **PROOF:** Berthal O. Williams and Patricia Williams v. The Indiana Rail Road Company (Ind. Ct. App. 2015): a 1901 indenture requiring a dam and pond depth of 14-20 feet was held a perpetual covenant running with the land that did not cease upon a prior breach. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-049` — dam_downstream_sedimentation_takings (`PRIMARY`)
- **DON'T:** NEVER evaluate upstream storage-dam flow reductions without accounting for downstream river-delta sediment blockage and groundwater rise.
- **WHEN:** When constructing or operating major upstream dams (such as Hoover and Glen Canyon) on sediment-bearing rivers above low-gradient deltas.
- **WHY:** Substantially reducing downstream discharge allows a sediment blockage to accumulate below downstream properties, forcing direct river overflow or elevated groundwater conditions that constitute a Fifth Amendment taking of a permanent flowage easement.
- **PROOF:** Gasser v. United States (Ct. Cl. 1988): reduced Colorado River flows from Hoover Dam and Glen Canyon Dam caused a downstream sediment blockage, river overflow, and elevated groundwater, resulting in a Fifth Amendment taking of plaintiff Jesus Mosqueda's property. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-050` — transboundary_water_treaty_jurisdiction (`PRIMARY`)
- **DON'T:** DO NOT file cross-border dam or river-flow compensation claims in the U.S. Court of Federal Claims framed as international water-treaty violations.
- **WHEN:** When downstream landowners seek monetary compensation in the Court of Federal Claims for U.S. dam operations affecting treaty-governed international rivers.
- **WHY:** Under 28 U.S.C. § 1502, the Court of Federal Claims lacks jurisdiction over any claim based on a treaty (such as the 1944 U.S.-Mexico Water Treaty), forcing dismissal of treaty-grounded counts while only independent Fifth Amendment takings claims retain jurisdiction.
- **PROOF:** Gasser v. United States (Ct. Cl. 1988, citing Anderson v. United States, 7 Cl. Ct. 341): court held it lacked jurisdiction under 28 U.S.C. § 1502 over claims based on the 1944 U.S.-Mexico Water Treaty, retaining jurisdiction only over alleged Fifth Amendment takings. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-051` — drainage_breach_mitigation_duty (`PRIMARY`)
- **DON'T:** NEVER allow surface water impounded by a third party's illegal berm to destroy crops and carve gullies when trivial self-help ditching can drain it.
- **WHEN:** When an ungraded berm or spoil bank across farmland traps rainwater and the landowner or farm manager can cut relief gaps for minimal time and cost.
- **WHY:** Failing to spend negligible labor and cost (such as 2-3 hours and $3) to cut drainage openings through the obstruction constitutes contributory negligence as a matter of law, capping tort and contract recovery at the mitigation cost ($3) instead of actual crop and gully losses ($3,900).
- **PROOF:** Walker v. Salt Flat Water Co. (Tex. Ct. App. 1933): directed verdict of $3 (instead of $3,900 claimed) was affirmed because the farm manager could have prevented all crop and gully damage by cutting holes in the dirt embankment in 2-3 hours at a maximum cost of $3. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-052` — pipeline_backfill_drainage_impoundment (`PRIMARY`)
- **DON'T:** DO NOT leave excavated trench spoil banked or piled atop a backfilled pipeline trench across cultivated or naturally drained land.
- **WHEN:** When backfilling buried saltwater or water pipeline rights-of-way governed by agreements not to interfere with land cultivation or drainage.
- **WHY:** Mounded trench spoil acts as an unplanned levee that impounds rainfall over crops until hydrostatic head breaches the dirt bank in concentrated flows, cutting deep washes and gullies that permanently damage the land.
- **PROOF:** Walker v. Salt Flat Water Co. (Tex. Ct. App. 1933): leaving dirt banked over a buried saltwater pipeline impounded rainwater, destroyed crops, and broke through in several places to carve deep washes and gullies. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-053` — permanent_land_injury_damages_measure (`PRIMARY`)
- **DON'T:** NEVER pursue surface-estate contamination or physical land-damage verdicts solely on repair-cost estimates without proving diminution in market value.
- **WHEN:** When litigating negligence damage to rural or grazing tracts where the court characterizes the resulting surface-estate injury as permanent.
- **WHY:** Once a court classifies land injury as permanent, diminution in market value replaces cost of repair as the sole legal measure of damages; if the jury finds zero diminution in land value, even a 100% negligence verdict awarding $200,000 in repair costs collapses to a take-nothing judgment.
- **PROOF:** Mieth v. Ranchquest, Inc., 177 S.W.3d 296 (Tex. App. 2005): jury found 100% negligence and awarded $200,000 repair costs, $10,000 exemplary damages, and $88,000 fees, but judgment was rendered for defendants and affirmed because the injury was permanent and the jury found no diminution in land value. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-054` — levee_contract_over_inspection (`PRIMARY`)
- **DON'T:** DO NOT subject flood-control levee contractors to excessive over-inspection that disrupts construction sequencing and operating efficiency.
- **WHEN:** When a public agency administers multi-phase earthen levee construction contracts in alluvial floodplains and drainage districts.
- **WHY:** Even when the agency defeats every claim for defective engineering, differing site conditions, bad faith, spoliation, and nondisclosure of superior knowledge, over-inspection establishes independent equitable-adjustment liability for contractor inefficiencies and extra operating costs.
- **PROOF:** Hardwick Bros. v. United States (Ct. Fed. Cl. 1996): on Phase I of the L-246 Palmer Creek levee project, the court denied all design, site-condition, spoliation, and bad-faith claims but held the Army Corps liable on the contractor's over-inspection claim. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-055` — channel_tailings_dumping_and_borrow_pits (`PRIMARY`)
- **DON'T:** NEVER pipe fine-sand aggregate tailings across a light-soil flood levee into the main sediment-bearing channel of an ice-prone river.
- **WHEN:** When operating continuous dredging or aggregate plants beside light-soil levees bordered by deep borrow pits upstream of winter/spring bridge ice.
- **WHY:** Bulldozing a 20-25 foot sand dump that blocks 17% to 85% of the primary channel compounds downstream bridge ice restrictions during spring thaw, overstressing light-soil levee sections weakened by 16-foot-deep parallel borrow pits until the levee breaches and floods adjacent farms.
- **PROOF:** Paulson v. Ford (Neb. 1967): discharging fine sand across a 1918 Platte River levee blocked 17-85% of the east channel; combined with thaw ice at the Leshara bridge a mile south, the levee failed at a 16-ft-deep borrow pit and a jury assessed negligence damages against the operator. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-056` — dam_leakage_recreational_diving_liability (`PRIMARY`)
- **DON'T:** DO NOT rely on statutory or common-law dam-repair duties to establish tort liability for recreational diving injuries while lake water stays above its natural low-water mark.
- **WHEN:** When a swimmer or diver strikes a submerged rock in a dam-impounded lake whose water level is lowered by a leaking dam yet remains above the natural low-water mark.
- **WHY:** Even where dam co-owners know the dam is leaking, know the water level is lower than normal, and know the public swims and dives from their shoreline, summary judgment dismissing statutory repair, common-law maintenance, and failure-to-warn counts can be granted and affirmed.
- **PROOF:** Fish v. Homestead Woolen Mills, Inc. (N.H. 1991): plaintiff suffered a permanent spinal injury diving into Swanzey Lake while the leaking dam held water above the natural low-water mark, and summary judgment for the dam co-owners on all counts was affirmed. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-081` — prescribed_fire_ftca_emotional_damages (`PRIMARY`)
- **DON'T:** DO NOT claim or budget for emotional distress damages under the FTCA when a federal prescribed fire escapes onto neighboring private property.
- **WHEN:** Litigating property damage or personal losses under the Federal Tort Claims Act (28 U.S.C. §§ 2671-2680) after a federal agency prescribed burn (e.g., BLM) escapes onto occupied land.
- **WHY:** Federal courts adjudicating FTCA claims for escaped prescribed burns hold as a matter of law that plaintiffs cannot recover emotional distress damages stemming from the fire's escape onto their property, leaving emotional-harm claims barred on summary adjudication.
- **PROOF:** Robinson v. United States, 175 F. Supp. 2d 1215 (E.D. Cal. Nov. 20, 2001) (No. Civ. S-00-1628FCDPAN) — court granted Government summary adjudication barring emotional distress damages after BLM's July 2, 1999 Lowden Ranch prescribed fire escaped. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-082` — prescribed_fire_property_valuation (`PRIMARY`)
- **DON'T:** DO NOT value destroyed personal property at peculiar or sentimental value in FTCA suits arising from an escaped federal prescribed burn.
- **WHEN:** Calculating recoverable damages for personal property damaged or destroyed by an escaped federal prescribed fire under the Federal Tort Claims Act.
- **WHY:** Courts reject peculiar or sentimental valuation in favor of objective market value as a matter of law, capping recovery at fair market worth regardless of the owner's personal attachment to items lost in the prescribed-fire escape.
- **PROOF:** Robinson v. United States, 175 F. Supp. 2d 1215 (E.D. Cal. Nov. 20, 2001) — court denied plaintiffs' cross-motion for sentimental or peculiar valuation and held market value is the proper measure for personal property lost in the BLM Lowden Ranch prescribed fire. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-083` — outdoor_burning_waste_prohibition (`PRIMARY`)
- **DON'T:** DO NOT conduct outdoor burning of non-wood or mixed domestic waste such as crossties, fiberglass, tires, or PVC pipe where local waste collection is authorized.
- **WHEN:** Managing debris disposal or open burning on land within a jurisdiction where local government provides or authorizes domestic waste collection, absent an explicit agency order, permit, or regulatory exception.
- **WHY:** Without explicit authorization from the state environmental agency's executive director or a narrow regulatory exception (such as 30 TAC §§ 111.205-111.213), burning treated timber crossties, fiberglass, tires, or PVC triggers criminal prosecution for unlawful outdoor burning under 30 TAC § 111.201.
- **PROOF:** State v. Rhine, 297 S.W.3d 301 (Tex. Crim. App. Sept. 23, 2009) (No. PD-0912-08) — defendant criminally charged under 30 TAC § 111.201 for burning crossties, fiberglass, tires, and PVC pipe where local waste collection was provided without TCEQ authorization. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-084` — outdoor_burning_nondelegation_defense (`PRIMARY`)
- **DON'T:** NEVER rely on a constitutional non-delegation or separation-of-powers challenge to quash criminal charges under state environmental agency outdoor-burning rules.
- **WHEN:** Defending against criminal enforcement of state air-quality or outdoor-burning regulations promulgated by an executive agency under a statutory health-and-safety mandate.
- **WHY:** Appellate courts uphold statutory delegations empowering environmental agencies like the TCEQ to prohibit or control outdoor waste burning (e.g., Tex. Health & Safety Code § 382.018(a)), reversing trial-court orders that quash informations on separation-of-powers grounds.
- **PROOF:** State v. Rhine, 297 S.W.3d 301 (Tex. Crim. App. Sept. 23, 2009) (affirming 255 S.W.3d 745) — Texas Court of Criminal Appeals held Tex. Health & Safety Code § 382.018(a)'s delegation of outdoor-burning control to TCEQ is constitutional and rejected the motion to quash. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-085` — well_water_cgl_pollution_exclusion (`PRIMARY`)
- **DON'T:** DO NOT rely on standard commercial general liability (CGL) insurance policies to cover liability when hauled or land-applied septage and mixed waste seep into a water well.
- **WHEN:** Hauling, storing, or disposing of septic waste combined with grease-trap, floor-pit, or car-wash waste near agricultural or residential water wells under CGL policies containing standard pollution exclusions.
- **WHY:** Courts hold that a reasonable insured understands decomposing septage seeping into a water supply is a "contaminant" and therefore a "pollutant," triggering the CGL pollution exclusion and eliminating insurer coverage via summary judgment.
- **PROOF:** Frederick W. Preisler v. Kuettel's Septic Service, LLC, 2014 WI 135 (Wis. Sup. Ct. Dec. 30, 2014) — Wisconsin Supreme Court affirmed summary judgment for Rural Mutual, Regent, and General Casualty denying coverage after septage contaminated a farm/household well drilled in 1972. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-086` — water_contamination_appellate_forfeiture (`PRIMARY`)
- **DON'T:** DO NOT omit alternative dismissal grounds won by co-defendant insurers from a petition for supreme court review in water-contamination coverage litigation.
- **WHEN:** Appealing an intermediate appellate decision in multi-insurer groundwater contamination litigation where different carriers obtained dismissal on separate alternative grounds.
- **WHY:** State supreme courts strictly enforce statutory petition-scoping rules (such as Wis. Stat. § 809.62) and decline to consider any issue or dismissal not raised in the petition for review, permanently locking in dismissal of those carriers regardless of the main ruling.
- **PROOF:** Frederick W. Preisler v. Kuettel's Septic Service, LLC, 2014 WI 135 (Wis. Sup. Ct. Dec. 30, 2014) — petitioners failed to petition for review of alternative-ground dismissals of Hastings Mutual and Secura, so the court refused to consider those claims under Wis. Stat. § 809.62. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-087` — municipal_well_spillage_proof_burden (`PRIMARY`)
- **DON'T:** DO NOT plead or try a Colorado municipal well-water petroleum contamination claim on the bare fact of tank-removal spillage and downstream injury without establishing negligence or another viable liability basis.
- **WHEN:** Pursuing tort recovery in Colorado when removal of underground kerosene or petroleum storage tanks adjacent to municipal water wells spills product into the public water supply.
- **WHY:** Under settled Colorado Supreme Court precedent, the mere happening of an accident or proof that an injury occurred does not by itself establish a defendant's negligence or liability, exposing bare spill-and-injury complaints to a motion to dismiss for failure to state a claim.
- **PROOF:** Smillie v. Continental Oil Company, 127 F. Supp. 508 (D. Colo. Dec. 13, 1954) (Civ. A. No. 4617) — Granby Dairy sued after Continental Oil spilled kerosene into Town of Granby municipal wells during tank removal; court applied Colorado's rule that accident and injury alone do not establish negligence or liability. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-088` — wildfire_arson_diversion_denial (`PRIMARY`)
- **DON'T:** DO NOT assume diagnosed psychiatric illness or substance addiction will qualify an offender for pretrial mental health diversion after igniting dried rural vegetation during wildfire season.
- **WHEN:** Evaluating pretrial mental health diversion eligibility for forest-land arson charges (e.g., Cal. Penal Code § 451(c)) involving intentional ignition of dried vegetation with an accelerant in a populated rural area during late-summer fire season.
- **WHY:** Given acute wildfire risk, combining an accelerant and open flame on dried rural vegetation during late-summer fire season creates an overwhelming probability of widespread property destruction and loss of life, leading courts to prioritize community safety and impose criminal conviction with jail and formal probation instead of diversion.
- **PROOF:** People v. Pacheco, 2d Crim. No. B311538 (Cal. Ct. App. Feb. 15, 2022) — appellate court affirmed denial of pretrial mental health diversion and upheld 330-day jail/probation sentence for schizophrenic, methamphetamine-intoxicated defendant who ignited dried vegetation with a lighter and accelerant in Ventura County. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-089` — phase_one_esa_pollution_exclusion (`PRIMARY`)
- **DON'T:** DO NOT assume a CGL or professional liability policy's pollution exclusion only bars coverage when the insured physically discharges pollutants rather than negligently missing buried tanks in a site assessment.
- **WHEN:** Performing Phase I Environmental Site Assessments (ESAs) for buyers seeking CERCLA innocent landowner defense status while relying on general or professional liability insurance containing a pollution exclusion.
- **WHY:** Even when the underlying claim alleges negligent failure to discover construction debris and buried fuel tanks rather than active dumping, federal appellate courts apply the pollution exclusion to bar the insurer's duty to defend because the claimed harm arises out of pollutants on the assessed property.
- **PROOF:** James River Insurance v. Ground Down Engineering, Inc., 540 F.3d 1270 (11th Cir. Aug. 20, 2008) (No. 07-13207) — Eleventh Circuit vacated denial and ordered summary judgment for insurer, holding pollution exclusion relieved duty to defend engineer sued for missing fuel tanks and debris in a Phase I ESA. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-090` — surface_contamination_permanent_injury_damages (`PRIMARY`)
- **DON'T:** NEVER seek only cost-of-repair jury findings in a Texas surface-estate contamination or well-reentry damage suit without also proving diminution in the land's market value.
- **WHEN:** Litigating negligent damage to rural grazing or surface land from oil-and-gas well operations or re-entry in Texas where the court may classify the resulting land injury as permanent rather than temporary.
- **WHY:** Under Texas law, if the trial court determines the surface injury is permanent, the sole legally valid measure of damages is diminution in market value; a jury finding of zero diminution voids a large repair-cost verdict and compels a take-nothing judgment for the defendant.
- **PROOF:** Mieth v. Ranchquest, Inc., 177 S.W.3d 296 (Tex. App.—Houston [1st Dist.] Mar. 17, 2005) (No. 01-02-00461-CV) — despite 100% negligence liability and jury findings of $200,000 repair costs, $88,000 fees, and $10,000 exemplary damages on a 973-acre tract, zero diminution in value produced a take-nothing judgment. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-091` — sewer_effluent_well_inverse_condemnation (`PRIMARY`)
- **DON'T:** NEVER allow a publicly assumed sewer collection system to deteriorate from untreated nondomestic waste and unmaintained lines until escaping effluent contaminates nearby residential water wells.
- **WHEN:** Operating or maintaining municipal or county sewer collection lines and manholes adjacent to private residential groundwater wells, especially after receiving notice of state or federal pollution-law violations.
- **WHY:** Allowing nondomestic waste and deferred maintenance to clog lines and release untreated effluent into private wells deprives owners of the ordinary and beneficial use of their property, constituting a compensable constitutional "taking" even without physical appropriation of the land.
- **PROOF:** Moore v. Chesterfield County, 268 S.C. 460 (S.C. May 3, 1977) — South Carolina Supreme Court affirmed overruling County's demurrer under S.C. Const. art. I, § 13 after neglected Windsor Park sewer lines clogged with nondomestic waste and contaminated residential well water for 8 months. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-092` — groundwater_contamination_limitations (`PRIMARY`)
- **DON'T:** NEVER rely solely on negligence causes of action when suing a former bulk fuel terminal owner for residual soil and groundwater contamination past the 3-year limitations period.
- **WHEN:** Downstream condominium owners or HOAs sue an original industrial landowner after third-party developers redevelop a former bulk fuel distribution terminal site.
- **WHY:** Even where a court holds that the 10-year construction-defect statute of repose does not shield the original polluting landowner, negligence claims remain independently barred by the 3-year statute of limitations and can also fail for lack of a duty of care owed by the original owner to subsequent residential purchasers.
- **PROOF:** The Estuary Owners Assn. v. Shell Oil Co., No. A145516 (Cal. Ct. App. July 26, 2017): Court of Appeal affirmed summary judgment for Shell Oil on negligence claims under the 3-year statute of limitations and lack of duty of care, even while holding the 10-year construction statute of repose inapplicable. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-093` — industrial_site_nuisance_repose (`PRIMARY`)
- **DON'T:** DO NOT assume transferring a contaminated bulk fuel distribution terminal to subsequent developers and waiting out the 10-year construction statute of repose extinguishes nuisance liability.
- **WHEN:** An original fuel-terminal operator sells a site with alleged soil and groundwater contamination to developers who later construct and sell residential condominiums.
- **WHY:** The 10-year construction statute of repose does not apply to shield the original owner's pre-development site contamination from nuisance claims; even after plaintiffs settle with developers and negligence claims are dismissed on limitations grounds, nuisance causes of action against the original owner survive summary judgment.
- **PROOF:** The Estuary Owners Assn. v. Shell Oil Co., No. A145516 (Cal. Ct. App. July 26, 2017): Court of Appeal held the trial court erred in applying the 10-year statute of repose to Shell Oil and reversed summary judgment as to the nuisance causes of action. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-094` — drought_river_effluent_assimilation (`PRIMARY`)
- **DON'T:** NEVER bypass wastewater treatment or maintain normal-flow sewage discharges into a receiving river during a multi-year drought on the assumption that historical river dilution capacity still holds.
- **WHEN:** A municipal sewage-disposal plant discharges into a river adjacent to residences (within a few hundred feet) during multi-year summer drought when streamflow falls below effluent volume.
- **WHY:** When drought reduces river volume below the capacity needed to carry away effluent, the sewage-to-water ratio spikes; operating the plant improperly or shutting down treatment to dump raw sewage concentrates untreated waste in the depleted channel, producing severe water contamination, unbearable stench forcing residents to vacate their homes, and massive insect swarms.
- **PROOF:** Jeakins v. City of El Dorado (Kan. Jan. 25, 1936): During the 1933-1934 Butler County drought, Walnut River flow became insufficient to carry effluent and the city periodically shut down treatment and dumped raw untreated sewage, forcing nearby residents from their home and causing insect outbreaks. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-095` — aquifer_leaching_ash_disposal (`PRIMARY`)
- **DON'T:** NEVER deposit electrical-generation fly ash in an abandoned gravel pit on the assumption that fly ash qualifies as inert fill safe above groundwater.
- **WHEN:** A power utility disposes of coal/generation fly ash in an unlined or abandoned gravel pit exposed to rainfall over an underground aquifer.
- **WHY:** Precipitation percolating through fly ash in permeable gravel-pit strata mobilizes and leaches constituents downward into the underlying underground aquifer, causing groundwater contamination that fails Type III inert-material licensing, violates solid waste statutes, and triggers cease-and-desist and mandatory groundwater remediation orders.
- **PROOF:** Traverse City Light & Power Board v. Home Insurance Co., 209 Mich. App. 112, 530 N.W.2d 150 (1995): Michigan DNR denied a Type III inert-materials license in 1987 and issued a 1988 cease-and-desist and groundwater remediation order after testing showed fly ash in the Samuelson gravel pit could leach with precipitation into the underground aquifer. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-096` — unpermitted_waste_testing_lag (`PRIMARY`)
- **DON'T:** NEVER operate an industrial fly-ash disposal pit for years before running groundwater and leachability tests required for an inert-waste license.
- **WHEN:** A utility dumps generation waste into an abandoned quarry or gravel pit from 1975 onward and only initiates Type III inert-material licensing and groundwater testing years later.
- **WHY:** Deferring leachability and groundwater monitoring until a post-hoc license application allows over a decade of cumulative ash deposition above the water table; when licensing tests confirm precipitation-driven aquifer leaching risk, the regulator denies the license and issues immediate cease-and-desist and groundwater remediation orders under the Solid Waste Management Act.
- **PROOF:** Traverse City Light & Power Board v. Home Insurance Co., 209 Mich. App. 112, 530 N.W.2d 150 (1995): Plaintiff dumped fly ash at the Samuelson gravel pit from 1975 to 1987, tested ash and groundwater in the early 1980s for a Type III license, and received a 1987 license denial plus a 1988 DNR cease-and-desist and remediation order. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-097` — groundwater_remediation_pollution_exclusion (`PRIMARY`)
- **DON'T:** DO NOT rely on CGL "occurrence" insurance policies containing a standard pollution exclusion to indemnify groundwater remediation liabilities from multi-year gravel-pit ash disposal.
- **WHEN:** An electric utility seeks coverage under consecutive 3-year CGL occurrence policies (1975-1981) for state-mandated remediation of groundwater contaminated by fly-ash disposal.
- **WHY:** The standard CGL pollution exclusion bars coverage for property damage arising out of the discharge, dispersal, release, or escape of smoke, soot, waste materials, contaminants, or pollutants into or upon land or water; even if a trial court grants summary disposition for the insured, an appellate court reverses coverage under that exclusion.
- **PROOF:** Traverse City Light & Power Board v. Home Insurance Co., 209 Mich. App. 112, 530 N.W.2d 150 (1995): Michigan Court of Appeals reversed the trial court's summary disposition order favoring the utility where the 1975-1981 CGL occurrence policies excluded property damage from discharging or releasing waste materials or pollutants into land or water. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-098` — negative_rigging_rope_handling (`PRIMARY`)
- **DON'T:** NEVER lock off or snub a negative-rigged tree top or heavy trunk chunk abruptly instead of letting the lowering line run smoothly.
- **WHEN:** When negative-rigging a tree top or heavy trunk section through a block mounted on the same spar while spiked into the tree.
- **WHY:** Halting the falling wood abruptly converts its momentum into an extreme shock load on the stem, whipping the spar violently, popping the climber's gaffs out of the wood, and slamming or spiking the climber into the trunk.
- **PROOF:** Bino H ('Expert Arborist Reacts to Deadly Tree Rigging Fails') contrasting failed top/chunk drops—where locking off the line violently shakes the spar and knocks the climber's spikes out—with smooth run-off drops. ([source](https://www.youtube.com/watch?v=3Nkuv57jUBU))

### `HYDRO-100` — ground_rigging_rope_safety (`PRIMARY`)
- **DON'T:** NEVER wrap a rigging line around your waist or form a closed loop around your hand while tending a lowering device on the ground.
- **WHEN:** When operating a Port-A-Wrap, bollard, or friction lowering line on the ground while heavy limbs or trunk sections are cut overhead.
- **WHY:** If insufficient wraps are taken or a heavy piece surges, a looped rope cinches onto your hand or waist faster than you can react to let go, pulling your body violently off the ground or slamming you straight into the trunk.
- **PROOF:** Bino H ('Expert Arborist Reacts to Deadly Tree Rigging Fails') and Guilty of Treeson ('Professional Arborist Reacts to TREE CUTTING FAILS!') reviewing clips where ground workers got launched into the tree or went flying on the rope. ([source](https://www.youtube.com/watch?v=3Nkuv57jUBU))

### `HYDRO-103` — hazard_tree_rigging (`PRIMARY`)
- **DON'T:** NEVER put heavy dynamic shock loads on a rigging point in a tree that is being removed for decline, disease, or decay.
- **WHEN:** When rigging tops or heavy wood sections out of dying, diseased, or potentially decayed removal trees while tied into the same spar.
- **WHY:** Declining trees often conceal severe internal wood rot that reduces structural strength; sudden shock loads from oversized drops or abrupt braking can snap the spar or rigging anchor underneath the climber.
- **PROOF:** Bino H ('Expert Arborist Reacts to Deadly Tree Rigging Fails') warning that removal trees are frequently diseased or decayed and cannot safely absorb huge shock loads when climbers work high in the stem. ([source](https://www.youtube.com/watch?v=3Nkuv57jUBU))

### `HYDRO-104` — felling_split_trunk_hinge_alignment (`PRIMARY`)
- **DON'T:** DO NOT align your directional notch and hinge wood parallel to a vertical seam or internal crack in a hollow or split trunk.
- **WHEN:** When felling or sectioning a hollow, rotten, or seam-cracked trunk (such as an old hemlock with vertical frost/rot seams).
- **WHY:** Running the hinge parallel to a crack lets the two halves separate along the seam under felling stress instead of holding together, causing the trunk to split apart and collapse in multiple directions at once.
- **PROOF:** Guilty of Treeson ('Professional Arborist Reacts to TREE CUTTING FAILS!') analyzing a hollow, rotten hemlock with a seam that split apart and fell in every direction around an experienced timber faller. ([source](https://www.youtube.com/watch?v=pL61g-cCiuc))

### `HYDRO-105` — crane_tree_removal_rigging (`PRIMARY`)
- **DON'T:** NEVER allow a crane-rigged tree section to drop, swing, or gain free momentum before the crane cable supports the static load.
- **WHEN:** When making the severing cut on a trunk section or limb suspended from a crane during a tree removal pick.
- **WHY:** Any drop or lateral swing multiplies the effective load (a 1,000 lb piece dropping into the line shocks like a 10,000 lb load) and amplifies boom flex, violently jarring the boom and tipping the crane over.
- **PROOF:** Guilty of Treeson ('Professional Arborist Reacts to TREE CUTTING FAILS!') reacting to a crane failure where a stripped log swung into the crane and tipped it, noting a 1,000 lb drop turns into ~10,000 lbs of dynamic force. ([source](https://www.youtube.com/watch?v=pL61g-cCiuc))

### `HYDRO-106` — directional_felling_face_cuts (`PRIMARY`)
- **DON'T:** DO NOT cut a shallow, narrow face notch when pulling or wedging a back-leaning tree toward the opposite direction.
- **WHEN:** When felling a tree with backward lean using pull lines or wedges to bring it over against gravity.
- **WHY:** Once the tree tips slightly and a shallow notch closes, there is no face cut or hinge steering left; forcing it further snaps the holding wood and releases the tree straight backward in the direction of its natural lean.
- **PROOF:** Guilty of Treeson ('Professional Arborist Reacts to TREE CUTTING FAILS!') explaining how a pulled back-leaning tree started going, stopped when its shallow notch closed, and snapped backward onto its lean. ([source](https://www.youtube.com/watch?v=pL61g-cCiuc))

### `HYDRO-107` — ladder_felling_hazards (`PRIMARY`)
- **DON'T:** NEVER fell or top a tree from a ladder, and DO NOT cut straight through a trunk without a proper releasing face cut.
- **WHEN:** When cutting a tree stem or large top above ground level using a ladder leaned against or beside the tree.
- **WHY:** Cutting straight through without a releasing face notch causes wood fibers to hang on until the tip strikes the ground, catapulting the butt violently backward straight into the ladder faster than any operator can descend.
- **PROOF:** Guilty of Treeson ('Professional Arborist Reacts to TREE CUTTING FAILS!') analyzing multiple ladder-felling fails where trunks peeled back off the stump and smashed straight into ladders before the cutters could bail. ([source](https://www.youtube.com/watch?v=pL61g-cCiuc))

### `HYDRO-109` — directional_felling_notch_precision (`PRIMARY`)
- **DON'T:** DO NOT leave an unintended bypassed cut (Dutchman) inside the directional face notch before starting your back cut.
- **WHEN:** When matching the top and bottom cuts of a directional face notch before making the back cut on a heavy or brittle tree.
- **WHY:** A bypassed notch cut forces the wood faces to collide unevenly mid-fall, concentrating extreme torsional shock that can cause the trunk to twist, jump off the stump, or explode outward toward anyone standing close.
- **PROOF:** Guilty of Treeson ('Professional Arborist Reacts to TREE CUTTING FAILS!') diagnosing a standing trunk that violently exploded mid-fall due to an apparent unintended Dutchman while bystanders stood nearby. ([source](https://www.youtube.com/watch?v=pL61g-cCiuc))

### `HYDRO-110` — hinge_holding_wood_control (`PRIMARY`)
- **DON'T:** DO NOT cut through your holding wood while pushing on a stem, and DO NOT try to wedge a heavy side-leaning tree sideways against its lean.
- **WHEN:** When making the back cut on a tree with strong lateral weight or pushing a cut section over while the saw is still in the kerf.
- **WHY:** Severing the hinge—or forcing a side-weighted tree sideways onto stressed hinge wood with wedges—causes the hinge to snap prematurely, immediately surrendering control to gravity so the tree falls sideways or kicks back into the sawyer.
- **PROOF:** Guilty of Treeson ('Professional Arborist Reacts to TREE CUTTING FAILS!') reviewing both a heavy fir wedging failure and a pushed top where the cutter severed his holding wood and got brushed in the face. ([source](https://www.youtube.com/watch?v=pL61g-cCiuc))

### `HYDRO-111` — barber_chair_prevention (`PRIMARY`)
- **DON'T:** NEVER make a straight back cut into a leaning or tensioned trunk without first cutting a directional face notch on the front side.
- **WHEN:** When felling any standing tree or tensioned stem with forward lean that exerts bending stress during the back cut.
- **WHY:** Without a front notch allowing the trunk to fold and close, opposing tension and compression forces split the stem vertically upward from the kerf, creating an explosive barber chair that kicks backward into the operator.
- **PROOF:** Guilty of Treeson ('Professional Arborist Reacts to TREE CUTTING FAILS!') reacting to back-to-back barber chair failures where cutters made straight back cuts with zero face notch. ([source](https://www.youtube.com/watch?v=pL61g-cCiuc))

### `HYDRO-112` — utility_line_clearance_rigging (`PRIMARY`)
- **DON'T:** NEVER rig an oversized leader near energized power lines and let the ground crew run the line all the way to the ground.
- **WHEN:** When rigging down large tops or leaders (such as heavy cottonwood limbs) in close proximity to overhead electrical conductors.
- **WHY:** Taking too big a piece forces the ground operator to let the line run to avoid shock-loading the tree, dropping the heavy leader straight through the energized wire zone and triggering line failures and electrical arcs.
- **PROOF:** Guilty of Treeson ('Professional Arborist Reacts to TREE CUTTING FAILS!') recounting his own career incident where he cut too large a cottonwood leader and the ground guy let it run, swiping power lines and causing fireballs. ([source](https://www.youtube.com/watch?v=pL61g-cCiuc))

### `HYDRO-113` — felling_escape_route_execution (`PRIMARY`)
- **DON'T:** NEVER stay at the stump as a felled tree commits to the fall; immediately retreat along a 45-degree escape path away from the stump.
- **WHEN:** Immediately as the back cut releases a felled tree—especially short, bushy pines with tough limbs or stems prone to barber-chairing.
- **WHY:** Tough lower limbs and explosive splits drive felled tree butts backward and upward across the stump zone, striking anyone lingering directly behind or beside the cut instead of retreating 45 degrees clear.
- **PROOF:** Guilty of Treeson ('Professional Arborist Reacts to TREE CUTTING FAILS!') reacting to a cutter hit at the stump by a barber-chair/kickback, and noting short bushy pines bounce their butts wildly on impact. ([source](https://www.youtube.com/watch?v=pL61g-cCiuc))

### `HYDRO-114` — fire_hazard_tree_work (`PRIMARY`)
- **DON'T:** NEVER throw burning or smoldering wood chunks down onto dry, fluffy palm skirts or dead fibrous foliage below.
- **WHEN:** When cutting trees or palms where exhaust heat, sparks, or electrical contact has ignited a chunk of wood or bark.
- **WHY:** Dry, fibrous palm fronds ignite almost instantaneously upon contact with burning wood, turning a small isolated ember into a rapid, uncontrollable palm fire beneath the climber.
- **PROOF:** Guilty of Treeson ('Professional Arborist Reacts to TREE CUTTING FAILS!') reacting to a clip where a sawyer tossed a muffler-ignited burning chunk straight onto a fluffy palm below. ([source](https://www.youtube.com/watch?v=pL61g-cCiuc))

### `HYDRO-001` — aquifer_hydrogeology (`ENCYC`)
- **DON'T:** NEVER extract groundwater at pumping rates exceeding an aquifer's equilibrium safe yield (long-term recharge rate).
- **WHEN:** Municipal or agricultural groundwater pumping regimes drawing from aquifers with insufficient natural or artificial recharge.
- **WHY:** Pumping beyond equilibrium yield dewaters pore spaces, inducing permanent soil compression and land subsidence while altering soil chemistry and degrading local microclimates and long-term aquifer storage capacity.
- **PROOF:** Aquifer overdrafting failures causing irreversible soil compression, land subsidence, soil chemistry degradation, and loss of aquifer utility. ([source](https://en.wikipedia.org/wiki/Groundwater_depletion))

### `HYDRO-002` — aquifer_hydrogeology (`ENCYC`)
- **DON'T:** DO NOT manage long-term groundwater extraction using "safe yield" (long-term recharge rate alone) when surface-water systems depend on the aquifer; cap withdrawals at "sustainable yield" instead.
- **WHEN:** Permitting indefinite groundwater withdrawals in basins where aquifer levels sustain streams, wetlands, or surface water hydrology.
- **WHY:** Safe yield ignores surface-water depletion; pumping up to the long-term recharge rate can preserve gross aquifer balance while still inflicting negative hydrological impacts on connected surface water bodies, violating sustainable yield.
- **PROOF:** Hydrogeological distinction between safe yield and sustainable yield in groundwater depletion management where recharge-only caps still cause negative surface-water impacts. ([source](https://en.wikipedia.org/wiki/Groundwater_depletion))

### `HYDRO-003` — aquifer_hydrogeology (`ENCYC`)
- **DON'T:** DO NOT design extraction wells or surface-infiltration recharge programs for a confined aquifer as if it were an unconfined aquifer.
- **WHEN:** Siting groundwater wells or artificial recharge basins across stratified subsurface formations.
- **WHY:** Confined aquifers are sealed beneath an impermeable aquitard through which water cannot be extracted or recharged vertically from the surface, whereas unconfined aquifers lack an aquitard and behave like borrowed storage that depletes rapidly unless matched by direct natural or artificial recharge.
- **PROOF:** Structural hydrogeological mechanics of aquitard-capped confined aquifers versus unconfined aquifers requiring matched natural or artificial recharge. ([source](https://en.wikipedia.org/wiki/Groundwater_depletion))

### `HYDRO-004` — coastal_hydrology (`ENCYC`)
- **DON'T:** NEVER pump freshwater from coastal wells faster than freshwater hydraulic head can oppose denser seawater below.
- **WHEN:** Coastal freshwater aquifers hydraulically connected to seawater, especially under sea-level rise or hurricane storm surges.
- **WHY:** Saline water has higher mineral content, making it denser with higher water pressure than freshwater; pumping drops the freshwater level and lowers its pressure, allowing denser saltwater to push inland beneath the freshwater lens.
- **PROOF:** Coastal groundwater hydrology where extraction drawdown reduces freshwater pressure relative to higher-density saline water, causing inland saline encroachment into drinking-water aquifers. ([source](https://en.wikipedia.org/wiki/Saltwater_intrusion))

### `HYDRO-005` — coastal_hydrology (`ENCYC`)
- **DON'T:** DO NOT cut unbuffered navigation, agricultural, or drainage channels directly from marine waters into coastal freshwater zones.
- **WHEN:** Low-lying coastal plains with surface channels linking seawater to freshwater basins or coastal aquifers.
- **WHY:** Open navigation and drainage channels bypass subsurface hydraulic resistance and provide direct low-friction conduits for seawater—amplified by sea-level rise or storm surges—to penetrate inland.
- **PROOF:** Hydrological observations of saltwater intrusion identifying navigation, agricultural, and drainage channels as direct conduits for inland saline movement. ([source](https://en.wikipedia.org/wiki/Saltwater_intrusion))

### `HYDRO-006` — coastal_hypoxia_hydrology (`ENCYC`)
- **DON'T:** DO NOT permit riverine agricultural and urban nutrient loads to drive dissolved oxygen (DO) in enclosed lakes or coastal basins to <=2 mg O2/L, and NEVER below 0.5 mg O2/L.
- **WHEN:** Inhabited coastal zones and large enclosed water bodies fed by nutrient-rich rivers.
- **WHY:** Excess nutrients fuel dense surface productivity whose sinking organic matter is respired at the bottom, stripping dissolved oxygen so aquatic flora and fauna flee at <=2 mg O2/L (hypoxia) and suffer mass mortality below 0.5 mg O2/L (anoxia).
- **PROOF:** Hypoxic and anoxic dead zones in the Baltic Sea, northern Gulf of Mexico, Chesapeake Bay, and Lake Erie (146 dead zones up to 70,000 km2 documented by UNEP in 2004; 405 dead zones worldwide in a 2008 study). ([source](https://en.wikipedia.org/wiki/Dead_zone_%28ecology%29))

### `HYDRO-007` — cryosphere_carbon_accounting (`ENCYC`)
- **DON'T:** DO NOT omit thawing permafrost biomass emissions from global and regional carbon budgets once sub-active-layer ground exceeds 0 °C (32 °F).
- **WHEN:** Permafrost zones (soils continuously <0 °C for >=2 years, up to >1,500 m deep) undergoing climate warming beneath the seasonal active layer.
- **WHY:** Permafrost locks away millennia of undecomposed dead biomass; once temperatures rise above 0 °C, microbial decomposition resumes and releases greenhouse gases in an amplifying climate-change feedback loop.
- **PROOF:** Cryosphere carbon-cycle studies across ~18 million km² of Northern Hemisphere permafrost (15% of exposed Northern Hemisphere land, frozen up to 700,000 years) confirming thaw emissions impact global carbon budgets. ([source](https://en.wikipedia.org/wiki/Permafrost))

### `HYDRO-008` — cryosphere_carbon_accounting (`ENCYC`)
- **DON'T:** DO NOT assume a fixed CO2-only or methane-only emission profile when modeling thawing permafrost carbon release.
- **WHEN:** Carbon-budget modeling of thawing Arctic tundra, subsea sediment, or high-mountain permafrost such as the Tibetan Plateau.
- **WHY:** Local conditions at the time of thaw determine whether decomposing biomass emits carbon dioxide or methane; ignoring this split misstates radiative forcing and carbon-budget trajectories.
- **PROOF:** Permafrost thaw carbon-cycle research demonstrating that thaw-time conditions govern CO2 vs. methane partitioning and drive major projection uncertainty in global carbon budgets. ([source](https://en.wikipedia.org/wiki/Permafrost))

### `HYDRO-009` — dam_safety_ihl (`ENCYC`)
- **DON'T:** NEVER treat impounding dams as ordinary civil targets or omit downstream catastrophic-release protections in conflict and hazard law.
- **WHEN:** Armed conflict, targeting assessments, or civil-protection planning involving reservoirs, spillways, or hydroelectric impoundments.
- **WHY:** Destruction or breach triggers a sudden, rapid, uncontrolled release of impounded water that obliterates downstream civilian populations and environments at catastrophic scale.
- **PROOF:** International humanitarian law designation of dams as "installations containing dangerous forces" and the 1975 Banqiao Reservoir Dam and Henan Province multi-dam failure (estimated 171,000 killed, 11 million homeless). ([source](https://en.wikipedia.org/wiki/Dam_failure))

### `HYDRO-010` — dryland_soil_hydrology (`ENCYC`)
- **DON'T:** DO NOT strip vegetative cover in dryland watersheds through agricultural tillage, overgrazing, or fuelwood deforestation.
- **WHEN:** Arid and semi-arid drylands (40-41% of Earth's land area) subject to drought, wind, or intense seasonal flash floods.
- **WHY:** Because erosion and runoff decrease exponentially with vegetation cover, stripping vegetation drives an exponential surge in topsoil loss—wind and flash floods strip unprotected dry topsoil, exposing infertile subsoils that bake in the sun into an impermeable, unproductive hardpan.
- **PROOF:** 1980s Sahel drought and desertification crisis (alongside desertification across the Gobi Desert/Mongolia and South America, threatening >2 billion dryland inhabitants). ([source](https://en.wikipedia.org/wiki/Desertification))

### `HYDRO-013` — eutrophication_water_quality (`ENCYC`)
- **DON'T:** DO NOT discharge nitrogen- or phosphorus-laden agricultural fertilizer runoff or nutrient pollution into slow-flushing freshwater or marine water bodies.
- **WHEN:** Freshwater lakes, reservoirs, or coastal marine systems receiving agricultural fertilizer or nutrient-polluted drainage.
- **WHY:** Nitrogen and phosphorus oversupply triggers rapid microscopic unicellular algae and cyanobacteria proliferation (eutrophication), blocking sunlight from reaching submerged organisms, depleting dissolved oxygen, and—in toxin-secreting HABs—poisoning fish and rendering municipal water supplies and fisheries unsafe.
- **PROOF:** Harmful algal bloom (HAB) eutrophication events causing mass fish die-offs, municipal drinking-water cutoffs, and state fishery closures (as well as end-Permian warming-driven blooms that delayed post-extinction biotic recovery). ([source](https://en.wikipedia.org/wiki/Algal_bloom))

### `HYDRO-014` — geotechnical_hydrology (`ENCYC`)
- **DON'T:** DO NOT pump groundwater or petroleum from sedimentary basins at rates that strip pore-pressure support from compressible strata.
- **WHEN:** Basins underlain by unconsolidated sediments subjected to high-demand groundwater or petroleum extraction.
- **WHY:** Withdrawing subsurface fluids depressurizes the reservoir and triggers gradual sediment compaction with little or no horizontal movement, permanently dropping the ground surface by up to 9 meters and damaging surface infrastructure.
- **PROOF:** Global geotechnical subsidence records documenting vertical ground sinking of up to 9 meters (30 ft) and hundreds of millions of U.S. dollars in damages from groundwater and petroleum withdrawal. ([source](https://en.wikipedia.org/wiki/Subsidence))

### `HYDRO-015` — geotechnical_hydrology (`ENCYC`)
- **DON'T:** NEVER alter groundwater flow regimes or site heavy surface works above carbonate rock without accounting for subsurface dissolution.
- **WHEN:** Substrates containing underlying carbonate rock exposed to sustained groundwater circulation or altered drainage.
- **WHY:** Groundwater dissolves carbonate bedrock from below, removing structural roof support and inducing downward vertical subsidence independent of slope-failure mechanics.
- **PROOF:** Geotechnical and geological subsidence records identifying dissolution of underlying carbonate rock by groundwater as a direct mechanism of vertical surface collapse. ([source](https://en.wikipedia.org/wiki/Subsidence))

### `HYDRO-016` — hydrology_flood_warning (`ENCYC`)
- **DON'T:** NEVER rely on riverine flood-warning assumptions (>6-hour lead time) in washes, dry lakes, depressions, or steep catchments.
- **WHEN:** Heavy rain from severe thunderstorms, hurricanes, or tropical storms, rapid snow/ice melt, or dam breaches in low-lying washes, rivers, dry lakes, and depressions.
- **WHY:** Flash floods develop in fewer than six hours between rainfall and flood onset, outrunning standard slow-rise flood warnings, stripping unadapted floodplain vegetation, and burying floodplains under heavy sediment loads.
- **PROOF:** U.S. meteorological hazard statistics showing flash floods (under 6-hour onset) kill more people in an average year than lightning, tornadoes, or hurricanes. ([source](https://en.wikipedia.org/wiki/Flash_flood))

### `HYDRO-017` — municipal_water_chemistry (`ENCYC`)
- **DON'T:** NEVER switch a municipal water distribution system containing aging lead pipes to a new river source without applying corrosion inhibitors.
- **WHEN:** Municipalities with legacy lead plumbing undergoing fiscal-emergency or supply-contract water source transitions.
- **WHY:** Source water lacking corrosion inhibitors corrodes aging distribution pipes and leaches lead directly into tap water—inflicting irreversible IQ and neurological harm on children—and destabilizes system chemistry linked to deadly Legionnaires' disease outbreaks.
- **PROOF:** 2014-2019 Flint water crisis after emergency manager Darnell Earley switched Flint from Detroit (Lake Huron/Detroit River) water to the Flint River without corrosion control, exposing ~100,000 residents and 6,000-12,000 children to lead and coinciding with a Genesee County Legionnaires' outbreak (12 dead, 87 sickened). ([source](https://en.wikipedia.org/wiki/Flint_water_crisis))

### `HYDRO-020` — urban_stormwater_sewerage (`ENCYC`)
- **DON'T:** DO NOT operate a combined gravity sewer carrying both sanitary sewage and urban stormwater without CSO storage, retention basins, treatment capacity expansion, or sewer separation.
- **WHEN:** Rainstorms or high-runoff events in combined-sewer catchments where diluted sewage plus surface runoff exceeds treatment-plant capacity or maximum transmission flowrate.
- **WHY:** Excess stormwater suspends roof, street, and storage-yard pollutants (sediment, heavy metals, organic compounds, animal waste, oil, and grease) and trips relief systems that dump raw human and industrial waste directly into rivers, streams, and coastal waters.
- **PROOF:** Combined Sewer Overflow (CSO) discharges causing beach closures, contaminated shellfish beds unsafe for consumption, and temporary contamination of municipal drinking-water sources. ([source](https://en.wikipedia.org/wiki/Combined_sewer))

### `HYDRO-021` — urban_stormwater_sewerage (`ENCYC`)
- **DON'T:** DO NOT allow peak stormwater runoff to overload individual tributary branches of a combined sewer system without retention, flow reduction, or green infrastructure.
- **WHEN:** Exceptionally high surface runoff during large rainstorms entering constrained tributary branches of a gravity combined sewer.
- **WHY:** Hydraulic overload on an individual tributary branch pressurizes and reverses the gravity line until raw sewage erupts from building input fixtures such as toilets, flooding inhabited buildings with toxic sewage-runoff mixtures.
- **PROOF:** Urban combined-sewer tributary backups during large rainstorms forcing toxic sewage-runoff mixtures out of building fixtures and flooding inhabited interiors. ([source](https://en.wikipedia.org/wiki/Combined_sewer))

### `HYDRO-022` — wetland_hydrology (`ENCYC`)
- **DON'T:** NEVER drain stagnant water or introduce aerobic conditions into peatland wetlands (bogs, mires, fens, or peat swamp forests).
- **WHEN:** Histosol peatlands where flooding or stagnant water blocks atmospheric oxygen and Sphagnum moss maintains acidic, slow-decomposition conditions.
- **WHY:** Stagnant water is the sole barrier keeping oxygen out so annual biomass production exceeds decomposition; draining or aerating peat breaks the equilibrium, accelerates decay of millennial carbon stores (1.5–2.3 m deposits), and flips the sink.
- **PROOF:** Peatland ecosystem studies covering 3.7 million km² (~4 trillion m³ of peat) showing anaerobic, acidic, waterlogged conditions are required to maintain the planet's most efficient carbon sink. ([source](https://en.wikipedia.org/wiki/Peat))

### `HYDRO-023` — wetland_hydrology (`ENCYC`)
- **DON'T:** DO NOT parameterize peatland hydrological models with uniform saturated hydraulic conductivity or homogeneous organic-matter values.
- **WHEN:** Groundwater flow, drainage, or wetland-restoration modeling in bogs, fens, pocosins, and peat swamp forests.
- **WHY:** Peat exhibits high spatial heterogeneity in organic-matter content and saturated hydraulic conductivity, so uniform-parameter models mispredict local water-table drawdown and oxygen intrusion zones.
- **PROOF:** Empirical peat-soil hydrology findings establishing high spatial heterogeneity in both organic matter content and saturated hydraulic conductivity across histosols. ([source](https://en.wikipedia.org/wiki/Peat))

### `HYDRO-024` — wildfire_atmospheric_dynamics (`ENCYC`)
- **DON'T:** DO NOT treat contracting smoke eddies near intense wildfire heat as harmless dust devils or assume vortex hazards require a thunderstorm aloft.
- **WHEN:** Wildfire fronts combining intense buoyant heat lifting with turbulent fire-generated surface winds.
- **WHY:** Even without a cloud-base mesocyclone, surface-wind vorticity and rising heat contract eddies into tornado-like vortices that ingest burning debris and combustible gases, rapidly transporting flame and embers.
- **PROOF:** Surface fire-whirl vortices documented in intense wildfires where heat-induced lifting and surface wind turbulence contract into debris- and gas-ingesting columns without a mesocyclone aloft. ([source](https://en.wikipedia.org/wiki/Fire_whirl))

### `HYDRO-025` — wildfire_suppression_tactics (`ENCYC`)
- **DON'T:** DO NOT route a wildfire crew downhill toward a river or valley floor when fire on an adjacent slope can cast unseen spot fires ahead of the escape path.
- **WHEN:** Steep canyon or gulch operations where terrain or smoke blocks line-of-sight down-drainage between a retreating crew and a river safety zone.
- **WHY:** Unseen spot fires igniting ahead of the descent sever the valley-bottom escape route, trapping the crew in the worst terrain geometry and forcing an exhausted reversal uphill ahead of the advancing main fire.
- **PROOF:** August 5, 1949 Mann Gulch fire (Helena National Forest, Montana), where 16 USFS firefighters descending toward the river to escape a north-facing slope fire were cut off by an unseen spot fire ahead of them. ([source](https://en.wikipedia.org/wiki/Mann_Gulch_fire))

### `HYDRO-026` — wildfire_suppression_tactics (`ENCYC`)
- **DON'T:** NEVER attempt to outrun a wildfire uphill across dry grass when up-canyon winds and slope gradient align.
- **WHEN:** Steep slopes covered in cured fine fuels (dry grass) with up-gulch winds pushing fire from below.
- **WHY:** Aligned wind, steep slope, and fast-igniting fine fuels compound fire spread rate far beyond human uphill running speed, inevitably overrunning retreating personnel.
- **PROOF:** 1949 Mann Gulch fire fatality of 12 smokejumpers and 1 ground firefighter overrun while retreating uphill on a dry, grassy south-facing slope under up-gulch winds (Norman Maclean, Young Men and Fire, 1992). ([source](https://en.wikipedia.org/wiki/Mann_Gulch_fire))

### `HYDRO-027` — wildfire_suppression_tactics (`ENCYC`)
- **DON'T:** DO NOT keep fleeing uphill through unburned grass ahead of an overtaking flame front when an emergency escape fire ("the black") can be lit and entered.
- **WHEN:** Imminent fire overrun on grassy slopes where foot retreat cannot reach a fuel-free rock ridge or barrier before impact.
- **WHY:** Remaining in continuous unburned grass feeds the oncoming flame front directly over the crew, whereas burning out a fuel-depleted pocket and lying face down in the black removes local combustion fuel so the main flame front divides around the pocket.
- **PROOF:** 1949 Mann Gulch fire: Foreman Wagner Dodge survived unharmed by lighting an emergency escape fire and lying face down in the black while the main fire split and passed around him, whereas crews fleeing uphill in unburned fuel were fatally burned (save two who reached a rock-ridge crack). ([source](https://en.wikipedia.org/wiki/Mann_Gulch_fire))

## Tier A — Empirical Failure Modes & Postmortems (45)

### `HYDRO-057` — urban_flood_bgi_optimization (`PRIMARY`)
- **DON'T:** NEVER optimize urban Blue-Green Infrastructure placement and sizing against a single extreme rainstorm return period such as T=100 years.
- **WHEN:** When sizing and spatially allocating urban Blue-Green Infrastructure (BGI) using distributed hydrodynamic models and genetic algorithms (NSGA-II) under damage-cost or benefit-cost objectives.
- **WHY:** Spatial layouts and combined capacities tuned solely to a 100-year storm overfit one extreme runoff regime and perform poorly across shorter, more frequent return periods (10- to 50-year storms), severely degrading Median Risk Difference, Maximum Risk Difference, and Area Under Pareto Front compared to multi-return-period composite optimization.
- **PROOF:** "Robust blue-green urban flood risk management optimised with a genetic algorithm for multiple rainstorm return periods" (arXiv:2502.12174v2) showed that 100-year-optimized BGI designs perform poorly at shorter return periods, whereas composite optimization across T={10, 20, 30, 50, 100} years using DDC and EAD improved MedRD by 22% and AUPF by 73% at T=20 and MaxRD by 23% at T=50. ([source](http://arxiv.org/abs/2502.12174v2))

### `HYDRO-058` — ahp_flood_risk_mapping (`PRIMARY`)
- **DON'T:** DO NOT evaluate Analytic Hierarchy Process (AHP) flood risk judgment matrices directly at the individual pixel level.
- **WHEN:** When constructing multi-criteria AHP flood risk estimation models where expert judgment matrices assign relative weights across basin risk indicators.
- **WHY:** Pixel-based AHP models fluctuate intensively when judgment matrix definitions change, making flood risk maps fragile to subjective weight perturbations; aggregating indicators within sub-watersheds delimited via multiple flow direction (MFD) stabilizes model sensitivity and raises both correct ratio and fit ratio.
- **PROOF:** "Evaluating the weight sensitivity in AHP-based flood risk estimation models" (arXiv:2107.13368v1), validated against July 2020 remote-sensing flood areas in the Chaohu basin, Anhui province, China, found intensive sensitivity in pixel-based AHP while MFD sub-watershed AHP increased correct ratio by >35% and fit ratio by >5%. ([source](http://arxiv.org/abs/2107.13368v1))

### `HYDRO-059` — watershed_zonal_flood_modeling (`PRIMARY`)
- **DON'T:** DO NOT aggregate runoff-converging terrain indicators (slope and distance from stream) using pixel-local values instead of sub-watershed maximum zonal statistics.
- **WHEN:** When estimating flood disaster risk across basins where upland surface runoff converges downslope toward stream networks.
- **WHY:** Pixel-level indicators evaluate each cell independently and fail to capture the physical threat propagated by neighboring runoff-contributing source cells within the same drainage unit; constraining stream-distance and slope via Multiple Flow Direction (MFD) sub-watershed maximum zonal statistics captures upstream convergence and sharply increases flood-extent accuracy.
- **PROOF:** "An extended watershed-based zonal statistical AHP model for flood risk estimation: Constraining runoff converging related indicators by sub-watersheds" (arXiv:2107.02043v1) showed MFD sub-watershed maximum zonal statistics improved correct ratio from 67% to 83% (validation 1) and 23% to 60% (validation 2) over pixel-based AHP in the Chaohu basin. ([source](http://arxiv.org/abs/2107.02043v1))

### `HYDRO-060` — flash_flood_ml_susceptibility (`PRIMARY`)
- **DON'T:** NEVER model flash flood susceptibility using pixel-independent tabular ML classifiers (RF, XGBoost, LightGBM) in topographically connected river basins.
- **WHEN:** When mapping flash flood susceptibility at fine resolution (e.g., 30 m environmental layers) across mountainous or valley-routed drainage networks.
- **WHY:** Tabular pixel-based classifiers treat every grid cell independently and discard the hydrological routing fact that upstream flooding propagates hazard downstream along valley networks; encoding directed watershed connectivity in a Graph Neural Network yields a +0.097 AUC gain over pixel-based ensembles.
- **PROOF:** "Flood Risk Follows Valleys, Not Grids: Graph Neural Networks for Flash Flood Susceptibility Mapping in Himachal Pradesh with Conformal Uncertainty Quantification" (arXiv:2603.15681v1), evaluated over 460 sub-watersheds, 1,700 directed edges, and 3,000 Sentinel-1 SAR events (2018-2023), showed GraphSAGE achieved AUC = 0.978 +/- 0.017 vs. 0.881 for the best pixel-based baseline. ([source](http://arxiv.org/abs/2603.15681v1))

### `HYDRO-061` — hydrological_model_validation (`PRIMARY`)
- **DON'T:** NEVER use random train-test splits to benchmark spatial flash flood susceptibility models across connected watersheds.
- **WHEN:** When cross-validating ML or GNN flood susceptibility models built from multi-basin remote-sensing flood inventories and spatial environmental covariates.
- **WHY:** Spatial autocorrelation and shared basin hydrology between neighboring training and test samples leak target signal across random splits, inflating reported AUC by 5 to 15 percentage points and masking generalization failures on unseen basins that leave-one-basin-out spatial cross-validation exposes.
- **PROOF:** "Flood Risk Follows Valleys, Not Grids: Graph Neural Networks for Flash Flood Susceptibility Mapping in Himachal Pradesh with Conformal Uncertainty Quantification" (arXiv:2603.15681v1) reports that random splits inflate AUC by 5-15% relative to leave-one-basin-out spatial cross-validation. ([source](http://arxiv.org/abs/2603.15681v1))

### `HYDRO-062` — flood_uncertainty_quantification (`PRIMARY`)
- **DON'T:** DO NOT assume nominal 90% conformal prediction coverage holds uniformly inside high-risk flood zones when ground-truth labels come from Sentinel-1 SAR inventories.
- **WHEN:** When using conformal prediction intervals from SAR-trained flood susceptibility models to quantify risk for critical infrastructure such as highways, bridges, and hydro installations.
- **WHY:** Marginal conformal guarantees do not prevent conditional under-coverage when Sentinel-1 SAR flood detection errors concentrate in complex terrain or high-hazard corridors; SAR label noise degrades empirical coverage in high-risk zones to 45-59% despite an 82.9% overall test-set coverage.
- **PROOF:** "Flood Risk Follows Valleys, Not Grids: Graph Neural Networks for Flash Flood Susceptibility Mapping in Himachal Pradesh with Conformal Uncertainty Quantification" (arXiv:2603.15681v1) found that a 90% conformal predictor achieved 82.9% empirical coverage on the held-out 2023 test set but dropped to 45-59% coverage in high-risk zones due to SAR label noise. ([source](http://arxiv.org/abs/2603.15681v1))

### `HYDRO-063` — streamflow_forecasting_transfer (`PRIMARY`)
- **DON'T:** NEVER deploy a data-driven streamflow forecasting model trained solely on historical reanalysis inputs directly onto operational NWP weather forecasts without forecast-domain fine-tuning.
- **WHEN:** When running recurrent global streamflow models (e.g., LSTMs) in operational flood-preparedness pipelines across 1- to 10-day forecast lead times.
- **WHY:** Operational weather forecasts (e.g., ECMWF HRES, GraphCast) exhibit growing bias, dispersion, and error structure across lead times that are absent from historical reanalysis data; without two-stage transfer learning and mixed fine-tuning, this covariate shift causes forecast skill to decay rapidly with lead time.
- **PROOF:** "KNOU-Flood: Advancing global streamflow forecasting with lead-aware probabilistic machine learning" (arXiv:2610.20640v1), benchmarked across 2,099 test basins (2021-2023), documents progressive lead-time skill degradation when reanalysis-trained models are driven by operational forecasts, mitigated by two-stage transfer learning and mixed fine-tuning. ([source](http://arxiv.org/abs/2610.20640v1))

### `HYDRO-064` — streamflow_forecast_window_encoding (`PRIMARY`)
- **DON'T:** DO NOT feed a single scalar forecast lead time uniformly across the entire temporal input window of a recurrent streamflow model.
- **WHEN:** When conditioning sequence models (e.g., LSTMs with long historical lookback windows such as 424 days) on multi-day operational meteorological forecasts.
- **WHY:** Replicating a single forecast lead time across the full input sequence destroys lead-aware temporal alignment and severely degrades long-horizon skill; even with identical trained weights, this input-protocol flaw cuts LT10 median KGE' nearly in half (from 0.34 to 0.18).
- **PROOF:** "KNOU-Flood: Advancing global streamflow forecasting with lead-aware probabilistic machine learning" (arXiv:2610.20640v1) proved that identical model weights yield LT10 median KGE' of 0.18 vs. 0.34 solely depending on how forecasts are fed into the input window, revealing that much of AIFL's reported lead-time decay was an input-protocol artifact. ([source](http://arxiv.org/abs/2610.20640v1))

### `HYDRO-065` — extreme_flood_probabilistic_forecasting (`PRIMARY`)
- **DON'T:** DO NOT rely on deterministic LSTM streamflow baselines or single-seed unweighted ensemble runs to issue warnings for rare (>=10-year return period) floods.
- **WHEN:** When forecasting extreme flood return periods (10-year and larger events) using neural hydrological models trained across large multi-basin datasets.
- **WHY:** Deterministic point forecasts provide no predictive uncertainty and underperform fair-CRPS latent-noise ensembles across all lead times; meanwhile, unweighted probabilistic training leaves rare-flood detection sensitive to initialization seed, requiring explicit tail-weighted objectives to improve >=10-year flood skill.
- **PROOF:** "KNOU-Flood: Advancing global streamflow forecasting with lead-aware probabilistic machine learning" (arXiv:2610.20640v1) across 2,099 test basins and three seeds showed probabilistic KNOU-Flood outperformed deterministic baselines across LT1-LT10 (median KGE' 0.48 vs. 0.34 at LT10), while rare-flood skill depended on random seed unless a tail-weighted variant was applied for >=10-year events. ([source](http://arxiv.org/abs/2610.20640v1))

### `HYDRO-066` — flood_insurance_climate_horizons (`PRIMARY`)
- **DON'T:** NEVER price or stress-test 1-to-5-year flood insurance contracts using only sub-annual seasonal forecasts or multidecadal climate projections.
- **WHEN:** When structuring, pricing, or stress-testing financial instruments and flood insurance portfolios with 1-to-5-year fiscal horizons.
- **WHY:** Seasonal forecasts cover only months and cannot represent multi-year clustering, while multidecadal projections smooth out or misalign with interannual-to-decadal climate variability, leaving 1-to-5-year portfolios blind to nonstationary regime-driven flood risk.
- **PROOF:** "An Attention-Based Stochastic Simulator for Multisite Extremes to Evaluate Nonstationary, Cascading Flood Risk" (arXiv:2509.14162v3) highlights the critical modeling gap between months-long seasonal forecasts and multidecadal projections for 1-to-5-year flood coverage contracts across >100 Mississippi River Basin sites. ([source](http://arxiv.org/abs/2509.14162v3))

### `HYDRO-067` — multisite_cascading_flood_risk (`PRIMARY`)
- **DON'T:** DO NOT model site-level flood frequency, intensity, and duration independently when assessing geographic diversification in multi-asset flood portfolios.
- **WHEN:** When simulating portfolio-scale flood losses across multiple gauges, assets, or regions within an interconnected river basin.
- **WHY:** Interannual climate variability drives synchronous spatiotemporal flood clustering across sites; simulating multivariate flood frequency, intensity, and duration independently per site erases cascading cross-site correlations, overstates diversification benefits, and underestimates correlated portfolio tail losses.
- **PROOF:** "An Attention-Based Stochastic Simulator for Multisite Extremes to Evaluate Nonstationary, Cascading Flood Risk" (arXiv:2509.14162v3) demonstrated across >100 Mississippi River Basin sites that large-scale climate drivers produce spatiotemporally coherent, cascading flood clusters that challenge asset diversification. ([source](http://arxiv.org/abs/2509.14162v3))

### `HYDRO-068` — wdn_hydraulic_estimation (`PRIMARY`)
- **DON'T:** DO NOT rely solely on pure physics-based hydraulic simulation for Water Distribution Network pressure estimation when telemetry is incomplete.
- **WHEN:** Reconstructing pressure and flow states across large-scale Water Distribution Networks under partial observability and parameter uncertainty.
- **WHY:** Pure mathematical hydraulic simulations require extensive manual configuration and fail to produce accurate network-wide state estimates when sensor observations are sparse and system parameters carry high real-world uncertainty.
- **PROOF:** Graph Neural Networks for Pressure Estimation in Water Distribution Systems (arXiv:2311.10579v1): pure physics models break down under partial observability and uncertainty, whereas hybrid GNN estimation achieves 1.94 mH2O MAE and 7% MAPE on a large-scale Dutch WDN. ([source](http://arxiv.org/abs/2311.10579v1))

### `HYDRO-069` — wdn_gnn_generalization (`PRIMARY`)
- **DON'T:** NEVER train GNN-based water network pressure estimators on fixed sensor placements or narrow historical temporal demand patterns alone.
- **WHEN:** Training data-driven hydraulic estimators for deployment on unseen Water Distribution Networks or networks subject to sensor relocations.
- **WHY:** Models trained with static sensor layouts and fixed temporal schedules fail to generalize when sensors unexpectedly move, control parameters vary outside training regimes, or real-world temporal uncertainty hits; training with randomized sensor placement and uncoupled control-parameter variation is required to preserve accuracy.
- **PROOF:** Graph Neural Networks for Pressure Estimation in Water Distribution Systems (arXiv:2311.10579v1): random sensor placement, control-parameter perturbation without fixed temporal patterns, and multi-graph pre-training are required to handle unseen WDNs and sensor shifts, cutting error up to ~52%. ([source](http://arxiv.org/abs/2311.10579v1))

### `HYDRO-070` — wdn_topological_resilience (`PRIMARY`)
- **DON'T:** NEVER equate random-failure tolerance with structural resilience in Water Distribution Networks without auditing topological bridges and cut sets.
- **WHEN:** Evaluating operational vulnerability and demand-node isolation risk in spatially organized sparse planar Water Distribution Networks.
- **WHY:** Sparse planar water distribution graphs can survive random node or link failures yet suffer catastrophic isolation of demand nodes from water sources under targeted disruption of bridges and cut sets; optimization models must explicitly quantify loop redundancy via meshed-ness and structural robustness via spectral algebraic connectivity.
- **PROOF:** A complex network approach to robustness and vulnerability of spatially organized water distribution networks (arXiv:1008.1770v2): spectral graph analysis demonstrates distinct vulnerability profiles between random failures and targeted attacks on bridges and cut sets. ([source](http://arxiv.org/abs/1008.1770v2))

### `HYDRO-071` — residential_water_metering (`PRIMARY`)
- **DON'T:** DO NOT deploy dedicated per-appliance flow sensors across households as the baseline architecture for domestic water end-use monitoring.
- **WHEN:** Scaling continuous appliance-level water consumption tracking across residential dwellings to support water conservation programs.
- **WHY:** Instrumenting each individual domestic appliance with separate physical sensors incurs prohibitive upfront hardware and installation costs, making multi-sensor per-appliance monitoring economically unviable compared to ML disaggregation of total household smart-meter flow.
- **PROOF:** Non-intrusive Water Usage Classification Considering Limited Training Data (arXiv:2301.03457v1): multiple per-appliance sensors are not cost-effective due to high initial cost, necessitating non-intrusive aggregate meter disaggregation. ([source](http://arxiv.org/abs/2301.03457v1))

### `HYDRO-072` — water_usage_disaggregation (`PRIMARY`)
- **DON'T:** NEVER train household water disaggregation classifiers assuming non-overlapping appliance runs or cross-region dataset transferability.
- **WHEN:** Disaggregating single and concurrent domestic appliance water events from aggregate smart-meter time series with scarce local labeled data.
- **WHY:** Multiple appliances frequently run concurrently with overlapping and intermittent flow patterns that obscure individual events, while single households lack large labeled datasets and regional usage profiles and meter resolutions diverge—requiring synthetic time series parameterized by local regional characteristics and a small seed of real regional labels.
- **PROOF:** Non-intrusive Water Usage Classification Considering Limited Training Data (arXiv:2301.03457v1): overlapping intermittent flows and regional variance defeat standard ML models without region-conditioned synthetic data generation. ([source](http://arxiv.org/abs/2301.03457v1))

### `HYDRO-073` — transient_groundwater_age (`PRIMARY`)
- **DON'T:** NEVER apply steady-state advection-dispersion water age equations to groundwater systems undergoing transient climatic or pumping shifts.
- **WHEN:** Diagnosing groundwater renewal, contaminant mixing, or hydro-dispersive parameters in surface and subsurface hydrology under changing flow regimes.
- **WHY:** Water age transport reduces to a standard advection-dispersion equation only under steady-state flow; when climate variability, hydrologic shifts, or human extraction alter flow regimes, transient water age frequency distributions diverge from stationary formulations and require an extended transport operator.
- **PROOF:** Transient Water Age Distributions in Environmental Flow Systems: The Time-Marching Laplace Transform Solution Technique (arXiv:1109.3133v2): steady-state advection-dispersion equivalence breaks down when flow regimes vary over time. ([source](http://arxiv.org/abs/1109.3133v2))

### `HYDRO-074` — hydrological_age_numerics (`PRIMARY`)
- **DON'T:** DO NOT solve transient 3-D environmental water age distributions by directly discretizing the extra water-age coordinate over long time horizons.
- **WHEN:** Simulating time-dependent water age or generalized component exposure time distributions in realistic 3-D groundwater flow domains over extended periods.
- **WHY:** Incorporating water age as an explicit additional coordinate yields an extended transport operator whose extra dimensionality makes direct numerical integration nearly intractable for real 3-D domains over long horizons; applying a Laplace Transform along the age coordinate paired with standard time-marching eliminates that computational wall.
- **PROOF:** Transient Water Age Distributions in Environmental Flow Systems: The Time-Marching Laplace Transform Solution Technique (arXiv:1109.3133v2): direct solutions of the extended age operator fail in 3-D long-horizon domains unless transformed via Laplace-domain time-marching. ([source](http://arxiv.org/abs/1109.3133v2))

### `HYDRO-075` — urban_dma_forecasting (`PRIMARY`)
- **DON'T:** NEVER rely exclusively on a target District Metered Area's own historical flow stream for short-term urban water consumption forecasting.
- **WHEN:** Forecasting short-term water demand in urban Water Distribution Networks partitioned into District Metered Areas with potential sensor faults or unmetered zones.
- **WHY:** Relying solely on local DMA history misses broader network context and collapses whenever local flow sensors malfunction with erroneous readings or when a DMA is unmonitored due to computational constraints; feeding correlated peer DMAs' consumption patterns into deep learning models sustains accurate forecasts even without local DMA data.
- **PROOF:** Urban Water Consumption Forecasting Using Deep Learning and Correlated District Metered Areas (arXiv:2501.00158v1): correlated-DMA deep learning forecasts accurately even when local DMA telemetry is faulty or absent and improves accuracy when combined with local data. ([source](http://arxiv.org/abs/2501.00158v1))

### `HYDRO-076` — solar_water_photodegradation (`PRIMARY`)
- **DON'T:** DO NOT use heterogeneous unpatterned polymeric microlenses for solar-driven water purification when ordered microlens arrays can be patterned.
- **WHEN:** Designing surface-microlens-enhanced photodegradation reactors or functionalized transparent containers to remove micropollutants from contaminated water.
- **WHY:** At identical total incident power per unit surface area, random unpatterned microlenses achieve only half the photodegradation efficiency of ordered microlens arrays because ordered arrays align focal points on a shared plane, creating coupled high local concentrations of active species that accelerate micropollutant breakdown (30%-170% faster in functionalized bottles).
- **PROOF:** Surface microlenses for much more efficient photodegradation in water treatment (arXiv:2204.01842v1): ordered microlens arrays double photodegradation efficiency compared to heterogeneous unpatterned microlenses at equal total power. ([source](http://arxiv.org/abs/2204.01842v1))

### `HYDRO-077` — wdn_energy_market_control (`PRIMARY`)
- **DON'T:** NEVER deploy deterministic pump and demand schedules for drinking water distribution networks coupled to deregulated day-ahead electricity markets.
- **WHEN:** Controlling drinking water distribution network operations under simultaneous consumer water demand uncertainty and volatile day-ahead electricity prices.
- **WHY:** Deterministic scheduling ignores the joint volatility of deregulated electricity prices and fluctuating consumer demand, exposing utilities to either severe energy-cost spikes or failures to maintain uninterrupted drinking water supply—requiring scenario-based stochastic model predictive control.
- **PROOF:** Uncertainty-aware demand management of water distribution networks in deregulated energy markets (arXiv:1904.10548v1): volatile day-ahead power pricing and uncertain water demand break deterministic WDN control unless handled by stochastic MPC. ([source](http://arxiv.org/abs/1904.10548v1))

### `HYDRO-078` — wdn_stochastic_mpc_compute (`PRIMARY`)
- **DON'T:** DO NOT run unparallelized serial optimization solvers for scenario-based stochastic MPC in real-time water distribution network operations.
- **WHEN:** Executing scenario-based stochastic model predictive control across large drinking water distribution networks within operational dispatch cycles.
- **WHY:** Evaluating multi-scenario stochastic MPC over water demand and electricity price uncertainties incurs prohibitive computational overhead that stalls real-time control loops unless offloaded to massively parallel GPU algorithms such as the accelerated proximal gradient method.
- **PROOF:** Uncertainty-aware demand management of water distribution networks in deregulated energy markets (arXiv:1904.10548v1): scenario-based stochastic MPC is computationally bottlenecked without GPU parallelization via accelerated proximal gradient. ([source](http://arxiv.org/abs/1904.10548v1))

### `HYDRO-079` — water_channel_debris_detection (`PRIMARY`)
- **DON'T:** DO NOT deploy standard object detectors without small-object attention mechanisms for floating trash detection in urban water channels.
- **WHEN:** When monitoring urban rivers, canals, and agricultural feeder waterways for illegally dumped floating solid waste via surface imagery.
- **WHY:** Floating trash in urban canals is frequently disfigured, partially submerged, decomposed into small fragments, and clumped with other debris that obscures object shape, causing standard object detectors to miss small targets and allowing undetected blockages to trigger sewerage backups, urban flooding, and agricultural soil degradation.
- **PROOF:** Attention Neural Network for Trash Detection on Water Channels (arXiv:2007.04639v1) ([source](http://arxiv.org/abs/2007.04639v1))

### `HYDRO-080` — experimental_water_characterization (`PRIMARY`)
- **DON'T:** NEVER attribute anomalous phase, structural, or static magnetic-field effects to pure water without first eliminating dissolved solutes and nanobubbles.
- **WHEN:** When conducting or evaluating laboratory water-physics and water-chemistry experiments investigating non-standard water phases or field effects.
- **WHY:** Dissolved solutes and persistent nanobubbles contaminate and confound careful laboratory measurements, creating spurious anomalies that mimic real physical phenomena and trap researchers in non-reproducible pathological science—as documented in polywater, Pollack's fourth phase of water, and static magnetic-field water claims.
- **PROOF:** Pathological Water Science -- Four Examples and What They Have in Common (arXiv:2010.07287v1) ([source](http://arxiv.org/abs/2010.07287v1))

### `HYDRO-099` — tree_topping_hinge_cuts (`PRIMARY`)
- **DON'T:** DO NOT make the final back cut on a negative-rigged tree top without first cutting kerf cuts into the sides of the hinge wood.
- **WHEN:** When rigging down a tree top where outer bark or side sapwood fibers flank the directional notch and hinge wood.
- **WHY:** Unsevered side fibers tear unevenly and hold onto the hinge as the top tips, skewing the heavy top sideways off its intended drop path instead of hinging cleanly into the rigging line.
- **PROOF:** Bino H ('Expert Arborist Reacts to Deadly Tree Rigging Fails') analyzing a picture-perfect top drop where the climber pre-cut side kerfs alongside the notch and rigging setup. ([source](https://www.youtube.com/watch?v=3Nkuv57jUBU))

### `HYDRO-101` — port_a_wrap_rigging_positioning (`PRIMARY`)
- **DON'T:** DO NOT mount a Port-A-Wrap inside the drop zone or feed the tail line out to the side instead of straight behind your stance.
- **WHEN:** When anchoring a Port-A-Wrap friction device on the ground and positioning yourself to lower rigged limbs or logs.
- **WHY:** Placing the device on the drop side exposes the operator to falling wood, and feeding the rope at an angle instead of inline behind your body creates a lateral yank during load surges that pulls you off balance.
- **PROOF:** Bino H ('Expert Arborist Reacts to Deadly Tree Rigging Fails') critiquing a ground worker's Port-A-Wrap setup where the rope spooled off to the right instead of behind the operator, while praising off-tree placement away from the drop zone. ([source](https://www.youtube.com/watch?v=3Nkuv57jUBU))

### `HYDRO-102` — arborist_chunk_notching (`PRIMARY`)
- **DON'T:** DO NOT restrict a heavy upright trunk chunk's directional notch to a shallow one-third depth when pushing it off on spikes.
- **WHEN:** When blocking down heavy, de-limbed trunk sections on spikes after all upper crown weight has already been removed.
- **WHY:** A narrow one-third notch forces a spiked climber to exert dangerous pushing force to tip a heavy upright log, whereas a wider open-face notch (half diameter or deeper with intact hinge wood) lets the chunk roll over with minimal push.
- **PROOF:** Bino H ('Expert Arborist Reacts to Deadly Tree Rigging Fails') explaining why climbers break the beginner 1/3 notch rule on de-limbed heavy chunks by cutting a wide, half-diameter or deeper open-face notch. ([source](https://www.youtube.com/watch?v=3Nkuv57jUBU))

### `HYDRO-108` — climber_spar_preparation (`PRIMARY`)
- **DON'T:** DO NOT leave unflushed branch stubs protruding from the spar when climbing up to rig out a tree top.
- **WHEN:** When ascending and limbing a tree trunk in preparation for rigging down the top or blocking down sections.
- **WHY:** Leftover stubs snag rigging lines and slam directly into the climber's chest and ribs whenever a rigged top jerks or whips the spar, turning minor trunk movement into severe impact bruising or worse.
- **PROOF:** Guilty of Treeson ('Professional Arborist Reacts to TREE CUTTING FAILS!') pointing out a climber beaten up during a violent Norfolk pine top drop because he left un-flushed stubs all over the stem. ([source](https://www.youtube.com/watch?v=pL61g-cCiuc))

### `HYDRO-028` — coastal_hypoxia_hydrology (`ENCYC`)
- **DON'T:** DO NOT clear watershed forests upstream of nutrient-loaded rivers draining into enclosed lakes or coastal estuaries.
- **WHEN:** River basins already carrying urban and agricultural nutrient runoff into enclosed seas, bays, or large lakes.
- **WHY:** Deforestation exacerbates river-borne nutrient delivery into coastal and lake basins, accelerating surface organic matter production whose benthic respiration consumes dissolved oxygen down to hypoxic/anoxic thresholds.
- **PROOF:** Expansion of coastal and lacustrine dead zones since the 1970s in the Baltic Sea, northern Gulf of Mexico, Chesapeake Bay, and Lake Erie where deforestation exacerbated riverine runoff. ([source](https://en.wikipedia.org/wiki/Dead_zone_%28ecology%29))

### `HYDRO-029` — dam_safety_engineering (`ENCYC`)
- **DON'T:** DO NOT dismiss structural dam or spillway failure as negligible-probability without multi-dam cascade contingency plans.
- **WHEN:** River systems with aging impoundments, spillways, weirs, or cascading upstream-downstream reservoirs.
- **WHY:** Although individual failures appear rare locally, over 200 notable failures occurred globally in a single decade (2000–2009), and cascading upstream breaches multiply downstream discharge beyond single-dam design assumptions.
- **PROOF:** Global dam-safety record of more than 200 notable dam failures between 2000 and 2009 worldwide, alongside the 1975 Henan Province failure of Banqiao Reservoir Dam and adjacent dams (171,000 deaths). ([source](https://en.wikipedia.org/wiki/Dam_failure))

### `HYDRO-030` — flood_control_levees (`ENCYC`)
- **DON'T:** DO NOT leave earthen riverine or coastal flood-control levees unprotected against floodwater or storm-surge erosion.
- **WHEN:** Low-lying floodplains and coastal cities protected by artificial fill embankments during extreme flood stages or hurricane storm surges.
- **WHY:** Earthen levees erode and breach under high-velocity floodwater or surge loading, releasing impounded water into subsided or low-lying urban basins behind the embankment.
- **PROOF:** Catastrophic 2005 Greater New Orleans earthen levee failures during Hurricane Katrina. ([source](https://en.wikipedia.org/wiki/Levee))

### `HYDRO-031` — forestry_ecology (`ENCYC`)
- **DON'T:** DO NOT enforce blanket total wildfire suppression across fire-adapted forest and grassland ecosystems.
- **WHEN:** Ecosystems containing plant species that evolved with fire and depend on fire effects for growth and reproduction.
- **WHY:** Suppressing natural fire cycles blocks fire-dependent regeneration while allowing unburned fuels to accumulate; combined with land-use and climate shifts, this drives larger, more severe fires that double natural burned-area baselines and add CO2 climate feedback.
- **PROOF:** Global wildfire assessments showing human wildfire suppression, land-use change, and climate change have doubled global land area burned compared to natural levels. ([source](https://en.wikipedia.org/wiki/Wildfire))

### `HYDRO-032` — forestry_governance (`ENCYC`)
- **DON'T:** NEVER outlaw or displace traditional indigenous cultural burning regimes in fire-evolved landscapes.
- **WHEN:** Public-land forestry and hazard-reduction planning in North America, Australia, and regions with millennial indigenous burning traditions.
- **WHY:** Statutory bans on indigenous cultural burns terminated millennia of low-intensity fuel management, forcing governments in the 20th century to reverse prohibition and reintegrate indigenous practices to manage wildfire risk and ecology.
- **PROOF:** 20th-century policy reversals in North America and Australia restoring indigenous cultural burning after colonial bans displaced native fire stewardship. ([source](https://en.wikipedia.org/wiki/Controlled_burn))

### `HYDRO-033` — forestry_wetland_policy (`ENCYC`)
- **DON'T:** DO NOT extract natural peatland deposits for gardening or commercial horticulture.
- **WHEN:** Horticultural substrate sourcing and wetland land-use permitting in peat-bearing landscapes.
- **WHY:** Peat deposits require thousands of years to accumulate 1.5–2.3 m in thickness and preserve irreplaceable pollen and climate records; commercial extraction destroys a millennial carbon sink far faster than regeneration is possible.
- **PROOF:** Statutory bans on horticultural peat extraction enacted to preserve the 3.7 million km² global peatland carbon sink and millennial pollen/climate archives. ([source](https://en.wikipedia.org/wiki/Peat))

### `HYDRO-034` — hydrology_flood_warning (`ENCYC`)
- **DON'T:** DO NOT leave natural ice or debris dams—or upstream man-made impoundments—unmonitored above populated floodplains.
- **WHEN:** Low-lying valleys and floodplains downstream of glacial/ice blockages, debris jams, or man-made dams.
- **WHY:** Sudden collapse of a natural ice/debris blockage or man-made dam releases impounded water within the sub-6-hour flash-flood window, leaving virtually zero evacuation margin for downstream communities.
- **PROOF:** Johnstown Flood of 1889, a catastrophic flash flood caused by the collapse of a man-made dam. ([source](https://en.wikipedia.org/wiki/Flash_flood))

### `HYDRO-035` — municipal_water_chemistry (`ENCYC`)
- **DON'T:** DO NOT dismiss resident complaints about tap-water taste, smell, and discoloration following a municipal source switch without immediate chemical and microbiological testing.
- **WHEN:** Post-transition municipal water operations when residents report organoleptic anomalies (taste, odor, appearance).
- **WHY:** Disregarding sensory field reports delays corrosion and contamination detection, multiplying cumulative pediatric lead exposure and escalating a preventable treatment error into a multi-year public-health emergency and criminal liability.
- **PROOF:** 2014-2016 Flint water crisis delay until independent scientific studies confirmed lead contamination, triggering state/federal emergencies (Jan 2016), MDEQ/EPA resignations and firing, return to Detroit/GLWA (30-year contract), and Jan 2021 criminal charges against Gov. Rick Snyder and eight others. ([source](https://en.wikipedia.org/wiki/Flint_water_crisis))

### `HYDRO-036` — tropical_forestry_land_use (`ENCYC`)
- **DON'T:** DO NOT clear humid tropical primary forests for cropland expansion, livestock pasture, or commodity plantations (coffee, palm oil, rubber).
- **WHEN:** Mature humid tropical rainforests targeted for agricultural conversion, logging, urbanization, or mining.
- **WHY:** Destroying primary rainforests eliminates critical biodiversity and carbon sequestration capacity, triggers soil erosion, desertification, local climate disruption, and elevated wildfire risk, and rebounds on agriculture itself by intensifying climate risks to global food systems.
- **PROOF:** Loss of 3.8 million hectares of humid tropical primary forest in 2019 (nearly one-third of global tree cover loss), with agriculture accounting for ~90% of global deforestation by 2025 (up from >80% in 2012). ([source](https://en.wikipedia.org/wiki/Deforestation))

### `HYDRO-037` — urban_stormwater_sewerage (`ENCYC`)
- **DON'T:** DO NOT use municipal water drawn from a source contaminated by a combined sewer overflow (CSO) unboiled for drinking, bathing, or washing dishes.
- **WHEN:** Periods immediately following CSO relief discharges of human and industrial waste into rivers or streams that supply municipal drinking-water intakes.
- **WHY:** Relief discharges inject raw fecal pathogens, industrial waste, and street-runoff contaminants into raw water sources, temporarily overpowering normal source safety and exposing residents to waterborne illness even through dermal contact or dishware unless boiled.
- **PROOF:** CSO contamination events in municipal water supplies requiring mandatory boil-water orders before bathing or dishwashing. ([source](https://en.wikipedia.org/wiki/Combined_sewer))

### `HYDRO-038` — wildfire_atmospheric_dynamics (`ENCYC`)
- **DON'T:** DO NOT dismiss extreme wildfire plumes topped by cumulonimbus flammagenitus clouds as incapable of spawning true surface-to-cloud-base tornadoes.
- **WHEN:** Extreme-intensity wildfires producing pyrocumulonimbus (cumulonimbus flammagenitus) clouds with mesocyclones aloft.
- **WHY:** While routine fire whirls remain decoupled from cloud bases, extreme fires can build cumulonimbus flammagenitus mesocyclones aloft that drive genuine, intensely rotating tornadic vortices spanning from the surface to the cloud base.
- **PROOF:** Tornadic fire whirls generated by fire-induced cumulonimbus flammagenitus mesocyclones during the 2003 Canberra bushfires, 2018 Carr Fire (California), 2020 Loyalton Fire (California/Nevada), and 2025 Deer Creek Fire (Utah). ([source](https://en.wikipedia.org/wiki/Fire_whirl))

### `HYDRO-039` — wildfire_fuel_management (`ENCYC`)
- **DON'T:** NEVER curtail wildfire fuel-mitigation budgets or equipment following wet climatic cycles that precede drought and heat.
- **WHEN:** Multi-year wet-to-dry climatic oscillations where heavy precipitation grows dense vegetation before hot, dry curing periods.
- **WHY:** Wet years generate abundant combustible biomass that dries out during subsequent drought and heat waves; cutting mitigation resources leaves continuous cured fuels unreduced, magnifying fire severity and soil/water contamination.
- **PROOF:** Global wildfire severity analyses linking wet fuel-production cycles followed by drought and heat to severe fires exacerbated by curtailment of mitigation budget and equipment funding. ([source](https://en.wikipedia.org/wiki/Wildfire))

### `HYDRO-040` — wildfire_fuel_management (`ENCYC`)
- **DON'T:** DO NOT ignite prescribed or controlled burns without containment lines engineered to hold against local fuel loads and weather shifts.
- **WHEN:** Prescribed fuel-reduction burns in combustible vegetation near unburned stands or wildland–urban interfaces.
- **WHY:** Breaching the containment perimeter immediately converts a managed burn into an unplanned, uncontrolled wildfire capable of destroying WUI settlements, contaminating water and soil, and releasing major atmospheric CO2 pulses.
- **PROOF:** Wildfire management records documenting controlled burns transforming into destructive wildfires whenever fire breaches containment lines. ([source](https://en.wikipedia.org/wiki/Wildfire))

### `HYDRO-041` — wildfire_fuel_management (`ENCYC`)
- **DON'T:** DO NOT schedule hazard-reduction prescribed burns during hot peak-fire months when cooler-month burn windows are viable.
- **WHEN:** Forest fuel reduction, grassland invasive-species control, and seedbed preparation in fire-managed landscapes.
- **WHY:** Burning outside cooler months elevates fire intensity and escape risk, whereas cooler-month prescribed burns consume excess organic fuel and stimulate tree germination safely.
- **PROOF:** Controlled-burn forestry protocols showing cooler-month burns safely remove accumulated decaying fuel, expose mineral soil for seedling vitality, and restore native grassland species while minimizing escape risk. ([source](https://en.wikipedia.org/wiki/Controlled_burn))

### `HYDRO-042` — wildland_firefighting_ops (`ENCYC`)
- **DON'T:** NEVER commit wildland fire crews to an escape route whose surrounding terrain blocks direct visual contact with the active fire front.
- **WHEN:** Active wildfire suppression during unstable weather where sudden wind or weather shifts can rapidly intensify and redirect fire spread.
- **WHY:** Terrain shielding eliminates crew situational awareness of fire-front speed and flanking direction; when weather shifts abruptly, the fire intensifies and severs the escape corridor before crews detect the closure.
- **PROOF:** Yarnell Hill Fire (June 28–30, 2013, Arizona), where terrain surrounding the escape route obscured the fire front and an extreme weather shift overran and killed 19 Granite Mountain Hotshots. ([source](https://en.wikipedia.org/wiki/Yarnell_Hill_Fire))

### `HYDRO-043` — wildland_firefighting_ops (`ENCYC`)
- **DON'T:** DO NOT operate ground suppression crews in terrain-obscured sectors without verified, functioning radio links to an elevated lookout.
- **WHEN:** Multi-unit wildland operations relying on a remote lookout to monitor fire behavior invisible from the crew's canyon or escape route.
- **WHY:** Degraded radio communications break the real-time warning loop between the lookout—who retains line-of-sight—and the ground crew below, preventing timely rerouting before flames overtake the escape path.
- **PROOF:** Yarnell Hill Fire (June 30, 2013, Prescott Fire Department), where radio communication problems compounded terrain-limited situational awareness and only separated lookout Brendan McDonough survived out of 20 hotshots. ([source](https://en.wikipedia.org/wiki/Yarnell_Hill_Fire))

### `HYDRO-044` — wildland_firefighting_ops (`ENCYC`)
- **DON'T:** NEVER draft untrained "impromptu" civilian firefighters on short notice onto active wildland firelines.
- **WHEN:** Emergency wildland fire staffing shortfalls where authorities consider impressing or recruiting untrained civilians on short notice.
- **WHY:** Untrained ad-hoc crews lack fireline discipline, escape-route awareness, and operational cohesion, turning sudden wildfire blowups into mass-fatality entrapments.
- **PROOF:** 1933 Griffith Park fire in the Los Angeles area, which killed 29 impromptu civilian firefighters drafted on short notice—the deadliest wildland fire disaster for U.S. firefighters. ([source](https://en.wikipedia.org/wiki/Yarnell_Hill_Fire))

## Tier B — Behavioral, Cognitive & Social Mechanics (1)

### `HYDRO-045` — wildfire_crew_human_factors (`ENCYC`)
- **DON'T:** DO NOT expect wildfire crews under imminent overrun panic to obey an unfamiliar counter-intuitive survival tactic (such as entering an escape fire) on ad-hoc verbal command without prior agency training.
- **WHEN:** High-panic fire entrapments where a crew leader improvises an unfamiliar survival maneuver that requires moving toward or into newly lit fire.
- **WHY:** Under acute flight panic, untrained personnel misinterpret an improvised escape fire as an added threat or command failure, refuse the order, and default to fatal uphill flight.
- **PROOF:** 1949 Mann Gulch fire: Crew members refused Foreman Wagner Dodge's order to enter his escape fire and kept running to their deaths, prompting the U.S. Forest Service to overhaul firefighter training, safety measures, and fire-behavior science. ([source](https://en.wikipedia.org/wiki/Mann_Gulch_fire))
