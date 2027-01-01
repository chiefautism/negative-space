# Wildfire, Forestry & Hydrology (`89` walls · `22` code-provable [24.7%] · `67` informal-only · `22` Diamond S3)

> Fire-suppression fuel loads, levee effect, Flint lead chemistry & subsidence  
> Pillar: [Engineering, Hardware & Physical World](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (63)

### `HYDRO-123` — levee_geotechnical_piping (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT design cantilevered I-wall floodwalls with shallow sheet-pile cutoffs over permeable sand strata, or expect safety simply because surge stays below crest.
- **WHEN:** When storm surge loads cantilevered concrete I-walls driven into marsh clays overlying buried Holocene sand channels.
- **WHY:** Lateral water load deflects the I-wall inboard and opens an extensional crack at the outboard soil contact, letting full canal hydrostatic pressure drop down to the shallow sheet-pile tip, surge through underlying sand, trigger inboard sand boils/piping, and cause posthole toppling 2-3 ft below overtopping.
- **PROOF:** UC Berkeley/ASCE/NSF Katrina Levee Report (Seed et al., Nov 2005, Sections 2.3.1-2.3.2, 8.1): At London Ave Canal (surge Elev. +11-12 ft, 2-3 ft below crest), sheet piles ending at -16 ft (North) and -26 ft (South) above -40 to -50 ft beach sand opened an 18-28 in outboard gap, leaned the east wall 5° with inboard sand boils/sinkholes, and breached both banks. ([source](https://newsarchive.berkeley.edu/news/media/releases/2005/11/leveereport_prelim.pdf))

### `HYDRO-126` — aquifer_compaction_subsidence (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT assume land subsidence ceases once groundwater pumping stops or hydraulic heads in sand aquifers stabilize above historical lows.
- **WHEN:** In confined multi-aquifer basins containing thick low-permeability clay aquitards (e.g., Corcoran Clay) after head drops exceed preconsolidation stress.
- **WHY:** Pore pressure drops instantaneously in permeable sand aquifers but drains vertically out of thick clay aquitards on a hydrodynamic lag scaling with specific storage times thickness squared over vertical hydraulic conductivity—driving irreversible "residual compaction" for decades or centuries after heads stabilize.
- **PROOF:** USGS SIR 2018-5144 (Sneed, Brandt & Solt, 2018, pp. 1, 10) & USGS PP 437-H (Poland et al., 1975, p. H40): Between Los Banos and Mendota after surface imports cut pumping, >60% of 1963-66 subsidence was delayed residual compaction from earlier head drops; thick clay equilibration takes decades to centuries. ([source](https://pubs.usgs.gov/publication/sir20185144))

### `HYDRO-127` — aquifer_compaction_subsidence (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER treat slow initial lift decline in a clay-rich confined aquifer as sustainable yield, nor equate confined head drop to water-table drop.
- **WHEN:** When deep wells draw confined artesian heads below historic preconsolidation lows while an overlying unconfined water table stays constant.
- **WHY:** Up to 60% of extracted water can originate from one-time irreversible clay pore collapse ("water of compaction"), masking overdraft; unlike water-table drops that unload overburden weight, confined head drops leave total stress unchanged and transfer 100% of head loss into downward seepage drag on clay grains.
- **PROOF:** USGS PP 437-H (Poland et al., 1975, Figs. 42, 44-45, pp. H40-H43): Subsidence-to-pumpage ratios exceeded 0.6 (>60% mined from clay compaction) in Los Banos-Kettleman City; 5,200 sq mi subsided (up to 28+ ft, 15.6M acre-ft lost—half of Lake Mead's initial capacity), permanently reducing storage and vertical leakage. ([source](https://pubs.usgs.gov/pp/0437h/report.pdf))

### `HYDRO-130` — hydropower_cavitation_dead_pool (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER route un-aerated steep spillway tunnels into horizontal diversion bends without air slots, nor tolerate millimeter-scale invert surface offsets.
- **WHEN:** When high-head dams repurpose horizontal construction diversion tunnels into steep (55°) flood spillway chutes without aeration ramps.
- **WHY:** High-velocity flow over a millimeter-scale irregularity drops local pressure below vapor pressure at the tunnel elbow, generating collapsing vapor bubbles that pulverize reinforced concrete and sandstone bedrock into multi-story craters capable of undermining the dam foundation.
- **PROOF:** ASDSO Dam Failures Case Study (Glen Canyon Dam, 1983): USBR traced the cavitation trigger to a 6.5 mm high calcite deposit on the spillway invert; 20,000+ cfs flows excavated a 32-ft-deep, 40-ft-wide, 180-ft-long crater in the left elbow (3,000+ yd³ concrete repair), forcing air-slot retrofits before 1984 floods. ([source](https://damfailures.org/case-study/glen-canyon-dam-arizona-1983))

### `HYDRO-048` — dam_covenants_and_indentures (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat a historical dam-maintenance indenture as a personal obligation or extinguished by a prior owner's breach when acquiring dammed land.
- **WHEN:** When acquiring or operating legacy dams governed by recorded indentures specifying ongoing maintenance of a dam and fixed impoundment depth (e.g., 14-20 feet).
- **WHY:** Express depth and dam-maintenance clauses in an indenture can operate as perpetual covenants running with the land, binding successor owners over a century later and remaining enforceable by subsequent landowners despite breaches predating their purchase.
- **PROOF:** Berthal O. Williams and Patricia Williams v. The Indiana Rail Road Company (Ind. Ct. App. 2015): a 1901 indenture requiring a dam and pond depth of 14-20 feet was held a perpetual covenant running with the land that did not cease upon a prior breach. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-049` — dam_downstream_sedimentation_takings (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER evaluate upstream storage-dam flow reductions without accounting for downstream river-delta sediment blockage and groundwater rise.
- **WHEN:** When constructing or operating major upstream dams (such as Hoover and Glen Canyon) on sediment-bearing rivers above low-gradient deltas.
- **WHY:** Substantially reducing downstream discharge allows a sediment blockage to accumulate below downstream properties, forcing direct river overflow or elevated groundwater conditions that constitute a Fifth Amendment taking of a permanent flowage easement.
- **PROOF:** Gasser v. United States (Ct. Cl. 1988): reduced Colorado River flows from Hoover Dam and Glen Canyon Dam caused a downstream sediment blockage, river overflow, and elevated groundwater, resulting in a Fifth Amendment taking of plaintiff Jesus Mosqueda's property. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-050` — transboundary_water_treaty_jurisdiction (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT file cross-border dam or river-flow compensation claims in the U.S. Court of Federal Claims framed as international water-treaty violations.
- **WHEN:** When downstream landowners seek monetary compensation in the Court of Federal Claims for U.S. dam operations affecting treaty-governed international rivers.
- **WHY:** Under 28 U.S.C. § 1502, the Court of Federal Claims lacks jurisdiction over any claim based on a treaty (such as the 1944 U.S.-Mexico Water Treaty), forcing dismissal of treaty-grounded counts while only independent Fifth Amendment takings claims retain jurisdiction.
- **PROOF:** Gasser v. United States (Ct. Cl. 1988, citing Anderson v. United States, 7 Cl. Ct. 341): court held it lacked jurisdiction under 28 U.S.C. § 1502 over claims based on the 1944 U.S.-Mexico Water Treaty, retaining jurisdiction only over alleged Fifth Amendment takings. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-056` — dam_leakage_recreational_diving_liability (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on statutory or common-law dam-repair duties to establish tort liability for recreational diving injuries while lake water stays above its natural low-water mark.
- **WHEN:** When a swimmer or diver strikes a submerged rock in a dam-impounded lake whose water level is lowered by a leaking dam yet remains above the natural low-water mark.
- **WHY:** Even where dam co-owners know the dam is leaking, know the water level is lower than normal, and know the public swims and dives from their shoreline, summary judgment dismissing statutory repair, common-law maintenance, and failure-to-warn counts can be granted and affirmed.
- **PROOF:** Fish v. Homestead Woolen Mills, Inc. (N.H. 1991): plaintiff suffered a permanent spinal injury diving into Swanzey Lake while the leaking dam held water above the natural low-water mark, and summary judgment for the dam co-owners on all counts was affirmed. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-087` — municipal_well_spillage_proof_burden (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT plead or try a Colorado municipal well-water petroleum contamination claim on the bare fact of tank-removal spillage and downstream injury without establishing negligence or another viable liability basis.
- **WHEN:** Pursuing tort recovery in Colorado when removal of underground kerosene or petroleum storage tanks adjacent to municipal water wells spills product into the public water supply.
- **WHY:** Under settled Colorado Supreme Court precedent, the mere happening of an accident or proof that an injury occurred does not by itself establish a defendant's negligence or liability, exposing bare spill-and-injury complaints to a motion to dismiss for failure to state a claim.
- **PROOF:** Smillie v. Continental Oil Company, 127 F. Supp. 508 (D. Colo. Dec. 13, 1954) (Civ. A. No. 4617) — Granby Dairy sued after Continental Oil spilled kerosene into Town of Granby municipal wells during tank removal; court applied Colorado's rule that accident and injury alone do not establish negligence or liability. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-089` — phase_one_esa_pollution_exclusion (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume a CGL or professional liability policy's pollution exclusion only bars coverage when the insured physically discharges pollutants rather than negligently missing buried tanks in a site assessment.
- **WHEN:** Performing Phase I Environmental Site Assessments (ESAs) for buyers seeking CERCLA innocent landowner defense status while relying on general or professional liability insurance containing a pollution exclusion.
- **WHY:** Even when the underlying claim alleges negligent failure to discover construction debris and buried fuel tanks rather than active dumping, federal appellate courts apply the pollution exclusion to bar the insurer's duty to defend because the claimed harm arises out of pollutants on the assessed property.
- **PROOF:** James River Insurance v. Ground Down Engineering, Inc., 540 F.3d 1270 (11th Cir. Aug. 20, 2008) (No. 07-13207) — Eleventh Circuit vacated denial and ordered summary judgment for insurer, holding pollution exclusion relieved duty to defend engineer sued for missing fuel tanks and debris in a Phase I ESA. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-090` — surface_contamination_permanent_injury_damages (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER seek only cost-of-repair jury findings in a Texas surface-estate contamination or well-reentry damage suit without also proving diminution in the land's market value.
- **WHEN:** Litigating negligent damage to rural grazing or surface land from oil-and-gas well operations or re-entry in Texas where the court may classify the resulting land injury as permanent rather than temporary.
- **WHY:** Under Texas law, if the trial court determines the surface injury is permanent, the sole legally valid measure of damages is diminution in market value; a jury finding of zero diminution voids a large repair-cost verdict and compels a take-nothing judgment for the defendant.
- **PROOF:** Mieth v. Ranchquest, Inc., 177 S.W.3d 296 (Tex. App.—Houston [1st Dist.] Mar. 17, 2005) (No. 01-02-00461-CV) — despite 100% negligence liability and jury findings of $200,000 repair costs, $88,000 fees, and $10,000 exemplary damages on a 973-acre tract, zero diminution in value produced a take-nothing judgment. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-093` — industrial_site_nuisance_repose (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume transferring a contaminated bulk fuel distribution terminal to subsequent developers and waiting out the 10-year construction statute of repose extinguishes nuisance liability.
- **WHEN:** An original fuel-terminal operator sells a site with alleged soil and groundwater contamination to developers who later construct and sell residential condominiums.
- **WHY:** The 10-year construction statute of repose does not apply to shield the original owner's pre-development site contamination from nuisance claims; even after plaintiffs settle with developers and negligence claims are dismissed on limitations grounds, nuisance causes of action against the original owner survive summary judgment.
- **PROOF:** The Estuary Owners Assn. v. Shell Oil Co., No. A145516 (Cal. Ct. App. July 26, 2017): Court of Appeal held the trial court erred in applying the 10-year statute of repose to Shell Oil and reversed summary judgment as to the nuisance causes of action. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-118` — wui_conflagration_physics (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume 80% to 90% completion of structural ember-hardening retrofits delivers 80% to 90% reduction in WUI structure ignition probability.
- **WHEN:** When hardening WUI buildings against wind-driven firebrand showers by upgrading roofs and siding while leaving minor vents or gaps unaddressed.
- **WHY:** Ember ignition behaves as a nonlinear weakest-link threshold: under saturated firebrand attack, a single unscreened vent, open eave, or debris trap admits embers straight into combustible attic or subfloor cavities, bypassing the hardened envelope and collapsing overall survivability.
- **PROOF:** NIST TN 2205 / USFA HMM Technical Presentation (Maranghides et al., Apr 2022, Slides 65 & 68): Establishes the "80/20 Rule" showing 80% ember hardening yields nominally 20% ember-ignition protection and 90% hardening does not translate to 90% risk reduction; 100% compliance is required under high ember flux. ([source](https://www.nist.gov/system/files/documents/2022/06/28/HMM%2004052022%20USFA.pdf))

### `HYDRO-122` — wui_conflagration_physics (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER impose blanket residential irrigation bans in Very High Fire Hazard Severity Zones without mandating removal of high-hazard ornamentals like juniper.
- **WHEN:** During extended regional droughts (>200 days without significant precipitation) in WUI intermix communities with ornamental landscaping.
- **WHY:** Drought water restrictions collapse live fuel moisture in unwatered ornamental shrubs such as juniper near walls and eaves, converting suburban greenery into ultra-receptive ember wicks that ignite intense direct flame impingement on siding and subfloor vents.
- **PROOF:** NIST TN 2135 (2021, Sections 13.1, 13.2 & 14.1, pp. 135-139, Table 35): After 200+ dry days and water limits, responders reported "100% ember ignitions" in desiccated ornamental fuels, and Table 35 recorded juniper directly igniting houses at 0-1.3 m (0-4 ft) on Skyway and Clark Rd. ([source](https://www.nist.gov/system/files/documents/2021/02/01/NIST%20TN%202135%20Report.pdf))

### `HYDRO-142` — aviation_dispatch (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER delay critical initial-attack helicopter water bucket operations over unverified environmental or Endangered Species Act restrictions without immediate emergency override verification
- **WHEN:** When rapid initial-attack air support is held on standby due to perceived environmental dipping/retardant clearances during extreme fire danger days
- **WHY:** Bureaucratic ambiguity during the narrow morning-to-midday suppression window allows low-acreage fires to cross the transition threshold into uncontrollable afternoon canyon runs before a single bucket drop occurs.
- **PROOF:** Thirtymile Fire (July 10, 2001, USFS Factual & Management Evaluation Reports): Helicopter 13N with a 75-gal bucket was delayed from morning dispatch until 2:00 p.m. District FMO approval (arriving after 2:35 p.m.) because local personnel believed Endangered Species Act salmon smolt rules barred dipping from the Chewuch River; during that 2+ hour delay, the fire escaped initial attack into the canyon walls. ([source](https://fs-prod-nwcg.s3.us-gov-west-1.amazonaws.com/s3fs-public/2023-06/sr-tm-management-eval-rpt.pdf))

### `HYDRO-098` — negative_rigging_rope_handling (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER lock off or snub a negative-rigged tree top or heavy trunk chunk abruptly instead of letting the lowering line run smoothly.
- **WHEN:** When negative-rigging a tree top or heavy trunk section through a block mounted on the same spar while spiked into the tree.
- **WHY:** Halting the falling wood abruptly converts its momentum into an extreme shock load on the stem, whipping the spar violently, popping the climber's gaffs out of the wood, and slamming or spiking the climber into the trunk.
- **PROOF:** Bino H ('Expert Arborist Reacts to Deadly Tree Rigging Fails') contrasting failed top/chunk drops—where locking off the line violently shakes the spar and knocks the climber's spikes out—with smooth run-off drops. ([source](https://www.youtube.com/watch?v=3Nkuv57jUBU))

### `HYDRO-115` — wildfire_entrapment_forensics (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat a previously underburned Gambel oak or dense brush stand as a valid safety zone against a wind-driven blowup.
- **WHEN:** When prior surface fires have consumed ground litter beneath live shrub or oak canopies on steep drainage slopes.
- **WHY:** Removing surface litter creates a false appearance of burned-out "black," yet the desiccated aerial oak canopy retains ample fuel to sustain high-speed crown runs once pre-heated by a major upslope flaming front, burning even faster than unburned green brush.
- **PROOF:** USDA Forest Service Res. Pap. RMRS-RP-9 (Butler et al., 1998, Table B-8 & Discussion Points): On the 1994 South Canyon Fire, the fire run through previously underburned Gambel oak between Middle Fatality Site and Zero Point traveled 240 ft in 30 s (8.0 ft/s)—faster than the 6.7 ft/s run through green oak. ([source](https://lessons.wildfire.gov/incident/south-canyon-fire-entrapment-fatalities-1994))

### `HYDRO-136` — fire_behavior_modeling (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat previously underburned Gambel oak or shrub stands with intact green canopies as either burned-out fuel or a viable safety zone
- **WHEN:** When low-intensity surface backing fire has passed under dense shrub canopies (such as Gambel oak or chaparral) leaving scorched litter beneath green crowns
- **WHY:** Intact shrub canopies shelter surface fires from ambient wind until terrain alignment or wind shifts expose the underlying litter; at that threshold, pre-dried live foliage ignites simultaneously as a high-intensity crown fire rather than acting as burned 'black.'
- **PROOF:** South Canyon Fire (July 6, 1994, USFS RMRS-RP-9): for three days surface fire crept downslope through leaf litter beneath pinyon-juniper and Gambel oak without consuming the live shrub canopy; once afternoon up-canyon winds stripped away canopy sheltering and hit fine grass fuels in the West Drainage, fire transitioned into the un-underburned green Gambel oak canopy in an explosive continuous wall, eliminating any safety zone on the West Bench. ([source](https://lessons.wildfire.gov/incident/south-canyon-fire-entrapment-fatalities-1994))

### `HYDRO-143` — entrapment_escape (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER abandon a verified burned 'black' safety zone to hike through unburned brush toward a distant ranch or road safety zone under an active wind-shift forecast
- **WHEN:** When a crew is safe inside >=400 acres of cold black while an active thunderstorm outflow boundary or frontal wind shift threatens to convert a long open flank into a head fire
- **WHY:** Leaving zero-fuel burned ground trades guaranteed thermal survivability for an unverified transit window through 45-year decadent chaparral; a single thunderstorm outflow reverses spread direction faster than a foot crew can cover 1 mile.
- **PROOF:** Yarnell Hill Fire (June 30, 2013, Serious Accident Investigation Report): after 1604, the 19-member Granite Mountain IHC left a cold >400-acre black safety zone to travel ~1 mile southeast toward Boulder Springs Ranch despite a 1526 NWS warning of 40-50 mph N/NE thunderstorm outflows; outflows arrived at 1630, driving the open flank south and overrunning the crew at 1642 ~600 yards short of the ranch. ([source](https://lessons.wildfire.gov/incident/yarnell-hill-fire-entrapment-fatalities-2013))

### `HYDRO-046` — flood_control_hydraulics (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER design flood-control works solely to shield lower-lying lands without modeling upstream hydraulic damming and backwater flooding.
- **WHEN:** When siting levees, channels, or flood barriers in watersheds with higher-elevation properties upstream of protected lowlands.
- **WHY:** Structures built to protect lower-lying lands can act as a hydraulic dam during heavy storm events, creating a backwater rise that floods upper-lying lands and imposes inverse condemnation liability on state and flood-control districts.
- **PROOF:** Akins v. State of California, 61 Cal. App. 4th 1 (1998): flood control works protecting lower-lying lands created a hydraulic dam and backwater effect that flooded upper-lying lands, yielding inverse condemnation liability for 25 plaintiffs. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-124` — levee_geotechnical_piping (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER dismiss 1-to-4-inch soft clay laminae interbedded inside peat foundations during levee stability and sheet-pile cutoff design.
- **WHEN:** When flood-protection levees and shallow sheet-pile walls sit atop organic marsh/peat deposits with thin alluvial clay layers.
- **WHY:** Even a centimeter-scale clay seam with ~200 lb/ft² undrained shear strength creates a weak horizontal slip surface beneath short sheet piles, allowing lateral hydrostatic force to push the entire intact landside levee block tens of feet into neighborhoods well below crest height.
- **PROOF:** UC Berkeley/ASCE/NSF Katrina Levee Report (2005, Section 2.2): At the 17th St Canal east bank breach (water 3-5 ft below floodwall crest), field torvane testing on a 1-4 in soft clay layer inside peat measured ~200 lb/ft² undrained shear strength; a 465-ft breach occurred as the intact embankment slid ~45 ft laterally. ([source](https://newsarchive.berkeley.edu/news/media/releases/2005/11/leveereport_prelim.pdf))

### `HYDRO-012` — emergency_spillway_erosion_control (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT discharge an untested, unlined emergency overflow spillway directly onto a natural soil-and-vegetation hillside (especially upslope of critical infrastructure such as electrical transmission towers).
- **WHEN:** When reservoir elevation exceeds an auxiliary emergency weir crest (e.g., 1 foot above maximum operating level) because service spillway discharges are constrained during extreme storms.
- **WHY:** Overflow across an unarmored natural hillside strips away the top layer of soil and vegetation and concentrates into narrow channels rather than uniform sheet flow, rapidly accelerating soil and rock erosion into unstable vertical headcuts that incise back toward the weir and threaten adjacent infrastructure.
- **PROOF:** In Practical Engineering's summary of the Oroville Dam forensic report, when Lake Oroville rose over its untested concrete emergency weir onto the natural hillside on February 11, 2017, flow immediately stripped soil and vegetation, channelized, and carved rapidly advancing erosive headcuts threatening adjacent electrical transmission towers. ([source](https://www.youtube.com/watch?v=jxNM4DGBRMU))

### `HYDRO-018` — reservoir_flood_control_operations (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT keep a flood-control reservoir filled to full pool capacity throughout the wet season without retaining an empty flood-buffer reserve volume.
- **WHEN:** When operating a multi-purpose storage and hydropower reservoir ahead of and during wet-season storm inflows.
- **WHY:** Without empty reserve capacity to impound sudden upstream storm inflows and meter discharges gradually, incoming floodwaters cannot be buffered, increasing downstream flood damage.
- **PROOF:** In Practical Engineering's 'What Really Happened at the Oroville Dam Spillway?', Grady notes that Lake Oroville must keep a reserve volume empty during the wet season specifically so it can store major upstream floodwaters and release them gradually over time. ([source](https://www.youtube.com/watch?v=jxNM4DGBRMU))

### `HYDRO-051` — drainage_breach_mitigation_duty (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow surface water impounded by a third party's illegal berm to destroy crops and carve gullies when trivial self-help ditching can drain it.
- **WHEN:** When an ungraded berm or spoil bank across farmland traps rainwater and the landowner or farm manager can cut relief gaps for minimal time and cost.
- **WHY:** Failing to spend negligible labor and cost (such as 2-3 hours and $3) to cut drainage openings through the obstruction constitutes contributory negligence as a matter of law, capping tort and contract recovery at the mitigation cost ($3) instead of actual crop and gully losses ($3,900).
- **PROOF:** Walker v. Salt Flat Water Co. (Tex. Ct. App. 1933): directed verdict of $3 (instead of $3,900 claimed) was affirmed because the farm manager could have prevented all crop and gully damage by cutting holes in the dirt embankment in 2-3 hours at a maximum cost of $3. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-053` — permanent_land_injury_damages_measure (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER pursue surface-estate contamination or physical land-damage verdicts solely on repair-cost estimates without proving diminution in market value.
- **WHEN:** When litigating negligence damage to rural or grazing tracts where the court characterizes the resulting surface-estate injury as permanent.
- **WHY:** Once a court classifies land injury as permanent, diminution in market value replaces cost of repair as the sole legal measure of damages; if the jury finds zero diminution in land value, even a 100% negligence verdict awarding $200,000 in repair costs collapses to a take-nothing judgment.
- **PROOF:** Mieth v. Ranchquest, Inc., 177 S.W.3d 296 (Tex. App. 2005): jury found 100% negligence and awarded $200,000 repair costs, $10,000 exemplary damages, and $88,000 fees, but judgment was rendered for defendants and affirmed because the injury was permanent and the jury found no diminution in land value. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-055` — channel_tailings_dumping_and_borrow_pits (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER pipe fine-sand aggregate tailings across a light-soil flood levee into the main sediment-bearing channel of an ice-prone river.
- **WHEN:** When operating continuous dredging or aggregate plants beside light-soil levees bordered by deep borrow pits upstream of winter/spring bridge ice.
- **WHY:** Bulldozing a 20-25 foot sand dump that blocks 17% to 85% of the primary channel compounds downstream bridge ice restrictions during spring thaw, overstressing light-soil levee sections weakened by 16-foot-deep parallel borrow pits until the levee breaches and floods adjacent farms.
- **PROOF:** Paulson v. Ford (Neb. 1967): discharging fine sand across a 1918 Platte River levee blocked 17-85% of the east channel; combined with thaw ice at the Leshara bridge a mile south, the levee failed at a 16-ft-deep borrow pit and a jury assessed negligence damages against the operator. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-081` — prescribed_fire_ftca_emotional_damages (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT claim or budget for emotional distress damages under the FTCA when a federal prescribed fire escapes onto neighboring private property.
- **WHEN:** Litigating property damage or personal losses under the Federal Tort Claims Act (28 U.S.C. §§ 2671-2680) after a federal agency prescribed burn (e.g., BLM) escapes onto occupied land.
- **WHY:** Federal courts adjudicating FTCA claims for escaped prescribed burns hold as a matter of law that plaintiffs cannot recover emotional distress damages stemming from the fire's escape onto their property, leaving emotional-harm claims barred on summary adjudication.
- **PROOF:** Robinson v. United States, 175 F. Supp. 2d 1215 (E.D. Cal. Nov. 20, 2001) (No. Civ. S-00-1628FCDPAN) — court granted Government summary adjudication barring emotional distress damages after BLM's July 2, 1999 Lowden Ranch prescribed fire escaped. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-082` — prescribed_fire_property_valuation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT value destroyed personal property at peculiar or sentimental value in FTCA suits arising from an escaped federal prescribed burn.
- **WHEN:** Calculating recoverable damages for personal property damaged or destroyed by an escaped federal prescribed fire under the Federal Tort Claims Act.
- **WHY:** Courts reject peculiar or sentimental valuation in favor of objective market value as a matter of law, capping recovery at fair market worth regardless of the owner's personal attachment to items lost in the prescribed-fire escape.
- **PROOF:** Robinson v. United States, 175 F. Supp. 2d 1215 (E.D. Cal. Nov. 20, 2001) — court denied plaintiffs' cross-motion for sentimental or peculiar valuation and held market value is the proper measure for personal property lost in the BLM Lowden Ranch prescribed fire. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-084` — outdoor_burning_nondelegation_defense (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on a constitutional non-delegation or separation-of-powers challenge to quash criminal charges under state environmental agency outdoor-burning rules.
- **WHEN:** Defending against criminal enforcement of state air-quality or outdoor-burning regulations promulgated by an executive agency under a statutory health-and-safety mandate.
- **WHY:** Appellate courts uphold statutory delegations empowering environmental agencies like the TCEQ to prohibit or control outdoor waste burning (e.g., Tex. Health & Safety Code § 382.018(a)), reversing trial-court orders that quash informations on separation-of-powers grounds.
- **PROOF:** State v. Rhine, 297 S.W.3d 301 (Tex. Crim. App. Sept. 23, 2009) (affirming 255 S.W.3d 745) — Texas Court of Criminal Appeals held Tex. Health & Safety Code § 382.018(a)'s delegation of outdoor-burning control to TCEQ is constitutional and rejected the motion to quash. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-085` — well_water_cgl_pollution_exclusion (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on standard commercial general liability (CGL) insurance policies to cover liability when hauled or land-applied septage and mixed waste seep into a water well.
- **WHEN:** Hauling, storing, or disposing of septic waste combined with grease-trap, floor-pit, or car-wash waste near agricultural or residential water wells under CGL policies containing standard pollution exclusions.
- **WHY:** Courts hold that a reasonable insured understands decomposing septage seeping into a water supply is a "contaminant" and therefore a "pollutant," triggering the CGL pollution exclusion and eliminating insurer coverage via summary judgment.
- **PROOF:** Frederick W. Preisler v. Kuettel's Septic Service, LLC, 2014 WI 135 (Wis. Sup. Ct. Dec. 30, 2014) — Wisconsin Supreme Court affirmed summary judgment for Rural Mutual, Regent, and General Casualty denying coverage after septage contaminated a farm/household well drilled in 1972. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-086` — water_contamination_appellate_forfeiture (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT omit alternative dismissal grounds won by co-defendant insurers from a petition for supreme court review in water-contamination coverage litigation.
- **WHEN:** Appealing an intermediate appellate decision in multi-insurer groundwater contamination litigation where different carriers obtained dismissal on separate alternative grounds.
- **WHY:** State supreme courts strictly enforce statutory petition-scoping rules (such as Wis. Stat. § 809.62) and decline to consider any issue or dismissal not raised in the petition for review, permanently locking in dismissal of those carriers regardless of the main ruling.
- **PROOF:** Frederick W. Preisler v. Kuettel's Septic Service, LLC, 2014 WI 135 (Wis. Sup. Ct. Dec. 30, 2014) — petitioners failed to petition for review of alternative-ground dismissals of Hastings Mutual and Secura, so the court refused to consider those claims under Wis. Stat. § 809.62. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-088` — wildfire_arson_diversion_denial (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume diagnosed psychiatric illness or substance addiction will qualify an offender for pretrial mental health diversion after igniting dried rural vegetation during wildfire season.
- **WHEN:** Evaluating pretrial mental health diversion eligibility for forest-land arson charges (e.g., Cal. Penal Code § 451(c)) involving intentional ignition of dried vegetation with an accelerant in a populated rural area during late-summer fire season.
- **WHY:** Given acute wildfire risk, combining an accelerant and open flame on dried rural vegetation during late-summer fire season creates an overwhelming probability of widespread property destruction and loss of life, leading courts to prioritize community safety and impose criminal conviction with jail and formal probation instead of diversion.
- **PROOF:** People v. Pacheco, 2d Crim. No. B311538 (Cal. Ct. App. Feb. 15, 2022) — appellate court affirmed denial of pretrial mental health diversion and upheld 330-day jail/probation sentence for schizophrenic, methamphetamine-intoxicated defendant who ignited dried vegetation with a lighter and accelerant in Ventura County. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-092` — groundwater_contamination_limitations (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely solely on negligence causes of action when suing a former bulk fuel terminal owner for residual soil and groundwater contamination past the 3-year limitations period.
- **WHEN:** Downstream condominium owners or HOAs sue an original industrial landowner after third-party developers redevelop a former bulk fuel distribution terminal site.
- **WHY:** Even where a court holds that the 10-year construction-defect statute of repose does not shield the original polluting landowner, negligence claims remain independently barred by the 3-year statute of limitations and can also fail for lack of a duty of care owed by the original owner to subsequent residential purchasers.
- **PROOF:** The Estuary Owners Assn. v. Shell Oil Co., No. A145516 (Cal. Ct. App. July 26, 2017): Court of Appeal affirmed summary judgment for Shell Oil on negligence claims under the 3-year statute of limitations and lack of duty of care, even while holding the 10-year construction statute of repose inapplicable. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-097` — groundwater_remediation_pollution_exclusion (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on CGL "occurrence" insurance policies containing a standard pollution exclusion to indemnify groundwater remediation liabilities from multi-year gravel-pit ash disposal.
- **WHEN:** An electric utility seeks coverage under consecutive 3-year CGL occurrence policies (1975-1981) for state-mandated remediation of groundwater contaminated by fly-ash disposal.
- **WHY:** The standard CGL pollution exclusion bars coverage for property damage arising out of the discharge, dispersal, release, or escape of smoke, soot, waste materials, contaminants, or pollutants into or upon land or water; even if a trial court grants summary disposition for the insured, an appellate court reverses coverage under that exclusion.
- **PROOF:** Traverse City Light & Power Board v. Home Insurance Co., 209 Mich. App. 112, 530 N.W.2d 150 (1995): Michigan Court of Appeals reversed the trial court's summary disposition order favoring the utility where the 1975-1981 CGL occurrence policies excluded property damage from discharging or releasing waste materials or pollutants into land or water. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `HYDRO-117` — fireline_human_factors (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER extrapolate escape margins linearly from multi-day steady backing spread rates or deploy uncohesive crews (<6 weeks together) on complex flanks.
- **WHEN:** When a multi-day wildfire exhibits steady, low-intensity downslope spread before an aligned wind, slope, and live-fuel transition.
- **WHY:** Human linear intuition systematically underestimates exponential rate-of-spread jumps; under sudden stress, individual cognition regresses from ~7 variables to 1-2 habituated cues and uncohesive crews fragment rather than pool distributed situational factors.
- **PROOF:** Putnam (1994, Storm King Analysis) & RMRS-RP-9 (1998, p. 51): South Canyon spread rate remained constant for 48+ h (127 acres) while burned area grew exponentially, then exploded to 2,115 acres in 4 hours; Driessen (1990) 12-year USFS study showed crews need ~6 weeks to reach accident-reducing cohesion. ([source](https://lessons.wildfire.gov/incident/south-canyon-fire-entrapment-fatalities-1994))

### `HYDRO-119` — wui_conflagration_physics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a canyon wildfire igniting 10+ km upwind poses less immediate danger to a WUI town than a fire starting near the town border.
- **WHEN:** When wind-driven wildland fires ignite kilometers upwind of a WUI community while local surface winds inside town still feel calm.
- **WHY:** Longer run distance lets the fire-front length (FFL) expand to match the entire community interface length (IL), lofting multi-kilometer spot fires that "backfill" inside town 30-40 min before front arrival and trap evacuees on multi-lane roads in multi-hour burnovers.
- **PROOF:** NIST TN 2135 (2021, Camp Fire Report, pp. xviii, 117-128, 138-139, Fig. 57): Igniting 12 km from Paradise, the fire widened to a 5-mi front (FFL ≈ IL), threw 65 spot fires up to 3.4-7.4 km into town starting at 07:44, and triggered 19 road burnovers lasting up to 360 min on Skyway and 23 m-wide Clark Rd. ([source](https://www.nist.gov/system/files/documents/2021/02/01/NIST%20TN%202135%20Report.pdf))

### `HYDRO-121` — wui_conflagration_physics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on 30-ft defensible space or exterior cladding alone when neighboring homes (<35 ft), sheds (<25 ft), or wood fences bridge adjacent lots.
- **WHEN:** In moderate-to-high density WUI neighborhoods where primary homes sit within 35 ft of adjacent structures or have outbuildings/fences within 8-25 ft.
- **WHY:** Fully involved residential structures emit up to 100 kW/m² radiant heat and oversized embers for tens of minutes, conducting heat right through hardened surface cladding into underlying framing assemblies unless the full assembly is rated or cross-parcel fuel agglomeration is broken.
- **PROOF:** NIST TN 2135 (2021, Table 35, p. 133) & NIST TN 2205 / USFA HMM (2022, Slides 24, 41, 68-69): Sweetbriar Ln suffered radiative ignition from a neighbor at 11 m (35 ft); Dade Ct spread fence-to-eave at 1.8 m (6 ft) in 2 min; HMM Fig. 10 shows one fence ignition destroying 3 homes across 6 lots even if severed at one wall. ([source](https://www.nist.gov/system/files/documents/2022/06/28/HMM%2004052022%20USFA.pdf))

### `HYDRO-125` — levee_geotechnical_piping (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER cap an emergency levee-breach closure berm with uncompacted, gap-graded sandy gravel lacking internal filter stability.
- **WHEN:** During post-breach emergency levee reconstruction over porous sandbag and rock cores exposed to residual canal head.
- **WHY:** Gap-graded gravel lacks intermediate particle sizes needed to arrest fine-grain migration, making the repair veneer internally unstable so seepage pipes through the fresh fill and opens crest sinkholes within days of emergency closure.
- **PROOF:** UC Berkeley/ASCE/NSF Katrina Levee Report (2005, Sections 2.2 & 2.3.1): Emergency repair fill using locally available gap-graded sandy gravel at the 17th St Canal breach immediately developed four crest sinkholes with audible running water by Oct 4, 2005, requiring added inboard berms and -65 ft replacement sheet-pile cutoffs. ([source](https://newsarchive.berkeley.edu/news/media/releases/2005/11/leveereport_prelim.pdf))

### `HYDRO-128` — aquifer_compaction_subsidence (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER manage drought groundwater overdraft independently of gravity-fed surface aqueduct and flood-bypass elevations across subsiding valleys.
- **WHEN:** During multi-year droughts when agricultural pumping lowers deep aquifer heads below historic lows near surface canals and flood channels.
- **WHY:** Differential inelastic compaction warps gravity-canal slopes and reduces freeboard, physically throttling future wet-year surface-water deliveries—locking farms into even more groundwater pumping—while simultaneously crippling flood-bypass capacity and raising wet-year inundation damage.
- **PROOF:** USGS SIR 2018-5144 (2018, pp. 47-48) & UC Davis California WaterBlog (Lund et al., Dec 2015): 2008-10 subsidence reached >=540 mm near El Nido, stripping freeboard and conveyance capacity on the California Aqueduct and Friant-Kern Canal even during wet 2017 deliveries and shrinking Chowchilla Bypass flood capacity. ([source](https://pubs.usgs.gov/publication/sir20185144))

### `HYDRO-131` — postfire_debris_flows (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT apply unburned watershed rainfall thresholds to steep post-wildfire basins where ash and hydrophobic soil seals cap alluvial fans.
- **WHEN:** When short-duration, high-intensity winter storm bursts strike steep, recently burned coastal or mountain canyons above urbanized alluvial fans.
- **WHY:** Wildfire vaporizes litter organics that condense as a water-repellent subsurface layer while ash clogs topsoil pores and charred debris loses cohesion and friction angle, turning modest 5-minute rainfall bursts into instantaneous sheet runoff that bulks into concrete-dense boulder debris flows.
- **PROOF:** USGS Pub 70203874 (Kean et al., 2019, Geosphere) & NASA Earth Observatory (2018): One month after the 2017 Thomas Fire, an intense burst (>0.5 in in 5 min) on Jan 9, 2018 above Montecito mobilized ~680,000 m³ of mud and >4 m boulders at up to 4 m/s (20 mph), killing 23, injuring 167+, and damaging 408 homes. ([source](https://pubs.usgs.gov/publication/70203874))

### `HYDRO-132` — wildland_fire_comms_and_aviation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assign a single Aerial Supervision Module to simultaneously run tactical leadplane drops and incident-wide Air Attack ground-crew tracking.
- **WHEN:** When a wildland-urban interface fire escalates from Type 4 to Type 1 complexity within a single operational period.
- **WHY:** Intensive low-level leadplane routing for airtankers saturates the ASM crew's cognitive bandwidth, starving high-altitude Air Attack oversight of ground crew movements across shifting divisions just when weather changes and heavy radio traffic blind ground Command.
- **PROOF:** Yarnell Hill Fire Serious Accident Investigation Report (2013): Incident complexity jumped from Type 4 to Type 1 in fewer than 20 hours; the investigation concluded that the Aerial Supervision Module was heavily tasked fulfilling leadplane duties, limiting its ability to perform full Air Attack oversight while Granite Mountain IHC moved unseen into the box canyon. ([source](https://lessonslearned-prod-media-bucket.s3.us-gov-west-1.amazonaws.com/s3fs-public/irdoc/Yarnell_Hill_Fire_Investigation_Report.pdf))

### `HYDRO-137` — fire_behavior_modeling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow a fire's multi-day calm backing behavior to serve as the baseline for sizing escape routes or assessing potential blowup intensity
- **WHEN:** When a multi-day smoldering or backing wildfire faces an incoming synoptic trigger such as a dry cold front or mid-afternoon humidity trough
- **WHY:** Human linear intuition extrapolates recent observed spread rates (acres/day) and fails to anticipate logarithmic rate-of-spread jumps when wind, slope, and fine fuels align simultaneously.
- **PROOF:** South Canyon Fire (July 2-6, 1994): lightning-ignited fire crept downslope for 3 days covering only ~3 acres by July 4, ~50 acres by July 5, and ~127 acres by the morning of July 6; after a 1520 dry cold front hit, it exploded to 2,115 acres and overran 14 firefighters within ~4 hours because tactics and escape times were calibrated to prior surface-fire behavior. ([source](https://lessonslearned-prod-media-bucket.s3.us-gov-west-1.amazonaws.com/s3fs-public/2023-02/S_Canyon_AIReport_1994.pdf))

### `HYDRO-141` — fireline_tactics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat a fire burning slowly inside a moist riparian corridor as a low-complexity mop-up operation when adjacent upland slopes hold historic low fuel moistures
- **WHEN:** When initial-attack fires originate in humid riparian bottoms or green corridors adjacent to steep, drought-cured upland timber slopes
- **WHY:** Riparian microclimate temporarily suppresses flame length and masks extreme surrounding Energy Release Component (ERC) values; the instant a single spot fire crosses the ecotone boundary, rate of spread and intensity jump discontinuously across a dead-end canyon escape road.
- **PROOF:** Thirtymile Fire (July 9-10, 2001, USFS Factual & Management Evaluation Reports): fire started in a shaded Chewuch River riparian zone and was treated as mop-up despite 10-hr dead fuel moisture at 3%, 100-hr at 5%, 1000-hr at 10%, 94°F temp, 8% RH, and Haines Index 6; once spot fires escaped into dry upland fuels on July 10, crown fire surged across the perpendicular canyon road and trapped 14 firefighters and 2 civilians. ([source](https://fs-prod-nwcg.s3.us-gov-west-1.amazonaws.com/s3fs-public/2023-06/sr-tm-management-eval-rpt.pdf))

### `HYDRO-147` — communications_lces (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER deploy incoming Type 1/Type 2 crews onto an escalating fireline without verified radio cloning, matching CTCSS tone guards, and confirmed ICP check-in protocols
- **WHEN:** When transitioning from local initial attack to a Type 2/Type 1 Incident Management Team with multi-agency tactical frequencies
- **WHY:** Mismatched CTCSS tone guards silently drop simplex/repeater transmissions so crews believe they have transmitted location changes when supervisors and adjacent divisions hear nothing, creating fatal 30+ minute situational blind spots.
- **PROOF:** Yarnell Hill Fire (June 30, 2013, ADOSH WFA Report): late COML arrival prevented morning radio cloning and left mismatched tone guards across tactical channels, while no mandatory LCES check-in protocol existed; during the critical 1604-1637 repositioning, other resources did not know Granite Mountain IHC had left the black or entered the box canyon. ([source](https://lessons.wildfire.gov/incident/yarnell-hill-fire-entrapment-fatalities-2013))

### `HYDRO-019` — spillway_chute_inspection_and_operation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT continue blind full-gate flood releases after spotting an unusual flow pattern mid-chute on a concrete spillway, and do NOT immediately resume full discharge after discovering chute damage without incremental gate testing.
- **WHEN:** During active floodwater releases when anomalous surface flow appears partway down a concrete spillway chute while heavy storm inflow remains in the forecast.
- **WHY:** An unusual mid-chute flow pattern can signal missing concrete slabs and severe subsurface scour undermining the chute; unmonitored full-gate releases rapidly accelerate structural destruction, whereas pausing to inspect and testing gate openings incrementally measures erosion progression while managing reservoir rise.
- **PROOF:** In Practical Engineering's summary of the 600-page forensic report on the February 2017 Oroville Dam Crisis, operators spotted an unusual mid-chute flow pattern on February 7, closed the gates to inspect, discovered missing concrete slabs and a gigantic eroded hole beneath the chute, and then reopened gates incrementally to test how fast erosion would progress. ([source](https://www.youtube.com/watch?v=jxNM4DGBRMU))

### `HYDRO-104` — felling_split_trunk_hinge_alignment (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT align your directional notch and hinge wood parallel to a vertical seam or internal crack in a hollow or split trunk.
- **WHEN:** When felling or sectioning a hollow, rotten, or seam-cracked trunk (such as an old hemlock with vertical frost/rot seams).
- **WHY:** Running the hinge parallel to a crack lets the two halves separate along the seam under felling stress instead of holding together, causing the trunk to split apart and collapse in multiple directions at once.
- **PROOF:** Guilty of Treeson ('Professional Arborist Reacts to TREE CUTTING FAILS!') analyzing a hollow, rotten hemlock with a seam that split apart and fell in every direction around an experienced timber faller. ([source](https://www.youtube.com/watch?v=pL61g-cCiuc))

### `HYDRO-106` — directional_felling_face_cuts (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT cut a shallow, narrow face notch when pulling or wedging a back-leaning tree toward the opposite direction.
- **WHEN:** When felling a tree with backward lean using pull lines or wedges to bring it over against gravity.
- **WHY:** Once the tree tips slightly and a shallow notch closes, there is no face cut or hinge steering left; forcing it further snaps the holding wood and releases the tree straight backward in the direction of its natural lean.
- **PROOF:** Guilty of Treeson ('Professional Arborist Reacts to TREE CUTTING FAILS!') explaining how a pulled back-leaning tree started going, stopped when its shallow notch closed, and snapped backward onto its lean. ([source](https://www.youtube.com/watch?v=pL61g-cCiuc))

### `HYDRO-109` — directional_felling_notch_precision (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave an unintended bypassed cut (Dutchman) inside the directional face notch before starting your back cut.
- **WHEN:** When matching the top and bottom cuts of a directional face notch before making the back cut on a heavy or brittle tree.
- **WHY:** A bypassed notch cut forces the wood faces to collide unevenly mid-fall, concentrating extreme torsional shock that can cause the trunk to twist, jump off the stump, or explode outward toward anyone standing close.
- **PROOF:** Guilty of Treeson ('Professional Arborist Reacts to TREE CUTTING FAILS!') diagnosing a standing trunk that violently exploded mid-fall due to an apparent unintended Dutchman while bystanders stood nearby. ([source](https://www.youtube.com/watch?v=pL61g-cCiuc))

### `HYDRO-110` — hinge_holding_wood_control (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT cut through your holding wood while pushing on a stem, and DO NOT try to wedge a heavy side-leaning tree sideways against its lean.
- **WHEN:** When making the back cut on a tree with strong lateral weight or pushing a cut section over while the saw is still in the kerf.
- **WHY:** Severing the hinge—or forcing a side-weighted tree sideways onto stressed hinge wood with wedges—causes the hinge to snap prematurely, immediately surrendering control to gravity so the tree falls sideways or kicks back into the sawyer.
- **PROOF:** Guilty of Treeson ('Professional Arborist Reacts to TREE CUTTING FAILS!') reviewing both a heavy fir wedging failure and a pushed top where the cutter severed his holding wood and got brushed in the face. ([source](https://www.youtube.com/watch?v=pL61g-cCiuc))

### `HYDRO-111` — wildland_canopy_reburn_illusion (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat a surface-burned line under unconsumed shrub or tree canopies as a safe cold-black anchor
- **WHEN:** When constructing or holding firelines adjacent to previously underburned Gambel oak or dense chaparral
- **WHY:** Low-intensity surface backing fires consume leaf litter while preheating and desiccating the unburned green canopy overhead; once wind and slope align, the reburn ignites the volatile aerial fuel bed into a continuous 100–300 ft crown wall propagating up to 18 mph.
- **PROOF:** South Canyon Fire Accident Investigation Report (Aug 1994, pp. 4, 24, 33) found the fire initially underburned Gambel oak leaf litter at 70 ft/hr before reburning through desiccated aerial canopies at 4:00 p.m. on July 6, contributing to 14 fatalities. ([source](https://npshistory.com/publications/fire/south-canyon-fire-investigation.pdf))

### `HYDRO-112` — fire_shelter_deployment_failures (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT carry packs with fusees into a fire shelter, retain tools during escape, or orient a shelter perpendicular to the flame front
- **WHEN:** When retreating from an accelerating wildland blowup or executing an emergency fire shelter deployment
- **WHY:** Carrying tools and packs cuts uphill running speed against 10–18 mph flame runs; perpendicular shelter placement exposes the broad side to convective lift, and fusees carried inside a heated shelter auto-ignite and incinerate the occupant from within.
- **PROOF:** South Canyon Fire Accident Investigation Report (Aug 1994, pp. 4, 29, 34) found retained packs and tools slowed uphill escape, two shelters placed perpendicular to the fire front were compromised by wind/heat, and a shelter deployed over packs with fusees ignited internally. ([source](https://npshistory.com/publications/fire/south-canyon-fire-investigation.pdf))

### `HYDRO-113` — wildfire_entrapment_forensics (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER abandon an established black safety zone to hike through unburned brush toward a distant ranch when convective cells are building nearby.
- **WHEN:** When a hotshot or hand crew holds a cold burned ridge perimeter during afternoon thunderstorm buildup over complex canyon terrain.
- **WHY:** Fading squall lines generate meso-gamma density currents and localized microburst downdrafts (45+ mph) that flip a flanking fire into a high-speed head fire within minutes, cutting off both forward escape and ridge retreat inside box canyons where dense chaparral burns above 2000°F, exceeding fire-shelter survivability.
- **PROOF:** Yarnell Hill Fire SAIR (2013, pp. 1, 31-32): Granite Mountain IHC left the black after 1604 without notifying IC (30+ min radio gap); at 1630 thunderstorm outflows drove a 10-12 mph fire run that overran 19 firefighters 600 yards short of Boulder Springs Ranch at >2000°F with <2 min to deploy. ([source](https://lessonslearned-prod-media-bucket.s3.us-gov-west-1.amazonaws.com/s3fs-public/irdoc/Yarnell_Hill_Fire_Investigation_Report.pdf))

### `HYDRO-114` — wildfire_entrapment_forensics (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT drop aerial retardant onto an active division flank without confirming burnout status and verifying matching radio tone guards across crews.
- **WHEN:** During rapid Type 4 to Type 1 incident escalation when Air Attack directs Single Engine Airtankers over divisions executing a firing operation.
- **WHY:** Missing radio tone guards sever cross-division communications and force ad-hoc frequency workarounds, leaving Air Attack blind to ground firing intent; dropping retardant onto an active burnout extinguishes the widening black anchor and pushes crews onto an exposed direct fire edge.
- **PROOF:** Yarnell Hill Fire SAIR (2013, pp. 10, 20): Unprogrammed radio tone guards forced DIVS Z onto an intra-crew radio; at 1136 and 1145 Air Attack directed two SEAT retardant drops directly onto Granite Mountain IHC's burnout, forcing DIVS A to abandon the burnout and shift to direct attack. ([source](https://lessonslearned-prod-media-bucket.s3.us-gov-west-1.amazonaws.com/s3fs-public/irdoc/Yarnell_Hill_Fire_Investigation_Report.pdf))

### `HYDRO-116` — fireline_human_factors (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT estimate canyon blowup winds from calm lee-slope air, nor allow uphill-escaping crews to retain packs and hand tools or enter steep gullies.
- **WHEN:** When crews build downhill flank lines in steep narrow drainages ahead of a dry cold front and must outrun an upslope fire surge.
- **WHY:** Cold-front winds evacuating air across ridgetops induce pressure-driven upcanyon jets below sheltered flanks; once upslope runs hit 6-9.6 ft/s, ingrained stigma against dropping gear slows escape just enough to cause fatal overrun yards below the ridge, while gullies funnel lethal convective gas and smoke.
- **PROOF:** USDA FS RMRS-RP-9 (1998, pp. 44-46, App. C) & Putnam (1994): 45-50 mph ridgetop winds drove 25-35 mph upcanyon suction while lower West Flank stayed calm; 12 firefighters carrying tools/packs died 120-280 ft below Zero Point, 2 helitack members died in a 50-ft gully, and Putnam counted 23 uphill gear-retention fatalities. ([source](https://lessons.wildfire.gov/incident/south-canyon-fire-entrapment-fatalities-1994))

### `HYDRO-120` — wui_conflagration_physics (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on pre-fire street sweeping or roof cleaning to keep defensible space fuel-free throughout a multi-front WUI conflagration under pines.
- **WHEN:** When drought- or disease-stressed pine canopies overhang cleared streets, roofs, gutters, and fire stations during high-wind firestorms.
- **WHY:** Convective heat plumes and strong winds strip dry needles from tree crowns mid-event ("needle drop"), re-depositing wind-blown burning "tumbleweed" needle piles against cleared walls and fueling second and third fire fronts hours after initial passage.
- **PROOF:** NIST TN 2135 (2021, pp. 129-130): Even though Paradise had just swept streets and owners had cleaned roofs, wind-driven needle drop caused the area around Fire Station 35 to burn three separate times, and Eastern Pearson Rd burned under a second front at 13:15 after burning at 09:00-10:30. ([source](https://www.nist.gov/system/files/documents/2021/02/01/NIST%20TN%202135%20Report.pdf))

### `HYDRO-133` — entrapment_escape (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER retain heavy packs, pulaskis, or chainsaws when initiating an uphill emergency escape from an advancing wildfire front
- **WHEN:** When fire behavior outpaces planned containment and a crew transitions from suppression to foot retreat up steep slopes (>30%) in flashy fuels
- **WHY:** Under acute survival stress, firefighters suffer 'expertise lock'—identity fusion with the tools of their trade—causing them to carry 30-45 lb packs and saws that cut uphill climbing speed by 15-20% while flames accelerate exponentially up-slope.
- **PROOF:** Mann Gulch Fire (1949): crew members who refused foreman Wagner Dodge's order to drop tools were overtaken by 30-ft flames moving at 610 ft/min on a 76% slope (13 killed inside a 100x300-yd zone). South Canyon Fire (1994): Putnam's 1994-1995 USFS analysis showed dropping packs/tools yields 15-20% faster escape speed and identified 23 wildland firefighter fatalities since 1990 attributable to not dropping gear. ([source](https://lessonslearned-prod-media-bucket.s3.us-gov-west-1.amazonaws.com/2024-06/Human%20Factors%20Workshop%201995.pdf))

### `HYDRO-134` — human_factors_decisionmaking (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER issue an unbriefed, counter-intuitive survival maneuver or sudden retreat direction without simultaneously transmitting the tactical 'why'
- **WHEN:** When a crew leader executes an unorthodox tactical reversal, escape burn-out, or abrupt disengagement with an unfamiliar or ad-hoc crew
- **WHY:** Karl Weick's sensemaking analysis shows that unexplained anomalies shatter role structure under time pressure; without a shared mental model, subordinates interpret an unfamiliar lifesaving improvisation (such as lighting an escape fire) as irrational panic and disobey it.
- **PROOF:** Mann Gulch Fire (Aug 5, 1949): foreman Wagner Dodge scouted the south slope, privately termed thick timber a 'death trap,' ordered second-in-command William Hellman to march the 15-person smokejumper crew toward the Missouri River without explaining why, and later lit an escape fire in front of them; having never trained on escape fires and lacking shared context, the crew rejected his order and ran past him toward the ridge (13 died; Harrison's watch melted at 5:56 p.m.). ([source](https://lessonslearned-prod-media-bucket.s3.us-gov-west-1.amazonaws.com/2024-06/Human%20Factors%20Workshop%201995.pdf))

### `HYDRO-135` — fireline_tactics (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER construct downhill direct handline in unburned brush or timber above active fire without a secure anchor point and continuous lateral escape visibility
- **WHEN:** When assigning crews to build direct line downhill toward a drainage bottom or mid-slope bench while spot fires or creeping flanks remain active below
- **WHY:** Gravity, slope pre-heating, and terrain-channeled winds invert the speed ratio: upslope crown runs move at 6-9 ft/sec while burdened firefighters climbing 55% slopes slow to 1.1-1.6 ft/sec, making uphill foot escape along the freshly cut line physically impossible.
- **PROOF:** South Canyon Fire on Storm King Mountain (July 6, 1994): smokejumpers and Prineville Hotshots cut downhill West Flank fireline down a 55% slope for 300 ft, across a 10% bench for 380 ft, and 800 ft along a contour above unburned fuels in the West Drainage; when a 1520 dry cold front brought 30-45 mph up-canyon winds, fire ran uphill at 6-9 ft/sec vs reenacted firefighter uphill travel of 2.7-3.5 ft/sec (dropping to 1.1-1.6 ft/sec on the steepest pitch), killing 12 on the West Flank line and 2 helitack upslope. ([source](https://lessons.wildfire.gov/incident/south-canyon-fire-entrapment-fatalities-1994))

### `HYDRO-138` — shelter_deployment (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER deploy a fire shelter on a steep rock scree slope or draw above a road when a flat mineral-soil roadbed or sandbar lies below
- **WHEN:** When selecting an emergency fire shelter deployment site inside a steep V-shaped canyon ahead of an approaching crown fire
- **WHY:** Large uneven boulders prevent the shelter's foil skirt from sealing flat against mineral soil, allowing >50 mph convective superheated gases to infiltrate underneath, while elevated slope draws align directly with the impinging convection column and radiant heat from adjacent brush/trees.
- **PROOF:** Thirtymile Fire, Chewuch River Canyon (July 10, 2001, USFS Factual & Management Evaluation Reports): 6 firefighters deployed in a 15-20 ft cluster on an elevated rock scree slope in a slight draw above the road while 10 people (8 firefighters, 2 civilians) deployed on the flat road below; 4 of 6 on the scree died (temperatures >500°F delaminated shelter foil and boulders prevented edge sealing), whereas all 10 on the road survived. ([source](https://lessons.wildfire.gov/incident/thirtymile-fire-fatalities-2001))

### `HYDRO-139` — shelter_deployment (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER enter a deployed fire shelter wearing a line pack or leave fusees and fuel-laden gear inside or adjacent to the shelter footprint
- **WHEN:** When time-compressed burnover forces immediate fire shelter deployment under rising radiant heat and wind-driven embers
- **WHY:** Keeping packs on reduces interior air-gap clearance against the hot foil shell, prevents tight ground-edge sealing, and introduces synthetic fabrics and pyrotechnic fusees inside the shelter that ignite via conductive heat and cause fatal airway burns.
- **PROOF:** Thirtymile Fire (July 10, 2001, USFS Factual Report Findings 24 & 25): several firefighters on the rock scree deployed with their backpacks on and head facing the flames contrary to procedure; post-burnover forensics recovered remains of a backpack and melted fusee slag underneath the shelter of one deceased firefighter, while adjacent line gear ignited. ([source](https://lessons.wildfire.gov/incident/thirtymile-fire-fatalities-2001))

### `HYDRO-144` — entrapment_escape (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER leave a ridge-top road to take an unburned box-canyon shortcut toward a safety zone when active fire occupies adjacent ridges
- **WHEN:** When relocating on foot along a ridge road overlooking unburned steep shrub canyons during active afternoon burning
- **WHY:** Descending into a box canyon eliminates the ridge-top back-side escape option, destroys visual line-of-sight to the approaching flame front, and funnels convective/radiant heat inside an unburned fuel chimney.
- **PROOF:** Yarnell Hill Fire (June 30, 2013, SAIR Key Action B): around 1620, Granite Mountain IHC descended off the two-track ridge road into an unburned box canyon choked with 45-year decadent chaparral because the direct route to Boulder Springs Ranch looked shorter; once inside the bowl, terrain blocked sightlines and lateral bailouts, leaving <2 minutes to clear a site before >2,000°F flames killed all 19. ([source](https://lessons.wildfire.gov/incident/yarnell-hill-fire-entrapment-fatalities-2013))

### `HYDRO-145` — communications_lces (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER pull or reassign a crew's sole Lookout to move vehicles without immediately posting a replacement lookout or establishing aerial ATGS overwatch
- **WHEN:** When rising fire danger breaches a lookout's trigger point and triggers vehicle relocation during ongoing crew repositioning
- **WHY:** Removing the sole external observer exactly as the crew enters terrain with occluded sightlines breaks the 'L' in LCES at maximum tactical vulnerability, leaving both the crew and ICP unaware that the fire flank has turned behind them.
- **PROOF:** Yarnell Hill Fire (June 30, 2013, ADOSH WFA Report): at ~1555, after trigger points breached, the Granite Mountain IHC Lookout left his post to move crew trucks and UTVs to safety; when the 19-person crew subsequently moved off the ridge after 1604 into the unburned box canyon, they had no ground lookout and never asked Air Attack (ATGS) to track them, resulting in a 33-minute blind gap (1604-1637) before entrapment at 1642. ([source](https://lessons.wildfire.gov/incident/yarnell-hill-fire-entrapment-fatalities-2013))

### `HYDRO-146` — human_factors_decisionmaking (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow a prior unfulfilled severe-weather forecast to desensitize crews against acting on a subsequent thunderstorm outflow warning
- **WHEN:** When a second convective outflow or frontal wind advisory arrives within hours of an earlier forecast that failed to produce winds on-site
- **WHY:** 'Cry-wolf' habituation from an earlier non-event causes crews to anchor on current calm flanking behavior rather than preparing for sudden microburst/density-current wind reversals that turn parallel flanks into head fires within minutes.
- **PROOF:** Yarnell Hill Fire (June 30, 2013, SAIR): a 1402 weather update warned of 35-45 mph NE thunderstorm winds that never materialized, priming complacency; when the Fire Behavior Analyst relayed a second NWS outflow warning at 1526 predicting 40-50 mph N/NE gusts, Granite Mountain IHC acknowledged receipt yet still exited the black after 1604 before outflows hit at 1630. ([source](https://lessons.wildfire.gov/incident/yarnell-hill-fire-entrapment-fatalities-2013))

## Tier A — Empirical Failure Modes & Postmortems (26)

### `HYDRO-062` — flood_uncertainty_quantification (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** DO NOT assume nominal 90% conformal prediction coverage holds uniformly inside high-risk flood zones when ground-truth labels come from Sentinel-1 SAR inventories.
- **WHEN:** When using conformal prediction intervals from SAR-trained flood susceptibility models to quantify risk for critical infrastructure such as highways, bridges, and hydro installations.
- **WHY:** Marginal conformal guarantees do not prevent conditional under-coverage when Sentinel-1 SAR flood detection errors concentrate in complex terrain or high-hazard corridors; SAR label noise degrades empirical coverage in high-risk zones to 45-59% despite an 82.9% overall test-set coverage.
- **PROOF:** "Flood Risk Follows Valleys, Not Grids: Graph Neural Networks for Flash Flood Susceptibility Mapping in Himachal Pradesh with Conformal Uncertainty Quantification" (arXiv:2603.15681v1) found that a 90% conformal predictor achieved 82.9% empirical coverage on the held-out 2023 test set but dropped to 45-59% coverage in high-risk zones due to SAR label noise. ([source](http://arxiv.org/abs/2603.15681v1))

### `HYDRO-074` — hydrological_age_numerics (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT solve transient 3-D environmental water age distributions by directly discretizing the extra water-age coordinate over long time horizons.
- **WHEN:** Simulating time-dependent water age or generalized component exposure time distributions in realistic 3-D groundwater flow domains over extended periods.
- **WHY:** Incorporating water age as an explicit additional coordinate yields an extended transport operator whose extra dimensionality makes direct numerical integration nearly intractable for real 3-D domains over long horizons; applying a Laplace Transform along the age coordinate paired with standard time-marching eliminates that computational wall.
- **PROOF:** Transient Water Age Distributions in Environmental Flow Systems: The Time-Marching Laplace Transform Solution Technique (arXiv:1109.3133v2): direct solutions of the extended age operator fail in 3-D long-horizon domains unless transformed via Laplace-domain time-marching. ([source](http://arxiv.org/abs/1109.3133v2))

### `HYDRO-059` — watershed_zonal_flood_modeling (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT aggregate runoff-converging terrain indicators (slope and distance from stream) using pixel-local values instead of sub-watershed maximum zonal statistics.
- **WHEN:** When estimating flood disaster risk across basins where upland surface runoff converges downslope toward stream networks.
- **WHY:** Pixel-level indicators evaluate each cell independently and fail to capture the physical threat propagated by neighboring runoff-contributing source cells within the same drainage unit; constraining stream-distance and slope via Multiple Flow Direction (MFD) sub-watershed maximum zonal statistics captures upstream convergence and sharply increases flood-extent accuracy.
- **PROOF:** "An extended watershed-based zonal statistical AHP model for flood risk estimation: Constraining runoff converging related indicators by sub-watersheds" (arXiv:2107.02043v1) showed MFD sub-watershed maximum zonal statistics improved correct ratio from 67% to 83% (validation 1) and 23% to 60% (validation 2) over pixel-based AHP in the Chaohu basin. ([source](http://arxiv.org/abs/2107.02043v1))

### `HYDRO-057` — urban_flood_bgi_optimization (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER optimize urban Blue-Green Infrastructure placement and sizing against a single extreme rainstorm return period such as T=100 years.
- **WHEN:** When sizing and spatially allocating urban Blue-Green Infrastructure (BGI) using distributed hydrodynamic models and genetic algorithms (NSGA-II) under damage-cost or benefit-cost objectives.
- **WHY:** Spatial layouts and combined capacities tuned solely to a 100-year storm overfit one extreme runoff regime and perform poorly across shorter, more frequent return periods (10- to 50-year storms), severely degrading Median Risk Difference, Maximum Risk Difference, and Area Under Pareto Front compared to multi-return-period composite optimization.
- **PROOF:** "Robust blue-green urban flood risk management optimised with a genetic algorithm for multiple rainstorm return periods" (arXiv:2502.12174v2) showed that 100-year-optimized BGI designs perform poorly at shorter return periods, whereas composite optimization across T={10, 20, 30, 50, 100} years using DDC and EAD improved MedRD by 22% and AUPF by 73% at T=20 and MaxRD by 23% at T=50. ([source](http://arxiv.org/abs/2502.12174v2))

### `HYDRO-060` — flash_flood_ml_susceptibility (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** NEVER model flash flood susceptibility using pixel-independent tabular ML classifiers (RF, XGBoost, LightGBM) in topographically connected river basins.
- **WHEN:** When mapping flash flood susceptibility at fine resolution (e.g., 30 m environmental layers) across mountainous or valley-routed drainage networks.
- **WHY:** Tabular pixel-based classifiers treat every grid cell independently and discard the hydrological routing fact that upstream flooding propagates hazard downstream along valley networks; encoding directed watershed connectivity in a Graph Neural Network yields a +0.097 AUC gain over pixel-based ensembles.
- **PROOF:** "Flood Risk Follows Valleys, Not Grids: Graph Neural Networks for Flash Flood Susceptibility Mapping in Himachal Pradesh with Conformal Uncertainty Quantification" (arXiv:2603.15681v1), evaluated over 460 sub-watersheds, 1,700 directed edges, and 3,000 Sentinel-1 SAR events (2018-2023), showed GraphSAGE achieved AUC = 0.978 +/- 0.017 vs. 0.881 for the best pixel-based baseline. ([source](http://arxiv.org/abs/2603.15681v1))

### `HYDRO-061` — hydrological_model_validation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** NEVER use random train-test splits to benchmark spatial flash flood susceptibility models across connected watersheds.
- **WHEN:** When cross-validating ML or GNN flood susceptibility models built from multi-basin remote-sensing flood inventories and spatial environmental covariates.
- **WHY:** Spatial autocorrelation and shared basin hydrology between neighboring training and test samples leak target signal across random splits, inflating reported AUC by 5 to 15 percentage points and masking generalization failures on unseen basins that leave-one-basin-out spatial cross-validation exposes.
- **PROOF:** "Flood Risk Follows Valleys, Not Grids: Graph Neural Networks for Flash Flood Susceptibility Mapping in Himachal Pradesh with Conformal Uncertainty Quantification" (arXiv:2603.15681v1) reports that random splits inflate AUC by 5-15% relative to leave-one-basin-out spatial cross-validation. ([source](http://arxiv.org/abs/2603.15681v1))

### `HYDRO-063` — streamflow_forecasting_transfer (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** NEVER deploy a data-driven streamflow forecasting model trained solely on historical reanalysis inputs directly onto operational NWP weather forecasts without forecast-domain fine-tuning.
- **WHEN:** When running recurrent global streamflow models (e.g., LSTMs) in operational flood-preparedness pipelines across 1- to 10-day forecast lead times.
- **WHY:** Operational weather forecasts (e.g., ECMWF HRES, GraphCast) exhibit growing bias, dispersion, and error structure across lead times that are absent from historical reanalysis data; without two-stage transfer learning and mixed fine-tuning, this covariate shift causes forecast skill to decay rapidly with lead time.
- **PROOF:** "KNOU-Flood: Advancing global streamflow forecasting with lead-aware probabilistic machine learning" (arXiv:2610.20640v1), benchmarked across 2,099 test basins (2021-2023), documents progressive lead-time skill degradation when reanalysis-trained models are driven by operational forecasts, mitigated by two-stage transfer learning and mixed fine-tuning. ([source](http://arxiv.org/abs/2610.20640v1))

### `HYDRO-064` — streamflow_forecast_window_encoding (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** DO NOT feed a single scalar forecast lead time uniformly across the entire temporal input window of a recurrent streamflow model.
- **WHEN:** When conditioning sequence models (e.g., LSTMs with long historical lookback windows such as 424 days) on multi-day operational meteorological forecasts.
- **WHY:** Replicating a single forecast lead time across the full input sequence destroys lead-aware temporal alignment and severely degrades long-horizon skill; even with identical trained weights, this input-protocol flaw cuts LT10 median KGE' nearly in half (from 0.34 to 0.18).
- **PROOF:** "KNOU-Flood: Advancing global streamflow forecasting with lead-aware probabilistic machine learning" (arXiv:2610.20640v1) proved that identical model weights yield LT10 median KGE' of 0.18 vs. 0.34 solely depending on how forecasts are fed into the input window, revealing that much of AIFL's reported lead-time decay was an input-protocol artifact. ([source](http://arxiv.org/abs/2610.20640v1))

### `HYDRO-065` — extreme_flood_probabilistic_forecasting (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** DO NOT rely on deterministic LSTM streamflow baselines or single-seed unweighted ensemble runs to issue warnings for rare (>=10-year return period) floods.
- **WHEN:** When forecasting extreme flood return periods (10-year and larger events) using neural hydrological models trained across large multi-basin datasets.
- **WHY:** Deterministic point forecasts provide no predictive uncertainty and underperform fair-CRPS latent-noise ensembles across all lead times; meanwhile, unweighted probabilistic training leaves rare-flood detection sensitive to initialization seed, requiring explicit tail-weighted objectives to improve >=10-year flood skill.
- **PROOF:** "KNOU-Flood: Advancing global streamflow forecasting with lead-aware probabilistic machine learning" (arXiv:2610.20640v1) across 2,099 test basins and three seeds showed probabilistic KNOU-Flood outperformed deterministic baselines across LT1-LT10 (median KGE' 0.48 vs. 0.34 at LT10), while rare-flood skill depended on random seed unless a tail-weighted variant was applied for >=10-year events. ([source](http://arxiv.org/abs/2610.20640v1))

### `HYDRO-066` — flood_insurance_climate_horizons (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER price or stress-test 1-to-5-year flood insurance contracts using only sub-annual seasonal forecasts or multidecadal climate projections.
- **WHEN:** When structuring, pricing, or stress-testing financial instruments and flood insurance portfolios with 1-to-5-year fiscal horizons.
- **WHY:** Seasonal forecasts cover only months and cannot represent multi-year clustering, while multidecadal projections smooth out or misalign with interannual-to-decadal climate variability, leaving 1-to-5-year portfolios blind to nonstationary regime-driven flood risk.
- **PROOF:** "An Attention-Based Stochastic Simulator for Multisite Extremes to Evaluate Nonstationary, Cascading Flood Risk" (arXiv:2509.14162v3) highlights the critical modeling gap between months-long seasonal forecasts and multidecadal projections for 1-to-5-year flood coverage contracts across >100 Mississippi River Basin sites. ([source](http://arxiv.org/abs/2509.14162v3))

### `HYDRO-067` — multisite_cascading_flood_risk (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** DO NOT model site-level flood frequency, intensity, and duration independently when assessing geographic diversification in multi-asset flood portfolios.
- **WHEN:** When simulating portfolio-scale flood losses across multiple gauges, assets, or regions within an interconnected river basin.
- **WHY:** Interannual climate variability drives synchronous spatiotemporal flood clustering across sites; simulating multivariate flood frequency, intensity, and duration independently per site erases cascading cross-site correlations, overstates diversification benefits, and underestimates correlated portfolio tail losses.
- **PROOF:** "An Attention-Based Stochastic Simulator for Multisite Extremes to Evaluate Nonstationary, Cascading Flood Risk" (arXiv:2509.14162v3) demonstrated across >100 Mississippi River Basin sites that large-scale climate drivers produce spatiotemporally coherent, cascading flood clusters that challenge asset diversification. ([source](http://arxiv.org/abs/2509.14162v3))

### `HYDRO-068` — wdn_hydraulic_estimation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT rely solely on pure physics-based hydraulic simulation for Water Distribution Network pressure estimation when telemetry is incomplete.
- **WHEN:** Reconstructing pressure and flow states across large-scale Water Distribution Networks under partial observability and parameter uncertainty.
- **WHY:** Pure mathematical hydraulic simulations require extensive manual configuration and fail to produce accurate network-wide state estimates when sensor observations are sparse and system parameters carry high real-world uncertainty.
- **PROOF:** Graph Neural Networks for Pressure Estimation in Water Distribution Systems (arXiv:2311.10579v1): pure physics models break down under partial observability and uncertainty, whereas hybrid GNN estimation achieves 1.94 mH2O MAE and 7% MAPE on a large-scale Dutch WDN. ([source](http://arxiv.org/abs/2311.10579v1))

### `HYDRO-070` — wdn_topological_resilience (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER equate random-failure tolerance with structural resilience in Water Distribution Networks without auditing topological bridges and cut sets.
- **WHEN:** Evaluating operational vulnerability and demand-node isolation risk in spatially organized sparse planar Water Distribution Networks.
- **WHY:** Sparse planar water distribution graphs can survive random node or link failures yet suffer catastrophic isolation of demand nodes from water sources under targeted disruption of bridges and cut sets; optimization models must explicitly quantify loop redundancy via meshed-ness and structural robustness via spectral algebraic connectivity.
- **PROOF:** A complex network approach to robustness and vulnerability of spatially organized water distribution networks (arXiv:1008.1770v2): spectral graph analysis demonstrates distinct vulnerability profiles between random failures and targeted attacks on bridges and cut sets. ([source](http://arxiv.org/abs/1008.1770v2))

### `HYDRO-072` — water_usage_disaggregation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** NEVER train household water disaggregation classifiers assuming non-overlapping appliance runs or cross-region dataset transferability.
- **WHEN:** Disaggregating single and concurrent domestic appliance water events from aggregate smart-meter time series with scarce local labeled data.
- **WHY:** Multiple appliances frequently run concurrently with overlapping and intermittent flow patterns that obscure individual events, while single households lack large labeled datasets and regional usage profiles and meter resolutions diverge—requiring synthetic time series parameterized by local regional characteristics and a small seed of real regional labels.
- **PROOF:** Non-intrusive Water Usage Classification Considering Limited Training Data (arXiv:2301.03457v1): overlapping intermittent flows and regional variance defeat standard ML models without region-conditioned synthetic data generation. ([source](http://arxiv.org/abs/2301.03457v1))

### `HYDRO-073` — transient_groundwater_age (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER apply steady-state advection-dispersion water age equations to groundwater systems undergoing transient climatic or pumping shifts.
- **WHEN:** Diagnosing groundwater renewal, contaminant mixing, or hydro-dispersive parameters in surface and subsurface hydrology under changing flow regimes.
- **WHY:** Water age transport reduces to a standard advection-dispersion equation only under steady-state flow; when climate variability, hydrologic shifts, or human extraction alter flow regimes, transient water age frequency distributions diverge from stationary formulations and require an extended transport operator.
- **PROOF:** Transient Water Age Distributions in Environmental Flow Systems: The Time-Marching Laplace Transform Solution Technique (arXiv:1109.3133v2): steady-state advection-dispersion equivalence breaks down when flow regimes vary over time. ([source](http://arxiv.org/abs/1109.3133v2))

### `HYDRO-075` — urban_dma_forecasting (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** NEVER rely exclusively on a target District Metered Area's own historical flow stream for short-term urban water consumption forecasting.
- **WHEN:** Forecasting short-term water demand in urban Water Distribution Networks partitioned into District Metered Areas with potential sensor faults or unmetered zones.
- **WHY:** Relying solely on local DMA history misses broader network context and collapses whenever local flow sensors malfunction with erroneous readings or when a DMA is unmonitored due to computational constraints; feeding correlated peer DMAs' consumption patterns into deep learning models sustains accurate forecasts even without local DMA data.
- **PROOF:** Urban Water Consumption Forecasting Using Deep Learning and Correlated District Metered Areas (arXiv:2501.00158v1): correlated-DMA deep learning forecasts accurately even when local DMA telemetry is faulty or absent and improves accuracy when combined with local data. ([source](http://arxiv.org/abs/2501.00158v1))

### `HYDRO-079` — water_channel_debris_detection (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** DO NOT deploy standard object detectors without small-object attention mechanisms for floating trash detection in urban water channels.
- **WHEN:** When monitoring urban rivers, canals, and agricultural feeder waterways for illegally dumped floating solid waste via surface imagery.
- **WHY:** Floating trash in urban canals is frequently disfigured, partially submerged, decomposed into small fragments, and clumped with other debris that obscures object shape, causing standard object detectors to miss small targets and allowing undetected blockages to trigger sewerage backups, urban flooding, and agricultural soil degradation.
- **PROOF:** Attention Neural Network for Trash Detection on Water Channels (arXiv:2007.04639v1) ([source](http://arxiv.org/abs/2007.04639v1))

### `HYDRO-058` — ahp_flood_risk_mapping (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT evaluate Analytic Hierarchy Process (AHP) flood risk judgment matrices directly at the individual pixel level.
- **WHEN:** When constructing multi-criteria AHP flood risk estimation models where expert judgment matrices assign relative weights across basin risk indicators.
- **WHY:** Pixel-based AHP models fluctuate intensively when judgment matrix definitions change, making flood risk maps fragile to subjective weight perturbations; aggregating indicators within sub-watersheds delimited via multiple flow direction (MFD) stabilizes model sensitivity and raises both correct ratio and fit ratio.
- **PROOF:** "Evaluating the weight sensitivity in AHP-based flood risk estimation models" (arXiv:2107.13368v1), validated against July 2020 remote-sensing flood areas in the Chaohu basin, Anhui province, China, found intensive sensitivity in pixel-based AHP while MFD sub-watershed AHP increased correct ratio by >35% and fit ratio by >5%. ([source](http://arxiv.org/abs/2107.13368v1))

### `HYDRO-076` — solar_water_photodegradation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT use heterogeneous unpatterned polymeric microlenses for solar-driven water purification when ordered microlens arrays can be patterned.
- **WHEN:** Designing surface-microlens-enhanced photodegradation reactors or functionalized transparent containers to remove micropollutants from contaminated water.
- **WHY:** At identical total incident power per unit surface area, random unpatterned microlenses achieve only half the photodegradation efficiency of ordered microlens arrays because ordered arrays align focal points on a shared plane, creating coupled high local concentrations of active species that accelerate micropollutant breakdown (30%-170% faster in functionalized bottles).
- **PROOF:** Surface microlenses for much more efficient photodegradation in water treatment (arXiv:2204.01842v1): ordered microlens arrays double photodegradation efficiency compared to heterogeneous unpatterned microlenses at equal total power. ([source](http://arxiv.org/abs/2204.01842v1))

### `HYDRO-129` — hydropower_cavitation_dead_pool (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume hydropower turbines operate down to penstock intake elevation or that low-level river outlet works can sustain full river deliveries.
- **WHEN:** When mega-drought reservoir levels approach minimum power pool or force prolonged downstream compact releases solely through bypass tubes.
- **WHY:** Even 20 ft above penstock intakes, insufficient submergence spawns air-sucking surface vortices that cause explosive cavitation inside turbines; closing penstocks shifts all flow to smaller River Outlet Works unrated for continuous duty, where low-head physics triggers tube cavitation and functional failure 24 ft above dead pool.
- **PROOF:** High Country News & Circle of Blue reporting on USBR Glen Canyon Dam assessments: Minimum power pool (3,490 ft) sits 20 ft above the 15-ft penstocks (3,470 ft) to prevent vortex cavitation; Reclamation found the 4x 96-in ROWs (at 3,370 ft) suffered cavitation in 2023 low-head tests and may fail functionally by 3,394 ft. ([source](https://www.circleofblue.org/2026/supply/glen-canyon-dam-faces-its-existential-moment/))

### `HYDRO-140` — shelter_deployment (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a single-layer or foil fire shelter protects against direct flame contact or sustained convective plume impingement in heavy fuels
- **WHEN:** When evaluating survival zones surrounded by dense chaparral, timber slash, or heavy shrub fuels capable of direct flame impingement (>500°F convective load)
- **WHY:** Foil-fiberglass shelters reflect ~95% of radiant heat only while an internal air gap and intact foil-laminate adhesive survive; above ~500°F adhesive delaminates, and direct flame contact (>1,400-2,000°F) destroys the foil barrier and causes fatal superheated-gas inhalation.
- **PROOF:** Thirtymile Fire (2001, USFS Factual Report): temperatures >500°F on the rock scree caused rapid adhesive delamination and loss of the reflective aluminum layer (4 fatalities). IAWF Fire Shelter Project Review notes 21 lives lost in shelters (including 19 at Yarnell Hill in 2013 where >2,000°F direct flame contact in chaparral overwhelmed all shelters), prompting NASA LaRC convective-heating shelter redesigns. ([source](https://www.iawfonline.org/article/developing-a-more-effective-fire-shelter/))

### `HYDRO-080` — experimental_water_characterization (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER attribute anomalous phase, structural, or static magnetic-field effects to pure water without first eliminating dissolved solutes and nanobubbles.
- **WHEN:** When conducting or evaluating laboratory water-physics and water-chemistry experiments investigating non-standard water phases or field effects.
- **WHY:** Dissolved solutes and persistent nanobubbles contaminate and confound careful laboratory measurements, creating spurious anomalies that mimic real physical phenomena and trap researchers in non-reproducible pathological science—as documented in polywater, Pollack's fourth phase of water, and static magnetic-field water claims.
- **PROOF:** Pathological Water Science -- Four Examples and What They Have in Common (arXiv:2010.07287v1) ([source](http://arxiv.org/abs/2010.07287v1))

### `HYDRO-099` — tree_topping_hinge_cuts (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT make the final back cut on a negative-rigged tree top without first cutting kerf cuts into the sides of the hinge wood.
- **WHEN:** When rigging down a tree top where outer bark or side sapwood fibers flank the directional notch and hinge wood.
- **WHY:** Unsevered side fibers tear unevenly and hold onto the hinge as the top tips, skewing the heavy top sideways off its intended drop path instead of hinging cleanly into the rigging line.
- **PROOF:** Bino H ('Expert Arborist Reacts to Deadly Tree Rigging Fails') analyzing a picture-perfect top drop where the climber pre-cut side kerfs alongside the notch and rigging setup. ([source](https://www.youtube.com/watch?v=3Nkuv57jUBU))

### `HYDRO-101` — port_a_wrap_rigging_positioning (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT mount a Port-A-Wrap inside the drop zone or feed the tail line out to the side instead of straight behind your stance.
- **WHEN:** When anchoring a Port-A-Wrap friction device on the ground and positioning yourself to lower rigged limbs or logs.
- **WHY:** Placing the device on the drop side exposes the operator to falling wood, and feeding the rope at an angle instead of inline behind your body creates a lateral yank during load surges that pulls you off balance.
- **PROOF:** Bino H ('Expert Arborist Reacts to Deadly Tree Rigging Fails') critiquing a ground worker's Port-A-Wrap setup where the rope spooled off to the right instead of behind the operator, while praising off-tree placement away from the drop zone. ([source](https://www.youtube.com/watch?v=3Nkuv57jUBU))

### `HYDRO-102` — arborist_chunk_notching (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT restrict a heavy upright trunk chunk's directional notch to a shallow one-third depth when pushing it off on spikes.
- **WHEN:** When blocking down heavy, de-limbed trunk sections on spikes after all upper crown weight has already been removed.
- **WHY:** A narrow one-third notch forces a spiked climber to exert dangerous pushing force to tip a heavy upright log, whereas a wider open-face notch (half diameter or deeper with intact hinge wood) lets the chunk roll over with minimal push.
- **PROOF:** Bino H ('Expert Arborist Reacts to Deadly Tree Rigging Fails') explaining why climbers break the beginner 1/3 notch rule on de-limbed heavy chunks by cutting a wide, half-diameter or deeper open-face notch. ([source](https://www.youtube.com/watch?v=3Nkuv57jUBU))

### `HYDRO-108` — climber_spar_preparation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave unflushed branch stubs protruding from the spar when climbing up to rig out a tree top.
- **WHEN:** When ascending and limbing a tree trunk in preparation for rigging down the top or blocking down sections.
- **WHY:** Leftover stubs snag rigging lines and slam directly into the climber's chest and ribs whenever a rigged top jerks or whips the spar, turning minor trunk movement into severe impact bruising or worse.
- **PROOF:** Guilty of Treeson ('Professional Arborist Reacts to TREE CUTTING FAILS!') pointing out a climber beaten up during a violent Norfolk pine top drop because he left un-flushed stubs all over the stem. ([source](https://www.youtube.com/watch?v=pL61g-cCiuc))
