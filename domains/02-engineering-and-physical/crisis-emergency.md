# Emergency Response & Crowd Physics (`106` walls · `13` code-provable [12.3%] · `93` informal-only · `26` Diamond S3)

> Crowd-crush shockwaves, normalcy bias, flashover/backdraft & grease fires  
> Pillar: [Engineering, Hardware & Physical World](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (70)

### `CRISIS-174` — rocof_and_ufls_coordination (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER rely on standard Under-Frequency Load Shedding (UFLS) relays alone when post-separation Rate of Change of Frequency exceeds 3 Hz/s in low-inertia grids
- **WHEN:** High non-synchronous generation penetration coincides with heavy interconnector imports into a potentially islandable region
- **WHY:** With low rotational inertia, a sudden import loss drives frequency through UFLS trip bands faster than relay measurement windows and circuit-breaker opening times, reaching generator under-frequency trip points before load is shed.
- **PROOF:** AEMO Update Report - Black System Event in South Australia on 28 September 2016 (Oct 19, 2016; 900 MW Heywood loss collapsed SA frequency faster than UFLS could act; SA Regulation 88A on Oct 12, 2016 forced ElectraNet/AEMO to cap interconnector flows to keep RoCoF <= 3 Hz/s) ([source](http://pfbach.dk/firma_pfb/references/aemo_sa_blackout_update_report_19_october_2016.pdf))

### `CRISIS-086` — responder_injury_liability_risk (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on third-party premises-liability tort recovery to compensate firefighters injured by property hazards encountered while fighting an active fire.
- **WHEN:** When a firefighter suffers an injurious fall or structural accident on commercial premises while responding to a fire alarm.
- **WHY:** Under the common-law fireman's rule, professional emergency responders are barred as a matter of law from recovering civil tort damages from property owners for hazards inherent to emergency response, leading appellate courts to overturn even substantial plaintiff jury verdicts.
- **PROOF:** Hart v. Shastri Narayan Swaroop, Inc. (Md. 2005), quoting Shastri Narayan Swaroop, Inc. v. Hart, 158 Md.App. 63, 854 A.2d 269 (2004) — intermediate appellate court reversed a $454,396.43 jury verdict for injured firefighter Jonathan D. Hart under the fireman's rule. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-087` — ignition_source_enclosure_sealing (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER operate high-heat projection or optical equipment carrying combustible media inside a darkened booth without physical screening against phototactic insects.
- **WHEN:** When auditorium lights are extinguished and bright projector lamps illuminate an enclosed booth containing combustible film or strip media.
- **WHY:** Light-attracted hard-shelled insects drawn into the booth can enter the aperture plate, knock moving combustible film off its drive sprocket, and force the film directly against projection heat, consuming hundreds of feet of film in flames within two minutes even with new film and competent operators.
- **PROOF:** West v. Seigle Theatre (La. Ct. App. 1940) — a hard-shelled bug entered the dark Monroe theatre booth and aperture plate, derailing new film off the sprocket into projector heat and burning 200 feet of film in under two minutes. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-094` — medical_evacuation_erisa_liability (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume ERISA preemption shields employers or global medical assistance contractors from malpractice liability during evacuations.
- **WHEN:** When an employer or emergency assistance vendor (such as International SOS) provides medical care under an ERISA plan.
- **WHY:** ERISA preempts only claims based on administrative benefit decisions or requiring ERISA plan interpretation; state-law medical malpractice claims against the employer and assistance contractor survive summary judgment.
- **PROOF:** Nga Bui v. American Telephone & Telegraph Co., Lucent Technologies, Inc., and International SOS Assistance, Inc., 310 F.3d 1143 (9th Cir. 2002) (reversing summary judgment on malpractice claims against Lucent and SOS). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-096` — hazmat_tank_car_stabilization_liability (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat dropping a derailed hazmat tank car during post-evacuation stabilization as immunized by the firefighter's duty-of-care bar.
- **WHEN:** When remediation crews stabilize a derailed toxic tank car later in the day while a responder acts as site liaison.
- **WHY:** Dropping a derailed tank car and releasing methyl chloride is subsequent operational negligence distinct from causing the initial derailment, making the Fireman's Rule inapplicable as a legal defense.
- **PROOF:** Guadagno v. Baltimore & Ohio Railroad (N.Y. App. Div. Nov. 15, 1989) (holding Fireman's Rule inapplicable to hazard caused when derailed tank car fell to the ground during stabilization, releasing methyl chloride). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-104` — medical_evacuation_erisa_liability (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on ERISA preemption to insulate emergency medical assistance contractors or employers from state-law medical malpractice claims.
- **WHEN:** When an emergency assistance provider (such as International SOS) or employer renders or directs clinical medical care or evacuation decisions for an employee covered under an ERISA benefit plan.
- **WHY:** ERISA preempts only claims challenging administrative benefit decisions or requiring interpretation of the ERISA plan; claims asserting medical malpractice that do not require plan interpretation survive preemption and proceed on the merits.
- **PROOF:** Nga Bui v. American Telephone & Telegraph Co., 310 F.3d 1143 (9th Cir. Nov. 15, 2002), reversing summary judgment on medical malpractice claims against Lucent Technologies and International SOS Assistance, Inc. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-107` — emtala_emergency_screening_liability (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume that dismissal of an EMTALA stabilization claim defeats a parallel EMTALA medical screening claim or removes supplemental state tort claims from federal court.
- **WHEN:** When an emergency room treats a severe trauma arrival (such as a patient with multiple gunshot wounds) and faces concurrent 42 U.S.C. § 1395dd screening, stabilization, and state-law malpractice claims.
- **WHY:** EMTALA screening and stabilization duties are legally independent; even after a court dismisses the stabilization claim, factual disputes over the adequacy of ER screening defeat summary judgment on the screening claim and sustain federal supplemental jurisdiction over territorial/state tort claims.
- **PROOF:** Adams-Erazo v. Hospital San Gerardo (D.P.R. July 24, 2015), denying summary judgment on plaintiffs' EMTALA screening claim and retaining Puerto Rico Civil Code arts. 1802-1803 tort claims despite prior dismissal of the EMTALA stabilization claim (Docket No. 47). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-112` — radiological_tort_dose_causation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume proof of government negligence in radiological evacuation and decontamination establishes FTCA wrongful-death liability without sufficient individual dose-causation proof.
- **WHEN:** Federal Tort Claims Act wrongful-death suits alleging cancer (leukemia four years post-exposure) from low measured fallout doses after an adjudicated negligent evacuation.
- **WHY:** Despite finding the Government negligent in Area 12 evacuation and worker decontamination, the district court entered judgment for the United States on January 20, 1983 because estimated maximum doses of 0.42 rem (Roberts) and 0.08 rem (Nunamaker) did not prove causation of their leukemias, and plaintiffs' subsequent 1984 motion to reopen the 1979 trial record for additional evidence was denied.
- **PROOF:** Dorothy Roberts, et al. v. United States; Louise Nunamaker v. United States, 887 F.2d 899 (9th Cir. Oct. 18, 1989) (0.42 rem and 0.08 rem causation ruling) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-113` — disaster_assistance_site_immunity (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT expect premises-injury tort recovery against the State for injuries sustained at a state-designated post-hurricane disaster assistance application center.
- **WHEN:** Post-hurricane disaster relief operations (Hurricane Gustav aftermath) where state social services direct assistance applications at a designated third-party building and parking lot.
- **WHY:** Under the Louisiana Homeland Security and Emergency Assistance and Disaster Act (La. R.S. 29:735 A(1)), directing the public disaster-assistance application process in a designated former commercial building and parking lot constitutes immunized "emergency preparedness activities," requiring dismissal with prejudice of personal-injury claims against the State on an exception of no cause of action.
- **PROOF:** Lyons v. Terrebonne Parish Consolidated Government, 68 So.3d 1180 (La. Ct. App. June 10, 2011) (affirming dismissal with prejudice under La. R.S. 29:735 A(1)) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-114` — maritime_medevac_stretcher_liability (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume shipboard medical personnel wearing crew uniforms during a helicopter medical evacuation are legally treated as carrier employees rather than independent contractors.
- **WHEN:** Shipboard medical emergencies requiring infirmary care, stretcher immobilization by onboard nurses on physician orders, and medical helicopter evacuation to shore.
- **WHY:** Even when an onboard physician and two nurses wear crew uniforms while preparing an 84-year-old passenger with right-leg numbness on a stretcher for helicopter evacuation to the Dominican Republic, maritime passenger ticket contracts include "Relationship with Service Providers" terms (Clause 4(b)) classifying onboard medical personnel as independent contractors to block carrier vicarious liability.
- **PROOF:** Peterson v. Celebrity Cruises, Inc., 753 F. Supp. 2d 1245 (S.D. Fla. Nov. 30, 2010) (MS Celebrity Solstice Clause 4(b)) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-133` — fire_code_preemption (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER adopt or enforce city or county building standards for fire and panic safety that are more stringent than California State Fire Marshal standards.
- **WHEN:** When a California city or county drafts or amends local building standards for fire and panic safety under State Housing Law §§ 17922, 17958.5, and 17958.7.
- **WHY:** California statutory preemption reserves statewide uniformity for fire and panic safety building standards; local ordinances imposing stricter construction rules exceed municipal authority under §§ 17922, 17958.5, and 17958.7 and are legally unenforceable.
- **PROOF:** California Attorney General Opinion No. 88-904 (Sept. 14, 1989), advising State Fire Marshal James F. McMullen that cities and counties may not adopt fire and panic safety building standards stricter than State Fire Marshal standards. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-134` — fire_district_rulemaking (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT promulgate fire protection district prevention codes or regulations setting building standards for fire and panic safety stricter than the State Building Standards Code.
- **WHEN:** When a special fire protection district attempts to tighten building-level fire or panic safety standards through a local fire prevention code.
- **WHY:** Even dedicated fire protection districts lack authority to supersede the State Building Standards Code with stricter building standards for fire and panic safety, invalidating district-level code mandates during enforcement or permitting.
- **PROOF:** California Attorney General Opinion No. 88-904 (Sept. 14, 1989), concluding that a fire protection district may not adopt a fire prevention code or regulations with fire and panic safety building standards stricter than the State Building Standards Code. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-135` — high_rise_evacuation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER initiate an unverified high-rise stairwell evacuation from upper floors solely upon hearing sirens and seeing fire engines outside when corridor smoke is distant and non-obscuring.
- **WHEN:** When high-rise occupants on upper floors detect exterior fire apparatus and light-to-medium non-obscuring smoke ~180 feet down a corridor without checking with building management.
- **WHY:** Sprinting down dozens of stairwell flights during a localized, fire-department-contained incident where defend-in-place is confirmed exposes occupants to severe exertion and vascular injuries such as phlebitis while remaining in place would cause zero harm.
- **PROOF:** Taieb v. Hilton Hotels Corp. (N.Y. App. Term, reversing Apr. 4, 1985 judgment): 38th-floor guests evacuated without checking with management despite non-obscuring smoke 180 feet away; fire department confirmed evacuation was unnecessary and no other guests were injured. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-148` — ventilation_limited_quiet_building_trap (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a sealed building with minimal smoke, no visible window flames, and no audible roar contains a small or dying fire.
- **WHEN:** Arriving at a tightly sealed, well-insulated, or renovated structure where an interior fire has burned undetected and depleted oxygen.
- **WHY:** In an airtight compartment, flames shrink or vanish as oxygen runs out while furnishings continue pyrolyzing into >10% unburned fuel gas; the building can stop pushing smoke almost completely while holding an explosive heat-and-fuel load waiting for air.
- **PROOF:** The Fire Code ('How Flashover and Backdraft Actually Work') cites the March 28, 1994 Lower Manhattan (62 West/Watt Street) apartment fire, which showed only chimney sparks and light smoke for over an hour before erupting when forced. ([source](https://www.youtube.com/watch?v=z2SsPucJ4D4))

### `CRISIS-149` — flashover_vs_backdraft_regime_diagnosis (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER apply flashover ventilation assumptions to a quiet, oxygen-starved compartment; determine whether the room is missing heat or missing air.
- **WHEN:** Evaluating tactical ventilation and entry options on a compartment fire before forcing doors or breaking windows.
- **WHY:** Flashover and backdraft are physical opposites: flashover already has fuel and air and waits for heat, whereas backdraft already has fuel and heat and waits solely for air—so ventilating a backdraft-primed room supplies the exact missing piece for a blast.
- **PROOF:** The Fire Code ('How Flashover and Backdraft Actually Work') contrasts US compartment burn physics and the 1994 Lower Manhattan fire to show flashover waits on heat while backdraft waits exclusively on air. ([source](https://www.youtube.com/watch?v=z2SsPucJ4D4))

### `CRISIS-151` — delayed_backdraft_gravity_current_trap (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat a breached compartment as safe just because no explosion occurs in the first 10 to 50 seconds after opening the door.
- **WHEN:** Standing in or advancing through a newly opened doorway into a dark, smoke-charged, oxygen-starved room when nothing immediately ignites.
- **WHY:** Cold incoming air travels across the floor as a dense gravity current beneath hot smoke, mixing at the boundary; in real-furniture tests, that air river can take most of a minute to reach an ignition source hot enough to detonate a delayed backdraft.
- **PROOF:** The Fire Code ('How Flashover and Backdraft Actually Work') cites Berkeley's 28 backdraft chamber tests (4x8 ft) and full-furniture lab burns where delayed ignition took from a few seconds up to most of a minute after door opening. ([source](https://www.youtube.com/watch?v=z2SsPucJ4D4))

### `CRISIS-166` — crowd_pressure_relief (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER open a perimeter bypass gate to relieve an external turnstile crush without first sealing or redirecting the interior corridor feeding already-full central pens.
- **WHEN:** Relieving severe ingress congestion outside compartmentalized, fenced stadium terraces or event pens.
- **WHY:** Dumping an unthrottled external crowd onto an unmarshaled inner concourse channels thousands down the most direct straight-line tunnel into center pens already at saturation, converting an external queue problem into an inescapable internal crush.
- **PROOF:** 1989 Hillsborough Disaster IOPC/Operation Resolve Report Ch. 4: at 2:52 p.m., Gate C opened for more than four minutes without orders to close the central West Stand tunnel, admitting 2,000+ Liverpool supporters onto an unstaffed inner concourse straight into overcrowded Pens 3 and 4. ([source](https://www.policeconduct.gov.uk/hillsborough-report/chapter-4/second-opening-gate-c))

### `CRISIS-169` — underwater_body_recovery_forensics (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT diagnose arterial gas embolism or DCS solely from intravascular autopsy bubbles without ligating neck vessels, opening chest cavities underwater, and testing ventricular gas O2 composition.
- **WHEN:** Performing forensic post-mortem examinations and equipment/computer reconstructions on deceased compressed-gas or rebreather divers.
- **WHY:** Dissolved inert gas coming out of solution post-mortem plus decomposition produces widespread N2/CO2 bubbles indistinguishable visually from AGE/DCS, while fatal cardiac dysrhythmias and CCR gas-chemistry errors (hypoxia/hyperoxia/hypercapnia) leave no anatomical signature on standard drowning autopsies.
- **PROOF:** The June 18, 2014 DAN/UHMS Medical Examination of Diving Fatalities Symposium (Denoble 2015 / Caruso Autopsy Protocol) documents experienced pathologists repeatedly misattributing post-mortem off-gassing bubbles (low O2, mostly N2/CO2) to AGE/DCS unless neck vessels are tied pre-craniotomy and left-vs-right ventricular gas O2 ratios are measured, while SCD arrhythmias (CAD + LVH) leave zero visible autopsy trace and get misclassified as drowning. ([source](https://dan.org/health-medicine/health-resource/health-safety-guidelines/medical-examination-of-diving-fatalities/))

### `CRISIS-173` — gas_electric_interdependency_load_shed (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER include natural gas wellheads, gathering facilities, or electric-driven midstream compressor stations on firm load-shedding circuits
- **WHEN:** Grid balancing authorities execute manual firm load shedding or Energy Emergency Alert rolling blackouts in regions reliant on gas-fired generation
- **WHY:** De-energizing gas extraction and pipeline compression triggers a self-reinforcing death spiral that depressurizes fuel headers and starves remaining gas-fired power plants, turning controlled load shed into uncontrolled generation loss.
- **PROOF:** FERC-NERC-Regional Entity Final Report on February 2021 Cold Weather Outages (Winter Storm Uri, ERCOT 20,000 MW rolling blackouts affecting >4.5M people; 21.5% of gas production declines caused by power losses at midstream/wellhead/gathering facilities; 58% of affected generators were gas-fired) ([source](https://www.spp.org/documents/66475/ferc%20nerc%20memo%20freeze%20release%20final%20111621.pdf))

### `CRISIS-157` — bess_post_suppression_entry (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT open sealed BESS container doors after a clean-agent discharge or thermal alarm without exterior gas monitoring and thermal imaging
- **WHEN:** Emergency responders or technicians approach an enclosed BESS container following smoke, thermal alarm, or clean-agent activation
- **WHY:** Without visible external flame, an airtight sealed enclosure can hold a stagnant, fuel-rich cloud of pyrolysis gases (H2, CO, CH4); opening the door introduces ambient oxygen that sweeps the cloud through the flammable envelope and ignites immediately.
- **PROOF:** NFPA and APS post-incident findings from the April 19, 2019 McMicken BESS disaster showed emergency responders opening the sealed container door hours after Novec 1230 discharge admitted fresh oxygen into accumulated flammable gases, causing an instantaneous deflagration injuring four firefighters (nfpa.org). ([source](https://www.nfpa.org/news-blogs-and-articles/nfpa-journal/2021/07/26/ess))

### `CRISIS-007` — extreme_weather_design_margins (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT cap critical facility flood design margins at the 500-year flood mark or estimate site inundation depth using simplified local rainfall-to-depth rules of thumb.
- **WHEN:** Forecasting pre-storm flood impacts or setting elevation safety margins for critical chemical safeguards during extreme rainfall events.
- **WHY:** Naive rainfall-depth heuristics fail to model broader watershed/drainage accumulation, and capping engineering margins at the 500-year level leaves critical equipment submerged when extreme storms exceed that mark by 30+ inches.
- **PROOF:** US CSB Arkema Crosby (2017) investigation: Crosby staff estimated that 40 inches of Hurricane Harvey rain would produce only 1 to 2 feet of water on site (level with generator pads), and the facility's design margin stopped at the 500-year flood level, yet Harvey's water rose 30 inches above the 500-year mark. ([source](https://www.youtube.com/watch?v=vp7-WBJ4Vpg))

### `CRISIS-083` — fire_apparatus_resource_allocation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER issue an administrative fire-department directive taking chartered fire companies out of service to offset an exhausted overtime budget without legislative council approval.
- **WHEN:** When a municipal fire department faces scheduled manpower shortages (e.g., 14 or 18 firefighters short) and depleted overtime accounts ahead of a high-activity holiday weekend.
- **WHY:** Reducing active engine or ladder companies below statutory city-charter minimums triggers judicial injunctive relief for irreparable harm because fewer companies lengthen response times, escalating fire severity, flashover probability, and civilian and firefighter casualties.
- **PROOF:** Donnelly v. Griffin (N.Y. Sup. Ct. 1992) — court continued a CPLR 7502(c) temporary restraint blocking Buffalo Fire Commissioner Paul Shanks' May 19, 1992 directive to close up to two companies below Buffalo City Charter § 263 levels (25 engines, 13 ladders). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-088` — assembly_fire_stampede_dynamics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume an enclosed-booth equipment fire extinguished within two minutes will prevent patron stampede injuries in a darkened auditorium.
- **WHEN:** When flames flare from a projection booth or backstage equipment in a darkened, crowded theatre with balcony seating.
- **WHY:** Even before flames exit the booth ports or cause structural damage, a single vocal alarm of "Fire!" from visible flaring triggers an immediate, self-reinforcing patron stampede toward exits in the dark, causing crush and trampling injuries independent of fire spread.
- **PROOF:** West v. Seigle Theatre (La. Ct. App. 1940) — although the projection-booth film fire was extinguished within two minutes and may not have extended through the port, cries of "Fire!" triggered a balcony patron stampede injuring the plaintiff. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-090` — responder_injured_on_duty_exclusivity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT expect to bypass statutory injured-on-duty benefit caps by suing municipal public-safety leadership for negligent tactical crowd-control deployment.
- **WHEN:** When a municipal police officer or emergency responder sustains work-related melee injuries while dispersing a hostile crowd and receives statutory IOD benefits.
- **WHY:** Statutory injured-on-duty (IOD) compensation schemes operate as the exclusive remedy against the city and public-safety officials for on-duty deployment injuries, resulting in summary judgment dismissing negligence damages suits.
- **PROOF:** Kaya v. Partington (R.I. 1996) — summary judgment for the City of Providence, Public Safety Commissioner Partington, and Police Chief Gannon was affirmed after Sgt. Kaya received IOD benefits under G.L. 1956 ch. 19, title 45. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-091` — fire_investigation_scene_handoff (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER leave an extinguished structure-fire scene before cause-and-origin is determined without a formal transfer of scene custody to incoming fire-marshal or police investigators.
- **WHEN:** During multi-agency post-extinguishment fire investigations spanning local volunteer departments, municipal chiefs, and state fire-marshal or state-police lab personnel arriving hours later.
- **WHY:** If the initial incident commander leaves after a brief walkthrough without formally turning over scene custody while firefighters remain on site, defendants gain grounds to challenge subsequent warrantless cause-and-origin searches as unconstitutional under the Fourth Amendment.
- **PROOF:** Null v. State, 690 N.E.2d 758 (Ind. Ct. App. 1998) — Arcadia Fire Chief Bangle summoned State Fire Marshal investigator Bill Tuck nearly seven hours after the 4:00 a.m. extinguishment, did not turn over the scene, and departed before cause-and-origin was determined, triggering a Fourth Amendment suppression appeal. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-095` — hazmat_responder_hazard_disclosure (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER withhold chemical-hazard warnings from police or emergency liaisons on the assumption that the Fireman's Rule bars all claims.
- **WHEN:** When municipal police or emergency personnel supervise evacuations or act as cleanup liaisons at hazmat wrecks.
- **WHY:** While Santangelo v. State of New York bars claims for negligence in causing a train derailment, it does not preclude claims for negligently failing to warn on-scene responders of toxic methyl chloride hazards.
- **PROOF:** Guadagno v. Baltimore & Ohio Railroad (N.Y. App. Div. Nov. 15, 1989), citing Santangelo v. State of New York, 71 NY2d 393, and Benjamin v. Sodus Cold Stor. Co., 149 AD2d 937 (Town of Hamburg methyl chloride derailment). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-097` — multi_phase_exposure_evidentiary_preclusion (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT commingle Phase-1 evacuation and Phase-2 cleanup hazmat duties without phase-isolated exposure proof before litigation.
- **WHEN:** When a responder works both an initial chemical evacuation and a later stabilization release, and disputes sole second-phase injury.
- **WHY:** Refusing to stipulate that injury came solely from the later tank-car drop while fearing the defense will prove evacuation-phase exposure can trigger a court order barring both parties from proving evacuation exposure.
- **PROOF:** Guadagno v. Baltimore & Ohio Railroad (N.Y. App. Div. Nov. 15, 1989) (after plaintiff refused to stipulate only the tank-car drop caused injury, trial court precluded either party from submitting proof of evacuation-phase exposure). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-098` — statutory_responder_remedy_retroactivity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on newly enacted statutory Fireman's Rule exceptions to cover responder injuries from disasters predating the legislation.
- **WHEN:** When litigating or reserving liability for emergency responder exposures that occurred prior to statutory reform.
- **WHY:** Even remedial statutes such as NY General Municipal Law § 205-e create a new cause of action and are non-retroactive absent clear legislative intent, leaving older responder claims uncovered.
- **PROOF:** Guadagno v. Baltimore & Ohio Railroad (N.Y. App. Div. Nov. 15, 1989), citing Matter of Deutsch v. Catherwood, 31 NY2d 487 (holding General Municipal Law § 205-e inapplicable to October 31, 1981 derailment). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-099` — high_rise_vertical_smoke_shaftways (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a localized ground-floor utility fire will spare high-rise upper floors when the space contains vertical chute shafts.
- **WHEN:** When fire breaks out in a lobby utility room housing linen and wastepaper chute shaftways in a tall hotel.
- **WHY:** Even a minor, quickly extinguished utility-room fire with minimal structural damage vents light-to-medium smoke vertically through linen and wastepaper chute shaftways onto upper floors.
- **PROOF:** Taieb v. Hilton Hotels Corp. (N.Y. App. Term July 18, 1986) (lobby utility-room fire in linen and wastepaper chute shaftway caused light-to-medium smoke on upper floors up to the 38th floor with minimal building damage). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-101` — high_rise_defend_in_place_liability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT order an unnecessary full high-rise evacuation over a localized fire out of fear that defending in place creates strict liability.
- **WHEN:** When a building fire is localized and extinguished without injuring occupants and firefighters confirm no evacuation.
- **WHY:** Hotelkeepers are not absolute insurers of guest safety; when fire command confirms evacuation is unnecessary and egress corridors remain passable, non-evacuation does not establish tort liability.
- **PROOF:** Taieb v. Hilton Hotels Corp. (N.Y. App. Term July 18, 1986) (dismissing complaint and reversing $170,000 jury verdict after fire department confirmed hotel's decision that evacuation was unnecessary and no other guests were injured). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-102` — pyrotechnic_crowd_ritual_burn_zone (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER enter or invite crowds into the embers of a newly toppled wooden effigy expecting event promoters to owe a tort duty for burn hazards.
- **WHEN:** When festival attendees approach the flames immediately after a 60-foot wooden sculpture topples to toss combustibles.
- **WHY:** Tripping near hot collapsed debris drops participants directly into active flames, and California's primary assumption of risk doctrine eliminates the promoter's duty of care even for repeat attendees.
- **PROOF:** Beninati v. Black Rock City, LLC, 175 Cal.App.4th 650 (Cal. Ct. App. 2009) (affirming summary judgment against three-time Burning Man attendee burned after tripping into remnants of 60-ft effigy while depositing mementos). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-103` — nuclear_emergency_planning_governance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER attempt via municipal town-meeting vote to require voter pre-approval before local officials implement a state-approved nuclear emergency response plan.
- **WHEN:** When a state civil defense statute (such as NH RSA 107-B:1) mandates that the state agency initiate and carry out a nuclear emergency response plan in cooperation with affected local government units.
- **WHY:** Town-meeting articles barring selectmen or municipal departments from implementing or promoting state-approved evacuation plans exceed statutory town-meeting authority and are legally void, failing to block state-local emergency preparedness cooperation.
- **PROOF:** Vernet v. Town of Exeter (Supreme Court of New Hampshire, Dec. 30, 1986), affirming invalidation of 1983 and 1984 Exeter town meeting articles restricting selectmen from implementing a Seabrook NERP. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-105` — nuclear_emergency_facility_siting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER plan or request a regulatory exemption to locate a nuclear plant's Emergency Operations Facility (EOF) at corporate headquarters 125 air miles away.
- **WHEN:** When establishing off-site emergency response facilities for a commercial nuclear power plant regulated by the NRC under the Energy Reorganization Act of 1974 (42 U.S.C. § 5841).
- **WHY:** NRC regulations require a near-site EOF within prescribed distance limits to ensure public safety; siting the EOF 125 air miles away at corporate general offices far exceeds permitted distances and results in NRC denial of an exemption.
- **PROOF:** Duke Power Co. v. U.S. Nuclear Regulatory Commission, 770 F.2d 386 (4th Cir. June 24, 1985), recording the NRC's denial of Duke's exemption request to place Oconee Nuclear Plant's EOF at Charlotte corporate offices 125 air miles away. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-109` — maritime_medical_evacuation_coverage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on supplemental cruise travel-insurance policies to guarantee foreign medical evacuation beyond the nearest adequate hospital or low fixed dollar caps.
- **WHEN:** International cruise passengers carrying excess emergency assistance policies (such as "Love Boat Care" administered via AIAS) who require urgent medical care in a foreign port like Bombay, India.
- **WHY:** The policy capped emergency evacuation at $25,000 strictly "to the nearest hospital where appropriate medical treatment can be obtained," capped illness expenses at $10,000 and hospital admission advances at $1,000, and included a Description of Coverage caveat stating that "problems of distance, information and communications make it impossible" for the insurer or assistance provider to guarantee performance—preceding district-court summary judgment dismissal of the passenger's tort and contract claims.
- **PROOF:** Morris v. Princess Cruises, Inc., Ninth Circuit (Jan. 10, 2001) ("Love Boat Care" policy limits and Description of Coverage caveat) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-110` — er_triage_staffing_ergonomics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT reassign post-cervical-fusion emergency nurses to full-time ER triage as a sedentary accommodation when triage entails high-volume charting and wheelchair handling.
- **WHEN:** Hospital emergency department staffing where an RN with prior work-related neck injuries and two cervical fusions is transitioned to full-time triage duty.
- **WHY:** While ER triage avoids heavy floor-nursing lifting, completing paperwork for approximately 60 patients daily imposes intense repetitive writing loads—followed here by chronic right wrist and thumb pain and a fibromyalgia diagnosis—and the active triage environment still exposed the nurse to pushing a wheelchair, resulting in a subsequent September 16, 1998 injury.
- **PROOF:** Satilla Regional Medical Center v. Corbett, 562 S.E.2d 751, 254 Ga. App. 576 (Ga. Ct. App. Mar. 12, 2002) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-115` — evacuation_contract_pleading_completeness (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT plead the absence of an independent-contractor disclaimer for medical evacuation staff by attaching only selected pages of a passenger ticket contract.
- **WHEN:** Opposing a Rule 12 motion to dismiss in a maritime medical-evacuation injury suit by alleging the cruise ticket contract omitted independent-contractor language.
- **WHY:** When the plaintiff attached only two pages of the cruise ticket contract to support his allegation that medical staff were not designated as independent contractors, the carrier countered on its motion to dismiss by submitting the complete contract containing Section 4(b) ("Relationship with Service Providers"), immediately defeating the selective-excerpt premise.
- **PROOF:** Peterson v. Celebrity Cruises, Inc., 753 F. Supp. 2d 1245 (S.D. Fla. Nov. 30, 2010) (D.E. 4-1 two-page attachment vs. full contract Clause 4(b)) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-116` — nuclear_evacuation_plan_procurement (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume statutory language requiring state emergency planning "in cooperation with affected local units of government" grants towns pre-contract hearings or vendor-selection vetoes.
- **WHEN:** State civil defense agency contracting engineering firms to draft a 10-mile nuclear emergency evacuation plan funded via Public Utilities Commission cost assessments.
- **WHY:** The New Hampshire Supreme Court affirmed PUC cost assessments against Public Service Company of New Hampshire under RSA chapter 107-B even though the Civil Defense Agency contracted Costello, Lomasney, de Napoli, Inc. without holding prior public hearings and without involving affected town officials in selecting or hiring the engineering firm.
- **PROOF:** Appeal of Hollingworth (Supreme Court of New Hampshire, Dec. 10, 1982) (affirming PUC cost assessments under RSA 107-B:1, I) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-117` — nuclear_licensing_evacuation_dependency (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat offsite multi-jurisdictional evacuation planning within the 10-mile plume radius as deferrable post-licensing work for a nuclear power plant.
- **WHEN:** Construction and federal licensing of a commercial nuclear station whose 10-mile emergency planning zone spans multiple municipalities and state borders (15 NH and 7 MA towns).
- **WHY:** Federal Nuclear Regulatory Commission rules make an approved emergency evacuation plan for all communities within the 10-mile radius a strict prerequisite to issuing an operating license, triggering statutory civil-defense planning contracts and utility cost assessments during construction before plant operation can begin.
- **PROOF:** Appeal of Hollingworth (Supreme Court of New Hampshire, Dec. 10, 1982) (Seabrook Station 10-mile radius NRC licensing prerequisite) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-118` — transit_vertical_egress_overload (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER shut down the sole remaining functioning escalator in a deep transit station to use it as a stationary "walker" stairway during peak rush-hour heat.
- **WHEN:** When parallel escalators are out of service for safety violations or repairs, leaving one functioning steep unit (~107-foot vertical rise) and a single limited-capacity elevator during >90°F rush-hour egress.
- **WHY:** Converting the last operating steep escalator into a stationary stairway forces exiting rush-hour crowds—once the sole limited-capacity elevator saturates—to climb ~107 vertical feet in >90°F heat, inducing acute exertional and cardiac overload that can cause fatal heart attacks during routine station egress.
- **PROOF:** Smith v. Washington Metropolitan Area Transit Authority, 133 F. Supp. 2d 395 (D. Md. 2001): passenger Richard Smith suffered a fatal heart attack climbing a 107-foot stationary escalator ("walker") at Bethesda Metro Station in >90°F heat while the other two escalators were out of service and only one limited-capacity elevator operated. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-119` — multi_story_fire_entrapment_liability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume an undetermined fire ignition cause shields multi-story facility operators from criminal homicide or reckless endangerment liability when upper-floor workers die trapped.
- **WHEN:** When operating a multi-story warehouse or industrial building where ground-floor personnel can escape a fire while upper-floor workers face entrapment.
- **WHY:** Under Penal Law §§ 125.15, 125.10, and 15.05, criminal recklessness and negligence hinge on whether operators consciously disregarded or failed to perceive a substantial, unjustifiable risk of fatal entrapment—not on proving how ignition started—so an undetermined fire cause does not defeat felony homicide indictments.
- **PROOF:** People v. Deitsch (opinion by Brown, J.): six-story warehouse fire at Deitsch Textile Corporation (510 Waverly Avenue, Brooklyn) killed trapped sixth-floor worker Nathaniel Logan; appellate court reversed dismissal of manslaughter, criminally negligent homicide, and reckless endangerment counts despite no fire cause ever being determined. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-120` — transit_distress_signal_latency (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely solely on an unconfirmed stop-request pull-cord buzzer as the primary occupant distress alert inside a moving, crowded transit vehicle.
- **WHEN:** When passengers in the rear cabin of an operating transit bus face an active assault or robbery and attempt to halt the vehicle using standard stop-request pull cords.
- **WHY:** If the stop-cord buzzer malfunctions or goes unheard amid cabin commotion, the driver receives no emergency stop cue and keeps driving block after block during an active physical attack, delaying intervention until passengers resort to audible screaming.
- **PROOF:** Carter v. New Orleans Public Service, Inc., 335 So. 2d 105 (La. Ct. App. 1976): passenger Mary Lynn Carter pulled the bus stop cord twice during an onboard youth attack without hearing a buzzer, and the bus continued 4–5 blocks until she screamed. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-125` — kitchen_fire_separation_doors (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER fit interior doorways between commercial kitchens and adjacent occupied spaces with unrated, non-self-closing doors or plain non-wired glass.
- **WHEN:** When an interior doorway separates a high-hazard commercial kitchen from a public dining room, cocktail lounge, or motel corridor.
- **WHY:** Doors lacking fire-rated cores, self-closing hardware, inward kitchen swing, and wired glass fail to compartmentalize a kitchen fire, allowing heat, flame, and smoke to spill into occupied assembly zones and shattering ordinary glass under thermal shock.
- **PROOF:** People v. Koushiafes (opinion by Justice Underwood): State Fire Marshal order item 5 required Southwind Motel kitchen-to-interior doors to be Class B labeled or solid wood core, open into the kitchen, be self-closing, and use clear wired glass viewing panels. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-126` — fire_abatement_notice_delivery (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely solely on postal mail to serve mandatory fire-abatement repair orders on facility managers after a life-safety inspection.
- **WHEN:** When a Fire Marshal issues binding structural or egress corrections (such as occupancy limits, panic bars, or grease-duct cleaning) following an on-site inspection.
- **WHY:** Returned or undelivered mail leaves critical life-safety hazards active while delaying enforceable compliance deadlines and prosecution until authorities execute in-person service on the responsible manager.
- **PROOF:** People v. Koushiafes (opinion by Justice Underwood): mailed copy of the Sept. 19, 1967 State Fire Marshal order to the Southwind Motel manager was returned undelivered, requiring personal service on Nov. 7, 1967. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-128` — assembly_center_door_standing_space (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow patrons to stand behind rear seating rows in an auditorium served by only a single center entrance door.
- **WHEN:** When an assembly hall or theatre main floor lacks dedicated doors opposite each side aisle, forcing occupants entering the sole center door to cross behind seat rows.
- **WHY:** Because occupants must traverse the space behind the seats to access side aisles, that zone functions legally and physically as an egress passageway; packing standing patrons there blocks lateral evacuation flow toward the aisles during an emergency.
- **PROOF:** Waldo v. Seelig (Dewey Theatre, East 14th Street, Greater New York Charter § 762; opinion by Page, J.): distinguishing Sturgis v. Grau, rear-of-seat floor space behind a single center entrance was held a prohibited passageway because patrons had to traverse it to reach side aisles. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-129` — balcony_cross_aisle_obstruction (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT exempt upper-tier gallery cross-aisles behind seats from anti-standing egress rules on the theory that patrons can detour down and up main-floor stairs.
- **WHEN:** When managing elevated theatre balconies or multi-tier assembly galleries where a rear cross-aisle is the only horizontal link between opposite sides of the tier.
- **WHY:** Assuming evacuees can descend one staircase, cross the ground floor, and ascend another ignores horizontal egress flow and staircase choke points; obstructing the gallery rear passageway and aisles traps balcony patrons on that level.
- **PROOF:** Waldo v. Seelig (Dewey Theatre, Greater New York Charter § 762; opinion by Page, J.): court rejected the manager's argument that the ability to cross via stairs to the main floor and back up exempted the gallery's rear cross-aisle from passageway obstruction penalties. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-130` — venue_egress_strict_liability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER condition venue aisle-clearance enforcement or operator liability on the manager's physical presence or prior warning from an on-site fireman.
- **WHEN:** When enforcing fire-code prohibitions against standing patrons in aisles and passageways during live public performances.
- **WHY:** Requiring prior inspector notice or proving the manager's personal attendance creates an enforcement vacuum while dynamic crowd overflow blocks egress routes; strict statutory accountability attaches to venue management whenever aisles or passageways are obstructed.
- **PROOF:** Waldo v. Seelig (Dewey Theatre, Greater New York Charter §§ 762, 773, 731; opinion by Page, J.): court rejected manager's defense that he was not shown to be present in the theatre or given prior notice of standing patrons by the fireman. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-137` — vertical_shaft_smoke_spread (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a localized lobby utility-room fire will keep smoke confined below when the room houses vertical linen and wastepaper chute shaftways.
- **WHEN:** When a minor fire ignites inside a high-rise hotel or multi-story building utility room containing linen or wastepaper chute shafts.
- **WHY:** Vertical chute shaftways act as chimneys that distribute light-to-medium smoke across upper floors—reaching as high as the 38th floor—causing upper-floor occupants who see sirens and corridor smoke to self-evacuate in panic even when the fire causes minimal damage.
- **PROOF:** Taieb v. Hilton Hotels Corp. (N.Y. App. Term, reversing Apr. 4, 1985 judgment): a localized fire in a lobby utility room housing linen and wastepaper chute shaftways produced light-to-medium smoke across most upper floors up to the 38th floor. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-138` — defend_in_place_liability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT adjudicate or model high-rise premises operators as absolute insurers against self-evacuation injuries when defend-in-place is confirmed by responding firefighters.
- **WHEN:** When a hotelkeeper or premises operator promptly summons the fire department, contains a localized fire, and reasonably withholds a full-building evacuation order.
- **WHY:** Premises operators owe reasonable care under all the circumstances rather than strict insurer liability; where firefighters confirm evacuation is unnecessary and the fire is contained with minimal damage, panic-flight injuries during unverified self-evacuation do not establish negligence.
- **PROOF:** Taieb v. Hilton Hotels Corp. (N.Y. App. Term, reversing Apr. 4, 1985 judgment): appellate court reversed a $170,000 combined jury verdict and dismissed the complaint, holding a hotelkeeper is not an absolute insurer of guest safety. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-140` — mass_egress_security (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT disperse an altercation-agitated crowd of 100–200 people into an unguarded exterior exit zone at 1:00 a.m. without armed-threat standoff or exit screening.
- **WHEN:** When a physical fight abruptly terminates a large late-night gathering at a public venue and attendees begin flooding out simultaneously.
- **WHY:** Abruptly emptying a densely packed crowd into an unbuffered exterior dispersal area concentrates fleeing guests into a slow, high-density target zone where multiple shooters can fire indiscriminately into the exiting crowd.
- **PROOF:** State v. Turner, 32 So. 3d 277 (La. App. 2d Cir. 2010): as the 100–200 person party dispersed following a 1:00 a.m. fight, multiple shooters fired into the crowd of exiting guests, inflicting ten gunshot wounds across four victims. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-141` — tiered_crowd_egress (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on verbal phased-departure announcements alone to sequence multi-tier venue egress onto a shared stairway landing without physical holding marshals.
- **WHEN:** When evacuating or dismissing a large seated assembly split between a main floor and an upper balcony that converge onto a common exit stairway.
- **WHY:** Even when main-floor rows file out in order, an unrestrained surge from the balcony overrides verbal instructions and merges laterally at the landing, pushing pedestrians forward so they cannot see the top stair edge and fall down the stairway.
- **PROOF:** Hill v. Metropolitan African Methodist Episcopal Church, 779 A.2d 906 (D.C. 2001): despite a clerical announcement directing main sanctuary exit before the balcony, a crowd rush—perhaps from the balcony—pushed plaintiff blindly down the landing stairs. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-142` — crowd_control_litigation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT prosecute or evaluate crowd-control negligence claims arising from venue egress rushes on lay intuition without designating a qualified crowd-control expert.
- **WHEN:** When pursuing or defending civil liability claims for stairway crush or pushing injuries during organized public-assembly egress.
- **WHY:** Courts treat crowd-control standards of care for large multi-tier venue departures as beyond lay jury common knowledge; failing to designate an expert witness on crowd-control standards mandates summary judgment dismissal as a matter of law.
- **PROOF:** Hill v. Metropolitan African Methodist Episcopal Church, 779 A.2d 906 (D.C. 2001): D.C. Court of Appeals affirmed summary judgment for both the Church and the NAACP solely because appellant failed to designate any expert on the standard of care for crowd control. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-146` — smoke_fuel_and_explosion_hazard (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat structure-fire smoke as inert exhaust or as the target itself; treat incomplete combustion particles as ignitable fuel.
- **WHEN:** Advancing hose lines or operating inside a smoke-filled structure where the seat of the fire is not yet visible.
- **WHY:** Incomplete combustion leaves unburned fuel particles and gases suspended in dark smoke; at the right concentration, an ignition source lights the overhead smoke directly, causing a violent smoke explosion around crews who mistook smoke for harmless byproduct.
- **PROOF:** Matt Hinkle (Ms firet, 'The Art of Reading Smoke') demonstrates with a blown-out candle that lighting the rising smoke trail flashes back to reignite the wick, proving smoke contains unburned fuel capable of causing a smoke explosion. ([source](https://www.youtube.com/watch?v=cLBtRwJ93aQ))

### `CRISIS-152` — stairwell_flow_path_above_sealed_fire (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER place search crews in upper stairwells above a sealed fire unit while forcing the fire door below without water and door control.
- **WHEN:** Performing primary search on upper floors of a multi-story building with tightly sealed doors and energy-efficient windows.
- **WHY:** Forcing the sealed apartment door admits floor-level air and vents superheated unburned fuel gases into the stairwell exhaust path; ignition turns the stairway into a sustained blowtorch (~6.5 minutes at ~10x apartment intensity) over ascending crews.
- **PROOF:** The Fire Code ('How Flashover and Backdraft Actually Work') documents the March 28, 1994 Watt Street postmortem in which forcing a sealed steel apartment door drove flame up the stairwell for ~6.5 minutes, killing Captain John Drennan, Firefighter James Young, and Firefighter Christopher Seidenberg. ([source](https://www.youtube.com/watch?v=z2SsPucJ4D4))

### `CRISIS-153` — dry_ventilation_survivability_clock (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT open or ventilate an air-starved house fire without putting water on it, assuming full PPE buys more than ~100 to ~200 seconds.
- **WHEN:** Opening exterior doors or windows on a ventilation-limited one-story or two-story residential fire prior to charged hose-line application.
- **WHY:** Admitting oxygen without simultaneous water cooling rapidly accelerates combustion; full-scale house tests prove conditions exceed even full protective gear survivability in ~100 seconds (one-story) or ~200 seconds (two-story), with flashover often <10 seconds away afterward.
- **PROOF:** The Fire Code ('How Flashover and Backdraft Actually Work') reports full-size house fire tests where opening air-starved fires without water left ~100 seconds in 1-story and ~200 seconds in 2-story homes before untenable conditions and <10-second flashover. ([source](https://www.youtube.com/watch?v=z2SsPucJ4D4))

### `CRISIS-154` — modern_synthetic_flashover_timeline (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER judge interior search or attack windows on legacy ~30-minute flashover timelines when modern rooms contain synthetic foam and fabric furnishings.
- **WHEN:** Sizing up arrival elapsed time and interior tenability margins for a ventilated residential room-and-contents fire.
- **WHY:** Modern synthetic foam and fabrics pyrolyze and stack superheated fuel layers dramatically faster than natural wood and cotton, collapsing time to ~1,800°F flashover from ~30 minutes to under 5 minutes and trapping crews who expect a slow buildup.
- **PROOF:** The Fire Code ('How Flashover and Backdraft Actually Work') cites 2020 US 12x12x8 ft living-room burns where synthetic-furniture rooms flashed over in 3:20 to 4:50 versus 29:30+ minutes for identical cotton-and-solid-wood rooms. ([source](https://www.youtube.com/watch?v=z2SsPucJ4D4))

### `CRISIS-163` — dispatch_escalation_protocols (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER bundle distress calls from separate caller numbers and sub-locations into one incident or substitute silent computer logs for mandatory radio orders on Code 0/1 alerts.
- **WHEN:** Operating multi-tier emergency dispatch centers handling clustered distress calls from a crowded district.
- **WHY:** Merging separate callers erases the spatial-temporal density signal for supervisors, while silent computerized dispatches bypass the shared radio channel that compels on-scene verification and triggers regional backup reserves.
- **PROOF:** 2022 Itaewon Disaster Investigation Commission hearing: Yongsan Police Station 112 Situation Room issued computerized orders instead of mandatory radio orders for Code 0/1 calls, grouped Reports Nos. 4–8 as a single incident despite distinct locations and caller numbers, and failed to escalate 11 pre-crush calls (and 117 post-10:15 p.m. calls) to the Mobile Security Unit. ([source](https://1029itaewoncommission.go.kr/site/eng/page/news/notices/?board_id=BBS_0000000000000014&mode=view&cntId=56&category=&pageIdx=3))

### `CRISIS-164` — police_force_allocation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER count specialty crime-crackdown officers toward crowd-safety staffing or disperse nearby reserve riot units merely because an earlier rally ended.
- **WHEN:** Allocating municipal police reserves across overlapping daytime protests and nighttime entertainment crowds.
- **WHY:** Specialty enforcement teams optimize for covert arrests rather than perimeter crowd gating, creating an illusion of 100+ officer coverage while trained crowd-control reserves are stood down right before peak nightlife inflow.
- **PROOF:** 2022 Itaewon crowd-crush probe (Korea JoongAng Daily, Nov. 2, 2022): none of the 137 officers deployed in Itaewon had crowd-safety duties (focusing instead on a 10 p.m. drug crackdown), while 1,100 of 4,800 riot police stationed 1.5 km away near the Yongsan presidential office were dispersed around 9:00 p.m., 75 minutes before the 10:15 p.m. crush that killed 156+ people. ([source](https://www.koreajoongangdaily.com/korea/emergency-calls-warned-police-of-tragedy-hours-before/10727869))

### `CRISIS-170` — compartment_fire_dynamics_and_toxicity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER install non-fire-retarded flexible polyurethane acoustic foam on walls or ceilings of assembly spaces regardless of low total fuel mass
- **WHEN:** When retrofitting interior acoustic dampening or wall and ceiling finishes in nightclubs, rehearsal spaces, or small assembly rooms
- **WHY:** Despite representing under 5% of total building fuel mass, open-cell non-fire-retarded polyurethane foam ignites in <15 s at 20 kW/m2, hits 450-1150 kW/m2 peak heat release in <60 s, flashes over onto wood framing (>95% of fuel load), and drives lethal hydrogen cyanide and oxygen depletion within 90 seconds.
- **PROOF:** In NIST NCSTAR 2 (2003 Station Nightclub fire, 100 dead), full-scale unsprinklered mockup tests reached lethal head-height (1.4 m) conditions in <90 s: HCN exceeded 0.02% LCLo in <75 s (reaching 0.17% by 90 s), temperature exceeded 120 C in <76 s, heat flux exceeded 2.5 kW/m2 in ~60 s, and O2 dropped below 12% in <87 s. ([source](https://www.nist.gov/publications/report-technical-investigation-station-nightclub-fire-nist-ncstar-2-volume-1))

### `CRISIS-171` — emergency_egress_and_crowd_crush (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER count exterior double-door exit width if patrons must first funnel through a single interior vestibule door with merging traffic streams
- **WHEN:** When evaluating egress capacity or festival-seating occupant limits for nightclubs, concert halls, and ticketed entry foyers
- **WHY:** Under acute fire-panic pressure, 56-66% of occupants instinctively reverse out the familiar main entrance; when perpendicular traffic streams merge at a single interior door inside a narrow vestibule, ~1 person/s egress flow stalls into a prone crowd-crush that completely seals the exit.
- **PROOF:** NIST NCSTAR 2 found 56-66% of ~440-458 patrons at The Station (2003) attempted to flee through the main north exit, whose exterior double doors were throttled by a single interior vestibule door; a crowd-crush jammed the doorway prior to 90 s, trapping most of the 95 egress fatalities. ([source](https://www.nist.gov/disaster-failure-studies/station-nightclub-fire-2003))

### `CRISIS-172` — active_fire_suppression_and_alarm_lag (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT grandfather existing high-occupancy nightclubs (>100 patrons) out of NFPA 13 automatic sprinklers on the assumption alarms give warning
- **WHEN:** When assessing life-safety equivalency in pre-code wood-frame assembly venues operating without automatic water suppression systems
- **WHY:** Heat-detection alarms activate tens of seconds after patrons already see flames and begin evacuating, leaving zero margin for manual extinguishers before flashover, whereas quick-response sprinklers activate within ~23-26 s and suppress wall-foam pyrolysis before tenability collapses.
- **PROOF:** In NIST NCSTAR 2 (2003), The Station's heat alarm sounded at 41 s—after patrons spotted danger at 24 s and began exiting at 30 s—while NIST's NFPA 13 sprinklered mockup activated its first 74 C head at 23 s (second at 26 s, alcove at 27 s) and maintained survivable head-height conditions past 200 s. ([source](https://www.nist.gov/disaster-failure-studies/station-nightclub-fire-2003))

### `CRISIS-175` — black_start_sras_readiness (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER leave System Restart Ancillary Services (SRAS) black-start paths unverified under full breaker-energization and emergency-aux load conditions
- **WHEN:** Contracting or scheduling black-start restoration capability for an islandable grid region relying on only two primary SRAS providers
- **WHY:** Latent faults in dead-bus circuit breakers or auxiliary cranking diesel generators remain invisible during grid-connected operation and fail simultaneously when energizing a de-energized transmission backbone is actually required.
- **PROOF:** AEMO Update Report - Black System Event in South Australia on 28 September 2016 (Oct 19, 2016; both contracted SA SRAS services failed to restart as expected—SRAS 1 due to an ElectraNet circuit breaker fault and SRAS 2 due to a damaged emergency generator) ([source](http://pfbach.dk/firma_pfb/references/aemo_sa_blackout_update_report_19_october_2016.pdf))

### `CRISIS-100` — unverified_high_rise_self_evacuation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER sprint nonstop and barefoot down dozens of high-rise stairs upon hearing sirens without checking building command or smoke severity.
- **WHEN:** When occupying high-rise upper floors (e.g., 38th floor) with distant non-obscuring corridor smoke (~180 ft) and no evacuation order.
- **WHY:** Self-initiated, unverified barefoot flight down 38 flights causes severe exertion trauma such as leg phlebitis even when firefighters confirm evacuation is unnecessary, and courts reverse flight-injury verdicts.
- **PROOF:** Taieb v. Hilton Hotels Corp. (N.Y. App. Term July 18, 1986) (reversing $150,000 and $20,000 jury awards where 38th-floor guests saw smoke 180 ft away, ran barefoot down 38 flights without checking management, and developed phlebitis). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-127` — crowd_control_vehicle_extraction (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER divert attention to clear a bystander off the hood of a vehicle surrounded by a dense crowd without physically controlling the driver and steering direction.
- **WHEN:** When crowd-control officers extract a moving or stalled vehicle from the middle of thousands of marching pedestrians onto a cleared side lane.
- **WHY:** Leaving an unrestrained driver free to accelerate while officers escort a pedestrian toward the opposite side lets the driver steer into the dense crowd rather than the cleared exit lane, triggering crowd pushback that forces responders directly into the vehicle's wheel path.
- **PROOF:** People v. King, 267 Cal. App. 2d 814 (Cal. Ct. App. 1968): at the June 23, 1967 Century City demonstration, while Officer Petrasich walked a demonstrator off the hood toward the west, the pickup driver steered westbound into the crowd instead of the cleared east lane, knocking Petrasich back under the wheel. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-136` — stairwell_egress_footwear (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT remove or urge evacuees to discard footwear during multi-story high-rise stairwell descents in an effort to run down faster.
- **WHEN:** When occupants are descending dozens of high-rise stairwell flights during a perceived fire emergency.
- **WHY:** Running unshod down prolonged concrete or metal stairwells—such as a nonstop 38-flight descent—eliminates shock absorption and foot protection, directly precipitating lower-extremity vascular injuries like phlebitis without any safety benefit.
- **PROOF:** Taieb v. Hilton Hotels Corp. (N.Y. App. Term, reversing Apr. 4, 1985 judgment): Mrs. Taieb ran down 38 flights without stopping and wore no shoes for most of the descent at her husband's urging to run faster, developing left-leg phlebitis. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `CRISIS-150` — backdraft_door_control_and_pre_cooling (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT force open the door to a ventilation-limited fire before assigning door control and staging a charged hose line to cool the hot smoke.
- **WHEN:** Preparing to enter an air-starved apartment or structure fire where prolonged smoldering, soot-stained glass, or energy-efficient sealing is present.
- **WHY:** Opening an uncontrolled door lets cold air rush along the floor while superheated fuel gas pours out above; failing to inject water into the hot smoke before oxygen arrives lets the mixing layer ignite, magnifying fire output ~10x outside the unit.
- **PROOF:** The Fire Code ('How Flashover and Backdraft Actually Work') details federal computer modeling of the 1994 Watt Street fire showing the opened-door stairway fire burned ~10x stronger than inside the sealed apartment, driving coordinated door control and water-first cooling. ([source](https://www.youtube.com/watch?v=z2SsPucJ4D4))

### `CRISIS-156` — clear_lower_layer_illusion_overhead_fuel (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT gauge room safety by clear air near the floor or a small localized flame on one item while thick dark smoke banks overhead.
- **WHEN:** Looking through a doorway into an incipient-appearing room fire where flames sit on a single piece of furniture under a dark ceiling layer.
- **WHY:** Hot unburned pyrolysis gases stack from the ceiling downward like an inverted bathtub, keeping lower air deceptively clear while concentrating the lethal fuel load overhead until downward thermal radiation ignites every surface in the room at once.
- **PROOF:** The Fire Code ('How Flashover and Backdraft Actually Work') demonstrates in 12x12x8 ft room burns that even when flames appear confined to one sofa cushion with clear air below, the overhead smoke layer holds the primary unburned fuel and radiant heat driving flashover. ([source](https://www.youtube.com/watch?v=z2SsPucJ4D4))

### `CRISIS-158` — hazmat_contractor_oversight (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER accept "empty" or "company material" shipping labels on removed energetic consumables without physical verification that firing pins or actuators are capped and safed.
- **WHEN:** When third-party maintenance contractors remove, store, or return expired chemical oxygen generators or pyrotechnic cartridges for air transport.
- **WHY:** Decommissioned or expired chemical canisters often retain live unexpended charges; once mislabeled as inert company material without safety caps on percussion pins, ground handlers load them into unmonitored cargo holds where a single mechanical jolt triggers a self-sustaining exothermic reaction.
- **PROOF:** NTSB/AAR-97/06 on ValuJet Flight 592 (DC-9-32, May 11, 1996, Florida Everglades; 110 fatalities): contractor SabreTech packed expired chemical oxygen generators without percussion-pin safety caps in boxes labeled "empty" company material, igniting an unextinguishable forward cargo fire. ([source](https://www.ntsb.gov/investigations/AccidentReports/Reports/AAR9706.pdf))

### `CRISIS-167` — cave_diving_emergency_rescue (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT sever a tangled or damaged nylon cave guideline without first tying off both the entrance-side and tunnel-side sections to solid rock.
- **WHEN:** Executing last-resort entanglement cuts or splicing frayed permanent nylon lines inside an overhead cave or wreck.
- **WHY:** Wet nylon line holds substantial elastic tension; cutting it unanchored causes the severed ends to whip back down the passage, stripping all divers past the break of a continuous exit path and creating mid-water snare loops.
- **PROOF:** In Exley's Blueprint for Survival (NSS-CDS, pp. 20, 32–33), recovery divers investigating the May 15, 1973 Tarpon Springs double fatality (210 ft depth, Frank's second-stage lever wedged in violent free-flow) found the permanent line cut in four places out to 800 ft inside from repeated severe entanglements; Exley mandates pre-splicing with a Fisherman's knot and securing beyond the cut before severing. ([source](https://nsscds.org/wp-content/uploads/2018/05/Blueprint-for-Survival.pdf))

### `CRISIS-168` — ccr_rebreather_life_support (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT remove a closed-circuit rebreather mouthpiece at the surface or during shallow stops without first closing the Dive/Surface Valve (DSV).
- **WHEN:** Surfacing at the end of a CCR dive, pausing on surface support lines, or transitioning off the breathing loop to open-circuit bailout.
- **WHY:** Leaving the DSV open allows immediate water ingress into the counterlungs and absorbent canister, instantly destroying positive loop buoyancy and turning the flooded rig into negative ballast that drags the diver back down.
- **PROOF:** In Vann, Pollock, and Denoble's DAN/AAUS Rebreather Fatality Investigation (2007) analyzing 80 CCR deaths (1998–2006), 4 of 7 documented buoyancy-triggered fatalities occurred specifically when divers removed the mouthpiece after ascent without sealing the mouthpiece valve, flooding the loop and sinking to drown. ([source](https://www.fathomdive.com/wp-content/uploads/dlm_uploads/2024/09/Rebreather-Fatality-Investigation.pdf))

### `CRISIS-176` — bleve_firefighting_water_allocation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT direct firefighting cooling water exclusively onto adjacent exposure tanks while leaving an engulfed LPG sphere's vapor space uncooled
- **WHEN:** When an under-tank jet fire impinges directly on a pressurized liquefied-gas sphere and cooling water supply is limited
- **WHY:** Liquid propane inside absorbs heat from the wetted lower shell via nucleate boiling, but the unwetted upper vapor-space steel has poor heat transfer to gas, causing rapid thermal creep and tensile rupture under rising vapor pressure if left uncooled.
- **PROOF:** Feyzin refinery BLEVE (January 4, 1966, France, HSE & BARPI): firefighters concentrated cooling water on surrounding vessels while the engulfed 1,200 m3 propane sphere lacked adequate cooling; its steel shell weakened rapidly above the liquid line and suffered a catastrophic BLEVE ~2 hours after the leak, killing 18 people (including 11 firefighters) and injuring over 80. ([source](https://www.hse.gov.uk/comah/sragtech/casefeyzin66.htm))

## Tier A — Empirical Failure Modes & Postmortems (32)

### `CRISIS-058` — coupled_atmosphere_fire_spinup (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT continue a coupled atmosphere-fire forecast directly from a newly assimilated fire arrival state without re-running past atmospheric spin-up.
- **WHEN:** Updating fire arrival times at a satellite overpass time inside a two-way coupled atmosphere-fire simulation.
- **WHY:** Modifying the fire perimeter instantaneously leaves the coupled atmospheric wind and updraft fields unconditioned on the revised combustion history; re-running from a past timestamp using the updated fire arrival time is required to generate realistic surface heat fluxes and spin up the atmosphere to the overpass state.
- **PROOF:** Data Assimilation of Satellite Fire Detection in Coupled Atmosphere-Fire Simulation by WRF-SFIRE (arXiv:1410.6948v1): after solving for the new fire arrival time across the domain, WRF-SFIRE must re-run from a past time to generate heat fluxes and spin up the atmospheric model until the satellite overpass time. ([source](http://arxiv.org/abs/1410.6948v1))

### `CRISIS-062` — evacuation_fleet_dispatch (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER assume increasing the number of vehicles dispatched to assist carless evacuees monotonically improves evacuation completion or travel efficiency.
- **WHEN:** Designing disaster evacuation transportation plans for mixed car-owning and carless urban populations under road congestion.
- **WHY:** Adding extra dedicated vehicles onto disaster-strained road networks without ridesharing consolidation and scale-adapted dispatch strategies can saturate capacity and degrade average travel distance and evacuation percentage relative to optimized ridesharing.
- **PROOF:** Ridesharing Evacuation Model of Disaster Response (arXiv:2103.15156v6): mixed-integer programming validation on a Houston disaster case study revealed that increasing vehicles to help carless individuals is not necessarily the most efficient strategy. ([source](http://arxiv.org/abs/2103.15156v6))

### `CRISIS-065` — fire_source_inverse_advection (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER treat the instantaneous visible flame envelope in monocular video reconstruction as the combustion source region without inverse velocity advection.
- **WHEN:** Recovering combustion source geometry and fire solver parameters from a single-view fire video for resimulation.
- **WHY:** Buoyant and turbulent velocity advects flames away from their origin; estimating the source solely from instantaneous flame appearance misplaces the ignition zone unless an inverse simulation step drags the flame back along predicted velocity into the source region.
- **PROOF:** Fire-Bust3r: Learning to Reconstruct and Resimulate Fire from a Single Video (arXiv:2612.01843v1): requires an inverse simulation step that drags the reconstructed flame back along predicted velocity into the source region before estimating solver parameters from motion and shape. ([source](http://arxiv.org/abs/2612.01843v1))

### `CRISIS-045` — wildfire_satellite_data_assimilation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER ingest VIIRS or MODIS polar-orbiting active fire detection squares as direct deterministic fire-perimeter or binary fire/no-fire state inputs into coupled atmosphere-fire models like WRF-SFIRE.
- **WHEN:** When assimilating polar-orbiting satellite active-fire detections (VIIRS/MODIS) into high-resolution coupled fire-atmosphere simulations (WRF-SFIRE).
- **WHY:** Polar-orbiting active-fire products emit coarse detection squares in arbitrary locations, lack a global fire/no-fire map, go blind under cloud cover, and exhibit frequent false negatives at resolutions far coarser than fire-behavior grids; treating them as hard state inputs corrupts coupled heat-flux and wind coupling unless assimilated statistically via fire arrival time and spun up from a prior state.
- **PROOF:** Data Assimilation of Satellite Fire Detection in Coupled Atmosphere-Fire Simulation by WRF-SFIRE (arXiv:1410.6948v1) notes VIIRS/MODIS lack global fire/no-fire maps, miss fires under clouds, suffer frequent false negatives, and require Bayesian/Tikhonov fire-arrival-time assimilation with historical atmospheric spin-up. ([source](http://arxiv.org/abs/1410.6948v1))

### `CRISIS-053` — narrow_exit_flow_intermittency (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume steady continuous egress flow rates—or universal faster-is-slower degradation—during high-competitiveness crowd evacuations through a narrow exit near close-packing.
- **WHEN:** When modeling or regulating pedestrian throughput through a narrow bottleneck exit as the fraction of vying/selfish evacuees (c_s) becomes large and density approaches close-packing.
- **WHY:** In controlled narrow-exit experiments (~80 participants), average flow rate increased monotonically with the selfish fraction c_s ("faster-is-faster") and door-front density up to near close-packing, yet large c_s triggered severe flow intermittency characterized by sudden bursts of quasi-simultaneous escapes rather than smooth discharge, a mechanical regime reproduced by repulsive magnetic granular flow.
- **PROOF:** Influence of selfish and polite behaviours on a pedestrian evacuation through a narrow exit: A quantitative characterisation (arXiv:1608.04863v2), based on ~80-participant narrow-exit experiments and 2D magnetic granular surrogates. ([source](http://arxiv.org/abs/1608.04863v2))

### `CRISIS-161` — sensor_vs_command_indication (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER wire control-room valve or relief indicators to electrical command signals instead of independent physical stem limit switches.
- **WHEN:** When designing control-room HMI indicators for safety-critical relief valves, isolation actuators, or flare-routing hardware.
- **WHY:** Commanded-state telemetry reports what the controller asked for rather than physical reality; operators trust a "sealed" or "open" screen indicator while a mechanically jammed relief valve drains reactor coolant or a failed-shut valve overflows vessels.
- **PROOF:** Three Mile Island Unit 2 (March 28, 1979, stuck-open PORV indicator stayed dark because it monitored only the solenoid command) and UK HSE Texaco Milford Haven (July 24, 1994, control valve failed shut while DCS displayed open, causing a 20-tonne hydrocarbon release). ([source](https://www.icheme.org/media/14216/milford-haven-incident-summary-24-jul-94.pdf))

### `CRISIS-048` — monocular_fire_3d_reconstruction (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** DO NOT apply standard single-view opaque image-to-3D or smoke-only reconstruction pipelines to recover 3D wildfire or structural fire states from monocular video.
- **WHEN:** When attempting to reconstruct volumetric fire fields (flame, temperature, smoke density, velocity, and source region) from a single uncalibrated camera video.
- **WHY:** Unlike opaque solids, flames are emissive, translucent, and turbulent, leaving depth completely unobserved along a single view's camera rays; recovering editable 3D solver fields is severely underconstrained without a learned 3D fire-solver prior, differentiable fire rendering, and inverse velocity advection back into the source region.
- **PROOF:** Fire-Bust3r: Learning to Reconstruct and Resimulate Fire from a Single Video (arXiv:2612.01843v1), trained on 400 simulated fires (100,000 solver states) to overcome single-view fire reconstruction limits. ([source](http://arxiv.org/abs/2612.01843v1))

### `CRISIS-051` — rl_evacuation_cold_start_routing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** DO NOT train deep reinforcement learning evacuation planners (DQN, PPO, SARSA, A2C, or ACKTR) from scratch with flat action spaces on large multi-room building fire graphs.
- **WHEN:** When applying RL routing to dynamic indoor fire-spread environments with bottlenecks, uncertainty, and large room-to-room action spaces (e.g., 91 rooms / 8,281 actions).
- **WHY:** Dynamic fire spread, state uncertainty, and spatial bottlenecks prevent unguided RL algorithms (vanilla DQN, PPO, VPG, SARSA, A2C, ACKTR) from reliably discovering optimal egress routes in large graphs unless DQN weights are pretrained by deliberately overfitting a tabular shortest-path Q-matrix and paired with an attention mechanism over the action space.
- **PROOF:** Deep Q-Learning with Q-Matrix Transfer Learning for Novel Fire Evacuation Environment (arXiv:1905.09673v2), benchmarked on a real 91-room building graph with 8,281 possible actions. ([source](http://arxiv.org/abs/1905.09673v2))

### `CRISIS-057` — satellite_fire_assimilation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER inject VIIRS or MODIS active fire detection squares as direct state or boundary inputs into a wildland fire behavior simulation.
- **WHEN:** Assimilating polar-orbiting satellite active fire detections into coupled atmosphere-fire models like WRF-SFIRE.
- **WHY:** VIIRS and MODIS produce coarse detection squares in arbitrary locations without a global fire/no-fire map, lose coverage entirely under cloud cover, and suffer frequent false negatives, which corrupts high-resolution fire-front physics unless assimilated statistically via fire-arrival-time regularization.
- **PROOF:** Data Assimilation of Satellite Fire Detection in Coupled Atmosphere-Fire Simulation by WRF-SFIRE (arXiv:1410.6948v1): VIIRS/MODIS detections are much coarser than fire behavior models, lack non-detection masks, fail under clouds, and require Bayesian/Tikhonov fire-arrival-time assimilation. ([source](http://arxiv.org/abs/1410.6948v1))

### `CRISIS-059` — enclosure_backdraft_scaling (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER extrapolate enclosure backdraft ignition timing linearly across gravity levels or transfer peak pressure limits across differing opening geometries.
- **WHEN:** Modeling or predicting backdraft onset in under-ventilated enclosures across variable gravity regimes (0.1 g to 1 g) or compartment vent shapes.
- **WHY:** Gravity strength alters ignition delay and backdraft onset nonlinearly, while the opening geometry governs the gravity current rate at which oxygen reaches the ignition block, altering ignition timing, backdraft formation, and peak pre-backdraft enclosure pressure.
- **PROOF:** Numerical investigation of gravity effects on backdraft phenomena in an enclosure with varying geometries (arXiv:2407.20449v1): FDS simulations across 4 opening geometries and 10 gravity levels (0.1 g to 1 g) show nonlinear gravity scaling and geometry-dependent oxygen gravity currents. ([source](http://arxiv.org/abs/2407.20449v1))

### `CRISIS-060` — backdraft_exit_hazard_prioritization (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER prioritize blast impact force over thermal heat flow when assessing backdraft exit lethality, nor treat exiting smoke as a long-lead warning.
- **WHEN:** Evaluating structural firefighter standoff hazards and precursor signs outside an under-ventilated enclosure opening prior to potential backdraft.
- **WHY:** Outward-exiting smoke precedes backdraft ignition with only a short warning window, and when backdraft erupts through the opening, thermal heat flow severity exceeds mechanical impact force, leaving blast-only protection inadequate against fatal thermal flux.
- **PROOF:** Numerical investigation of gravity effects on backdraft phenomena in an enclosure with varying geometries (arXiv:2407.20449v1): FDS exit-hazard analysis establishes that backdraft heat flow at the exit is more severe than impact force and smoke exit gives only a short precursor warning. ([source](http://arxiv.org/abs/2407.20449v1))

### `CRISIS-061` — wildfire_ignition_likelihood (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER estimate wildfire ignition points from MODIS or VIIRS detections by treating satellite pixel coordinates as exact noiseless fire locations.
- **WHEN:** Inferring wildland fire ignition origins or computing satellite data likelihood on a fire spread model grid.
- **WHY:** Evaluating detection likelihood without coupling the burn model to both a logistic regression of active-fire detection probability and a Gaussian geolocation error distribution misrepresents missed detections and spatial offset, distorting maximum-likelihood ignition point recovery.
- **PROOF:** Data Likelihood of Active Fires Satellite Detection and Applications to Ignition Estimation and Data Assimilation (arXiv:1808.03318v1): constructs fire detection likelihood on the model grid from the burn model, logistic regression of active fire detections, and Gaussian geolocation error. ([source](http://arxiv.org/abs/1808.03318v1))

### `CRISIS-064` — monocular_3d_fire_reconstruction (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER apply smoke-only or opaque-surface single-view 3D reconstruction methods to recover volumetric fire solver fields from monocular video.
- **WHEN:** Reconstructing editable 3D fire states (flame, temperature, smoke density, velocity) from a single uncalibrated camera video.
- **WHY:** Flames are emissive, translucent, and turbulent, making single-view 3D recovery severely underconstrained because depth along camera rays is unobserved; without volumetric generative priors trained on solver fields and a fire-specific differentiable renderer, unseen depth and physical fields collapse.
- **PROOF:** Fire-Bust3r: Learning to Reconstruct and Resimulate Fire from a Single Video (arXiv:2612.01843v1): single-view baselines only reconstruct smoke and accurate 3D fire capture previously required multiple calibrated cameras until trained on 400 simulated fires (100,000 solver states). ([source](http://arxiv.org/abs/2612.01843v1))

### `CRISIS-067` — centralized_evacuation_routing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER rely on decentralized self-selected evacuee routing when shelter capacity, uncertain evacuee distribution, and road congestion are coupled.
- **WHEN:** Planning large-scale disaster evacuations where evacuee counts and spatial origins are uncertain prior to impact.
- **WHY:** Uncoordinated user route choice concentrates evacuees onto locally attractive paths and shelters, compounding road congestion and shelter imbalances; adaptive robust optimization shows decentralized routing increases worst-case unmet relief demand and evacuation time dramatically relative to centralized flow coordination.
- **PROOF:** Evacuation Planning for Disaster Preparedness: An Adaptive Robust Optimization Approach (arXiv:2608.04225v1): computational experiments demonstrated centralized route planning reduced worst-case unmet demand by up to 90.6% and evacuation time by up to 79.3% compared to decentralized user route choice. ([source](http://arxiv.org/abs/2608.04225v1))

### `CRISIS-068` — relief_supply_redistribution (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER lock disaster relief inventory to static pre-disaster prepositioning without adaptive post-disaster redistribution across shelters.
- **WHEN:** Prepositioning relief supplies and siting shelters when overall inventory is scarce or post-disaster spatial demand is uncertain.
- **WHY:** Shelter locations, evacuation routes, and relief prepositioning are strongly interdependent; when supplies are scarce or inflexibly sited before evacuee locations materialize, static allocation leaves shelters mismatched with realized demand unless adaptive post-disaster redistribution is coupled with routing.
- **PROOF:** Evacuation Planning for Disaster Preparedness: An Adaptive Robust Optimization Approach (arXiv:2608.04225v1): adaptive robust experiments showed adaptive post-disaster supply redistribution is a primary driver of improved relief demand coverage whenever supplies are scarce or inflexibly prepositioned. ([source](http://arxiv.org/abs/2608.04225v1))

### `CRISIS-046` — preschool_stair_evacuation_drills (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on annual-only fire drills or assume unassisted multi-story stair egress rates in preschool and nursery school evacuation plans.
- **WHEN:** When planning emergency egress, drill cadence, and staffing ratios for early childhood education facilities, especially multi-story buildings with stairs.
- **WHY:** Empirical data across 1,151 nursery schools shows slow movement is the primary drill failure mode, with many preschool children requiring physical adult assistance specifically on stairs; facilities limited to ground floors reported fewer issues, and annual drills yielded significantly more evacuation problems than higher-frequency drills integrated into age-adapted safety education.
- **PROOF:** The status quo of fire evacuation drills in nursery schools (arXiv:2506.16848v1), surveying 1,151 Czech nursery schools (21.5% of all registered nursery schools in Czechia). ([source](http://arxiv.org/abs/2506.16848v1))

### `CRISIS-049` — wildfire_nighttime_evacuation_orders (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT issue or delay mandatory wildfire evacuation orders until late evening or nighttime hours under the assumption of daytime compliance and departure speeds.
- **WHEN:** When issuing wildfire evacuation orders in wildland-urban interface (WUI) communities during late-day or nighttime periods.
- **WHY:** High-resolution mobility analysis of the 2025 Palisades and Eaton Fires demonstrates strong spatiotemporal heterogeneity in evacuation behavior: late or nighttime evacuation orders consistently caused lower compliance rates and longer departure delays compared to earlier daytime triggers for residents close to the fire front.
- **PROOF:** Wildfire Evacuation Analysis Using Facebook Data: Evidence from Palisades and Eaton Fires (arXiv:2601.01052v1), analyzing high-resolution mobility flows during the 2025 Palisades and Eaton Fires. ([source](http://arxiv.org/abs/2601.01052v1))

### `CRISIS-050` — wildfire_damage_compliance_disparity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume severe structural fire exposure guarantees high evacuation compliance or that most wildfire evacuees route to public emergency shelters.
- **WHEN:** When allocating wildfire evacuation outreach, rescue capacity, and shelter logistics across adjacent wildland-urban interface neighborhoods.
- **WHY:** The Damage-Evacuation Disparity Index (DEDI) during the 2025 Palisades and Eaton Fires exposed stark neighborhood contrasts (such as East vs. West Altadena) where high-fire-risk, socially vulnerable communities suffered severe structural damage alongside low evacuation compliance, while most evacuations terminated in other residential areas rather than public facilities (which mainly absorbed longer-distance trips).
- **PROOF:** Wildfire Evacuation Analysis Using Facebook Data: Evidence from Palisades and Eaton Fires (arXiv:2601.01052v1), introducing the Damage-Evacuation Disparity Index (DEDI) and comparing East vs. West Altadena. ([source](http://arxiv.org/abs/2601.01052v1))

### `CRISIS-055` — wildfire_evacuation_spatial_nonstationarity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER use spatially stationary global regression models (such as global OLS) to predict block-group wildfire evacuation rates from social vulnerability indicators.
- **WHEN:** When modeling census-block-group wildfire evacuation compliance rates across heterogeneous regions using demographic and social vulnerability covariates.
- **WHY:** Geographically Weighted Regression and Moran's I tests on GPS-inferred evacuation decisions during the 2019 Kincade Fire demonstrated statistically significant spatial variation in how social vulnerabilities drive evacuation rates across census block groups, meaning global OLS coefficients mask local vulnerability failures.
- **PROOF:** Social Vulnerabilities and Wildfire Evacuations: A Case Study of the 2019 Kincade Fire (arXiv:2402.06639v1), comparing OLS, Geographically Weighted Regression (GWR), and Moran's I on Sonoma County GPS data. ([source](http://arxiv.org/abs/2402.06639v1))

### `CRISIS-056` — wildfire_rate_vs_delay_predictors (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT reuse the social-vulnerability predictors that govern overall evacuation participation to forecast evacuee departure delays or travel distances.
- **WHEN:** When building predictive evacuation models that estimate both whether residents evacuate and when/how far evacuees travel during a wildfire.
- **WHY:** Empirical comparison of 2019 Kincade Fire models showed that the social vulnerabilities predicting evacuation rates across all residents differ from those governing departure delay and destination distance among actual evacuees—for instance, aggregate unemployment negatively impacted evacuee departure delay and destination distance despite being under-captured in participation-only models.
- **PROOF:** Social Vulnerabilities and Wildfire Evacuations: A Case Study of the 2019 Kincade Fire (arXiv:2402.06639v1), showing distinct significant vulnerability factors (including aggregate unemployment) between all-resident evacuation rates and evacuee-only delay/distance models. ([source](http://arxiv.org/abs/2402.06639v1))

### `CRISIS-063` — evacuation_abm_social_communication (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER reduce agent-based evacuation interactions to physical collision avoidance while omitting inter-agent communication and social connection strength.
- **WHEN:** Building or calibrating agent-based crowd evacuation simulations to predict clearance times and route-choice dynamics.
- **WHY:** Social psychology evidence shows evacuee decisions depend heavily on how hazard information is communicated and on group social ties; omitting explicit communication channels (spatial trails/radii, social networks, external alerts) biases environmental, procedural, and personal evacuation variables.
- **PROOF:** Agent-based models of social behaviour and communication in evacuations: A systematic review (arXiv:2310.15761v1): systematic review of 70 ABM studies found overly simple interaction assumptions, with only 17 models simulating any form of communication. ([source](http://arxiv.org/abs/2310.15761v1))

### `CRISIS-071` — wildfire_spatial_equity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER extrapolate evacuation compliance from one wildfire zone to an adjacent neighborhood without sub-zone mobility telemetry
- **WHEN:** When allocating evacuation enforcement and rescue resources across adjacent wildland-urban interface neighborhoods during active fires
- **WHY:** Evacuation behavior exhibits sharp spatiotemporal heterogeneity across neighboring communities such as East versus West Altadena, causing uniform compliance assumptions to miss pockets of severe delay.
- **PROOF:** Wildfire Evacuation Analysis Using Facebook Data: Evidence from Palisades and Eaton Fires (contrasting evacuation patterns between East and West Altadena during the 2025 Eaton Fire) ([source](http://arxiv.org/abs/2601.01052v1))

### `CRISIS-072` — wildfire_vulnerability_triage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on aggregate evacuation compliance rates alone without screening for high Damage-Evacuation Disparity Index pockets
- **WHEN:** When prioritizing pre-impact outreach and post-fire search-and-rescue in wildland-urban interface communities
- **WHY:** Aggregate compliance hides localized pockets where high social vulnerability and high fire risk coincide with low evacuation compliance and severe structural damage, leaving the most exposed residents stranded.
- **PROOF:** Wildfire Evacuation Analysis Using Facebook Data: Evidence from Palisades and Eaton Fires (Damage-Evacuation Disparity Index (DEDI) identifying high social vulnerability and fire risk communities) ([source](http://arxiv.org/abs/2601.01052v1))

### `CRISIS-073` — evacuation_shelter_allocation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER size public emergency shelters and hotel surge capacity using a single flat trip-distance assumption for all evacuees
- **WHEN:** When forecasting origin-destination shelter demand and staging public evacuation facilities for major wildfire events
- **WHY:** Most wildfire evacuations terminate in residential areas, while longer-distance evacuation trips concentrate disproportionately in hotels and public facilities, distorting capacity plans that ignore destination-by-distance divergence.
- **PROOF:** Wildfire Evacuation Analysis Using Facebook Data: Evidence from Palisades and Eaton Fires (2025 Palisades and Eaton Fires origin-destination and destination-type analysis) ([source](http://arxiv.org/abs/2601.01052v1))

### `CRISIS-074` — household_evacuation_modeling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER model a household as a single atomic unit that evacuates and returns together during a natural disaster
- **WHEN:** When simulating or forecasting evacuation departure and re-entry flows across multi-person households threatened by bushfires
- **WHY:** Evacuation involves personal, household, community, and government decision layers simultaneously, causing individual members of the same household to depart and return from evacuation at different times.
- **PROOF:** Evacuation decisions in response to natural disasters: Insights from a large-scale social media survey (2019-2020 Australian bushfires household split-timing analysis) ([source](http://arxiv.org/abs/2008.03665v2))

### `CRISIS-075` — evacuation_telemetry_fusion (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely exclusively on passive cell phone location traces to explain or validate household-level disaster evacuation behavior
- **WHEN:** When reconstructing who evacuated, when they left, and why return-to-home timing diverged after large-scale disasters
- **WHY:** Cell phone location pings capture aggregate movement trajectories but omit the personal, household, community, and government decision factors driving staggered departures and returns unless supplemented with survey data.
- **PROOF:** Evacuation decisions in response to natural disasters: Insights from a large-scale social media survey (2019-2020 Australian bushfires social media survey supplementing cell location data) ([source](http://arxiv.org/abs/2008.03665v2))

### `CRISIS-159` — regulatory_capture (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER house an independent safety regulator inside a government ministry chartered to promote that industry.
- **WHEN:** When structuring statutory oversight for nuclear, aviation, offshore energy, or high-hazard critical infrastructure.
- **WHY:** Promotional mandates create institutional regulatory capture: regulators protect industry reputation, defer to operator self-regulation, and yield whenever utilities push back against costly safety retrofits—turning foreseeable natural hazards into man-made catastrophes.
- **PROOF:** Fukushima Diet NAIIC Report (2012, chaired by Kiyoshi Kurokawa): declared the March 11, 2011 disaster "profoundly man-made" because NISA sat inside promotion ministry METI and yielded to TEPCO resistance, prompting NISA's dissolution and replacement by the independent NRA. ([source](http://large.stanford.edu/courses/2013/ph241/mori1/docs/NAIIC_report_hi_res10.pdf))

### `CRISIS-160` — tail_risk_dismissal (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT dismiss total loss of AC power or other cliff-edge common-mode failures solely because estimated probabilities appear small.
- **WHEN:** When evaluating severe external-hazard scenarios (flooding, seismic, grid loss) against safety-critical cooling systems.
- **WHY:** Low probability estimates become excuses for captured organizations to skip passive or diverse backup protections; when a single external event (tsunami overtopping seawalls) wipes out all emergency diesels simultaneously, unmitigated station blackout guarantees core meltdown.
- **PROOF:** Fukushima Diet NAIIC Report (2012, Units 1–3 meltdowns): documented that NISA dismissed station blackout warnings as having a probability "too small" to require mitigation before the March 11, 2011 tsunami flooded emergency generators and caused total AC loss. ([source](https://www.nirs.org/wp-content/uploads/fukushima/naiic_report.pdf))

### `CRISIS-165` — multi_agency_jurisdiction (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER permit mass-gathering festivals on county-leased venues patrolled by city responders without an enforceable unified-command clause overriding promoter-only shutdown control.
- **WHEN:** Permitting and staffing large live events across overlapping county venue owners, city emergency services, and private promoters.
- **WHY:** When private operations plans reserve contractual show-stop authority to promoter producers while public responders declare mass-casualty events outside the stage loop, jurisdictional ambiguity prevents immediate shutdown.
- **PROOF:** 2021 Astroworld Festival HPD investigation (LA Times, July 28, 2023): despite a festival coordinator texting "pull the plug... Someone's going to end up dead" at 9:00 p.m. and a mass-casualty declaration around 9:30 p.m. at NRG Park, fractured authority between promoters, artist crew, and public agencies left the show running ~37 minutes past MCE with 10 fatalities. ([source](https://www.latimes.com/entertainment-arts/music/story/2023-07-28/travis-scott-astroworld-festival-houston-police-report))

### `CRISIS-145` — firefighter_smoke_reading_sizeup (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER stop reading smoke conditions after initial arrival size-up; continuously track smoke shifts throughout the entire incident.
- **WHEN:** Operating at an active structure fire after completing initial arrival assessment and exterior size-up.
- **WHY:** Fire location, fuel load, burning material composition, and travel paths evolve rapidly as compartments heat up or deplete air; freezing your assessment at arrival blinds crews to developing flashovers, backdrafts, or smoke explosions.
- **PROOF:** Matt Hinkle (Ms firet, 'The Art of Reading Smoke') stresses tracking smoke continuously across the entire duration of a structure fire rather than only on arrival to read changing fire location, fire load, burning materials, and fire travel. ([source](https://www.youtube.com/watch?v=cLBtRwJ93aQ))

### `CRISIS-147` — backdraft_smoke_and_glass_indicators (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT breach or ventilate a structure showing dark yellowish-brown pulsing smoke and soot-stained, crackling windows without backdraft control.
- **WHEN:** Approaching a sealed compartment fire where smoke pushes and pulls around openings and glass shows heavy soot staining or heat popping.
- **WHY:** Pushing-and-pulling smoke indicates an oxygen-starved fire with abundant trapped heat and fuel actively sucking air inward; abruptly opening a door or window without cooling supplies the missing oxygen and triggers a volatile backdraft explosion.
- **PROOF:** Matt Hinkle (Ms firet, 'The Art of Reading Smoke') identifies dark yellowish-brown smoke pushing and pulling alongside smoke-stained, crackling, or popping windows as critical pre-backdraft signs of trapped heat and fuel fighting for oxygen. ([source](https://www.youtube.com/watch?v=cLBtRwJ93aQ))

### `CRISIS-177` — oxidizer_fire_evacuation_triggers (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER stage firefighting crews inside or adjacent to a burning oxidizer warehouse once firework pops and multi-colored smoke plumes begin
- **WHEN:** When a fire in a warehouse containing ammonium nitrate or mixed hazardous cargo produces rapid crackling bursts, multi-colored smoke, or spark showers
- **WHY:** Pyrotechnic ignition inside an oxidizer fire eliminates any safe firefighting window; transition from active fireworks bursting to full mass detonation of bulk ammonium nitrate occurs in under a minute (~33 s in Beirut), leaving zero time for staged retreat.
- **PROOF:** Port of Beirut Warehouse 12 timeline (August 4, 2020, Forensic Architecture & IChemE): initial fire broke out around 17:54, fireworks ignited at ~18:07 producing multi-colored smoke and spark cascades, and the 2,750-tonne ammonium nitrate stack detonated just ~33 seconds later (>1 kt TNT equivalent, >200 dead, thousands injured). ([source](https://www.icheme.org/media/18192/lpb284_pg02.pdf))

## Tier B — Behavioral, Cognitive & Social Mechanics (4)

### `CRISIS-047` — abm_social_communication_omission (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER model pedestrian crowd evacuations using only physical collision-avoidance rules while omitting inter-agent communication channels and social-connection strength.
- **WHEN:** When designing or calibrating agent-based evacuation simulations for human crowds reacting to evolving hazards or emergency alerts.
- **WHY:** In a systematic review of 70 evacuation ABM papers, reducing interactions to basic collision avoidance omits social influence, group ties, and information propagation (spatial trails/radii, social networks, and external alerts—present in only 17/70 models), distorting the core evacuation variables that depend on how evacuees exchange and act on hazard information.
- **PROOF:** Agent-based models of social behaviour and communication in evacuations: A systematic review (arXiv:2310.15761v1), reviewing 70 evacuation ABM studies of which only 17 modeled inter-agent communication. ([source](http://arxiv.org/abs/2310.15761v1))

### `CRISIS-052` — crisis_media_framing_polarization (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat mainstream news coverage in the first 72 hours after an apolitical mass-casualty crowd crush as neutral situational reporting or unified root-cause attribution.
- **WHEN:** When ingesting early news feeds (<=72 hours post-incident) for crisis situational awareness, root-cause triage, or automated NLP monitoring after an urban crowd disaster.
- **WHY:** Word-vector embedding and clustering of 10,900 articles across 40 major outlets after the Itaewon Halloween Crowd Crush proved that even when a tragedy has no direct link to institutional politics, early reporting immediately splits along partisan frames—conservative outlets fixating on suspect identity and party responses while liberal outlets emphasize government liability and low-income worker impacts.
- **PROOF:** Hold the Suspect! : An Analysis on Media Framing of Itaewon Halloween Crowd Crush (arXiv:2304.11666v1), analyzing 10.9K articles from South Korea's top 40 news providers within 72 hours of the Itaewon crowd crush. ([source](http://arxiv.org/abs/2304.11666v1))

### `CRISIS-054` — vr_fire_evacuation_validity_gap (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat audiovisual-only Virtual Environment (VE) fire evacuation trials as behaviorally valid proxies for real-world urgency or pre-evacuation actions.
- **WHEN:** When using Virtual Environments (VEs) to predict human pre-evacuation timelines, urgency perception, or safety-training compliance during building fires.
- **WHY:** In a controlled N=43 office fire VE study, removing thermal and olfactory cues produced significant differences in perceived urgency relative to multisensory simulations, and even multisensory VE participants exhibited behavioral deviations from real-world expectations in pre-evacuation actions, risking misapplication if VE timings are taken at face value.
- **PROOF:** The Heat is On: Exploring User Behaviour in a Multisensory Virtual Environment for Fire Evacuation (arXiv:1902.04573v1), a comparative N=43 office fire evacuation study across audiovisual-only and thermal/olfactory VE conditions. ([source](http://arxiv.org/abs/1902.04573v1))

### `CRISIS-162` — precursor_dissemination (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER close a recovered near-miss on shared fleet hardware as a local plant event without mandatory cross-fleet operator dissemination.
- **WHEN:** When an operator-confusing instrumentation or valve failure occurs on a standardized reactor or plant design and is recovered before damage.
- **WHY:** Because the precursor ended without catastrophic loss, lessons remain trapped in local utility or vendor files; crews at sister facilities operating identical hardware later encounter the exact same misleading indication cold and drive the sequence to core damage.
- **PROOF:** Davis-Besse precursor (September 1977) vs. Three Mile Island Unit 2 (March 28, 1979): a stuck PORV and misleading control-room indicator lights occurred on a Babcock & Wilcox PWR at Davis-Besse 18 months before TMI-2, yet warnings were never disseminated to TMI operators. ([source](https://jackdevanney.substack.com/p/the-davis-besse-warning))
