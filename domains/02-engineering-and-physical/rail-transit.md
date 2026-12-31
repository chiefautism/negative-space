# Railways, Signaling & Freight (`126` constraints)

> Sun kink buckling, Lac-Mégantic runaway, hot-box derailments & SPAD  
> Pillar: [Engineering, Hardware & Physical World](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (96)

### `RAIL-037` — shoving_movement_point_protection (`PRIMARY`)
- **DON'T:** NEVER execute a shoving movement in yard or wye trackage without a crew member positioned on or at the leading end of the movement.
- **WHEN:** During yard switching or wye movements on Class 1 yard tracks (maximum speed 10 mph) where leading-end clearance and switch alignment ahead of the movement cannot be seen from the cab.
- **WHY:** Without a crew member stationed on or at the leading end of a shoving movement (FRA H306), the operator is blind to track occupancy, fouling points, and switch conditions (H702) ahead of the shoved cut in complex yard/wye geometry, preventing timely stopping and causing equipment impacts ($32,367 total damage, $270 track damage).
- **PROOF:** FRA Form 54 Report SOO154107 (f54key SOO15410719990911): SOO Line Railroad / Wisconsin Central Ltd. / Minnesota Commercial Railway at New Brighton, MN (1999-09-11) on Class 1 Yard track "WEST LEG WYE/#1 YARD", primary cause H306 ("Shoving movement, absence of man on or at leading end of movement"), secondary cause code H702, $32,367 total damage. ([source](https://data.transportation.gov/Railroads/Rail-Equipment-Accident-Incident-Data-Form-54-/85tf-25kj))

### `RAIL-038` — worn_rail_derailment_threshold (`PRIMARY`)
- **DON'T:** NEVER defer rail replacement on Class 1 industry tracks once rail wear reaches condemnable limits, even when train movements are restricted to 3 mph or less.
- **WHEN:** On Class 1 industrial spur/plant tracks operating under ultra-low speed limits (<= 3 mph) and cold ambient temperatures (27.0°F).
- **WHY:** Severely worn rail (FRA T222) loses railhead profile, gauge-face support, and structural cross-section, allowing wheel flanges to climb or spread the rail under axle loads regardless of low operating speed (0-3 mph), resulting in derailment and $25,917 in total damage.
- **PROOF:** FRA Form 54 Report BNSF SF0208134 / UP 0208SL017 (f54key BNSFSF020813420080227) at Joppa Power Plant, IL (2008-02-27) on Class 1 Industry track 2652 (0 mph train speed, 3 mph maximum speed, 27.0°F), primary cause T222 ("Worn rail"), $25,917 total damage ($2,400 track damage). ([source](https://data.transportation.gov/Railroads/Rail-Equipment-Accident-Incident-Data-Form-54-/85tf-25kj))

### `RAIL-039` — yard_coupling_empty_car_derailment (`PRIMARY`)
- **DON'T:** NEVER couple a mixed loaded-and-empty yard cut at 10 mph on Class 1 yard tracks
- **WHEN:** When performing yard/switching coupling on Class 1 yard tracks with heavy mixed consists (e.g., 3,473 gross tons, 30 loaded and 4 empty freight cars)
- **WHY:** Excessive coupling speed at 10 mph (FRA cause H601) transmits impact forces across 3,473 tons of loaded cars into lighter unloaded cars, derailing all 4 empty freight cars starting at position 10 (CR 275003) while zero loaded cars derail, incurring $6,400 in equipment and track damage.
- **PROOF:** FRA Form 54 Report CR8000219950821 (Conrail accident 80002, Columbus OH, 1995-08-21): 10 mph yard/switching coupling on #1 DEPARTURE (Class 1) caused FRA H601 (Coupling speed excessive), derailing 4 empty freight cars starting at pos 10 (CR 275003) out of 34 cars. ([source](https://data.transportation.gov/Railroads/Rail-Equipment-Accident-Incident-Data-Form-54-/85tf-25kj))

### `RAIL-040` — yard_clearance_foul_collision (`PRIMARY`)
- **DON'T:** NEVER leave even a single stationary empty freight car foul of a yard track clearance point
- **WHEN:** When spotting or cutting off rolling stock (even a single empty freight car at 0 mph) on Class 1 yard tracks adjacent to active switching paths
- **WHY:** A stationary car left foul (FRA cause H302) intrudes into the clearance envelope of neighboring yard tracks, causing a side collision at 0 mph against the fouled car body and generating $4,500 in equipment damage and $10,500 in total accident costs.
- **PROOF:** FRA Form 54 Report SOOWA1219860218 (SOO Line accident WA12, St. Paul MN, 1986-02-18): stationary empty single car MILW 109986 (0 mph) on Class 1 yard track had a side collision under FRA H302 (Cars left foul), causing $4,500 equipment and $10,500 total damage. ([source](https://data.transportation.gov/Railroads/Rail-Equipment-Accident-Incident-Data-Form-54-/85tf-25kj))

### `RAIL-041` — shared_yard_switch_adjustment (`PRIMARY`)
- **DON'T:** NEVER run commuter or tenant moves over foreign-maintained Class 1 yard lead switches without verifying switch point adjustment
- **WHEN:** When a passenger/commuter operator moves over a freight-maintained Class 1 yard lead (e.g., NIRC/Metra on SOO-maintained 2 LEAD) even at <= 4 mph
- **WHY:** A switch that is damaged or out of adjustment (FRA cause T311) fails to maintain proper switch-point fit and flangeway alignment, triggering a derailment even at 0-4 mph yard lead speeds and generating $42,903 in total reported damage across the tenant-host maintenance boundary.
- **PROOF:** FRA Form 54 Report NIRCMRA007720070328 (Metra/NIRC accident MRA0077, SOO maintenance 200943, Franklin Park IL, 2007-03-28): derailment on 2 LEAD (Class 1, max 4 mph) caused by FRA T311 (Switch damaged or out of adjustment), $700 track and $42,903 total damage. ([source](https://data.transportation.gov/Railroads/Rail-Equipment-Accident-Incident-Data-Form-54-/85tf-25kj))

### `RAIL-042` — grade_crossing_training_duty (`PRIMARY`)
- **DON'T:** NEVER assume the diversity of grade-crossing collision scenarios relieves a railroad of its FELA duty to train conductors on injury mitigation.
- **WHEN:** Operating trains over grade crossings where conductor-occupied cabs face foreseeable highway vehicle collisions.
- **WHY:** Under FELA (45 USC § 51 et seq.), grade-crossing accidents are undisputedly foreseeable workplace hazards; arguing that no single training fits every collision variety does not erase the railroad's baseline duty to provide reasonable protective training, defeating summary judgment.
- **PROOF:** Norfolk Southern Railway Co. v. Zeagler (Supreme Court of Georgia, 2013-09-23; aff'g 317 Ga. App. 302, 730 S.E.2d 657): reversed summary judgment for railroad on conductor William Zeagler's FELA failure-to-train claim after a logging-truck grade-crossing collision. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-043` — fra_fela_training_preclusion (`PRIMARY`)
- **DON'T:** DO NOT rely on Federal Railroad Administration (FRA) regulations to preempt or preclude an employee's FELA failure-to-train claim.
- **WHEN:** Defending FELA crew-injury suits alleging inadequate grade-crossing collision training on FRA-regulated rail lines.
- **WHY:** FRA safety regulations do not preempt or preclude federal statutory negligence claims under FELA, leaving railroads exposed to jury determinations on whether reasonable training could have avoided or reduced conductor injuries in foreseeable collisions.
- **PROOF:** Norfolk Southern Railway Co. v. Zeagler (Supreme Court of Georgia, 2013-09-23): held on certiorari that conductor Zeagler's FELA failure-to-train claim is neither preempted nor precluded by FRA regulations. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-044` — frsa_fela_yard_switch_preclusion (`PRIMARY`)
- **DON'T:** DO NOT treat Federal Railroad Safety Act (FRSA) compliance or regulations as a bar against FELA negligence liability for yard switch injuries.
- **WHEN:** Litigating FELA claims arising from manual yard switch throws, nocturnal locomotive herding, or railroad-tie trip hazards in yards.
- **WHY:** Applying POM Wonderful v. Coca-Cola Co. (2014), the Federal Railroad Safety Act of 1970 (49 U.S.C. § 20101 et seq.) and its promulgated regulations do not preclude federal FELA claims, leaving railroads liable for multi-million-dollar verdicts when yard switches and tie hazards injure workers.
- **PROOF:** Fair v. BNSF Railway Co. (California Court of Appeal, 2015-06-30): rejected BNSF's FRSA preclusion defense and upheld a $3,216,000 FELA verdict for herder Delton R. Fair injured throwing yard switch 5176 at 1:30 a.m. in Fresno and falling onto a railroad tie edge. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-045` — downhill_reverse_curve_overspeed (`PRIMARY`)
- **DON'T:** NEVER maintain excessive speed or refuse to brake when entering a known steep downhill grade leading into curves and a reverse curve.
- **WHEN:** Operating a locomotive-hauled passenger or mail train down a familiar steep grade containing sequential curves and reverse-curve transitions.
- **WHY:** Running an engine downhill at extraordinary speed without decelerating prevents lateral flange and track guidance recovery when exiting a curve into a reverse curve, throwing the train off the rails into trackside structures, killing passengers, and triggering felony gross-negligence liability for the conductor in charge.
- **PROOF:** People v. Román Seda (Supreme Court of Puerto Rico, 1947-02-06): upheld a 3-year penitentiary felony gross-negligence conviction under § 328 of the Penal Code after mail train No. 3 failed to slow on the familiar "Cuesta Vieja" grade, derailed exiting a curve into a reverse curve, and hit a wall, tree, and house, killing passengers. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-046` — unlit_tender_night_backing (`PRIMARY`)
- **DON'T:** NEVER back a locomotive tender-first across an unflagged public grade crossing at night without rear lighting on the tender.
- **WHEN:** Executing nocturnal tender-first locomotive movements over public grade crossings near ambient building floodlights.
- **WHY:** Sounding a locomotive whistle 600–700 feet back does not compensate for an unlit trailing tender; motorists misinterpret distant whistle acoustics as a train a mile away and cannot visually separate a dark tender from background building floodlights even after slowing near the tracks, causing crossing impacts.
- **PROOF:** Missouri Pacific Rr., Thompson, Trustee v. Byrd (Supreme Court of Arkansas, 1943-11-22): jury awarded $250 damages against railroad after an unlit backing locomotive tender with no crossing flagman struck a nearly stopped truck whose driver heard an earlier whistle 600–700 feet away and saw only building floodlights 200–300 feet distant. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-047` — siding_uncoupled_car_escape (`PRIMARY`)
- **DON'T:** NEVER leave freight cars stored on a mainline-connected siding unverified after switching impacts where pushed cars strike standing cars without coupling.
- **WHEN:** Storing loaded freight cars on sidings connected to main tracks carrying behind-schedule passenger trains at high speed.
- **WHY:** When pushed cars impact standing cars on a siding without coupling, the mechanical jar can overcome set handbrakes and initiate rolling; unarrested cars that subsequently escape onto the main line create an undetected obstruction for fast, late-running passenger trains, causing fatal main-track collisions.
- **PROOF:** Norfolk & Western Railway Co. v. Cromer's Administrator (Supreme Court of Virginia, 1903-06-25; prior appeal 99 Va. 763): pushed coke cars failed to couple and jarred seven ore cars into motion on a siding Saturday, and escaped freight cars from that siding collided Monday with a high-speed behind-time westbound passenger train, killing fireman Cromer. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-048` — fela_overspeed_discharge_causation (`PRIMARY`)
- **DON'T:** DO NOT assume an engineer's Board-upheld discharge for overspeed bars FELA recovery when track defects coincide with a curve derailment.
- **WHEN:** Defending FELA derailment suits on sharp, downhill, superelevated curves where both train overspeed and a broken rail segment are present.
- **WHY:** Under FELA's relaxed causation standard ("caused in whole or in part"), administrative discipline upheld by the Railway Adjustment Board for exceeding the speed limit does not foreclose tort recovery if a broken rail or curve geometry concurrently contributed to the derailment.
- **PROOF:** Southern Ry. Co. v. Roberts (Supreme Court of Alabama, 1979-12-21, 380 So. 2d 774): despite engineer John H. Roberts's dismissal for overspeed being upheld by the Railway Adjustment Board after a derailment near Old Fort on a sharp downhill 1-inch superelevated curve with a 7-foot broken rail, a FELA jury awarded him $100,000. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-049` — broken_rail_post_test_destruction (`PRIMARY`)
- **DON'T:** NEVER destroy a broken rail recovered from a derailment scene after internal testing while injury or manufacturer claims remain unresolved.
- **WHEN:** Performing post-derailment metallurgical testing on fractured rail sections where cause-versus-effect is contested in FELA or third-party claims.
- **WHY:** Destroying the fractured rail after unilateral testing strips opposing litigants and rail manufacturers of physical fracture-surface evidence needed to distinguish pre-existing rail failure from derailment-induced breakage, undermining third-party claims and prejudicing the railroad before a jury.
- **PROOF:** Southern Ry. Co. v. Roberts (Supreme Court of Alabama, 1979-12-21, 380 So. 2d 774): a 7-foot broken rail at the derailment site was disputed as cause versus effect, U.S. Steel won summary judgment, and Southern's destruction of the allegedly defective rail after internal testing was raised in the $100,000 FELA verdict appeal. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-050` — partial_air_brake_downgrade_consist (`PRIMARY`)
- **DON'T:** NEVER rely on crew opinion that partial air-brake equipment on a mixed-coupler train is sufficient to control downgrade curve operations.
- **WHEN:** Operating freight consists downgrade into curves with air brakes and modern couplers on only a subset of cars while trailing cars remain old-style.
- **WHY:** Witness opinion testimony that braking on the engine and fewer than half the cars was "sufficient to control" the consist cannot defeat negligence as a matter of law when actual failure to stop produces a curve derailment, leaving braking adequacy for the jury.
- **PROOF:** Wright v. Southern Railroad (Supreme Court of North Carolina, 1900-11-27): freight train running 18 mph downgrade with air brakes and Janney couplers on only the engine and 4 of 9 cars derailed at a curve, sending 8 cars down an embankment and killing the sole brakeman; reversed directed verdict despite conductor's sufficiency opinion. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-051` — same_track_following_radio_gap (`PRIMARY`)
- **DON'T:** NEVER rely on radioed stop notices and post-signal visual sighting to safely follow a stopped train on the same track at 40+ mph.
- **WHEN:** Following a preceding train on the same main track after a passing move when the lead train halts unexpectedly to secure car hardware.
- **WHY:** Passing a controlling signal standard at ~42 mph after receiving a radioed stop warning leaves insufficient sight and stopping distance once the halted consist comes into view; emergency braking only cuts speed to ~15 mph prior to rear-end collision, causing crew jump injuries.
- **PROOF:** Zavorka v. Union Pacific Railroad (Colorado Court of Appeals, 1984-07-26, 690 P.2d 1285): lead train stopped near Granite to secure an open car door and radioed Zavorka's engineer, yet Zavorka's train passed the controlling signal standard at ~42 mph, spotted the stopped train too late, slowed only to ~15 mph before impact, and injured brakeman Zavorka jumping. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-052` — passive_crossing_row_obstruction_speed (`PRIMARY`)
- **DON'T:** DO NOT operate irregular-schedule freight trains at unreduced speed across passive grade crossings with overgrown right-of-way sightline obstructions.
- **WHEN:** Running irregularly scheduled freight trains over highway crossings lacking bells, drop gates, or watchmen where right-of-way vegetation or berms block views.
- **WHY:** Irregular schedules remove motorist timing expectations while weeds, adjacent buildings, and overgrown dirt bumpers on the railroad right-of-way occlude approaching trains until vehicles enter the crossing, rendering unreduced freight speed jury-triable as unreasonable negligence.
- **PROOF:** Albaugh v. Pennsylvania R. (D.D.C., 1954-03-24): denied railroad's directed-verdict motion under Maryland law where an irregularly scheduled freight train struck a truck at an unguarded New Midway crossing lacking bells, drop gates, or watchmen and obstructed by weeds, buildings, and an overgrown right-of-way dirt bumper. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-053` — whistle_post_negative_testimony_dispute (`PRIMARY`)
- **DON'T:** DO NOT assume an engineer's affirmative whistle-post testimony establishes adequate crossing warning as a matter of law against an attentive driver's negative testimony.
- **WHEN:** Litigating grade-crossing collisions where the train engineer claims whistle-post horn/bell activation while an injured motorist testifies listening and hearing nothing.
- **WHY:** Testimony from a driver who actively listened for crossing signals and heard none directly conflicts with the engineer's affirmative whistle-post account rather than failing as passive inattention, preventing directed verdict on warning adequacy.
- **PROOF:** Albaugh v. Pennsylvania R. (D.D.C., 1954-03-24): truck driver Albaugh's testimony that he listened for signals and heard none, opposed by the engineer's testimony of sounding bell and horn at the whistle post, created a triable jury issue defeating directed verdict. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-054` — freight_brake_bleeding (`PRIMARY`)
- **DON'T:** NEVER order or permit a trainman to descend a side ladder to manually bleed sticking air brakes on a moving train at night without confirming bridge and trestle clearance.
- **WHEN:** Operating a multi-car air-braked freight consist at low speed in darkness when wheel or brake squealing signals an unreleased car piston after an engineer control-lever release fails.
- **WHY:** Climbing over car tops and descending a side ladder in darkness forces the trainman to judge ground continuity from partial silhouettes while the consist continues rolling onto open-deck bridges or trestles lacking side shoulders, turning a routine bleed-rod pull into a fatal drop through the bridge structure.
- **PROOF:** Bohm v. Chicago, Milwaukee & St. Paul Railway Co., 200 N.W. 804 (Minn. Nov. 21, 1924): conductor directed the rear brakeman at night to bleed squealing brakes on the second car ahead of the caboose while moving slowly, and the brakeman stepped off the ladder and fell through a bridge. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-055` — night_dismount_inspection (`PRIMARY`)
- **DON'T:** NEVER step off a railcar side ladder during night operations based on dark silhouettes without first lowering a lantern below the bottom rung to verify solid footing.
- **WHEN:** Descending a freight car side ladder in cloudy darkness or unlit right-of-way conditions while the train is moving slowly over potential bridges, culverts, or voids.
- **WHY:** A lantern carried at arm height illuminates the car side rather than the drop zone below the sill, causing dark bridge voids and trackside shadows to mimic solid earthen banks; premature dismount without downward illumination drops the crew member through open bridge framing and defeats recovery via JNOV.
- **PROOF:** Bohm v. Chicago, Milwaukee & St. Paul Railway Co., 200 N.W. 804 (Minn. Nov. 21, 1924): brakeman descending a car ladder with a lantern hung on his arm mistook a dark shape for an earthen bank, failed to lower his lantern to inspect beneath him, fell through a bridge, and had his verdict overturned by JNOV. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-056` — pneumatic_brake_release (`PRIMARY`)
- **DON'T:** DO NOT resume train movement after an intermediate crossing stop when an earlier sticking air brake re-squeals without confirming cylinder release while stationary.
- **WHEN:** Restarting a freight consist at night after stopping at a railroad crossing when a car previously bled for engineer-lever release failure begins squealing again.
- **WHY:** An air piston that already failed to release on departure exhibits recurring sticking after intermediate stops; pulling away before verifying cylinder release forces trainmen to traverse car tops and hang from side ladders in motion at night to actuate the side bleed rod across uninspected structures.
- **PROOF:** Bohm v. Chicago, Milwaukee & St. Paul Railway Co., 200 N.W. 804 (Minn. Nov. 21, 1924): brakes on the second car ahead of the caboose stuck and were bled leaving Austin, re-stuck upon restarting two miles later at a crossing stop, and forced the hazardous night climb over moving cars. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-057` — track_subgrade_drainage (`PRIMARY`)
- **DON'T:** NEVER operate trains over track segments where saturated subgrade and ballast allow mud and water to pump up onto cross-ties under axle loads.
- **WHEN:** Running locomotives and loaded railcars over low-lying, poorly drained, or boggy roadbeds where moisture softens the soil supporting cross-ties.
- **WHY:** Waterlogged, yielding subgrade compresses unevenly under heavy dynamic axle loads, pumping mud slurry around the cross-ties and losing vertical and lateral rail support so gauge and cross-level distort abruptly, derailing the train and establishing prima facie negligent roadbed maintenance.
- **PROOF:** Jones v. Willcox (S.C. Feb. 10, 1908): witness J.H. Freeman testified 20-30 minutes after the Dec. 3, 1904 Georgetown logging-train derailment that mud and water slushed up onto the cross-ties where wheel marks left the track, sustaining a $7,500 wrongful-death verdict for engineer James A. Jones. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-058` — turnout_frog_integrity (`PRIMARY`)
- **DON'T:** DO NOT leave a defective or worn turnout frog in service where wheel flanges can climb and scar across the frog point.
- **WHEN:** Routing trains through switch turnouts, especially where yielding track or curved alignment increases lateral flange pressure against the frog point.
- **WHY:** A damaged or defective frog point fails to channel wheel flanges cleanly into the proper flangeway, letting heavy wheel flanges climb up and cut across the frog point so wheels drop off the railhead directly onto cross-ties immediately past the frog.
- **PROOF:** Jones v. Willcox (S.C. Feb. 10, 1908): post-derailment inspection revealed wheel marks on cross-ties immediately beyond the frog and heavy flange-like marks running directly across the point of the frog at the derailment origin. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-059` — curve_geometry_superelevation (`PRIMARY`)
- **DON'T:** NEVER combine tight-radius double or reverse curves with insufficient outer-rail superelevation on active running track.
- **WHEN:** Constructing or maintaining curved switch approaches and reverse-curve alignment transitions carrying locomotives and loaded cars.
- **WHY:** Short-radius reverse curves impose rapid lateral centrifugal reversal while cant deficiency on the under-elevated outer rail prevents gravitational balancing of lateral forces, overloading outer-rail wheel flanges and compounding derailment risk when combined with worn frogs or soft ties.
- **PROOF:** Jones v. Willcox (S.C. Feb. 10, 1908): fatal derailment negligence complaint pleaded a double/reverse curve with overly short radii and insufficient outer-rail elevation alongside a defective frog and boggy track leading to engineer Jones's death ($7,500 verdict). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-060` — rerailing_brake_authority (`PRIMARY`)
- **DON'T:** NEVER perform car rerailing maneuvers with a track replacer when the train's air pump is defective and unable to charge or apply air brakes promptly.
- **WHEN:** Using locomotive traction and mechanical replacer shoes to pull a derailed boxcar back onto the rails at a switch or siding.
- **WHY:** A faulty air pump strips the engineer of immediate pneumatic braking authority to arrest movement once wheels mount or slip off the replacer, converting minor unexpected roll into an unarrested high-mass crush hazard around the rerailing equipment.
- **PROOF:** Missouri & North Arkansas Railroad v. Clayton (Ark. Jan. 23, 1911): conductor I.G. Clayton's left foot was crushed beneath a replacer at Baker's Switch—requiring foot and lower-leg amputation—because a defective air pump prevented prompt air-brake application to stop the train. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-061` — equipment_defect_disclosure (`PRIMARY`)
- **DON'T:** DO NOT dispatch a train or assign field rerailing duties with a known defective air pump without disclosing the braking impairment to the conductor and crew.
- **WHEN:** Operating freight consists where management knows locomotive air-braking appliances are degraded while ground crews may execute switching or rerailing tasks.
- **WHY:** Ground crews position themselves and judge safe clearance margins based on intact pneumatic stopping response; concealing a known air-pump defect eliminates their safety buffer during close-quarters work and strips the carrier of assumed-risk legal defenses.
- **PROOF:** Missouri & North Arkansas Railroad v. Clayton (Ark. Jan. 23, 1911): railroad knew the air pump was defective while conductor Clayton did not, defeating the railroad's assumption-of-risk and contributory-negligence defenses after his leg amputation. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-062` — rerailing_pinch_zone (`PRIMARY`)
- **DON'T:** NEVER position feet or lower extremities beneath or beside a rerailing frog/replacer during a live locomotive pull, even when air braking is expected.
- **WHEN:** Re-railing derailed freight rolling stock using portable replacer castings placed between wheelsets and running rails under active traction.
- **WHY:** High eccentric flange and wheel loads cause replacer shoes to kick, tilt, or settle abruptly into ballast and ties while braking lag allows continued wheel travel, pinning any foot near the casting edge under multi-ton steel before a stop command takes effect.
- **PROOF:** Missouri & North Arkansas Railroad v. Clayton (Ark. Jan. 23, 1911): while attempting to re-rail a boxcar at Baker's Switch, conductor Clayton's left foot was caught beneath the replacer and crushed, necessitating amputation of the foot and lower leg. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-063` — motorcar_visibility_dispatch (`PRIMARY`)
- **DON'T:** NEVER furnish or dispatch a track motorcar for on-track inspection or maintenance travel with a fogged windshield that impairs forward lookout.
- **WHEN:** Deploying lightweight track motorcars or signal-maintainer vehicles on active rails where operators rely solely on visual scanning to detect small track debris.
- **WHY:** Unlike heavy locomotives, lightweight motorcars lack the wheel load to crush or kick rigid debris off the railhead; even partial windshield fogging reduces obstacle detection distance below stopping distance, directly causing derailments and establishing carrier negligence under FELA.
- **PROOF:** Donald J. Ennis v. Seaboard Coast Line Railroad Co., 451 F.2d 568 (5th Cir. Nov. 30, 1971): railroad was held negligent under FELA for furnishing signal maintainer Ennis a motorcar with a fogged windshield that impaired lookout before derailing on a terra cotta pipe. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-064` — adjacent_yard_fod_hazard (`PRIMARY`)
- **DON'T:** DO NOT operate lightweight track motorcars past adjacent industrial or building-supply yards without heightened forward scanning for spilled material fouling the rails.
- **WHEN:** Running track maintenance motorcars on lines bordered by private industrial sidings, construction yards, or material-handling facilities.
- **WHY:** Rigid foreign objects such as terra cotta pipe migrating from adjacent supply yards create low-profile derailment wedges on the railhead that easily launch lightweight motorcars off the track if crew lookout is split or visually degraded.
- **PROOF:** Donald J. Ennis v. Seaboard Coast Line Railroad Co., 451 F.2d 568 (5th Cir. Nov. 30, 1971): motorcar carrying signal maintainer Ennis and his assistant derailed after striking a piece of terra cotta pipe on the tracks that had come from an adjacent building supply company. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-065` — fela_comparative_fault_allocation (`PRIMARY`)
- **DON'T:** NEVER impute a co-worker's lookout failure to reduce an injured rail employee's FELA recovery or treat contributory negligence as a complete bar.
- **WHEN:** Apportioning fault in FELA (45 U.S.C. Sec. 51 et seq.) actions where an injured employee, a co-worker, and a carrier equipment defect jointly contributed to an on-track accident.
- **WHY:** FELA abolishes contributory negligence as an absolute bar and limits damage reduction strictly to the proportion of negligence personally attributable to the plaintiff; conflating a co-worker's negligence with the plaintiff's own fault corrupts the apportionment ratio and triggers appellate reversal and remand.
- **PROOF:** Donald J. Ennis v. Seaboard Coast Line Railroad Co., 451 F.2d 568 (5th Cir. Nov. 30, 1971): district court found plaintiff and his co-worker both failed to observe the terra cotta pipe; Fifth Circuit reversed and remanded because the trial court may have improperly allocated chargeable negligence between plaintiff and railroad under 45 U.S.C. Sec. 51 et seq. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-077` — locomotive_tender_stability (`PRIMARY`)
- **DON'T:** NEVER operate an uncoupled locomotive and tender backward over uneven track without tank splashers and front-truck side bearings.
- **WHEN:** Running a water-carrying tender in reverse, unattached to trailing cars, over rough track with decayed ties and loose dirt subgrade.
- **WHY:** Without internal tank splashers (baffles) to damp fluid motion and front-truck side bearings to limit roll, lateral water sloshing couples with rough-track excitation to make the tender rock and sway violently until it derails and crushes the cab crew.
- **PROOF:** Kane v. Missouri Pacific Railway Co. (Supreme Court of Missouri, 1913-06-02): brakeman permanently crippled when unattached engine and tender running backwards derailed due to missing front-truck side bearings, absent tank splashers, and rough track with decayed ties. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-078` — track_maintenance_speed_limits (`PRIMARY`)
- **DON'T:** NEVER allow delayed passenger trains to run at high speed to make up time over battered rails, rotten cross-ties, and deficient ballast.
- **WHEN:** Operating a behind-schedule passenger train on a corridor with worn rail heads, decayed timber ties, and insufficient ballast volume or quality.
- **WHY:** High-speed dynamic wheel-rail forces overwhelm the degraded lateral and vertical restraint of rotten ties and inadequate ballast, causing the battered rail structure to yield or shift beneath the coaches and throw the train from the track.
- **PROOF:** Southern Kansas Railway Co. v. Walsh (Supreme Court of Kansas, 1891-01-15): late passenger train running at high speed between Moline and Independence derailed over battered rails, rotten cross-ties, and deficient ballast, inflicting severe head, rib, clavicle, and lung injuries ($5,246 verdict). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-079` — rolling_stock_gauge_compatibility (`PRIMARY`)
- **DON'T:** NEVER mount a heavily loaded broad-gauge car body onto 3-foot narrow-gauge trucks for mixed-consist line-haul operation.
- **WHEN:** Marshalling freight consists on a 3-foot narrow-gauge railroad using converted broad-gauge rolling stock placed behind the locomotive.
- **WHY:** The wide, heavily loaded car body raises the center of gravity far above what a 3-foot wheelset stance can stabilize and prevents the car from adjusting naturally to curves and track irregularities, causing top-heavy overturning and derailment.
- **PROOF:** Minnier v. Sedalia, Warsaw & Southwestern Railway Co. (Supreme Court of Missouri, 1902-02-19): heavily loaded broad-gauge car mounted on 3-foot narrow-gauge trucks derailed, broke through a bridge/trestle, and pulled the locomotive over, killing the engineer ($5,000 judgment). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-080` — consist_braking_bridge_safety (`PRIMARY`)
- **DON'T:** DO NOT dispatch top-heavy or compromised consists over routes with bridges and trestles without a full complement of competent brakemen.
- **WHEN:** Operating a mixed freight and passenger train requiring manual or crew-assisted braking across track segments approaching bridges or trestles.
- **WHY:** An insufficient or inexperienced braking crew cannot arrest a derailing car before momentum carries it onto a bridge or trestle, where the derailed, top-heavy car punches through the deck and drags coupled locomotives and cars off the structure.
- **PROOF:** Minnier v. Sedalia, Warsaw & Southwestern Railway Co. (Supreme Court of Missouri, 1902-02-19): because of insufficient and incompetent brakemen, a derailed top-heavy car could not be stopped before reaching a trestle/bridge, breaking through and dragging the locomotive to the engineer's death. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-081` — steep_grade_train_braking (`PRIMARY`)
- **DON'T:** NEVER haul heavy freight loads down steep grades using cars that lack continuous engineer-controlled brakes and rely solely on hand brakes.
- **WHEN:** Descending steep mountain or logging grades with heavy loaded cars where braking authority is split between the locomotive and manual car-top brakemen.
- **WHY:** If train speed accelerates beyond manual hand-brake capacity early in the descent, brakemen and firemen can jump to save themselves, stripping the consist of all trailing braking power and leaving the engineer trapped on a runaway locomotive.
- **PROOF:** Craig v. Lumber Co. (Supreme Court of North Carolina, 1923-06-08): log-loaded cars had no engineer-controlled brakes; within 200 yards on a steep grade the train ran away, both brakemen and fireman jumped, and the engine overturned, crushing engineer George Craig to death. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-082` — wheel_rail_adhesion_sanding (`PRIMARY`)
- **DON'T:** DO NOT rely on gravity-fed locomotive sand domes as a primary speed-check fallback on steep grades without guaranteed unobstructed delivery.
- **WHEN:** Checking runaway acceleration on steep descending grades by actuating manual sand levers from a locomotive sand dome.
- **WHY:** Even when the dome holds ample sand, flow through the delivery pipes can stall mid-descent, causing sudden loss of wheel-rail friction so the locomotive accelerates uncontrollably until jumping the rails.
- **PROOF:** Craig v. Lumber Co. (Supreme Court of North Carolina, 1923-06-08): despite plenty of sand in the dome, sand delivery stopped after 11 rails while engineer Craig worked the lever; the runaway engine traveled 27 more rails before jumping the track and overturning. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-083` — mainline_switch_protection (`PRIMARY`)
- **DON'T:** NEVER leave a main-line yard turnout switch unlocked and unattended while relying solely on a passive switch target to warn approaching trains.
- **WHEN:** Operating passenger trains at line speed approaching a yard turnout switch roughly half a mile outside a terminal without a switch tender or interlocking warning.
- **WHY:** An open, unlocked facing-point switch breaks main-line rail continuity, and at passenger approach speeds an engineer cannot discern a misaligned target in time to bring the train to a halt within remaining sight distance, forcing a high-energy turnout derailment.
- **PROOF:** Basham v. Chicago Great Western Railway Co. (Supreme Court of Iowa, 1915-11-26): main-line yard switch 0.5 miles from Oelwein left unlocked and open with only a target warning; 22-year veteran engineer Spellman could not stop in time and died when the passenger engine derailed and overturned. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-084` — shoving_moves_clearance (`PRIMARY`)
- **DON'T:** NEVER shove railcars ahead of an engine around a blind curve into tight-clearance buildings or adjacent tracks with a worker riding the lead car.
- **WHEN:** Performing night switching moves pushing a cut of cars around a curved lead into an industrial plant alongside occupied adjacent tracks.
- **WHY:** The curve and leading cars block the locomotive engineer's forward sightline completely, so any track obstruction or misalignment derails the front car without warning and pins the point-protecting crewman between the derailed car and equipment on the adjacent track.
- **PROOF:** Grande v. Erie Railroad (Ohio Court of Appeals, 1959-12-22): during an 8:45 PM blind shoving move into Youngstown Sheet and Tube's hot bed building, the lead car derailed and pinned the point-protecting groundman against an adjacent-track car ($125,000 jury verdict). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-085` — turnout_frog_curve_geometry (`PRIMARY`)
- **DON'T:** NEVER operate trains across a defective turnout frog positioned near tight-radius reverse curves with insufficient outer-rail superelevation.
- **WHEN:** Routing trains through a yard or industrial turnout containing a worn or defective frog coupled with short-radius reverse curvature.
- **WHY:** Insufficient outer-rail superelevation on tight reverse curves drives heavy wheel-flange lateral thrust against the defective frog point, allowing the flange to mount and run across the frog point and drop the wheels onto the ties immediately beyond it.
- **PROOF:** Jones v. Willcox (Supreme Court of South Carolina, 1908-02-10): logging train derailed killing engineer James A. Jones; post-wreck inspection found flange-like marks across the frog point and wheel marks on cross-ties immediately beyond the frog ($7,500 judgment). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-086` — subgrade_drainage_bearing (`PRIMARY`)
- **DON'T:** DO NOT run trains over soft, boggy trackbeds where saturated soil pumps mud and standing water onto cross-ties under axle load.
- **WHEN:** Operating rolling stock over poorly drained roadbed sections during wet conditions where ballast and soil containment have failed.
- **WHY:** Fluidized, saturated subgrade loses bearing stiffness and yields unevenly beneath dynamic axle loads, pumping mud onto the ties and creating localized cross-level dips and gauge instability that throw cars off the rails.
- **PROOF:** Jones v. Willcox (Supreme Court of South Carolina, 1908-02-10): witness arriving 20-30 minutes after fatal derailment observed mud and water slushing up onto the cross-ties precisely where wheel marks left the rails. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-087` — track_gauge_spreading_consist (`PRIMARY`)
- **DON'T:** NEVER assume straight, level track and slow 12 mph speeds prevent gauge-spreading derailments when cross-ties are unsound and loaded box cars trail empty flat cars.
- **WHEN:** Operating a mixed freight train at low speed (12 mph) on straight, level track in dry weather with front empty flat cars followed by rear loaded box cars over decayed ties.
- **WHY:** Unsound cross-ties fail to hold spike and rail-base lateral restraint even under modest buff/draft forces from heavy trailing box cars pushing lighter empty flat cars, allowing the gauge to widen and overturn the cars.
- **PROOF:** Duncan v. St. Louis, Iron Mountain & Southern Railway Co. (Supreme Court of Louisiana, 1899-06-12): at 12 mph in fine weather on straight, level track, insufficient sound ties let rails spread under 15-16 cars (front empty flat cars, rear loaded box cars), killing brakeman James Duncan. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-088` — carrier_liability_onboard_contractors (`PRIMARY`)
- **DON'T:** DO NOT assume onboard third-party contractor staff are owed passenger-level highest care, nor rely on private contract clauses to immunize negligence.
- **WHEN:** Litigating derailment injury or death claims involving third-party onboard workers (such as express messengers) operating under carrier-contractor immunity agreements.
- **WHY:** Courts hold that third-party workers performing transportation-related duties stand in a relation analogous to railway employees (owed ordinary employee care rather than highest passenger care under Railway Co. v. Voight), while state statutes voiding liability-immunity contracts still leave ordinary negligence claims enforceable.
- **PROOF:** Chicago & N. W. Ry. Co. v. O'Brien (Eighth Circuit, 1904-09-05): express messenger killed in Iowa derailment was not owed highest passenger care despite contractual immunity clauses being voided by Iowa statute. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-089` — derailment_forensic_reconstruction (`PRIMARY`)
- **DON'T:** NEVER treat the physical severity or condition of post-derailment wreckage alone as reliable evidence of pre-derailment train speed.
- **WHEN:** Reconstructing train velocity at the moment of derailment in safety investigations or litigation without objective speed-recorder or witness timing data.
- **WHY:** Post-impact car deformation and scatter depend heavily on terrain, car mass, coupling geometry, and secondary collisions, leaving no valid standard of comparison to map wreckage condition directly to pre-derailment speed.
- **PROOF:** Chicago & N. W. Ry. Co. v. O'Brien (Eighth Circuit, 1904-09-05): appellate court held little or no evidentiary value can be attached to the condition of the wreck as proof of train speed because there is no standard of comparison. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-090` — curve_overspeed_rail_fracture (`PRIMARY`)
- **DON'T:** NEVER exceed posted speed limits on sharp downhill curves with minimal (1-inch) superelevation, even if rail integrity appears intact.
- **WHEN:** Operating a train descending a steep grade into a sharp curve super-elevated to only one inch.
- **WHY:** Excess velocity on a sharply curved downgrade with low superelevation creates uncompensated outward centrifugal force that either fractures a multi-foot rail section under lateral wheel thrust or forces wheel climb, confounding post-wreck cause-versus-effect analysis.
- **PROOF:** Southern Ry. Co. v. Roberts (Supreme Court of Alabama, 1979-12-21, 380 So. 2d 774): train exceeding speed limit derailed on a sharp downhill 1-inch super-elevated curve near Old Fort, NC alongside a 7-foot broken rail section, resulting in engineer discharge and $100,000 FELA verdict. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-091` — forensic_evidence_preservation (`PRIMARY`)
- **DON'T:** NEVER destroy or discard a fractured rail section after internal testing following a derailment when employee or manufacturer claims remain unresolved.
- **WHEN:** Investigating a derailment involving a broken rail (such as a 7-foot fractured rail section) where FELA injury suits or third-party manufacturer defect claims are foreseeable.
- **WHY:** Destroying the physical rail after unilateral testing prevents independent verification of whether rail fracture was cause or effect, collapsing third-party contribution claims against the rail manufacturer and handing opposing counsel a devastating spoliation argument before the jury.
- **PROOF:** Southern Ry. Co. v. Roberts (Supreme Court of Alabama, 1979-12-21, 380 So. 2d 774): Southern Railway destroyed the 7-foot broken rail after testing; U.S. Steel won summary judgment on Southern's third-party complaint, and Roberts won a $100,000 jury verdict after counsel highlighted the rail's destruction. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-092` — incline_haulage_runaway_arrest (`PRIMARY`)
- **DON'T:** NEVER rely solely on an active haulage holding device (such as a barney) at an incline crest without stationary safety blocks or runaway arrestors.
- **WHEN:** Operating railcars over steep mountain inclines or tipple slopes where cars pass over a knuckle crest above downslope crew stations.
- **WHY:** If a loaded car detaches just over the knuckle, the holding device itself can break loose with the car, accelerating uncontrolled down the slope to demolish bottom-end tipple structures and kill receiving crew; Kentucky Statutes § 2726 subsec. 11 explicitly mandates independent safety blocks.
- **PROOF:** Wright v. Elkhorn Consolidation Coal & Coke Co. (Ky. Ct. App., 1918-12-10): a coal car and its barney holding device broke loose at the incline knuckle, demolishing the bottom tipple and killing dumper Adam Wright; Ky. Stat. § 2726 subsec. 11 mandated safety blocks on slopes and inclined planes. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-093` — maintenance_vehicle_headway (`PRIMARY`)
- **DON'T:** NEVER enforce a fixed-distance headway rule for maintenance-of-way hand-cars or allow trailing cars within 15–30 feet of a leading car.
- **WHEN:** Operating multiple hand-cars in convoy during track-relaying work across changing grades, speeds, and disturbed track conditions.
- **WHY:** Safe separation is not a fixed constant (such as 'four telegraph-poles') because stopping distance varies with speed, grade, and track condition; following within 15–30 feet eliminates braking margin when the leading car derails, causing a secondary collision among track workers.
- **PROOF:** Atchison, Topeka & Santa Fe Railroad v. Chance (Kan. Sup. Ct., 1896-06-06): court rejected a fixed 'four telegraph-poles' hand-car spacing rule as non-universal and noted the hindmost hand-car was 15 to 30 feet behind the middle hand-car when the latter derailed. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-094` — rail_joint_substructure_stability (`PRIMARY`)
- **DON'T:** NEVER leave loose rail joints over decayed cross-ties along grade-crossing approaches where locomotive axle loads depress the joint.
- **WHEN:** Operating main-line locomotives across street grade crossings and 300-foot approach zones bearing heavy steam or traction axle loads.
- **WHY:** Rotten cross-ties cannot support rails firmly, allowing loose rail joints to deflect downward under passing locomotive wheels; this cyclic joint pumping induces violent side-to-side locomotive sway across the crossing approach until the engine derails.
- **PROOF:** Jackson v. Atwood (Ind. Sup. Ct., 1923-06-29): at Division and Rowley streets in Evansville and 300 feet on each side, rotten cross-ties and loose rail joints allowed rails to go down under locomotive weight, swaying the engine side-to-side until derailment killed fireman Edward Atwood ($25,000 verdict). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-095` — rolling_stock_wheel_profile (`PRIMARY`)
- **DON'T:** NEVER couple a railcar with narrower wheel rims than the rest of the consist, especially over newly laid track sections.
- **WHEN:** Assembling freight consists operated over 4-foot-gauge or lightly laid iron rail lines that include newly constructed track segments.
- **WHY:** Narrower wheel rims reduce lateral tread bearing margin on the railhead, making that specific car disproportionately prone to dropping off the rail and repeatedly derailing on newer track geometry.
- **PROOF:** Hemphill v. . Lumber Co. (N.C. Sup. Ct., 1906-05-22): a car with narrower wheel rims than the other cars in a 4-foot-gauge lumber train repeatedly came off the track on the newer section of the road prior to the fatal derailment. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-096` — reverse_shoving_coupler_mismatch (`PRIMARY`)
- **DON'T:** NEVER bridge mismatched car coupler heights with a crooked bent link while backing a loaded train at 8–15 mph.
- **WHEN:** Running loaded freight or logging trains in reverse with a brakeman stationed on the exposed leading car farthest from the engine.
- **WHY:** Coupling mismatched car heights with an improvised crooked link creates a severe risk of link fracture and car break-in-two, forcing a brakeman to ride the exposed lead car end directly above potential derailment or uncoupling hazards.
- **PROOF:** Hemphill v. . Lumber Co. (N.C. Sup. Ct., 1906-05-22): unequal car heights required a crooked bent coupling link, forcing brakeman Hemphill to ride the front end of the backing train farthest from the engine to watch for link failure when the consist wrecked. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-097` — curve_gauge_spread_ties (`PRIMARY`)
- **DON'T:** NEVER dispatch trains over curved track where cross-ties are too rotten to retain spikes against lateral rail spread.
- **WHEN:** Operating steam-hauled loaded trains through curves even at 8–15 mph after prior foreman inspections identify decayed cross-ties.
- **WHY:** Lateral wheel-flange forces on a curve push the rails outward; when rotten cross-ties cannot hold spikes, the track gauge spreads under load and derails the train—which under North Carolina precedent also triggers a legal presumption of operator negligence.
- **PROOF:** Hemphill v. . Lumber Co. (N.C. Sup. Ct., 1906-05-22): despite prior foreman inspection confirming crossties were too rotten to hold spikes and rails, the train derailed at a curve where the track spread, triggering North Carolina's presumption of negligence for derailments. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-098` — carbody_structural_marshaling (`PRIMARY`)
- **DON'T:** NEVER marshal wooden-underframe box-cars with defective longitudinal sill beams adjacent to occupied open flat-cars during switching.
- **WHEN:** Switching mixed freight consists (such as 20-car trains of box-cars and flat-cars) from main lines onto spurs with crew riding flat-cars.
- **WHY:** Longitudinal buff and draft forces during switching overload weakened front-to-rear wooden framework beams, causing sudden total carbody collapse that precipitates superstructure and cargo directly onto the coupled flat-car deck and crushes crew.
- **PROOF:** Trice v. Southern Pacific Co. (Cal. Sup. Ct., 1916-12-18): while switching a 20-car freight train onto a spur at Thalheim, a wooden box-car with defective front-to-rear wooden framework beams collapsed completely, dumping structure and cargo onto the coupled flat-car ahead and killing brakeman Asa Philip McFarling. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-099` — ballast_rail_fatigue_bridges (`PRIMARY`)
- **DON'T:** NEVER operate passenger coaches over unballasted track laid with undersized, work-hardened ('crystallized') worn rails and decayed bridge fastenings.
- **WHEN:** Running common-carrier passenger service over aging timber bridges and unballasted roadbed subjected to coach axle loads.
- **WHY:** Absence of ballast removes lateral and vertical roadbed confinement while decayed ties and unstable bridge-timber fastenings yield under load, causing brittle, worn, work-hardened light rails to fail catastrophically beneath passenger coaches.
- **PROOF:** Graham v. Corvallis & E. R. Co. (Or. Sup. Ct., 1914-07-14): passenger injury suit arising west of Chitwood, Oregon, alleging unballasted roadbed, overly light/old/worn crystallized and hardened rails, decayed ties, and unstably fastened bridge timbers. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-100` — track_geometry_sag_curves (`PRIMARY`)
- **DON'T:** NEVER route a steep 5–6% downgrade directly into a sharp curve at the bottom of a sag before a steep opposing switchback upgrade.
- **WHEN:** Operating loaded trains on switchback grades where engineers must carry momentum (~12 mph) through the sag curve to climb the next grade.
- **WHY:** The opposing upgrade forces engineers to enter the sharp sag-bottom curve at high momentum instead of braking, concentrating peak centrifugal and flange-spreading lateral forces on the curved rails until the rails spread and overturn the locomotive.
- **PROOF:** Morgan v. Rainier Beach Lumber Co. (Wash. Sup. Ct., 1909-01-05): loaded log train descended a 5–6% grade for ~600 feet into a sharp curve before a steep climb to the second switchback switch, forcing ~12 mph momentum through the curve where rails spread and overturned the locomotive, crushing the engineer's leg. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-101` — repeat_derailment_lockout (`PRIMARY`)
- **DON'T:** NEVER continue dispatching loaded trains over a curve after repeated prior derailments there and an explicit crew defect complaint within the prior week.
- **WHEN:** Operating locomotives and loaded cars over curved trackage with unrepaired track defects following prior engine and car derailments at the same spot.
- **WHY:** Unremediated gauge and tie weakness at a curve that has already derailed an engine and cars worsens with every pass, guaranteeing repeat rail spread under heavy locomotive axle loads and severe crushing injuries when the locomotive overturns.
- **PROOF:** Morgan v. Rainier Beach Lumber Co. (Wash. Sup. Ct., 1909-01-05): another engineer's locomotive had previously derailed at the same curve, a car had derailed there and elsewhere less than a week earlier, and the injured engineer had complained to the foreman under a week before the rails spread under his engine. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `RAIL-102` — freight_train_slack_management (`PRIMARY`)
- **DON'T:** DO NOT suddenly yank the throttle to pull harder when a long freight train's coupler slack is bunched up.
- **WHEN:** Accelerating a multi-mile freight train from a coast or bunched state while rear cars are still holding back.
- **WHY:** Loose slack runs out car by car until the last bit vanishes, slamming hundreds of thousands of pounds of jerk onto couplers that can snap the train in two, tear the air hoses apart, and trigger an uncontrolled emergency brake slam across the entire consist.
- **PROOF:** Brassline Stories ('Why Slack Action is a Train Conductor's Worst Nightmare') explanation of rapid slack running out snapping couplers and tearing air hoses. ([source](https://www.youtube.com/watch?v=5b9unlGuJGo))

### `RAIL-103` — curve_draft_force_string_lining (`PRIMARY`)
- **DON'T:** NEVER apply heavy pulling (draft) force on a long freight consist with light cars while negotiating a sharp curve.
- **WHEN:** Pulling a multi-thousand-ton freight train around a sharp horizontal curve under high coupler tension.
- **WHY:** Taut couplers act like a tight string pulled straight rather than following the curve, tugging light cars inward toward the inside of the bend until a wheel flange is lifted up and over the rail in a string-lining derailment.
- **PROOF:** Brassline Stories ('Why Slack Action is a Train Conductor's Worst Nightmare') breakdown of string lining derailments under heavy curve tension. ([source](https://www.youtube.com/watch?v=5b9unlGuJGo))

### `RAIL-104` — curve_buff_force_jackknifing (`PRIMARY`)
- **DON'T:** NEVER allow heavy compressive buff (squeeze) forces to build up across a long train while moving through a curve.
- **WHEN:** Braking from the head end or compressing coupler slack while a long freight train spans a curved track section.
- **WHY:** Because a train behaves like a chain you cannot push, compressive buff forces buckle the cars sideways like a folding pocket knife, forcing wheels outward and off the rails in a jackknifing derailment.
- **PROOF:** Brassline Stories ('Why Slack Action is a Train Conductor's Worst Nightmare') analysis of heavy squeeze on curves causing jackknifing derailments. ([source](https://www.youtube.com/watch?v=5b9unlGuJGo))

### `RAIL-105` — freight_consist_weight_marshaling (`PRIMARY`)
- **DON'T:** DO NOT marshal or sandwich a light empty freight car (~25 tons) between heavy loaded cars (100+ tons) in a long consist.
- **WHEN:** Building a mixed-weight freight train consist in a yard before operating over curves and undulating grades.
- **WHY:** An empty car weighs roughly a quarter of a 100+ ton loaded car and lacks vertical weight to keep its wheels seated on the rails, so heavy adjacent cars can easily pull it inward (string lining) or push it outward (jackknifing) off the track during slack surges.
- **PROOF:** Brassline Stories ('Why Slack Action is a Train Conductor's Worst Nightmare') warning on ~25-ton empty cars sandwiched between 100+ ton loaded cars, noting railroads place heavy loads forward and empties toward the rear. ([source](https://www.youtube.com/watch?v=5b9unlGuJGo))

### `RAIL-108` — pneumatic_brake_propagation_delay (`PRIMARY`)
- **DON'T:** DO NOT apply air brakes abruptly assuming a long freight train decelerates simultaneously from front to back.
- **WHEN:** Initiating a brake pipe pressure reduction at speed on a mile-plus freight train using pneumatic signaling.
- **WHY:** The pressure-drop signal travels car by car down the brake pipe over several seconds, so front cars slow while rear cars still roll at full speed, crashing thousands of tons forward into the front cars as slack slams shut.
- **PROOF:** Brassline Stories ('Why Slack Action is a Train Conductor's Worst Nightmare') and The Why Express ('Why Can't a Train Stop?') on front-to-back brake pipe propagation delay causing violent slack run-in collisions. ([source](https://www.youtube.com/watch?v=5b9unlGuJGo))

### `RAIL-109` — wheel_rail_adhesion_braking_limit (`PRIMARY`)
- **DON'T:** DO NOT squeeze freight brake shoes harder than the traction ceiling of the ~0.4 square inch steel-on-steel wheel contact patch.
- **WHEN:** Applying maximum braking force on a loaded railcar carrying ~36,000 pounds per wheel on steel rails.
- **WHY:** Every bit of braking force for a 36,000-pound wheel load must pass through a dime-sized (~0.4 sq in) steel-on-steel contact patch; squeezing past that grip ceiling locks the wheel into a slide, cutting braking friction and grinding a flat spot into the wheel.
- **PROOF:** The Why Express ('Why Can't a Train Stop? (It Needs a Mile)') detailing the ~0.4 sq in dime-sized contact patch holding 36,000 lbs and locking/grinding flat spots when brakes squeeze too hard. ([source](https://www.youtube.com/watch?v=D3myrwCg4ik))

### `RAIL-110` — emergency_air_brake_commitment (`PRIMARY`)
- **DON'T:** DO NOT move the locomotive brake valve into emergency unless committed to a complete zero-pressure stop that cannot be recalled.
- **WHEN:** Operating a 90 psi Westinghouse automatic air brake freight train at speed when choosing between service and emergency braking.
- **WHY:** Moving the valve to emergency rapidly vents the ~90 psi brake pipe all the way to zero, triggering local vents down the train and dumping both reservoirs into every brake cylinder; once initiated, it cannot be called back and still requires a mile or more to stop from 55 mph.
- **PROOF:** The Why Express ('Why Can't a Train Stop? (It Needs a Mile)') breakdown of Westinghouse emergency brake venting from 90 psi to zero and irreversible reservoir dump. ([source](https://www.youtube.com/watch?v=D3myrwCg4ik))

### `RAIL-111` — unsignaled_switch_speed_control (`PRIMARY`)
- **DON'T:** NEVER run a freight train at full line speed through trackage where the crew has no advance notice of switch positions.
- **WHEN:** Operating through un-signaled territory or approaching switches without advance cab or wayside position indication.
- **WHY:** Even with immediate emergency braking at 55 mph, a 6,000-ton train requires a mile or more to stop; crews with no advance switch notice cannot stop short of a misaligned switch, leading to catastrophic siding collisions such as the fatal chlorine tank car puncture.
- **PROOF:** The Why Express ('Why Can't a Train Stop? (It Needs a Mile)') citing the NTSB recommendation after a misaligned siding switch collision killed 9 people and forced 5,400 evacuations from a punctured chlorine tank car. ([source](https://www.youtube.com/watch?v=D3myrwCg4ik))

### `RAIL-112` — grade_crossing_stopping_envelope (`PRIMARY`)
- **DON'T:** DO NOT treat the federal 20-second minimum crossing warning threshold as sufficient distance for a through train to stop.
- **WHEN:** Evaluating highway-rail grade crossing safety margins for through freight trains running at ~55 mph.
- **WHY:** At 55 mph, a train covers ~1,600 feet in 20 seconds while needing a mile or more (5,280+ feet) to stop even in emergency, meaning crossing gates only give motorists time to stop for the train—never giving the train enough distance to stop for a stalled obstruction.
- **PROOF:** The Why Express ('Why Can't a Train Stop? (It Needs a Mile)') comparing the 20-second (~1,600 ft at 55 mph) federal warning minimum against >1 mile stopping distance and 2,268 US crossing collisions (259 deaths) in 2024. ([source](https://www.youtube.com/watch?v=D3myrwCg4ik))

### `RAIL-114` — long_train_internal_derailment_forces (`PRIMARY`)
- **DON'T:** DO NOT assume obeying the posted curve speed limit prevents derailment when running an ultra-long, multi-mile freight consist downhill.
- **WHEN:** Operating a ~2-mile (178-car) freight train downhill through a curve posted at 30 mph.
- **WHY:** Even below the limit at 29 mph with zero external obstacles, internal train-length slack and lateral buff/draft forces generated by the consist itself can throw dozens of cars off the track, as shown in the August 2017 Pennsylvania derailment of 33 cars and 3 ruptured tank cars.
- **PROOF:** Rivetfall ('Why This 2-Mile Freight Train Derailed Itself') documenting the August 2017 Pennsylvania derailment of a 178-car, 2-mile train doing 29 mph in a 30 mph curve where 33 cars derailed and 3 tank cars ruptured. ([source](https://www.youtube.com/watch?v=IJeA3JyNkfs))

### `RAIL-116` — freight_coupler_draft_force_limits (`PRIMARY`)
- **DON'T:** DO NOT add extra locomotives to the head end of a 10,000–18,000 ton freight train to climb a grade when coupler tension approaches 325,000–400,000 pounds.
- **WHEN:** Operating heavy freight trains uphill on grades (e.g., 1 foot rise per 100 ft adding ~20 lb/ton drag) with all locomotives positioned at the front.
- **WHY:** Every trailing car hangs from the single coupler between the last locomotive and the first car; adding more front power does not share the load and only pulls harder on that single piece of steel until the ~80-lb Janney knuckle snaps as a mechanical fuse.
- **PROOF:** Rivetfall analysis of long-train coupler physics citing US studies showing draft breakage between 325,000 and 400,000 lb (e.g., 360,000 lb on an 18,000-ton train on a 1% grade). ([source](https://www.youtube.com/watch?v=IJeA3JyNkfs))

### `RAIL-117` — train_slack_action_cushioned_draft_gear (`PRIMARY`)
- **DON'T:** DO NOT operate a 150+ car freight train—especially auto-rack consists with 10+ inch cushioned couplers—as a rigid body based solely on cab motion.
- **WHEN:** Applying throttle or brake changes on long manifests or cushioned car-carrier trains with substantial longitudinal free slack.
- **WHY:** Coupler play turns the train into a giant steel spring where one end can compress while the other end stretches simultaneously; the engineer at the front cannot see the rear dynamics, causing violent car-to-car run-ins and run-outs.
- **PROOF:** Rivetfall breakdown of slack action citing a 178-car Pennsylvania train (~15 ft of slack at 1 inch per connection) and a car-carrier train hiding ~178 ft of cushion movement. ([source](https://www.youtube.com/watch?v=IJeA3JyNkfs))

### `RAIL-118` — pneumatic_air_brake_propagation_lag (`PRIMARY`)
- **DON'T:** NEVER expect pneumatic air brakes to slow the rear of a 150+ car train simultaneously when reducing brake-pipe pressure from the lead locomotive.
- **WHEN:** Initiating either normal service braking (2–3 minute buildup) or emergency braking (~17 seconds) on long air-braked freight consists.
- **WHY:** The pressure drop propagates sequentially car by car from front to rear, causing the head end to decelerate while the back cars remain unbraked and push forward, driving severe compressive slack run-ins.
- **PROOF:** Rivetfall citing a government study of older brake equipment on a 150-car train requiring 2–3 minutes for full normal brake buildup and ~17 seconds even in emergency braking. ([source](https://www.youtube.com/watch?v=IJeA3JyNkfs))

### `RAIL-119` — ecp_brake_battery_timeout_securement (`PRIMARY`)
- **DON'T:** DO NOT rely on disconnected electric brakes to hold a multi-mile train indefinitely while one operator walks 200+ cars setting manual handbrakes one by one.
- **WHEN:** An inter-car cable separation triggers an emergency electric-brake stop on a ~2-mile train (e.g., 268 cars) with only a single driver on board.
- **WHY:** Electric brakes on disconnected cars run on batteries engineered to switch off after 1 hour; if manual handbrake securement exceeds 60 minutes, the brakes release automatically and launch an uncontrolled heavy runaway.
- **PROOF:** Rivetfall case study of the November 2018 Western Australia 268-car (~47,000-ton) iron ore train whose disconnected electric brakes timed out after 1 hour during manual handbrake application. ([source](https://www.youtube.com/watch?v=IJeA3JyNkfs))

### `RAIL-120` — unmanned_cab_runaway_prevention (`PRIMARY`)
- **DON'T:** NEVER leave the locomotive cab unmanned on a grade or mainline while a heavy train is held only by time-limited electric brake batteries.
- **WHEN:** Securing or inspecting a stopped electrically braked train after a line or cable fault when battery backup power has a 1-hour automatic cutoff.
- **WHY:** Once the 1-hour battery timer expires and the brakes let go, nobody is in the cab to restore braking or arrest acceleration, turning tens of thousands of tons into a high-speed unmanned runaway that must be deliberately derailed to stop.
- **PROOF:** Rivetfall account of the November 2018 Australian runaway: while the solo driver was out setting front handbrakes, the ~47,000-ton train rolled 57 miles in 46 minutes at up to 100 mph until intentionally derailed. ([source](https://www.youtube.com/watch?v=IJeA3JyNkfs))

### `RAIL-121` — freight_train_makeup_tonnage_placement (`PRIMARY`)
- **DON'T:** NEVER marshal large blocks of empty freight cars at the front of a long train directly ahead of heavy loaded cars carrying most of the train's tonnage.
- **WHEN:** Marshaling mixed-weight freight consists scheduled to traverse steep mountain grades and curved track alignments.
- **WHY:** Trains stay on the rails primarily via vertical weight pressing each wheel flange onto the railhead; heavy rear cars pushing downhill against light empty lead cars create severe lateral squeeze forces that push the empty cars sideways off curves.
- **PROOF:** Rivetfall analysis of the Pennsylvania derailment where 36 of the first 42 cars were empty (10% of weight) ahead of 90% rear tonnage, prompting investigators to order empty blocks moved toward the rear. ([source](https://www.youtube.com/watch?v=IJeA3JyNkfs))

### `RAIL-122` — handbrake_abuse_empty_cars_descent (`PRIMARY`)
- **DON'T:** NEVER leave handbrakes applied on empty freight cars to control speed or help hold a train back during a downhill descent.
- **WHEN:** Moving a train down a mountain grade after stopping, especially when empty cars are positioned near the head end.
- **WHY:** Applied handbrakes on low-weight empty cars lock the wheels so they slide rather than turn; sliding friction overheats the wheel treads until metal builds up on the surface, defeating the inner steel flange lip and causing derailment on curves.
- **PROOF:** Rivetfall breakdown of the Pennsylvania derailment at 4:54 AM: 31 of the 33 derailed cars had handbrakes on, car 35 (empty) came off in a curve, and investigators banned using handbrakes on empty cars for speed control. ([source](https://www.youtube.com/watch?v=IJeA3JyNkfs))

### `RAIL-124` — curve_stringlining_draft_dynamics (`PRIMARY`)
- **DON'T:** DO NOT apply excessive pulling (draft) force through a curve when light empty cars are marshaled between head-end power and heavy trailing cars.
- **WHEN:** Pulling hard uphill or accelerating a long mixed-weight freight train around sharp track curvature.
- **WHY:** High tensile force tries to pull the curved train into a straight chord; while heavy trailing cars stay planted on the rails, light cars lack downward wheel load and are tipped toward the inside of the curve.
- **PROOF:** Rivetfall explanation of curve stringlining physics—pulling hard on both ends of a curved consist like a necklace causes heavy rear resistance to pull light middle cars inward off the track. ([source](https://www.youtube.com/watch?v=IJeA3JyNkfs))

### `RAIL-125` — curve_buff_squeeze_derailment (`PRIMARY`)
- **DON'T:** DO NOT apply heavy front-end braking in a curve while heavy rear tonnage is pushing downhill against light empty cars ahead of it.
- **WHEN:** Descending a grade into a curve with concentrated heavy loaded cars behind light empty cars at the front.
- **WHY:** Retarding the front while heavy rear cars push down the grade creates extreme compressive buff forces across the light cars; without enough axle weight to keep the wheel flanges seated, the squeezed cars buckle sideways off the rails.
- **PROOF:** Rivetfall analysis of the Pennsylvania curve derailment ('In Pennsylvania, it was the squeeze'), where empty car 35 was squeezed off the track by 90% rear tonnage pushing downhill. ([source](https://www.youtube.com/watch?v=IJeA3JyNkfs))

### `RAIL-001` — air_brake_failsafe_logic (`ENCYC`)
- **DON'T:** NEVER design or configure a railway air brake system so that positive air-line pressure is required to apply the brakes rather than to release them.
- **WHEN:** Multi-car railway rolling stock operating with compressed-air continuous braking.
- **WHY:** In a fail-safe Westinghouse system, full air pressure holds brakes released while pressure reduction or loss applies them; requiring positive pressure to brake would leave cars unbraked upon train-line pressure loss or rupture.
- **PROOF:** George Westinghouse fail-safe railway air brake (patented April 13, 1869). ([source](https://en.wikipedia.org/wiki/Railway_air_brake))

### `RAIL-002` — air_brake_reservoir_charge (`ENCYC`)
- **DON'T:** NEVER dispatch or attempt to operate Westinghouse-air-braked railcars without adequately charged per-car air reservoirs.
- **WHEN:** Charging, releasing, and braking multi-car trains equipped with Westinghouse compressed-air brakes.
- **WHY:** Brake application upon train-line air pressure reduction relies on compressed air stored locally in each car's reservoir; uncharged reservoirs deprive cars of stored braking energy when line pressure drops.
- **PROOF:** Westinghouse railway air brake per-car reservoir architecture. ([source](https://en.wikipedia.org/wiki/Railway_air_brake))

### `RAIL-003` — commuter_speed_control (`ENCYC`)
- **DON'T:** NEVER operate multi-car commuter trains above safe speed limits on alignments adjacent to buildings or tight urban corridors.
- **WHEN:** Multi-car commuter rail service (e.g., 7-car trainsets) approaching urban junctions/stations adjacent to residential or commercial buildings.
- **WHY:** Excessive speed causes the train to leave the tracks; the kinetic weight of trailing cars drives lead carriages into adjacent structures, forcing the lead car into ground-floor spaces and crushing the second car into an L-shape against building corners.
- **PROOF:** 2005 Amagasaki derailment on JR West Fukuchiyama Line (106 passengers and driver killed, 562 injured). ([source](https://en.wikipedia.org/wiki/2005_Amagasaki_derailment))

### `RAIL-004` — freight_securement (`ENCYC`)
- **DON'T:** NEVER leave a loaded hazardous-freight train unattended on a sloped main line without an independent backup safety mechanism.
- **WHEN:** Heavy hazardous-liquid unit train (73 cars of Bakken Formation crude oil) parked on a 1.2% main-line grade
- **WHY:** Without an attendant or backup safety system, loss of primary braking allows gravity to accelerate the consist down the 1.2% grade into populated areas, derailing and exploding multiple tank cars (>30 buildings destroyed, widespread petroleum contamination).
- **PROOF:** Lac-Mégantic rail disaster (73-car Bakken crude oil train, 47 killed, 1 km blast radius) ([source](https://en.wikipedia.org/wiki/Lac-M%C3%A9gantic_rail_disaster))

### `RAIL-005` — freight_securement (`ENCYC`)
- **DON'T:** NEVER park a heavy freight consist on a 1.2% or steeper grade with an insufficient number of manually applied handbrakes.
- **WHEN:** Stationary loaded freight cars held on a 1.2% descending main-line grade
- **WHY:** Down-slope gravitational force of the heavy consist overcomes insufficient handbrake friction once primary holding fades, initiating an uncontrolled runaway derailment.
- **PROOF:** Lac-Mégantic rail disaster (TSB Canada principal finding: failure to set enough handbrakes) ([source](https://en.wikipedia.org/wiki/Lac-M%C3%A9gantic_rail_disaster))

### `RAIL-006` — high_speed_corridor_design (`ENCYC`)
- **DON'T:** NEVER construct or retain road-grade level crossings on high-speed railway corridors instead of overpasses or tunnels.
- **WHEN:** High-speed rail lines intersecting roadways, paths, or runways
- **WHY:** At-grade intersections expose high-speed trains to road-traffic intrusions that are incompatible with high-speed kinetic energy and stopping distances; grade separation via overpass or tunnel is required.
- **PROOF:** European high-speed rail operations (virtually non-existent road-grade crossings vs >100,000 conventional European crossings) ([source](https://en.wikipedia.org/wiki/Level_crossing))

### `RAIL-007` — high_speed_operations (`ENCYC`)
- **DON'T:** NEVER continue running a high-speed train over railroad switches (points) without halting after a wheel rim fracture or abnormal running event.
- **WHEN:** High-speed passenger consist approaching turnouts/switches after wheel-rim failure
- **WHY:** Passing over switch points with a broken wheel causes the detached rim segment to jam and reverse the points mid-consist, forcing trailing carriages onto a diverging track and causing catastrophic derailment.
- **PROOF:** Eschede train disaster (failure to stop train before switch points) ([source](https://en.wikipedia.org/wiki/Eschede_train_disaster))

### `RAIL-008` — high_speed_operations (`ENCYC`)
- **DON'T:** NEVER enter a sharp terminal-approach curve at over twice its posted 80 km/h (50 mph) speed limit.
- **WHEN:** High-speed train approaching a bend ~4 km outside a station posted at 80 km/h (50 mph)
- **WHY:** Entering the curve at >160 km/h (over 2x posted speed) exceeds lateral flange and curve containment limits, derailing all 13 train cars and overturning four passenger coaches.
- **PROOF:** Santiago de Compostela derailment (Alvia high-speed train, 79 killed, 178 injured) ([source](https://en.wikipedia.org/wiki/Santiago_de_Compostela_derailment))

### `RAIL-009` — high_speed_rolling_stock (`ENCYC`)
- **DON'T:** DO NOT deploy high-speed train wheel designs whose rim geometry permits fatigue crack initiation under service loads.
- **WHEN:** High-speed passenger rail operations (e.g., ICE 1 on Hanover-Hamburg line)
- **WHY:** A single fatigue crack propagates to fracture on the wheel rim; a detached rim fragment catches in a railroad switch (points), throwing the switch under the moving train and splitting carriages across two tracks.
- **PROOF:** Eschede train disaster (ICE 1, 101 killed, >=88 injured) ([source](https://en.wikipedia.org/wiki/Eschede_train_disaster))

### `RAIL-010` — hsr_signal_integrity (`ENCYC`)
- **DON'T:** NEVER rely on moderate cruising speeds (<=99 km/h / 62 mph) as a safety margin when signaling systems fail to warn a following train of a stationary train on the same track.
- **WHEN:** High-speed rail lines (including elevated viaduct sections) even when trains travel at <=99 km/h (62 mph).
- **WHY:** Faulty signal design that fails to detect or warn of a stationary preceding train allows a following train to strike it from behind, causing catastrophic derailment and viaduct carriage falls even below true high-speed regimes.
- **PROOF:** 2011 Wenzhou high-speed train collision on the Yong-Tai-Wen railway viaduct (40 killed, >=192 injured, 4 carriages fell off viaduct). ([source](https://en.wikipedia.org/wiki/Wenzhou_train_collision))

### `RAIL-011` — loading_gauge_clearance (`ENCYC`)
- **DON'T:** NEVER operate a rail vehicle or cargo load whose 2D cross-section exceeds the corridor's loading gauge envelope.
- **WHEN:** Rolling stock sizing and freight load configuration on any railway track corridor.
- **WHY:** All rail vehicles and maximum-sized loads must stay inside the 2D loading gauge envelope encompassing the track and vehicle cross-section; exceeding it violates guaranteed trackside clearances.
- **PROOF:** Railway loading gauge 2D maximum vehicle-and-load envelope rule. ([source](https://en.wikipedia.org/wiki/Track_gauge))

### `RAIL-012` — pneumatic_braking (`ENCYC`)
- **DON'T:** NEVER operate a train without verifying that air-brake pipe valves between every wagon are open along the entire consist.
- **WHEN:** Multi-wagon trains coupled with continuous air-brake piping after switching or crew intervention
- **WHY:** An accidentally closed inter-wagon pipe valve isolates all downstream wagons from air-brake actuation, drastically reducing total braking power so the train cannot stop safely and becomes a runaway.
- **PROOF:** 1953 Pennsylvania Railroad train wreck and 1988 Gare de Lyon train accident ([source](https://en.wikipedia.org/wiki/Runaway_train))

### `RAIL-013` — post_buckling_capacity (`ENCYC`)
- **DON'T:** NEVER apply additional unredistributed load to an already buckled structural member unless the surrounding assemblage is explicitly engineered for post-buckling load sharing or buckled-skin load carrying.
- **WHEN:** Structural members that have already deformed past critical buckling load without immediate complete collapse.
- **WHY:** Incremental loading beyond the buckling point triggers large, unpredictable deformations and can cause complete loss of the member's load-carrying capacity unless loads redistribute into an engineered surrounding structure.
- **PROOF:** Post-buckling collapse behavior vs. engineered aircraft thin-skin post-buckling load redistribution. ([source](https://en.wikipedia.org/wiki/Buckling))

### `RAIL-014` — rail_metallurgy_maintenance (`ENCYC`)
- **DON'T:** NEVER maintain full line speed over mainline rail sections exhibiting unaddressed rolling contact fatigue (RCF) defects.
- **WHEN:** High-speed or high-tonnage mainline steel rails accumulating rolling contact fatigue
- **WHY:** Cyclic wheel loads propagate RCF cracks through the rail until brittle/sudden rail fracture occurs under traffic, derailing passenger trains at line speed.
- **PROOF:** Hatfield rail crash (4 killed, >70 injured; nationwide speed restrictions) ([source](https://en.wikipedia.org/wiki/Hatfield_rail_crash))

### `RAIL-015` — rail_wheel_tribology (`ENCYC`)
- **DON'T:** NEVER leave rails or wheels containing subsurface crack-like flaws such as white etching cracks in continued cyclic rolling/sliding service.
- **WHEN:** Wheel-on-rail rolling/sliding contact where small contact patches create very high contact pressure
- **WHY:** Repeated passes of high contact-pressure wheels nucleate white etching cracks that grow and coalesce into larger cracks, producing surface spalling or complete rail break and derailment.
- **PROOF:** Rolling contact fatigue (RCF) rail break and surface spalling failure mechanism ([source](https://en.wikipedia.org/wiki/Rolling_contact_fatigue))

### `RAIL-016` — signaling_manual_authority (`ENCYC`)
- **DON'T:** NEVER permit a train to pass stop boards, hand signals, or a limit point specified by verbal or written railway regulations without explicit movement authority.
- **WHEN:** Degraded, shunting, or manually controlled railway movements governed by stop boards, hand signals, or verbal/written regulatory authorisations (distinct from buffer stops).
- **WHY:** Crossing manual or regulatory stop boundaries without authority constitutes a Signal Passed at Danger (SPAD), violating safe block/track occupancy protection when automated signaling is absent or bypassed.
- **PROOF:** Directive 2014/88/EU Signal Passed at Danger (SPAD) unauthorised movement criteria (excluding buffer stops). ([source](https://en.wikipedia.org/wiki/Signal_passed_at_danger))

### `RAIL-017` — signaling_movement_authority (`ENCYC`)
- **DON'T:** NEVER allow any part of a train to proceed past a trackside colour-light signal or semaphore at danger, past an order to stop when a Train Protection System (TPS) is non-operational, or beyond the end of a TPS safety-related movement authority.
- **WHEN:** Any mainline or transit railway operation operating under trackside signals, semaphores, or an active/degraded Train Protection System (TPS).
- **WHY:** Proceeding beyond authorised movement boundaries constitutes an unauthorised movement (SPAD/SSO), eliminating signal-enforced train separation and creating immediate collision or overrun hazards.
- **PROOF:** Directive 2014/88/EU Signal Passed at Danger (SPAD) / US Stop Signal Overrun (SSO) definition. ([source](https://en.wikipedia.org/wiki/Signal_passed_at_danger))

### `RAIL-018` — structural_buckling_mechanics (`ENCYC`)
- **DON'T:** NEVER design compressive columns or shear-loaded plates solely against material yield/failure stress without checking Euler's critical load and Johnson's parabolic buckling criteria.
- **WHEN:** Structural components under gradually increasing axial compression or shear loading.
- **WHY:** Once load reaches the critical buckling threshold, sudden geometric deformation (column bowing or plate wrinkling) occurs even while internal material stresses remain well below material failure limits.
- **PROOF:** Euler's critical load and Johnson's parabolic structural buckling instability. ([source](https://en.wikipedia.org/wiki/Buckling))

### `RAIL-019` — structure_gauge_clearance (`ENCYC`)
- **DON'T:** NEVER allow bridges, platforms, or lineside equipment to encroach inside the railway structure gauge outline.
- **WHEN:** Design, placement, and maintenance of bridges, station platforms, and lineside equipment along rail corridors.
- **WHY:** The structure gauge defines the protected clearance boundary around the loading gauge; any structural encroachment inside this outline creates direct collision risk for compliant trains and loads.
- **PROOF:** Railway structure gauge non-encroachment standard. ([source](https://en.wikipedia.org/wiki/Track_gauge))

### `RAIL-020` — track_civil_structures (`ENCYC`)
- **DON'T:** NEVER locate unshielded concrete overpass support pillars immediately downstream of high-speed railroad switches without derailment containment.
- **WHEN:** High-speed railway lines with road overpasses positioned directly beyond turnouts/points
- **WHY:** Carriages split onto separate tracks at a fouled switch derail laterally into the bridge piers, collapsing the concrete road deck directly onto passenger coaches and causing rear cars and the rear power car to slam into the wreckage.
- **PROOF:** Eschede train disaster (collapsed concrete road bridge crushing two carriages) ([source](https://en.wikipedia.org/wiki/Eschede_train_disaster))

### `RAIL-021` — track_gauge_compatibility (`ENCYC`)
- **DON'T:** NEVER route rail vehicles onto a railway network whose track gauge does not match the vehicle's wheelsets.
- **WHEN:** Rolling stock deployment or cross-network operation between railway lines.
- **WHY:** Track gauge fixes the exact distance between the two rails; incompatible wheelset spacing physically prevents safe vehicle operation and blocks cross-network interoperability.
- **PROOF:** Track gauge wheelset compatibility constraint across rail networks. ([source](https://en.wikipedia.org/wiki/Track_gauge))

### `RAIL-022` — traction_electrification_safety (`ENCYC`)
- **DON'T:** NEVER install an exposed continuous live third rail along street-running or non-grade-separated alignments.
- **WHEN:** Street-running tramways or rail corridors not fully segregated from the outside environment.
- **WHY:** An exposed rigid live conductor rail alongside or between running rails creates an unacceptable electrical injury hazard unless isolated by full grade separation or replaced by segmented ground-level power energized only under a covering vehicle.
- **PROOF:** Third-rail grade-separation safety constraint vs. street-running segmented ground-level power supply. ([source](https://en.wikipedia.org/wiki/Third_rail))

### `RAIL-023` — yard_and_siding_operations (`ENCYC`)
- **DON'T:** NEVER leave parked trains or cut-off railcars unsecured without tying down a sufficient number of manual hand brakes.
- **WHEN:** Parked consists or cut-off railcars left stationary adjacent to or grading toward main-line tracks
- **WHY:** Without adequate manual hand brakes tied down, unbraked rolling stock rolls onto the active main line, resulting in derailment or collision with another train.
- **PROOF:** Runaway train wrecks from unattended rolling stock rolling onto main lines ([source](https://en.wikipedia.org/wiki/Runaway_train))

## Tier A — Empirical Failure Modes & Postmortems (27)

### `RAIL-066` — broken_rail_derailment_prevention (`PRIMARY`)
- **DON'T:** NEVER rely on reactive train deceleration after rail-break initiation to prevent derailments on heavy-haul lines.
- **WHEN:** When operating heavy-haul freight trains over track sections containing cracks, large defects, or defective welds.
- **WHY:** Many rail breaks fracture directly as a heavy-haul train passes over a pre-existing crack, large defect, or defective weld, leaving insufficient distance and time for the train to slow down before derailing; mitigation requires pre-passage risk prediction and live monitoring such as ultrasonic broken rail detection.
- **PROOF:** Rail break and derailment prediction using Probabilistic Graphical Modelling (South African Iron Ore line study) ([source](http://arxiv.org/abs/2208.11940v1))

### `RAIL-067` — rail_track_perception_evaluation (`PRIMARY`)
- **DON'T:** NEVER evaluate automated rail track perception solely with instance-coupled, pixel-threshold line detection metrics.
- **WHEN:** When benchmarking vision-based rail track detection models for automated train operation across real-world scenarios.
- **WHY:** Conventional line detection metrics entangle geometric track localization accuracy with instance-level grouping and fail to normalize error against physical track scale; segment-based metrics like LineAP are needed to decouple geometric accuracy from grouping using a track-width-based distance threshold approximating a fixed real-world distance.
- **PROOF:** Railway Artificial Intelligence Learning Benchmark (RAIL-BENCH): A Benchmark Suite for Perception in the Railway Domain (LineAP metric) ([source](http://arxiv.org/abs/2604.22507v2))

### `RAIL-068` — workshop_permit_safety_governance (`PRIMARY`)
- **DON'T:** NEVER manage hazardous Permit-to-Work (PTW) authorizations and incident tracking via fragmented manual paper workflows in large railway workshops.
- **WHEN:** When governing rolling-stock maintenance across high-headcount railway workshops with frequent mechanical hazards.
- **WHY:** Fragmented manual workflows delay hazardous-work permit approvals (~35% slower than digitized IS 17893:2022 PTW workflows), degrade incident reporting response times (~40% slower), and leave incomplete documentation and workforce validation gaps amid high rates of lacerations (28.7%) and abrasions (21%).
- **PROOF:** Integrated Digital Management System for Railway Workshops (Indian Railway workshops safety evaluation: 28.7% lacerations, 21% abrasions, IS 17893:2022) ([source](http://arxiv.org/abs/2605.00840v1))

### `RAIL-069` — double_track_breakage_current_sensing (`PRIMARY`)
- **DON'T:** DO NOT attempt to isolate broken rails on double-track sections without measuring all eight rail currents across both emitting and receiving ends.
- **WHEN:** When electronically verifying double-track integrity before railway traffic starts and discriminating which track and rail failed.
- **WHY:** Breakage detection and discrimination between tracks and between internal, external, or dual-rail fractures depend on evaluating current imbalances across all eight end-node currents (one per rail at emitting and receiving ends); omitting any boundary current eliminates the differential signature needed to localize the damaged rail.
- **PROOF:** Advanced monitoring of rail breakage in double-track railway lines by means of PCA techniques (eight-current emitting/receiving node architecture) ([source](http://arxiv.org/abs/2402.02613v1))

### `RAIL-070` — pca_rail_break_zone_localization (`PRIMARY`)
- **DON'T:** NEVER rely on single-fault PCA third-phase zone localization when multiple concurrent rail breakages occur in a track section.
- **WHEN:** When running three-phase PCA current-imbalance classifiers across an 8 km double-track monitoring section with more than one active break.
- **WHY:** The PCA localization pipeline only identifies breakage presence and damaged track/rail in phases one and two; its third phase, which estimates the most likely longitudinal zone along the section, is strictly valid only if there is a single breakage and loses spatial validity under simultaneous breaks.
- **PROOF:** Advanced monitoring of rail breakage in double-track railway lines by means of PCA techniques (three-phase single-breakage zone constraint) ([source](http://arxiv.org/abs/2402.02613v1))

### `RAIL-071` — pca_rail_break_training_coverage (`PRIMARY`)
- **DON'T:** DO NOT deploy PCA-based rail-breakage zone classifiers trained solely on sparse opportunistic live-track fault recordings.
- **WHEN:** When formulating rail-breakage localization along double-track sections as a supervised Principal Component Analysis classification problem.
- **WHY:** PCA classification requires a substantial number of labeled current measurements for every breakage pattern and localization zone; because real-world broken-rail fault samples are scarce across all patterns, classifiers fail to generalize without controlled multi-zone hardware-simulator measurements (e.g., an 8 km double-track simulator).
- **PROOF:** Advanced monitoring of rail breakage in double-track railway lines by means of PCA techniques (8 km double-track hardware simulator validation) ([source](http://arxiv.org/abs/2402.02613v1))

### `RAIL-072` — disruption_route_switching_coordination (`PRIMARY`)
- **DON'T:** NEVER deploy automated railway disruption rescheduling that optimizes only high-level timetables while omitting track-switching coordination.
- **WHEN:** When dynamically rerouting trains during stochastic disruptions such as blocked tracks, blocked trains, engine failures, or speed slowdowns.
- **WHY:** High-level timetable optimization without executable track-switching action sequences pushes switch-level conflict resolution onto human operators under disrupted conditions, increasing manual decision load and operational safety risks; planners must output conflict-free timestamped schedules paired with switching actions.
- **PROOF:** A Temporal Planning Framework for Disruption Aware Dynamic Route Optimization in Heterogeneous Railway Systems (PDDL 2.1 temporal planning across 1,000 track points) ([source](http://arxiv.org/abs/2606.14582v2))

### `RAIL-073` — heterogeneous_multi_gauge_rerouting (`PRIMARY`)
- **DON'T:** DO NOT treat track segments as gauge-agnostic or unconstrained during dynamic rerouting in heterogeneous multi-gauge railway systems.
- **WHEN:** When optimizing routes across networks mixing multiple track gauges, varying train speeds, stopping patterns, and shared single-track segments.
- **WHY:** Omitting explicit infrastructure gauge-compatibility and single-track switching constraints causes route optimizers to emit physically incompatible paths or opposing-train switch conflicts under stochastic disruptions, forcing manual intervention to prevent unsafe movements.
- **PROOF:** A Temporal Planning Framework for Disruption Aware Dynamic Route Optimization in Heterogeneous Railway Systems (200-instance, 120-train benchmark) ([source](http://arxiv.org/abs/2606.14582v2))

### `RAIL-074` — node_empty_railcar_dispatch (`PRIMARY`)
- **DON'T:** NEVER dispatch empty railcars at railway transport nodes using only raw car-location telemetry from station information systems.
- **WHEN:** When average freight shipment sizes shrink and railcar fleets are fragmented across multiple independent operating companies.
- **WHY:** Raw location feeds omit railcar-owner application restrictions, station operating workloads, and tight departure windows for transfer, clean-up, and industrial trains; ignoring those constraints causes suboptimal car-group assignments that increase dispatcher workload and total railcar dwell time at the node.
- **PROOF:** Mathematical Model of Optimal Empty Rail Car Distribution at Railway Transport Nodes (OJSC Magnitogorsk Metallurgical Works, ~2,000 multi-owner railcars) ([source](http://arxiv.org/abs/1505.03109v1))

### `RAIL-075` — lidar_road_to_rail_domain_adaptation (`PRIMARY`)
- **DON'T:** DO NOT transfer automotive LiDAR 3D object detectors directly into railway perception without railway-specific domain adaptation and synthetic benchmarks.
- **WHEN:** When developing and validating 2D/3D LiDAR object detection for automatic train operation amid scarce real-world annotated railway data.
- **WHY:** Automotive-trained 3D detectors face a road-to-rail distribution shift while the railway sector lacks extensive real-world annotated benchmarks for validation; bridging the gap requires railway-tailored synthetic 3D datasets (such as SynDRA-BBox) paired with semi-supervised domain adaptation.
- **PROOF:** Towards Railway Domain Adaptation for LiDAR-based 3D Detection: Road-to-Rail and Sim-to-Real via SynDRA-BBox ([source](http://arxiv.org/abs/2507.16413v1))

### `RAIL-076` — network_delay_forecasting (`PRIMARY`)
- **DON'T:** NEVER apply road-traffic forecasting formulations directly to network-scale railway delay prediction without modeling train spacing, station congestion, and heterogeneous rolling stock.
- **WHEN:** When predicting real-time train travel times and delays relative to a theoretical circulation plan across a large rail network (e.g., >3,000 peak-hour trains over ~70-minute horizons).
- **WHY:** Railway delays propagate across the network and are amplified by interactions between trains, train spacing, station congestion, heterogeneous rolling stock, and the network's physical limitations, unlike independent road-traffic flows.
- **PROOF:** Transformers à Grande Vitesse (arXiv:2105.08526v2), empirical analysis of >3,000 peak-hour trains over a 70-minute average prediction horizon. ([source](http://arxiv.org/abs/2105.08526v2))

### `RAIL-106` — dynamic_air_brake_blending (`PRIMARY`)
- **DON'T:** DO NOT rely blindly on head-end dynamic braking alone without coordinating air brakes and terrain slack waves on long trains.
- **WHEN:** Slowing a heavy multi-mile freight train on downgrades or through valleys using traction motors as dynamic generators.
- **WHY:** Dynamic braking applies retarding drag exclusively at the front locomotives, causing tens of thousands of tons of unbraked rear cars to slam forward into the head end ('slack running in') like an accordion unless balanced with air brakes and route-specific throttle timing.
- **PROOF:** Brassline Stories ('Why Slack Action is a Train Conductor's Worst Nightmare') practitioner breakdown of head-end dynamic braking bunching trains and why engineers blend it with air brakes and route-specific grade timing. ([source](https://www.youtube.com/watch?v=5b9unlGuJGo))

### `RAIL-107` — distributed_power_locomotive_placement (`PRIMARY`)
- **DON'T:** DO NOT concentrate all locomotive tractive power solely at the head end on ultra-long heavy freight trains.
- **WHEN:** Powering multi-mile freight consists where single-point head-end pulling generates excessive inter-car coupler and curve loads.
- **WHY:** Pulling the entire consist solely from the lead locomotives concentrates maximum draft tension through the front couplers and curves; distributing radio-controlled locomotives in the middle and rear splits the load and drops inter-car forces dramatically.
- **PROOF:** Brassline Stories ('Why Slack Action is a Train Conductor's Worst Nightmare') explanation of distributed power units placed mid-train and rear to cut inter-car draft and buff forces. ([source](https://www.youtube.com/watch?v=5b9unlGuJGo))

### `RAIL-113` — ecp_braking_physics_limits (`PRIMARY`)
- **DON'T:** DO NOT assume Electronically Controlled Pneumatic (ECP) brakes eliminate mile-long stopping distances on heavy freight trains.
- **WHEN:** Evaluating braking performance upgrades or stopping envelopes on multi-thousand-ton freight consists equipped with ECP brakes.
- **WHY:** While ECP transmits brake commands electrically so every car brakes nearly simultaneously instead of waiting for a 900–950 ft/s pneumatic signal wave, it cannot reduce the millions of pounds of train mass or add grip at the dime-sized steel wheel contact patch.
- **PROOF:** The Why Express ('Why Can't a Train Stop? (It Needs a Mile)') analysis of 2008/2015/2018 ECP braking rules noting ECP removes propagation delay but cannot remove mass or add wheel-rail grip. ([source](https://www.youtube.com/watch?v=D3myrwCg4ik))

### `RAIL-115` — corridor_siding_length_compatibility (`PRIMARY`)
- **DON'T:** DO NOT dispatch ultra-long freight trains (9,500+ ft to 3 miles) onto corridors whose passing sidings are shorter than the consist.
- **WHEN:** Scheduling consolidated long freight trains over shared passenger/freight routes with legacy sidings and road crossings.
- **WHY:** Oversized freight trains cannot fit into legacy sidings to let passenger trains like Amtrak pass—gridlocking corridor operations—and a 3-mile train at 20 mph blocks road crossings for 9 minutes straight, obstructing emergency responders such as ambulances.
- **PROOF:** Rivetfall ('Why This 2-Mile Freight Train Derailed Itself') citing Amtrak passenger delays from freight trains outgrowing sidings and a 3-mile train at 20 mph blocking crossings for 9 minutes. ([source](https://www.youtube.com/watch?v=IJeA3JyNkfs))

### `RAIL-123` — crew_handoff_handbrake_verification (`PRIMARY`)
- **DON'T:** DO NOT depart downhill after a crew handoff and air-leak repair having released only part of the holding handbrakes set by the previous crew.
- **WHEN:** Relieving a timed-out crew on a train held on a mountain grade by dozens of handbrakes (e.g., 58 set during a brake-pipe leak repair).
- **WHY:** Leaving a partial set of holding handbrakes engaged on forward cars introduces unmonitored sliding drag, wheel overheating, and localized buff compression right where light empty cars are most vulnerable to derailing.
- **PROOF:** Rivetfall report on the Pennsylvania crash: the first crew set 58 handbrakes for an air leak near car 159 and timed out, and the relief crew released only 25, leaving 33 on at the front before derailing at 4:54 AM. ([source](https://www.youtube.com/watch?v=IJeA3JyNkfs))

### `RAIL-126` — long_train_consist_order_risk (`PRIMARY`)
- **DON'T:** DO NOT assess long-train derailment risk using total car count or train length alone while ignoring car weight distribution and order.
- **WHEN:** Evaluating, dispatching, or approving long freight train builds over grades and curves.
- **WHY:** A uniform-weight long train distributes longitudinal forces evenly, whereas mixing light empty blocks ahead of heavy blocks creates sharp local buff/draft shear boundaries that trigger flange climb and curve derailments.
- **PROOF:** Rivetfall conclusion on the Pennsylvania wreck: 'it was not the length by itself. It was the order. A long train where every car weighs the same is fairly simple.' ([source](https://www.youtube.com/watch?v=IJeA3JyNkfs))

### `RAIL-024` — braking_safety_systems (`ENCYC`)
- **DON'T:** NEVER rely on a dead man's control to prevent unattended rolling stock movement when the underlying brake system is degraded or non-functional.
- **WHEN:** Unattended locomotives or rolling stock fitted with dead man's controls
- **WHY:** A dead man's control only triggers braking commands; if the brakes themselves are unpressurized, isolated, or otherwise non-functional, the control cannot arrest rolling stock movement.
- **PROOF:** Runaway train failure mode (dead man's control dependency on working brakes) ([source](https://en.wikipedia.org/wiki/Runaway_train))

### `RAIL-025` — freight_operations_and_hazmat (`ENCYC`)
- **DON'T:** NEVER increase freight train lengths and tonnage under Precision Scheduled Railroading (PSR) while cutting per-train crew, deferring maintenance, and operating without modern brake safety standards on hazmat routes.
- **WHEN:** Long, heavy Class I freight consists transporting hazardous materials under PSR staffing and legacy brake regulations
- **WHY:** Combining longer, heavier trains with reduced crew per train, under-invested maintenance, and legacy brake regulations reduces inspection and braking safety margins, culminating in massive hazmat pileups, multi-day fires, toxic HCl/phosgene plumes, and widespread soil/water contamination.
- **PROOF:** East Palestine, Ohio, train derailment (38 hazmat cars derailed, HCl and phosgene release, 1-mile evacuation, >167,000 tons contaminated soil) ([source](https://en.wikipedia.org/wiki/East_Palestine%2C_Ohio%2C_train_derailment))

### `RAIL-026` — low_adhesion_railhead (`ENCYC`)
- **DON'T:** NEVER apply full traction power or unmodified braking profiles over railheads contaminated by fallen leaves ("leaves on the line").
- **WHEN:** Rail operations during autumn leaf-fall or railhead contamination events reducing wheel-rail contact friction.
- **WHY:** Fallen leaves adhering to the top surface of the railhead drastically lower wheel-rail friction, causing wheelslip when taking power, wheelslide during braking, and in extreme cases rendering the track temporarily unusable.
- **PROOF:** Slippery rail / low railhead adhesion ("leaves on the line") operational degradation. ([source](https://en.wikipedia.org/wiki/Slippery_rail))

### `RAIL-027` — passenger_crashworthiness (`ENCYC`)
- **DON'T:** DO NOT equip high-speed passenger coaches with emergency windows that resist rapid breaking during crash egress.
- **WHEN:** High-speed passenger carriages following high-energy derailment or structural crush
- **WHY:** When doors jam or coaches are crushed by collapsed infrastructure, overly resistant glazing delays passenger escape and blocks rescue access into the wreckage.
- **PROOF:** Eschede train disaster (post-crash redesign of train windows for emergency breakage) ([source](https://en.wikipedia.org/wiki/Eschede_train_disaster))

### `RAIL-028` — rolling_stock_bearings (`ENCYC`)
- **DON'T:** DO NOT continue operating rolling-contact bearings, gears, or coated/hybrid-ceramic interfaces once alternating stress fields initiate pitting or delamination.
- **WHEN:** Rolling/sliding components in conventional bearing steels, hybrid ceramics, or overlay coatings under alternating stress fields
- **WHY:** Cyclic rolling/sliding contact stress drives progressive material removal—from micro- and macro-pitting in steels to overlay delamination in hybrid ceramics and coatings—culminating in structural fracture.
- **PROOF:** Rolling contact fatigue (RCF) micro-/macro-pitting and delamination mechanism ([source](https://en.wikipedia.org/wiki/Rolling_contact_fatigue))

### `RAIL-029` — signaling_and_atp (`ENCYC`)
- **DON'T:** NEVER operate trains on critical or statutory corridors without automatic train protection (such as Positive Train Control) that bounds travel to an explicit movement authority.
- **WHEN:** Mainline rail corridors carrying freight or passengers subject to overspeed or authority-overrun risk
- **WHY:** Without PTC monitoring train location against an explicit movement authority and halting the train upon invalidation, unsafe movement or human overspeed error goes unarrested.
- **PROOF:** US Positive Train Control (PTC) mandate across statutory-required trackage (operational Dec 29, 2020) ([source](https://en.wikipedia.org/wiki/Positive_train_control))

### `RAIL-030` — signaling_and_track_protection (`ENCYC`)
- **DON'T:** DO NOT allow an uncontrolled or errant rail movement to stay routed onto a high-consequence main line when derails or catch points can deliberately derail it.
- **WHEN:** Emergency runaway or unauthorized movement approaching conflicting main-line traffic or hazards
- **WHY:** Failing to divert an uncontrolled consist off the rails via derails or catch points allows it to reach occupied tracks or high-consequence zones, turning a localized derailment into a much deadlier accident.
- **PROOF:** Deliberate derailment emergency protection via derails and catch points ([source](https://en.wikipedia.org/wiki/Derailment))

### `RAIL-031` — traction_power_distribution (`ENCYC`)
- **DON'T:** NEVER select low-voltage DC third-rail electrification (<=750 V) for long-distance main-line railways requiring wide substation spacing.
- **WHEN:** Long-distance main-line railway electrification design (outside small-tunnel rapid transit/metro niches).
- **WHY:** Low third-rail operating voltages (rarely above 750 V DC) cannot support the long distances between electrical substations achieved by higher-voltage overhead line systems.
- **PROOF:** Third-rail <=750 V substation spacing limitation relative to high-voltage overhead lines. ([source](https://en.wikipedia.org/wiki/Third_rail))

### `RAIL-032` — wheel_rail_braking_lockup (`ENCYC`)
- **DON'T:** NEVER allow a locomotive or railcar wheelset to lock and stop rotating while the train remains in motion during emergency braking or low-adhesion conditions.
- **WHEN:** Emergency brake applications or slippery rail conditions caused by autumn fallen leaves or winter ice.
- **WHY:** When a non-rotating steel wheel slides against hardened steel rails, localized frictional scraping ablates the wheel tread, creating a structural flat spot (spalling/shelling).
- **PROOF:** Rail wheel flat spot (spalling / shelling) ablation defect. ([source](https://en.wikipedia.org/wiki/Flat_spot))

### `RAIL-033` — wheel_rail_contact_maintenance (`ENCYC`)
- **DON'T:** NEVER neglect rail-head fatigue, wheel-rim wear, or longitudinal rail movement under traction and braking forces on adhesion railways.
- **WHEN:** Adhesion railways relying on frictional grip at the wheel-rail contact patch for propulsion, braking, and centering forces.
- **WHY:** Running friction and transmitted traction/braking forces at the contact patch increase energy consumption, induce fatigue damage and wear on rail heads and wheel rims, and physically displace rails.
- **PROOF:** Adhesion railway wheel-rail contact-patch wear and rail-movement degradation. ([source](https://en.wikipedia.org/wiki/Adhesion_railway))

## Tier B — Behavioral, Cognitive & Social Mechanics (3)

### `RAIL-034` — accident_response_forensics (`ENCYC`)
- **DON'T:** NEVER conduct hasty on-site burial of derailed carriages, rush crash-site clearance, or restrict media coverage following a high-speed rail disaster.
- **WHEN:** Immediate post-accident rescue and investigation phase after a major passenger rail derailment or collision.
- **WHY:** On-site burial of derailed rolling stock and censorship directives provoke public backlash, erode public confidence in high-speed rail, reduce passenger volume, and force network-wide construction suspensions and speed cuts.
- **PROOF:** Aftermath of the 2011 Wenzhou train collision (ridership drop, HSR construction suspension, and network speed reductions). ([source](https://en.wikipedia.org/wiki/Wenzhou_train_collision))

### `RAIL-035` — infrastructure_stewardship (`ENCYC`)
- **DON'T:** NEVER fragment track stewardship between an infrastructure owner and maintenance contractors without verified staff awareness of maintenance procedures and closed-loop communication.
- **WHEN:** Privatized or contracted railway maintenance regimes (infrastructure owner + track contractor)
- **WHY:** Lack of cross-organization communication and staff unfamiliarity with maintenance procedures allow known RCF rail defects to remain unremediated until catastrophic rail failure.
- **PROOF:** Hatfield rail crash (Railtrack and Balfour Beatty guilty of health and safety breaches; Railtrack administration) ([source](https://en.wikipedia.org/wiki/Hatfield_rail_crash))

### `RAIL-036` — rail_safety_management (`ENCYC`)
- **DON'T:** NEVER allow railway officials to omit or fail to carry out due operational management procedures during signaling malfunctions.
- **WHEN:** High-speed rail operations experiencing signal system faults or degraded block supervision.
- **WHY:** Combining underlying railway signal design defects with management failures to execute due operational procedures removes procedural safeguards and leads directly to multi-train collisions.
- **PROOF:** December 2011 official investigation findings of the Wenzhou train collision. ([source](https://en.wikipedia.org/wiki/Wenzhou_train_collision))
