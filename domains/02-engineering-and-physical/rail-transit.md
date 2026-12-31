# Railways, Signaling & Freight (`65` constraints)

> Sun kink buckling, Lac-Mégantic runaway, hot-box derailments & SPAD  
> Pillar: [Engineering, Hardware & Physical World](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (52)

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

## Tier A — Empirical Failure Modes & Postmortems (10)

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
