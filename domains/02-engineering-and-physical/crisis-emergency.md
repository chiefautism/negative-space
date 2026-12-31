# Emergency Response & Crowd Physics (`156` constraints)

> Crowd-crush shockwaves, normalcy bias, flashover/backdraft & grease fires  
> Pillar: [Engineering, Hardware & Physical World](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (100)

### `CRISIS-006` — ev_battery_fire_interim_containment (`PRIMARY`)
- **DON'T:** Do not park an EV suspected of high-voltage battery cell electrode misalignment indoors or adjacent to buildings prior to completion of the battery assembly replacement.
- **WHEN:** Whenever storing or parking unrepaired 2022-2024 Kia EV6 and 2024 Kia EV9 vehicles subject to NHTSA Recall 26V431000 before HV battery replacement.
- **WHY:** Because misaligned cell electrodes can trigger a fire even while the vehicle is stationary and parked, indoor or structure-adjacent parking exposes surrounding buildings and occupants to fire propagation.
- **PROOF:** NHTSA Recall 26V431000 (Kia Recall SC375) owner directive advising 2022-2024 Kia EV6 and 2024 Kia EV9 owners to park outside and away from structures until the recall repair is complete. ([source](https://www.nhtsa.gov/recalls?nhtsaId=26V431000))

### `CRISIS-007` — extreme_weather_design_margins (`PRIMARY`)
- **DON'T:** Do NOT cap critical facility flood design margins at the 500-year flood mark or estimate site inundation depth using simplified local rainfall-to-depth rules of thumb.
- **WHEN:** Forecasting pre-storm flood impacts or setting elevation safety margins for critical chemical safeguards during extreme rainfall events.
- **WHY:** Naive rainfall-depth heuristics fail to model broader watershed/drainage accumulation, and capping engineering margins at the 500-year level leaves critical equipment submerged when extreme storms exceed that mark by 30+ inches.
- **PROOF:** US CSB Arkema Crosby (2017) investigation: Crosby staff estimated that 40 inches of Hurricane Harvey rain would produce only 1 to 2 feet of water on site (level with generator pads), and the facility's design margin stopped at the 500-year flood level, yet Harvey's water rose 30 inches above the 500-year mark. ([source](https://www.youtube.com/watch?v=vp7-WBJ4Vpg))

### `CRISIS-080` — crowd_event_security_staffing (`PRIMARY`)
- **DON'T:** NEVER promote or operate a high-attendance spectator event without guards and ushers positioned to immediately break up fights.
- **WHEN:** During crowded indoor sporting or entertainment exhibitions with unsegregated seating and heightened crowd tension.
- **WHY:** An uncontained altercation involving weapons triggers audible shouts of "fight" that spectators mishear as "fire," causing an uncontrolled crowd rush that shoves patrons off balconies and exposes the promoter (even when the building owner is directed not guilty) to tort liability.
- **PROOF:** Shayne v. Coliseum Building Corp. (App. Ct. Ill. 1933) — $3,000 verdict against boxing promoter James C. Mullen after a 7th-round weapons altercation triggered a "fight"/"fire" stampede pushing a patron off the balcony. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-081` — venue_crowd_panic_egress (`PRIMARY`)
- **DON'T:** DO NOT leave elevated balcony or platform seating without crowd-surge barriers and aisle control during high-density public events.
- **WHEN:** In multi-level assembly halls or arenas where elevated seating overlooks a hard lower floor during live exhibitions.
- **WHY:** Once panic begins—whether from an actual fire, a weapon sighting, or a misheard shout—a hurrying mass in tight seating rows generates lateral surge forces that push seated patrons directly off unguarded balcony edges onto the floor below.
- **PROOF:** Shayne v. Coliseum Building Corp. (App. Ct. Ill. 1933) — plaintiff Solomon Shayne was shoved from his balcony chair to the floor below during a Coliseum boxing stampede. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-082` — disaster_personnel_mobilization (`PRIMARY`)
- **DON'T:** NEVER treat a mandatory hurricane emergency recall order as optional for active fire suppression or apparatus personnel.
- **WHEN:** When a municipal fire department invokes hurricane activation guidelines requiring designated suppression staff to report at a specified recall hour.
- **WHY:** Failing to report for scheduled emergency activation degrades apparatus staffing during peak storm readiness and constitutes a sustained civil-service violation prejudicial to efficient department operations, resulting in upheld multi-week suspension.
- **PROOF:** Bankston v. Department of Fire, 26 So.3d 815 (La. Ct. App. 4th Cir. 2009) — NOFD Fire Apparatus Operator Jason Bankston's discipline for missing the 7:00 p.m. Hurricane Gustav recall under NOFD Hurricane Guidelines Section 4 was affirmed (reduced from 90 to 30 days' suspension). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-083` — fire_apparatus_resource_allocation (`PRIMARY`)
- **DON'T:** NEVER issue an administrative fire-department directive taking chartered fire companies out of service to offset an exhausted overtime budget without legislative council approval.
- **WHEN:** When a municipal fire department faces scheduled manpower shortages (e.g., 14 or 18 firefighters short) and depleted overtime accounts ahead of a high-activity holiday weekend.
- **WHY:** Reducing active engine or ladder companies below statutory city-charter minimums triggers judicial injunctive relief for irreparable harm because fewer companies lengthen response times, escalating fire severity, flashover probability, and civilian and firefighter casualties.
- **PROOF:** Donnelly v. Griffin (N.Y. Sup. Ct. 1992) — court continued a CPLR 7502(c) temporary restraint blocking Buffalo Fire Commissioner Paul Shanks' May 19, 1992 directive to close up to two companies below Buffalo City Charter § 263 levels (25 engines, 13 ladders). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-084` — hazmat_odor_emergency_entry (`PRIMARY`)
- **DON'T:** DO NOT dismiss an unexplained sharp ammonia odor in an occupied multi-unit building as a benign plumbing or plugged-vent issue without fire-department inspection.
- **WHEN:** During early-morning or off-hours tenant reports of a strong, unlocated chemical or ammonia smell inside a multi-tenant apartment building.
- **WHY:** Unidentified ammonia fumes in enclosed residential structures can indicate active illicit chemical manufacturing or hazardous leaks threatening all building occupants; fire and police responders require immediate warrantless access under the Fourth Amendment emergency exception rather than delaying for a warrant.
- **PROOF:** State v. Huber, 2011 ND 23, No. 20100209 (N.D. 2011) — landlord suspected a plugged sewer vent from an early-morning ammonia smell and called the Mandan Fire Department, leading to upheld warrantless entry into a controlled-substance manufacturing apartment under the emergency exception. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-085` — evacuation_perimeter_law_enforcement (`PRIMARY`)
- **DON'T:** NEVER make warrantless arrests near an evacuated toxic-hazard zone solely on generalized anti-looting patrol instructions without individualized probable cause.
- **WHEN:** During nighttime preventive anti-looting patrols several miles from a hazardous-material derailment after residential evacuation orders have been issued.
- **WHY:** An evacuation directive and anti-looting patrol mandate do not suspend Fourth Amendment arrest standards; an unlawful warrantless arrest requires suppression of all resulting evidence and forces dismissal of downstream prosecutions for insufficient evidence.
- **PROOF:** State v. Gilworth, Case No. CRF-74-368 (Okla. Crim. App. 1975) — after a June 12, 1974 toxic-gas train derailment near I-35 in Norman, an 11:30 p.m. anti-looting patrol arrest 3 miles away on Steed Road was ruled unlawful, suppressing evidence and forcing dismissal. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-086` — responder_injury_liability_risk (`PRIMARY`)
- **DON'T:** DO NOT rely on third-party premises-liability tort recovery to compensate firefighters injured by property hazards encountered while fighting an active fire.
- **WHEN:** When a firefighter suffers an injurious fall or structural accident on commercial premises while responding to a fire alarm.
- **WHY:** Under the common-law fireman's rule, professional emergency responders are barred as a matter of law from recovering civil tort damages from property owners for hazards inherent to emergency response, leading appellate courts to overturn even substantial plaintiff jury verdicts.
- **PROOF:** Hart v. Shastri Narayan Swaroop, Inc. (Md. 2005), quoting Shastri Narayan Swaroop, Inc. v. Hart, 158 Md.App. 63, 854 A.2d 269 (2004) — intermediate appellate court reversed a $454,396.43 jury verdict for injured firefighter Jonathan D. Hart under the fireman's rule. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-087` — ignition_source_enclosure_sealing (`PRIMARY`)
- **DON'T:** NEVER operate high-heat projection or optical equipment carrying combustible media inside a darkened booth without physical screening against phototactic insects.
- **WHEN:** When auditorium lights are extinguished and bright projector lamps illuminate an enclosed booth containing combustible film or strip media.
- **WHY:** Light-attracted hard-shelled insects drawn into the booth can enter the aperture plate, knock moving combustible film off its drive sprocket, and force the film directly against projection heat, consuming hundreds of feet of film in flames within two minutes even with new film and competent operators.
- **PROOF:** West v. Seigle Theatre (La. Ct. App. 1940) — a hard-shelled bug entered the dark Monroe theatre booth and aperture plate, derailing new film off the sprocket into projector heat and burning 200 feet of film in under two minutes. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-088` — assembly_fire_stampede_dynamics (`PRIMARY`)
- **DON'T:** DO NOT assume an enclosed-booth equipment fire extinguished within two minutes will prevent patron stampede injuries in a darkened auditorium.
- **WHEN:** When flames flare from a projection booth or backstage equipment in a darkened, crowded theatre with balcony seating.
- **WHY:** Even before flames exit the booth ports or cause structural damage, a single vocal alarm of "Fire!" from visible flaring triggers an immediate, self-reinforcing patron stampede toward exits in the dark, causing crush and trampling injuries independent of fire spread.
- **PROOF:** West v. Seigle Theatre (La. Ct. App. 1940) — although the projection-booth film fire was extinguished within two minutes and may not have extended through the port, cries of "Fire!" triggered a balcony patron stampede injuring the plaintiff. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-089` — crowd_dispersal_tactics (`PRIMARY`)
- **DON'T:** NEVER send a small police detail directly into a gathered crowd of hundreds to disperse them and execute isolated physical arrests without riot protection or containment.
- **WHEN:** When responding at night to an uncontained gathering of several hundred people around a bonfire near an abandoned tunnel who are chanting or filming.
- **WHY:** Attempting forced dispersal and grabbing an individual participant inside a dense, aroused crowd instantly shifts group behavior from passive gathering to collective hostility, triggering thrown debris and asphalt projectiles that severely injure officers during arrest attempts.
- **PROOF:** Kaya v. Partington (R.I. 1996) — Providence Police Sgt. John C. Kaya and several officers tried to disperse several hundred youths around a bonfire near Benefit Street; the crowd turned violent, throwing asphalt and injuring Kaya in the face while arresting a participant. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-090` — responder_injured_on_duty_exclusivity (`PRIMARY`)
- **DON'T:** DO NOT expect to bypass statutory injured-on-duty benefit caps by suing municipal public-safety leadership for negligent tactical crowd-control deployment.
- **WHEN:** When a municipal police officer or emergency responder sustains work-related melee injuries while dispersing a hostile crowd and receives statutory IOD benefits.
- **WHY:** Statutory injured-on-duty (IOD) compensation schemes operate as the exclusive remedy against the city and public-safety officials for on-duty deployment injuries, resulting in summary judgment dismissing negligence damages suits.
- **PROOF:** Kaya v. Partington (R.I. 1996) — summary judgment for the City of Providence, Public Safety Commissioner Partington, and Police Chief Gannon was affirmed after Sgt. Kaya received IOD benefits under G.L. 1956 ch. 19, title 45. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-091` — fire_investigation_scene_handoff (`PRIMARY`)
- **DON'T:** NEVER leave an extinguished structure-fire scene before cause-and-origin is determined without a formal transfer of scene custody to incoming fire-marshal or police investigators.
- **WHEN:** During multi-agency post-extinguishment fire investigations spanning local volunteer departments, municipal chiefs, and state fire-marshal or state-police lab personnel arriving hours later.
- **WHY:** If the initial incident commander leaves after a brief walkthrough without formally turning over scene custody while firefighters remain on site, defendants gain grounds to challenge subsequent warrantless cause-and-origin searches as unconstitutional under the Fourth Amendment.
- **PROOF:** Null v. State, 690 N.E.2d 758 (Ind. Ct. App. 1998) — Arcadia Fire Chief Bangle summoned State Fire Marshal investigator Bill Tuck nearly seven hours after the 4:00 a.m. extinguishment, did not turn over the scene, and departed before cause-and-origin was determined, triggering a Fourth Amendment suppression appeal. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-092` — flammable_liquid_storage_near_ignition (`PRIMARY`)
- **DON'T:** NEVER store kerosene or stove fuel in plastic containers on elevated boards adjacent to outdoor fireplaces where young children play.
- **WHEN:** When keeping domestic stove fuel near open outdoor fire structures at homes with unsupervised children.
- **WHY:** Storing a plastic kerosene container on a 6-foot board beside a 4-foot outdoor fireplace lets a child tip the container, soaking and igniting their clothing from the fireplace even with no matches nearby.
- **PROOF:** Mendiola v. Government of the Northern Mariana Islands (N. Mar. I. Aug. 11, 1980), Findings of Fact 2–4 (5-year-11-month-old child's clothes caught fire with tipped plastic kerosene container and no matches nearby). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-093` — rural_emergency_medical_dispatch (`PRIMARY`)
- **DON'T:** DO NOT rely on ad-hoc neighbor car rides and word-of-mouth searches inside local stores to locate clinicians during burn emergencies.
- **WHEN:** When operating remote or small-island emergency medical response without centralized clinician dispatch.
- **WHY:** When no direct clinic contact or dispatch exists, a caregiver must secure a neighbor's vehicle, ask bystanders where the medex was last seen, and search retail stores while burn trauma worsens.
- **PROOF:** Mendiola v. Government of the Northern Mariana Islands (N. Mar. I. Aug. 11, 1980), Finding of Fact 5 (neighbor Harry Cruz offered car and directed father to a store where the Tinian medex was found). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-094` — medical_evacuation_erisa_liability (`PRIMARY`)
- **DON'T:** NEVER assume ERISA preemption shields employers or global medical assistance contractors from malpractice liability during evacuations.
- **WHEN:** When an employer or emergency assistance vendor (such as International SOS) provides medical care under an ERISA plan.
- **WHY:** ERISA preempts only claims based on administrative benefit decisions or requiring ERISA plan interpretation; state-law medical malpractice claims against the employer and assistance contractor survive summary judgment.
- **PROOF:** Nga Bui v. American Telephone & Telegraph Co., Lucent Technologies, Inc., and International SOS Assistance, Inc., 310 F.3d 1143 (9th Cir. 2002) (reversing summary judgment on malpractice claims against Lucent and SOS). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-095` — hazmat_responder_hazard_disclosure (`PRIMARY`)
- **DON'T:** NEVER withhold chemical-hazard warnings from police or emergency liaisons on the assumption that the Fireman's Rule bars all claims.
- **WHEN:** When municipal police or emergency personnel supervise evacuations or act as cleanup liaisons at hazmat wrecks.
- **WHY:** While Santangelo v. State of New York bars claims for negligence in causing a train derailment, it does not preclude claims for negligently failing to warn on-scene responders of toxic methyl chloride hazards.
- **PROOF:** Guadagno v. Baltimore & Ohio Railroad (N.Y. App. Div. Nov. 15, 1989), citing Santangelo v. State of New York, 71 NY2d 393, and Benjamin v. Sodus Cold Stor. Co., 149 AD2d 937 (Town of Hamburg methyl chloride derailment). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-096` — hazmat_tank_car_stabilization_liability (`PRIMARY`)
- **DON'T:** DO NOT treat dropping a derailed hazmat tank car during post-evacuation stabilization as immunized by the firefighter's duty-of-care bar.
- **WHEN:** When remediation crews stabilize a derailed toxic tank car later in the day while a responder acts as site liaison.
- **WHY:** Dropping a derailed tank car and releasing methyl chloride is subsequent operational negligence distinct from causing the initial derailment, making the Fireman's Rule inapplicable as a legal defense.
- **PROOF:** Guadagno v. Baltimore & Ohio Railroad (N.Y. App. Div. Nov. 15, 1989) (holding Fireman's Rule inapplicable to hazard caused when derailed tank car fell to the ground during stabilization, releasing methyl chloride). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-097` — multi_phase_exposure_evidentiary_preclusion (`PRIMARY`)
- **DON'T:** DO NOT commingle Phase-1 evacuation and Phase-2 cleanup hazmat duties without phase-isolated exposure proof before litigation.
- **WHEN:** When a responder works both an initial chemical evacuation and a later stabilization release, and disputes sole second-phase injury.
- **WHY:** Refusing to stipulate that injury came solely from the later tank-car drop while fearing the defense will prove evacuation-phase exposure can trigger a court order barring both parties from proving evacuation exposure.
- **PROOF:** Guadagno v. Baltimore & Ohio Railroad (N.Y. App. Div. Nov. 15, 1989) (after plaintiff refused to stipulate only the tank-car drop caused injury, trial court precluded either party from submitting proof of evacuation-phase exposure). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-098` — statutory_responder_remedy_retroactivity (`PRIMARY`)
- **DON'T:** DO NOT rely on newly enacted statutory Fireman's Rule exceptions to cover responder injuries from disasters predating the legislation.
- **WHEN:** When litigating or reserving liability for emergency responder exposures that occurred prior to statutory reform.
- **WHY:** Even remedial statutes such as NY General Municipal Law § 205-e create a new cause of action and are non-retroactive absent clear legislative intent, leaving older responder claims uncovered.
- **PROOF:** Guadagno v. Baltimore & Ohio Railroad (N.Y. App. Div. Nov. 15, 1989), citing Matter of Deutsch v. Catherwood, 31 NY2d 487 (holding General Municipal Law § 205-e inapplicable to October 31, 1981 derailment). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-099` — high_rise_vertical_smoke_shaftways (`PRIMARY`)
- **DON'T:** NEVER assume a localized ground-floor utility fire will spare high-rise upper floors when the space contains vertical chute shafts.
- **WHEN:** When fire breaks out in a lobby utility room housing linen and wastepaper chute shaftways in a tall hotel.
- **WHY:** Even a minor, quickly extinguished utility-room fire with minimal structural damage vents light-to-medium smoke vertically through linen and wastepaper chute shaftways onto upper floors.
- **PROOF:** Taieb v. Hilton Hotels Corp. (N.Y. App. Term July 18, 1986) (lobby utility-room fire in linen and wastepaper chute shaftway caused light-to-medium smoke on upper floors up to the 38th floor with minimal building damage). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-100` — unverified_high_rise_self_evacuation (`PRIMARY`)
- **DON'T:** NEVER sprint nonstop and barefoot down dozens of high-rise stairs upon hearing sirens without checking building command or smoke severity.
- **WHEN:** When occupying high-rise upper floors (e.g., 38th floor) with distant non-obscuring corridor smoke (~180 ft) and no evacuation order.
- **WHY:** Self-initiated, unverified barefoot flight down 38 flights causes severe exertion trauma such as leg phlebitis even when firefighters confirm evacuation is unnecessary, and courts reverse flight-injury verdicts.
- **PROOF:** Taieb v. Hilton Hotels Corp. (N.Y. App. Term July 18, 1986) (reversing $150,000 and $20,000 jury awards where 38th-floor guests saw smoke 180 ft away, ran barefoot down 38 flights without checking management, and developed phlebitis). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-101` — high_rise_defend_in_place_liability (`PRIMARY`)
- **DON'T:** DO NOT order an unnecessary full high-rise evacuation over a localized fire out of fear that defending in place creates strict liability.
- **WHEN:** When a building fire is localized and extinguished without injuring occupants and firefighters confirm no evacuation.
- **WHY:** Hotelkeepers are not absolute insurers of guest safety; when fire command confirms evacuation is unnecessary and egress corridors remain passable, non-evacuation does not establish tort liability.
- **PROOF:** Taieb v. Hilton Hotels Corp. (N.Y. App. Term July 18, 1986) (dismissing complaint and reversing $170,000 jury verdict after fire department confirmed hotel's decision that evacuation was unnecessary and no other guests were injured). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-102` — pyrotechnic_crowd_ritual_burn_zone (`PRIMARY`)
- **DON'T:** NEVER enter or invite crowds into the embers of a newly toppled wooden effigy expecting event promoters to owe a tort duty for burn hazards.
- **WHEN:** When festival attendees approach the flames immediately after a 60-foot wooden sculpture topples to toss combustibles.
- **WHY:** Tripping near hot collapsed debris drops participants directly into active flames, and California's primary assumption of risk doctrine eliminates the promoter's duty of care even for repeat attendees.
- **PROOF:** Beninati v. Black Rock City, LLC, 175 Cal.App.4th 650 (Cal. Ct. App. 2009) (affirming summary judgment against three-time Burning Man attendee burned after tripping into remnants of 60-ft effigy while depositing mementos). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-103` — nuclear_emergency_planning_governance (`PRIMARY`)
- **DON'T:** NEVER attempt via municipal town-meeting vote to require voter pre-approval before local officials implement a state-approved nuclear emergency response plan.
- **WHEN:** When a state civil defense statute (such as NH RSA 107-B:1) mandates that the state agency initiate and carry out a nuclear emergency response plan in cooperation with affected local government units.
- **WHY:** Town-meeting articles barring selectmen or municipal departments from implementing or promoting state-approved evacuation plans exceed statutory town-meeting authority and are legally void, failing to block state-local emergency preparedness cooperation.
- **PROOF:** Vernet v. Town of Exeter (Supreme Court of New Hampshire, Dec. 30, 1986), affirming invalidation of 1983 and 1984 Exeter town meeting articles restricting selectmen from implementing a Seabrook NERP. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-104` — medical_evacuation_erisa_liability (`PRIMARY`)
- **DON'T:** DO NOT rely on ERISA preemption to insulate emergency medical assistance contractors or employers from state-law medical malpractice claims.
- **WHEN:** When an emergency assistance provider (such as International SOS) or employer renders or directs clinical medical care or evacuation decisions for an employee covered under an ERISA benefit plan.
- **WHY:** ERISA preempts only claims challenging administrative benefit decisions or requiring interpretation of the ERISA plan; claims asserting medical malpractice that do not require plan interpretation survive preemption and proceed on the merits.
- **PROOF:** Nga Bui v. American Telephone & Telegraph Co., 310 F.3d 1143 (9th Cir. Nov. 15, 2002), reversing summary judgment on medical malpractice claims against Lucent Technologies and International SOS Assistance, Inc. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-105` — nuclear_emergency_facility_siting (`PRIMARY`)
- **DON'T:** NEVER plan or request a regulatory exemption to locate a nuclear plant's Emergency Operations Facility (EOF) at corporate headquarters 125 air miles away.
- **WHEN:** When establishing off-site emergency response facilities for a commercial nuclear power plant regulated by the NRC under the Energy Reorganization Act of 1974 (42 U.S.C. § 5841).
- **WHY:** NRC regulations require a near-site EOF within prescribed distance limits to ensure public safety; siting the EOF 125 air miles away at corporate general offices far exceeds permitted distances and results in NRC denial of an exemption.
- **PROOF:** Duke Power Co. v. U.S. Nuclear Regulatory Commission, 770 F.2d 386 (4th Cir. June 24, 1985), recording the NRC's denial of Duke's exemption request to place Oconee Nuclear Plant's EOF at Charlotte corporate offices 125 air miles away. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-106` — disaster_staffing_recall_compliance (`PRIMARY`)
- **DON'T:** DO NOT miss a mandatory hurricane emergency activation recall on the assumption that permanent civil service status or claimed non-prejudice avoids suspension.
- **WHEN:** When fire department hurricane guidelines (such as NOFD Hurricane Guidelines Section 4) require designated fire suppression personnel to report for duty at a set recall time.
- **WHY:** Failing to report for an emergency storm recall breaches mandatory activation rules and establishes valid cause for formal civil service discipline and unpaid suspension (30 days in Bankston after appellate reduction from 90 days), defeating claims that a single absence did not impair efficiency.
- **PROOF:** Bankston v. Department of Fire, 26 So.3d 815 (La. Ct. App. Nov. 18, 2009), affirming discipline and a 30-day suspension (amended from 90 days) for an NOFD Fire Apparatus Operator who failed to report for the Aug. 31, 2008 Hurricane Gustav recall. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-107` — emtala_emergency_screening_liability (`PRIMARY`)
- **DON'T:** DO NOT assume that dismissal of an EMTALA stabilization claim defeats a parallel EMTALA medical screening claim or removes supplemental state tort claims from federal court.
- **WHEN:** When an emergency room treats a severe trauma arrival (such as a patient with multiple gunshot wounds) and faces concurrent 42 U.S.C. § 1395dd screening, stabilization, and state-law malpractice claims.
- **WHY:** EMTALA screening and stabilization duties are legally independent; even after a court dismisses the stabilization claim, factual disputes over the adequacy of ER screening defeat summary judgment on the screening claim and sustain federal supplemental jurisdiction over territorial/state tort claims.
- **PROOF:** Adams-Erazo v. Hospital San Gerardo (D.P.R. July 24, 2015), denying summary judgment on plaintiffs' EMTALA screening claim and retaining Puerto Rico Civil Code arts. 1802-1803 tort claims despite prior dismissal of the EMTALA stabilization claim (Docket No. 47). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-108` — fire_scene_demolition_arson_hold (`PRIMARY`)
- **DON'T:** DO NOT begin wrecking-ball or heavy structural demolition at a multi-building fire scene before federal arson investigators complete their on-site inspection.
- **WHEN:** Multi-structure urban commercial fire (here the Weisgerber, Beehive, and Beach buildings) where both demolition equipment and an FBI arson team are deployed.
- **WHY:** Mobilizing demolition equipment before investigative clearance forces an operational hold—in the March 4, 1994 Lewiston fire, Public Works summoned wrecking-ball operator A & R Construction to the scene but had to delay demolition until the FBI arson team inspected the site, and the ensuing emergency demolition actions triggered multi-defendant litigation against city officials, fire leadership, and the demolition contractor.
- **PROOF:** S. Griffin Construction, Inc. v. City of Lewiston, 16 P.3d 278, 135 Idaho 181 (Idaho Dec. 22, 2000) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-109` — maritime_medical_evacuation_coverage (`PRIMARY`)
- **DON'T:** NEVER rely on supplemental cruise travel-insurance policies to guarantee foreign medical evacuation beyond the nearest adequate hospital or low fixed dollar caps.
- **WHEN:** International cruise passengers carrying excess emergency assistance policies (such as "Love Boat Care" administered via AIAS) who require urgent medical care in a foreign port like Bombay, India.
- **WHY:** The policy capped emergency evacuation at $25,000 strictly "to the nearest hospital where appropriate medical treatment can be obtained," capped illness expenses at $10,000 and hospital admission advances at $1,000, and included a Description of Coverage caveat stating that "problems of distance, information and communications make it impossible" for the insurer or assistance provider to guarantee performance—preceding district-court summary judgment dismissal of the passenger's tort and contract claims.
- **PROOF:** Morris v. Princess Cruises, Inc., Ninth Circuit (Jan. 10, 2001) ("Love Boat Care" policy limits and Description of Coverage caveat) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-110` — er_triage_staffing_ergonomics (`PRIMARY`)
- **DON'T:** DO NOT reassign post-cervical-fusion emergency nurses to full-time ER triage as a sedentary accommodation when triage entails high-volume charting and wheelchair handling.
- **WHEN:** Hospital emergency department staffing where an RN with prior work-related neck injuries and two cervical fusions is transitioned to full-time triage duty.
- **WHY:** While ER triage avoids heavy floor-nursing lifting, completing paperwork for approximately 60 patients daily imposes intense repetitive writing loads—followed here by chronic right wrist and thumb pain and a fibromyalgia diagnosis—and the active triage environment still exposed the nurse to pushing a wheelchair, resulting in a subsequent September 16, 1998 injury.
- **PROOF:** Satilla Regional Medical Center v. Corbett, 562 S.E.2d 751, 254 Ga. App. 576 (Ga. Ct. App. Mar. 12, 2002) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-111` — radiological_fallout_evacuation_decontamination (`PRIMARY`)
- **DON'T:** NEVER delay Area evacuation or compromise worker decontamination procedures immediately following an underground nuclear test radioactive venting event.
- **WHEN:** Unplanned venting of radioactive fallout from an underground nuclear test affecting workers stationed in the nearby test area (Area 12).
- **WHY:** Botched post-venting evacuation from Area 12 and defective decontamination exposed workers to radioactive fallout contamination, leading the District Court of Nevada on June 8, 1982 to find the United States Government negligent in both its handling of the evacuation and its decontamination of the exposed workers.
- **PROOF:** Dorothy Roberts, et al. v. United States; Louise Nunamaker v. United States, 887 F.2d 899 (9th Cir. Oct. 18, 1989) (citing June 8, 1982 D. Nev. negligence finding) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-112` — radiological_tort_dose_causation (`PRIMARY`)
- **DON'T:** NEVER assume proof of government negligence in radiological evacuation and decontamination establishes FTCA wrongful-death liability without sufficient individual dose-causation proof.
- **WHEN:** Federal Tort Claims Act wrongful-death suits alleging cancer (leukemia four years post-exposure) from low measured fallout doses after an adjudicated negligent evacuation.
- **WHY:** Despite finding the Government negligent in Area 12 evacuation and worker decontamination, the district court entered judgment for the United States on January 20, 1983 because estimated maximum doses of 0.42 rem (Roberts) and 0.08 rem (Nunamaker) did not prove causation of their leukemias, and plaintiffs' subsequent 1984 motion to reopen the 1979 trial record for additional evidence was denied.
- **PROOF:** Dorothy Roberts, et al. v. United States; Louise Nunamaker v. United States, 887 F.2d 899 (9th Cir. Oct. 18, 1989) (0.42 rem and 0.08 rem causation ruling) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-113` — disaster_assistance_site_immunity (`PRIMARY`)
- **DON'T:** DO NOT expect premises-injury tort recovery against the State for injuries sustained at a state-designated post-hurricane disaster assistance application center.
- **WHEN:** Post-hurricane disaster relief operations (Hurricane Gustav aftermath) where state social services direct assistance applications at a designated third-party building and parking lot.
- **WHY:** Under the Louisiana Homeland Security and Emergency Assistance and Disaster Act (La. R.S. 29:735 A(1)), directing the public disaster-assistance application process in a designated former commercial building and parking lot constitutes immunized "emergency preparedness activities," requiring dismissal with prejudice of personal-injury claims against the State on an exception of no cause of action.
- **PROOF:** Lyons v. Terrebonne Parish Consolidated Government, 68 So.3d 1180 (La. Ct. App. June 10, 2011) (affirming dismissal with prejudice under La. R.S. 29:735 A(1)) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-114` — maritime_medevac_stretcher_liability (`PRIMARY`)
- **DON'T:** NEVER assume shipboard medical personnel wearing crew uniforms during a helicopter medical evacuation are legally treated as carrier employees rather than independent contractors.
- **WHEN:** Shipboard medical emergencies requiring infirmary care, stretcher immobilization by onboard nurses on physician orders, and medical helicopter evacuation to shore.
- **WHY:** Even when an onboard physician and two nurses wear crew uniforms while preparing an 84-year-old passenger with right-leg numbness on a stretcher for helicopter evacuation to the Dominican Republic, maritime passenger ticket contracts include "Relationship with Service Providers" terms (Clause 4(b)) classifying onboard medical personnel as independent contractors to block carrier vicarious liability.
- **PROOF:** Peterson v. Celebrity Cruises, Inc., 753 F. Supp. 2d 1245 (S.D. Fla. Nov. 30, 2010) (MS Celebrity Solstice Clause 4(b)) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-115` — evacuation_contract_pleading_completeness (`PRIMARY`)
- **DON'T:** DO NOT plead the absence of an independent-contractor disclaimer for medical evacuation staff by attaching only selected pages of a passenger ticket contract.
- **WHEN:** Opposing a Rule 12 motion to dismiss in a maritime medical-evacuation injury suit by alleging the cruise ticket contract omitted independent-contractor language.
- **WHY:** When the plaintiff attached only two pages of the cruise ticket contract to support his allegation that medical staff were not designated as independent contractors, the carrier countered on its motion to dismiss by submitting the complete contract containing Section 4(b) ("Relationship with Service Providers"), immediately defeating the selective-excerpt premise.
- **PROOF:** Peterson v. Celebrity Cruises, Inc., 753 F. Supp. 2d 1245 (S.D. Fla. Nov. 30, 2010) (D.E. 4-1 two-page attachment vs. full contract Clause 4(b)) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-116` — nuclear_evacuation_plan_procurement (`PRIMARY`)
- **DON'T:** DO NOT assume statutory language requiring state emergency planning "in cooperation with affected local units of government" grants towns pre-contract hearings or vendor-selection vetoes.
- **WHEN:** State civil defense agency contracting engineering firms to draft a 10-mile nuclear emergency evacuation plan funded via Public Utilities Commission cost assessments.
- **WHY:** The New Hampshire Supreme Court affirmed PUC cost assessments against Public Service Company of New Hampshire under RSA chapter 107-B even though the Civil Defense Agency contracted Costello, Lomasney, de Napoli, Inc. without holding prior public hearings and without involving affected town officials in selecting or hiring the engineering firm.
- **PROOF:** Appeal of Hollingworth (Supreme Court of New Hampshire, Dec. 10, 1982) (affirming PUC cost assessments under RSA 107-B:1, I) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-117` — nuclear_licensing_evacuation_dependency (`PRIMARY`)
- **DON'T:** NEVER treat offsite multi-jurisdictional evacuation planning within the 10-mile plume radius as deferrable post-licensing work for a nuclear power plant.
- **WHEN:** Construction and federal licensing of a commercial nuclear station whose 10-mile emergency planning zone spans multiple municipalities and state borders (15 NH and 7 MA towns).
- **WHY:** Federal Nuclear Regulatory Commission rules make an approved emergency evacuation plan for all communities within the 10-mile radius a strict prerequisite to issuing an operating license, triggering statutory civil-defense planning contracts and utility cost assessments during construction before plant operation can begin.
- **PROOF:** Appeal of Hollingworth (Supreme Court of New Hampshire, Dec. 10, 1982) (Seabrook Station 10-mile radius NRC licensing prerequisite) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-118` — transit_vertical_egress_overload (`PRIMARY`)
- **DON'T:** NEVER shut down the sole remaining functioning escalator in a deep transit station to use it as a stationary "walker" stairway during peak rush-hour heat.
- **WHEN:** When parallel escalators are out of service for safety violations or repairs, leaving one functioning steep unit (~107-foot vertical rise) and a single limited-capacity elevator during >90°F rush-hour egress.
- **WHY:** Converting the last operating steep escalator into a stationary stairway forces exiting rush-hour crowds—once the sole limited-capacity elevator saturates—to climb ~107 vertical feet in >90°F heat, inducing acute exertional and cardiac overload that can cause fatal heart attacks during routine station egress.
- **PROOF:** Smith v. Washington Metropolitan Area Transit Authority, 133 F. Supp. 2d 395 (D. Md. 2001): passenger Richard Smith suffered a fatal heart attack climbing a 107-foot stationary escalator ("walker") at Bethesda Metro Station in >90°F heat while the other two escalators were out of service and only one limited-capacity elevator operated. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-119` — multi_story_fire_entrapment_liability (`PRIMARY`)
- **DON'T:** DO NOT assume an undetermined fire ignition cause shields multi-story facility operators from criminal homicide or reckless endangerment liability when upper-floor workers die trapped.
- **WHEN:** When operating a multi-story warehouse or industrial building where ground-floor personnel can escape a fire while upper-floor workers face entrapment.
- **WHY:** Under Penal Law §§ 125.15, 125.10, and 15.05, criminal recklessness and negligence hinge on whether operators consciously disregarded or failed to perceive a substantial, unjustifiable risk of fatal entrapment—not on proving how ignition started—so an undetermined fire cause does not defeat felony homicide indictments.
- **PROOF:** People v. Deitsch (opinion by Brown, J.): six-story warehouse fire at Deitsch Textile Corporation (510 Waverly Avenue, Brooklyn) killed trapped sixth-floor worker Nathaniel Logan; appellate court reversed dismissal of manslaughter, criminally negligent homicide, and reckless endangerment counts despite no fire cause ever being determined. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-120` — transit_distress_signal_latency (`PRIMARY`)
- **DON'T:** NEVER rely solely on an unconfirmed stop-request pull-cord buzzer as the primary occupant distress alert inside a moving, crowded transit vehicle.
- **WHEN:** When passengers in the rear cabin of an operating transit bus face an active assault or robbery and attempt to halt the vehicle using standard stop-request pull cords.
- **WHY:** If the stop-cord buzzer malfunctions or goes unheard amid cabin commotion, the driver receives no emergency stop cue and keeps driving block after block during an active physical attack, delaying intervention until passengers resort to audible screaming.
- **PROOF:** Carter v. New Orleans Public Service, Inc., 335 So. 2d 105 (La. Ct. App. 1976): passenger Mary Lynn Carter pulled the bus stop cord twice during an onboard youth attack without hearing a buzzer, and the bus continued 4–5 blocks until she screamed. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-121` — transit_aisle_intervention_blockage (`PRIMARY`)
- **DON'T:** DO NOT assume a transit operator can reach rear-cabin emergencies through the center interior aisle when a vehicle is loaded with standing passengers.
- **WHEN:** When a transit bus carries dense boarding crowds along its center aisle and an emergency or assault occurs near the rear exit bench.
- **WHY:** Congested passengers physically block forward-to-rear movement inside the narrow aisle, forcing the operator to stop, exit through the front cab door, walk outside along the street, and re-enter via the rear exit door, adding tactical response delay.
- **PROOF:** Carter v. New Orleans Public Service, Inc., 335 So. 2d 105 (La. Ct. App. 1976): after stopping the bus, the NOPSI driver could not reach the assaulted passengers through the crowded aisle and had to exit the front door and enter through the rear exit door. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-122` — assembly_exit_locking_hardware (`PRIMARY`)
- **DON'T:** NEVER install or retain any locking device other than compliant panic bars on exit doors serving public assembly rooms such as lounges or restaurants.
- **WHEN:** When operating a Class VI public assembly facility (such as a cocktail lounge or restaurant) governed by State Fire Marshal life-safety regulations.
- **WHY:** Conventional locks, deadbolts, or latches require deliberate fine-motor manipulation that fails under smoke, darkness, and crowd surge pressing against the door leaf, trapping fleeing occupants and triggering criminal fire-code prosecution.
- **PROOF:** People v. Koushiafes (opinion by Justice Underwood): State Fire Marshal repair order item 2 for Southwind Motel cocktail lounge and kitchen mandated panic bars on all exit doors with "no other type locking device" permitted. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-123` — egress_stairwell_combustible_storage (`PRIMARY`)
- **DON'T:** NEVER store materials, supplies, or equipment on basement stairways inside commercial hospitality or food-service buildings.
- **WHEN:** When managing multi-level commercial properties (motels, kitchens, cocktail lounges) where basement stairs connect utility basements to occupied floors.
- **WHY:** Stairway storage constricts vertical passage width, creates severe trip hazards during smoky evacuations, and adds combustible fuel directly inside the vertical shaft linking basement fire hazards to upper guest and assembly levels.
- **PROOF:** People v. Koushiafes (opinion by Justice Underwood): State Fire Marshal repair order item 3 mandated removing storage on the basement stairway at the Southwind Motel. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-124` — commercial_kitchen_grease_accumulation (`PRIMARY`)
- **DON'T:** DO NOT allow grease to accumulate on kitchen range hoods, exhaust ducts, and filters in commercial kitchens adjoining public assembly areas.
- **WHEN:** When operating a commercial cooking range inside a restaurant, motel, or lounge building subject to fire-prevention inspections.
- **WHY:** Grease deposits coating range hoods, filters, and exhaust ducts ignite from routine cooking flare-ups and propagate intense, concealed fires through ventilation ductwork into structural cavities above occupied rooms.
- **PROOF:** People v. Koushiafes (opinion by Justice Underwood): State Fire Marshal repair order item 4 mandated cleaning the grease-coated hood, ducts, and filters on the Southwind Motel kitchen range. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-125` — kitchen_fire_separation_doors (`PRIMARY`)
- **DON'T:** NEVER fit interior doorways between commercial kitchens and adjacent occupied spaces with unrated, non-self-closing doors or plain non-wired glass.
- **WHEN:** When an interior doorway separates a high-hazard commercial kitchen from a public dining room, cocktail lounge, or motel corridor.
- **WHY:** Doors lacking fire-rated cores, self-closing hardware, inward kitchen swing, and wired glass fail to compartmentalize a kitchen fire, allowing heat, flame, and smoke to spill into occupied assembly zones and shattering ordinary glass under thermal shock.
- **PROOF:** People v. Koushiafes (opinion by Justice Underwood): State Fire Marshal order item 5 required Southwind Motel kitchen-to-interior doors to be Class B labeled or solid wood core, open into the kitchen, be self-closing, and use clear wired glass viewing panels. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-126` — fire_abatement_notice_delivery (`PRIMARY`)
- **DON'T:** DO NOT rely solely on postal mail to serve mandatory fire-abatement repair orders on facility managers after a life-safety inspection.
- **WHEN:** When a Fire Marshal issues binding structural or egress corrections (such as occupancy limits, panic bars, or grease-duct cleaning) following an on-site inspection.
- **WHY:** Returned or undelivered mail leaves critical life-safety hazards active while delaying enforceable compliance deadlines and prosecution until authorities execute in-person service on the responsible manager.
- **PROOF:** People v. Koushiafes (opinion by Justice Underwood): mailed copy of the Sept. 19, 1967 State Fire Marshal order to the Southwind Motel manager was returned undelivered, requiring personal service on Nov. 7, 1967. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-127` — crowd_control_vehicle_extraction (`PRIMARY`)
- **DON'T:** NEVER divert attention to clear a bystander off the hood of a vehicle surrounded by a dense crowd without physically controlling the driver and steering direction.
- **WHEN:** When crowd-control officers extract a moving or stalled vehicle from the middle of thousands of marching pedestrians onto a cleared side lane.
- **WHY:** Leaving an unrestrained driver free to accelerate while officers escort a pedestrian toward the opposite side lets the driver steer into the dense crowd rather than the cleared exit lane, triggering crowd pushback that forces responders directly into the vehicle's wheel path.
- **PROOF:** People v. King, 267 Cal. App. 2d 814 (Cal. Ct. App. 1968): at the June 23, 1967 Century City demonstration, while Officer Petrasich walked a demonstrator off the hood toward the west, the pickup driver steered westbound into the crowd instead of the cleared east lane, knocking Petrasich back under the wheel. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-128` — assembly_center_door_standing_space (`PRIMARY`)
- **DON'T:** NEVER allow patrons to stand behind rear seating rows in an auditorium served by only a single center entrance door.
- **WHEN:** When an assembly hall or theatre main floor lacks dedicated doors opposite each side aisle, forcing occupants entering the sole center door to cross behind seat rows.
- **WHY:** Because occupants must traverse the space behind the seats to access side aisles, that zone functions legally and physically as an egress passageway; packing standing patrons there blocks lateral evacuation flow toward the aisles during an emergency.
- **PROOF:** Waldo v. Seelig (Dewey Theatre, East 14th Street, Greater New York Charter § 762; opinion by Page, J.): distinguishing Sturgis v. Grau, rear-of-seat floor space behind a single center entrance was held a prohibited passageway because patrons had to traverse it to reach side aisles. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-129` — balcony_cross_aisle_obstruction (`PRIMARY`)
- **DON'T:** DO NOT exempt upper-tier gallery cross-aisles behind seats from anti-standing egress rules on the theory that patrons can detour down and up main-floor stairs.
- **WHEN:** When managing elevated theatre balconies or multi-tier assembly galleries where a rear cross-aisle is the only horizontal link between opposite sides of the tier.
- **WHY:** Assuming evacuees can descend one staircase, cross the ground floor, and ascend another ignores horizontal egress flow and staircase choke points; obstructing the gallery rear passageway and aisles traps balcony patrons on that level.
- **PROOF:** Waldo v. Seelig (Dewey Theatre, Greater New York Charter § 762; opinion by Page, J.): court rejected the manager's argument that the ability to cross via stairs to the main floor and back up exempted the gallery's rear cross-aisle from passageway obstruction penalties. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-130` — venue_egress_strict_liability (`PRIMARY`)
- **DON'T:** NEVER condition venue aisle-clearance enforcement or operator liability on the manager's physical presence or prior warning from an on-site fireman.
- **WHEN:** When enforcing fire-code prohibitions against standing patrons in aisles and passageways during live public performances.
- **WHY:** Requiring prior inspector notice or proving the manager's personal attendance creates an enforcement vacuum while dynamic crowd overflow blocks egress routes; strict statutory accountability attaches to venue management whenever aisles or passageways are obstructed.
- **PROOF:** Waldo v. Seelig (Dewey Theatre, Greater New York Charter §§ 762, 773, 731; opinion by Page, J.): court rejected manager's defense that he was not shown to be present in the theatre or given prior notice of standing patrons by the fireman. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-131` — multifamily_fire_alerting (`PRIMARY`)
- **DON'T:** NEVER rely on ad-hoc occupant firefighting and manual shouts or whistles instead of immediate occupant alerting during a multifamily apartment fire.
- **WHEN:** When an appliance or interior unit fire starts in a multi-story apartment building sharing common passageways and interior stairs.
- **WHY:** Informal neighbor containment attempts delay evacuation warnings while flames breach the origin unit, travel through the common passageway, and climb open stairs into upper corridors, trapping sleeping third-floor residents until only window jumps remain.
- **PROOF:** Collingwood v. General Electric Real Estate Equities, Inc., 376 S.E.2d 425, 324 N.C. 63 (N.C. 1989): neighbor containment of an electric-blanket fire failed, spreading flames up stairs into the third-floor passageway while the resident woke only to shouts and a whistle. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-132` — compartment_egress_assessment (`PRIMARY`)
- **DON'T:** DO NOT open an upper-floor apartment exit door into a shared common passageway after seeing fire reflection outside without assessing corridor heat and smoke.
- **WHEN:** When an upper-floor multifamily resident is alerted to a fire originating on a lower floor across a shared hallway and stairwell.
- **WHY:** Lower-floor apartment fires spread out into common passageways and ascend interior stairs directly to upper-level corridors outside unit doors; opening the exit door breaches unit compartmentalization and cuts off interior egress, forcing severe-injury window jumps.
- **PROOF:** Collingwood v. General Electric Real Estate Equities, Inc., 376 S.E.2d 425, 324 N.C. 63 (N.C. 1989): third-floor resident saw fire reflection from her window, ran to open her corridor door into flames spreading up the stairs, and suffered serious injuries jumping from her window. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-133` — fire_code_preemption (`PRIMARY`)
- **DON'T:** NEVER adopt or enforce city or county building standards for fire and panic safety that are more stringent than California State Fire Marshal standards.
- **WHEN:** When a California city or county drafts or amends local building standards for fire and panic safety under State Housing Law §§ 17922, 17958.5, and 17958.7.
- **WHY:** California statutory preemption reserves statewide uniformity for fire and panic safety building standards; local ordinances imposing stricter construction rules exceed municipal authority under §§ 17922, 17958.5, and 17958.7 and are legally unenforceable.
- **PROOF:** California Attorney General Opinion No. 88-904 (Sept. 14, 1989), advising State Fire Marshal James F. McMullen that cities and counties may not adopt fire and panic safety building standards stricter than State Fire Marshal standards. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-134` — fire_district_rulemaking (`PRIMARY`)
- **DON'T:** DO NOT promulgate fire protection district prevention codes or regulations setting building standards for fire and panic safety stricter than the State Building Standards Code.
- **WHEN:** When a special fire protection district attempts to tighten building-level fire or panic safety standards through a local fire prevention code.
- **WHY:** Even dedicated fire protection districts lack authority to supersede the State Building Standards Code with stricter building standards for fire and panic safety, invalidating district-level code mandates during enforcement or permitting.
- **PROOF:** California Attorney General Opinion No. 88-904 (Sept. 14, 1989), concluding that a fire protection district may not adopt a fire prevention code or regulations with fire and panic safety building standards stricter than the State Building Standards Code. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-135` — high_rise_evacuation (`PRIMARY`)
- **DON'T:** NEVER initiate an unverified high-rise stairwell evacuation from upper floors solely upon hearing sirens and seeing fire engines outside when corridor smoke is distant and non-obscuring.
- **WHEN:** When high-rise occupants on upper floors detect exterior fire apparatus and light-to-medium non-obscuring smoke ~180 feet down a corridor without checking with building management.
- **WHY:** Sprinting down dozens of stairwell flights during a localized, fire-department-contained incident where defend-in-place is confirmed exposes occupants to severe exertion and vascular injuries such as phlebitis while remaining in place would cause zero harm.
- **PROOF:** Taieb v. Hilton Hotels Corp. (N.Y. App. Term, reversing Apr. 4, 1985 judgment): 38th-floor guests evacuated without checking with management despite non-obscuring smoke 180 feet away; fire department confirmed evacuation was unnecessary and no other guests were injured. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-136` — stairwell_egress_footwear (`PRIMARY`)
- **DON'T:** DO NOT remove or urge evacuees to discard footwear during multi-story high-rise stairwell descents in an effort to run down faster.
- **WHEN:** When occupants are descending dozens of high-rise stairwell flights during a perceived fire emergency.
- **WHY:** Running unshod down prolonged concrete or metal stairwells—such as a nonstop 38-flight descent—eliminates shock absorption and foot protection, directly precipitating lower-extremity vascular injuries like phlebitis without any safety benefit.
- **PROOF:** Taieb v. Hilton Hotels Corp. (N.Y. App. Term, reversing Apr. 4, 1985 judgment): Mrs. Taieb ran down 38 flights without stopping and wore no shoes for most of the descent at her husband's urging to run faster, developing left-leg phlebitis. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-137` — vertical_shaft_smoke_spread (`PRIMARY`)
- **DON'T:** NEVER assume a localized lobby utility-room fire will keep smoke confined below when the room houses vertical linen and wastepaper chute shaftways.
- **WHEN:** When a minor fire ignites inside a high-rise hotel or multi-story building utility room containing linen or wastepaper chute shafts.
- **WHY:** Vertical chute shaftways act as chimneys that distribute light-to-medium smoke across upper floors—reaching as high as the 38th floor—causing upper-floor occupants who see sirens and corridor smoke to self-evacuate in panic even when the fire causes minimal damage.
- **PROOF:** Taieb v. Hilton Hotels Corp. (N.Y. App. Term, reversing Apr. 4, 1985 judgment): a localized fire in a lobby utility room housing linen and wastepaper chute shaftways produced light-to-medium smoke across most upper floors up to the 38th floor. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-138` — defend_in_place_liability (`PRIMARY`)
- **DON'T:** DO NOT adjudicate or model high-rise premises operators as absolute insurers against self-evacuation injuries when defend-in-place is confirmed by responding firefighters.
- **WHEN:** When a hotelkeeper or premises operator promptly summons the fire department, contains a localized fire, and reasonably withholds a full-building evacuation order.
- **WHY:** Premises operators owe reasonable care under all the circumstances rather than strict insurer liability; where firefighters confirm evacuation is unnecessary and the fire is contained with minimal damage, panic-flight injuries during unverified self-evacuation do not establish negligence.
- **PROOF:** Taieb v. Hilton Hotels Corp. (N.Y. App. Term, reversing Apr. 4, 1985 judgment): appellate court reversed a $170,000 combined jury verdict and dismissed the complaint, holding a hotelkeeper is not an absolute insurer of guest safety. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-139` — event_access_control (`PRIMARY`)
- **DON'T:** NEVER combine area-wide public flyer promotion, alcohol service, and inconsistent door screening at a late-night public facility event.
- **WHEN:** When hosting a late-night social gathering (e.g., 10:00 p.m. to 1:00 a.m.) at a public community or youth facility with a DJ and alcohol.
- **WHY:** Public flyers draw 100–200 unvetted attendees beyond personal invitees while selective non-collection of cover charges bypasses entry control, allowing armed individuals and alcohol-fueled conflict to accumulate inside until an altercation triggers mass panic.
- **PROOF:** State v. Turner, 32 So. 3d 277 (La. App. 2d Cir. 2010): a Teen Center birthday party advertised via area flyers with alcohol, a DJ, and inconsistently collected $3 cover drew 100–200 people and ended in a 1:00 a.m. fight and mass shooting. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-140` — mass_egress_security (`PRIMARY`)
- **DON'T:** DO NOT disperse an altercation-agitated crowd of 100–200 people into an unguarded exterior exit zone at 1:00 a.m. without armed-threat standoff or exit screening.
- **WHEN:** When a physical fight abruptly terminates a large late-night gathering at a public venue and attendees begin flooding out simultaneously.
- **WHY:** Abruptly emptying a densely packed crowd into an unbuffered exterior dispersal area concentrates fleeing guests into a slow, high-density target zone where multiple shooters can fire indiscriminately into the exiting crowd.
- **PROOF:** State v. Turner, 32 So. 3d 277 (La. App. 2d Cir. 2010): as the 100–200 person party dispersed following a 1:00 a.m. fight, multiple shooters fired into the crowd of exiting guests, inflicting ten gunshot wounds across four victims. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-141` — tiered_crowd_egress (`PRIMARY`)
- **DON'T:** NEVER rely on verbal phased-departure announcements alone to sequence multi-tier venue egress onto a shared stairway landing without physical holding marshals.
- **WHEN:** When evacuating or dismissing a large seated assembly split between a main floor and an upper balcony that converge onto a common exit stairway.
- **WHY:** Even when main-floor rows file out in order, an unrestrained surge from the balcony overrides verbal instructions and merges laterally at the landing, pushing pedestrians forward so they cannot see the top stair edge and fall down the stairway.
- **PROOF:** Hill v. Metropolitan African Methodist Episcopal Church, 779 A.2d 906 (D.C. 2001): despite a clerical announcement directing main sanctuary exit before the balcony, a crowd rush—perhaps from the balcony—pushed plaintiff blindly down the landing stairs. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-142` — crowd_control_litigation (`PRIMARY`)
- **DON'T:** DO NOT prosecute or evaluate crowd-control negligence claims arising from venue egress rushes on lay intuition without designating a qualified crowd-control expert.
- **WHEN:** When pursuing or defending civil liability claims for stairway crush or pushing injuries during organized public-assembly egress.
- **WHY:** Courts treat crowd-control standards of care for large multi-tier venue departures as beyond lay jury common knowledge; failing to designate an expert witness on crowd-control standards mandates summary judgment dismissal as a matter of law.
- **PROOF:** Hill v. Metropolitan African Methodist Episcopal Church, 779 A.2d 906 (D.C. 2001): D.C. Court of Appeals affirmed summary judgment for both the Church and the NAACP solely because appellant failed to designate any expert on the standard of care for crowd control. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-143` — felony_pursuit_containment (`PRIMARY`)
- **DON'T:** NEVER approach a stopped felony-pursuit vehicle on foot while occupants refuse exit commands and the vehicle remains operational and un-disabled.
- **WHEN:** When a fleeing vehicle that engaged in >100 mph evasive maneuvers or is confirmed stolen stops on a highway and its occupants refuse to exit.
- **WHY:** An armed officer walking up on foot gives the driver immediate kinetic leverage to restart or accelerate the vehicle directly into the officer, running them over, disabling first-line containment, and triggering wrong-way escape and lethal-force escalation.
- **PROOF:** Smith v. State, Department of Public Safety (La. App., adopting trial court opinion): after stopping a >100 mph stolen car on I-20 whose occupants refused to exit, Trooper Odom approached with pistol drawn and was run over and thrown over the hood and roof. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-144` — highway_roadblock_tactics (`PRIMARY`)
- **DON'T:** DO NOT deploy a highway pursuit blockade solely across main travel lanes while leaving paved or traversable highway shoulders open and unblocked.
- **WHEN:** When intercepting a high-speed fleeing vehicle—especially one driving wrong-way on a divided interstate—downstream of an active pursuit.
- **WHY:** A partial roadblock confined to travel lanes is defeated immediately at minimal slowdown because the fleeing driver simply steers around the blocking patrol unit onto the open shoulder, preserving wrong-way momentum toward oncoming units and civilian traffic.
- **PROOF:** Smith v. State, Department of Public Safety (La. App., adopting trial court opinion): Trooper Norris attempted to block I-20 east of the scene after the fleeing stolen car drove east in the westbound lane, but the car went right around him on the shoulder. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-146` — smoke_fuel_and_explosion_hazard (`PRIMARY`)
- **DON'T:** DO NOT treat structure-fire smoke as inert exhaust or as the target itself; treat incomplete combustion particles as ignitable fuel.
- **WHEN:** Advancing hose lines or operating inside a smoke-filled structure where the seat of the fire is not yet visible.
- **WHY:** Incomplete combustion leaves unburned fuel particles and gases suspended in dark smoke; at the right concentration, an ignition source lights the overhead smoke directly, causing a violent smoke explosion around crews who mistook smoke for harmless byproduct.
- **PROOF:** Matt Hinkle (Ms firet, 'The Art of Reading Smoke') demonstrates with a blown-out candle that lighting the rising smoke trail flashes back to reignite the wick, proving smoke contains unburned fuel capable of causing a smoke explosion. ([source](https://www.youtube.com/watch?v=cLBtRwJ93aQ))

### `CRISIS-148` — ventilation_limited_quiet_building_trap (`PRIMARY`)
- **DON'T:** NEVER assume a sealed building with minimal smoke, no visible window flames, and no audible roar contains a small or dying fire.
- **WHEN:** Arriving at a tightly sealed, well-insulated, or renovated structure where an interior fire has burned undetected and depleted oxygen.
- **WHY:** In an airtight compartment, flames shrink or vanish as oxygen runs out while furnishings continue pyrolyzing into >10% unburned fuel gas; the building can stop pushing smoke almost completely while holding an explosive heat-and-fuel load waiting for air.
- **PROOF:** The Fire Code ('How Flashover and Backdraft Actually Work') cites the March 28, 1994 Lower Manhattan (62 West/Watt Street) apartment fire, which showed only chimney sparks and light smoke for over an hour before erupting when forced. ([source](https://www.youtube.com/watch?v=z2SsPucJ4D4))

### `CRISIS-149` — flashover_vs_backdraft_regime_diagnosis (`PRIMARY`)
- **DON'T:** NEVER apply flashover ventilation assumptions to a quiet, oxygen-starved compartment; determine whether the room is missing heat or missing air.
- **WHEN:** Evaluating tactical ventilation and entry options on a compartment fire before forcing doors or breaking windows.
- **WHY:** Flashover and backdraft are physical opposites: flashover already has fuel and air and waits for heat, whereas backdraft already has fuel and heat and waits solely for air—so ventilating a backdraft-primed room supplies the exact missing piece for a blast.
- **PROOF:** The Fire Code ('How Flashover and Backdraft Actually Work') contrasts US compartment burn physics and the 1994 Lower Manhattan fire to show flashover waits on heat while backdraft waits exclusively on air. ([source](https://www.youtube.com/watch?v=z2SsPucJ4D4))

### `CRISIS-150` — backdraft_door_control_and_pre_cooling (`PRIMARY`)
- **DON'T:** DO NOT force open the door to a ventilation-limited fire before assigning door control and staging a charged hose line to cool the hot smoke.
- **WHEN:** Preparing to enter an air-starved apartment or structure fire where prolonged smoldering, soot-stained glass, or energy-efficient sealing is present.
- **WHY:** Opening an uncontrolled door lets cold air rush along the floor while superheated fuel gas pours out above; failing to inject water into the hot smoke before oxygen arrives lets the mixing layer ignite, magnifying fire output ~10x outside the unit.
- **PROOF:** The Fire Code ('How Flashover and Backdraft Actually Work') details federal computer modeling of the 1994 Watt Street fire showing the opened-door stairway fire burned ~10x stronger than inside the sealed apartment, driving coordinated door control and water-first cooling. ([source](https://www.youtube.com/watch?v=z2SsPucJ4D4))

### `CRISIS-151` — delayed_backdraft_gravity_current_trap (`PRIMARY`)
- **DON'T:** NEVER treat a breached compartment as safe just because no explosion occurs in the first 10 to 50 seconds after opening the door.
- **WHEN:** Standing in or advancing through a newly opened doorway into a dark, smoke-charged, oxygen-starved room when nothing immediately ignites.
- **WHY:** Cold incoming air travels across the floor as a dense gravity current beneath hot smoke, mixing at the boundary; in real-furniture tests, that air river can take most of a minute to reach an ignition source hot enough to detonate a delayed backdraft.
- **PROOF:** The Fire Code ('How Flashover and Backdraft Actually Work') cites Berkeley's 28 backdraft chamber tests (4x8 ft) and full-furniture lab burns where delayed ignition took from a few seconds up to most of a minute after door opening. ([source](https://www.youtube.com/watch?v=z2SsPucJ4D4))

### `CRISIS-152` — stairwell_flow_path_above_sealed_fire (`PRIMARY`)
- **DON'T:** NEVER place search crews in upper stairwells above a sealed fire unit while forcing the fire door below without water and door control.
- **WHEN:** Performing primary search on upper floors of a multi-story building with tightly sealed doors and energy-efficient windows.
- **WHY:** Forcing the sealed apartment door admits floor-level air and vents superheated unburned fuel gases into the stairwell exhaust path; ignition turns the stairway into a sustained blowtorch (~6.5 minutes at ~10x apartment intensity) over ascending crews.
- **PROOF:** The Fire Code ('How Flashover and Backdraft Actually Work') documents the March 28, 1994 Watt Street postmortem in which forcing a sealed steel apartment door drove flame up the stairwell for ~6.5 minutes, killing Captain John Drennan, Firefighter James Young, and Firefighter Christopher Seidenberg. ([source](https://www.youtube.com/watch?v=z2SsPucJ4D4))

### `CRISIS-153` — dry_ventilation_survivability_clock (`PRIMARY`)
- **DON'T:** DO NOT open or ventilate an air-starved house fire without putting water on it, assuming full PPE buys more than ~100 to ~200 seconds.
- **WHEN:** Opening exterior doors or windows on a ventilation-limited one-story or two-story residential fire prior to charged hose-line application.
- **WHY:** Admitting oxygen without simultaneous water cooling rapidly accelerates combustion; full-scale house tests prove conditions exceed even full protective gear survivability in ~100 seconds (one-story) or ~200 seconds (two-story), with flashover often <10 seconds away afterward.
- **PROOF:** The Fire Code ('How Flashover and Backdraft Actually Work') reports full-size house fire tests where opening air-starved fires without water left ~100 seconds in 1-story and ~200 seconds in 2-story homes before untenable conditions and <10-second flashover. ([source](https://www.youtube.com/watch?v=z2SsPucJ4D4))

### `CRISIS-154` — modern_synthetic_flashover_timeline (`PRIMARY`)
- **DON'T:** NEVER judge interior search or attack windows on legacy ~30-minute flashover timelines when modern rooms contain synthetic foam and fabric furnishings.
- **WHEN:** Sizing up arrival elapsed time and interior tenability margins for a ventilated residential room-and-contents fire.
- **WHY:** Modern synthetic foam and fabrics pyrolyze and stack superheated fuel layers dramatically faster than natural wood and cotton, collapsing time to ~1,800°F flashover from ~30 minutes to under 5 minutes and trapping crews who expect a slow buildup.
- **PROOF:** The Fire Code ('How Flashover and Backdraft Actually Work') cites 2020 US 12x12x8 ft living-room burns where synthetic-furniture rooms flashed over in 3:20 to 4:50 versus 29:30+ minutes for identical cotton-and-solid-wood rooms. ([source](https://www.youtube.com/watch?v=z2SsPucJ4D4))

### `CRISIS-155` — rollover_and_floor_radiant_flux_abort (`PRIMARY`)
- **DON'T:** NEVER stay inside or advance uncooled once the smoke layer drops, floor-level items begin smoking, and rollover flames snake overhead.
- **WHEN:** Working inside a ventilated compartment fire where ceiling smoke nears ~1,100°F, floor radiant heat spikes, and thin flame tongues appear above.
- **WHY:** Once overhead smoke radiates ~20x sunny-day heat flux downward, carpets and tables begin off-gassing simultaneously and rollover sheets across the ceiling ~1 foot above helmets—signaling total ~1,800°F full-room flashover is only seconds away.
- **PROOF:** The Fire Code ('How Flashover and Backdraft Actually Work') pairs US 12x12x8 ft flashover measurements (~1,100°F ceiling gas, ~20x sun floor flux, 1,800°F flashover) with 1980s Swedish shipping-container training showing rollover 1 ft above helmets seconds before flashover. ([source](https://www.youtube.com/watch?v=z2SsPucJ4D4))

### `CRISIS-156` — clear_lower_layer_illusion_overhead_fuel (`PRIMARY`)
- **DON'T:** DO NOT gauge room safety by clear air near the floor or a small localized flame on one item while thick dark smoke banks overhead.
- **WHEN:** Looking through a doorway into an incipient-appearing room fire where flames sit on a single piece of furniture under a dark ceiling layer.
- **WHY:** Hot unburned pyrolysis gases stack from the ceiling downward like an inverted bathtub, keeping lower air deceptively clear while concentrating the lethal fuel load overhead until downward thermal radiation ignites every surface in the room at once.
- **PROOF:** The Fire Code ('How Flashover and Backdraft Actually Work') demonstrates in 12x12x8 ft room burns that even when flames appear confined to one sofa cushion with clear air below, the overhead smoke layer holds the primary unburned fuel and radiant heat driving flashover. ([source](https://www.youtube.com/watch?v=z2SsPucJ4D4))

### `CRISIS-001` — crowd_crush_dynamics (`ENCYC`)
- **DON'T:** NEVER allow crowd density to reach 8–10 people per square meter without immediate inflow stoppage and pressure relief
- **WHEN:** High-density standing crowds (sporting, concert, religious, or festival spaces) transitioning past ~5 people/m² toward 8–10 people/m²
- **WHY:** At 8–10 people/m², individuals lose voluntary control and are swept by crowd waves; progressive collapse drops victims underfoot to be crushed by fallen bodies, and higher pressure causes upright compressive asphyxiation.
- **PROOF:** Crowd collapse and compressive asphyxiation mechanics (5 people/m² manageable threshold vs. 8–10 people/m² critical collapse regime). ([source](https://en.wikipedia.org/wiki/Crowd_collapses_and_crushes))

### `CRISIS-002` — crowd_crush_dynamics (`ENCYC`)
- **DON'T:** NEVER evaluate crowd crush risk by total headcount (crowd size) instead of localized spatial density (people/m²)
- **WHEN:** Planning or monitoring mass gatherings where bottlenecks, gates, or front-of-stage zones concentrate attendees
- **WHY:** A safe aggregate headcount masks lethal local packing (>8 people/m²) inside pinch points, delaying intervention until progressive collapse begins.
- **PROOF:** Crowd crush physics: local density, not aggregate event attendance, governs onset of involuntary motion and asphyxiation. ([source](https://en.wikipedia.org/wiki/Crowd_collapses_and_crushes))

### `CRISIS-003` — disaster_medicine (`ENCYC`)
- **DON'T:** DO NOT free or decompress a crush-trapped casualty from fallen masonry without mandatory on-site physiological preparation.
- **WHEN:** Structural collapse or earthquake rescues where skeletal muscle has been trapped under fallen or moving masonry.
- **WHY:** Releasing crushed skeletal muscle without prior physiological stabilization (and on-site physician attention, or field amputation in drastic cases) precipitates systemic traumatic rhabdomyolysis, major shock, and acute kidney failure.
- **PROOF:** Crush syndrome / Bywaters' syndrome ("smiling death" — traumatic rhabdomyolysis causing major shock and kidney failure after skeletal muscle compression in earthquakes/fallen masonry). ([source](https://en.wikipedia.org/wiki/Crush_syndrome))

### `CRISIS-004` — disaster_medicine (`ENCYC`)
- **DON'T:** DO NOT conflate localized crush injury with systemic crush syndrome during field assessment of trapped casualties.
- **WHEN:** Pre-hospital triage and extrication of patients with compressed arms, legs, or other body parts under debris.
- **WHY:** Treating the trauma as purely local limb swelling or neurological disturbance masks the life-threatening systemic shock and kidney failure of crush syndrome, causing teams to omit mandatory on-site physiological preparation before extrication.
- **PROOF:** Clinical differentiation between localized crush injury (limb swelling and local neurological disturbance) and systemic crush syndrome (Bywaters' syndrome / traumatic rhabdomyolysis with shock and renal failure). ([source](https://en.wikipedia.org/wiki/Crush_syndrome))

### `CRISIS-005` — emergency_evacuation (`ENCYC`)
- **DON'T:** DO NOT transport potentially contaminated evacuees out of a hazardous-materials incident zone prior to decontamination.
- **WHEN:** Emergency evacuations involving hazardous materials or suspected chemical, biological, or radiological contamination.
- **WHY:** Moving un-decontaminated evacuees out of the contaminated perimeter transfers hazardous contaminants onto transport vehicles, crews, and uncontaminated receiving areas.
- **PROOF:** Hazardous-materials emergency evacuation decontamination protocol (decontaminating evacuees prior to transport out of the contaminated area). ([source](https://en.wikipedia.org/wiki/Emergency_evacuation))

### `CRISIS-008` — fire_and_gas_detection (`ENCYC`)
- **DON'T:** DO NOT rely on human sensory perception or symptom recognition to detect a carbon monoxide leak.
- **WHEN:** Enclosed homes, garages, or workplaces containing incomplete-combustion sources such as heaters, open flames, chimneys, vehicles, or grills.
- **WHY:** Because carbon monoxide is colorless, tasteless, and odorless ("the silent killer"), humans are virtually unable to sense it and most occupants fail to recognize leak signs before dangerous accumulation occurs.
- **PROOF:** Underwriters Laboratories (UL) CO awareness finding and carbon monoxide gas properties (60% of Americans could not identify potential signs of a home CO leak; gas is colorless, tasteless, and odorless). ([source](https://en.wikipedia.org/wiki/Carbon_monoxide_detector))

### `CRISIS-009` — fire_and_gas_detection (`ENCYC`)
- **DON'T:** DO NOT substitute a standalone smoke detector for a carbon monoxide detector (or vice versa) unless using a combined smoke/CO unit.
- **WHEN:** Equipping residential spaces or sleeping areas with fire and combustion-gas life-safety alarms.
- **WHY:** Smoke detectors do not detect carbon monoxide gas and CO detectors do not detect smoke, creating a lethal blind spot when one hazard occurs without the other.
- **PROOF:** Functional non-interchangeability of smoke detectors vs. carbon monoxide detectors (standalone devices do not detect the other hazard). ([source](https://en.wikipedia.org/wiki/Carbon_monoxide_detector))

### `CRISIS-010` — fire_and_gas_detection (`ENCYC`)
- **DON'T:** DO NOT treat low-concentration carbon monoxide exposure as harmless because acute incapacitation does not occur immediately.
- **WHEN:** Prolonged indoor occupancy near persistent low-level incomplete-combustion sources such as space heaters, water heaters, or blocked chimneys.
- **WHY:** CO harm scales with both concentration and exposure duration, so even smaller concentrations become dangerous when exposure persists over extended periods.
- **PROOF:** Carbon monoxide concentration-by-duration toxicity curve (smaller concentrations harm over longer exposure periods; higher concentrations harm over diminishing exposure times). ([source](https://en.wikipedia.org/wiki/Carbon_monoxide_detector))

### `CRISIS-011` — fire_and_gas_detection (`ENCYC`)
- **DON'T:** DO NOT run a vehicle engine or grill inside a garage, or operate space/water heaters with a blocked chimney.
- **WHEN:** Enclosed residential garages or indoor spaces heated by fuel-burning appliances and chimneys.
- **WHY:** Incomplete combustion of carbon-containing fuel in unvented or obstructed spaces rapidly produces undetectable CO gas that accumulates to dangerous or lethal levels.
- **PROOF:** Residential carbon monoxide poisoning source profile (incomplete combustion from cars or grills in garages, blocked chimneys, open flames, space heaters, and water heaters). ([source](https://en.wikipedia.org/wiki/Carbon_monoxide_detector))

### `CRISIS-012` — fire_compartment_physics (`ENCYC`)
- **DON'T:** NEVER open or break a window or door into a hot, oxygen-depleted enclosed fire compartment without controlled ventilation
- **WHEN:** Enclosed structure fire that has consumed available oxygen while retaining superheated unburned pyrolysis gases
- **WHY:** Sudden oxygen ingress mixes with superheated fuel gases above ignition temperature, triggering an explosive blast of smoke and flame out of the breached opening.
- **PROOF:** Backdraft (smoke explosion) phenomenon documented in structural firefighting. ([source](https://en.wikipedia.org/wiki/Backdraft))

### `CRISIS-013` — fire_compartment_physics (`ENCYC`)
- **DON'T:** NEVER treat a small enclosed room fire as slow-spreading once a hot smoke layer collects along the ceiling
- **WHEN:** Growth stage of a fire inside a wall-bounded room where buoyant hot smoke spreads across and deepens below the ceiling
- **WHY:** The trapped ceiling smoke layer radiates intense heat downward onto all exposed room surfaces, rapidly driving simultaneous pyrolysis and sudden transition to a fully developed fire within 3–5 minutes.
- **PROOF:** Compartment flashover dynamics: a small domestic furniture fire can reach full-room flashover in 3–5 minutes. ([source](https://en.wikipedia.org/wiki/Flashover))

### `CRISIS-014` — fire_compartment_physics (`ENCYC`)
- **DON'T:** NEVER operate inside an enclosed fire compartment as ceiling gases reach 500–600 °C or floor heat flux nears 20 kW/m²
- **WHEN:** Enclosed compartment with ordinary combustibles heated by radiation, convection, and conduction from a deepening smoke layer
- **WHY:** At 500–600 °C and ~20 kW/m², exposed combustibles simultaneously hit autoignition/flash point and emit flammable gases that ignite across the entire room volume in one instant.
- **PROOF:** Flashover critical thermal thresholds (500–600 °C gas layer, 20 kW/m² incident heat flux at floor level). ([source](https://en.wikipedia.org/wiki/Flashover))

### `CRISIS-015` — fire_medicine (`ENCYC`)
- **DON'T:** DO NOT treat fire victims with cutaneous burns or facial soot as having purely external thermal injuries while overlooking lower-airway toxic fume injury and systemic toxicity.
- **WHEN:** Residential, vehicle, or wildfire casualties presenting with burns, facial smoke debris, cough, breathing difficulty, or low oxygen saturation.
- **WHY:** Combusting substances generate toxic fumes that injure the lower respiratory tract below the larynx and cause systemic toxicity even distinct from upper-airway heat exposure above the larynx, substantially increasing morbidity and mortality in burn victims.
- **PROOF:** Smoke inhalation injury pathophysiology (upper respiratory heat damage above the larynx vs. lower respiratory toxic fume damage below the larynx and systemic toxicity elevating burn victim mortality). ([source](https://en.wikipedia.org/wiki/Smoke_inhalation))

### `CRISIS-016` — fire_medicine (`ENCYC`)
- **DON'T:** DO NOT leave a smoke-exposed casualty near the smoke source or withhold high-flow 100% oxygen during initial stabilization.
- **WHEN:** Immediate pre-hospital rescue of any victim with suspected smoke inhalation from structural, vehicle, or wildfire combustion.
- **WHY:** Ongoing inhalation compounds chemical airway damage and systemic toxicity; delayed high-flow 100% oxygen via face mask (non-rebreather if available) leaves hypoxia and systemic poisoning unmitigated while missed body injuries go untreated.
- **PROOF:** Smoke inhalation initial emergency treatment protocol (immediate extraction from fire/smoke, high-flow 100% oxygen via non-rebreather face mask, and full-body injury inspection). ([source](https://en.wikipedia.org/wiki/Smoke_inhalation))

### `CRISIS-017` — fire_physics_and_suppression (`ENCYC`)
- **DON'T:** DO NOT discharge stage pyrotechnics inside enclosed venues with flammable acoustic foam on surrounding walls or ceilings.
- **WHEN:** Indoor live-music venues, nightclubs, or stages lined with flammable acoustic soundproofing foam.
- **WHY:** Pyrotechnic sparks immediately ignite flammable wall and ceiling acoustic foam, driving rapid fire growth that can engulf an entire enclosed building within minutes.
- **PROOF:** The Station nightclub fire (20 February 2003, West Warwick, Rhode Island: Great White concert pyrotechnics ignited flammable acoustic foam around the stage, engulfing the entire building within six minutes, killing 100 and injuring 230). ([source](https://en.wikipedia.org/wiki/The_Station_nightclub_fire))

### `CRISIS-018` — hurricane_evacuation_and_surge (`ENCYC`)
- **DON'T:** NEVER downgrade storm-surge danger merely because a hurricane's Saffir-Simpson wind category drops before landfall
- **WHEN:** Intense Category 4–5 offshore hurricane that weakens in peak wind category shortly before coastal landfall
- **WHY:** Water momentum accumulated during the offshore Category 5 peak persists through landfall weakening, driving catastrophic storm surge far exceeding Category 3 wind expectations.
- **PROOF:** Hurricane Katrina (2005): peaked at Cat 5 (175 mph) in the Gulf and weakened to Cat 3 at landfall, yet produced a "Hurricane Katrina".8-foot (8.5 m) storm surge and inland tornado outbreak. ([source](https://en.wikipedia.org/wiki/Hurricane_Katrina))

### `CRISIS-019` — nuclear_station_blackout (`ENCYC`)
- **DON'T:** NEVER rely on finite-fuel backup generators without sustained resupply or passive cooling and ventilation in reactor buildings during station blackout
- **WHEN:** Extended grid loss following earthquake/tsunami flooding at a nuclear power plant
- **WHY:** Fuel exhaustion stops active decay-heat removal, causing core meltdowns and hydrogen generation; without ventilation, hydrogen pools in upper halls and detonates structurally.
- **PROOF:** 2011 Fukushima Daiichi nuclear disaster: backup generators ran out of fuel, halting cooling systems while unvented hydrogen gas accumulated in the upper refueling hall and exploded, blowing out blast panels. ([source](https://en.wikipedia.org/wiki/2011_T%C5%8Dhoku_earthquake_and_tsunami))

### `CRISIS-020` — trauma_and_hemorrhage_control (`ENCYC`)
- **DON'T:** DO NOT apply a makeshift stick-and-cloth tourniquet as the primary intervention for life-threatening limb bleeding when a commercial tourniquet is available.
- **WHEN:** Life-threatening extremity hemorrhage where commercially manufactured tourniquets are accessible.
- **WHY:** Improvised tourniquets are less effective at reliably arresting blood flow than commercial professional tourniquets and introduce elevated risks of collateral soft-tissue and nerve damage.
- **PROOF:** First-aid hemorrhage guidelines prioritizing commercial tourniquets over improvised tourniquets (reduced effectiveness plus soft tissue damage and nerve damage risks). ([source](https://en.wikipedia.org/wiki/Tourniquet))

### `CRISIS-021` — triage_and_incident_command (`ENCYC`)
- **DON'T:** DO NOT allocate scarce care-provider capacity or limited medical supplies first to the most terminally injured casualties in a standard mass-casualty incident.
- **WHEN:** Mass-casualty incidents where injured individuals outnumber available care providers or medical supplies (outside specialized reverse-triage scenarios).
- **WHY:** Consuming finite clinical personnel and rationed supplies on terminally injured casualties who cannot meaningfully benefit starves severely injured, salvageable patients of life-saving care.
- **PROOF:** Mass-casualty medical triage prioritization rule (most injured and most able to be helped first; most terminally injured last, except reverse triage). ([source](https://en.wikipedia.org/wiki/Triage))

### `CRISIS-022` — venue_fire_egress (`ENCYC`)
- **DON'T:** NEVER lock emergency exit doors from the inside in an occupied venue to prevent unauthorized entry or fare evasion
- **WHEN:** Public assembly venues (nightclubs, theaters, halls) during operating hours
- **WHY:** Locked exit hardware turns primary egress routes into dead-end traps, causing fatal pile-ups and smoke inhalation within minutes of ignition.
- **PROOF:** Cocoanut Grove nightclub fire (1942): 492 fatalities when locked exit doors trapped patrons fleeing rapid smoke and flame spread. ([source](https://en.wikipedia.org/wiki/Cocoanut_Grove_fire))

### `CRISIS-023` — venue_fire_egress (`ENCYC`)
- **DON'T:** NEVER use revolving doors as the sole means of egress for a public assembly building
- **WHEN:** High-occupancy venue under sudden fire evacuation surge
- **WHY:** Simultaneous bi-directional or panicked pushing jams revolving wings, sealing off the only exit path for everyone still inside.
- **PROOF:** Cocoanut Grove fire (1942) post-disaster code reforms banning revolving-door-only egress after 492 deaths. ([source](https://en.wikipedia.org/wiki/Cocoanut_Grove_fire))

### `CRISIS-024` — venue_fire_egress (`ENCYC`)
- **DON'T:** NEVER install flammable interior decorations in enclosed public assembly spaces
- **WHEN:** Crowded indoor venues with ignition sources or overhead/wall-mounted decorative finishes
- **WHY:** High-surface-area combustible décor bridges fire across the room before occupants can clear restricted exits.
- **PROOF:** Cocoanut Grove fire (1942): elaborate flammable palm tree décor fueled rapid flame propagation across the club. ([source](https://en.wikipedia.org/wiki/Cocoanut_Grove_fire))

### `CRISIS-025` — venue_fire_egress (`ENCYC`)
- **DON'T:** NEVER substitute flammable refrigerants such as methyl chloride into building air-conditioning systems during supply shortages
- **WHEN:** Occupied buildings operating HVAC/cooling systems under supply-chain substitution pressure
- **WHY:** Heat or mechanical failure vents pressurized flammable gas directly into occupied rooms, turning the cooling system into a fire accelerant.
- **PROOF:** Cocoanut Grove fire (1942): wartime Freon shortage led to methyl chloride in the AC unit, which vented and accelerated the fatal fire. ([source](https://en.wikipedia.org/wiki/Cocoanut_Grove_fire))

## Tier A — Empirical Failure Modes & Postmortems (48)

### `CRISIS-045` — wildfire_satellite_data_assimilation (`PRIMARY`)
- **DON'T:** NEVER ingest VIIRS or MODIS polar-orbiting active fire detection squares as direct deterministic fire-perimeter or binary fire/no-fire state inputs into coupled atmosphere-fire models like WRF-SFIRE.
- **WHEN:** When assimilating polar-orbiting satellite active-fire detections (VIIRS/MODIS) into high-resolution coupled fire-atmosphere simulations (WRF-SFIRE).
- **WHY:** Polar-orbiting active-fire products emit coarse detection squares in arbitrary locations, lack a global fire/no-fire map, go blind under cloud cover, and exhibit frequent false negatives at resolutions far coarser than fire-behavior grids; treating them as hard state inputs corrupts coupled heat-flux and wind coupling unless assimilated statistically via fire arrival time and spun up from a prior state.
- **PROOF:** Data Assimilation of Satellite Fire Detection in Coupled Atmosphere-Fire Simulation by WRF-SFIRE (arXiv:1410.6948v1) notes VIIRS/MODIS lack global fire/no-fire maps, miss fires under clouds, suffer frequent false negatives, and require Bayesian/Tikhonov fire-arrival-time assimilation with historical atmospheric spin-up. ([source](http://arxiv.org/abs/1410.6948v1))

### `CRISIS-046` — preschool_stair_evacuation_drills (`PRIMARY`)
- **DON'T:** DO NOT rely on annual-only fire drills or assume unassisted multi-story stair egress rates in preschool and nursery school evacuation plans.
- **WHEN:** When planning emergency egress, drill cadence, and staffing ratios for early childhood education facilities, especially multi-story buildings with stairs.
- **WHY:** Empirical data across 1,151 nursery schools shows slow movement is the primary drill failure mode, with many preschool children requiring physical adult assistance specifically on stairs; facilities limited to ground floors reported fewer issues, and annual drills yielded significantly more evacuation problems than higher-frequency drills integrated into age-adapted safety education.
- **PROOF:** The status quo of fire evacuation drills in nursery schools (arXiv:2506.16848v1), surveying 1,151 Czech nursery schools (21.5% of all registered nursery schools in Czechia). ([source](http://arxiv.org/abs/2506.16848v1))

### `CRISIS-048` — monocular_fire_3d_reconstruction (`PRIMARY`)
- **DON'T:** DO NOT apply standard single-view opaque image-to-3D or smoke-only reconstruction pipelines to recover 3D wildfire or structural fire states from monocular video.
- **WHEN:** When attempting to reconstruct volumetric fire fields (flame, temperature, smoke density, velocity, and source region) from a single uncalibrated camera video.
- **WHY:** Unlike opaque solids, flames are emissive, translucent, and turbulent, leaving depth completely unobserved along a single view's camera rays; recovering editable 3D solver fields is severely underconstrained without a learned 3D fire-solver prior, differentiable fire rendering, and inverse velocity advection back into the source region.
- **PROOF:** Fire-Bust3r: Learning to Reconstruct and Resimulate Fire from a Single Video (arXiv:2612.01843v1), trained on 400 simulated fires (100,000 solver states) to overcome single-view fire reconstruction limits. ([source](http://arxiv.org/abs/2612.01843v1))

### `CRISIS-049` — wildfire_nighttime_evacuation_orders (`PRIMARY`)
- **DON'T:** DO NOT issue or delay mandatory wildfire evacuation orders until late evening or nighttime hours under the assumption of daytime compliance and departure speeds.
- **WHEN:** When issuing wildfire evacuation orders in wildland-urban interface (WUI) communities during late-day or nighttime periods.
- **WHY:** High-resolution mobility analysis of the 2025 Palisades and Eaton Fires demonstrates strong spatiotemporal heterogeneity in evacuation behavior: late or nighttime evacuation orders consistently caused lower compliance rates and longer departure delays compared to earlier daytime triggers for residents close to the fire front.
- **PROOF:** Wildfire Evacuation Analysis Using Facebook Data: Evidence from Palisades and Eaton Fires (arXiv:2601.01052v1), analyzing high-resolution mobility flows during the 2025 Palisades and Eaton Fires. ([source](http://arxiv.org/abs/2601.01052v1))

### `CRISIS-050` — wildfire_damage_compliance_disparity (`PRIMARY`)
- **DON'T:** NEVER assume severe structural fire exposure guarantees high evacuation compliance or that most wildfire evacuees route to public emergency shelters.
- **WHEN:** When allocating wildfire evacuation outreach, rescue capacity, and shelter logistics across adjacent wildland-urban interface neighborhoods.
- **WHY:** The Damage-Evacuation Disparity Index (DEDI) during the 2025 Palisades and Eaton Fires exposed stark neighborhood contrasts (such as East vs. West Altadena) where high-fire-risk, socially vulnerable communities suffered severe structural damage alongside low evacuation compliance, while most evacuations terminated in other residential areas rather than public facilities (which mainly absorbed longer-distance trips).
- **PROOF:** Wildfire Evacuation Analysis Using Facebook Data: Evidence from Palisades and Eaton Fires (arXiv:2601.01052v1), introducing the Damage-Evacuation Disparity Index (DEDI) and comparing East vs. West Altadena. ([source](http://arxiv.org/abs/2601.01052v1))

### `CRISIS-051` — rl_evacuation_cold_start_routing (`PRIMARY`)
- **DON'T:** DO NOT train deep reinforcement learning evacuation planners (DQN, PPO, SARSA, A2C, or ACKTR) from scratch with flat action spaces on large multi-room building fire graphs.
- **WHEN:** When applying RL routing to dynamic indoor fire-spread environments with bottlenecks, uncertainty, and large room-to-room action spaces (e.g., 91 rooms / 8,281 actions).
- **WHY:** Dynamic fire spread, state uncertainty, and spatial bottlenecks prevent unguided RL algorithms (vanilla DQN, PPO, VPG, SARSA, A2C, ACKTR) from reliably discovering optimal egress routes in large graphs unless DQN weights are pretrained by deliberately overfitting a tabular shortest-path Q-matrix and paired with an attention mechanism over the action space.
- **PROOF:** Deep Q-Learning with Q-Matrix Transfer Learning for Novel Fire Evacuation Environment (arXiv:1905.09673v2), benchmarked on a real 91-room building graph with 8,281 possible actions. ([source](http://arxiv.org/abs/1905.09673v2))

### `CRISIS-053` — narrow_exit_flow_intermittency (`PRIMARY`)
- **DON'T:** DO NOT assume steady continuous egress flow rates—or universal faster-is-slower degradation—during high-competitiveness crowd evacuations through a narrow exit near close-packing.
- **WHEN:** When modeling or regulating pedestrian throughput through a narrow bottleneck exit as the fraction of vying/selfish evacuees (c_s) becomes large and density approaches close-packing.
- **WHY:** In controlled narrow-exit experiments (~80 participants), average flow rate increased monotonically with the selfish fraction c_s ("faster-is-faster") and door-front density up to near close-packing, yet large c_s triggered severe flow intermittency characterized by sudden bursts of quasi-simultaneous escapes rather than smooth discharge, a mechanical regime reproduced by repulsive magnetic granular flow.
- **PROOF:** Influence of selfish and polite behaviours on a pedestrian evacuation through a narrow exit: A quantitative characterisation (arXiv:1608.04863v2), based on ~80-participant narrow-exit experiments and 2D magnetic granular surrogates. ([source](http://arxiv.org/abs/1608.04863v2))

### `CRISIS-055` — wildfire_evacuation_spatial_nonstationarity (`PRIMARY`)
- **DON'T:** NEVER use spatially stationary global regression models (such as global OLS) to predict block-group wildfire evacuation rates from social vulnerability indicators.
- **WHEN:** When modeling census-block-group wildfire evacuation compliance rates across heterogeneous regions using demographic and social vulnerability covariates.
- **WHY:** Geographically Weighted Regression and Moran's I tests on GPS-inferred evacuation decisions during the 2019 Kincade Fire demonstrated statistically significant spatial variation in how social vulnerabilities drive evacuation rates across census block groups, meaning global OLS coefficients mask local vulnerability failures.
- **PROOF:** Social Vulnerabilities and Wildfire Evacuations: A Case Study of the 2019 Kincade Fire (arXiv:2402.06639v1), comparing OLS, Geographically Weighted Regression (GWR), and Moran's I on Sonoma County GPS data. ([source](http://arxiv.org/abs/2402.06639v1))

### `CRISIS-056` — wildfire_rate_vs_delay_predictors (`PRIMARY`)
- **DON'T:** DO NOT reuse the social-vulnerability predictors that govern overall evacuation participation to forecast evacuee departure delays or travel distances.
- **WHEN:** When building predictive evacuation models that estimate both whether residents evacuate and when/how far evacuees travel during a wildfire.
- **WHY:** Empirical comparison of 2019 Kincade Fire models showed that the social vulnerabilities predicting evacuation rates across all residents differ from those governing departure delay and destination distance among actual evacuees—for instance, aggregate unemployment negatively impacted evacuee departure delay and destination distance despite being under-captured in participation-only models.
- **PROOF:** Social Vulnerabilities and Wildfire Evacuations: A Case Study of the 2019 Kincade Fire (arXiv:2402.06639v1), showing distinct significant vulnerability factors (including aggregate unemployment) between all-resident evacuation rates and evacuee-only delay/distance models. ([source](http://arxiv.org/abs/2402.06639v1))

### `CRISIS-057` — satellite_fire_assimilation (`PRIMARY`)
- **DON'T:** NEVER inject VIIRS or MODIS active fire detection squares as direct state or boundary inputs into a wildland fire behavior simulation.
- **WHEN:** Assimilating polar-orbiting satellite active fire detections into coupled atmosphere-fire models like WRF-SFIRE.
- **WHY:** VIIRS and MODIS produce coarse detection squares in arbitrary locations without a global fire/no-fire map, lose coverage entirely under cloud cover, and suffer frequent false negatives, which corrupts high-resolution fire-front physics unless assimilated statistically via fire-arrival-time regularization.
- **PROOF:** Data Assimilation of Satellite Fire Detection in Coupled Atmosphere-Fire Simulation by WRF-SFIRE (arXiv:1410.6948v1): VIIRS/MODIS detections are much coarser than fire behavior models, lack non-detection masks, fail under clouds, and require Bayesian/Tikhonov fire-arrival-time assimilation. ([source](http://arxiv.org/abs/1410.6948v1))

### `CRISIS-058` — coupled_atmosphere_fire_spinup (`PRIMARY`)
- **DON'T:** DO NOT continue a coupled atmosphere-fire forecast directly from a newly assimilated fire arrival state without re-running past atmospheric spin-up.
- **WHEN:** Updating fire arrival times at a satellite overpass time inside a two-way coupled atmosphere-fire simulation.
- **WHY:** Modifying the fire perimeter instantaneously leaves the coupled atmospheric wind and updraft fields unconditioned on the revised combustion history; re-running from a past timestamp using the updated fire arrival time is required to generate realistic surface heat fluxes and spin up the atmosphere to the overpass state.
- **PROOF:** Data Assimilation of Satellite Fire Detection in Coupled Atmosphere-Fire Simulation by WRF-SFIRE (arXiv:1410.6948v1): after solving for the new fire arrival time across the domain, WRF-SFIRE must re-run from a past time to generate heat fluxes and spin up the atmospheric model until the satellite overpass time. ([source](http://arxiv.org/abs/1410.6948v1))

### `CRISIS-059` — enclosure_backdraft_scaling (`PRIMARY`)
- **DON'T:** NEVER extrapolate enclosure backdraft ignition timing linearly across gravity levels or transfer peak pressure limits across differing opening geometries.
- **WHEN:** Modeling or predicting backdraft onset in under-ventilated enclosures across variable gravity regimes (0.1 g to 1 g) or compartment vent shapes.
- **WHY:** Gravity strength alters ignition delay and backdraft onset nonlinearly, while the opening geometry governs the gravity current rate at which oxygen reaches the ignition block, altering ignition timing, backdraft formation, and peak pre-backdraft enclosure pressure.
- **PROOF:** Numerical investigation of gravity effects on backdraft phenomena in an enclosure with varying geometries (arXiv:2407.20449v1): FDS simulations across 4 opening geometries and 10 gravity levels (0.1 g to 1 g) show nonlinear gravity scaling and geometry-dependent oxygen gravity currents. ([source](http://arxiv.org/abs/2407.20449v1))

### `CRISIS-060` — backdraft_exit_hazard_prioritization (`PRIMARY`)
- **DON'T:** NEVER prioritize blast impact force over thermal heat flow when assessing backdraft exit lethality, nor treat exiting smoke as a long-lead warning.
- **WHEN:** Evaluating structural firefighter standoff hazards and precursor signs outside an under-ventilated enclosure opening prior to potential backdraft.
- **WHY:** Outward-exiting smoke precedes backdraft ignition with only a short warning window, and when backdraft erupts through the opening, thermal heat flow severity exceeds mechanical impact force, leaving blast-only protection inadequate against fatal thermal flux.
- **PROOF:** Numerical investigation of gravity effects on backdraft phenomena in an enclosure with varying geometries (arXiv:2407.20449v1): FDS exit-hazard analysis establishes that backdraft heat flow at the exit is more severe than impact force and smoke exit gives only a short precursor warning. ([source](http://arxiv.org/abs/2407.20449v1))

### `CRISIS-061` — wildfire_ignition_likelihood (`PRIMARY`)
- **DON'T:** NEVER estimate wildfire ignition points from MODIS or VIIRS detections by treating satellite pixel coordinates as exact noiseless fire locations.
- **WHEN:** Inferring wildland fire ignition origins or computing satellite data likelihood on a fire spread model grid.
- **WHY:** Evaluating detection likelihood without coupling the burn model to both a logistic regression of active-fire detection probability and a Gaussian geolocation error distribution misrepresents missed detections and spatial offset, distorting maximum-likelihood ignition point recovery.
- **PROOF:** Data Likelihood of Active Fires Satellite Detection and Applications to Ignition Estimation and Data Assimilation (arXiv:1808.03318v1): constructs fire detection likelihood on the model grid from the burn model, logistic regression of active fire detections, and Gaussian geolocation error. ([source](http://arxiv.org/abs/1808.03318v1))

### `CRISIS-062` — evacuation_fleet_dispatch (`PRIMARY`)
- **DON'T:** NEVER assume increasing the number of vehicles dispatched to assist carless evacuees monotonically improves evacuation completion or travel efficiency.
- **WHEN:** Designing disaster evacuation transportation plans for mixed car-owning and carless urban populations under road congestion.
- **WHY:** Adding extra dedicated vehicles onto disaster-strained road networks without ridesharing consolidation and scale-adapted dispatch strategies can saturate capacity and degrade average travel distance and evacuation percentage relative to optimized ridesharing.
- **PROOF:** Ridesharing Evacuation Model of Disaster Response (arXiv:2103.15156v6): mixed-integer programming validation on a Houston disaster case study revealed that increasing vehicles to help carless individuals is not necessarily the most efficient strategy. ([source](http://arxiv.org/abs/2103.15156v6))

### `CRISIS-063` — evacuation_abm_social_communication (`PRIMARY`)
- **DON'T:** NEVER reduce agent-based evacuation interactions to physical collision avoidance while omitting inter-agent communication and social connection strength.
- **WHEN:** Building or calibrating agent-based crowd evacuation simulations to predict clearance times and route-choice dynamics.
- **WHY:** Social psychology evidence shows evacuee decisions depend heavily on how hazard information is communicated and on group social ties; omitting explicit communication channels (spatial trails/radii, social networks, external alerts) biases environmental, procedural, and personal evacuation variables.
- **PROOF:** Agent-based models of social behaviour and communication in evacuations: A systematic review (arXiv:2310.15761v1): systematic review of 70 ABM studies found overly simple interaction assumptions, with only 17 models simulating any form of communication. ([source](http://arxiv.org/abs/2310.15761v1))

### `CRISIS-064` — monocular_3d_fire_reconstruction (`PRIMARY`)
- **DON'T:** NEVER apply smoke-only or opaque-surface single-view 3D reconstruction methods to recover volumetric fire solver fields from monocular video.
- **WHEN:** Reconstructing editable 3D fire states (flame, temperature, smoke density, velocity) from a single uncalibrated camera video.
- **WHY:** Flames are emissive, translucent, and turbulent, making single-view 3D recovery severely underconstrained because depth along camera rays is unobserved; without volumetric generative priors trained on solver fields and a fire-specific differentiable renderer, unseen depth and physical fields collapse.
- **PROOF:** Fire-Bust3r: Learning to Reconstruct and Resimulate Fire from a Single Video (arXiv:2612.01843v1): single-view baselines only reconstruct smoke and accurate 3D fire capture previously required multiple calibrated cameras until trained on 400 simulated fires (100,000 solver states). ([source](http://arxiv.org/abs/2612.01843v1))

### `CRISIS-065` — fire_source_inverse_advection (`PRIMARY`)
- **DON'T:** NEVER treat the instantaneous visible flame envelope in monocular video reconstruction as the combustion source region without inverse velocity advection.
- **WHEN:** Recovering combustion source geometry and fire solver parameters from a single-view fire video for resimulation.
- **WHY:** Buoyant and turbulent velocity advects flames away from their origin; estimating the source solely from instantaneous flame appearance misplaces the ignition zone unless an inverse simulation step drags the flame back along predicted velocity into the source region.
- **PROOF:** Fire-Bust3r: Learning to Reconstruct and Resimulate Fire from a Single Video (arXiv:2612.01843v1): requires an inverse simulation step that drags the reconstructed flame back along predicted velocity into the source region before estimating solver parameters from motion and shape. ([source](http://arxiv.org/abs/2612.01843v1))

### `CRISIS-066` — preschool_evacuation_drill_design (`PRIMARY`)
- **DON'T:** NEVER rely on annual-only fire drills or unassisted stair egress assumptions when planning evacuations for multi-story nursery schools.
- **WHEN:** Designing fire evacuation procedures, staffing ratios, and drill schedules for early-childhood education facilities.
- **WHY:** Preschool children exhibit slow movement and frequently require physical staff assistance—especially on stairs—causing multi-story schools to suffer more evacuation issues than ground-floor facilities unless drills are run more frequently than once per year within systematic age-tailored safety education.
- **PROOF:** The status quo of fire evacuation drills in nursery schools (arXiv:2506.16848v1): survey of 1,151 Czech nursery schools (21.5% of all registered facilities) showed slow movement and stair assistance are the top issues, and more frequent drills significantly reduced evacuation problems compared to typical annual drills. ([source](http://arxiv.org/abs/2506.16848v1))

### `CRISIS-067` — centralized_evacuation_routing (`PRIMARY`)
- **DON'T:** NEVER rely on decentralized self-selected evacuee routing when shelter capacity, uncertain evacuee distribution, and road congestion are coupled.
- **WHEN:** Planning large-scale disaster evacuations where evacuee counts and spatial origins are uncertain prior to impact.
- **WHY:** Uncoordinated user route choice concentrates evacuees onto locally attractive paths and shelters, compounding road congestion and shelter imbalances; adaptive robust optimization shows decentralized routing increases worst-case unmet relief demand and evacuation time dramatically relative to centralized flow coordination.
- **PROOF:** Evacuation Planning for Disaster Preparedness: An Adaptive Robust Optimization Approach (arXiv:2608.04225v1): computational experiments demonstrated centralized route planning reduced worst-case unmet demand by up to 90.6% and evacuation time by up to 79.3% compared to decentralized user route choice. ([source](http://arxiv.org/abs/2608.04225v1))

### `CRISIS-068` — relief_supply_redistribution (`PRIMARY`)
- **DON'T:** NEVER lock disaster relief inventory to static pre-disaster prepositioning without adaptive post-disaster redistribution across shelters.
- **WHEN:** Prepositioning relief supplies and siting shelters when overall inventory is scarce or post-disaster spatial demand is uncertain.
- **WHY:** Shelter locations, evacuation routes, and relief prepositioning are strongly interdependent; when supplies are scarce or inflexibly sited before evacuee locations materialize, static allocation leaves shelters mismatched with realized demand unless adaptive post-disaster redistribution is coupled with routing.
- **PROOF:** Evacuation Planning for Disaster Preparedness: An Adaptive Robust Optimization Approach (arXiv:2608.04225v1): adaptive robust experiments showed adaptive post-disaster supply redistribution is a primary driver of improved relief demand coverage whenever supplies are scarce or inflexibly prepositioned. ([source](http://arxiv.org/abs/2608.04225v1))

### `CRISIS-069` — evacuation_demand_forecasting (`PRIMARY`)
- **DON'T:** NEVER gate pre-disaster evacuation prediction pipelines exclusively on real-time mobile location tracking
- **WHEN:** When calibrating individual evacuation propensity models under strict user-privacy or location-data restrictions
- **WHY:** Rising privacy constraints restrict real-time mobile location access needed for calibration, stalling response planning even though pre-disaster anonymous web search sessions already encode evacuation intent at 84% accuracy.
- **PROOF:** Predicting Evacuation Decisions using Representations of Individuals' Pre-Disaster Web Search Behavior (Japan major flood study: 84% evacuation prediction accuracy from session-based query encoder) ([source](http://arxiv.org/abs/1906.07770v1))

### `CRISIS-070` — wildfire_evacuation_timing (`PRIMARY`)
- **DON'T:** DO NOT issue late or nighttime wildfire evacuation orders expecting rapid departure compliance matching early daytime alerts
- **WHEN:** When managing wildland-urban interface wildfire evacuations across varying alert issuance times and fire proximities
- **WHY:** Residents closer to the fire front evacuate earlier, whereas late or nighttime evacuation orders induce measurable behavioral friction that lowers compliance rates and increases departure delays.
- **PROOF:** Wildfire Evacuation Analysis Using Facebook Data: Evidence from Palisades and Eaton Fires (2025 Palisades and Eaton Fires high-resolution Facebook mobility analysis) ([source](http://arxiv.org/abs/2601.01052v1))

### `CRISIS-071` — wildfire_spatial_equity (`PRIMARY`)
- **DON'T:** NEVER extrapolate evacuation compliance from one wildfire zone to an adjacent neighborhood without sub-zone mobility telemetry
- **WHEN:** When allocating evacuation enforcement and rescue resources across adjacent wildland-urban interface neighborhoods during active fires
- **WHY:** Evacuation behavior exhibits sharp spatiotemporal heterogeneity across neighboring communities such as East versus West Altadena, causing uniform compliance assumptions to miss pockets of severe delay.
- **PROOF:** Wildfire Evacuation Analysis Using Facebook Data: Evidence from Palisades and Eaton Fires (contrasting evacuation patterns between East and West Altadena during the 2025 Eaton Fire) ([source](http://arxiv.org/abs/2601.01052v1))

### `CRISIS-072` — wildfire_vulnerability_triage (`PRIMARY`)
- **DON'T:** DO NOT rely on aggregate evacuation compliance rates alone without screening for high Damage-Evacuation Disparity Index pockets
- **WHEN:** When prioritizing pre-impact outreach and post-fire search-and-rescue in wildland-urban interface communities
- **WHY:** Aggregate compliance hides localized pockets where high social vulnerability and high fire risk coincide with low evacuation compliance and severe structural damage, leaving the most exposed residents stranded.
- **PROOF:** Wildfire Evacuation Analysis Using Facebook Data: Evidence from Palisades and Eaton Fires (Damage-Evacuation Disparity Index (DEDI) identifying high social vulnerability and fire risk communities) ([source](http://arxiv.org/abs/2601.01052v1))

### `CRISIS-073` — evacuation_shelter_allocation (`PRIMARY`)
- **DON'T:** NEVER size public emergency shelters and hotel surge capacity using a single flat trip-distance assumption for all evacuees
- **WHEN:** When forecasting origin-destination shelter demand and staging public evacuation facilities for major wildfire events
- **WHY:** Most wildfire evacuations terminate in residential areas, while longer-distance evacuation trips concentrate disproportionately in hotels and public facilities, distorting capacity plans that ignore destination-by-distance divergence.
- **PROOF:** Wildfire Evacuation Analysis Using Facebook Data: Evidence from Palisades and Eaton Fires (2025 Palisades and Eaton Fires origin-destination and destination-type analysis) ([source](http://arxiv.org/abs/2601.01052v1))

### `CRISIS-074` — household_evacuation_modeling (`PRIMARY`)
- **DON'T:** NEVER model a household as a single atomic unit that evacuates and returns together during a natural disaster
- **WHEN:** When simulating or forecasting evacuation departure and re-entry flows across multi-person households threatened by bushfires
- **WHY:** Evacuation involves personal, household, community, and government decision layers simultaneously, causing individual members of the same household to depart and return from evacuation at different times.
- **PROOF:** Evacuation decisions in response to natural disasters: Insights from a large-scale social media survey (2019-2020 Australian bushfires household split-timing analysis) ([source](http://arxiv.org/abs/2008.03665v2))

### `CRISIS-075` — evacuation_telemetry_fusion (`PRIMARY`)
- **DON'T:** DO NOT rely exclusively on passive cell phone location traces to explain or validate household-level disaster evacuation behavior
- **WHEN:** When reconstructing who evacuated, when they left, and why return-to-home timing diverged after large-scale disasters
- **WHY:** Cell phone location pings capture aggregate movement trajectories but omit the personal, household, community, and government decision factors driving staggered departures and returns unless supplemented with survey data.
- **PROOF:** Evacuation decisions in response to natural disasters: Insights from a large-scale social media survey (2019-2020 Australian bushfires social media survey supplementing cell location data) ([source](http://arxiv.org/abs/2008.03665v2))

### `CRISIS-076` — aerial_casualty_triage (`PRIMARY`)
- **DON'T:** NEVER deploy 3D ResNet aerial-drone action classifiers as an autonomous victim-triage gate without human verification
- **WHEN:** When estimating human damage status from overhead UAV video across urban disaster zones containing visually ambiguous postures
- **WHY:** While characteristic human actions achieve over 80% recall, damage statuses that share visually similar human actions collapse to roughly 50% recall, leaving about half of affected casualties undetected.
- **PROOF:** Estimation of Human Condition at Disaster Site Using Aerial Drone Images (3D ResNet evaluation: >80% recall on characteristic actions vs ~50% recall on similar actions) ([source](http://arxiv.org/abs/2308.04535v1))

### `CRISIS-077` — disaster_cv_evaluation (`PRIMARY`)
- **DON'T:** DO NOT accept headline >80% recall on aerial disaster-victim action classifiers as proof of uniform detection across injury classes
- **WHEN:** When benchmarking or procuring drone-based human-condition estimation pipelines for urban search and rescue
- **WHY:** High recall on distinctive gestures masks severe class-confusion degradation (~50% recall) among damage statuses with similar body actions, creating blind spots unless paired with operator inspection interfaces like VR.
- **PROOF:** Estimation of Human Condition at Disaster Site Using Aerial Drone Images (urban disaster aerial dataset showing 30-point recall drop between characteristic and similar action classes) ([source](http://arxiv.org/abs/2308.04535v1))

### `CRISIS-078` — crisis_media_monitoring (`PRIMARY`)
- **DON'T:** NEVER treat mainstream news coverage from the first 72 hours of a non-political mass-casualty incident as an unbiased factual feed
- **WHEN:** When extracting root-cause narratives or public-sentiment baselines from news streams immediately following urban disasters
- **WHY:** Even when a tragedy has no direct link to institutional politics, news outlets rapidly inject partisan framing bias within the first 72 hours, skewing causal attribution and distorting situational awareness.
- **PROOF:** Hold the Suspect! : An Analysis on Media Framing of Itaewon Halloween Crowd Crush (word-vector clustering of 10.9K articles from top 40 South Korean news providers in first 72h) ([source](http://arxiv.org/abs/2304.11666v1))

### `CRISIS-079` — post_incident_narrative_sampling (`PRIMARY`)
- **DON'T:** DO NOT sample crisis coverage from only one ideological media cluster when auditing post-disaster accountability and socioeconomic impact
- **WHEN:** When monitoring media framing across national news providers during the acute 72-hour post-incident window of a crowd disaster
- **WHY:** Ideological clusters diverge onto disjoint failure frames—conservative outlets focus on suspect identity and party responses while liberal outlets focus on government liability and low-income worker spillovers—blinding single-side monitors.
- **PROOF:** Hold the Suspect! : An Analysis on Media Framing of Itaewon Halloween Crowd Crush (10.9K-article embedding analysis contrasting conservative vs liberal coverage clusters) ([source](http://arxiv.org/abs/2304.11666v1))

### `CRISIS-145` — firefighter_smoke_reading_sizeup (`PRIMARY`)
- **DON'T:** NEVER stop reading smoke conditions after initial arrival size-up; continuously track smoke shifts throughout the entire incident.
- **WHEN:** Operating at an active structure fire after completing initial arrival assessment and exterior size-up.
- **WHY:** Fire location, fuel load, burning material composition, and travel paths evolve rapidly as compartments heat up or deplete air; freezing your assessment at arrival blinds crews to developing flashovers, backdrafts, or smoke explosions.
- **PROOF:** Matt Hinkle (Ms firet, 'The Art of Reading Smoke') stresses tracking smoke continuously across the entire duration of a structure fire rather than only on arrival to read changing fire location, fire load, burning materials, and fire travel. ([source](https://www.youtube.com/watch?v=cLBtRwJ93aQ))

### `CRISIS-147` — backdraft_smoke_and_glass_indicators (`PRIMARY`)
- **DON'T:** DO NOT breach or ventilate a structure showing dark yellowish-brown pulsing smoke and soot-stained, crackling windows without backdraft control.
- **WHEN:** Approaching a sealed compartment fire where smoke pushes and pulls around openings and glass shows heavy soot staining or heat popping.
- **WHY:** Pushing-and-pulling smoke indicates an oxygen-starved fire with abundant trapped heat and fuel actively sucking air inward; abruptly opening a door or window without cooling supplies the missing oxygen and triggers a volatile backdraft explosion.
- **PROOF:** Matt Hinkle (Ms firet, 'The Art of Reading Smoke') identifies dark yellowish-brown smoke pushing and pulling alongside smoke-stained, crackling, or popping windows as critical pre-backdraft signs of trapped heat and fuel fighting for oxygen. ([source](https://www.youtube.com/watch?v=cLBtRwJ93aQ))

### `CRISIS-026` — crowd_crush_dynamics (`ENCYC`)
- **DON'T:** NEVER misclassify or manage a high-density crowd crush as a "human stampede"
- **WHEN:** Investigating or responding to a crowd disaster where density exceeded 8 people/m²
- **WHY:** Stampedes involve voluntary flight from a perceived threat, whereas crushes immobilize people physically; mislabeling causes responders to blame panic instead of fixing inflow/bottleneck geometry.
- **PROOF:** Crowd collapses and crushes vs. human stampedes distinction in crowd-safety science. ([source](https://en.wikipedia.org/wiki/Crowd_collapses_and_crushes))

### `CRISIS-027` — crowd_crush_dynamics (`ENCYC`)
- **DON'T:** NEVER open an exterior stadium or venue gate to relieve outside crowding when it feeds directly into enclosed standing-only pens
- **WHEN:** Pre-event entry surge outside a gated perimeter connected to unmonitored, fenced interior pens
- **WHY:** Relieving upstream exterior pressure transfers an uncontrolled surge directly into downstream compartments with no lateral escape, producing fatal compressive asphyxiation.
- **PROOF:** Hillsborough disaster (1989): match commander David Duckenfield ordered Exit Gate C opened, flooding central Leppings Lane standing pens and killing 97 people (766 injured). ([source](https://en.wikipedia.org/wiki/Hillsborough_disaster))

### `CRISIS-028` — crowd_crush_dynamics (`ENCYC`)
- **DON'T:** NEVER confine high-density standing spectator crowds inside fenced terraces without seating capacity controls or front escape relief
- **WHEN:** Standing-only stadium pens bounded by perimeter fencing during high-attendance matches
- **WHY:** Perimeter fences convert normal downward/forward crowd surge into immovable wall compression, crushing front-row spectators when inflow exceeds pen capacity.
- **PROOF:** Hillsborough disaster (1989) and subsequent elimination of fenced standing terraces in favor of all-seater top-tier English stadiums. ([source](https://en.wikipedia.org/wiki/Hillsborough_disaster))

### `CRISIS-029` — crowd_crush_dynamics (`ENCYC`)
- **DON'T:** NEVER relocate a historically open, free-access mass event into a closed-off venue accessed through a single bottleneck ramp
- **WHEN:** Open-access street festival (200,000+ attendees) moved into a fenced site served by constrained ramp ingress/egress
- **WHY:** Constraining mega-event flow through an enclosed ramp mixes opposing entry/exit streams under rising density, causing fatal suffocation inside the ramp chute.
- **PROOF:** Love Parade disaster (Duisburg, 2010): first time held in a closed-off area with 200,000–1.4M attendees; 21 suffocated and 652 injured escaping an access ramp. ([source](https://en.wikipedia.org/wiki/Love_Parade_disaster))

### `CRISIS-030` — crowd_crushes (`ENCYC`)
- **DON'T:** DO NOT withhold municipal policing, crowd-management planning, and pre-deployment for a high-density mass gathering solely because it lacks an official organizer.
- **WHEN:** Unofficial street festivals or dense nightlife gatherings where multiple prior warnings indicate heavy crowd convergence without an official event organizer.
- **WHY:** When authorities defer crowd-control preparation because no official festival exists, unmanaged crowd convergence produces catastrophic density without police intervention, escalating directly into mass-casualty crowd crush.
- **PROOF:** 2022 Seoul Halloween crowd crush in Itaewon (158 immediate deaths, 196 injuries, and 4 post-event suicides totaling 162 deaths; special police task force concluded on 13 January 2023 that inadequate police and government preparation despite multiple prior warnings was the primary cause). ([source](https://en.wikipedia.org/wiki/Seoul_Halloween_crowd_crush))

### `CRISIS-031` — disaster_rescue_logistics (`ENCYC`)
- **DON'T:** NEVER assume post-tsunami search-and-rescue will operate in survivable ambient temperatures without cold-weather and snow logistics
- **WHEN:** Winter coastal disasters where flooding coincides with snowfall and freezing temperatures (0 °C / 32 °F)
- **WHY:** Freezing water and snowfall accelerate victim hypothermia and immobilize unequipped rescue teams during the critical survival window.
- **PROOF:** 2011 Tōhoku earthquake and tsunami: snowfall and 0 °C (32 °F) temperatures in Ishinomaki (the city with the most deaths) severely hindered rescue operations. ([source](https://en.wikipedia.org/wiki/2011_T%C5%8Dhoku_earthquake_and_tsunami))

### `CRISIS-032` — fire_and_gas_detection (`ENCYC`)
- **DON'T:** DO NOT leave a carbon monoxide detector in service indefinitely past its sensor's defined lifespan.
- **WHEN:** Long-term residential or building life-safety maintenance of carbon monoxide detectors and alarms.
- **WHY:** Sensor elements degrade past their defined operational lifespan, leaving occupants unprotected without alarm warning during an active CO buildup.
- **PROOF:** Carbon monoxide detector finite sensor-lifespan failure mode (CO sensors have a defined, limited lifespan and do not work indefinitely). ([source](https://en.wikipedia.org/wiki/Carbon_monoxide_detector))

### `CRISIS-033` — fire_and_gas_detection (`ENCYC`)
- **DON'T:** DO NOT rely on a passive UL 2075 CO indicator or un-sounded system detector where an audible single-station UL 2034 CO alarm is required to alert occupants directly.
- **WHEN:** Selecting CO detection hardware for occupied rooms versus central monitored building systems.
- **WHY:** Passive indicators and system devices under UL 2075 lack the standalone audible alarm function defined by UL 2034, failing to sound a direct local warning for occupants to ventilate or evacuate unless tied to an external sounder or monitoring dispatch.
- **PROOF:** UL 2034 (single-station CO alarm with sound device) vs. UL 2075 (passive indicators and system CO detectors) standard distinction. ([source](https://en.wikipedia.org/wiki/Carbon_monoxide_detector))

### `CRISIS-034` — fire_physics_and_suppression (`ENCYC`)
- **DON'T:** DO NOT assume fire classification letter designations correspond to the same combustible fuels and extinguishing agents across different territories.
- **WHEN:** Cross-border facility operations, imported fire extinguishers, or safety training spanning territories with different fire-code standards.
- **WHY:** Because letter designations differ across national or territorial standards, matching an extinguisher to a fuel class by letter alone across jurisdictions risks deploying an unsuitable extinguishing agent.
- **PROOF:** Cross-jurisdictional divergence in fire classification standards (letter designations vary between territories using different standards). ([source](https://en.wikipedia.org/wiki/Fire_classification))

### `CRISIS-035` — fire_physics_and_suppression (`ENCYC`)
- **DON'T:** DO NOT apply residential, commercial, or industrial fire-classification letter schemes and agents directly to unplanned, uncontrolled vegetation fires.
- **WHEN:** Unplanned and uncontrolled outdoor vegetation fires rather than residential, commercial, or industrial structure fires.
- **WHY:** Wildland and uncontrolled vegetation fires fall outside standard structural fire-classification systems and involve fundamentally different suppression methods.
- **PROOF:** Fire classification scope boundary (structural residential/commercial/industrial fire classes excluding unplanned uncontrolled vegetation fires). ([source](https://en.wikipedia.org/wiki/Fire_classification))

### `CRISIS-036` — hurricane_evacuation_and_surge (`ENCYC`)
- **DON'T:** NEVER assume a mandatory citywide evacuation clears 100% of residents or that levees will only overtop rather than structurally breach
- **WHEN:** Major coastal hurricane strike against engineered flood-protection systems and large urban populations
- **WHY:** Flawed floodwall designs fail catastrophically via sudden breaches rather than gentle overtopping, trapping the ~20% non-evacuated population in deep floodwaters requiring mass rescue.
- **PROOF:** Hurricane Katrina (2005): ~80% of New Orleans evacuated (~20% remained; ~60,000 Gulf Coast residents needed rescue) while >50 levee design-flaw breaches caused two-thirds of the city's 80% flooding. ([source](https://en.wikipedia.org/wiki/Hurricane_Katrina))

### `CRISIS-037` — tsunami_evacuation (`ENCYC`)
- **DON'T:** NEVER designate coastal tsunami evacuation sites inside low-lying inundation plains without elevation above extreme run-up height
- **WHEN:** Near-field megathrust tsunami (Mw 9.0–9.1) leaving only 8–10 minutes of warning before landfall
- **WHY:** Waves traveling at ~700 km/h overtop low-elevation coastal shelters up to 10 km inland within minutes, destroying supposedly safe assembly points along with evacuees inside them.
- **PROOF:** 2011 Tōhoku earthquake and tsunami: >100 designated evacuation sites were washed away in Sendai where waves penetrated up to 10 km inland at 700 km/h (up to 40.5 m in Miyako). ([source](https://en.wikipedia.org/wiki/2011_T%C5%8Dhoku_earthquake_and_tsunami))

### `CRISIS-038` — tsunami_evacuation (`ENCYC`)
- **DON'T:** NEVER deploy firefighters to manually close shoreline preventative gates after a near-field tsunami warning has been issued
- **WHEN:** 8–10 minute warning window between a major offshore earthquake and tsunami arrival
- **WHY:** Manual gate operation traps responders at the lowest shoreline elevation during the final minutes before 700 km/h wave impact, leaving zero escape margin.
- **PROOF:** 2011 Tōhoku earthquake and tsunami: 284 firefighters died while attempting to close preventative fire gates ahead of the incoming wave. ([source](https://en.wikipedia.org/wiki/2011_T%C5%8Dhoku_earthquake_and_tsunami))

### `CRISIS-039` — venue_fire_egress (`ENCYC`)
- **DON'T:** NEVER permit venue occupancy to exceed legal capacity limits during peak events or holidays
- **WHEN:** Holiday or peak-demand indoor gatherings (>2x rated egress capacity)
- **WHY:** Egress width and evacuation time scale poorly under >2x load, guaranteeing occupants are overtaken by smoke and flame before exiting.
- **PROOF:** Cocoanut Grove fire (1942): Thanksgiving weekend attendance exceeded twice legal capacity, contributing to 492 deaths. ([source](https://en.wikipedia.org/wiki/Cocoanut_Grove_fire))

## Tier B — Behavioral, Cognitive & Social Mechanics (8)

### `CRISIS-047` — abm_social_communication_omission (`PRIMARY`)
- **DON'T:** NEVER model pedestrian crowd evacuations using only physical collision-avoidance rules while omitting inter-agent communication channels and social-connection strength.
- **WHEN:** When designing or calibrating agent-based evacuation simulations for human crowds reacting to evolving hazards or emergency alerts.
- **WHY:** In a systematic review of 70 evacuation ABM papers, reducing interactions to basic collision avoidance omits social influence, group ties, and information propagation (spatial trails/radii, social networks, and external alerts—present in only 17/70 models), distorting the core evacuation variables that depend on how evacuees exchange and act on hazard information.
- **PROOF:** Agent-based models of social behaviour and communication in evacuations: A systematic review (arXiv:2310.15761v1), reviewing 70 evacuation ABM studies of which only 17 modeled inter-agent communication. ([source](http://arxiv.org/abs/2310.15761v1))

### `CRISIS-052` — crisis_media_framing_polarization (`PRIMARY`)
- **DON'T:** NEVER treat mainstream news coverage in the first 72 hours after an apolitical mass-casualty crowd crush as neutral situational reporting or unified root-cause attribution.
- **WHEN:** When ingesting early news feeds (<=72 hours post-incident) for crisis situational awareness, root-cause triage, or automated NLP monitoring after an urban crowd disaster.
- **WHY:** Word-vector embedding and clustering of 10,900 articles across 40 major outlets after the Itaewon Halloween Crowd Crush proved that even when a tragedy has no direct link to institutional politics, early reporting immediately splits along partisan frames—conservative outlets fixating on suspect identity and party responses while liberal outlets emphasize government liability and low-income worker impacts.
- **PROOF:** Hold the Suspect! : An Analysis on Media Framing of Itaewon Halloween Crowd Crush (arXiv:2304.11666v1), analyzing 10.9K articles from South Korea's top 40 news providers within 72 hours of the Itaewon crowd crush. ([source](http://arxiv.org/abs/2304.11666v1))

### `CRISIS-054` — vr_fire_evacuation_validity_gap (`PRIMARY`)
- **DON'T:** DO NOT treat audiovisual-only Virtual Environment (VE) fire evacuation trials as behaviorally valid proxies for real-world urgency or pre-evacuation actions.
- **WHEN:** When using Virtual Environments (VEs) to predict human pre-evacuation timelines, urgency perception, or safety-training compliance during building fires.
- **WHY:** In a controlled N=43 office fire VE study, removing thermal and olfactory cues produced significant differences in perceived urgency relative to multisensory simulations, and even multisensory VE participants exhibited behavioral deviations from real-world expectations in pre-evacuation actions, risking misapplication if VE timings are taken at face value.
- **PROOF:** The Heat is On: Exploring User Behaviour in a Multisensory Virtual Environment for Fire Evacuation (arXiv:1902.04573v1), a comparative N=43 office fire evacuation study across audiovisual-only and thermal/olfactory VE conditions. ([source](http://arxiv.org/abs/1902.04573v1))

### `CRISIS-040` — crisis_psychology (`ENCYC`)
- **DON'T:** NEVER broadcast an emergency request for help to an undifferentiated crowd without pointing to and assigning one named individual
- **WHEN:** Ambiguous emergency or shared operational task in the presence of multiple bystanders or group members
- **WHY:** Diffusion of responsibility and ambiguity reinforce mutual denial, causing each member of the group to shrink back and assume someone else will act.
- **PROOF:** Bystander effect (Genovese effect): laboratory and field findings show single assigned individuals respond positively whereas groups exhibit weak responsibility. ([source](https://en.wikipedia.org/wiki/Bystander_effect))

### `CRISIS-041` — crisis_psychology (`ENCYC`)
- **DON'T:** NEVER rely on passive, group-wide upward reporting in hierarchical teams for safety concerns or anomaly warnings
- **WHEN:** Hierarchical organizations or operations crews where multiple subordinates observe hazards simultaneously
- **WHY:** Diffusion of responsibility suppresses individual escalation to leadership, leaving managers blind to mounting operational threats.
- **PROOF:** Bystander effect in workplace settings: subordinates refrain from informing managers regarding concerns, ideas, and opinions when responsibility is diffused across a group. ([source](https://en.wikipedia.org/wiki/Bystander_effect))

### `CRISIS-042` — crisis_psychology (`ENCYC`)
- **DON'T:** NEVER issue disaster threat warnings assuming the public will take immediate protective action on first notice
- **WHEN:** Sudden-onset disasters, evacuation alerts, or escalating threat warnings affecting general populations
- **WHY:** Roughly 80% of recipients minimize or disbelieve the warning and underestimate both timing and severity, delaying evacuation until escape routes fail.
- **PROOF:** Normalcy bias ("negative panic" / ostrich effect / analysis paralysis): ~80% of people reportedly display normalcy bias during a disaster. ([source](https://en.wikipedia.org/wiki/Normalcy_bias))

### `CRISIS-043` — incident_accountability (`ENCYC`)
- **DON'T:** NEVER blame crowd disaster casualties on spectator hooliganism or drunkenness before auditing organizer and police crowd-control decisions
- **WHEN:** Post-disaster communications following a multi-fatality crowd crush involving police or event management
- **WHY:** Blame-shifting narratives distort official inquiries, delay structural safety reforms (such as eliminating fenced pens), and shield negligent command decisions.
- **PROOF:** Hillsborough disaster (1989) & Taylor Report (1990): South Yorkshire Police fed false hooliganism/drunkenness stories to press, obscuring SYP crowd-control failure as main cause. ([source](https://en.wikipedia.org/wiki/Hillsborough_disaster))

### `CRISIS-044` — triage_and_incident_command (`ENCYC`)
- **DON'T:** DO NOT rely on unstructured provider opinion instead of measurable trauma scoring systems when rationing care during mass-casualty triage.
- **WHEN:** Mass-casualty rationing decisions where providers must weigh likelihood of death, treatment efficacy, remaining lifespan, ethics, and religion simultaneously.
- **WHY:** General clinical opinion cannot consistently arbitrate those simultaneous, contradictory objectives, turning triage into a highly subjective process rather than reproducible, measurable prioritization.
- **PROOF:** Subjective vs. metric-based triage divergence in mass-casualty medicine (contradictory balancing of death likelihood, treatment efficacy, remaining lifespan, ethics, and religion). ([source](https://en.wikipedia.org/wiki/Triage))
